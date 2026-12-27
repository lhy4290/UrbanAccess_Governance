// Keep the ground location below the moving midpoint through pan, zoom and yaw.
function camera(){
 co=Math.cos(angle);si=Math.sin(angle);t=Math.cos(tilt);scale=fitScale()*zoom
}
function anchor(point,x,y){
 camera()
 const q=inverse(x,y)
 dx+=point[0]-q[0];dy+=point[1]-q[1]
}
function pair(){
 const [[a,b],[x,y]]=[...fingers.values()]
 return [(x+a)/2,(b+y)/2,Math.max(1,Math.hypot(x-a,y-b)),Math.atan2(y-b,x-a)]
}
function quick(){
 preview(-1)
 if(!frame)frame=requestAnimationFrame(()=>{frame=0;draw(true)})
 clearTimeout(timer)
 if(!fingers.size)timer=setTimeout(()=>draw(),145)
}
canvas.onwheel=e=>{
 e.preventDefault()
 if(pinch)return
 camera()
 const p=inverse(e.offsetX,e.offsetY)
 zoom=Math.min(24,Math.max(.4,zoom*Math.exp(-.00052*Math.max(-160,Math.min(160,e.deltaY*(e.deltaMode===1?32:e.deltaMode===2?120:1))))))
 anchor(p,e.offsetX,e.offsetY)
 quick()
}
canvas.oncontextmenu=e=>e.preventDefault()
canvas.onpointerdown=e=>{
 if(fingers.size>=2||e.button===1)return
 clearTimeout(timer);preview(-1);camera()
 canvas.setPointerCapture(e.pointerId)
 fingers.set(e.pointerId,[e.offsetX,e.offsetY])
 if(fingers.size===2){
  const [x,y,r,a]=pair()
  pinch={point:inverse(x,y),r,a,zoom,angle}
  drag=null;moving=true
  return
 }
 moving=false
 drag={x:e.offsetX,y:e.offsetY,tap:e.button===0&&!e.shiftKey}
}
canvas.onpointermove=e=>{
 if(!fingers.has(e.pointerId)){
  if(!fingers.size&&e.pointerType==='mouse')preview(hit(e.offsetX,e.offsetY))
  return
 }
 const x=e.offsetX,y=e.offsetY
 fingers.set(e.pointerId,[x,y])
 if(pinch){
  const [cx,cy,r,a]=pair()
  zoom=Math.max(.4,Math.min(24,pinch.zoom*r/pinch.r))
  angle=pinch.angle+a-pinch.a
  anchor(pinch.point,cx,cy)
  quick();return
 }
 if(!drag)return
 const X=x-drag.x,Y=y-drag.y
 if(!moving&&Math.hypot(X,Y)<5)return
 moving=true
 const turning=!!(e.buttons&2)||e.shiftKey
 const both=(e.buttons&3)===3
 const point=inverse(drag.x,drag.y)
 if(turning){
  angle+=X*.006
  if(!both)tilt=Math.min(1.19,Math.max(0,tilt+Y*.005))
 }
 if(!turning||both)anchor(point,x,y)
 else camera()
 drag.x=x;drag.y=y
 quick()
}
canvas.onpointerleave=()=>preview(-1)
canvas.onpointercancel=canvas.onpointerup=canvas.onlostpointercapture=e=>{
 if(!fingers.delete(e.pointerId))return
 const tap=e.type==='pointerup'&&drag?.tap&&!moving&&!pinch&&e.button===0
 drag=pinch=null
 if(fingers.size){
  const [x,y]=fingers.values().next().value
  drag={x,y,tap:false};moving=true
 }else if(tap)choose(hit(e.offsetX,e.offsetY))
 else quick()
}
