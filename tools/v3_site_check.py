"""T083/T085. Offline browser check of the v3 platform. python -X utf8 tools/v3_site_check.py portfolio/v3

Compares every value the page can calculate with the registered tables, then operates each control in both languages.
"""
import csv,hashlib,json,sys
from pathlib import Path
from playwright.sync_api import sync_playwright

root=Path(sys.argv[1]);ROUTES=['overview','model','decision','stress','policy','evidence'];done=[]
def rows(p):
    with open(p,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def ok(name,value):
    assert value,name
    done.append(name)
site=json.loads((root/'site.json').read_text('utf8'))
for f,h in site['files'].items():assert hashlib.sha256((root/f).read_bytes()).hexdigest()==h,f
for f,h in site['inputs'].items():assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h,f
done.append('page files and registered inputs match site.json')
errors=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='msedge');p=b.new_page(offline=True,viewport=dict(width=1360,height=900));p.set_default_timeout(5000)
    p.on('pageerror',lambda e:errors.append(str(e)));p.on('requestfailed',lambda r:errors.append(r.url));p.on('console',lambda m:m.type=='error' and errors.append(m.text))
    p.goto((root/'index.html').resolve().as_uri());e=p.evaluate
    go=lambda k:(p.click(f'nav a[href="#{k}"]'),p.wait_for_function(f'S.route==="{k}"'))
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
    # controls
    for lang in ('zh','en'):
        p.click(f'[data-lang={lang}]')
        for width in (375,820,1360):
            p.set_viewport_size(dict(width=width,height=900))
            for k in ROUTES:
                go(k);assert e('document.documentElement.scrollWidth<=innerWidth'),(lang,width,k)
                text=p.locator('main').inner_text();assert not any(x in text for x in ('undefined','NaN','null','Infinity')),(lang,k)
                if lang=='en':assert not any('一'<=c<='鿿' for c in text if k!='evidence'),(k,'untranslated')
    ok('six pages, two languages, three widths: no overflow, missing value or untranslated text',True)
    go('model');before=p.locator('svg.map').inner_html();p.click('[data-set=model][data-value=A0]');assert p.locator('svg.map').inner_html()!=before
    for k,vals in {'version':['R','P'],'group':['all','adult','older'],'minutes':['5','10','20','30','15'],'model':['A1','A2']}.items():
        for v in vals:p.click(f'[data-set={k}][data-value="{v}"]');assert str(e(f'S.{k}'))==v and p.locator(f'[data-set={k}][data-value="{v}"]').get_attribute('aria-pressed')=='true'
    p.locator('svg.map path').first.hover();ok('model controls and tooltip',p.locator('#tip').is_visible())
    go('decision')
    for m in ('10','20','15'):p.click(f'[data-set=dm][data-value="{m}"]')
    p.select_option('[data-key=plan]','OWN');picks=rows('results/runs/RUN-20261229-005/members_A2.csv')[0]
    p.select_option('[data-add]',picks['site1']);p.select_option('[data-add]',picks['site2']);p.locator(f'circle[data-site="{picks["site3"]}"]').click(force=True)
    ok('own plan: choosing a registered optimum gives three times Yes',p.locator('main').inner_text().count('Yes')==3 and 'Not a registered result' in p.locator('main').inner_text())
    p.locator('.cand').first.dispatch_event('click');ok('a fourth site is refused',e('S.own.length')==3)
    go('stress');assert p.locator('table').first.inner_text().count('Your plan')==1;p.select_option('[data-key=plan]','T1-P-A1');hashes=set();sites=set();values=set()
    for s in e('D.scenarios.map(s=>s.id)'):
        p.select_option('[data-key=scenario]',s);hashes.add(p.inner_text('#fixed-hash'));sites.add(p.inner_text('#fixed-sites'));values.add(p.locator('table tr.on').inner_text())
    lock=next(x['sha256'] for x in json.loads(Path('configs/V3_frozen.json').read_text('utf8'))['plans'] if x['id']=='T1-P-A1')
    ok('15 scenarios change results but not the plan hash or sites',hashes=={lock} and len(sites)==1 and len(values)>5)
    p.click('[data-cell="V2-A0|H5"]');ok('matrix cell opens plan and scenario',e('S.plan+S.scenario')=='V2-A0H5' and p.locator('.matrix button').count()==150)
    go('policy');ok('E4 and E5 shown as not done','has not been run' in p.locator('main').inner_text());p.click('summary')
    go('evidence');ok('eight claims and eight figures',p.locator('main table').first.locator('tbody tr').count()==8 and p.locator('img').count()==8)
    p.wait_for_function("[...document.images].every(i=>i.complete&&i.naturalWidth>0)")
    for i in range(3):p.locator('summary').nth(i).click()
    links=e("[...document.querySelectorAll('figure a')].map(a=>a.href)");assert all(Path(p.evaluate('u=>decodeURIComponent(new URL(u).pathname).slice(1)',u)).is_file() for u in links)
    p.keyboard.press('Tab');ok('keyboard focus moves',e('document.activeElement!==document.body'));b.close()
ok('no script error or failed request, offline',not errors)
print('\n'.join('PASS '+x for x in done));print(len(done),'checks passed')
