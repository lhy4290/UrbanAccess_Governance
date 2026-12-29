"""T086. Change one setting yourself and see how the frozen plans do. Practice only: nothing is registered or selected.

python -X utf8 tools/v3_try.py OUTPUT_FOLDER --older-speed 2.5
python -X utf8 tools/v3_try.py OUTPUT_FOLDER --minutes 12
python -X utf8 tools/v3_try.py OUTPUT_FOLDER --adult-speed 4.0

Starts from A2 (4.8 and 3.0 km/h, 15 minutes) and changes exactly one value. Writes scores.csv and log.txt.
"""
import argparse,csv,datetime,json,sys
from pathlib import Path
sys.path[:0]=['src']
import numpy as np
from holdout import distances,frozen,score
from sets import load

def main():
    p=argparse.ArgumentParser(usage=__doc__);p.add_argument('folder');g=p.add_mutually_exclusive_group(required=True)
    g.add_argument('--older-speed',type=float);g.add_argument('--adult-speed',type=float);g.add_argument('--minutes',type=float);a=p.parse_args()
    s=dict(speeds_kmh=[a.adult_speed or 4.8,a.older_speed or 3.0],minutes=a.minutes or 15);assert min(*s['speeds_kmh'],s['minutes'])>0
    out=Path(a.folder);out.mkdir(parents=True);cfg=json.loads(Path('configs/V3.json').read_text('utf8'));lock=json.loads(Path('configs/V3_frozen.json').read_text('utf8'))
    data={r['dataset_id']:r['path'] for r in csv.DictReader(open('control/datasets.csv',encoding='utf-8-sig'))};shared=[data['DS-20261227-'+i] for i in ('022','020','011','012')]
    plans={x['id']:json.loads(raw)['sites'] for x,raw in frozen(lock['plans'])};lines=[f"{datetime.datetime.now().astimezone().isoformat(timespec='seconds')}  practice run, not a registered result",'command: '+' '.join(sys.argv),f"setting: 18-64 {s['speeds_kmh'][0]} km/h, 65+ {s['speeds_kmh'][1]} km/h, {s['minutes']} minutes"];rows=[]
    for v,demand in (('P',data['DS-20261227-019']),('R',data['DS-20261229-001'])):
        orig,w,scale,fac,cand=load(demand,*shared[:2]);ids=[x['id'] for x in cand]
        r=score(w,scale,distances(s,orig,fac+cand,*shared[2:]),len(fac),s,plans,{},ids,[x['village'][:8] for x in orig],cfg['regret_limits_pp'],cfg['solver'])
        lines+=['',f"{'Village points' if v=='P' else 'Residential buildings'}: best possible {r['best']:,.0f} people",'plan        covered%   65+%   gap pp   regret pp']
        for name,covered,ratio,adult,older,gap,_,_,regret in r['summary']:
            rows.append([v,name,covered,ratio,older,gap,regret]);lines.append(f"{name:<10} {100*ratio:8.2f} {100*older:7.2f} {gap:7.2f}   {'-' if regret=='' else f'{regret:.2f}'}")
    with open(out/'scores.csv','w',encoding='utf8',newline='') as f:w=csv.writer(f);w.writerow('version plan covered ratio older age_gap_pp regret_pp'.split());w.writerows(rows)
    (out/'log.txt').write_text('\n'.join(lines)+'\n',encoding='utf8');print('\n'.join(lines))
if __name__=='__main__':main()
