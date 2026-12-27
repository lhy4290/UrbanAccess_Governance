let markers=[],activeClinic=-1
const tip=$('#clinicName')
function markerAt(x,y){
 return markers.find(m=>Math.hypot(x-m.x,y-m.y)<(m.ids.length>1?16:13))
}
function clinicLayer(){
 const groups=[]
 for(let i=0;i<d.clinics.length;i++){
  const [x,y]=project(...d.clinics[i])
  if(x< -16||y< -16||x>W+16||y>H+16)continue
  const group={x,y,ids:[i]}
  for(;;){
   const j=groups.findIndex(m=>Math.hypot(m.x-group.x,m.y-group.y)<(m.ids.length+group.ids.length>2?31:26))
   if(j<0)break
   const other=groups.splice(j,1)[0],a=group.ids.length,b=other.ids.length
   group.x=(group.x*a+other.x*b)/(a+b)
   group.y=(group.y*a+other.y*b)/(a+b)
   group.ids.push(...other.ids)
  }
  groups.push(group)
 }
 markers=groups
 for(const {x,y,ids} of groups){
  const multi=ids.length>1,r=multi?13:10
  dot(x,y,r+2,'#00101c')
  dot(x,y,r,'#47eaff')
  if(multi)label(ids.length,x,y,'#00111c')
  else{
   dot(x,y,r-2,'#003247')
   ctx.fillStyle='#fff'
   ctx.fillRect(x-5.5,y-1.7,11,3.4)
   ctx.fillRect(x-1.7,y-5.5,3.4,11)
  }
 }
 if(activeClinic>=0){
  const m=groups.find(g=>g.ids.includes(activeClinic))
  if(m){
   ctx.strokeStyle='#c2ff25';ctx.lineWidth=3;ctx.beginPath();ctx.arc(m.x,m.y,17,0,7);ctx.stroke()
   showName(m)
  }else tip.hidden=true
 }
}
function showName(m){
 tip.hidden=!m
 if(!m)return
 tip.textContent=m.ids.length===1?d.names[m.ids[0]]:zoom>=24?m.ids.map(i=>d.names[i]).join('、'):m.ids.length+' 間診所 · 點擊放大'
 tip.style.left=Math.max(4,Math.min(W-tip.offsetWidth-4,m.x-tip.offsetWidth/2))+'px'
 tip.style.top=Math.max(4,Math.min(H-tip.offsetHeight-4,m.y>tip.offsetHeight+32?m.y-tip.offsetHeight-22:m.y+22))+'px'
}
function selectMap(x,y){
 const m=markerAt(x,y)
 activeClinic=-1;tip.hidden=true;preview(-1)
 if(!m){choose(hit(x,y));return}
 if(m.ids.length>1&&zoom<24){
  const position=inverse(m.x,m.y)
  dx=position[0];dy=position[1];zoom=Math.min(24,zoom*2.6);focus=-1
 }else activeClinic=m.ids[0]
 draw()
}

