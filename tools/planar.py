"""T040 · North-up flat map, with public clinic names joined by institution ID."""
import csv,json,hashlib
from pathlib import Path
def rows(path,enc='utf8'):
    with open(path,encoding=enc,newline='') as f:return list(csv.DictReader(f))
def checked(r):
    p=Path(r['path'])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
    return p
ev={r['evidence_id']:r for r in rows('control/evidence.csv')}
ds={r['dataset_id'][-3:]:r for r in rows('control/datasets.csv')}
s=checked(ev['EV-0076']).read_text(encoding='utf8')
data=s.split('const d=',1)[1].split(';\nconst $=',1)[0]
d=json.loads(data)
del d['buildings']
names={r['醫事機構代碼']:r['醫事機構名稱'] for r in rows(checked(ds['004']),'utf-8-sig')}
sites=[r for r in rows(checked(ds['020'])) if r['scope']=='pilot' and r['status']=='included']
assert [[round(float(r['x'])-303000),round(2769100-float(r['y']))] for r in sites]==d['clinics']
d['names']=[names[r['id']] for r in sites]
assert len(d['names'])==93 and all(d['names'])
s=s.replace(data,json.dumps(d,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c'))
def sub(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
def block(a,b,replacement=''):
    global s
    start=s.index(a)
    s=s[:start]+replacement+s[s.index(b,start):]
sub('UrbanAccess ｜ 臺北步行就醫地圖','UrbanAccess ｜ 臺北診所平面地圖')
sub('<button id=flat>俯視</button>','')
block('大安和萬華立體地圖','，按加減鍵縮放','大安和萬華平面地圖，拖曳或方向鍵平移')
sub('左鍵平移 · 右鍵旋轉','拖曳平移 · 滾輪縮放')
sub('建物高度示意','上北下南')
sub('每棟建築的實際步行時間和樓高都未實測。','未實測各戶的步行時間。')
sub('圖上白點只標兩區內已定位診所','地圖標示兩區內已定位的 93 間診所，名稱取自健保署名冊')
block('左鍵或單指拖曳平移。','點選地圖可看里別。','拖曳平移，滾輪或雙指縮放。點十字看診所名稱，點藍色數字放大相鄰診所。')
sub('<div id=hint','<div id=clinicName hidden role=status></div><div id=hint')
sub('</style>',"""#clinicName{position:absolute;z-index:3;background:#00121e;color:#fff;border:1px solid #47eaff;padding:6px 11px;max-width:min(92%,340px);border-radius:4px;font-size:14px;pointer-events:none}
#legend .clinic:before{content:'+';color:white;background:#003247;border:2px solid #47eaff;width:16px;height:16px;font:bold 16px/16px Arial;text-align:center;vertical-align:middle}
#legend{flex-wrap:wrap}#legend small{display:none}
@media(max-width:790px){#legend{font-size:11px;gap:4px 7px}}
</style>""")
sub('<span class=clinic style="--swatch:white">診所</span>','')
sub("const context=tab", """$('#legend').insertAdjacentHTML('beforeend','<span class=clinic>診所 · 藍色數字為間數</span>')
 const context=tab""")
sub('angle=-.14,tilt=.89,','')
sub('scale,co,si,t,z,tone','scale,tone')
block('function project','function dot',"""function project(x,y){return [W/2+scale*(x-dx),H*.49+scale*(y-dy)]}
function inverse(x,y){return [dx+(x-W/2)/scale,dy+(y-H*.49)/scale]}
""")
block(' for(const [i,x,y,k,ring] of d.buildings',' g.restore()')
sub('c.scale(scale,scale*t);c.rotate(angle)','c.scale(scale,scale)')
sub('Math.min(W/9150,(H-56)/4300)','Math.min(W/9150,Math.max(100,H-148)/5000)')
sub('co=Math.cos(angle);si=Math.sin(angle);t=Math.cos(tilt);z=Math.sin(tilt)','')
sub('co=Math.cos(angle);si=Math.sin(angle);t=Math.cos(tilt);','')
block(' ctx.save();ctx.translate(si',' ctx.scale(1/baseScale')
block(' if(fast){\n  // Batch',' if(selected>=0){')
sub(' if(tab)d.plans',' clinicLayer()\n if(tab)d.plans')
sub('function draw(fast=false){',Path('tools/markers.js').read_text(encoding='utf8')+'\nfunction draw(fast=false){\n if(activeClinic<0)tip.hidden=true')
sub(" $('#flat').setAttribute('aria-pressed',tilt===0)",'')
sub("$('#flat').onclick=()=>{tilt=tilt?0:.89;draw()}",'')
sub('tilt=.89;angle=-.14;','activeClinic=-1;')
sub('preview(-1);selected=i','preview(-1);activeClinic=-1;selected=i')
sub('W*.62/(Math.abs(co)*w+Math.abs(si)*h),H*.54/(t*(Math.abs(si)*w+Math.abs(co)*h))','W*.62/w,H*.54/h')
sub('[-2880,0,1.95],[1860,-150,1.84]', '[-2880,0,Math.min(2,(H-90)/4600/fitScale())],[1860,-150,Math.min(1.8,(H-90)/4600/fitScale())]')
block(" if(k=='ArrowRight'"," quick()", """ if(k=='ArrowRight'||k=='ArrowLeft')dx+=(k=='ArrowRight'?55:-55)/scale
 if(k=='ArrowUp'||k=='ArrowDown')dy+=(k=='ArrowUp'?-55:55)/scale
""")
sub('pan, zoom and yaw','pan and zoom')
sub(',Math.atan2(y-b,x-a)','')
sub('x,y,r,a]=pair()', 'x,y,r]=pair()')
sub('r,a,zoom,angle','r,zoom')
sub('cx,cy,r,a]=pair()','cx,cy,r]=pair()')
sub('angle=pinch.angle+a-pinch.a','')
block(' const turning=',' drag.x=x;', ' anchor(inverse(drag.x,drag.y),x,y)\n')
sub("if(!fingers.size&&e.pointerType==='mouse')preview(hit(e.offsetX,e.offsetY))","""if(!fingers.size&&e.pointerType==='mouse'){
   const mark=markerAt(e.offsetX,e.offsetY)
   canvas.style.cursor=mark?'pointer':'grab'
   preview(mark?-1:hit(e.offsetX,e.offsetY))
   if(activeClinic<0)showName(mark)
  }""")
sub('canvas.onpointerleave=()=>preview(-1)','canvas.onpointerleave=()=>{preview(-1);if(activeClinic<0)tip.hidden=true}')
sub('if(tap)choose(hit(e.offsetX,e.offsetY))','if(tap)selectMap(e.offsetX,e.offsetY)')
target=Path('portfolio/Clinics.html')
assert target.as_posix() not in [r['path'] for r in ev.values()]
target.write_text(s,encoding='utf8')
