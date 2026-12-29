"""T069. Read-only check of the v2 baseline against raw snapshots and the legacy figure values.

Run from the repository root: python -X utf8 tools/v3_reconcile.py [--root PATH] [--json FILE]
Data preparation is replayed in a temporary folder. Nothing is registered, and no plan or v3 scenario is evaluated.
"""
import argparse,collections,csv,hashlib,json,math,re,statistics,subprocess,sys,tempfile,unicodedata
from pathlib import Path

CODE=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(CODE/'src'))
OBS='updates/urbanaccess_v3.0/planning/legacy_observations.csv'
RUN='results/runs/RUN-20261227-{:03}'
RAW='data/raw/S{0:03}/DS-20261227-{0:03}/'

def sha(path):
    with open(path,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(path,enc='utf-8-sig'):
    with open(path,encoding=enc,newline='') as f:return list(csv.DictReader(f))

class Report:
    def __init__(self):self.rows=[]
    def check(self,key,label,expected,actual):
        same=math.isclose(expected,actual,abs_tol=1e-9) if isinstance(expected,float) else expected==actual
        self.rows.append(dict(id=key,check=label,expected=expected,actual=actual,ok=bool(same)))

def hashes(root,rep):
    data=[r for r in read(root/'control/datasets.csv') if r['path']]
    bad=[r['dataset_id'] for r in data if not (root/r['path']).is_file() or sha(root/r['path'])!=r['sha256']]
    rep.check('H1',f'{len(data)} registered dataset files match SHA-256',[],bad)
    bad=[]
    for n in range(1,33):
        folder=root/RUN.format(n)
        for o in json.loads((folder/'manifest.json').read_text('utf8'))['outputs']:
            if not (root/o['path']).is_file() or sha(root/o['path'])!=o['sha256']:bad.append(o['path'])
    rep.check('H2','outputs of runs 001-032 match their manifests',[],bad)

def replay(root,rep):
    """Rebuild population, demand, facilities, grid and candidates from the same inputs."""
    pop=root/RUN.format(1)/'population.csv'
    jobs=[('population.py',1,[root/(RAW.format(1)+'source.csv'),root/(RAW.format(2)+'source.zip')],['population.csv']),
          ('sites.py',9,[pop,root/RUN.format(8)/'reviewed.csv',root/RUN.format(5)/'nodes.csv'],
           ['demand.csv','existing.csv','grid.csv','candidates.csv'])]
    for script,n,args,names in jobs:
        with tempfile.TemporaryDirectory() as tmp:
            old=root/RUN.format(n)
            (Path(tmp)/'config.json').write_bytes((old/'config.json').read_bytes())
            r=subprocess.run([sys.executable,'-X','utf8',str(CODE/'src'/script),tmp,*map(str,args)],capture_output=True,text=True,encoding='utf8')
            for name in names:
                new=Path(tmp)/name
                rep.check(f'R{n}',f'{name} rebuilt by {script} is byte-identical',sha(old/name),sha(new) if r.returncode==0 and new.exists() else r.stderr[-200:])

def population(root,rep):
    totals=collections.Counter()
    names={}
    with open(root/(RAW.format(1)+'source.csv'),encoding='cp950',newline='') as f:
        for x in csv.reader(f):
            if len(x)<107 or x[:2]!=['114','6'] or x[4]!='計' or len(x[2])!=11 or x[2][:8] not in ('63000030','63000070'):continue
            names[x[2]]=x[3]
            for k,v in zip(('minor','adult','older'),(x[6:24],x[24:71],x[71:])):totals[k]+=sum(map(int,v))
            totals['all']+=int(x[5])
    dem=read(root/RUN.format(9)/'demand.csv')
    rep.check('P1','villages: raw file and demand table',len(names),len(dem))
    rep.check('P2','18-64 residents: raw and demand table',totals['adult'],sum(int(r['adult']) for r in dem))
    rep.check('P3','65+ residents: raw and demand table',totals['older'],sum(int(r['older']) for r in dem))
    rep.check('P4','three age bands add up to the published total',totals['all'],totals['minor']+totals['adult']+totals['older'])
    return dem,names

def crs(root,rep,dem):
    import shapely
    shapes=[shapely.from_wkt(r['wkt_3826']) for r in read(root/RUN.format(1)/'population.csv')]
    rep.check('C1','valid village polygons',89,sum(s.is_valid for s in shapes))
    rep.check('C2','demand points inside their own village polygon',89,
              sum(s.covers(shapely.Point(float(r['x']),float(r['y']))) for s,r in zip(shapes,dem)))
    # Catches a wrong projection or unit. It cannot detect a small datum shift.
    import numpy as np,pyproj
    back=pyproj.Transformer.from_crs(3826,3824,always_xy=True).transform
    flat=sum(s.area for s in shapes)
    true=0
    for s in shapes:
        ring=shapely.transform(s,lambda c:np.column_stack(back(c[:,0],c[:,1])))
        true+=abs(pyproj.Geod(ellps='GRS80').geometry_area_perimeter(ring)[0])
    rep.check('C3','projected and ellipsoidal pilot areas agree within 0.05%',True,abs(flat/true-1)<5e-4)
    return round(flat/1e6,3)

def network(root,rep,dem):
    """Explain every location that has no route, using connected components of the walking graph."""
    nodes=read(root/RUN.format(5)/'nodes.csv')
    part={r['node']:r['weak_component'] for r in nodes}
    size=collections.Counter(part.values())
    main,_=size.most_common(1)[0]
    pts=[(float(r['x3826']),float(r['y3826'])) for r in nodes if r['weak_component']==main]
    out=[]
    def look(kind,name,node,x,y):
        if node and part[node]==main:return
        gap=min(math.dist(p,(float(x),float(y))) for p in pts)
        out.append(dict(kind=kind,id=name,fragment_nodes=size[part[node]] if node else 0,metres_to_main_network=round(gap,1)))
    for r in dem:look('village',r['village'],r['node'],r['x'],r['y'])
    for r in read(root/RUN.format(9)/'existing.csv'):
        if r['status'] in ('included','unreachable'):look('clinic '+r['scope'],r['id'],r['node'],r['x'],r['y'])
    for r in read(root/RUN.format(9)/'candidates.csv'):look('candidate',r['id'],r['id'],r['x'],r['y'])
    v=sum(o['kind']=='village' for o in out)
    s=len(out)-v
    rep.check('A4','disconnected villages and sites account for all unreachable A1 pairs',1434,v*(261+282)+s*(89-v))
    return out

def clinics(root,rep):
    def norm(s):return re.sub(r'\s+','',unicodedata.normalize('NFKC',s).replace('台','臺'))
    ok=set()
    with open(root/(RAW.format(4)+'source.csv'),encoding='utf-8-sig',newline='') as f:
        rows=list(csv.reader(f))[1:]
    seen=collections.Counter(x[0] for x in rows if x)
    for x in rows:
        if not x or not norm(x[4]).startswith(('臺北市大安區','臺北市萬華區')):continue
        if x[6]!='4' or x[2] not in ('一般診所（醫務室）','西醫診所','專科診所'):continue
        if x[9] and x[9]<='20261227' or x[13]>'20261227' or seen[x[0]]!=1:continue
        if {'不分科','家醫科','家庭醫學科','一般科'}&set(x[8].split(',')):ok.add(x[0])
    fac=read(root/RUN.format(9)/'existing.csv')
    pilot={r['id']:r['status'] for r in fac if r['scope']=='pilot'}
    rep.check('F1','eligible pilot clinics recounted from the raw NHIA roster',95,len(ok))
    rep.check('F2','same clinic IDs in the facility table',True,ok==set(pilot))
    rep.check('F3','pilot clinics located and connected',93,sum(s=='included' for s in pilot.values()))
    rep.check('F4','pilot clinics without a location',['3501195690','4001020028'],sorted(k for k,s in pilot.items() if s!='included'))
    rep.check('F5','clinics outside the pilot by status',dict(included=167,outside_buffer=91,no_coord=25,unreachable=1),
              dict(collections.Counter(r['status'] for r in fac if r['scope']!='pilot')))

def candidates(root,rep):
    from mclp import solve
    sites=read(root/RUN.format(9)/'candidates.csv')
    grid=collections.Counter(r['status'] for r in read(root/RUN.format(9)/'grid.csv'))
    rep.check('K1','unique candidates in numeric ID order',282,
              len({s['id'] for s in sites}) if [s['id'] for s in sites]==sorted((s['id'] for s in sites),key=int) else 0)
    rep.check('K2','candidate costs',['1'],sorted({s['cost'] for s in sites}))
    rep.check('K3','grid cells by status',dict(too_far=16,eligible=282,existing=2),dict(grid))
    opt=dict(time_limit=30,threads=1,random_seed=42,mip_rel_gap=0,mip_abs_gap=0)
    toy=solve([5,1],[0,0],[[1,0,0,0],[0,0,0,0]],3,opt)
    rep.check('K4','toy model opens exactly 3 sites although 1 is enough',3,len(toy['selected']))
    plans=[json.loads((root/RUN.format(n)/'plan.json').read_text('utf8')) for n in range(17,23)]
    rep.check('K5','sites in the six frozen plans',[3]*6,[len(set(p['sites'])) for p in plans])
    return plans

def access(root,rep,dem):
    near={}
    inf=collections.Counter()
    for m,n in (('A0',12),('A1',13),('A2',14)):
        rows=read(root/RUN.format(n)/'times.csv')
        near[m]=collections.defaultdict(lambda:[math.inf,math.inf])
        for r in rows:
            d=float(r['metres'])
            inf[m]+=math.isinf(d)
            if r['kind']=='existing':
                v=near[m][r['village']]
                v[0]=min(v[0],float(r['adult_min']));v[1]=min(v[1],float(r['older_min']))
        if m=='A1':ref=[r['metres'] for r in rows]
        if m=='A2':rep.check('A1','A1 and A2 use the same network distances',True,ref==[r['metres'] for r in rows])
    rep.check('A2','unreachable pairs in A0, A1, A2',[0,1434,1434],[inf[m] for m in near])
    w={r['village']:(int(r['adult']),int(r['older'])) for r in dem}
    cut=sorted(v for v,t in near['A1'].items() if math.isinf(t[0]))
    rep.check('A3','residents with no network route, kept in the denominator',9983,sum(sum(w[v]) for v in cut))
    covered={m:[sum(w[v][g] for v,t in near[m].items() if t[g]<=15) for g in (0,1)] for m in near}
    return covered,cut

def legacy(root,rep,dem,plans,covered):
    obs={r['observation_id']:r['printed_value'] for r in read(root/OBS)}
    rep.check('L00','observations listed',12,len(obs))
    N=387629
    fac=read(root/RUN.format(9)/'existing.csv')
    pilot=[r for r in fac if r['scope']=='pilot']
    rep.check('L01','villages',obs['L01'],str(len(dem)))
    rep.check('L02','registered adults',obs['L02'],str(sum(int(r['adult'])+int(r['older']) for r in dem)))
    rep.check('L03','candidate sites',obs['L03'],str(len(read(root/RUN.format(9)/'candidates.csv'))))
    rep.check('L04','located clinics',obs['L04'],f"{sum(r['status']=='included' for r in pilot)} of {len(pilot)}")
    rep.check('L05','65+ covered at 15 min, %',obs['L05'],';'.join(f'{100*covered[m][1]/116147:.2f}' for m in covered))
    rep.check('L06a','A0 all-adult coverage, %',obs['L06'],f"{100*sum(covered['A0'])/N:.2f}")
    rep.check('L06b','A0 covered count equals the denominator exactly',N,sum(covered['A0']))
    s=[set(p['sites']) for p in plans[:3]]
    rep.check('L07','Jaccard of first plans',[float(x) for x in obs['L07'].split(';')],[len(a&b)/len(a|b) for a,b in ((s[0],s[1]),(s[0],s[2]),(s[1],s[2]))])
    score=read(root/RUN.format(24)/'scores.csv')[1:4]
    best=max(int(r['covered']) for r in score)
    rep.check('L08','regret in the A2 reference, pp',[float(x) for x in obs['L08'].split(';')],[round(100*(best-int(r['covered']))/N,3) for r in score])
    hist=[[int(r[k]) for k in ('gain_A0','gain_A1','gain_A2','multiplicity')] for r in read(root/RUN.format(24)/'all_triples.csv')]
    top=[max(r[i] for r in hist) for i in range(3)]
    rep.check('L09a','plans enumerated: all C(282,3)',math.comb(282,3),sum(r[3] for r in hist))
    rep.check('L09b','plans optimal under all three models',int(obs['L09']),sum(r[3] for r in hist if r[:3]==top))
    rep.check('N1','optimal set sizes for A0, A1, A2',[3697960,39249,8],[sum(r[3] for r in hist if r[i]==top[i]) for i in range(3)])
    rep.check('N2','every A2 optimum is an A1 optimum, every A1 optimum an A0 optimum',True,
              all((r[2]!=top[2] or r[1]==top[1]) and (r[1]!=top[1] or r[0]==top[0]) for r in hist))
    cells=[read(root/RUN.format(n)/'scores.csv') for n in range(26,32)]
    mean=[statistics.mean(float(next(r for r in c if r['plan']==m)['regret_pp']) for c in cells) for m in ('A0','A1','A2')]
    rep.check('L10','mean regret over six historical scenarios, pp',[float(x) for x in obs['L10'].split(';')],[round(x,3) for x in mean])
    ten=[next(r for r in cells[2] if r['plan']==m) for m in ('A0','A1','A2')]
    rep.check('L11','65+ coverage at 10 min, %',obs['L11'],';'.join(f"{100*float(r['older']):.2f}" for r in ten))
    rep.check('L12','age gap at 10 min, pp',obs['L12'],';'.join(f"{float(r['age_gap_pp']):.2f}" for r in ten))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--root',type=Path,default=Path('.'))
    ap.add_argument('--json',type=Path)
    a=ap.parse_args()
    root=a.root.resolve()
    rep=Report()
    hashes(root,rep)
    replay(root,rep)
    dem,names=population(root,rep)
    area=crs(root,rep,dem)
    lost=network(root,rep,dem)
    clinics(root,rep)
    plans=candidates(root,rep)
    covered,cut=access(root,rep,dem)
    legacy(root,rep,dem,plans,covered)
    tags=collections.Counter(r['highway'] for r in read(root/RUN.format(5)/'edges.csv'))
    info=dict(pilot_km2=area,covered_15min=covered,disconnected=lost,no_route=[[v,names[v]] for v in cut],step_edges=tags['steps'],edges=sum(tags.values()))
    for r in rep.rows:print('ok  ' if r['ok'] else 'FAIL',r['id'],r['check'],'' if r['ok'] else f"| expected {r['expected']} got {r['actual']}")
    print(json.dumps(info,ensure_ascii=False))
    failed=[r['id'] for r in rep.rows if not r['ok']]
    print(f'{len(rep.rows)-len(failed)}/{len(rep.rows)} checks passed')
    if a.json:a.json.write_text(json.dumps(dict(checks=rep.rows,info=info),ensure_ascii=False,indent=1),encoding='utf8')
    return bool(failed)
if __name__=='__main__':sys.exit(main())
