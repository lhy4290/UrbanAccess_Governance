"""T038. Compile a standalone local page from the locked T037 edition."""
from pathlib import Path
import csv,hashlib
src=Path('portfolio/Map.html')
out=Path('portfolio/Atlas.html')
with open('control/evidence.csv',encoding='utf8') as f:
    hashes={r['path']:r['sha256'] for r in csv.DictReader(f)}
assert hashlib.sha256(src.read_bytes()).hexdigest()==hashes[src.as_posix()]
assert out.as_posix() not in hashes
s=src.read_text(encoding='utf8')
def edit(old,new):
    global s
    assert old in s,old
    s=s.replace(old,new)
head=s[s.index('<div class=head>'):s.index('<main>')]
edit(head,'')
edit('</style>',Path('tools/atlas.css').read_text(encoding='utf8')+'</style>')
edit('</header>','<button id=drawer aria-expanded=false aria-controls=details>數據與設定</button></header>')
edit('<aside>','<aside id=details hidden><button id=close>收合窗格 ×</button>'+head)
edit('<div id=cam>', '<div id=cam><button id=mode aria-pressed=false title="切換平移與旋轉">平移</button>')
edit('<button data-op="+"','<output id=factor aria-label="縮放倍率"></output><button data-op="+"')
edit('拖曳旋轉，滾輪或雙指縮放，按住 Shift 拖曳平移。','左鍵或單指拖曳平移。點「平移」切換旋轉，或按住 Shift 拖曳旋轉。滾輪以游標為中心縮放，手機可雙指縮放。')
edit('可拖曳旋轉或使用方向鍵','可拖曳平移或使用方向鍵旋轉')
edit('Math.min(9,Math.max(.55','Math.min(24,Math.max(.4')
edit('Math.min(9,Math.max(1','Math.min(12,Math.max(1')
edit("k=='-'?.8:1.25","k=='-'?1/1.1:1.1")
edit('zoom*Math.exp(-.001*e.deltaY)','zoom*Math.exp(-.00052*Math.max(-160,Math.min(160,e.deltaY*(e.deltaMode===1?32:e.deltaMode===2?120:1))))')
edit('if(e.shiftKey){dx=',"if(rotate===e.shiftKey){dx=")
edit('function draw(fast=false){',"""function draw(fast=false){
 $('#factor').textContent=zoom.toFixed(2)+'×'""")
edit('window.onresize=()=>{resize();draw()}',"""let rotate=false
$('#mode').onclick=()=>{
 rotate=!rotate
 $('#mode').setAttribute('aria-pressed',rotate)
 $('#mode').textContent=rotate?'旋轉':'平移'
 canvas.style.cursor=rotate?'crosshair':'grab'
}
function pane(show){
 $('aside').hidden=!show
 $('#drawer').setAttribute('aria-expanded',show)
 preview(-1);resize();draw()
}
$('#drawer').onclick=()=>pane($('aside').hidden)
$('#close').onclick=()=>{pane(false);$('#drawer').focus()}
document.addEventListener('keydown',e=>{
 if(e.key==='Escape'&&!$('dialog').open&&!$('aside').hidden){
  e.preventDefault();e.stopPropagation();pane(false);$('#drawer').focus()
 }
},true)
window.onresize=()=>{resize();draw()}""")
edit('tab=i;model=\'A2\';panel()',"""tab=i;model='A2';panel();pane(true);$('aside').scrollTop=0""")
edit("v>H+200","v>H+200*scale+200")
edit("if(u< -100||v< -100||u>W+100||v>H+200*scale+200)continue","if(u< -200*scale-100||v< -200*scale-100||u>W+200*scale+100||v>H+400*scale+200)continue")
edit("ctx.restore()\n if(fast){","""ctx.restore()
 if(!fast&&scale>baseScale){
  ctx.save();view(ctx);ctx.clip(world)
  streets.forEach((p,i)=>{ctx.strokeStyle=i?'#ffffff9c':'#dcfff976';ctx.lineWidth=i?4:1.6;ctx.stroke(p)})
  ctx.restore()
 }
 if(fast){""")
for a,b in {'#317569':'#085744','#539988':'#108170','#346e64':'#134d47','#c4edb5':'#62ffcf','#bcedb0':'#62ffcf',
 '#a05b42':'#802447','#bd6c46':'#ac3268','#94492e':'#631339','#ffbe86':'#ff69a6','#ff955a':'#ff69a6',
 '#ffe568':'#c2ff25','#ffe37321':'#beff261f','#ffe27f':'#e4ff44','#ffed7b':'#e4ff44',
 '#97c9cc19':'#adcdcf10','#091f27':'#13201f','#102933dd':'#030504ef','#031321a6':'#000000ad',
 '#336574':'#174452','#538694':'#237d8d','#315569':'#134859','#baddda':'#6eeaff'}.items():s=s.replace(a,b)
edit("$('#clock').hidden=!!tab", """const context=tab===0?ages[age]+' · '+names[models.indexOf(model)]:(tab===1?(role==='first'?'首次選址':'同分選址'):scenes[scenario])+' · '+names[models.indexOf(model)]
 $('#legend').insertAdjacentHTML('afterbegin','<button id="context" title="開啟數據與設定">'+context+'</button>')
 $('#context').onclick=()=>pane(true)
 $('#clock').hidden=!!tab""")
cam=s[s.index('<div id=cam>'):s.index('<div id=hint')]
edit(cam,'')
edit('<figcaption',cam+'<figcaption')
out.write_text(s,encoding='utf8')
