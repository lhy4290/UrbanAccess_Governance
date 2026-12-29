"""T083. Build the offline v3 platform from registered files only.

python -X utf8 tools/v3_site.py OUTPUT_FOLDER

Writes index.html, style.css, app.js, data.js and site.json. Nothing is selected or optimized here. Reach patterns let the
page score any three sites; the build stops unless they reproduce every registered v3 score and village value.
"""
import concurrent.futures,csv,hashlib,json,re,shutil,sys
from pathlib import Path
sys.path[:0]=['src']
import numpy as np
import shapely
from holdout import distances
from sets import load,reach

R='results/runs/RUN-20261229-'
CONFIG,LOCK='configs/V3.json','configs/V3_frozen.json'
NAMES='portfolio/decision/data.js'  # v2 page data, hash recorded but not a registered file: village name labels only, no values
SHAPES='results/runs/RUN-20261227-001/population.csv'
TABLES={'coverage':[R+'002/coverage.csv',R+'003/coverage.csv'],'sets':[R+'005/sets.csv',R+'006/sets.csv'],'relations':[R+'005/relations.csv',R+'006/relations.csv'],
 'bounds':['docs/T080/bounds.csv'],'scores':['docs/T080/scores.csv'],'rq':['docs/T080/rq3_rq4.csv'],'verdicts':['docs/T080/verdicts.csv']}
