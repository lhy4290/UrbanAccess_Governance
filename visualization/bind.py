"""Audited projections of the frozen tables, with no optimization."""
from .cartography import *
from itertools import combinations
from statistics import mean
def bind(L):
    runs={r['run_id']:r for r in read('runs')}
    def plan(n):
        r=runs[f'RUN-20261227-{n:03}']
        assert r['status']=='succeeded' and sha(r['plan_path'])==r['plan_sha256']
        p=json.loads(Path(r['plan_path']).read_text())
        assert p['status']=='optimal' and p['gap']==0
        return p
    L.plans=[plan(n) for n in (17,18,19)]
    L.sets=[set(p['sites']) for p in L.plans]
    assert all(len(s)==3 and s<=L.candidates.keys() for s in L.sets)
    L.shared=set.intersection(*L.sets[1:])
    assert len(L.shared)==1 and len(set.union(*L.sets))==8
    L.cov={(r['model'],r['group']):r for r in rows(28) if r['area']=='all' and r['threshold_min']=='15'}
    L.times=[{r['village']:float(r['nearest_min']) for r in rows(29) if r['group']=='older' and r['model']==m} for m in models]
    for j,m in enumerate(models):
        for age,n in [('adult',271482),('older',116147),('all',387629)]:
            r=L.cov[m,age]
            assert int(r['denominator'])==n and np.isclose(float(r['ratio']),int(r['covered'])/n)
        assert L.times[j].keys()==L.v.keys()
        assert sum(int(r['older']) for r in rows(19) if L.times[j][r['village']]<=15)==int(L.cov[m,'older']['covered'])
    L.score=[r for r in rows(30) if r['role']=='first']
    assert [r['plan'] for r in L.score]==[p['id'] for p in L.plans]
    for r in L.score:
        assert np.isclose(float(r['regret_pp']),100*(int(L.score[2]['covered'])-int(r['covered']))/387629)
    L.ties=rows(32)
    assert all(int(r['also_ref_optimal'])==8 for r in L.ties)
    L.jaccard=[]
    for i,j in combinations(range(3),2):
        r=next(x for x in rows(34) if (x['plan1'],x['plan2'])==(L.plans[i]['id'],L.plans[j]['id']))
        assert float(r['jaccard'])==len(L.sets[i]&L.sets[j])/len(L.sets[i]|L.sets[j])
        L.jaccard.append((i,j,float(r['jaccard'])))
    L.stress={}
    for n in range(26,32):
        p=plan(n)
        assert [x['sites'] for x in p['fixed']]==[x['sites'] for x in L.plans]
        a=[r for r in rows(48) if r['scenario']==p['scenario']]
        assert [r['plan'] for r in a]==models
        for r in a:
            assert np.isclose(float(r['ratio']),float(r['covered'])/387629)
            assert np.isclose(float(r['regret_pp']),100*(p['oracle']['value']/p['scale']-float(r['covered']))/387629)
        L.stress[p['scenario']]=a
    L.means=[float(r['mean']) for r in rows(49) if r['metric']=='regret_pp']
    assert np.allclose(L.means,[mean(float(a[i]['regret_pp']) for a in L.stress.values()) for i in range(3)])
    return L
if __name__=='__main__':
    L=bind(Layers())
    print(L.jaccard,L.means,list(L.stress))
    print([p.bounds for p in L.districts])
