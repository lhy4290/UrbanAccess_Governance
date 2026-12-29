"""T081. Two checks on the v3 runs.

independent  Recompute plan coverage in H1-H7 with networkx (one multi-source search per plan) instead of the project's matrices.
replay       Re-execute every v3 run from its saved config and inputs into OUTPUT_FOLDER, then compare with the recorded outputs.

python -X utf8 tools/v3_verify.py independent
python -X utf8 tools/v3_verify.py replay OUTPUT_FOLDER        (use a clean clone, with data/raw restored)
"""
import csv,hashlib,json,shutil,subprocess,sys
from concurrent.futures import ProcessPoolExecutor,ThreadPoolExecutor
from pathlib import Path
RUNS=Path('results/runs')
def read(p):
    with open(p,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def data(i):return next(x['path'] for x in read('control/datasets.csv') if x['dataset_id']==i)
def v3():return [r for r in read('control/runs.csv') if r['run_id'].startswith('RUN-20261229-') and r['status']=='succeeded']

def search(job):
    """People covered per scenario for one plan and one demand version."""
    import networkx as nx
    version,plan,sites=job;cfg=json.loads(Path('configs/V3.json').read_text('utf8'));cases=[s for s in cfg['scenarios'] if s['role']=='reserved']
    demand=read(data('DS-20261227-019' if version=='P' else 'DS-20261229-001'));clinics=[x for x in read(data('DS-20261227-020')) if x['status']=='included'];dist={}
    for cut in (False,True):
        g=nx.Graph()
        for e in read(data('DS-20261227-012')):
            if cut and e['highway']=='steps':continue
            m=float(e['m'])
            if not g.has_edge(e['u'],e['v']) or m<g[e['u']][e['v']]['weight']:g.add_edge(e['u'],e['v'],weight=m)
        for i,(node,m) in enumerate([(x['node'],float(x['distance_m'])) for x in clinics]+[(s,0.) for s in sites]):
            if node in g:g.add_edge('hub',('door',i),weight=0);g.add_edge(('door',i),node,weight=m)
        dist[cut]=nx.single_source_dijkstra_path_length(g,'hub',cutoff=1400)
    out=[]
    for s in cases:
        got=[0,0]
        for x in demand:
            for a,name in enumerate(('adult','older')):
                far=dist[bool(s.get('older_drop')) and a==1].get(x['node'],float('inf'))+float(x['distance_m'])
                if far<=s['minutes']*(s['speeds_kmh'][a]*1000/60):got[a]+=int(x[name+('' if version=='P' else '_units')])
        out.append((version,s['id'],plan,*[v/(1 if version=='P' else 10000) for v in got]))
    return out

def independent():
    lock=json.loads(Path('configs/V3_frozen.json').read_text('utf8'))['plans'];plans=[(x['id'],json.loads(Path(x['path']).read_text())['sites']) for x in lock]+[('B0',[])]
    saved={}
    for r in v3():
        if r['experiment_id']!='E3-H':continue
        for x in read(RUNS/r['run_id']/'groups.csv'):
            if x['area']=='all' and x['group']!='all':saved[x['version'],x['scenario'],x['plan'],x['group']]=float(x['covered'])
    with ProcessPoolExecutor(8) as pool:rows=[x for part in pool.map(search,[(v,p,s) for v in 'PR' for p,s in plans]) for x in part]
    bad=[x for x in rows if abs(saved[(*x[:3],'adult')]-x[3])>1e-6 or abs(saved[(*x[:3],'older')]-x[4])>1e-6];assert 2*len(rows)==len(saved)
    print('independent coverage values',len(saved),'different',2*len(bad) if bad else 0);print(*bad[:5],sep='\n');return not bad

def clean(x):
    """Solver wall time is the only field allowed to differ."""
    return {k:clean(v) for k,v in x.items() if k!='seconds'} if isinstance(x,dict) else [clean(v) for v in x] if isinstance(x,list) else x

def again(r,out):
    src=RUNS/r['run_id'];d=out/r['run_id'];d.mkdir(parents=True);manifest=json.loads((src/'manifest.json').read_text());shutil.copyfile(src/'config.json',d/'config.json')
    if (src/'frozen.json').exists():shutil.copyfile(src/'frozen.json',d/'frozen.json')
    what=r['scenario_ids'];version=r['notes'][-1];sys.path.insert(0,'tools');import v3_run
    script,_,_,scoring=v3_run.job(json.loads((src/'config.json').read_text('utf8')),what)
    args=([what] if scoring else [])+([] if what=='coords' else [version])+[data(i) for i in r['dataset_ids'].split(';')]
    if what=='first':args+=[str(RUNS/i/'plan.json') for i in r['parent_run_id'].split(';')]
    rc=subprocess.run([sys.executable,'-X','utf8',script,str(d),*args],capture_output=True).returncode;res=[]
    for o in manifest['outputs']:
        name=Path(o['path']).name;new=d/name
        same='bytes' if new.is_file() and sha(new)==o['sha256'] else 'except time' if name=='qa.json' and new.is_file() and clean(json.loads(new.read_text()))==clean(json.loads((src/name).read_text())) else 'DIFFERENT'
        res.append(dict(run_id=r['run_id'],job=what,version=version,exit_code=rc,file=name,result=same))
    return res

def replay(out):
    out=Path(out);out.mkdir(parents=True)
    with ThreadPoolExecutor(6) as pool:rows=[x for part in pool.map(lambda r:again(r,out),v3()) for x in part]
    with open(out/'replay.csv','w',encoding='utf8',newline='') as f:w=csv.DictWriter(f,rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
    count={k:sum(x['result']==k for x in rows) for k in ('bytes','except time','DIFFERENT')};print('runs',len({x['run_id'] for x in rows}),'files',len(rows),count);return not count['DIFFERENT']

if __name__=='__main__':
    if sys.argv[1:]==['independent']:ok=independent()
    elif len(sys.argv)==3 and sys.argv[1]=='replay':ok=replay(sys.argv[2])
    else:sys.exit(__doc__)
    sys.exit(not ok)
