"""T040 offline regression and marker inventory."""
import json,sys
from pathlib import Path
from playwright.sync_api import sync_playwright
def payload(name):
    return json.JSONDecoder().raw_decode(Path('portfolio/'+name+'.html').read_text(encoding='utf8').split('const d=',1)[1])[0]
old,new=payload('Explore'),payload('Clinics')
del old['buildings']
assert len(new.pop('names'))==93 and old==new
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='msedge')
    print(b.version)
    for w,h in [(1440,940),(390,844)]:
        p=b.new_page(viewport=dict(width=w,height=h),has_touch=True,offline=True)
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(Path('portfolio/Clinics.html').resolve().as_uri())
        def snap(name):
            if '--capture' in sys.argv:
                path=Path('portfolio/Clinics-'+name+'.png')
                assert not path.exists()
                p.screenshot(path=path)
        def check():
            assert p.evaluate("""()=>{
              const shown=markers.flatMap(g=>g.ids).sort((a,b)=>a-b)
              const visible=d.clinics.map((pt,i)=>[...project(...pt),i]).filter(([x,y])=>x>=-16&&x<=W+16&&y>=-16&&y<=H+16).map(pt=>pt[2])
              return JSON.stringify(shown)===JSON.stringify(visible)&&markers.every(m=>markerAt(m.x,m.y)===m)
            }""")
        def pick(multi):
            x,y=p.evaluate('m=>{const g=markers.find(o=>(o.ids.length>1)===m);return [g.x,g.y]}',multi)
            c=p.locator('canvas[tabindex]')
            (c.tap if w==390 else c.click)(position={'x':x,'y':y})
        assert p.evaluate("!('buildings' in d)&&!document.querySelector('#flat')&&markers.flatMap(m=>m.ids).length===93")
        assert p.evaluate('d.places.every(([v,n,x,y],i)=>hit(...project(x,y))===i)')
        check()
        snap(str(w))
        pick(False)
        assert p.is_visible('#clinicName') and p.evaluate('d.names.includes(tip.textContent)')
        if w==1440:snap('name')
        p.click('[data-op=Home]')
        pick(True)
        assert p.evaluate('zoom>1')
        check()
        p.select_option('#village','22')
        assert p.evaluate('selected===22')
        p.locator('canvas[tabindex]').press('ArrowRight')
        p.wait_for_timeout(200)
        check()
        p.click('[data-op=Home]')
        for i in range(3):
            p.locator('nav button').nth(i).click()
            assert p.is_visible('aside')
            p.locator('#compare button').nth(1).click()
            p.click('#close')
            check()
        assert not errors,errors
        print(w,'PASS')
        p.close()
    b.close()
