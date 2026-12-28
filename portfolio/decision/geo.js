const map=m=>'<div class="map"><canvas tabindex="0" aria-label="Interactive map '+m+'" data-map="'+m+'"></canvas><output></output><div hidden class="tip"></div></div>'
const tools=()=>'<div class="tools"><button data-zoom="1.35" aria-label="Zoom in">+</button><button data-zoom=".74" aria-label="Zoom out">−</button><button data-zoom="0">Reset view</button></div>'
function path(lines){
 let p=new Path2D()
 for(let l of lines){p.moveTo(...l[0]);for(let i=1;i<l.length;i++)p.lineTo(...l[i])}
 return p
}
const polys=Object.fromEntries(Object.entries(D.v).map(([k,v])=>[k,path(v.poly.flat())])),districts=D.districts.map(a=>path(a.flat())),water=D.water.map(([k,l])=>[k,path([l])])
let view,frame,roads
function fit(id){
 let a=(id?[id]:codes()).flatMap(k=>D.v[k].poly.flat(2)),x=a.map(p=>p[0]),y=a.map(p=>p[1])
 let l=Math.min(...x),r=Math.max(...x),b=Math.min(...y),t=Math.max(...y)
 view={x:(l+r)/2,y:(t+b)/2,w:r-l,h:t-b,z:1}
}
function zoom(f,c,x=0,y=0){
 if(!f){fit();S.v='';S.point=null;render();return}
 else{
 let z=Math.min(50,Math.max(.4,view.z*f)),k=(1-view.z/z)/(c?.scale||1)
 view.x+=x*k;view.y-=y*k;view.z=z
 }
 redraw()
}
function redraw(){cancelAnimationFrame(frame);frame=requestAnimationFrame(()=>all('canvas').forEach(draw))}
function draw(c){
 let w=c.clientWidth,h=c.clientHeight,d=Math.min(devicePixelRatio,2),m=c.dataset.map,u=m==='urban',plan=m==='decision',base=u||plan
 if(!view)fit()
 let s=c.scale=.92*view.z*Math.min(w/view.w,h/view.h)
 c.width=w*d;c.height=h*d
 let a=c.getContext('2d'),X=x=>w/2+(x-view.x)*s,Y=y=>h/2-(y-view.y)*s
 a.scale(d,d);a.save();a.translate(X(0),Y(0));a.scale(s,-s)
 function stroke(p,color,n){a.lineWidth=n/s;a.strokeStyle=color;a.stroke(p)}
 for(let k of codes()){
 let p=polys[k],fill=base?'#fcfbf6':shade(k,m)
 a.fillStyle=fill||'#ccc';a.fill(p,'evenodd')
 if(!fill){a.save();a.clip(p,'evenodd');let l=new Path2D()
 for(let j=-h;j<w;j+=7){let x=view.x+(j-w/2)/s;l.moveTo(x,view.y+h/2/s);l.lineTo(x+h/s,view.y-h/2/s)}
 stroke(l,'#65717c',1);a.restore()}
 }
 if(base&&(plan||layers.roads)&&roads)roads.forEach((p,i)=>{if(i||s>.13)stroke(p,[C.walk,C.secondary,'#c39392'][i],[.65,1,1.45][i])})
 if((base&&!u)||layers.water)for(let [k,p] of water){if(k==='surface'){a.fillStyle=C.water;a.fill(p)}else stroke(p,C.water,k==='river'?3:1)}
 if((base&&!u)||layers.boundary){
 for(let k of codes())stroke(polys[k],base?'#abaeaa':'#fcfbf6',.8)
 districts.forEach((p,i)=>{if(inside(['63000070','63000030'][i]))stroke(p,C.edge,1.5)})
 }
 if(S.v&&inside(S.v)){stroke(polys[S.v],'white',5);stroke(polys[S.v],'#762e43',3)}
 a.restore();c.hits=[]
 for(let p of D.points){
 if(!inside(p.v)||!(u?layers[p.kind]:plan?p.kind==='clinic'||p.kind==='candidate'&&((S.pool&&route!=='policy')||sites(p.id).length):p.kind==='origin'&&(S.nodes||time(p.v,m.includes('-')?m.slice(0,2):m)==null)))continue
 let x=X(p.x),y=Y(p.y)
 if(x<-12||y<-12||x>w+12||y>h+12)continue
 if(!base&&S.low){let t=time(p.v,m.slice(0,2));if(t!==null&&t<=+S.t)continue}c.hits.push({x,y,p})
 }
 if(plan)c.hits.sort((a,b)=>sites(a.p.id).length-sites(b.p.id).length)
 let labels=c.hits.filter(t=>plan&&sites(t.p.id).length).map(({x,y})=>[x-10,y-10,x+10,y+10])
 for(let {x,y,p} of c.hits){
 let clinic=p.kind==='clinic',ms=plan&&!clinic?sites(p.id):[],r=!base?(w<420?2.1:3):ms.length?9:clinic?(plan?3:5):4
 if(!base){
 let t=time(p.v,m.includes('-')?m.slice(0,2):m)
 if(t===null){a.font='bold 15px Arial';a.lineWidth=3;a.strokeStyle='white';a.strokeText('×',x-5,y+5);a.fillStyle='#512c37';a.fillText('×',x-5,y+5);continue}
 if(S.low&&t<=+S.t)continue
 }
 a.save();a.translate(x,y);a.beginPath()
 if(clinic){for(let i=0;i<4;i++){a.lineTo(-r*.34,-r*.34);a.lineTo(-r*.34,-r);a.lineTo(r*.34,-r);a.rotate(Math.PI/2)}}
 else if(ms.length>1||p.kind==='origin')a.arc(0,0,r,0,7)
 else {a.rotate(Math.PI/4);a.rect(-r*.78,-r*.78,r*1.56,r*1.56)}
 a.closePath();a.lineWidth=base?2:1;a.strokeStyle='white';a.stroke()
 a.fillStyle=clinic?C.clinic:ms.length>1?C.ink:colors[ms[0]]||(p.kind==='origin'?(base?C.primary:time(p.v,m.slice(0,2))>+S.t?'#a5303a':'#23343d'):'#faf8ed');a.fill()
 if(p.kind==='candidate'){a.strokeStyle=ms.length?'#fff':'#ac7126';a.lineWidth=1.4;a.stroke()}
 a.restore()
 if(ms.length){
 a.font='bold 12px Segoe UI';let label=ms.join('/'),width=a.measureText(label).width
 for(let [dx,dy] of [[12,-6],[-width-12,-6],[12,14],[-width-12,14],[0,-15],[0,25]]){
 let l=x+dx,t=y+dy
 if(l<1||l+width>=w||t<15||t>h-2||labels.some(b=>l<b[2]&&l+width>b[0]&&t>b[1]&&t-13<b[3]))continue
 labels.push([l-2,t-14,l+width+2,t+3]);a.fillStyle=C.ink;a.strokeStyle='white';a.lineWidth=3;a.strokeText(label,l,t);a.fillText(label,l,t);break
 }
 }
 if(p===S.point){a.beginPath();a.arc(x,y,r+4,0,7);a.strokeStyle='#913e4d';a.lineWidth=2;a.stroke()}
 }
 if(base&&S.area==='all'&&view.z<=1.1&&w>=340){
 a.font='600 13px Segoe UI';a.fillStyle=C.ink
 for(let [code,name] of [['63000070','Wanhua 萬華'],['63000030','Da’an 大安']]){
 let points=codes().filter(k=>k.startsWith(code)).flatMap(k=>D.v[k].poly.flat(2)),xs=points.map(p=>p[0]),ys=points.map(p=>p[1])
 let x=X((Math.min(...xs)+Math.max(...xs))/2)-a.measureText(name).width/2,y=Y(Math.max(...ys))-6
 if(y>=14&&x>=0&&x+a.measureText(name).width<w){a.strokeStyle=C.paper;a.lineWidth=4;a.strokeText(name,x,y);a.fillText(name,x,y)}
 }
 }
 let n=[.1,.2,.5,1,2,5,10,20,50,100,200,500,1000,2000,5000].filter(i=>i*s<w*.25).pop()||1
 c.nextElementSibling.style.width=n*s+'px';c.nextElementSibling.textContent=n+' m'
 a.fillStyle=C.ink;a.font='bold 13px Segoe UI';a.fillText('↑ N',12,21)
}
function attach(){
 if($('.map')&&['urban','decision'].includes($('canvas').dataset.map)&&!$('#streets')){
 let tag=document.createElement('script');tag.id='streets';tag.src='streets.js'
 tag.onload=()=>{roads=window.streets.map(lines=>{let p=new Path2D();for(let [x,y,u,v] of lines){p.moveTo(x,y);p.lineTo(u,v)}return p});window.streets=null;redraw()};document.head.append(tag)}
 for(let c of all('canvas')){
 let down,tip=c.parentElement.lastElementChild,m=c.dataset.map
 function hit(e){
 let x=e.offsetX,y=e.offsetY,p=c.hits?.filter(t=>Math.hypot(x-t.x,y-t.y)<10).sort((a,b)=>Math.hypot(x-a.x,y-a.y)-Math.hypot(x-b.x,y-b.y))[0]?.p
 let a=c.getContext('2d');a.save();a.resetTransform()
 let k=p?.v||codes().find(k=>a.isPointInPath(polys[k],view.x+(x-c.clientWidth/2)/c.scale,view.y-(y-c.clientHeight/2)/c.scale,'evenodd'));a.restore()
 return {p,k}
 }
 c.onwheel=e=>{e.preventDefault();zoom(Math.exp(-Math.sign(e.deltaY)*.1),c,e.offsetX-c.clientWidth/2,e.offsetY-c.clientHeight/2)}
 c.onpointerdown=e=>{c.setPointerCapture(e.pointerId);down=[e.clientX,e.clientY,view.x,view.y];tip.hidden=true}
 c.onpointercancel=()=>down=null
 c.onpointerleave=()=>tip.hidden=true
 c.onpointermove=e=>{
 if(down){view.x=down[2]-(e.clientX-down[0])/c.scale;view.y=down[3]+(e.clientY-down[1])/c.scale;redraw();return}
 let {k,p}=hit(e);tip.hidden=!k
 if(k){tip.textContent=(p?symbols[p.kind]+' · '+p.name+'\n':'')+D.v[k].name+' · '+fmt(D.v[k].pop)+' adults'+(['urban','decision'].includes(m)?'':'\n'+describe(k,m));tip.style.left=Math.max(0,Math.min(e.offsetX+11,c.clientWidth-tip.offsetWidth))+'px';tip.style.top=Math.max(0,e.offsetY-tip.offsetHeight-6)+'px'}
 }
 c.onpointerup=e=>{
 let click=down&&Math.hypot(e.clientX-down[0],e.clientY-down[1])<5;down=null
 if(!click)return
 let {k,p}=hit(e);S.v=k||'';S.point=p
 if($('#info'))$('#info').innerHTML=m==='decision'?inspectSite():info()
 if($('[data-key=v]'))$('[data-key=v]').value=S.v
 redraw()
 }
 }
 redraw()
}
window.onresize=redraw
