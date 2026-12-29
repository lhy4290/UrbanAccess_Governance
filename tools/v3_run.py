"""Register and execute one v3 run. Refuses before the design lock (G8), and before G9 for reserved scenarios.

python -X utf8 tools/v3_run.py RUN-ID JOB VERSION [DEMAND_DATASET]
JOB      coords (R only, builds the demand file), access, first (P only), sets, ambiguity, villages, or a scenario ID from configs/V3.json
VERSION  P (village points, demand defaults to DS-20261227-019) or R (residential buildings, demand required)
"""
import contextlib,csv,datetime,hashlib,json,os,platform,shutil,subprocess,sys,time
from pathlib import Path
CONFIG='configs/V3.json'
FROZEN='configs/V3_frozen.json'  # written in T077: {plans:[{id,path,sha256}], sets:[{version,model,path,sha256}]}
D='DS-20261227-'
SHARED=[D+'022',D+'020',D+'011',D+'012']  # candidates, existing, nodes, edges
# job: script, task, experiment, needs G9
JOBS={'coords':('src/residential.py','T072','E0-R',False),'access':('src/access.py','T072','E1-R',False),
      'first':('src/first.py','T073','E2-R',False),'sets':('src/sets.py','T075','E2-A',False),
      'ambiguity':('src/ambiguity.py','T076','E2-A',False),
      'villages':('src/villages.py','T082','E3-R',True)}
V2_FIRST=['RUN-20261227-017','RUN-20261227-018','RUN-20261227-019']
CODE=['src','tools/v3_run.py',CONFIG,FROZEN]

