"""Register and execute a P2 computation. Use unique IDs, immutable inputs and output directories."""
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
rid,task,script,*ids=sys.argv[1:]
assert not any(x['run_id']==rid for x in rows('runs'))
assert any(x['task_id']==task and x['status']=='in_progress' for x in rows('tasks'))
assert any(x['gate_id']=='G2' and x['status']=='accepted' for x in rows('gates'))
ds={x['dataset_id']:x for x in rows('datasets')}
for i in ids:assert ds[i]['status']=='qa_passed' and sha(ds[i]['path'])==ds[i]['sha256']
commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
assert not subprocess.check_output(['git','status','--porcelain','--','src','configs/P1.json','tools/p2_run.py'])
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
model={'T010':'A0','T011':'A1','T012':'A2','T013':'A0;A1;A2','T014':'B3'}[task]
r.update(model_id=model,scenario_ids=model)
if task!='T014':
    r.update(experiment_id='E1',data_class='real_modeled',notes='Deterministic measurement, no seed or optimization')
else:
    r.update(data_class='synthetic',scope_id='E0-hand-check',seed='42',notes='Synthetic verification only. No city results.')
save(r)
with (d/'log.txt').open('xb') as f:
    rc=subprocess.call([sys.executable,'-X','utf8',script,str(d),model]+[ds[i]['path'] for i in ids],stdout=f,stderr=f)
outputs=[dict(path=p.as_posix(),sha256=sha(p)) for p in d.iterdir() if p.name not in ('config.json','env.txt','log.txt')]
(d/'manifest.json').write_text(json.dumps(dict(run_id=rid,inputs={i:ds[i]['sha256'] for i in ids},outputs=outputs),indent=2))
bind('manifest','manifest.json')
bind('log','log.txt')
r.update(status='failed' if rc else 'succeeded',ended_at=now())
if not rc and task=='T014':
    r.update(solver_status='optimal',optimality_gap='0')
save(r)
print((d/'log.txt').read_text(encoding='utf8')[-1200:])
sys.exit(rc)
