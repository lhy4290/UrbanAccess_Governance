"""v3 E1-R. Coverage by existing clinics only, for each model and time limit, in whole people units."""
import json,sys
from pathlib import Path
import numpy as np
from holdout import groups
from sets import load,reach,save,straight,walk
from travel import read

def reconcile(rows,reference):
    """Compare with the v2 table. Counts must be equal, not close."""
    old={(x['model'],x['area'],x['group'],x['threshold_min']):(float(x['covered']),float(x['denominator']),float(x['unreachable'])) for x in read(reference)}
    new={(m,a,g,str(t)):(c,n,u) for _,m,t,a,g,c,n,_,_,u in rows}
    return [[*k,*(old.get(k) or ('','','')),*(new.get(k) or ('','','')),int(old.get(k)==new.get(k))] for k in sorted(old.keys()|new.keys())]

def main(folder,version,demand,candidates,existing,nodes,edges,reference=None):
    d=Path(folder);cfg=json.loads((d/'config.json').read_text('utf8'));assert cfg['status']=='approved'
    orig,w,scale,fac,_=load(demand,candidates,existing);assert (w.sum(axis=0)==np.array(cfg['population'])*scale).all()
    metres={'straight':straight(orig,fac),'network':walk(nodes,edges,orig,fac)};district=[x['village'][:8] for x in orig];rows=[]
    for name,m in cfg['models'].items():
        x=metres[m['distance']];alive=np.repeat(np.isfinite(x).any(axis=1),2)
        for t in cfg['access_minutes']:
            near=reach([x,x],m['speeds_kmh'],t).any(axis=1)
            rows+=[[version,name,t,*k,*v] for k,v in groups(w,near,alive,district,scale).items()]
    save(d/'coverage.csv','version model minutes area group covered denominator ratio uncovered unreachable'.split(),rows)
    full=[[version,r[1],r[2],int(r[5]==r[6])] for r in rows if r[3:5]==['all','all']]
    save(d/'saturation.csv','version model minutes everyone_covered'.split(),full);bad=0
    if reference:
        table=reconcile(rows,reference);bad=sum(not r[-1] for r in table)
        save(d/'reconcile.csv','model area group minutes v2_covered v2_denominator v2_unreachable v3_covered v3_denominator v3_unreachable equal'.split(),table)
    (d/'qa.json').write_text(json.dumps(dict(version=version,origins=len(orig),clinics=len(fac),compared_with_v2=bool(reference),differences=bad),indent=2))

if __name__=='__main__':main(*sys.argv[1:])
