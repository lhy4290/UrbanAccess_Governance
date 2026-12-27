"""Offline interaction checks for T037. Use --capture once on a new version."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json,sys
def data(name):
    return json.JSONDecoder().raw_decode(Path('portfolio/'+name+'.html').read_text(encoding='utf8').split('const d=',1)[1])[0]
assert data('Map')==data('index')
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='msedge')
    for w in (1440,390):
        p=b.new_page(viewport=dict(width=w,height=940),device_scale_factor=2 if w==390 else 1,offline=True,has_touch=True)
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(Path('portfolio/Map.html').resolve().as_uri())
        assert p.evaluate('d.places.every(([v,n,x,y],i)=>hit(...project(x,y))===i)')
        c=p.locator('#stage canvas[tabindex]')
        x,y=p.evaluate('project(...d.places[22].slice(2))')
        if w==1440:
            c.hover(position=dict(x=x,y=y))
            assert p.evaluate('hoverId===22')
            c.click(position=dict(x=x,y=y))
        else:
            c.tap(position=dict(x=x,y=y))
        assert p.evaluate('selected===22&&zoom>1')
        assert p.is_visible('#hint') and '新龍里' in p.inner_text('#hint')
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        if '--capture' in sys.argv:
            out=Path(f'portfolio/Map-{w}.png')
            assert not out.exists()
            p.screenshot(path=out,full_page=True,scale='css')
        if w==390:
            session=p.context.new_cdp_session(p)
            box=c.bounding_box()
            for mode,span in [('touchStart',62),('touchMove',36),('touchEnd',0)]:
                session.send('Input.dispatchTouchEvent',{'type':mode,'touchPoints':[dict(x=180+j*span,y=box['y']+120,id=j+1) for j in (-1,1)] if span else []})
            p.wait_for_timeout(220)
            assert p.evaluate('selected===22&&zoom<6&&fingers.size===0')
        else:
            box=c.bounding_box()
            p.mouse.move(box['x']+100,box['y']+120)
            p.mouse.down()
            p.mouse.move(box['x']+230,box['y']+130,steps=12)
            p.mouse.up()
            p.wait_for_timeout(220)
            assert p.evaluate('selected===22&&angle>0.5')
        for i in range(3):
            p.locator('nav button').nth(i).click()
            assert p.evaluate('selected===22')
        p.click('#clear')
        assert p.evaluate('selected===-1')
        p.select_option('#village','62')
        assert p.evaluate('selected===62')
        p.click('[data-op=Home]')
        assert p.evaluate('selected===-1&&zoom===1')
        assert not errors,errors
        print(w,'PASS')
        p.close()
    b.close()
