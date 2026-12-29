"""v3 E3. Score frozen plans and complete optimal sets in one scenario. Nothing is selected here.

The enumerated optimum is only a comparison bound and is cross-checked with the solver.
"""
import hashlib,json,sys
from pathlib import Path
import numpy as np
from sets import K,check,gains,load,position,reach,reduce,save,straight,walk,within

def frozen(items):
    """Load files whose bytes still match the hash recorded when they were frozen."""
    out=[]
    for x in items:
        raw=Path(x['path']).read_bytes()
        if hashlib.sha256(raw).hexdigest()!=x['sha256']:raise ValueError('frozen file changed: '+x['path'])
        out.append((x,raw))
    return out

def regrets(g,total,mask,limits):
    """Smallest and largest regret in a set, in pp, and how many members stay within each limit."""
    loss=int(g.max())-g[mask]
    return [int(mask.sum()),100*int(loss.min())/total,100*int(loss.max())/total,*[int((within(g,total,x)&mask).sum()) for x in limits]]

def groups(w,near_any,alive,districts,scale):
    """Coverage by district and age. Unreachable people stay in the denominator."""
    out={}
    age=np.arange(w.size)%2;v=w.ravel();where=np.repeat(districts,2)
    for area in ('all',*sorted(set(districts))):
        for name,a in (('all',None),('adult',0),('older',1)):
            m=((where==area)|(area=='all'))&((age==a)|(a is None));den=int(v[m].sum());num=int(v[m&near_any].sum())
            out[area,name]=[num/scale,den/scale,num/den,(den-num)/scale,int(v[m&~alive].sum())/scale]
    return out

def distances(scenario,orig,sites,nodes,edges):
    """One matrix per age group. Only the older group loses the dropped way types."""
    if scenario.get('distance')=='straight':return [straight(orig,sites)]*2
    base=walk(nodes,edges,orig,sites)
    return [base,walk(nodes,edges,orig,sites,tuple(scenario['older_drop'])) if scenario.get('older_drop') else base]

def score(w,scale,metres,nfac,scenario,plans,sets,ids,districts,limits,options):
    """plans: id -> site IDs. sets: name -> boolean mask over all triples."""
    near=reach(metres,scenario['speeds_kmh'],scenario['minutes']);total=int(w.sum());n=len(ids)
    have=near[:,:nfac].any(axis=1);fixed,mass,a=reduce(w,have,near[:,nfac:]);g=gains(mass,a);best=int(g.max())
    solver=check(mass,a,best,options)
    finite=np.stack([np.isfinite(m) for m in metres],axis=1).reshape(-1,metres[0].shape[1])
    summary=[];detail=[]
    for name,sites in [('B0',[]),*plans.items()]:
        cols=[ids.index(s) for s in sites];assert len(set(cols)) in (0,K)
        pick=list(range(nfac))+[nfac+c for c in cols];cover=near[:,pick].any(axis=1);got=int(w.ravel()[cover].sum())
        if cols:assert got==fixed+int(g[position(cols,n)])
        table=groups(w,cover,finite[:,pick].any(axis=1),districts,scale);loss=fixed+best-got
        summary.append([name,got/scale,got/total,table['all','adult'][2],table['all','older'][2],100*(table['all','adult'][2]-table['all','older'][2]),min(table[x,'older'][2] for x in set(districts)),loss/scale if cols else '',100*loss/total if cols else ''])
        detail+=[[name,*key,*v] for key,v in table.items()]
    bounds=[[name,*regrets(g,total,m,limits)] for name,m in sets.items()]
    return dict(best=(fixed+best)/scale,solver=solver,summary=summary,detail=detail,bounds=bounds)

def main(folder,scenario_id,version,demand,candidates,existing,nodes,edges):
    d=Path(folder);cfg=json.loads((d/'config.json').read_text('utf8'));assert cfg['status']=='approved'
    s=next(x for x in cfg['scenarios'] if x['id']==scenario_id)
    lock=json.loads((d/'frozen.json').read_text('utf8'));assert lock['plans'] and lock['sets'],'nothing is frozen'
    orig,w,scale,fac,cand=load(demand,candidates,existing)
    if s.get('existing_sites')=='pilot_only':fac=[x for x in fac if x['scope']=='pilot']
    ids=[x['id'] for x in cand];size=len(ids)*(len(ids)-1)*(len(ids)-2)//6
    assert (w.sum(axis=0)==np.array(cfg['population'])*scale).all() and len(ids)==cfg['candidates']
    plans={x['id']:json.loads(raw)['sites'] for x,raw in frozen(lock['plans'])}
    sets={}
    for x,_ in frozen([x for x in lock['sets'] if x['version']==version]):
        sets[x['model']]=np.unpackbits(np.load(x['path']),count=size).astype(bool)
    assert sets
    metres=distances(s,orig,fac+cand,nodes,edges)
    r=score(w,scale,metres,len(fac),s,plans,sets,ids,[x['village'][:8] for x in orig],cfg['regret_limits_pp'],cfg['solver'])
    tag=[scenario_id,s['role'],version]
    save(d/'scores.csv','scenario role version plan covered ratio adult older age_gap_pp worst_district_older regret_people regret_pp'.split(),[tag+x for x in r['summary']])
    save(d/'groups.csv','scenario role version plan area group covered denominator ratio uncovered unreachable'.split(),[tag+x for x in r['detail']])
    save(d/'bounds.csv',['scenario','role','version','set','members','min_regret_pp','max_regret_pp',*['within_'+x for x in cfg['regret_limits_pp']]],[tag+x for x in r['bounds']])
    cut=[]
    if s.get('older_drop'):
        lost=np.isfinite(metres[0]).any(axis=1)&~np.isfinite(metres[1]).any(axis=1)
        cut=[[x['village'],int(w[i,1])/scale] for i,x in enumerate(orig) if lost[i]]
    (d/'qa.json').write_text(json.dumps(dict(scenario=s,version=version,oracle=r['best'],solver=r['solver'],origins_losing_every_route=cut),indent=2))

if __name__=='__main__':main(*sys.argv[1:])
