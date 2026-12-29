"""v3 E2-R. Re-solve the three v2 first plans with the v2 inputs and compare them with the originals."""
import json,sys
from pathlib import Path
from freeze import inputs
from mclp import solve
from sets import K,save

def main(folder,version,demand,candidates,*files):
    assert version=='P' and len(files)==6
    d=Path(folder);cfg=json.loads((d/'config.json').read_text('utf8'));assert cfg['status']=='approved'
    t=cfg['primary_minutes'];plans=[];rows=[];reference=None
    for name,times,old in zip(cfg['models'],files[:3],files[3:],strict=True):
        w,b,a,ids,_,_=inputs(demand,candidates,times);v2=json.loads(Path(old).read_text());assert v2['model']==name
        r=solve(w,b<=t,a<=t,K,cfg['solver']);sites=[ids[i] for i in r.get('selected',[])]
        optimal=r['status']==0 and r['gap']==0 and r['value']==r['bound']
        plans.append(dict(id='REPLAY-'+name,model=name,sites=sites,covered=r.get('value'),gap=r['gap'],optimal=optimal))
        reference=(w,b,a,ids);rows.append([name,int(optimal),int(sites==v2['sites']),v2['covered'],r.get('value'),int(w[b<=t].sum()),v2['existing']])
    w,b,a,ids=reference;score=[int(w[(b<=t)|(a[:,[ids.index(s) for s in p['sites']]]<=t).any(axis=1)].sum()) for p in plans]  # last model is A2
    save(d/'replay.csv','model optimal same_sites_as_v2 v2_covered v3_covered v3_existing v2_existing covered_under_A2 regret_pp_under_A2'.split(),[[*r,s,100*(score[2]-s)/int(w.sum())] for r,s in zip(rows,score)])
    pairs=[]
    for i,p in enumerate(plans):
        for q in plans[i+1:]:x,y=set(p['sites']),set(q['sites']);pairs.append([p['model'],q['model'],len(x&y),len(x&y)/len(x|y)])
    save(d/'overlap.csv','model1 model2 shared jaccard'.split(),pairs)
    (d/'plan.json').write_text(json.dumps(dict(id='REPLAY-'+d.name[4:],plans=plans),indent=2))
    if not all(p['optimal'] for p in plans):raise RuntimeError('not proven optimal')

if __name__=='__main__':main(*sys.argv[1:])
