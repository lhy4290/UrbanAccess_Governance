"""Local UI benchmark. Drives the actual pointer handlers, once per animation frame."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,json
bench="""async () => {
 const tick=()=>new Promise(resolve=>requestAnimationFrame(resolve))
 function fire(name,x,y){
   const r=canvas.getBoundingClientRect()
   canvas.dispatchEvent(new PointerEvent(name,{pointerId:1,clientX:r.left+x,clientY:r.top+y}))
 }
 const capture=canvas.setPointerCapture
 canvas.setPointerCapture=()=>{}
 fire('pointerdown',100,120)
 const times=[]
 for(let i=0;i<66;i++){
   times.push(await tick())
   fire('pointermove',100+i*2,120+20*Math.sin(i/10))
 }
 fire('pointerup',230,125)
 canvas.setPointerCapture=capture
 const dt=times.slice(6).map((x,i)=>x-times[i+5]).sort((a,b)=>a-b)
 return {mean_ms:+(dt.reduce((a,b)=>a+b)/dt.length).toFixed(2),p95_ms:+dt[56].toFixed(2),angle}
}"""
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='msedge')
    print(b.version)
    for name in sys.argv[1:] or ['index','Map']:
        p=b.new_page(viewport=dict(width=1440,height=940),offline=True)
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(Path('portfolio/'+name+'.html').resolve().as_uri())
        print(name,p.evaluate(bench),flush=True)
        assert not errors,errors
        p.close()
    b.close()
