"""T078-T080. Collect registered scenario runs, compare with v2, and apply the D5 rules fixed before the runs.

python -X utf8 tools/v3_summary.py [OUTPUT_FOLDER]   (default docs/T080). Reads only; registers nothing.
"""
import csv,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
STEP=0.5            # percentage points, protocol D5
PARAMETRIC=['H1','H2','H3','H4','H5','H6']
RESERVED=PARAMETRIC+['H7']
V2={'SLOW_2_4':'SLOW_2_4','OLDER_3_6':'OLDER_3_6','THRESHOLD_10':'THRESHOLD_10','THRESHOLD_20':'THRESHOLD_20','CROSS_BOUNDARY':'CROSS_BOUNDARY','ALT_DEMAND_ALLOCATION':'NOM_A2'}

def read(p):
    with open(p,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def save(p,rows):
    with open(p,'w',encoding='utf8',newline='') as f:w=csv.DictWriter(f,rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)

def verdict(hits,need=4):return 'supported' if hits>=need else 'not supported' if hits==0 else 'mixed'

def tradeoffs(plans):
    """Pairs where one plan leads overall and the other leads for 65+, each by at least STEP."""
    out=[]
    for i,a in enumerate(plans):
        for b in plans[i+1:]:
            whole=100*(float(a['ratio'])-float(b['ratio']));old=100*(float(a['older'])-float(b['older']))
            if min(whole,-old)>=STEP or min(-whole,old)>=STEP:out.append((a['plan'],b['plan'],whole,old))
    return out

def decide(scores,bounds):
    """scores[version,scenario,plan], bounds[version,scenario,set] -> per-scenario rows and verdicts."""
    rows=[];end=[]
    for v in ('P','R'):
        for s in RESERVED:
            top=lambda m:float(bounds[v,s,m]['max_regret_pp']);own=lambda m:float(scores[v,s,f'T1-{v}-{m}']['regret_pp'])
            pairs=tradeoffs([x for k,x in scores.items() if k[:2]==(v,s) and x['plan']!='B0'])
            rows.append(dict(version=v,scenario=s,max_A0=top('A0'),max_A1=top('A1'),max_A2=top('A2'),shrink_A1_to_A2=top('A1')-top('A2'),min_A2=float(bounds[v,s,'A2']['min_regret_pp']),
                t1_A0=own('A0'),t1_A1=own('A1'),t1_A2=own('A2'),t1_gain_A1_to_A2=own('A1')-own('A2'),tradeoff_pairs=len(pairs)))
        mine=[r for r in rows if r['version']==v];six=[r for r in mine if r['scenario'] in PARAMETRIC]
        a=sum(r['shrink_A1_to_A2']>=STEP for r in six);b=sum(r['t1_gain_A1_to_A2']>=STEP for r in six);c=sum(r['tradeoff_pairs']>0 for r in mine)
        end+=[dict(version=v,rule='RQ3-a sets',hits=a,of=6,verdict=verdict(a)),dict(version=v,rule='RQ3-b T1 plans',hits=b,of=6,verdict=verdict(b)),dict(version=v,rule='RQ4 trade-off',hits=c,of=7,verdict='supported' if c else 'not supported')]
    for rule in ('RQ3-a sets','RQ3-b T1 plans','RQ4 trade-off'):
        x={r['verdict'] for r in end if r['rule']==rule};end.append(dict(version='both',rule=rule,hits='',of='',verdict=x.pop() if len(x)==1 else 'depends on demand location'))
    return rows,end

def main(out):
    out=Path(out);out.mkdir(parents=True,exist_ok=True);runs=read(ROOT/'control/runs.csv');found={};scores={};bounds={};flat=[];wide=[]
    for r in runs:
        if r['experiment_id'] not in ('E3-R','E3-H') or r['status']!='succeeded' or r['scenario_ids']=='villages':continue
        d=ROOT/Path(r['manifest_path']).parent;x=read(d/'scores.csv');v,s=x[0]['version'],x[0]['scenario'];assert (v,s) not in found;found[v,s]=r['run_id']
        for y in x:scores[v,s,y['plan']]=y;flat.append(dict(run_id=r['run_id'],**y))
        for y in read(d/'bounds.csv'):bounds[v,s,y['set']]=y;wide.append(dict(run_id=r['run_id'],**y))
    assert len(found)==30,len(found)
    old=[]
    for r in runs:
        if r['experiment_id']!='E3' or r['status']!='succeeded' or r['task_id']!='T018' or r['scenario_ids'] not in V2:continue  # T018 holds the six original stress runs
        for y in read(ROOT/Path(r['manifest_path']).parent/'scores.csv'):
            v='R' if y['scenario']=='ALT_DEMAND_ALLOCATION' else 'P';plan={'A0':'V2-A0','A1':'V2-A1','A2':'V2-A2','B0':'B0'}.get(y['plan'])
            if not plan:continue
            z=scores[v,V2[y['scenario']],plan];same=abs(float(y['covered'])-float(z['covered']))<1e-6 and abs(float(y['regret_pp'] or 0)-float(z['regret_pp'] or 0))<1e-9
            old.append(dict(v2_run=r['run_id'],scenario=y['scenario'],plan=plan,v2_covered=y['covered'],v3_covered=z['covered'],v2_regret_pp=y['regret_pp'],v3_regret_pp=z['regret_pp'],equal=int(same)))
    assert {x['scenario'] for x in old}==set(V2) and len(old)==4*len(V2)
    rows,end=decide(scores,bounds)
    mean=[]
    for v in ('P','R'):
        for plan in sorted({k[2] for k in scores}-{'B0'}):
            x=[float(scores[v,s,plan]['regret_pp']) for s in PARAMETRIC];mean.append(dict(version=v,plan=plan,mean_regret_H1_H6=sum(x)/6,worst_regret_H1_H6=max(x),regret_H7=scores[v,'H7',plan]['regret_pp'],mean_older_H1_H6=sum(float(scores[v,s,plan]['older']) for s in PARAMETRIC)/6))
    for name,data in (('scores',flat),('bounds',wide),('v2_reconcile',old),('rq3_rq4',rows),('verdicts',end),('plan_summary',mean)):save(out/(name+'.csv'),data)
    print('v2 rows',len(old),'different',sum(not x['equal'] for x in old))
    for x in end:print(x)
    return rows,mean

if __name__=='__main__':
    rows,mean=main(*(sys.argv[1:] or [ROOT/'docs/T080']))
    for r in rows:print(' '.join(f'{x:.3f}' if isinstance(x,float) else str(x) for x in r.values()))
    for r in mean:print(' '.join(f'{x:.3f}' if isinstance(x,float) else str(x) for x in r.values()))
