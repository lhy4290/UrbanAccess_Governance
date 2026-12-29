"""v3 T082. Covered people by village and age for every frozen plan and scenario. Reporting only, nothing is selected."""
import json,sys
from pathlib import Path
import numpy as np
from holdout import frozen
from sets import AGES,load,reach,save,straight,walk

def main(folder,_,version,demand,candidates,existing,nodes,edges):
    d=Path(folder);cfg=json.loads((d/'config.json').read_text('utf8'));assert cfg['status']=='approved'
    lock=json.loads((d/'frozen.json').read_text('utf8'));plans={'B0':[],**{x['id']:json.loads(raw)['sites'] for x,raw in frozen(lock['plans'])}}
    orig,w,scale,fac,cand=load(demand,candidates,existing);assert (w.sum(axis=0)==np.array(cfg['population'])*scale).all()
    ids=[x['id'] for x in cand];nf=len(fac);names=sorted({x['village'] for x in orig});at=np.array([names.index(x['village']) for x in orig])
    metres={('straight',''):straight(orig,fac+cand),('network',''):walk(nodes,edges,orig,fac+cand)};rows=[]
    for s in cfg['scenarios']:
        kind=s.get('distance','network');drop=tuple(s.get('older_drop',()))
        if drop and (kind,drop) not in metres:metres[kind,drop]=walk(nodes,edges,orig,fac+cand,drop)
        near=reach([metres[kind,''],metres[kind,drop or '']],s['speeds_kmh'],s['minutes'])
        keep=[i for i,x in enumerate(fac) if s.get('existing_sites')!='pilot_only' or x['scope']=='pilot']
        for plan,sites in plans.items():
            hit=near[:,keep+[nf+ids.index(x) for x in sites]].any(axis=1).reshape(-1,2)
            for a,age in enumerate(AGES):
                num=np.zeros(len(names),dtype=np.int64);den=num.copy();np.add.at(den,at,w[:,a]);np.add.at(num,at,w[:,a]*hit[:,a])
                rows+=[[version,s['id'],plan,v,age,num[i]/scale,den[i]/scale] for i,v in enumerate(names)]
    save(d/'villages.csv','version scenario plan village group covered denominator'.split(),rows)
    (d/'qa.json').write_text(json.dumps(dict(version=version,villages=len(names),scenarios=len(cfg['scenarios']),plans=len(plans),rows=len(rows)),indent=2))

if __name__=='__main__':main(*sys.argv[1:])
