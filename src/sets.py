"""v3 E2-A. Complete optimal sets for exactly three new sites, from integer weights.

Every triple is scored, in lexicographic order of numeric candidate ID. A mask over that order is the
membership list, and the first member is the T1 plan. Existing v2 modules are reused, not changed.
"""
import csv,hashlib,json,math,sys
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial.distance import cdist
from mclp import solve
from travel import read

AGES=('adult','older')
K=3

def load(demand,candidates,existing):
    """Origins, integer weights (origin x age), weight scale, existing sites, candidates in ID order."""
    orig=read(demand);cand=sorted(read(candidates),key=lambda x:int(x['id']))
    assert len({x['id'] for x in cand})==len(cand) and all(x['cost']=='1' for x in cand)
    scaled='adult_units' in orig[0]
    w=np.array([[int(x[g+('_units' if scaled else '')]) for g in AGES] for x in orig],dtype=np.int64)
    assert (w>=0).all()
    fac=[x for x in read(existing) if x['status'] in ('included','unreachable')]
    return orig,w,10000 if scaled else 1,fac,[dict(x,node=x['id'],distance_m=0) for x in cand]

def walk(nodes,edges,orig,sites,drop=()):
    """Network metres, origin x site. Dropped highway types go before parallel edges are merged."""
    idx={x['node']:i for i,x in enumerate(read(nodes))};m={}
    for e in read(edges):
        if e['highway'] in drop:continue
        assert e['oneway_foot'] in ('','no')
        i,j=idx[e['u']],idx[e['v']]
        m[i,j]=m[j,i]=min(float(e['m']),m.get((i,j),math.inf))
    i,j=zip(*m);graph=csr_matrix((list(m.values()),(i,j)),shape=(len(idx),)*2)
    at=np.array([idx.get(x['node'],-1) for x in orig]);link=np.array([float(x['distance_m']) for x in orig])
    out=np.full((len(orig),len(sites)),np.inf);cache={}
    for c,s in enumerate(sites):
        if s['node'] not in idx:continue
        if s['node'] not in cache:cache[s['node']]=dijkstra(graph,indices=idx[s['node']])[at]
        out[:,c]=cache[s['node']]+link+float(s['distance_m'])
    out[at<0]=np.inf
    return out

def straight(orig,sites):
    xy=lambda rows:[[float(x['x']),float(x['y'])] for x in rows]
    return cdist(xy(orig),xy(sites))

def reach(metres,speeds_kmh,minutes):
    """metres is one matrix per age group. Rows of the result are origin 1 adult, origin 1 older, origin 2 adult..."""
    assert len(metres)==len(speeds_kmh)==len(AGES)
    return np.stack([m<=minutes*(v*1000/60) for m,v in zip(metres,speeds_kmh)],axis=1).reshape(-1,metres[0].shape[1])

def reduce(weights,covered,near):
    """People already covered, then weights and patterns of the rest with identical rows merged."""
    w=np.asarray(weights,dtype=np.int64).ravel();open_=~covered
    packed,inv=np.unique(np.packbits(near[open_],axis=1),axis=0,return_inverse=True)
    mass=np.zeros(len(packed),dtype=np.int64);np.add.at(mass,inv.ravel(),w[open_])
    return int(w[covered].sum()),mass,np.unpackbits(packed,axis=1,count=near.shape[1]).astype(bool)

def gains(mass,near):
    """New people covered by every triple i<j<k, by inclusion-exclusion. Exact below 2**53."""
    assert int(mass.sum())<2**53
    a=near.astype(float);n=a.shape[1];wa=a*mass[:,None].astype(float);one=wa.sum(axis=0);two=wa.T@a
    out=np.empty(math.comb(n,K),dtype=np.int64);at=0
    for i in range(n-2):
        rows=near[:,i];three=wa[rows][:,i+1:].T@a[rows][:,i+1:]
        j,k=np.triu_indices(n-i-1,1);p,q=j+i+1,k+i+1
        g=one[i]+one[p]+one[q]-two[i,p]-two[i,q]-two[p,q]+three[j,k]
        out[at:at+len(g)]=g;at+=len(g)
    assert at==len(out)
    return out

def triple(rank,n):
    """Column numbers of the triple at this position in the lexicographic order."""
    for i in range(n):
        size=math.comb(n-i-1,2)
        if rank<size:break
        rank-=size
    for j in range(i+1,n):
        if rank<n-j-1:return i,j,j+1+int(rank)
        rank-=n-j-1
    raise IndexError(rank)

