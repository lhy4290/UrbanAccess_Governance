#!/usr/bin/env python3
"""Validate and report UrbanAccess governance registries; no research runs."""
from __future__ import annotations
import argparse, csv, hashlib, json, re, sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
ID_FIELDS={'tasks':'task_id','portfolio':'deliverable_id','gates':'gate_id','sources':'source_id','datasets':'dataset_id','runs':'run_id','evidence':'evidence_id','claims':'claim_id','risks':'risk_id','decisions':'decision_id','changes':'change_id','events':'event_id'}
ENTITY={'task':'tasks','portfolio':'portfolio','gate':'gates'}
TRANSITIONS={
 'not_started':{'in_progress','blocked','deferred'},
 'in_progress':{'in_review','blocked','deferred'},
 'blocked':{'in_progress','deferred'},
 'in_review':{'accepted','in_progress','blocked','deferred'},
 'accepted':{'reopened'},
 'reopened':{'in_progress','blocked','deferred'},
 'deferred':{'in_progress'}}
TERMINAL_RUN={'succeeded','failed','infeasible','timeout'}
DATA_CLASSES={'real','real_modeled','synthetic','documentation'}
REAL_CORE={'T013':{'E1'},'T015':{'E2'},'T016':{'E2'},'T018':{'E3'},'T019':{'E2','E3'},'D04':{'E1','E2','E3'},
 'T072':{'E1-R'},'T073':{'E2-R'},'T075':{'E2-A'},'T078':{'E3-R'},'T079':{'E3-H'},
 'D04-V3':{'E0-R','E1-R','E2-R','E2-A','E3-R','E3-H'}}
EXPERIMENTS={f'E{x}' for x in range(6)}|{'E0-R','E1-R','E2-R','E2-A','E3-R','E3-H'}
# Optional version map. Without the file every record is v2 and output is unchanged.
CROSSWALK='v3_crosswalk.csv'
def crosswalk(root):
    p=root/'control'/CROSSWALK
    if not p.is_file():return []
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def v3_id(rows,plan_id):
    return next((r['control_id'] for r in rows if r['plan_id']==plan_id and r['version']=='v3'),None)
def split(s): return [x.strip() for x in (s or '').split(';') if x.strip()]
def now(): return datetime.now(timezone.utc).isoformat(timespec='seconds').replace('+00:00','Z')
def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''): h.update(b)
    return h.hexdigest()
def is_time(s):
    try: return bool(datetime.fromisoformat(s.replace('Z','+00:00')).tzinfo)
    except (ValueError, AttributeError): return False
def load(root):
    tables={}; headers={}
    for n,idcol in ID_FIELDS.items():
        with (root/'control'/f'{n}.csv').open(encoding='utf-8-sig',newline='') as f:
            rd=csv.DictReader(f); headers[n]=rd.fieldnames or []
            if idcol not in headers[n]: raise ValueError(f'{n}: missing {idcol}')
            tables[n]=list(rd)
    return tables,headers
def dump(root,name,rows,header):
    p=root/'control'/f'{name}.csv'; temp=p.with_suffix('.csv.tmp')
    with temp.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=header); w.writeheader();w.writerows(rows)
    temp.replace(p)

