"""T014 synthetic verification, no real city data."""
from mclp import solve
from pathlib import Path
import json,sys,itertools
import numpy as np

def verify(opt):
    cases=[]
    for w,b,a in [([7,5,4,3],[1,0,0,0],[[1,0,0],[1,1,0],[0,1,1],[0,0,1]]),
                  ([10,0,8],[1,0,0],[[0,1,1],[1,0,1],[0,0,0]]),
                  ([2,2],[0,0],[[1,1,0],[0,0,1]])]:
        for k in range(4):
            brute=max(sum(weight for weight,served,row in zip(w,b,a) if served or any(row[i] for i in choice)) for choice in itertools.combinations(range(3),k))
            r=solve(w,b,a,k,opt)
            assert r['status']==0 and r['value']==r['bound']==brute and r['gap']==0
            cases.append(dict(k=k,expected=brute,**r))
    assert [x['value'] for x in cases[:4]]==[7,16,19,19]
    alt=solve(w,b,a,1,opt,cases[9]['selected'])
    assert alt['status']==0 and alt['selected']!=cases[9]['selected'] and alt['value']==2
    try:solve(w,b,a,4,opt)
    except ValueError:pass
    else:raise AssertionError('invalid K')
    return dict(synthetic=True,cases=cases,tie=alt)

if __name__=='__main__':
    d=Path(sys.argv[1])
    cfg=json.loads((d/'config.json').read_text(encoding='utf8'))['solver']
    report=verify({k:cfg[k] for k in ('time_limit','threads','random_seed','mip_abs_gap','mip_rel_gap')})
    (d/'qa.json').write_text(json.dumps(report,indent=2))
    print(json.dumps(report))
