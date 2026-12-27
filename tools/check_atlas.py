"""T038 offline interaction QA."""
import json,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
def payload(n):
    return json.JSONDecoder().raw_decode(Path('portfolio/'+n+'.html').read_text(encoding='utf8').split('const d=',1)[1])[0]
assert payload('Atlas')==payload('Map')
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='msedge')
    print(b.version)
    for w,h in [(1440,940),(390,844)]:
        p=b.new_page(viewport=dict(width=w,height=h),offline=True,has_touch=True)
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(Path('portfolio/Atlas.html').resolve().as_uri())
        def shot(name):
            if '--capture' not in sys.argv:return
            f=Path('portfolio/Atlas-'+name+'.png')
            assert not f.exists()
            p.screenshot(path=f)
        assert p.is_hidden('aside')
        if w==1440:shot('overview')
        assert p.evaluate("""()=>{let a=$('#legend').getBoundingClientRect(),b=$('#cam').getBoundingClientRect();return (a.right<=b.left||a.bottom<=b.top)&&b.bottom<=innerHeight}""")
        assert p.evaluate("d.places.every(([v,n,x,y],i)=>hit(...project(x,y))===i)")
        p.select_option('#village','22')
        if w==390:shot('mobile')
        p.click('#drawer')
        assert p.is_visible('aside') and p.inner_text('#hero')=='85.24%'
        if w==1440:shot('detail')
        p.click('#close')
        assert p.evaluate('selected===22')
        p.click('[data-op=Home]')
        box=p.locator('canvas[tabindex]').bounding_box()
        x,y=round(box['x']+box['width']*.45),round(box['y']+box['height']*.5)
        def drag():
            p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+76,y+30,steps=6);p.mouse.up()
            p.wait_for_timeout(200)
        start=p.evaluate('project(0,0)')
        drag()
        stop=p.evaluate('project(0,0)')
        assert abs(stop[0]-start[0]-76)<1 and abs(stop[1]-start[1]-30)<1
        assert p.evaluate('angle===-.14')
        p.click('#mode');drag()
        assert p.evaluate('angle>0')
        p.click('[data-op=Home]')
        p.mouse.move(x,y)
        def anchor():return p.evaluate('([x,y])=>inverse(x,y)',[x-box['x'],y-box['y']])
        pt=anchor()
        p.mouse.wheel(0,-120);p.wait_for_timeout(250)
        assert p.evaluate('zoom>1&&zoom<1.08')
        assert max(abs(a-bb) for a,bb in zip(pt,anchor()))<2
        p.evaluate("()=>{for(let i=0;i<40;i++)op('+')}")
        p.wait_for_timeout(220)
        assert p.evaluate('zoom===24')
        p.click('[data-op=Home]')
        if w==390:
            cdp=p.context.new_cdp_session(p)
            for event,points in [('touchStart',[(x,y)]),('touchMove',[(x+60,y)]),('touchEnd',[])]:
                cdp.send('Input.dispatchTouchEvent',dict(type=event,touchPoints=[dict(x=u,y=v,id=1) for u,v in points]))
            p.wait_for_timeout(220)
            assert p.evaluate('angle!==-.14')
            p.click('#mode')
            p.click('[data-op=Home]')
            for event,points in [('touchStart',[(x,y)]),('touchMove',[(x+60,y)]),('touchEnd',[])]:
                cdp.send('Input.dispatchTouchEvent',dict(type=event,touchPoints=[dict(x=u,y=v,id=1) for u,v in points]))
            p.wait_for_timeout(220)
            assert p.evaluate('dx!==0&&angle===-.14')
        for i in range(3):
            p.locator('nav button').nth(i).click()
            assert p.is_visible('aside')
            p.locator('#compare button').nth(1).click()
            assert p.evaluate("model==='A1'")
            p.keyboard.press('Escape')
            assert p.is_hidden('aside')
        assert not errors,errors
        print(w,'PASS')
        p.close()
    b.close()
