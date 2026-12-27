"""Synthetic E0 only. Each demand unit counts once."""
import sys,json,itertools,warnings
from pathlib import Path
from scipy.optimize import milp,Bounds,LinearConstraint
import numpy as np
d=Path(sys.argv[1])
cfg=json.loads((d/'config.json').read_text())['solver']
opt={k:cfg[k] for k in ('time_limit','threads','random_seed','mip_abs_gap','mip_rel_gap')}
checked=[]
def trace(f,event,arg):
    if f.f_code.co_name=='_highs_wrapper' and event=='return' and 'highs' in f.f_locals:
        h=f.f_locals['highs']
        checked.append({k:h.getOptionValue(k)[1] for k in opt})
    return trace if event=='call' and f.f_code.co_name=='_highs_wrapper' else None
weights=[7,5,4,3]
existing={0}
fac=[{0,1},{1,2},{2,3}]
results=[]
for k in (0,1,2,3):
    brute=max(sum(weights[i] for i in existing.union(*a)) for a in itertools.combinations(fac,k))
    constraints=[LinearConstraint([1,1,1,0,0,0,0],k,k)]
    for i in range(4):
        constraints.append(LinearConstraint([-int(i in a) for a in fac]+[int(i==j) for j in range(4)],-np.inf,int(i in existing)))
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter('always')
        sys.settrace(trace)
        try:
            res=milp([0,0,0]+[-i for i in weights],integrality=np.ones(7),bounds=Bounds(0,1),constraints=constraints,options=dict(opt))
        finally:sys.settrace(None)
        print(k,[str(x.message) for x in w],res.message,checked[-1:])
    assert checked[-1]==opt and res.success and res.mip_gap==0 and abs(-res.fun-brute)<1e-7
    assert round(sum(res.x[:3]))==k and brute==[7,16,19,19][k]
    results.append([k,brute,-res.fun,res.mip_gap])
assert len(checked)==4
(d/'qa.json').write_text(json.dumps(dict(synthetic=True,options=checked,results=results),indent=2))
