"""Register and execute a E2 computation. Use unique IDs, immutable inputs and output directories."""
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
rid,mode,model,*parents=sys.argv[1:]
assert mode in ('first','alternate','evaluate')
evaluation=mode=='evaluate'
task='T016' if evaluation else 'T015'
script='src/evaluate.py' if evaluation else 'src/freeze.py'
assert model in ('A0','A1','A2') and (not evaluation or model=='A2')
ids=[f'DS-20261227-{i:03}' for i in [19,22]+([25,26,27,6] if evaluation else [25+int(model[-1])])]
runs={r['run_id']:r for r in rows('runs')}
assert len(parents)=={'first':0,'alternate':1,'evaluate':6}[mode]
for i,k in enumerate(parents):
    r=runs[k]
    assert r['status']=='succeeded' and sha(r['plan_path'])==r['plan_sha256']
    assert r['model_id']==('A'+str(i%3) if evaluation else model)
    assert r['notes']==('alternate' if i>=3 else 'first')
    assert r['config_sha256']==sha('configs/P1.json')
    if i>=3:assert r['parent_run_id']==parents[i-3]

assert not any(x['run_id']==rid for x in rows('runs'))
assert any(x['task_id']==task and x['status']=='in_progress' for x in rows('tasks'))
assert any(x['gate_id']=='G3' and x['status']=='accepted' for x in rows('gates'))
ds={x['dataset_id']:x for x in rows('datasets')}
for i in ids:assert ds[i]['status']=='qa_passed' and sha(ds[i]['path'])==ds[i]['sha256']
commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
assert not subprocess.check_output(['git','status','--porcelain','--','src','configs/P1.json','tools/e2_run.py'])
d=P('results/runs')/rid
d.mkdir(parents=True)
shutil.copyfile('configs/P1.json',d/'config.json')
env=platform.platform()+' '+sys.version+'\n'+subprocess.check_output([sys.executable,'-m','pip','freeze'],text=True)
(d/'env.txt').write_text(env,encoding='utf8')
r=dict(run_id=rid,task_id=task,status='running',data_class='real',experiment_id='E0',scope_id='DaAn-Wanhua',dataset_ids=';'.join(ids),code_commit=commit,command='python '+' '.join(sys.argv),started_at=now(),notes='Deterministic data QA, no random seed or optimization')
def bind(k,name):
    r[k+'_path']=(d/name).as_posix()
    r[k+'_sha256']=sha(d/name)
bind('config','config.json')
bind('env','env.txt')
r.update(experiment_id='E2',data_class='real_modeled',model_id='A0;A1;A2' if evaluation else model,
         scenario_ids='REF_A2' if evaluation else model,objective_id='B3',k=3,
         seed='' if evaluation else 42,notes=mode,parent_run_id=';'.join(parents))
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
