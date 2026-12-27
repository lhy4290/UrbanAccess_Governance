from pathlib import Path
from playwright.sync_api import sync_playwright
def payload(n):
    return Path('portfolio/'+n+'.html').read_text(encoding='utf8').split('const d=',1)[1].split(';\nconst $=',1)[0]
assert payload('Explore')==payload('Atlas')
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='msedge')
    print(b.version)
    for width in [1440,390]:
        p=b.new_page(viewport={'width':width,'height':900},offline=True,has_touch=True)
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(Path('portfolio/Explore.html').resolve().as_uri())
        assert not p.locator('#mode').count()
        p.select_option('#village','22')
        box=p.locator('canvas[tabindex]').bounding_box()
        x,y=round(box['x']+box['width']/2),round(box['y']+box['height']/2)
        if width==1440:
            for buttons in [('left',),('right',),('left','right')]:
                p.mouse.move(x,y)
                a,u,v=p.evaluate('[angle,dx,dy]')
                for key in buttons:p.mouse.down(button=key)
                p.mouse.move(x+45,y+15,steps=5)
                for key in reversed(buttons):p.mouse.up(button=key)
                c,i,j=p.evaluate('[angle,dx,dy]')
                assert (a!=c)==('right' in buttons) and ((u,v)!=(i,j))==('left' in buttons),(buttons,[a,u,v],[c,i,j])
        else:
            cdp=p.context.new_cdp_session(p)
            def touch(kind,points):
                cdp.send('Input.dispatchTouchEvent',{'type':kind,'touchPoints':[dict(x=x+i,y=y+j,id=k+1) for k,(i,j) in enumerate(points)]})
            a,m=p.evaluate('[angle,zoom]')
            touch('touchStart',[(-30,0),(30,0)])
            touch('touchMove',[(-30,-20),(70,40)])
            p.wait_for_timeout(130)
            assert p.evaluate('([a,m])=>angle>a+.3&&zoom>m*1.5',[a,m])
            touch('touchEnd',[])
            p.wait_for_timeout(160)
            assert p.evaluate('!fingers.size&&selected===22')
            assert p.evaluate("""()=>{
             const capture=canvas.setPointerCapture
             canvas.setPointerCapture=()=>{}
             const send=(type,id,x,y)=>canvas.dispatchEvent(new PointerEvent(type,{pointerId:id,pointerType:'touch',clientX:x,clientY:y}))
             send('pointerdown',7,120,390);send('pointerdown',8,150,390)
             send('pointermove',8,290,420)
             const atLimit=zoom===24
             send('pointerup',8,290,420)
             const prev=dx
             send('pointermove',7,160,400);send('pointerup',7,160,400)
             canvas.setPointerCapture=capture
             return atLimit&&prev!==dx&&selected===22&&!fingers.size
            }""")
        assert not errors and p.evaluate('selected===22&&!fingers.size'),errors
        p.click('[data-op=Home]')
        assert p.evaluate('zoom===1&&selected===-1')
        print(width,'PASS')
        p.close()
    b.close()
