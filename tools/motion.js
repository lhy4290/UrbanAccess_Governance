// Cache the ground in map space. Draw a lower-detail city while the camera moves.
const ground=document.createElement('canvas'),g=ground.getContext('2d')
const hover=$('#hover'),ink=hover.getContext('2d')
const world=new Path2D()
shape.forEach(s=>world.addPath(s))
const baseScale=.23
ground.width=2100;ground.height=1200
const bounds=d.land.map(parts=>{
 const points=parts.flat(),xs=points.map(p=>p[0]),ys=points.map(p=>p[1])
 return [Math.min(...xs),Math.min(...ys),Math.max(...xs),Math.max(...ys)]
})
let palette='',ratio=1,hoverId=-1,timer=0,drag=null,pinch=null,moving=false
const fingers=new Map()
function groundCache(){
 const key=tone.join('')
 if(palette===key)return
 palette=key
 g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,2100,1200)
 g.translate(1050,600);g.scale(baseScale,baseScale)
 shape.forEach((s,i)=>{g.fillStyle=skins[tone[i]][0];g.fill(s)})
 g.save();g.clip(world)
 streets.forEach((path,i)=>{g.strokeStyle=i?'#fff4ce92':'#d1fcf839';g.lineWidth=i?9:4;g.stroke(path)})
 for(const [i,x,y,k,ring] of d.buildings){
  g.fillStyle=skins[tone[i]][1];g.beginPath()
  for(const p of ring)g.lineTo(p[0],p[1])
  g.fill()
 }
 g.restore()
 g.strokeStyle='#d2efef99';g.lineWidth=4;g.stroke(world)
}
function view(c){
 c.translate(W/2,H*.49);c.scale(scale,scale*t);c.rotate(angle);c.translate(-dx,-dy)
}
function resize(){
 W=canvas.clientWidth;H=canvas.clientHeight
 ratio=Math.min(2,devicePixelRatio)
 for(const layer of [canvas,hover]){
  layer.width=Math.round(W*ratio);layer.height=Math.round(H*ratio)
  layer.getContext('2d').setTransform(ratio,0,0,ratio,0,0)
 }
}
function fitScale(){return Math.min(W/9150,(H-56)/4300)}
function draw(fast=false){
 if(!W)resize()
 if(!fast){cancelAnimationFrame(frame);frame=0;clearTimeout(timer);groundCache()}
 ctx.clearRect(0,0,W,H)
 co=Math.cos(angle);si=Math.sin(angle);t=Math.cos(tilt);z=Math.sin(tilt)
 scale=zoom*fitScale()
 ctx.save();view(ctx)
 ctx.strokeStyle='#97c9cc19';ctx.lineWidth=.6/scale;ctx.beginPath()
 for(let i=-12000;i<=12000;i+=500){ctx.moveTo(i,-12000);ctx.lineTo(i,12000);ctx.moveTo(-12000,i);ctx.lineTo(12000,i)}
 ctx.stroke()
 ctx.save();ctx.translate(si*100*z/t,co*100*z/t)
 ctx.fillStyle='#091f27';ctx.fill(world);ctx.restore()
 ctx.scale(1/baseScale,1/baseScale);ctx.drawImage(ground,-1050,-600)
 ctx.restore()
 if(fast){
  // Batch representative roof tops without allocating or sorting per-building paths.
  for(let a=0;a<4;a++){
   if(!tone.includes(a))continue
   ctx.fillStyle=skins[a][1];ctx.beginPath()
   for(let j=0;j<d.buildings.length;j++){
    const b=d.buildings[j]
    if(tone[b[0]]!==a||b[3]<8)continue
    const x=b[1]-dx,y=b[2]-dy,u=W/2+scale*(x*co-y*si)
    if(u<0||u>W)continue
    const v=H*.49+scale*(x*si+y*co)*t
    if(v<0||v>H+200)continue
    const h=(30+b[3]*b[3]*.58)*scale*z
    const w=Math.max(1,scale*14)
    ctx.fillRect(u,v-h,w,h)
    ctx.rect(u,v-h,w,Math.max(1,scale*8))
   }
   ctx.fillStyle=skins[a][3];ctx.fill()
  }
 }else{
  const sorted=[]
  for(const b of d.buildings){
   const [i,x,y,k,ring]=b,[u,v]=project(x,y)
   if(u< -100||v< -100||u>W+100||v>H+200)continue
   sorted.push([v,b])
  }
  sorted.sort((a,b)=>a[0]-b[0])
  for(const [,b] of sorted){
   const [i,x,y,k,ring]=b,clr=skins[tone[i]],pts=ring.map(([x,y])=>project(x,y)),h=(30+k*k*.58)*scale*z
   if(pts.length<3)continue
   if(h>.5)for(let j=0;j<pts.length;j++){
    const [a,b]=pts[j],[u,v]=pts[(j+1)%pts.length]
    ctx.fillStyle=clr[(u-a)*(v-b)>0?1:2];ctx.beginPath();ctx.moveTo(a,b);ctx.lineTo(u,v);ctx.lineTo(u,v-h);ctx.lineTo(a,b-h);ctx.fill()
   }
   ctx.beginPath();for(const [a,b] of pts)ctx.lineTo(a,b-h);ctx.fillStyle=clr[3];ctx.fill()
  }
 }
 if(!tab){
  for(const pt of d.clinics){const [x,y]=project(...pt);dot(x,y,3.4,'#143443');dot(x,y,2.2,'white')}
 }
 if(selected>=0){
  const outline=screenPath(selected)
  const outside=new Path2D(outline);outside.rect(-1,-1,W+2,H+2)
  ctx.fillStyle='#031321a6';ctx.fill(outside,'evenodd')
  ctx.fillStyle='#ffe37321';ctx.fill(outline)
  ctx.lineJoin='round';ctx.strokeStyle='#071927';ctx.lineWidth=7;ctx.stroke(outline)
  ctx.strokeStyle='#ffe568';ctx.lineWidth=3.5;ctx.stroke(outline)
  tag(ctx,selected,'#ffe568','#102331')
 }else if(focus===0&&zoom<1.4&&!tab){
  for(const [x,y,n] of [[-2980,-1740,'萬華區'],[2190,-2210,'大安區']]){
   let [a,b]=project(x,y);b-=13;ctx.fillStyle='#102933dd';ctx.fillRect(a-34,b-14,68,28);label(n,a,b)
  }
 }
 if(tab)d.plans[(tab===1?role:'first')+model].forEach((pt,i)=>{
  const [x,y]=project(...pt),a=x+(i-1)*14,b=y-29-i*12
  dot(x,y,4,'#fff');ctx.strokeStyle='#ffed7b';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(x,y);ctx.lineTo(a,b);ctx.stroke()
  dot(a,b,14,'#112f3e');dot(a,b,12,'#ffe27f');label(i+1,a,b,'#142c39')
 })
 if(!fast)syncUI()
}
function screenPath(i){
 const p=new Path2D()
 for(const ring of d.land[i]){
  ring.forEach(([x,y],j)=>{const [a,b]=project(x,y);if(j)p.lineTo(a,b);else p.moveTo(a,b)})
  p.closePath()
 }
 return p
}
function tag(c,i,bg,fg){
 const [,name,x,y]=d.places[i], [u,v]=project(x,y)
 if(u<0||v<0||u>W||v>H)return
 const a=Math.max(42,Math.min(W-42,u)),b=v<85?v+44:v-42
 c.save();c.strokeStyle=bg;c.lineWidth=2;c.beginPath();c.moveTo(u,v);c.lineTo(a,b);c.stroke()
 c.fillStyle=bg;c.beginPath();c.arc(u,v,5,0,Math.PI*2);c.fill()
 c.fillRect(a-38,b-14,76,28);c.fillStyle=fg;c.font='bold 15px Microsoft JhengHei';c.textAlign='center';c.textBaseline='middle';c.fillText(name,a,b);c.restore()
}
function syncUI(){
 all('[data-focus]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.focus===focus))
 $('#flat').setAttribute('aria-pressed',tilt===0)
 $('#hint').hidden=$('#clear').hidden=selected<0;$('#village').value=selected
 if(selected<0)return
 const [v,n]=d.places[selected],rs=lookup[selected]
 $('#hint').innerHTML='<b>'+district(v)+' · '+n+'</b>'+(tab?'　圖表仍為兩區合計':rs.map(r=>'<br>'+(r.group=='adult'?'18–64':'65+')+' 歲　'+num(r.weight)+' 人　最近診所 '+(isFinite(+r.nearest_min)?(+r.nearest_min).toFixed(1)+' 分':'無路徑')).join(''))
}
function hit(x,y){
 const [a,b]=inverse(x,y)
 ctx.save();ctx.resetTransform()
 const i=bounds.findIndex(([l,u,r,v],i)=>a>=l&&a<=r&&b>=u&&b<=v&&ctx.isPointInPath(shape[i],a,b))
 ctx.restore();return i
}
function preview(i){
 if(i===hoverId)return
 hoverId=i;ink.clearRect(0,0,W,H)
 if(i<0||selected===i)return
 const p=screenPath(i)
 ink.fillStyle='#ffffff26';ink.fill(p)
 ink.strokeStyle='#152432';ink.lineWidth=4;ink.stroke(p)
 ink.strokeStyle='#fff';ink.lineWidth=2;ink.stroke(p)
 tag(ink,i,'#fff','#102331')
}
function choose(i){
 preview(-1);selected=i
 if(i>=0){
  const [l,u,r,v]=bounds[i],w=r-l,h=v-u
  dx=(l+r)/2;dy=(u+v)/2;focus=-1
  zoom=Math.min(9,Math.max(1,Math.min(W*.62/(Math.abs(co)*w+Math.abs(si)*h),H*.54/(t*(Math.abs(si)*w+Math.abs(co)*h)))/fitScale()))
 }
 draw()
}
function reset(i){
 preview(-1);focus=i;[dx,dy,zoom]=[[0,0,1],[-2880,0,1.95],[1860,-150,1.84]][i]
 tilt=.89;angle=-.14;selected=-1;draw()
}
$('#clear').onclick=()=>choose(-1)
all('[data-focus]').forEach(b=>b.onclick=()=>reset(+b.dataset.focus))
$('#flat').onclick=()=>{tilt=tilt?0:.89;draw()}
function op(k){
 if(k=='Home')return reset(0)
 if(k=='Escape')return choose(-1)
 if(k=='+'||k=='='||k=='-')zoom=Math.min(9,Math.max(.55,zoom*(k=='-'?.8:1.25)))
 if(k=='ArrowRight'||k=='ArrowLeft')angle+=k=='ArrowRight'?.23:-.23
 if(k=='ArrowUp'||k=='ArrowDown')tilt=Math.min(1.19,Math.max(0,tilt+(k=='ArrowUp'?-.12:.12)))
 quick()
}
all('[data-op]').forEach(b=>b.onclick=()=>op(b.dataset.op))
canvas.onkeydown=e=>{if(['Escape','ArrowRight','ArrowLeft','ArrowUp','ArrowDown','+','=','-','Home'].includes(e.key)){e.preventDefault();op(e.key)}}
function pair(){
 const [[a,b],[x,y]]=[...fingers.values()]
 return [(x+a)/2,(b+y)/2,Math.max(1,Math.hypot(a-x,b-y))]
}
function quick(){
 preview(-1)
 if(!frame)frame=requestAnimationFrame(()=>{frame=0;draw(true)})
 clearTimeout(timer)
 if(!fingers.size)timer=setTimeout(()=>draw(),145)
}
canvas.onwheel=e=>{
 e.preventDefault();const p=inverse(e.offsetX,e.offsetY)
 zoom=Math.min(9,Math.max(.55,zoom*Math.exp(-.001*e.deltaY)))
 scale=fitScale()*zoom
 const q=inverse(e.offsetX,e.offsetY);dx+=p[0]-q[0];dy+=p[1]-q[1];quick()
}
canvas.onpointerdown=e=>{
 clearTimeout(timer);preview(-1)
 canvas.setPointerCapture(e.pointerId);fingers.set(e.pointerId,[e.offsetX,e.offsetY])
 if(fingers.size>1){pinch=[...pair(),zoom,dx,dy,scale];drag=null;return}
 moving=false;drag=[e.offsetX,e.offsetY,angle,tilt,dx,dy]
}
canvas.onpointermove=e=>{
 if(!fingers.has(e.pointerId)){if(!fingers.size&&e.pointerType==='mouse')preview(hit(e.offsetX,e.offsetY));return}
 fingers.set(e.pointerId,[e.offsetX,e.offsetY])
 if(pinch){
  const [a,b,r,m,u,v,s]=pinch,[x,y,l]=pair()
  zoom=Math.max(.55,Math.min(9,m*l/r))
  const X=(a-W/2)/s-(x-W/2)*m/(s*zoom),Y=((b-H*.49)/s-(y-H*.49)*m/(s*zoom))/t
  dx=u+X*co+Y*si;dy=v-X*si+Y*co;quick();return
 }
 if(!drag)return
 const [x,y,a,b,u,v]=drag,X=e.offsetX-x,Y=e.offsetY-y
 if(!moving&&Math.hypot(X,Y)<5)return
 moving=true
 if(e.shiftKey){dx=u-(X*co+Y*si/t)/scale;dy=v-(-X*si+Y*co/t)/scale}
 else{angle=a+X*.006;tilt=Math.min(1.19,Math.max(0,b+Y*.005))}
 quick()
}
canvas.onpointerleave=()=>preview(-1)
canvas.onpointercancel=canvas.onpointerup=canvas.onlostpointercapture=e=>{
 if(!fingers.delete(e.pointerId))return
 const tap=e.type==='pointerup'&&drag&&!moving&&!pinch
 drag=pinch=null
 if(tap)choose(hit(e.offsetX,e.offsetY))
 else if(!fingers.size)quick()
}
window.onresize=()=>{resize();draw()}
panel()
