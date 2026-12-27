"""E2 frozen nominal solutions. Never rank tied alternatives on reference outcomes."""
import sys,json,hashlib
from pathlib import Path
import numpy as np
from travel import read
from mclp import solve

def inputs(demand,candidates,times):
    origins=read(demand)
    sites=read(candidates)
    ids=[x['id'] for x in sites]
    assert len(ids)==len(set(ids))==282 and ids==sorted(ids,key=int)
    assert all(x['cost']=='1' for x in sites)
    values=read(times)
    index={(x['village'],x['kind'],x['site']):[float(x['adult_min']),float(x['older_min'])] for x in values}
    existing=sorted({x['site'] for x in values if x['kind']=='existing'})
    assert len(existing)==261 and len(values)==len(index)==len(origins)*(len(ids)+len(existing))
    w=np.array([[int(x['adult']),int(x['older'])] for x in origins]).flatten()
    def matrix(kind,keys):
        return np.array([[index[x['village'],kind,k] for k in keys] for x in origins]).transpose(0,2,1).reshape(len(w),-1)
    return w,matrix('existing',existing).min(axis=1),matrix('candidate',ids),ids,origins,sites

def main(folder,model,demand,candidates,times,parent=None):
    d=Path(folder)
    cfg=json.loads((d/'config.json').read_text(encoding='utf8'))
    opt=cfg['solver']
    threshold=cfg['threshold_min']
    k=cfg['primary_k']
    assert k==3 and threshold==15
    w,b,a,ids,origins,sites=inputs(demand,candidates,times)
    exclude=None
    if parent:
        first=json.loads(Path(parent).read_text())
        exclude=[ids.index(x) for x in first['sites']]
    r=solve(w,b<=threshold,a<=threshold,k,{key:opt[key] for key in ('time_limit','threads','random_seed','mip_rel_gap','mip_abs_gap')},exclude)
    print(json.dumps(r))
    status={0:'optimal',1:'timeout',2:'infeasible'}.get(r['status'],'failed')
    selected=[ids[i] for i in r.get('selected',[])]
    plan=dict(id='PLAN-'+d.name[4:],model=model,role='alternate' if parent else 'first',sites=selected,status=status,
              gap=r['gap'],bound=r['bound'],covered=r.get('value'),existing=int(w[b<=threshold].sum()),population=int(w.sum()),
              config_sha256=hashlib.sha256((d/'config.json').read_bytes()).hexdigest(),excluded=first['id'] if parent else None)
    (d/'plan.json').write_text(json.dumps(plan,indent=2))
    print(plan)
    if status!='optimal':raise RuntimeError(status)
    assert r['gap']==0 and r['value']==r['bound'] and len(set(selected))==k
    if parent:assert set(selected)!=set(first['sites'])
if __name__=='__main__':main(*sys.argv[1:])
