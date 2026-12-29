"""Offline exhibition regression. Numerical assertions adapted from tools/v3_site_check.py."""
import csv,hashlib,json,sys
from pathlib import Path
from playwright.sync_api import sync_playwright

root=Path(sys.argv[1] if len(sys.argv)>1 else 'portfolio/redesign');ROUTES=['overview','model','decision','stress','policy','evidence'];done=[]
def rows(p):
    with open(p,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def ok(name,value):
    assert value,name
    done.append(name)
errors=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='msedge');p=b.new_page(offline=True,viewport=dict(width=1360,height=900));p.set_default_timeout(5000)
    p.on('pageerror',lambda e:errors.append(str(e)));p.on('requestfailed',lambda r:errors.append(r.url));p.on('console',lambda m:m.type=='error' and errors.append(m.text))
    p.goto((root/'index.html').resolve().as_uri());e=p.evaluate
    # numbers
    got=e("""()=>D.scores.map(r=>{const x=result(r.version,r.scenario,r.plan);return[x.covered,x.ratio,x.adult,x.older,x.gap,x.regret]})""")
    want=rows('docs/T080/scores.csv');assert len(got)==len(want)==300
    for g,w in zip(got,want):
        for x,k in zip(g,('covered','ratio','adult','older','age_gap_pp','regret_pp')):
            if w[k]:assert abs(x-float(w[k]))<1e-6,(w,k,x)
    ok('300 plan scores recomputed in the browser equal the registered scores',True)
    for v,run in (('P','039'),('R','040')):
        table={(r['scenario'],r['plan'],r['village'],r['group']):float(r['covered']) for r in rows(f'results/runs/RUN-20261229-{run}/villages.csv')}
        page=e("""v=>{const o={};for(const s of D.scenarios)for(const id of ['B0',...D.plans.map(p=>p.id)])o[s.id+'|'+id]=score(v,s.id,planSites(id)).got;return o}""",v);ids=e('D.villages.map(v=>v.id)');n=0
        for key,values in page.items():
            s,plan=key.split('|')
            for i,x in enumerate(values):assert abs(x-table[s,plan,ids[i//2],('adult','older')[i%2]])<1e-6;n+=1
        ok(f'{n} village values, version {v}',n==len(table))
    pairs=e("D.rq.map(r=>pairs(r.version,r.scenario,D.plans.map(p=>p.id)).length===r.tradeoff_pairs)");ok('trade-off pairs equal the registered counts',len(pairs)==14 and all(pairs))
    names={'T1-P':'005','T1-R':'006'};geo=[r for f in names.values() for r in rows(f'results/runs/RUN-20261229-{f}/distance.csv')]
    for r in geo:assert abs(e('([a,b])=>apart(plan(a).sites,plan(b).sites)',[r['plan1'],r['plan2']])-float(r['matched_mean_m']))<1
    ok('distances between plans equal the registered values within 1 m',len(geo)==6)
    # registered members of the A2 optimal sets must be tied for best in the page
    for v,f in (('P','005'),('R','006')):
        for r in rows(f'results/runs/RUN-20261229-{f}/members_A2.csv'):
            assert e("([v,x])=>['A0','A1','A2'].every(m=>Math.abs(score(v,'NOM_'+m,x).covered-best(v,'NOM_'+m))<1e-6)",[v,[r['site1'],r['site2'],r['site3']]])
    ok('all 10 shared optimal plans are reported as tied for best',True)

    from PIL import Image
    out=Path('docs/T088')
    if len(sys.argv)==1:out.mkdir(exist_ok=True)
    for lang in ('zh','en'):
        if lang=='en':p.click('[data-language]')
        for width in (1440,1024,390):
            p.set_viewport_size(dict(width=width,height=980));p.wait_for_timeout(200)
            ok(f'{lang} at {width}',e("document.documentElement.scrollWidth<=innerWidth && !/NaN|undefined|Infinity/.test(document.body.innerText) && document.documentElement.lang.startsWith('"+lang+"')"))
            if len(sys.argv)==1:
                path=out/f'{lang}-{width}.png'
                p.screenshot(path=path,full_page=True)
                if width==1440 and lang=='zh':
                    im=Image.open(path)
                    for key in ('overview','model','decision','stress','policy','findings'):
                        y,h=e("k=>{let a=document.getElementById(k).getBoundingClientRect();return [a.top+scrollY,a.height]}",key)
                        im.crop((0,0 if key=='overview' else int(y),width,int(y+h))).save(out/(key+'.png'))
        p.set_viewport_size(dict(width=1440,height=980))
    for link in e("all('a[href]').map(a=>a.getAttribute('href'))"):
        if link.startswith('#'):assert p.locator(link).count()==1,link
        elif not link.startswith('https'):assert (root/link).is_file(),link
    ok('local links and anchors',True)
    p.click('#model [data-key=version][value=P]');p.click('#model [data-key=minutes][value="10"]')
    p.click('#model [data-key=model][value=A1]')
    ok('model switches',e("S.version==='P'&&S.minutes===10&&S.model==='A1'"))
    p.select_option('#decision select[data-key=plan]','OWN')
    picks=rows('results/runs/RUN-20261229-005/members_A2.csv')[0]
    for i in range(1,4):p.select_option('#candidate',picks['site'+str(i)])
    ok('custom optimum',e("S.own.length===3&&Math.abs(score('P','NOM_A2',S.own).covered-best('P','NOM_A2'))<1e-6"))
    p.click('#stress [data-cell="H2|T1-R-A2"]')
    ok('matrix',e("S.plan==='T1-R-A2'&&S.scenario==='H2'"))
    for key in e("D.scenarios.map(s=>s.id)"):
        p.select_option('#stress select[data-key=scenario]',key)
        assert e("S.plan==='T1-R-A2'&&S.scenario") == key
    p.select_option('#policy select[data-key=scenario]','H3')
    ok('15 scenarios, fixed plan and policy',e("S.scenario==='H3'"))
    b.close()
assert not errors,errors
print(*done,sep='\n')
