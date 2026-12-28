const sites=id=>plans().filter(p=>p.sites.includes(id)&&(S.plan==='all'||S.model===p.model)).map(p=>p.model)
const members=id=>plans().filter(p=>p.sites.includes(id)).map(p=>p.model)
function siteInfo(){
 let p=S.point
 return p?'<h3>'+symbols[p.kind]+'</h3>'+esc(p.name)+' · '+esc(D.v[p.v].name)+'<p>ID '+p.id+' · '+(members(p.id).join(' / ')||'Existing')+'</p>':S.v?esc(D.v[S.v].name):'Select a marker for its ID and plan membership.'
}
function decision(){
 let r=scores(),x=r.find(a=>a.model===S.model),alt=S.role==='alternate',ids=[...new Set(plans().flatMap(p=>p.sites))]
 return lead('04 / Decision Lab','What changes when the sites stay fixed?','Each model selects '+D.cfg.primary_k+' hypothetical sites. Switch the evaluation conditions to test the same locations across both districts.')+
 '<div class="filters">'+select('plan','Show sites',{all:'All plans',one:'Focus only'})+model()+select('role','Optimal solution',{first:'First solution',alternate:'Alternative · reference only'})+(alt?'<small>Alternative stress results unavailable</small>':scenario())+tools()+'</div><div class="workspace"><div>'+map('decision')+'<div class="legend">✚ Clinic '+join(M,m=>'<b><span style="color:'+colors[m]+'">◆</span> '+m+'</b>')+' ● Shared in view · Select a site below</div><div class="chips">'+join(ids.filter(id=>sites(id).length),id=>'<button data-site="'+id+'" aria-pressed="'+(S.point?.id===id)+'">'+id+' · '+members(id).join('/')+'</button>')+'</div><div id="info">'+siteInfo()+'</div></div><aside><h2>'+S.model+' · '+models[S.model]+'</h2><p>'+scenarios[S.scenario]+' · '+S.role+'</p>'+metric(4,'Adults covered',fmt(x.covered))+metric(4,'Coverage at age 65+',pct(x.older))+metric(4,'Regret vs scenario optimum',pp(x.regret_pp))+trace(4)+'<p class="note">The benchmark can move sites. These plans cannot. A2 is the comparison assumption, not observed reality.</p></aside></div>'+
 '<section><h2>Same conditions, different choices</h2>'+comparison(r)+definitions+'</section><div class="pair">'+(alt?similarity():stress())+'<section class="panel"><h2>Could the models agree?</h2><p>'+fmt(D.ties[0].also_ref_optimal)+' triples are optimal under all three models. A loss for one first solution is not inevitable.</p>'+table(['Model','Optimal triples','Min gain','Max gain'],D.ties.map(a=>[a.model,fmt(a.optimal_triples),fmt(a.min_ref_gain),fmt(a.max_ref_gain)]))+'<small>Additional adults covered under the A2 reference across tied solutions. Only archived example plans are mapped.</small></section></div>'
}
const summary=()=> 'In Da’an and Wanhua, the first fixed plans left gaps of '+scores('ref','first').map(x=>x.model+' '+pp(x.regret_pp)).join(', ')+' to the A2 reference optimum. '+D.ties[0].also_ref_optimal+' site combinations were optimal under all three models. The first choice matters, but the loss is avoidable. These estimates describe potential access, not actual visits or health outcomes.'
const links={urban:['Urban Explorer','Find clinics, paths and demand points.'],access:['Accessibility Lab','Compare walking times by age.'],experiment:['Experiment Lab','Check age gaps and stress tests.'],decision:['Decision Lab','Inspect fixed sites and alternatives.']}
function overview(){
 let a=scores('ref','first')
 return lead('Taipei / Da’an 大安 + Wanhua 萬華','Can a walking model change where clinics go?','We used three ways to estimate a walk, chose '+D.cfg.primary_k+' service sites with each, then held the locations fixed and tested them under identical conditions.')+
 '<div class="numbers">'+join(['Registered adults','Demand nodes','Pilot clinics','Candidate sites'],(t,i)=>metric(1,t,fmt(i?D.points.filter(p=>p.kind===['','origin','clinic','candidate'][i]).length:Object.values(D.v).reduce((s,v)=>s+v.pop,0))))+'</div><div class="workspace"><div><h2>How far did each plan fall short?</h2><p>Gap to the best '+D.cfg.threshold_min+'-minute coverage under age-specific walking speeds · percentage points</p>'+join(a,x=>bar(x.model,x.model+' · '+models[x.model],x.regret_pp,Math.max(...a.map(r=>+r.regret_pp)),pp(x.regret_pp)))+'<p class="note">'+fmt(D.ties[0].also_ref_optimal)+' combinations were optimal under all three models. The first solution can leave a gap even when a shared optimum exists. Coverage estimates potential access only.</p><div class="row"><a class="go" href="#decision">Explore '+S.model+' in Decision Lab →</a>'+trace(4)+'</div></div><aside><h2>Walking assumptions</h2>'+speeds()+'</aside></div><section class="links">'+join(Object.entries(links),([k,[n,t]])=>'<a href="#'+k+'"><strong>'+n+' ↗</strong>'+t+'</a>')+'</section>'
}
function lineage(i){
 let f=D.fig[i-1],ds=D.ds.filter(r=>r.dataset_id in f.datasets||i===1&&['002','004'].includes(r.dataset_id.slice(-3))||(i===3?['029','032']:i===4?['030','032','034','048','049']:[]).includes(r.dataset_id.slice(-3))),runs=D.runs.filter(r=>r.run_id in f.source_runs||(i===3||i===4)&&+r.run_id.slice(-3)>=17&&+r.run_id.slice(-3)<=33&&r.run_id.includes('20261227'))
 let selected=route==='evidence'?'':i===1?'019 / 020 / 022 · village demand, clinics and candidates':i===2||i===3&&S.mode==='existing'?'028 / 029 · coverage and nearest times':route==='overview'||S.scenario==='ref'?'030 / 032 / 034 · reference, ties and overlap':'048 / 049 · stress matrix and summary · '+scores()[0].oracle_run
 return (selected?'<p>DS-20261227 · '+selected+'</p>':'')+'<h2>'+f.figure_id+' · '+f.experiments+'</h2><p>'+f.rq+' · '+C.version+' · '+C.analysis+' · '+f.commit.slice(0,10)+'</p><p>Board render · '+f.render_run+'</p><h3>Evidence</h3>'+f.evidence.join(' · ')+'<h3>Datasets and versions</h3>'+table(['Dataset','As of','File','SHA-256'],ds.map(r=>[r.dataset_id,r.as_of,esc(r.path.split('/').pop()),r.sha256]))+'<h3>Experiment registry</h3>'+table(['Run','Analysis date','Stage','Scenario'],runs.map(r=>[r.run_id,r.ended_at.slice(0,10),r.experiment_id,esc(r.scenario_ids)]))+'<h3>Registered claims</h3>'+join(D.claims.filter(r=>f.claims.includes(r.claim_id)),r=>'<p>'+r.claim_id+' · '+esc(r.claim_text)+'<small>'+r.run_ids+' · '+r.evidence_ids+'</small></p>')
}
function evidence(){
 return lead('Research Evidence','From village records to fixed plans','Local research edition · '+C.version+' · '+C.analysis+'. Select any metric to inspect its sources. No public repository has been authorised.')+
 '<div class="pair"><aside><h2>Method</h2><p>Represent each village by a demand point. Estimate travel to the nearest eligible clinic. Maximise covered registered adults with a '+D.cfg.primary_k+'-site maximal covering location problem at '+D.cfg.threshold_min+' minutes. Freeze sites, compare under A2, then test held-out conditions.</p>'+speeds()+'</aside><aside><h2>Scope and limitations</h2><p>June 2025 register with 2026 geography. Village points obscure local variation. Walking speeds and residential weights are assumptions. Routes can be disconnected. No clinic capacity, observed use or health outcomes are modelled.</p><p>Only archived thresholds and scenarios are available. No interpolation, live optimisation or alternative-plan stress estimates.</p><button data-summary>Save local research summary</button></aside></div><h2>Data sources</h2>'+table(['Source','Provider','Terms'],D.sources.map(r=>['<a href="'+esc(r.url)+'" target="_blank" rel="noopener">'+r.source_id+' '+esc(r.title)+'</a>',esc(r.provider),esc(r.license)]))+
 '<section class="pair">'+join(D.fig,(f,i)=>'<article><h3>'+f.figure_id+' · '+Object.values(links)[i][0]+'</h3><a href="../boards/'+f.figure_id+'.svg"><img class="board" loading="lazy" src="../boards/'+f.figure_id+'-preview.png" alt="'+Object.values(links)[i][1]+'"></a><div class="row">'+trace(i+1,'Registry & claims')+join(['svg','pdf','png'],x=>'<a download href="../boards/'+f.figure_id+'.'+x+'">'+x.toUpperCase()+' ↓</a>')+'</div></article>')+'</section><details><summary>Analysis runs and versions</summary>'+table(['Run','Stage','Completed UTC','Status'],D.runs.map(r=>[r.run_id,r.experiment_id,r.ended_at,r.status]))+table(['Dataset','As of','File','SHA-256'],D.ds.map(r=>[r.dataset_id,r.as_of,r.path,r.sha256]))+'</details>'
}
const routes={overview,urban,access,experiment,decision,evidence}
let route
function render(){
 S.weight=S.scenario==='ALT_DEMAND_ALLOCATION'?'alt':'base'
 $('main').innerHTML=routes[route]()
 all('nav a').forEach(a=>a.toggleAttribute('aria-current',a.hash==='#'+route))
 attach()
}
function navigate(){
 route=Object.hasOwn(routes,location.hash.slice(1))?location.hash.slice(1):'overview'
 S.point=null
 if(route==='experiment')S.role='first'
 if(route==='decision'){S.area='all';S.v='';fit()}
 if(route==='overview'){S.role='first';S.scenario='ref';S.plan='all'}
 render();window.scrollTo(0,0)
}
function change(k,v){
 if(k==='weight'){k='scenario';v=v==='alt'?'ALT_DEMAND_ALLOCATION':'ref'}
 S[k]=v
 if(k==='area'||k==='v'){S.point=null;if(k==='area')S.v='';fit(S.v)}
 if(k==='role'&&v==='alternate')S.scenario='ref'
 if(k==='plan'||k==='role'||k==='model'&&route==='decision')fit()
 if(['model','plan','role'].includes(k)&&route==='decision'){S.point=null;S.v=''}
 render()
}
function download(name,t){
 let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([t],{type:'text/plain;charset=utf-8'}));a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)
}
document.onchange=e=>{
 let t=e.target,d=t.dataset
 if(d.key)change(d.key,t.value)
 if(d.layer){layers[d.layer]=t.checked;S.point=null;render()}
}
document.onclick=e=>{
 let t=e.target.closest('button');if(!t)return
 let d=t.dataset
 if(d.set){change(d.set,t.value);if(d.set==='scenario')window.scrollTo(0,0)}
 if(d.zoom)zoom(+d.zoom)
 if(d.site){S.point=D.points.find(p=>p.id===d.site&&p.kind==='candidate');S.v=S.point.v;fit(S.v);view.x=S.point.x;view.y=S.point.y;render()}
 if('table'in d){S.table=!S.table;render()}
 if('proof'in d){
 let i=+d.proof,ex=i===2||i===3&&S.mode==='existing'
 $('#source').innerHTML='<p>'+(i===1?'Pilot geography':route==='evidence'?'Archive · all reported conditions':ex?areas[S.area]+' · '+ages[S.age]+' · '+S.t+' min':route==='overview'?'A2 reference · first':scenarios[S.scenario]+' · '+S.role)+'</p>'+lineage(i)
 $('dialog').showModal();$('dialog').scrollTop=0
 }
 if('summary'in d)download('UrbanAccess.txt',C.version+' · '+C.analysis+' · Local review only\n'+summary()+'\n'+D.fig.map(f=>f.figure_id+' '+f.claims.join(', ')).join('\n'))
 if('csv'in d){let r=results(),keys=Object.keys(r[0]);download('UrbanAccess-'+S.mode+'.csv',[keys.join(','),...r.map(x=>keys.map(k=>x[k]).join(','))].join('\r\n'))}
}
$('#date').textContent=C.analysis
window.onhashchange=navigate;navigate()