def validate(root,tables):
    errors=[]; invalid=set(); indexes={}
    def err(n,i,msg):
        errors.append(f'{n}:{i}: {msg}'); invalid.add((n,i))
    def req(n,i,r,*keys):
        for k in keys:
            if not (r.get(k) or '').strip(): err(n,i,f'missing {k}')
    def refs(n,i,r,field,target):
        ids=split(r.get(field))
        for ref in ids:
            if ref not in indexes[target]:err(n,i,f'{field} unknown {ref}')
        return ids
    xwalk=crosswalk(root)
    def pathcheck(n,i,pathval,digest,field):
        if not pathval or not digest: err(n,i,f'{field} path/hash missing');return None
        if n=='evidence' and pathval.startswith('git/'):
            if __package__:
                from .history_blob import historical_bytes
            else:
                from history_blob import historical_bytes
            try:
                historical_bytes(root,pathval,digest)
            except (OSError,ValueError) as e:
                err(n,i,f'{field}: {e}: {pathval}')
            return None
        p=Path(pathval)
        try:
            resolved=(root/p).resolve()
            if p.is_absolute() or '..' in p.parts or not resolved.is_relative_to(root.resolve()) or not resolved.is_file():
                raise ValueError('not an in-project file')
            if not re.fullmatch(r'[a-fA-F0-9]{64}',digest) or sha(resolved).lower()!=digest.lower():
                raise ValueError('SHA-256 mismatch')
            return resolved
        except (OSError,ValueError) as e:err(n,i,f'{field}: {e}: {pathval}');return None
    for n,rows in tables.items():
        indexes[n]={}
        for r in rows:
            i=r.get(ID_FIELDS[n],'')
            if not i or i in indexes[n]:err(n,i,'empty or duplicate ID')
            else:indexes[n][i]=r
            if None in r or any(v is None for v in r.values()):err(n,i,'malformed CSV row')
    seen=set()
    for r in xwalk:
        i=r.get('plan_id') or ''; n=ENTITY.get(r.get('entity_type')); c=r.get('control_id')
        if not i or i in seen:err('crosswalk',i,'empty or duplicate plan_id')
        seen.add(i)
        if not n or c not in indexes[n]:err('crosswalk',i,f'unknown control record {c}')
        if r.get('version') not in {'v2','v3'}:err('crosswalk',i,'invalid version')
        for g in split(r.get('after_gate')):
            if g not in indexes['gates']:err('crosswalk',i,f'unknown after_gate {g}')
    for n in ['tasks','portfolio','gates']:
        for i,r in indexes[n].items():
            status=r.get('status')
            if status not in TRANSITIONS:err(n,i,'unknown status')
            if r.get('priority') not in {'required','recommended'} and n!='gates':err(n,i,'invalid priority')
            if status=='deferred' and (r.get('priority')=='required' or n=='gates'):err(n,i,'required item cannot be deferred')
            if status=='blocked':req(n,i,r,'blocker')
            if n=='tasks':
                try: assert float(r.get('weight',0))>0
                except (ValueError,AssertionError):err(n,i,'weight must be positive')
                refs(n,i,r,'portfolio_ids','portfolio')
                refs(n,i,r,'depends_on','tasks')
                refs(n,i,r,'gate_required','gates')
            elif n=='portfolio':refs(n,i,r,'required_tasks','tasks')
            else:
                refs(n,i,r,'required_tasks','tasks');refs(n,i,r,'required_deliverables','portfolio');refs(n,i,r,'depends_on','gates')
            ev=refs(n,i,r,'evidence_ids','evidence')
            if status=='accepted':
                req(n,i,r,'reviewer','reviewed_at','review_notes','evidence_ids')
                if not is_time(r.get('reviewed_at','')):err(n,i,'review date must be timezone-aware ISO8601')
                if r.get('approval_owner') and r.get('reviewer')!=r['approval_owner']:err(n,i,'owner approval required')
                for e in ev:
                    if indexes['evidence'].get(e,{}).get('status')!='verified':err(n,i,f'evidence {e} not verified')
    for i,r in indexes['sources'].items():
        if r.get('status') not in {'candidate','verified','unavailable','restricted'}:err('sources',i,'invalid source status')
        if r.get('status')=='verified':
            req('sources',i,r,'url','license','checked_at')
            if not is_time(r.get('checked_at','')):err('sources',i,'checked_at must be ISO8601')
    for i,r in indexes['datasets'].items():
        n='datasets'; kind=r.get('kind'); state=r.get('status')
        if kind not in {'raw','processed','synthetic'}:err(n,i,'invalid dataset kind')
        if state not in {'registered','qa_passed','qa_failed','superseded'}:err(n,i,'invalid dataset status')
        req(n,i,r,'path','sha256','acquired_at','as_of','license','row_count')
        if not is_time(r.get('acquired_at','')):err(n,i,'invalid acquired_at')
        try:assert int(r.get('row_count',''))>=0
        except (ValueError,AssertionError):err(n,i,'invalid row_count')
        pathcheck(n,i,r.get('path'),r.get('sha256'),'data')
        if r.get('source_id'):
            refs(n,i,r,'source_id','sources')
            if kind!='synthetic' and indexes['sources'].get(r['source_id'],{}).get('status')!='verified':err(n,i,'real source not verified')
        if kind=='raw':req(n,i,r,'source_id')
        parents=refs(n,i,r,'parents','datasets')
        if kind=='processed':
            req(n,i,r,'parents','transform_commit','config_path','config_sha256')
            pathcheck(n,i,r.get('config_path'),r.get('config_sha256'),'transform config')
            if i in parents:err(n,i,'self-parent')
        ev=refs(n,i,r,'qa_evidence_ids','evidence')
        if state=='qa_passed':
            if not ev:err(n,i,'QA-pass needs evidence')
            for e in ev:
                if indexes['evidence'].get(e,{}).get('status')!='verified':err(n,i,f'QA evidence {e} not verified')
    def synthetic_ancestry(d, seen=None):
        seen=set() if seen is None else seen
        if d in seen:return False
        seen.add(d)
        dr=indexes['datasets'].get(d,{})
        return dr.get('kind')=='synthetic' or any(synthetic_ancestry(x,seen) for x in split(dr.get('parents')))
    for i,r in indexes['runs'].items():
        n='runs'; ref=refs(n,i,r,'dataset_ids','datasets');refs(n,i,r,'task_id','tasks');refs(n,i,r,'parent_run_id','runs')
        status=r.get('status'); cl=r.get('data_class')
        if status not in TERMINAL_RUN|{'planned','running'}:err(n,i,'invalid run status')
        if cl not in DATA_CLASSES:err(n,i,'invalid data_class')
        if r.get('experiment_id') not in EXPERIMENTS:err(n,i,'invalid experiment_id')
        if status in TERMINAL_RUN:
            req(n,i,r,'task_id','scope_id','config_path','config_sha256','code_commit','env_path','env_sha256','command','started_at','ended_at','manifest_path','manifest_sha256','log_path','log_sha256')
            for k in ['started_at','ended_at']:
                if not is_time(r.get(k,'')):err(n,i,f'invalid {k}')
            if is_time(r.get('started_at','')) and is_time(r.get('ended_at','')) and datetime.fromisoformat(r['started_at'].replace('Z','+00:00'))>datetime.fromisoformat(r['ended_at'].replace('Z','+00:00')):err(n,i,'end before start')
            for k in ['config','env','manifest','log']:
                if k!='manifest':pathcheck(n,i,r.get(k+'_path'),r.get(k+'_sha256'),k)
            manifest=pathcheck(n,i,r.get('manifest_path'),r.get('manifest_sha256'),'manifest')
            if manifest:
                try:
                    m=json.loads(manifest.read_text(encoding='utf-8'))
                    if m.get('run_id')!=i:err(n,i,'manifest run_id mismatch')
                    outs=m.get('outputs',[])
                    if not isinstance(outs,list):raise ValueError('outputs must be a list')
                    if status=='succeeded' and not outs:err(n,i,'succeeded run needs output manifest')
                    for a in outs:pathcheck(n,i,a.get('path'),a.get('sha256'),'manifest output')
                except (ValueError,OSError,AttributeError,TypeError) as e:err(n,i,f'malformed manifest: {e}')
            if cl in {'real','real_modeled'}:
                if not ref:err(n,i,'real run requires dataset lineage')
                for d in ref:
                    dr=indexes['datasets'].get(d,{})
                    if synthetic_ancestry(d):err(n,i,'real run references synthetic dataset/ancestry')
                    if r.get('experiment_id') not in {'E0','E0-R'} and dr.get('status')!='qa_passed':err(n,i,f'{d}: research input not QA-passed')
            if r.get('experiment_id') in {'E2','E3','E4','E5','E2-R','E2-A','E3-R','E3-H'} and status=='succeeded':
                req(n,i,r,'objective_id','k','scenario_ids','solver_status')
                if r.get('experiment_id') in {'E2','E3','E2-R','E3-R','E3-H'}:
                    req(n,i,r,'plan_id','plan_path','plan_sha256')
                    pathcheck(n,i,r.get('plan_path'),r.get('plan_sha256'),'frozen plan')
        if r.get('experiment_id')=='E3-H' and status in TERMINAL_RUN|{'running'}:
            g=indexes['gates'].get(v3_id(xwalk,'VG2'),{})
            a,b=g.get('reviewed_at',''),r.get('started_at','')
            if g.get('status')!='accepted' or not is_time(a) or not is_time(b) or datetime.fromisoformat(a.replace('Z','+00:00'))>=datetime.fromisoformat(b.replace('Z','+00:00')):
                err(n,i,'reserved scenario run before plan freeze gate (VG2) approval')
    for i,r in indexes['evidence'].items():
        n='evidence';cl=r.get('data_class'); status=r.get('status')
        if cl not in DATA_CLASSES:err(n,i,'invalid evidence class')
        if status not in {'draft','verified','superseded'}:err(n,i,'invalid evidence status')
        ds=refs(n,i,r,'dataset_ids','datasets'); rs=refs(n,i,r,'run_ids','runs')
        if status=='verified':
            req(n,i,r,'path','sha256','description','reviewer','verified_at')
            if not is_time(r.get('verified_at','')):err(n,i,'invalid verified_at')
            pathcheck(n,i,r.get('path'),r.get('sha256'),'evidence')
            if r.get('kind') in {'experiment','scientific_result'} and cl in {'real','real_modeled'} and not (ds and rs):err(n,i,'scientific evidence requires both dataset and run IDs')
            for x in rs:
                rr=indexes['runs'].get(x,{})
                if rr.get('status') not in TERMINAL_RUN:err(n,i,f'run {x} not terminal')
                if cl in {'real','real_modeled'} and rr.get('data_class') not in {'real','real_modeled'}:err(n,i,f'real evidence references {rr.get("data_class")} run')
            if cl in {'real','real_modeled'} and any(synthetic_ancestry(d) for d in ds):err(n,i,'real evidence references synthetic data')
    for i,r in indexes['claims'].items():
        n='claims';ev=refs(n,i,r,'evidence_ids','evidence');rs=refs(n,i,r,'run_ids','runs')
        if r.get('status') not in {'draft','verified','rejected','superseded'}:err(n,i,'invalid claim status')
        if r.get('status')=='verified':
            req(n,i,r,'claim_text','claim_type','limitations','reviewer','reviewed_at','evidence_ids')
            if not is_time(r.get('reviewed_at','')):err(n,i,'invalid review time')
            for e in ev:
                if indexes['evidence'].get(e,{}).get('status')!='verified':err(n,i,f'claim evidence {e} not verified')
            if r.get('claim_type')=='quantitative':
                if not rs:err(n,i,'quantitative claim needs run IDs')
                for x in rs:
                    rr=indexes['runs'].get(x,{})
                    if rr.get('status')!='succeeded' or rr.get('data_class') not in {'real','real_modeled'}:err(n,i,f'quantitative claim: invalid real successful run {x}')
    for n,field in [('risks','related_tasks'),('decisions','linked_tasks'),('changes','linked_tasks')]:
        for i,r in indexes[n].items():refs(n,i,r,field,'tasks')
    for i,r in indexes['changes'].items():
        if r.get('status') in {'approved','implemented'}:
            req('changes',i,r,'approved_by','approved_at','validation_plan')
            if not is_time(r.get('approved_at','')):err('changes',i,'approval date invalid')
        if r.get('status')=='implemented':req('changes',i,r,'implemented_version')
    # Histories: initial state is not_started, then a legal chain. No fake accepts.
    hist=defaultdict(lambda:'not_started')
    for e,r in indexes['events'].items():
        typ=r.get('entity_type');id=r.get('entity_id'); n=ENTITY.get(typ)
        if typ=='run':
            run=indexes['runs'].get(id)
            req('events',e,r,'timestamp','actor','reason','entity_id','new_status','evidence_ids')
            if not is_time(r.get('timestamp','')):err('events',e,'invalid timestamp')
            if not run or r['old_status'] or (typ,id) in hist or (
                    r['new_status'],r['evidence_ids'])!=(run['status'],run['manifest_path']):
                err('events',e,'invalid terminal run record or manifest')
            hist[(typ,id)]=r['new_status']
            continue
        if not n or id not in indexes[n]:err('events',e,'unknown entity');continue
        if not is_time(r.get('timestamp','')):err('events',e,'invalid timestamp')
        req('events',e,r,'timestamp','actor','reason')
        old,new=r.get('old_status'),r.get('new_status')
        if hist[(n,id)]!=old or new not in TRANSITIONS.get(old,set()):err('events',e,'invalid status history')
        hist[(n,id)]=new
    for n in ENTITY.values():
        for i,r in indexes[n].items():
            if hist[(n,i)]!=r.get('status'):err(n,i,'status does not match event history')
    # Recursive acceptance/integrity; unavailable dependencies can't count.
    def deps(n,r):
        out=[]
        if n=='tasks':
            out += [('tasks',x) for x in split(r.get('depends_on'))]
            out += [('gates',x) for x in split(r.get('gate_required'))]
        elif n=='portfolio':out += [('tasks',x) for x in split(r.get('required_tasks'))]
        elif n=='gates':
            out += [('tasks',x) for x in split(r.get('required_tasks'))]
            out += [('portfolio',x) for x in split(r.get('required_deliverables'))]
            out += [('gates',x) for x in split(r.get('depends_on'))]
        elif n=='evidence':
            out += [('datasets',x) for x in split(r.get('dataset_ids'))]
            out += [('runs',x) for x in split(r.get('run_ids'))]
        elif n=='runs':out += [('datasets',x) for x in split(r.get('dataset_ids'))]
        elif n=='datasets':
            out += [('datasets',x) for x in split(r.get('parents'))]
            out += [('sources',x) for x in split(r.get('source_id'))]
            if r.get('status')=='qa_passed':out += [('evidence',x) for x in split(r.get('qa_evidence_ids'))]
        elif n=='claims':
            out += [('evidence',x) for x in split(r.get('evidence_ids'))]
            out += [('runs',x) for x in split(r.get('run_ids'))]
        return out
    # Check DAG across task/portfolio/gate even when not started.
    visited=set();active=set()
    def visit(n,i):
        key=(n,i)
        if key in active:err(n,i,'dependency cycle');return
        if key in visited or i not in indexes[n]:return
        active.add(key)
        for d,j in deps(n,indexes[n][i]):
            if d in ENTITY.values() or (n==d=='datasets'):visit(d,j)
        active.remove(key);visited.add(key)
    for n in [*ENTITY.values(),'datasets']:
        for i in indexes[n]:visit(n,i)
    changed=True
    while changed:
        changed=False
        for n in ['datasets','runs','evidence','claims','tasks','portfolio','gates']:
            for i,r in indexes[n].items():
                if (n,i) in invalid:continue
                children=deps(n,r)
                if n in ENTITY.values():
                    if r.get('status')!='accepted':continue
                    children+= [('evidence',x) for x in split(r.get('evidence_ids'))]
                    for d,j in children:
                        st=indexes[d].get(j,{}).get('status')
                        if (d,j) in invalid or (d in ENTITY.values() and st!='accepted') or (d=='evidence' and st!='verified'):
                            err(n,i,f'accepted item has invalid/unaccepted prerequisite {j}');changed=True;break
                    if (n,i) in invalid:continue
                    if i in REAL_CORE:
                        got=set()
                        for e in split(r.get('evidence_ids')):
                            er=indexes['evidence'].get(e,{})
                            if er.get('data_class') not in {'real','real_modeled'} or (('evidence',e) in invalid):continue
                            for runid in split(er.get('run_ids')):
                                rr=indexes['runs'].get(runid,{})
                                if rr.get('status')=='succeeded' and rr.get('data_class') in {'real','real_modeled'} and ('runs',runid) not in invalid and er.get('kind') in {'experiment','scientific_result'} and set(split(rr.get('dataset_ids')))<=set(split(er.get('dataset_ids'))):got.add(rr.get('experiment_id'))
                        if not REAL_CORE[i]<=got:err(n,i,f'missing successful real/real_modeled experimental evidence: {sorted(REAL_CORE[i]-got)}');changed=True
                elif any((d,j) in invalid for d,j in children):
                    err(n,i,'invalid provenance dependency');changed=True
    return errors,invalid,indexes

