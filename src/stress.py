"""T018. Only the comparator is optimized; evaluation never chooses sites."""
import csv,json,sys,hashlib
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from travel import read
from mclp import solve
from measure import summarize

def proxy_matrix(nodes,edges,orig,sites):
    idx={x['node']:i for i,x in enumerate(read(nodes))}
    lengths={}
    for x in read(edges):
        i,j=idx[x['u']],idx[x['v']]
        lengths[i,j]=lengths[j,i]=min(float(x['m']),lengths.get((i,j),np.inf))
    i,j=zip(*lengths)
    graph=csr_matrix((list(lengths.values()),(i,j)),shape=(len(idx),)*2)
    at=np.array([idx.get(x['node'],-1) for x in orig])
    link=np.array([float(x['distance_m']) for x in orig])
    mat=np.full((len(orig),len(sites)),np.inf)
    for col,x in enumerate(sites):
        if not x['node']:continue
        mat[:,col]=dijkstra(graph,indices=idx[x['node']])[at]+link+float(x['distance_m'])
    mat[at<0,:]=np.inf
    return mat

def main(folder,scenario,dem,cand,times,existing,*args):
    d=Path(folder)
    cfg=json.loads((d/'config.json').read_text(encoding='utf8'))
    change=cfg['heldout'][scenario]
    plans=[]
    for f,lock in zip(args[-3:],cfg['fixed'],strict=True):
        assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==lock['sha256']
        a=json.loads(Path(f).read_text())
        assert a['sites']==lock['sites'] and a['role']=='first'
        plans.append(a)
    candidates=read(cand)
    ids=[x['id'] for x in candidates]
    assert len(ids)==282 and sorted(ids,key=int)==ids
    fac=[x for x in read(existing) if x['status'] in ('included','unreachable') and ('existing_sites' not in change or x['scope']=='pilot')]
    sites=fac+[dict(x,node=x['id'],distance_m=0) for x in candidates]
    scale=1
    if 'allocation' in change:
        nodes,edges,proxy=args[:3]
        orig=read(proxy)
        scale=cfg['proxy']['scale']
        weights=np.array([[int(x['adult_units']),int(x['older_units'])] for x in orig],dtype=np.int64)
        metres=proxy_matrix(nodes,edges,orig,sites)
    else:
        orig=read(dem)
        weights=np.array([[int(x['adult']),int(x['older'])] for x in orig],dtype=np.int64)
        lookup={(x['village'],x['kind'],x['site']):float(x['metres']) for x in read(times)}
        metres=np.array([[lookup[o['village'],'existing' if i<len(fac) else 'candidate',x['id']] for i,x in enumerate(sites)] for o in orig])
    assert weights.sum(axis=0).tolist()==[271482*scale,116147*scale]
    threshold=change.get('minutes',cfg['threshold_min'])
    speeds=np.array([4.8,change.get('older_kmh',3.)])*1000/60
    b=metres[:,:len(fac)].min(axis=1)
    a=metres[:,len(fac):]
    covered=(b[:,None]<=threshold*speeds).ravel()
    reach=(a[:,None,:]<=threshold*speeds[None,:,None]).reshape(-1,len(ids))
    # Aggregate identical uncovered patterns, conserving integer weights exactly.
    patterns,inv=np.unique(reach[~covered],axis=0,return_inverse=True)
    mass=np.zeros(len(patterns),dtype=np.int64)
    np.add.at(mass,inv.ravel(),weights.ravel()[~covered])
    fixed=int(weights.ravel()[covered].sum())
    opt=cfg['solver']
    oracle=solve(np.r_[fixed,mass],np.r_[1,np.zeros(len(mass))],
                 np.vstack([np.zeros(len(ids)),patterns]),3,
                 {k:opt[k] for k in ('time_limit','threads','random_seed','mip_rel_gap','mip_abs_gap')})
    print(oracle)
    status={0:'optimal',1:'timeout',2:'infeasible'}.get(oracle['status'],'failed')
    bundle=dict(id='SET-'+d.name[4:],fixed=cfg['fixed'],status=status,gap=oracle['gap'],oracle=oracle,scenario=scenario,scale=scale)
    (d/'plan.json').write_text(json.dumps(bundle,indent=2))
    if status!='optimal':raise RuntimeError(status)
    assert oracle['gap']==0 and abs(oracle['bound']-oracle['value'])<1e-5
    optimum=round(oracle['value'])
    districts=np.repeat([x['village'][:8] for x in orig],2)
    age=np.arange(weights.size)%2
    rows=[]
    summary=[]
    for label,selected in [('B0',[])]+[(x['model'],x['sites']) for x in plans]+[('oracle',[ids[i] for i in oracle['selected']])]:
        dist=np.minimum(b,a[:,[ids.index(k) for k in selected]].min(axis=1)) if selected else b
        mins=(dist[:,None]/speeds).ravel()
        metrics={}
        for area in ['all','63000030','63000070']:
            for g,group in enumerate(['adult','older','all']):
                mask=((age==g)|(g==2)) & ((districts==area)|(area=='all'))
                stats=summarize([(float(t),int(w)) for t,w in zip(mins[mask],weights.ravel()[mask]) if w],threshold)
                metrics[area,group]=stats
                rows.append([scenario,label,area,group,*[v/scale if i in (0,1,3,4) else v for i,v in enumerate(stats)]])
        total=metrics['all','all'][0]
        if label=='oracle':assert total==optimum
        if label=='B0':assert total==fixed
        assert total<=optimum
        adult,older=[metrics['all',g][2] for g in ['adult','older']]
        summary.append([scenario,label,total/scale,(total-fixed)/scale,metrics['all','all'][2],adult,older,100*(adult-older),min(metrics[k,'older'][2] for k in set(districts)),(optimum-total)/scale if selected else '',100*(optimum-total)/weights.sum() if selected else '',d.name])
    def save(name,head,rows):
        with (d/name).open('w',newline='') as f:
            w=csv.writer(f)
            w.writerow(head.split())
            w.writerows(rows)
    save('groups.csv','scenario plan area group covered denominator ratio uncovered unreachable median_min p90_min',rows)
    save('scores.csv','scenario plan covered gain ratio adult older age_gap_pp worst_district_older regret_people regret_pp oracle_run',summary)
    qa=dict(scenario=scenario,threshold=threshold,speeds=speeds.tolist(),origins=len(orig),facilities=len(fac),optimum=optimum/scale,scores=summary)
    (d/'qa.json').write_text(json.dumps(qa,indent=2))
    print(scenario,[(x[1],x[2],x[-2]) for x in summary])
if __name__=='__main__':main(*sys.argv[1:])
