"""End-to-end local replay, no network, no research runs."""
import json,csv,sys,hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
from visualization.bind import rows

root=Path(sys.argv[1] if len(sys.argv)>1 else 'portfolio/decision')
D=json.loads((root/'data.js').read_text(encoding='utf8')[8:-1])
for k,n in [('cov',28),('scores',30),('ties',32),('sim',34),('stress',48)]:
    assert D[k]==rows(n)
for r in rows(29):
    assert D['v'][r['village']]['time'][r['model']+r['group']]==(None if r['nearest_min']=='inf' else float(r['nearest_min']))
for f in D['fig']:
    for ext in ['.pdf','.svg','.png','-preview.png']:
        assert (root.parent/'boards'/(f['figure_id']+ext)).is_file()
errors=[]
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='msedge')
    p=b.new_page(offline=True)
    p.set_default_timeout(4500)
    p.on('pageerror',lambda err:errors.append(str(err)))
    p.on('requestfailed',lambda r:errors.append(r.url))
    p.goto((root/'index.html').resolve().as_uri())
    e=p.evaluate
    def go(k):
        p.click('nav a[href="#'+k+'"]')
        p.wait_for_function('route==="'+k+'"')
        p.wait_for_timeout(90)
    def key(k,v):p.select_option('[data-key="'+k+'"]',v)
    def act(k,v):p.select_option('[data-action="'+k+'"]',v)
    def download(k):
        with p.expect_download() as d:p.click('[data-action='+k+']')
        return d.value.path().read_text(encoding='utf8')
    for width in [375,820,1440]:
        p.set_viewport_size(dict(width=width,height=960))
        for k in ['overview','model','decision','stress','policy','evidence']:
            go(k)
            assert e("document.documentElement.scrollWidth<=innerWidth && !!$('h1')"),(width,k)
            if k=='evidence':
                p.locator('img').last.scroll_into_view_if_needed()
                p.wait_for_function("all('img').every(x=>x.naturalWidth>0)")
    for i in range(1,5):
        p.click(f'[data-proof="{i}"]')
        assert all(t in p.locator('dialog').inner_text() for t in ['DS-','EV-','CL-','RUN-'])
        p.keyboard.press('Escape')
    go('overview')
    p.wait_for_function("!!roads&&$('canvas').hits?.length===93")
    for k in e('Object.keys(layers)'):
        for _ in range(2):p.click('[data-layer='+k+']')
    go('model')
    rect=p.locator('canvas').first.bounding_box()
    p.mouse.move(rect['x']+90,rect['y']+90)
    p.mouse.wheel(0,-100)
    p.wait_for_function('view.z>1')
    old=e('view.x')
    p.mouse.down();p.mouse.move(rect['x']+160,rect['y']+100,steps=5);p.mouse.up()
    assert e("view.x")!=old and e("new Set(all('canvas').map(c=>c.scale)).size===1")
    for v in ['A1-A0','A2-A1','single','compare']:key('view',v)
    p.click('[data-action=full]')
    p.wait_for_function("!!document.fullscreenElement||!!$('.large')")
    e("document.fullscreenElement&&document.exitFullscreen()")
    p.keyboard.press('Escape')
    key('area','63000070');key('age','adult');key('t','10');act('speed','A1')
    p.click('[data-flag=low]')
    assert list(csv.DictReader(download('existing').splitlines()))==[r for r in rows(28) if r['area']=='63000070' and r['threshold_min']=='10']
    p.click('main a[href="#decision"]')
    p.wait_for_function("route==='decision'&&S.model==='A1'&&S.area==='all'")
    act('find',e('candidates[0].id'))
    assert 'Site' in p.locator('#info').inner_text()
    for plan in D['plans']:
        act('load',plan['id'])
        assert e("selected().sites")==plan['sites']
        p.click('[data-action=freeze]')
        assert e('Object.isFrozen(focusPin().sites)')
        if plan['role']=='alternate':
            go('stress')
            assert not p.locator('.heat').count()
            go('decision')
            continue
        saved=json.loads(download('save'))['plan']
        assert saved['id']==plan['id'] and saved['sites']==plan['sites'] and not saved['official_run']
        p.click('main a[href="#stress"]')
        for r in D['stress']:
            if r['plan']!=plan['model']:continue
            p.click('[data-action=cell][value="'+r['scenario']+'|'+r['plan']+'"]')
            assert e('focusPin().local_id')==saved['local_id']
            assert e('selected().sites')==saved['sites']
            assert e("$('.lab>aside:last-child .metric b').textContent")==f"{float(r['regret_pp']):.3f} pp"
        out=list(csv.DictReader(download('matrix').splitlines()))
        assert len(out)==18
        for x,y in zip(out,rows(48)):
            assert all(x[k]==v for k,v in y.items())
        go('decision')
    assert e('new Set(S.saved.map(p=>p.local_id)).size')==6
    act('restore',e('S.saved[0].local_id'))
    assert e('S.model')=='A0'
    go('policy')
    for k in ['eq','robust','mix','eff']:
        key('policy',k)
        if k=='eff':
            p.wait_for_function("$('canvas').hits?.length===96")
        else:assert not p.locator('canvas').count() and 'Pending experiment' in p.locator('main').inner_text()
    assert not errors,errors
    print('PASS Edge',b.version,'6 routes x 3 sizes, GIS sync, fullscreen, E1 CSV, 6 freezes, 18 stress cells, E3 CSV, guards, policy and evidence')
    b.close()
