"""Cross-check D01, D04 and D05. Run with python -X utf8 tools/audit.py."""
import csv,json,math,statistics,hashlib
from pathlib import Path
def folder(n):return Path(f'results/runs/RUN-20261227-{n:03}')
def rows(n,name):
    with (folder(n)/(name+'.csv')).open(encoding='utf8') as f:return list(csv.DictReader(f))
def plan(n):return json.loads((folder(n)/'plan.json').read_text())
def eq(a,b):assert math.isclose(float(a),float(b),abs_tol=1e-7),(a,b)
N=387629
if __package__:
    from .history_blob import historical_bytes
else:
    from history_blob import historical_bytes
with open('control/evidence.csv',encoding='utf8') as f:
    original=next(r for r in csv.DictReader(f) if r['evidence_id']=='EV-0053')
html=historical_bytes(Path.cwd(),original['path'],original['sha256']).decode('utf8')
d=json.JSONDecoder().raw_decode(html.split('const d=',1)[1])[0]
for n,key in [(15,'coverage'),(15,'villages'),(24,'scores'),(24,'groups'),(24,'ties'),(24,'distance'),(32,'matrix')]:
    assert d[key]==rows(n,key)
assert d['plans']==[plan(n) for n in range(17,23)]
for r in d['coverage']:
    v=[x for x in d['villages'] if x['model']==r['model'] and r['group'] in ('all',x['group']) and r['area'] in ('all',x['village'][:8])]
    eq(r['denominator'],sum(int(x['weight']) for x in v))
    eq(r['covered'],sum(int(x['weight']) for x in v if float(x['nearest_min'])<=int(r['threshold_min'])))
    eq(r['unreachable'],sum(int(x['weight']) for x in v if math.isinf(float(x['nearest_min']))))
    eq(r['ratio'],float(r['covered'])/int(r['denominator']))
for n in [*range(17,23),*range(26,32)]:
    p=plan(n)
    assert p['status']=='optimal' and p['gap']==0
    if n>=26:
        for j,x in enumerate(p['fixed'],17):
            assert x['sites']==plan(j)['sites'] and x['sha256']==hashlib.sha256((folder(j)/'plan.json').read_bytes()).hexdigest()
def check(n):
    scores=rows(n,'scores')
    best=float(scores[3 if n==24 else -1]['covered'])
    if n!=24:eq(best,plan(n)['oracle']['value']/plan(n)['scale'])
    for r in scores:
        g=[x for x in rows(n,'groups') if x['plan']==r['plan']]
        for x in g:eq(x['ratio'],float(x['covered'])/float(x['denominator']))
        for key,den in [('adult',271482),('older',116147)]:
            x=next(x for x in g if x.get('area',x.get('district'))=='all' and x['group']==key)
            eq(x['denominator'],den)
            eq(x['ratio'],r[key])
        eq(r['covered'],float(r['adult'])*271482+float(r['older'])*116147)
        eq(r['ratio'],float(r['covered'])/N)
        eq(r['gain'],float(r['covered'])-float(scores[0]['covered']))
        eq(r['age_gap_pp'],100*(float(r['adult'])-float(r['older'])))
        if r['plan']!='B0':eq(r['regret_pp'],100*(best-float(r['covered']))/N)
        if n!=24 and r['plan'] in ('A0','A1','A2'):assert r in d['matrix']
for n in [24,*range(26,32)]:check(n)
for r in rows(32,'summary'):
    a=[float(x[r['metric']]) for x in d['matrix'] if x['plan']==r['plan']]
    assert len(a)==6
    for k,f in [('mean',statistics.mean),('max',max),('min',min)]:eq(r[k],f(a))
s=d['scores']
assert [int(r['covered']) for r in s[:4]]==[352865,354792,364827,369389]
assert s[2]['adult']==s[3]['adult'] and int(s[5]['covered'])-int(s[2]['covered'])==359
assert sum(int(r['multiplicity']) for r in rows(24,'all_triples'))==math.comb(282,3)
assert [int(r['optimal_triples']) for r in d['ties']]==[3697960,39249,8]
assert all(int(r['also_ref_optimal'])==8 for r in d['ties'])
print('PASS | E1 village aggregation, E2 totals and ties, E3 frozen hashes, group ratios, oracle scaling, matrix and summary, embedded dashboard tables')
