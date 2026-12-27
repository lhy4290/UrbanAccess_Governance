"""Run from repository root, one writer. Use a new unused start number."""
import csv, sys, subprocess as sp, json, datetime, hashlib, shutil, traceback
from pathlib import Path as P

def sha(p): return hashlib.sha256(P(p).read_bytes()).hexdigest()
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def read(name):
    with open('control/'+name+'.csv',encoding='utf8') as f:
        return list(csv.DictReader(f))
def append(name,row):
    with open('control/'+name+'.csv','a',encoding='utf8',newline='') as f:
        csv.writer(f).writerow(row)
day=datetime.date.today().strftime('%Y%m%d')
def rid(n): return 'RUN-%s-%03d'%('20261227' if n<=33 else day,n)
def folder(n): return P('results/runs')/rid(n)
runs={r['run_id']:r for r in read('runs')}
ds={r['dataset_id']:r for r in read('datasets')}
commit=sp.check_output(['git','rev-parse','HEAD'],text=True).strip()
env=sys.version+'\n'+sp.check_output([sys.executable,'-m','pip','freeze'],text=True)
start=int(sys.argv[1])
assert not sp.call(['git','diff','--quiet','HEAD','--','src','tools/replay.py'])
assert start>33 and all(rid(i) not in runs and not folder(i).exists() for i in range(start,start+18))
for num,n in enumerate([11,12,13,14,15,*range(17,23),24,*range(26,32)],start):
    r=runs[rid(n)].copy()
    out=folder(num)
    d=out/'comparison'/rid(n)
    d.mkdir(parents=True)
    old=folder(n)
    shutil.copyfile(old/'config.json',d/'config.json')
    (out/'env.txt').write_text(env,encoding='utf8')
    t=now()
    ids=r['dataset_ids'].split(';')
    plans=list(range(17,23)) if n==24 else list(range(17,20)) if n>=26 else [n-3] if 20<=n<=22 else []
    script='routes' if n==11 else 'travel' if n<15 else 'measure' if n==15 else 'freeze' if n<24 else 'evaluate' if n==24 else 'stress'
    args=[] if n==11 else ['A2' if n==24 else r['scenario_ids']]
    cmd=['python','-s','src/'+script+'.py',str(d),*args,*[ds[i]['path'] for i in ids],*[str(folder(i)/'plan.json') for i in plans]]
    ok=False
    with open(out/'log.txt','w',encoding='utf8') as log:
        try:
            assert sha(d/'config.json')==r['config_sha256']
            for i in ids: assert sha(ds[i]['path'])==ds[i]['sha256']
            for i in plans: assert sha(folder(i)/'plan.json')==runs[rid(i)]['plan_sha256']
            sp.run([sys.executable,*cmd[1:]],stdout=log,stderr=sp.STDOUT,check=True)
            checks=list(old.glob('*.csv')) or [old/'plan.json']
            for p in checks:
                assert sha(p)==sha(d/p.name),p
                print('identical',p.name,file=log)
            ok=True
        except Exception: traceback.print_exc(file=log)
    status='succeeded' if ok else 'failed'
    manifest=dict(run_id=rid(num),inputs={i:ds[i]['sha256'] for i in ids},plans={rid(i):runs[rid(i)]['plan_sha256'] for i in plans},
                  outputs=[dict(path=p.as_posix(),sha256=sha(p)) for p in d.iterdir()])
    (out/'manifest.json').write_text(json.dumps(manifest,indent=2))
    r.update(run_id=rid(num),task_id='T020',status=status,code_commit=commit,started_at=t,ended_at=now(),parent_run_id=rid(n),
             command='python tools/replay.py '+str(start)+' -> '+sp.list2cmdline(cmd),notes='Isolated replay. Parent ID retained inside comparison for byte checks. See log.')
    if not ok:
        for k in ['solver_status','optimality_gap','plan_path','plan_id','plan_sha256']: r[k]=''
    for k,p in dict(manifest=out/'manifest.json',env=out/'env.txt',log=out/'log.txt',config=d/'config.json',plan=d/'plan.json').items():
        if k!='plan' or r['plan_id']:
            r[k+'_path']=p.as_posix()
            r[k+'_sha256']=sha(p)
    append('runs',r.values())
    append('events',['EVT-%06d'%(len(read('events'))+1),now(),'Supervisor','run',rid(num),'',status,'T020 replay of '+rid(n),r['manifest_path']])
    print(num,n,status,flush=True)
    if not ok:sys.exit(1)