VILLAGES={'P':R+'039/villages.csv','R':R+'040/villages.csv'}
DEMAND={'P':'DS-20261227-019','R':'DS-20261229-001'}
SHARED=['DS-20261227-022','DS-20261227-020','DS-20261227-011','DS-20261227-012']
SOURCE=Path('dashboard/v3')
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rows(p):
    with open(p,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def number(x):
    try:return float(x) if '.' in x or 'e' in x else int(x)
    except ValueError:return x

def inputs():
    data={r['dataset_id']:r for r in rows('control/datasets.csv')}
    paths={v:[data[x]['path'] for x in [DEMAND[v],*SHARED]] for v in 'PR'}
    known={r['path']:r['sha256'] for r in [*data.values(),*rows('control/evidence.csv')] if r['status'] in ('qa_passed','verified')}
    plans=[x['path'] for x in json.loads(Path(LOCK).read_text('utf8'))['plans']]
    used=sorted({*sum(paths.values(),[]),*sum(TABLES.values(),[]),*VILLAGES.values(),CONFIG,LOCK,SHAPES})
    for p in used:assert known.get(p)==sha(p),'not registered or changed: '+p
    for x in json.loads(Path(LOCK).read_text('utf8'))['plans']:assert sha(x['path'])==x['sha256'],x['path']
    return paths,{p:sha(p) for p in [*used,*plans,NAMES]}

def patterns(version,paths,names,plans):
    """Per scenario: people already covered by village and age, and merged candidate patterns for the rest."""
    cfg=json.loads(Path(CONFIG).read_text('utf8'));demand,cand_file,fac_file,nodes,edges=paths
    orig,w,scale,fac,cand=load(demand,cand_file,fac_file);ids=[x['id'] for x in cand];n=len(fac)
    group=np.array([2*names.index(x['village'])+a for x in orig for a in (0,1)]);mass=w.ravel();size=2*len(names);sums=lambda m:np.bincount(group[m],mass[m],size).astype(np.int64)
    score={(x['scenario'],x['plan']):x for x in rows(TABLES['scores'][0]) if x['version']==version}
    seen={(x['scenario'],x['plan'],x['village'],x['group']):float(x['covered']) for x in rows(VILLAGES[version])};out={};metres={};checked=0
    for s in cfg['scenarios']:
        kind=(s.get('distance'),tuple(s.get('older_drop',())))
        if kind not in metres:metres[kind]=distances(s,orig,fac+cand,nodes,edges)
        near=reach(metres[kind],s['speeds_kmh'],s['minutes']);keep=[i for i,x in enumerate(fac) if s.get('existing_sites')!='pilot_only' or x['scope']=='pilot']
        have=near[:,keep].any(axis=1);a=near[:,n:];rest=np.flatnonzero(~have&a.any(axis=1));base=sums(have)
        key=np.column_stack([group[rest].astype('>u2').view(np.uint8).reshape(-1,2),np.packbits(a[rest],axis=1)])
        unique,inverse=np.unique(key,axis=0,return_inverse=True);people=np.bincount(inverse.ravel(),mass[rest],len(unique)).astype(np.int64)
        packed=[[int(k[0])*256+int(k[1]),int(m),bytes(k[2:]).hex()] for k,m in zip(unique,people)];bits=np.unpackbits(unique[:,2:],axis=1,count=len(ids)).astype(bool)
        for name,sites in plans.items():
            hit=bits[:,[ids.index(x) for x in sites]].any(axis=1);got=base+np.bincount(unique[hit][:,0].astype(int)*256+unique[hit][:,1],people[hit],size).astype(np.int64)
            assert got.sum()/scale==float(score[s['id'],name]['covered']),(version,s['id'],name)
            for i,v in enumerate(names):
                for k,age in enumerate(('adult','older')):assert got[2*i+k]/scale==seen[s['id'],name,v,age];checked+=1
        out[s['id']]=dict(base=base.tolist(),rest=packed)
    return dict(scale=scale,total=sums(np.ones(len(mass),bool)).tolist(),scenarios=out),checked

def main(folder):
    paths,hashes=inputs();cfg=json.loads(Path(CONFIG).read_text('utf8'));lock=json.loads(Path(LOCK).read_text('utf8'))
    raw=Path(NAMES).read_text('utf8');label={k:v['name'] for k,v in json.loads(raw[8:raw.rindex('}')+1])['v'].items()}
    shapes={x['village']:shapely.from_wkt(x['wkt_3826']) for x in rows(SHAPES)};names=sorted(shapes);assert set(names)<=set(label)
    plans=[dict(x,sites=json.loads(Path(x['path']).read_text('utf8'))['sites']) for x in lock['plans']];sites={'B0':[],**{x['id']:x['sites'] for x in plans}}
    with concurrent.futures.ProcessPoolExecutor(2) as pool:
        jobs={v:pool.submit(patterns,v,paths[v],names,sites) for v in 'PR'};reach_={};checked=0
        for v,j in jobs.items():reach_[v],c=j.result();checked+=c
    x0,y0,x1,y1=shapely.total_bounds(list(shapes.values()));point=lambda x,y:[round(float(x)-x0,1),round(y1-float(y),1)]
    def path(g):
        return ''.join('M'+'L'.join('%g,%g'%tuple(point(*c)) for c in ring.coords[:-1])+'Z' for poly in getattr(g,'geoms',[g]) for ring in [poly.exterior,*poly.interiors])
    at={x['village']:point(x['x'],x['y']) for x in rows(paths['P'][0])}
    runs=[r for r in rows('control/runs.csv') if r['run_id'].startswith('RUN-20261229-') and r['status']=='succeeded']
    where={(x['version'],x['scenario']):x['run_id'] for x in rows(TABLES['scores'][0])}
    claims=[{k:c[k] for k in ('claim_id','claim_text','limitations','evidence_ids','run_ids')} for c in rows('control/claims.csv') if c['status']=='verified' and 'CL-032'<=c['claim_id']<='CL-039']
    english=json.loads((SOURCE/'claims_en.json').read_text('utf8'));digits=lambda t:sorted(re.findall(r'\d[\d,.]*\d',t))
    for c in claims:
        c['en'],c['limit_en']=english[c['claim_id']];assert digits(c['en'])==digits(c['claim_text']),c['claim_id']
    need={e for c in claims for e in c['evidence_ids'].split(';')}
    data=dict(villages=[dict(id=v,name=label[v],path=path(shapes[v]),at=at[v]) for v in names],size=[round(x1-x0),round(y1-y0)],
        candidates=[[x['id'],*point(x['x'],x['y'])] for x in sorted(rows(paths['P'][1]),key=lambda x:int(x['id']))],
        clinics=[point(x['x'],x['y']) for x in rows(paths['P'][2]) if x['scope']=='pilot' and x['status'] in ('included','unreachable')],
        scenarios=cfg['scenarios'],plans=plans,reach=reach_,where={f'{v}/{s}':r for (v,s),r in where.items()},
        **{k:[{a:number(b) for a,b in x.items()} for f in fs for x in rows(f)] for k,fs in TABLES.items()},claims=claims,
        evidence=[{k:e[k] for k in ('evidence_id','path','sha256','description')} for e in rows('control/evidence.csv') if e['evidence_id'] in need],
        runs=[{k:r[k] for k in ('run_id','task_id','code_commit','command','dataset_ids','config_sha256')} for r in runs])
    out=Path(folder);out.mkdir(parents=True,exist_ok=True)
    for f in ('index.html','style.css','app.js'):shutil.copyfile(SOURCE/f,out/f)
    (out/'data.js').write_text('window.D='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf8',newline='\n')
    (out/'site.json').write_text(json.dumps(dict(note='Generated by tools/v3_site.py. Registered files only.',village_values_checked=checked,scores_checked=2*len(cfg['scenarios'])*len(sites),inputs=hashes,
        sources={p.as_posix():sha(p) for p in (SOURCE/f for f in ('app.js','claims_en.json','index.html','style.css'))},files={f:sha(out/f) for f in ('index.html','style.css','app.js','data.js')}),indent=2),encoding='utf8',newline='\n')
    print(checked,'village values and',2*len(cfg['scenarios'])*len(sites),'scores reproduced;',round((out/'data.js').stat().st_size/1e6,2),'MB')

if __name__=='__main__':main(sys.argv[1])