def report(root,tables,errors,invalid,*,write=False):
    def valid(n,r):return r.get('status')=='accepted' and (n,r[ID_FIELDS[n]]) not in invalid
    xwalk=crosswalk(root); v3={r['control_id'] for r in xwalk if r['version']=='v3'}
    def rowsof(n,version):return [r for r in tables[n] if (r[ID_FIELDS[n]] in v3)==(version=='v3')]
    def stats(n,priority,version='v2'):
        rows=[r for r in rowsof(n,version) if r.get('priority')==priority]
        accepted=[r for r in rows if valid(n,r)]
        def wt(rr):return sum(float(r['weight']) for r in rr)
        return (len(accepted),len(rows),round(100*wt(accepted)/wt(rows),1) if n=='tasks' and rows else None)
    rq=stats('tasks','required');op=stats('tasks','recommended');dp=stats('portfolio','required');do=stats('portfolio','recommended')
    g2=rowsof('gates','v2');gs=sum(valid('gates',r) for r in g2)
    ready=not errors and dp[:2]==(5,5) and gs==7 and any(r['task_id']=='T026' and valid('tasks',r) for r in tables['tasks'])
    v3s=None
    if v3:
        t3=stats('tasks','required','v3');d3=stats('portfolio','required','v3');g3=rowsof('gates','v3');n3=sum(valid('gates',r) for r in g3)
        ready3=not errors and t3[0]==t3[1]>0 and d3[:2]==(5,5) and n3==len(g3)>0
        v3s=(ready3,t3,d3,n3,len(g3))
    out=['# UrbanAccess status (generated; do not edit)',f'Generated: {now()}','',f'**{"v2.0 portfolio" if v3 else "Portfolio"} readiness:** {"READY (internal only)" if ready else "NOT READY"} · **Integrity:** {"PASS" if not errors else "FAIL"}','',
         f'- Required WBS: {rq[0]}/{rq[1]} accepted · weighted {rq[2]}%',
         f'- Recommended WBS: {op[0]}/{op[1]} accepted · weighted {op[2]}%',
         f'- Mandatory deliverables: {dp[0]}/{dp[1]} accepted',
         f'- Recommended deliverables: {do[0]}/{do[1]} accepted',f'- Gates: {gs}/{len(g2)} accepted',
         f'- Source candidates: {sum(r.get("status")=="candidate" for r in tables["sources"])}; dataset snapshots: {len(tables["datasets"])}; runs: {len(tables["runs"])}; verified evidence: {sum(r.get("status")=="verified" and ("evidence",r["evidence_id"]) not in invalid for r in tables["evidence"])}','',
         '## Portfolio checklist','| ID | Deliverable | Priority | State | Verified evidence |','|---|---|---|---|---|']
    if v3:
        i=out.index('## Portfolio checklist')
        out[i:i]=['## v3.0 upgrade (separate progress; v2 results do not count until re-validated)',
            f'**v3.0 portfolio readiness:** {"READY (internal only)" if ready3 else "NOT READY"}','',
            f'- Required v3 WBS: {t3[0]}/{t3[1]} accepted · weighted {t3[2]}%',
            f'- Mandatory v3 deliverables: {d3[0]}/{d3[1]} accepted',f'- v3 gates: {n3}/{len(g3)} accepted','']
    for r in tables['portfolio']:
        out.append(f'| {r["deliverable_id"]} | {r["name"]} | {r["priority"]} | {r["status"]}{" (invalid)" if ("portfolio",r["deliverable_id"]) in invalid else ""} | {r["evidence_ids"] or "—"} |')
    out+=['','## Gates']+[f'- {r["gate_id"]}: {r["title"]} — {r["status"]}' for r in tables['gates']]
    accepted={r['task_id'] for r in tables['tasks'] if valid('tasks',r)}
    gates={r['gate_id'] for r in tables['gates'] if valid('gates',r)}
    hold={r['control_id']:set(split(r.get('after_gate'))) for r in xwalk}
    nexts=[r for r in tables['tasks'] if hold.get(r['task_id'],set())<=gates and r['status'] in {'not_started','in_progress','reopened'} and set(split(r['depends_on']))<=accepted and set(split(r.get('gate_required')))<=gates and ('tasks',r['task_id']) not in invalid]
    nexts.sort(key=lambda r:(r['priority']!='required',int(r['week']),r['task_id']))
    out+=['','## Next eligible tasks']+([f'- {r["task_id"]}: {r["title"]} ({r["priority"]})' for r in nexts[:8]] or ['- None; check gates, blockers, or validation.'])
    out+=['','## Blockers']+([f'- {r["task_id"]}: {r["blocker"]}' for r in tables['tasks'] if r['status']=='blocked'] or ['- None recorded.'])
    if errors:out+=['','## Integrity errors']+[f'- {e}' for e in errors]
    out+=['','Only accepted items with intact dependencies/evidence count. This status does not certify scientific validity or CSL admission.']
    content='\n'.join(out)+'\n'
    if write:
        (root/'STATUS.md').write_text(content,encoding='utf-8',newline='\n')
        update_handoff(root,tables,errors,invalid,out[1],rq,dp,gs,ready,nexts,accepted,gates,len(g2),v3s)
    return content

