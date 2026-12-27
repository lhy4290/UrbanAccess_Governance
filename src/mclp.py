"""B3 exact-K binary maximum coverage with fixed existing service."""
import time,warnings
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import csr_matrix,eye,hstack,vstack

def solve(weights,existing,coverage,k,options,exclude=None):
    w=np.asarray(weights,dtype=float)
    b=np.asarray(existing,dtype=float)
    a=np.asarray(coverage,dtype=float)
    n,j=a.shape
    if not (w.shape==b.shape==(n,) and np.isfinite(w).all() and (w>=0).all()
            and np.isin(a,[0,1]).all() and np.isin(b,[0,1]).all()
            and isinstance(k,int) and 0<=k<=j):
        raise ValueError('invalid B3 inputs or insufficient sites')
    # y <= b + Ax and Ax <= degree*y, y >= b. Enforces union even for zero weights.
    ax=csr_matrix(a)
    rows=[hstack([-ax,eye(n)]),hstack([ax,-eye(n).multiply(a.sum(axis=1)[:,None])]),
          csr_matrix(np.r_[np.ones(j),np.zeros(n)])]
    lo=np.r_[np.full(2*n,-np.inf),k]
    hi=np.r_[b,np.zeros(n),k]
    if exclude is not None:
        if len(set(exclude))!=k or any(i<0 or i>=j for i in exclude):raise ValueError('bad exclusion')
        row=np.zeros(j+n)
        row[list(exclude)]=1
        rows.append(csr_matrix(row))
        lo=np.r_[lo,-np.inf]
        hi=np.r_[hi,k-1]
    start=time.perf_counter()
    with warnings.catch_warnings(record=True) as messages:
        warnings.simplefilter('always')
        r=milp(np.r_[np.zeros(j),-w],integrality=np.ones(j+n),bounds=Bounds(np.r_[np.zeros(j),b],1),
               constraints=LinearConstraint(vstack(rows),lo,hi),options=dict(options))
    result=dict(status=r.status,message=r.message,seconds=time.perf_counter()-start,
                gap=r.mip_gap,bound=None if r.mip_dual_bound is None else -r.mip_dual_bound,
                warnings=[str(x.message) for x in messages])
    if r.x is not None:
        selected=np.flatnonzero(r.x[:j]>.5)
        union=(b+a[:,selected].sum(axis=1))>0
        assert len(selected)==k and np.array_equal(union,r.x[j:]>.5)
        assert abs(w@union+r.fun)<1e-5
        result.update(selected=selected.tolist(),covered=union.tolist(),value=float(w@union))
    return result
