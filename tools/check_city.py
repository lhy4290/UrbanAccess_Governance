"""Offline T035 display QA. No new solver run."""
import csv,json,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image
page=Path('portfolio/City3D.html')
d=json.JSONDecoder().raw_decode(page.read_text(encoding='utf8').split('const d=',1)[1])[0]
for n,f in [(15,'coverage'),(15,'villages'),(24,'scores'),(24,'groups'),(32,'matrix')]:
    with open(f'results/runs/RUN-20261227-{n:03}/{f}.csv',encoding='utf8') as src:
        assert d[f]==list(csv.DictReader(src))
assert len(d['places'])==len(d['land'])==89 and len(d['clinics'])==93
assert len(d['buildings'])==10530
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='msedge')
    print(b.version)
    for width in [1440,390]:
        p=b.new_page(viewport=dict(width=width,height=960),offline=True,has_touch=True)
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(page.resolve().as_uri())
        assert not errors,errors
        p.click('[data-focus="2"]')
        p.click('[data-op="+"]')
        if width==1440 and '--capture' in sys.argv:
            path=Path('portfolio/City3D.png')
            assert not path.exists()
            p.screenshot(path=path)
        p.click('#flat')
        assert p.evaluate('tilt==0')
        p.click('[data-op="Home"]')
        pt=p.evaluate('project(...d.places[0].slice(2))')
        c=p.locator('canvas')
        c.click(position=dict(zip(('x','y'),pt)))
        assert p.evaluate('selected===0')
        p.select_option('#village','54')
        assert p.evaluate('selected===54')
        c.press('Home')
        c.press('ArrowLeft')
        assert p.evaluate('angle<-.2')
        if width==390:
            session=p.context.new_cdp_session(p)
            box=c.bounding_box()
            for mode,span in [('touchStart',24),('touchMove',48),('touchEnd',0)]:
                session.send('Input.dispatchTouchEvent',{'type':mode,'touchPoints':[dict(x=180+j*span,y=box['y']+230,id=j+1) for j in (-1,1)] if span else []})
            p.wait_for_timeout(200)
            assert p.evaluate('zoom>1.5')
        c.press('Home')
        for i,rs in enumerate([[r for r in d['coverage'] if r['area']=='all'],d['scores'][1:],d['matrix']]):
            p.locator('nav button').nth(i).click()
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
            for r in rs:
                p.evaluate("""([i,r])=>{
                model=r.model||r.plan
                if(!i){age=r.group;time=+r.threshold_min}
                else if(i==1)role=r.role
                else scenario=r.scenario
                panel()
                }""",[i,r])
                assert p.inner_text('#hero')=='%.2f%%'%(100*float(r['ratio']))
                if i==2:assert '%.3f'%float(r['regret_pp']) in p.inner_text('#stats')
                if i:assert p.evaluate("d.plans[(tab==1?role:'first')+model].length==3")
        assert not errors,errors
        assert all((page.parent/a.get_attribute('href')).is_file() for a in p.locator('a').all())
        print(width,'PASS E1 45 E2 6 E3 18')
    b.close()