START='<!-- urbanaccess:auto:start -->'
END='<!-- urbanaccess:auto:end -->'

def update_handoff(root,tables,errors,invalid,stamp,rq,dp,gs,ready,nexts,accepted,gates,g2,v3s=None):
    path=root/'handoff.md'
    old=path.read_bytes().decode('utf-8') if path.exists() else (
        '# UrbanAccess｜研究交接\n\n'+START+'\n'+END+'\n\n## 接手備註\n')
    if old.count(START)!=1 or old.count(END)!=1 or old.index(START)>old.index(END):
        raise ValueError('handoff.md markers missing or ambiguous. File preserved. Restore markers and run report --write.')
    before,body=old.split(START)
    after=body.split(END)[1]
    lines=['',stamp.replace('Generated:','更新時間（UTC）'), '',
           f'{"v2.0　" if v3s else ""}**{"READY（內部）" if ready else "NOT READY"}** · 完整性 {"FAIL" if errors else "PASS"} · 必要工單 {rq[0]}/{rq[1]}（加權 {rq[2]}%） · 必要作品 {dp[0]}/{dp[1]} · 關卡 {gs}/{g2}',
           *([f'\nv3.0　**{"READY（內部）" if v3s[0] else "NOT READY"}** · 必要工單 {v3s[1][0]}/{v3s[1][1]}（加權 {v3s[1][2]}%） · 必要作品 {v3s[2][0]}/{v3s[2][1]} · 關卡 {v3s[3]}/{v3s[4]}'] if v3s else []),
           '', '已驗收工單　'+ '、'.join(sorted(accepted)), '',
           '已通過關卡　'+ '、'.join(sorted(gates)), '', '## 接續工作','']
    if errors:
        lines.append('**暫停推進。** 先依 [STATUS.md](STATUS.md) 的錯誤清單修復證據鏈並重新驗證。')
    else:
        for r in nexts:
            ids=' · '.join(filter(None,[r[k] for k in ('task_id','status','rq_ids','experiment_ids','portfolio_ids')]))
            lines.append(f'- **{ids}**　{r["acceptance_criteria"]}')
        if not nexts:lines.append('目前無可直接啟動的工單。請檢查依賴、審核及阻塞。')
    waiting=[]
    for n in ENTITY.values():
        for r in tables[n]:
            if r['status'] in ('in_progress','in_review','blocked','reopened'):
                waiting.append(f'- {r[ID_FIELDS[n]]} · {r["status"]}　{r["blocker"] or r.get("title") or r.get("name")}　{r.get("approval_owner","")}')
    for r in tables['changes']:
        if r['status'] in ('proposed','approved'):
            waiting.append(f'- {r["change_id"]} · {r["status"]}　{r["description"]}')
    lines+=['','## 進行中、阻塞與待處理審核','']+(waiting or ['目前無待辦狀態或待處理變更。'])
    lines+=['','## 最近異動','']
    for e in reversed(tables['events'][-5:]):
        lines.append(f'- {e["event_id"]} · {e["entity_id"]} · {e["new_status"]} · {e["actor"]}　{e["reason"]}　{e["evidence_ids"]}')
    lines+=['','## 最新跑次與證據','']
    for r in reversed(tables['runs'][-3:]):
        flag=' ⚠ 完整性異常' if ('runs',r['run_id']) in invalid else ''
        lines.append(f'- {r["run_id"]} · {r["experiment_id"]} · {r["data_class"]} · {r["status"]}{flag}　{r["dataset_ids"]}')
    for e in reversed(tables['evidence'][-3:]):
        flag=' ⚠ 完整性異常' if ('evidence',e['evidence_id']) in invalid else ''
        lines.append(f'- [{e["evidence_id"]}]({e["path"]}) · {e["status"]}{flag}　{e["description"]}')
    lines+=['','[開放風險](control/risks.csv)　'+'、'.join(r['risk_id'] for r in tables['risks'] if r['status']=='open'),'']
    tmp=path.with_suffix('.md.tmp')
    with tmp.open('x',encoding='utf-8',newline='') as f:
        f.write(before+START+'\n'.join(line.rstrip() for line in lines)+END+after)
    tmp.replace(path)