def sha(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def table(root,name):
    with open(Path(root)/'control'/(name+'.csv'),encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

def job(cfg,what):
    """Script, task, experiment, and whether frozen plans and G9 are needed."""
    if what in JOBS:return JOBS[what]
    s=[x for x in cfg['scenarios'] if x['id']==what]
    if len(s)!=1:raise ValueError('unknown job '+what)
    if s[0]['role']=='reserved':return 'src/holdout.py','T079','E3-H',True
    return 'src/holdout.py','T078','E3-R',True

def inputs(what,version,demand=None):
    """Dataset IDs in the order the script expects them."""
    if version not in ('P','R') or (what,version) in (('coords','P'),('first','R')):raise ValueError(f'{what} does not apply to version {version}')
    if what=='coords':return [D+'005',D+'006',D+'011',D+'035']
    if version=='P':
        if demand not in (None,D+'019'):raise ValueError('version P uses '+D+'019')
        demand=D+'019'
    elif demand in (None,D+'019',D+'035'):raise ValueError('version R needs the demand file with coordinates')
    if what=='first':return [demand,D+'022',D+'025',D+'026',D+'027']
    return [demand,*SHARED]+([D+'028'] if (what,version)==('access','P') else [])

def blocks(root,what):
    """Every reason this job may not start. An empty list means it may."""
    root=Path(root);cfg=json.loads((root/CONFIG).read_text('utf8'));script,task,exp,scoring=job(cfg,what);out=[]
    if cfg['status']!='approved':out.append('config is not approved')
    if cfg['pending']:out.append('config has pending decisions')
    if not cfg['approval']:out.append('config has no approval record')
    evidence=table(root,'evidence')
    def locked(p):return (root/p).is_file() and any(x['path']==p and x['status']=='verified' and x['sha256']==sha(root/p) for x in evidence)
    if not locked(CONFIG):out.append('config is not locked as verified evidence')
    gates={x['gate_id']:x['status'] for x in table(root,'gates')}
    for g in ['G8']+(['G9'] if scoring else []):
        if gates.get(g)!='accepted':out.append(g+' is not accepted')
    if not any(x['task_id']==task and x['status']=='in_progress' for x in table(root,'tasks')):out.append(task+' is not in progress')
    if scoring:
        if not locked(FROZEN):return out+['plans and sets are not frozen']
        both=json.loads((root/FROZEN).read_text('utf8'));lock=both['plans']+both['sets']
        if not both['plans'] or not both['sets']:out.append('plans and sets are not frozen')
        out+=['frozen file changed: '+x['path'] for x in lock if not (root/x['path']).is_file() or sha(root/x['path'])!=x['sha256']]
    return out

def usable(ds,exp):
    """Only data preparation may read a raw snapshot, which is registered rather than QA-passed."""
    return ds['status']=='qa_passed' or (exp=='E0-R' and ds['kind']=='raw' and ds['status']=='registered')

@contextlib.contextmanager
def single(path='control/runs.lock',wait=60):
    """One writer at a time, so independent runs can go side by side."""
    end=time.monotonic()+wait
    while True:
        try:handle=os.open(path,os.O_CREAT|os.O_EXCL);break
        except (FileExistsError,PermissionError):
            if time.monotonic()>end:raise TimeoutError(path+' is held by another run')
            time.sleep(.1)
    try:yield
    finally:os.close(handle);os.remove(path)

def store(r):
    with single():write(r)

def write(r):
    p=Path('control/runs.csv')
    with p.open(encoding='utf8',newline='') as f:reader=csv.DictReader(f);fields=reader.fieldnames;data=[x for x in reader if x['run_id']!=r['run_id']]
    tmp=p.with_suffix('.tmp')
    with tmp.open('x',encoding='utf8',newline='') as f:out=csv.DictWriter(f,fields,lineterminator='\n' if b'\r\n' not in p.read_bytes()[:4000] else '\r\n');out.writeheader();out.writerows(data+[r])
    tmp.replace(p)

def main(rid,what,version,demand=None):
    why=blocks('.',what)
    if why:sys.exit('REFUSED '+what+': '+'; '.join(why))
    cfg=json.loads(Path(CONFIG).read_text('utf8'));script,task,exp,scoring=job(cfg,what);ids=inputs(what,version,demand)
    assert not any(x['run_id']==rid for x in table('.','runs'))
    ds={x['dataset_id']:x for x in table('.','datasets')}
    for i in ids:assert usable(ds[i],exp) and sha(ds[i]['path'])==ds[i]['sha256'],i
    if subprocess.check_output(['git','status','--porcelain','--',*CODE]):sys.exit('REFUSED: uncommitted code or config')
    d=Path('results/runs')/rid;d.mkdir(parents=True);shutil.copyfile(CONFIG,d/'config.json')
    if scoring:shutil.copyfile(FROZEN,d/'frozen.json')
    (d/'env.txt').write_text(platform.platform()+' '+sys.version+'\n'+subprocess.check_output([sys.executable,'-m','pip','freeze'],text=True),encoding='utf8')
    r=dict(run_id=rid,experiment_id=exp,task_id=task,status='running',data_class='real_modeled',model_id='A0;A1;A2',objective_id='B3',scope_id='DaAn-Wanhua',k=3,scenario_ids=what,
        dataset_ids=';'.join(ids),code_commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),command='python '+' '.join(sys.argv),seed=42,started_at=now(),notes='Demand version '+version)
    def bind(k,name):r[k+'_path']=(d/name).as_posix();r[k+'_sha256']=sha(d/name)
    bind('config','config.json');bind('env','env.txt')
    if scoring:r['plan_id']='V3-FROZEN';bind('plan','frozen.json')
    store(r)
    args=[str(d)]+([what] if scoring else [])+([] if what=='coords' else [version])+[ds[i]['path'] for i in ids]
    if what=='first':
        old={x['run_id']:x for x in table('.','runs')};r['parent_run_id']=';'.join(V2_FIRST)
        for i in V2_FIRST:assert sha(old[i]['plan_path'])==old[i]['plan_sha256'],i;args.append(old[i]['plan_path'])
    with (d/'log.txt').open('xb') as f:rc=subprocess.call([sys.executable,'-X','utf8',script,*args],stdout=f,stderr=f)
    outputs=[dict(path=p.as_posix(),sha256=sha(p)) for p in sorted(d.iterdir()) if p.name not in ('config.json','env.txt','log.txt')]
    (d/'manifest.json').write_text(json.dumps(dict(run_id=rid,inputs={i:ds[i]['sha256'] for i in ids},outputs=outputs),indent=2))
    bind('manifest','manifest.json');bind('log','log.txt')
    if what=='first' and (d/'plan.json').exists():bind('plan','plan.json');r['plan_id']=json.loads((d/'plan.json').read_text())['id']
    r.update(status='failed' if rc else 'succeeded',ended_at=now())
    if not rc and exp not in ('E0-R','E1-R'):r.update(solver_status='optimal',optimality_gap=0)
    store(r)
    print((d/'log.txt').read_text('utf8')[-1200:]);sys.exit(rc)

if __name__=='__main__':
    if len(sys.argv) not in (4,5):sys.exit(__doc__)
    main(*sys.argv[1:])
