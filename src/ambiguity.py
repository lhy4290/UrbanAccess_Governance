"""v3 E2-A, T076. How much do tied optima differ when judged by the other nominal models?

Design-stage models only. Sets are rebuilt from the inputs, so this also repeats the enumeration.
"""
import json,sys
from pathlib import Path
import numpy as np
from evaluate import geography
from holdout import regrets
from sets import gains,load,reach,reduce,save,straight,triple,walk

def main(folder,version,demand,candidates,existing,nodes,edges):
    d=Path(folder);cfg=json.loads((d/'config.json').read_text('utf8'));assert cfg['status']=='approved'
    orig,w,scale,fac,cand=load(demand,candidates,existing);total=int(w.sum());n=len(cand);ids=[x['id'] for x in cand]
    assert (w.sum(axis=0)==np.array(cfg['population'])*scale).all() and n==cfg['candidates']
    metres={'straight':straight(orig,fac+cand),'network':walk(nodes,edges,orig,fac+cand)};bounds=[];plans=[];size=[];uses=[]
    for minutes in cfg['design_minutes']:
        g={}
        for name,m in cfg['models'].items():
            near=reach([metres[m['distance']]]*2,m['speeds_kmh'],minutes);_,mass,a=reduce(w,near[:,:len(fac)].any(axis=1),near[:,len(fac):]);g[name]=gains(mass,a)
        for name in g:
            mask=g[name]==g[name].max();first=int(np.argmax(mask))
            for judge in g:
                loss=100*int(g[judge].max()-g[judge][first])/total
                bounds.append([version,minutes,name,judge,*regrets(g[judge],total,mask,cfg['regret_limits_pp']),loss])
            if minutes==cfg['primary_minutes']:
                columns=triple(first,n);plans.append((name,columns));size.append((name,mask))
                if mask.sum()<=100000:
                    count=np.bincount(np.ravel([triple(int(r),n) for r in np.flatnonzero(mask)]),minlength=n)
                    uses+=[[version,name,ids[c],int(count[c]),count[c]/int(mask.sum())] for c in np.argsort(-count,kind='stable') if count[c]]
    save(d/'bounds.csv',['version','minutes','set','judged_by','members','min_regret_pp','max_regret_pp',*['within_'+x for x in cfg['regret_limits_pp']],'t1_regret_pp'],bounds)
    save(d/'site_use.csv','version set site members_using_it share'.split(),uses)
    xy=np.array([[float(x['x']),float(x['y'])] for x in cand]);near_rows=[]
    for name,c in plans:
        for other,mask in size:
            if mask.sum()>1000:continue
            best=min((geography(xy[list(c)],xy[list(triple(int(r),n))])[0],int(r)) for r in np.flatnonzero(mask))
            near_rows.append([version,name,other,best[0],*[ids[k] for k in triple(best[1],n)]])
    save(d/'nearest_member.csv','version t1_plan set mean_distance_m site1 site2 site3'.split(),near_rows)
    (d/'qa.json').write_text(json.dumps(dict(version=version,sizes={k:int(m.sum()) for k,m in size},t1={k:[ids[i] for i in c] for k,c in plans}),indent=2))

if __name__=='__main__':main(*sys.argv[1:])
