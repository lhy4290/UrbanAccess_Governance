"""T084. Fill the English brief with registered values and print it to PDF. Needs portfolio/v3 and Microsoft Edge.

python -X utf8 tools/v3_brief.py OUTPUT_FOLDER      writes Brief-v3.html and Brief-v3.pdf
"""
import csv,re,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
def rows(p):
    with open(p,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def one(table,**q):
    r=[x for x in table if all(x[k]==v for k,v in q.items())];assert len(r)==1,q;return r[0]
WHAT={'H1':'H1: 65+ at 2.7 km/h','H2':'H2: 65+ at 3.3 km/h','H3':'H3: 13 minutes','H4':'H4: 17 minutes','H5':'H5: 2.7 km/h, 13 min','H6':'H6: 3.3 km/h, 17 min','H7':'H7: 65+ avoid steps'}
def main(folder):
    R='results/runs/RUN-20261229-';cov={'P':rows(R+'002/coverage.csv'),'R':rows(R+'003/coverage.csv')};sets={'P':rows(R+'005/sets.csv'),'R':rows(R+'006/sets.csv')};rel={'P':rows(R+'005/relations.csv'),'R':rows(R+'006/relations.csv')}
    rq,score,verdict=rows('docs/T080/rq3_rq4.csv'),rows('docs/T080/scores.csv'),rows('docs/T080/verdicts.csv');n=lambda x:f'{float(x):,.0f}'
    base=lambda v,m,g='all':one(cov[v],model=m,minutes='15',area='all',group=g);hit=lambda v,r:'{hits} of {of}'.format(**one(verdict,version=v,rule=r))
    fill=dict(population=n(base('P','A2')['denominator']),older=n(base('P','A2','older')['denominator']),feasible=n(sets['P'][0]['feasible']),**{f'{v}_{m}':n(base(v,m)['uncovered']) for v in 'PR' for m in ('A1','A2')})
    fill['sets']=''.join('<tr><td>{}</td>{}<td>{}</td></tr>'.format(name,''.join('<td>'+n(one(sets[v],minutes='15',model=m)['optimal_sets'])+'</td>' for m in ('A0','A1','A2')),n(one(rel[v],minutes='15',model1='all')['common'])) for v,name in (('P','Village points'),('R','Residential buildings')))
    fill['regret']=''.join(f'<tr><td>{name}</td>'+''.join(f'<td>{abs(float(one(rq,version=v,scenario=s)[k])):.2f}</td>' for v in 'PR' for k in ('max_A1','max_A2','t1_A1','t1_A2'))+'</tr>' for s,name in WHAT.items())
    for k,r in (('a','RQ3-a sets'),('b','RQ3-b T1 plans'),('c','RQ4 trade-off')):
        for v in 'PR':fill[k+'_'+v]=hit(v,r)
    old,new=(one(score,version='P',scenario='H1',plan=p) for p in ('B0','T1-P-A1'));assert old['older']==new['older']
    fill.update(old_new=f"{100*float(new['older']):.1f}",gap_old=f"{float(old['age_gap_pp']):.1f}",gap_new=f"{float(new['age_gap_pp']):.1f}")
    out=Path(folder)
    with sync_playwright() as pw:
        b=pw.chromium.launch(channel='msedge');p=b.new_page(offline=True)
        # CR-026: preserve the signed map artwork when rebuilding the same study.
        import hashlib
        original=Path('portfolio/v3/Brief-v3.html')
        record=one(rows('control/evidence.csv'),evidence_id='EV-0246')
        assert hashlib.sha256(original.read_bytes()).hexdigest()==record['sha256']
        maps=re.findall(r'adults not covered</h3>(<svg.*?</svg>)',original.read_text('utf8'),re.S)
        assert len(maps)==2
        fill.update(map_P=maps[0],map_R=maps[1])
        html=Path('dashboard/v3/brief.html').read_text('utf8');keys=set(re.findall(r'{{(\w+)}}',html));assert keys==set(fill),keys^set(fill)
        for k,x in fill.items():html=html.replace('{{'+k+'}}',x)
        (out/'Brief-v3.html').write_text(html,encoding='utf8',newline='\n');p.goto((out/'Brief-v3.html').resolve().as_uri())
        p.pdf(path=str(out/'Brief-v3.pdf'),prefer_css_page_size=True,print_background=True,display_header_footer=True,header_template='<span></span>',footer_template='<div style="font:8px Segoe UI;color:#506271;width:100%;padding:0 18mm;display:flex;justify-content:space-between"><span>UrbanAccess v3 · Iris Liu</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>');b.close()
    print({k:v for k,v in fill.items() if len(v)<30})
if __name__=='__main__':main(sys.argv[1])
