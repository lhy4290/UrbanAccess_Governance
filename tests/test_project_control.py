"""Tests use temporary copies; never change research project registries."""
import csv
import hashlib
import zipfile
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
CLI=ROOT/'tools'/'project_control.py'

class ControlTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.root=Path(self.temp.name)/'project'
        # Exercise the current CLI against pristine registries, independent of live progress.
        with zipfile.ZipFile(ROOT/'tests'/'T001-initial.zip') as archive:
            for member in archive.namelist():
                if member.startswith('control/') and member.endswith('.csv'):
                    archive.extract(member,self.root)
    def tearDown(self):
        self.temp.cleanup()
    def cli(self,*args,ok=True):
        p=subprocess.run([sys.executable,'-X','utf8',str(CLI),'--root',str(self.root),*args],capture_output=True,text=True,encoding='utf-8')
        self.assertEqual(p.returncode==0,ok,p.stdout+p.stderr)
        return p.stdout+p.stderr
    def transition(self,i,state,evidence=None,actor='Supervisor',ok=True,entity='task'):
        args=['transition',entity,i,state,'--actor',actor,'--reason','temporary unit-test fixture']
        if evidence:args+=['--evidence',evidence]
        return self.cli(*args,ok=ok)
    def rows(self,name):
        with (self.root/'control'/f'{name}.csv').open(encoding='utf-8',newline='') as f:
            return list(csv.DictReader(f))
    def append(self,name,record):
        p=self.root/'control'/f'{name}.csv'
        with p.open(encoding='utf-8',newline='') as f:
            header=next(csv.reader(f))
        with p.open('a',encoding='utf-8',newline='') as f:
            csv.DictWriter(f,fieldnames=header).writerow(record)
    def evidence(self):
        p=self.root/'test-evidence.txt';p.write_text('unit test fixture, not research evidence',encoding='utf-8')
        self.append('evidence',dict(evidence_id='EV-0001',path=p.name,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),kind='document',data_class='documentation',status='verified',description='test fixture',reviewer='Reviewer',verified_at='2026-12-26T00:00:00Z'))
        return p
    def accept(self,i,entity='task',actor='Supervisor'):
        for state in ['in_progress','in_review','accepted']:
            self.transition(i,state,'EV-0001' if state!='in_progress' else None,entity=entity,actor=actor)
    def test_initial(self):
        self.cli('validate')
        r=self.cli('report','--write')
        self.assertIn('Required WBS: 0/26 accepted',r)
        self.assertIn('NOT READY',r)
        self.assertTrue((self.root/'STATUS.md').is_file())
    def test_handoff(self):
        p=self.root/'handoff.md'
        self.cli('report','--write')
        with p.open('a',encoding='utf8') as f:
            f.write('人工交接保留\n')
        self.evidence()
        self.accept('T001')
        text=p.read_text(encoding='utf8')
        self.assertIn('1/26',text)
        self.assertIn('EV-0001',text)
        self.transition('T001','reopened')
        self.assertIn('0/26',p.read_text(encoding='utf8'))
        self.transition('T001','blocked')
        self.cli('report','--write')
        text=p.read_text(encoding='utf8')
        self.assertIn('T001 · blocked',text)
        self.assertEqual(text.count('人工交接保留'),1)
    def test_handoff_missing_markers(self):
        p=self.root/'handoff.md'
        p.write_text('original',encoding='utf8')
        self.cli('report','--write',ok=False)
        self.assertEqual(p.read_text(encoding='utf8'),'original')
    def test_dependency(self):
        self.assertIn('prerequisite',self.transition('T005','in_progress',ok=False))
        self.assertEqual(len(self.rows('events')),0)
    def test_no_evidence(self):
        self.transition('T001','in_progress')
        self.transition('T001','in_review')
        self.assertIn('missing evidence_ids',self.transition('T001','accepted',ok=False))
        self.assertEqual(self.rows('tasks')[0]['status'],'in_review')
    def test_accept_and_tamper(self):
        p=self.evidence()
        self.accept('T001')
        self.assertEqual(len(self.rows('events')),3)
        self.assertIn('Required WBS: 1/26 accepted',self.cli('report'))
        p.write_text('altered',encoding='utf-8')
        self.assertIn('SHA-256 mismatch',self.cli('validate',ok=False))
        self.assertIn('Required WBS: 0/26 accepted',self.cli('report',ok=False))
    def test_reopen(self):
        self.evidence();self.accept('T001');self.accept('G0','gate')
        self.transition('T001','reopened')
        self.assertIn('invalid/unaccepted prerequisite',self.cli('validate',ok=False))
        self.transition('G0','reopened',entity='gate')
        self.cli('validate')
    def test_owner_gate(self):
        self.evidence();self.accept('T001');self.accept('G0','gate')
        for i in ['T002','T003','T004']:self.accept(i)
        self.transition('G1','in_progress',entity='gate')
        self.transition('G1','in_review','EV-0001',entity='gate')
        self.assertIn('owner approval required',self.transition('G1','accepted','EV-0001',entity='gate',ok=False))
        self.transition('G1','accepted','EV-0001',entity='gate',actor='Iris')
        self.cli('validate')

if __name__=='__main__':unittest.main()
