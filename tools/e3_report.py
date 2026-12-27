"""Register and execute an E3 computation. Use unique IDs, immutable inputs and output directories."""
import csv,sys,json,subprocess,hashlib,datetime,platform,shutil
from pathlib import Path as P
def sha(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def rows(n):
    with open('control/'+n+'.csv',encoding='utf8',newline='') as f:return list(csv.DictReader(f))
def save(r):
    p=P('control/runs.csv')
    data=[x for x in rows('runs') if x['run_id']!=r['run_id']]
    with p.open(encoding='utf8') as f:fields=next(csv.reader(f))
    tmp=p.with_suffix('.tmp')
    with tmp.open('x',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fields)
        w.writeheader()
        w.writerows(data+[r])
    tmp.replace(p)
rid,task=sys.argv[1:]
assert task in ('T018','T019')
model='summary' if task=='T018' else 'charts'
script='src/e3_report.py'
cfg=json.loads(P('configs/E3.json').read_text(encoding='utf8'))
assert sha('configs/E3.json')==next(x['sha256'] for x in rows('evidence') if x['evidence_id']=='EV-0038')
ids=[f'DS-20261227-{i:03}' for i in list(range(36,48)) + ([6,22,30,32,48] if task=='T019' else [])]
runs={r['run_id']:r for r in rows('runs')}
parents=[f'RUN-20261227-{i:03}' for i in range(26,32)]
for k in parents:
    assert runs[k]['status']=='succeeded' and sha(runs[k]['plan_path'])==runs[k]['plan_sha256']
for x in cfg['fixed']:assert sha(x['path'])==x['sha256']
assert not any(x['run_id']==rid for x in rows('runs'))
assert any(x['task_id']==task and x['status']=='in_progress' for x in rows('tasks'))
assert any(x['gate_id']=='G3' and x['status']=='accepted' for x in rows('gates'))
ds={x['dataset_id']:x for x in rows('datasets')}
for i in ids:assert ds[i]['status']=='qa_passed' and sha(ds[i]['path'])==ds[i]['sha256']
commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
assert not subprocess.check_output(['git','status','--porcelain','--','src','configs/E3.json','tools/e3_report.py'])
d=P('results/runs')/rid
d.mkdir(parents=True)
shutil.copyfile('configs/E3.json',d/'config.json')
env=platform.platform()+' '+sys.version+'\n'+subprocess.check_output([sys.executable,'-m','pip','freeze'],text=True)
(d/'env.txt').write_text(env,encoding='utf8')
r=dict(run_id=rid,task_id=task,status='running',data_class='real',experiment_id='E0',scope_id='DaAn-Wanhua',dataset_ids=';'.join(ids),code_commit=commit,command='python '+' '.join(sys.argv),started_at=now(),notes='Deterministic data QA, no random seed or optimization')
def bind(k,name):
    r[k+'_path']=(d/name).as_posix()
    r[k+'_sha256']=sha(d/name)
bind('config','config.json')
bind('env','env.txt')
r.update(experiment_id='E3',data_class='real_modeled',model_id='A0;A1;A2',scenario_ids=";".join(cfg["heldout"]),objective_id='B3',k=3,seed='',notes='Deterministic reporting, no solve. Gap refers to parent oracles.',parent_run_id=';'.join(parents))
save(r)
with (d/'log.txt').open('xb') as f:
    rc=subprocess.call([sys.executable,'-X','utf8',script,str(d),model]+[ds[i]['path'] for i in ids]+[runs[i]['plan_path'] for i in parents],stdout=f,stderr=f)
outputs=[dict(path=p.as_posix(),sha256=sha(p)) for p in d.iterdir() if p.name not in ('config.json','env.txt','log.txt')]
(d/'manifest.json').write_text(json.dumps(dict(run_id=rid,inputs={i:ds[i]['sha256'] for i in ids},plans={i:runs[i]['plan_sha256'] for i in parents},outputs=outputs),indent=2))
bind('manifest','manifest.json')
bind('log','log.txt')
r.update(status='failed' if rc else 'succeeded',ended_at=now())
if (d/'plan.json').exists():
    plan=json.loads((d/'plan.json').read_text())
    bind('plan','plan.json')
    r.update(plan_id=plan['id'],solver_status=plan['status'],optimality_gap=plan.get('gap',''))
    if plan['status'] in ('timeout','infeasible'):r['status']=plan['status']
save(r)
print((d/'log.txt').read_text(encoding='utf8')[-1200:])
sys.exit(rc)
