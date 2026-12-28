const routes={overview:home,model:modelLab,decision:decisionLab,stress:stressLab,policy:policyLab,evidence:archive}
let route
Object.assign(S,{nodes:true,low:false,pool:false,policy:'eff',pin:'',saved:[],mode:'fixed'})
const selected=()=>registry[plans().find(p=>p.model===S.model).id]
const button=(k,v,t)=>'<button data-set="'+k+'" value="'+v+'" aria-pressed="'+(S[k]===v)+'">'+t+'</button>'
const tick=(key,t)=>'<label class="layer"><input type="checkbox" data-flag="'+key+'" '+(S[key]?'checked':'')+'>'+t+'</label>'
const go=(id,t)=>'<a class="go" href="#'+id+'">'+t+' →</a>'
const layout=(left,center,right)=>'<div class="lab"><aside>'+left+'</aside><div>'+center+'</div><aside>'+right+'</aside></div>'
function render(){
 $('#context').innerHTML='<b>Verified results</b><span>'+C.version+' · '+C.analysis+'</span><span>'+S.model+' / '+models[S.model]+'</span><span>'+selected().id+' · '+S.role+'</span><span>Live unavailable · no registered job service</span>'
 $('main').innerHTML=routes[route]()
 all('nav a').forEach(a=>a.toggleAttribute('aria-current',a.hash==='#'+route))
 attach()
}
function navigate(){
 route=Object.hasOwn(routes,location.hash.slice(1))?location.hash.slice(1):'overview'
 S.point=null;S.v=''
 if(route==='overview'){S.area='all';S.scenario='ref';S.role='first'}
 if(route==='decision'||route==='stress'||route==='policy'){
 S.area='all'
 if(route==='decision')S.scenario='ref'
 }
 if(route==='policy'){S.role='first'}
 if(route==='model'){S.role='first';S.scenario='ref'}
 fit();render();window.scrollTo(0,0)
}
function change(k,v){
 S[k]=v
 if(['plan','role','area','v','model'].includes(k)){
 S.point=null;if(k!=='v')S.v='';if(k!=='model'||route!=='model')fit(S.v)
 }
 if(k==='role')S.scenario='ref'
 if(k==='pool'&&!v)S.point=null
 if(k==='low'&&v)S.nodes=true
 if(k==='nodes'&&!v)S.low=false
 render()
}
document.onchange=e=>{
 let t=e.target,d=t.dataset
 if(d.key)change(d.key,t.value)
 if(d.flag)change(d.flag,t.checked)
 if(d.layer){layers[d.layer]=t.checked;S.point=null;render()}
 if(d.action)action(d.action,t.value)
}
function modal(html){$('#source').innerHTML=html;$('dialog').showModal();$('dialog').scrollTop=0}
document.onclick=e=>{
 let t=e.target.closest('button');if(!t)return
 let d=t.dataset
 if(d.set)change(d.set,t.value)
 if(d.zoom)zoom(+d.zoom)
 if(d.site)locate(d.site)
 if(d.action)action(d.action,t.value)
 if(d.proof){
 let i=+d.proof
 modal('<p>'+esc(route==='evidence'?'All archived conditions':i===1?'Pilot geography':route==='policy'?'B3 · A2 reference and E3 first plans':route==='overview'&&i===3?'Six held-out cases · first plans':i===2?areas[S.area]+' · '+ages[S.age]+' · '+S.t+' min':selected().id+' · '+scenarios[S.scenario])+'</p>'+lineage(i)+(i>2?planTable():''))
 }
 if('summary'in d)download('UrbanAccess.txt',C.version+' · '+C.analysis+' · Local review only\n'+summary())
}
$('#date').textContent=C.analysis
window.onhashchange=navigate;navigate()
