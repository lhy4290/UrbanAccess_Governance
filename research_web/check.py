"""Offline acceptance and exact export parity. Run with python -m research_web.check."""
from pathlib import Path
import csv,json,sys
from playwright.sync_api import sync_playwright
from visualization.bind import rows
root=Path(sys.argv[1] if len(sys.argv)>1 else 'portfolio/research')
data=json.loads((root/'data.js').read_text(encoding='utf8')[8:-1])
for k,n in [('cov',28),('scores',30),('ties',32),('sim',34),('stress',48)]:
    assert data[k]==rows(n)
for r in rows(29):
    value=data['v'][r['village']]['time'][r['model']+r['group']]
    assert value==(None if r['nearest_min']=='inf' else float(r['nearest_min']))
assert data['means']==[float(r['mean']) for r in rows(49) if r['metric']=='regret_pp']
for f in data['fig']:
    for ext in ['.pdf','.svg','.png','-preview.png']:
        assert (root.parent/'boards'/(f['figure_id']+ext)).is_file()
errors=[]
with sync_playwright() as w:
    b=w.chromium.launch(channel='msedge')
    p=b.new_page(offline=True)
    p.set_default_timeout(5000)
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.on('requestfailed',lambda r:errors.append(r.url))
    p.goto((root/'index.html').resolve().as_uri())
    e=p.evaluate
    def go(k):
        p.click('nav a[href="#'+k+'"]')
        p.wait_for_function('route==="'+k+'"')
        p.wait_for_timeout(100)
    def setkey(k,v):
        p.select_option('[data-key="'+k+'"]',v)
    def download(selector):
        with p.expect_download() as d:p.click(selector)
        return d.value.path().read_text(encoding='utf8')
    for width in [375,820,1440]:
        p.set_viewport_size(dict(width=width,height=920))
        for k in ['overview','urban','access','experiment','decision','evidence']:
            go(k)
            assert e("document.documentElement.scrollWidth<=innerWidth && !!$('h1')"),(width,k)
            if k=='evidence':
                p.locator('img').last.scroll_into_view_if_needed()
                p.wait_for_function("all('img').every(x=>x.naturalWidth>0)")
    assert 'A2' in download('[data-summary]')
    for i in range(1,5):
        p.click(f'[data-proof="{i}"]')
        t=p.locator('dialog').inner_text()
        assert all(tag in t for tag in ['EV-','RUN-','DS-','CL-'])
        p.keyboard.press('Escape')
    go('urban')
    for k in e('Object.keys(layers)'):
        for _ in range(2):p.click('[data-layer='+k+']')
    p.wait_for_function("!!roads&&$('canvas').hits?.length===93")
    x,y=e("()=>{let c=$('canvas'),r=c.getBoundingClientRect(),h=c.hits[5];return [r.left+h.x,r.top+h.y]}")
    p.mouse.move(x,y)
    assert p.locator('.tip').is_visible()
    p.mouse.click(x,y)
    assert e("S.point.kind==='clinic'")
    for district in ['63000070','63000030','all']:setkey('area',district)
    setkey('v',next(iter(data['v'])))
    assert 'adults' in p.locator('#info').inner_text()
    p.click('[data-zoom="0"]')
    go('access')
    rect=p.locator('canvas').first.bounding_box()
    p.mouse.move(rect['x']+90,rect['y']+90)
    p.mouse.wheel(0,-100)
    p.wait_for_function('view.z>1')
    old=e('view.x')
    p.mouse.down();p.mouse.move(rect['x']+160,rect['y']+100,steps=5);p.mouse.up()
    assert e("view.x")!=old and e("new Set(all('canvas').map(c=>c.scale)).size===1")
    for m in ['A1-A0','A2-A1','single','compare']:setkey('view',m)
    setkey('age','adult')
    for t in sorted(set(x['threshold_min'] for x in data['cov'])):setkey('t',t)
    assert e("""()=>D.cov.every(r=>r.group==='all'||Object.entries(D.v).reduce((s,[k,v])=>{
    let t=v.time[r.model+r.group];return s+((r.area==='all'||k.startsWith(r.area))&&t!=null&&t<=+r.threshold_min?(r.group==='older'?v.old:v.pop-v.old):0)
    },0)===+r.covered)""")
    go('experiment')
    setkey('mode','existing')
    setkey('model','A1')
    p.click('[data-table]')
    assert p.locator('main tbody tr').count()==3
    for mode in ['existing','fixed']:
        setkey('mode',mode)
        for sc in (e('Object.keys(scenarios)') if mode=='fixed' else ['ref']):
            if mode=='fixed':setkey('scenario',sc)
            out=list(csv.DictReader(download('[data-csv]').splitlines()))
            assert len(out)==3
            for r in out:
                if mode=='existing':src=next(a for a in data['cov'] if all(a[k]==r[k] for k in ['area','group','threshold_min','model']))
                elif sc=='ref':src=next(a for a in data['scores'] if a['plan']==r['plan_id'])
                else:src=next(a for a in data['stress'] if a['scenario']==sc and a['plan']==r['model'])
                assert all(r[k]==v for k,v in src.items())
    p.click('[data-table]')
    setkey('weight','alt')
    assert e("S.scenario==='ALT_DEMAND_ALLOCATION'")
    setkey('weight','base')
    p.click('.bar[value=A0]')
    assert e("S.model==='A0'")
    go('decision')
    p.click('[data-site]')
    assert 'ID' in p.locator('#info').inner_text()
    ids=e("plans().map(x=>x.sites)")
    for sc in e('Object.keys(scenarios)'):
        setkey('scenario',sc)
        assert ids==e("plans().map(x=>x.sites)")
        assert e("$('.metric b').textContent===fmt(scores().find(x=>x.model===S.model).covered)")
    setkey('role','alternate')
    assert e("S.scenario==='ref'&&!$('[data-key=scenario]')")
    for m in ['A0','A1','A2']:
        setkey('model',m)
        setkey('plan','one')
        assert p.locator('[data-site]').count()==data['cfg']['primary_k']
    assert not errors,errors
    print('PASS Edge',b.version,'6 pages, 3 viewports, GIS, 90 E1 counts, 8 CSV exports, reference + 6 stress cases, alternatives, evidence, no page errors')
    b.close()

