const $=q=>document.querySelector(q),all=q=>[...document.querySelectorAll(q)],join=(a,f)=>a.map(f).join(''),esc=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;')
const fmt=n=>n==null||n===''?'Unavailable':(+n).toLocaleString('en-US',{maximumFractionDigits:3}),pct=n=>n==null?'Unavailable':(+n*100).toFixed(2)+'%',pp=n=>n==null||n===''?'Unavailable':(+n).toFixed(3)+' pp'
const M=Object.keys(D.cfg.speeds_kmh),C=D.style,colors=Object.fromEntries(M.map((m,i)=>[m,C.models[i]])),models={A0:'Straight line',A1:'Walking network',A2:'Age-specific network'},areas={all:'Both districts','63000030':'Da’an 大安','63000070':'Wanhua 萬華'},ages={adult:'18–64',older:'65+'}
const S={area:'all',age:'older',model:'A2',t:String(D.cfg.threshold_min),scenario:'ref',mode:'fixed',view:'compare',plan:'all',role:'first',v:'',point:null,table:false}
const layers={boundary:true,water:true,roads:true,clinic:true,candidate:false,origin:false},symbols={boundary:'□ Village boundaries',water:'≈ Water',roads:'─ Walking network',clinic:'✚ Existing clinics',candidate:'◇ Hypothetical sites',origin:'● Demand nodes'}
const lead=(k,t,d)=>'<div class="lead"><div class="eyebrow">'+k+'</div><h1>'+t+'</h1><p>'+d+'</p></div>'
const select=(k,label,o)=>'<label>'+label+'<select data-key="'+k+'">'+join(Object.entries(o),([v,t])=>'<option value="'+v+'" '+(S[k]===v?'selected':'')+'>'+esc(t)+'</option>')+'</select></label>'
const table=(heads,rows)=>'<div class="scroll"><table><thead><tr>'+join(heads,h=>'<th>'+h+'</th>')+'</tr></thead><tbody>'+join(rows,r=>'<tr>'+join(r,x=>'<td>'+x+'</td>')+'</tr>')+'</tbody></table></div>'
const trace=(i,label='View evidence')=>'<button class="plain" data-proof="'+i+'">'+label+'</button>'
const metric=(i,label,x)=>'<button class="metric" title="Open evidence" data-proof="'+i+'">'+label+'<b>'+x+'</b></button>'
const inside=k=>S.area==='all'||k.startsWith(S.area),codes=()=>Object.keys(D.v).filter(inside)
const speeds=()=>join(M,m=>'<p><strong style="color:'+colors[m]+'">'+m+'</strong> · '+models[m]+'<small>'+D.cfg.speeds_kmh[m].join(' / ')+' km/h · 18–64 / 65+</small></p>')+'<small>Assumed speeds. A2 is a reference, not measured travel.</small>'
const area=()=>select('area','Study area',areas),age=()=>select('age','Age',ages),village=()=>select('v','Locate village',{'':'Choose a village',...Object.fromEntries(codes().map(k=>[k,D.v[k].name]))})
const time=(k,m)=>D.v[k].time[m+S.age],mins=x=>x==null?'Unreachable':x.toFixed(2)+' min'
function info(){
 let p=route==='urban'?S.point:null,v=D.v[S.v]
 return (p?'<h3>'+symbols[p.kind]+'</h3><p>'+esc(p.name)+' · ID '+p.id+'</p>':'')+(v?'<h2>'+esc(v.name)+'</h2><p>'+fmt(v.pop)+' adults · '+fmt(v.old)+' aged 65+</p>'+table(['Model',ages[S.age],'≤ '+S.t+' min'],M.map(m=>[m,mins(time(S.v,m)),time(S.v,m)==null?'Unreachable':time(S.v,m)<=S.t?'Yes':'No']))+trace(2,'Travel time sources'):'<p>Select a village or marker to inspect its population and nearest clinic.</p>')
}
function urban(){
 let pts=D.points.filter(p=>inside(p.v))
 return lead('01 / Urban Explorer','Where are clinics within walking distance?','Explore the two Taipei districts. Each demand point represents a village, not an individual home.')+
 '<div class="filters">'+area()+village()+age()+tools()+'</div><div class="workspace"><div>'+map('urban')+'<div class="legend">North up · EPSG:3826 · Drag to pan, scroll to zoom. '+trace(1)+'</div></div><aside><h2>Map layers</h2>'+join(Object.keys(layers),k=>'<label class="layer"><input type="checkbox" data-layer="'+k+'" '+(layers[k]?'checked':'')+'>'+symbols[k]+(k in {clinic:1,candidate:1,origin:1}?' · '+pts.filter(p=>p.kind===k).length:'')+'</label>')+'<section id="info">'+info()+'</section></aside></div><small>Only pilot clinics are mapped. Baseline travel also allows eligible nearby clinics outside the pilot. Zoom for minor paths.</small>'
}