def transition(root,args,tables,headers):
    n=ENTITY[args.entity];idcol=ID_FIELDS[n]; row=next((r for r in tables[n] if r[idcol]==args.id),None)
    if row is None:raise ValueError('unknown ID')
    old=row['status'];new=args.status
    if new not in TRANSITIONS.get(old,set()):raise ValueError(f'illegal transition: {old} → {new}')
    if new=='deferred' and (n=='gates' or row.get('priority')=='required'):raise ValueError('required item cannot be deferred')
    # Dependencies must be accepted before executing tasks; review acceptance additionally validated below.
    if n=='tasks' and new in {'in_progress','in_review','accepted'}:
        t={r['task_id']:r['status'] for r in tables['tasks']};g={r['gate_id']:r['status'] for r in tables['gates']}
        if any(t.get(x)!='accepted' for x in split(row['depends_on'])) or any(g.get(x)!='accepted' for x in split(row.get('gate_required'))):raise ValueError('prerequisite task/gate not accepted')
    t=now();row['status']=new;row['updated_at']=t
    if args.evidence is not None:row['evidence_ids']=';'.join(split(args.evidence))
    if new=='blocked':row['blocker']=args.reason
    else:row['blocker']=''
    if new=='accepted':row.update(reviewer=args.actor,reviewed_at=t,review_notes=args.reason)
    if new=='reopened':row.update(reviewer='',reviewed_at='',review_notes='')
    e_id='EVT-'+str(len(tables['events'])+1).zfill(6)
    if any(r['event_id']==e_id for r in tables['events']):raise ValueError('event ID collision')
    tables['events'].append(dict(event_id=e_id,timestamp=t,actor=args.actor,entity_type=args.entity,entity_id=args.id,old_status=old,new_status=new,reason=args.reason,evidence_ids=row['evidence_ids']))
    errs,invalid,_=validate(root,tables)
    if errs and new not in {'reopened','blocked'}:raise ValueError('transition rejected: '+ '\n'.join(errs[:10]))
    # Both tables validated in-memory; repository should be single-writer. Preserve backups in Git.
    dump(root,n,tables[n],headers[n]);dump(root,'events',tables['events'],headers['events'])
    print(f'{args.id}: {old} -> {new}; {e_id}')
    try:
        report(root,tables,errs,invalid,write=True)
    except (OSError,ValueError) as exc:
        raise ValueError(f'{e_id} already saved. Do not repeat transition. Repair snapshot and run report --write. {exc}') from exc
    if errs:print('Integrity remains unresolved; reopen impacted downstream records and re-validate.',file=sys.stderr)

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=ROOT)
    sub=p.add_subparsers(dest='cmd',required=True);sub.add_parser('validate')
    rp=sub.add_parser('report');rp.add_argument('--write',action='store_true')
    tr=sub.add_parser('transition');tr.add_argument('entity',choices=ENTITY);tr.add_argument('id');tr.add_argument('status',choices=TRANSITIONS);tr.add_argument('--actor',required=True);tr.add_argument('--reason',required=True);tr.add_argument('--evidence')
    a=p.parse_args(argv);root=a.root.resolve()
    try:
        t,h=load(root)
        if a.cmd=='transition':
            if not a.actor.strip() or not a.reason.strip():raise ValueError('actor/reason required')
            transition(root,a,t,h);return 0
        e,inv,idx=validate(root,t)
        if a.cmd=='validate':
            if e: print('\n'.join(e),file=sys.stderr);print(f'FAIL: {len(e)} validation errors');return 1
            print('PASS: all registry structural and provenance checks');return 0
        text=report(root,t,e,inv,write=a.write)
        print(text);return 1 if e else 0
    except (OSError,ValueError,KeyError,TypeError) as ex:print(str(ex),file=sys.stderr);return 2
if __name__=='__main__':sys.exit(main())