def position(columns,n):
    i,j,k=sorted(columns);assert 0<=i<j<k<n
    return sum(math.comb(n-x-1,2) for x in range(i))+sum(n-x-1 for x in range(i+1,j))+k-j-1

def within(g,total,pp='0'):
    """Triples no more than pp percentage points of the population below the best. Integer comparison."""
    f=Fraction(pp);assert f>=0
    return (int(g.max())-g)*(100*f.denominator)<=f.numerator*int(total)

def check(mass,near,best,options):
    """Independent solver value for the same problem."""
    r=solve(mass,np.zeros(len(mass)),near,K,options)
    assert r['status']==0 and r['gap']==0 and round(r['value'])==best,(r['status'],r.get('value'),best)
    return {k:r[k] for k in ('status','gap','bound','value','seconds','message')}

def main(folder,version,demand,candidates,existing,nodes,edges):
    from evaluate import geography
    d=Path(folder);cfg=json.loads((d/'config.json').read_text('utf8'));assert cfg['status']=='approved'
    orig,w,scale,fac,cand=load(demand,candidates,existing);ids=[x['id'] for x in cand];n=len(ids);total=int(w.sum())
    assert (w.sum(axis=0)==np.array(cfg['population'])*scale).all() and n==cfg['candidates']
    metres={'straight':straight(orig,fac+cand),'network':walk(nodes,edges,orig,fac+cand)}
    masks={};rows=[];plans=[];solver={}
    for minutes in cfg['design_minutes']:
        for name,m in cfg['models'].items():
            near=reach([metres[m['distance']]]*2,m['speeds_kmh'],minutes)
            fixed,mass,a=reduce(w,near[:,:len(fac)].any(axis=1),near[:,len(fac):]);g=gains(mass,a);best=int(g.max())
            solver[f'{name}-{minutes}']=check(mass,a,best,cfg['solver'])
            key=(minutes,name);masks[key]=g==best;chosen=triple(int(np.argmax(masks[key])),n)
            near_counts=[int(within(g,total,x).sum()) for x in cfg['delta_pp']]
            rows.append([version,minutes,name,len(g),fixed/scale,best/scale,(fixed+best)/total,int(masks[key].sum()),*near_counts])
            np.save(d/f'members_{name}_{minutes}.npy',np.packbits(masks[key]))
            if minutes==cfg['primary_minutes']:
                plan=dict(id=f'T1-{version}-{name}',rule='T1',version=version,model=name,sites=[ids[c] for c in chosen],covered=(fixed+best)/scale,set_size=rows[-1][7],config_sha256=hashlib.sha256((d/'config.json').read_bytes()).hexdigest())
                (d/f'plan_{name}.json').write_text(json.dumps(plan,indent=2));plans.append(plan)
                if masks[key].sum()<=100000:save(d/f'members_{name}.csv',['site1','site2','site3'],([ids[c] for c in triple(int(r),n)] for r in np.flatnonzero(masks[key])))
    save(d/'sets.csv',['version','minutes','model','feasible','existing_covered','best_gain','best_ratio','optimal_sets',*['near_'+x for x in cfg['delta_pp']]],rows)
    pairs=[]
    for minutes in cfg['design_minutes']:
        names=list(cfg['models'])
        for i,x in enumerate(names):
            for y in names[i+1:]:
                a,b=masks[minutes,x],masks[minutes,y];both=int((a&b).sum())
                pairs.append([version,minutes,x,y,both,int(both==b.sum()),int(both==a.sum())])
        common=int(np.logical_and.reduce([masks[minutes,x] for x in names]).sum());pairs.append([version,minutes,'all','all',common,'',''])
    save(d/'relations.csv',['version','minutes','model1','model2','common','second_inside_first','first_inside_second'],pairs)
    xy={x['id']:[float(x['x']),float(x['y'])] for x in cand};geo=[]
    for i,p in enumerate(plans):
        for q in plans[i+1:]:
            x,y=set(p['sites']),set(q['sites']);geo.append([p['id'],q['id'],len(x&y),len(x&y)/len(x|y),*geography([xy[s] for s in p['sites']],[xy[s] for s in q['sites']])])
    save(d/'distance.csv','plan1 plan2 shared jaccard matched_mean_m matched_max_m nearest_2_to_1_m nearest_1_to_2_m'.split(),geo)
    (d/'qa.json').write_text(json.dumps(dict(version=version,origins=len(orig),scale=scale,solver=solver,plans=plans),indent=2))

def save(path,header,rows):
    with open(path,'w',encoding='utf8',newline='') as f:
        out=csv.writer(f);out.writerow(header);out.writerows(rows)

if __name__=='__main__':main(*sys.argv[1:])
