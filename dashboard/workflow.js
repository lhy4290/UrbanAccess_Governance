function home(){
 let count=k=>D.points.filter(p=>p.kind===k).length
 return lead('Taipei · Da’an 大安 / Wanhua 萬華','Would different walking assumptions move a clinic?','A straight line can hide a detour. A single speed can hide an age gap. Choose a model, locate '+D.cfg.primary_k+' hypothetical service points and see whether the same sites still work under stress.')+
 '<div class="flow">'+go('model','Set assumptions')+'<a href="#decision">Compare sites →</a><a href="#stress">Stress test →</a><a href="#policy">Policy trade-offs →</a><a href="#evidence">Verify evidence</a></div>'+
 '<div class="workspace"><div>'+map('urban')+'<div class="between">'+tools()+trace(1)+'</div><div class="legend">'+join(Object.keys(layers),k=>'<label><input type="checkbox" data-layer="'+k+'" '+(layers[k]?'checked':'')+'>'+symbols[k]+(count(k)?' · '+count(k):'')+'</label>')+'</div></div><aside><h2>From access to allocation</h2>'+speeds()+'<section id="info">'+info()+'</section><p class="fine">'+fmt(Object.values(D.v).reduce((a,v)=>a+v.pop,0))+' registered adults. Only pilot clinics are mapped. Eligible nearby clinics also contribute to baseline coverage.</p></aside></div>'+
 '<section class="pair"><div><h2>Same budget, different sites</h2><p>'+summary()+'</p>'+trace(4)+'</div><div><h3>Mean shortfall across stress tests · pp</h3>'+join(M,(m,i)=>bar(m,m+' · '+models[m],D.means[i],Math.max(...D.means),pp(D.means[i])))+trace(3)+'</div></section>'
}

const option=(v,t,on)=>'<option value="'+v+'" '+(on?'selected':'')+'>'+esc(t)+'</option>'
function modelLab(){
 let x=coverage(S.model),a=coverage(S.model,'adult'),o=coverage(S.model,'older')
 let speed=m=>D.cfg.speeds_kmh[m][S.age==='older'?1:0]
 let control=model()+age()+'<label>Speed · by model<select data-action="speed">'+join(M,m=>option(m,speed(m)+' km/h · '+m,m===S.model))+'</select></label>'+thresholds()+area()+village()+
 select('view','Map comparison',{compare:'Three models',single:'Single model','A1-A0':'A1 − A0','A2-A1':'A2 − A1'})+
 tick('nodes','Demand points')+tick('low','Only points over limit')+join(['boundary','water'],k=>'<label class="layer"><input type="checkbox" data-layer="'+k+'" '+(layers[k]?'checked':'')+'>'+symbols[k]+'</label>')
 let fragment=document.createElement('template')
 fragment.innerHTML=access()
 let group=fragment.content.querySelector('.trio')
 if(S.view!=='compare')group=fragment.content.querySelector('canvas').parentElement.parentElement
 let maps=group.outerHTML+fragment.content.querySelector('.legend').outerHTML
 let result='<h2>'+S.model+' · '+ages[S.age]+'</h2>'+metric(2,'Within '+S.t+' min',pct(x.ratio))+metric(2,'People covered',fmt(x.covered))+metric(2,'Outside coverage',fmt(x.uncovered))+metric(2,'No route · included above',fmt(x.unreachable))+metric(2,'18–64 minus 65+',pp(100*(a.ratio-o.ratio)))+go('decision','Load '+S.model+' decision')+'<small>Only model choice transfers. Allocation uses both districts, both ages and '+D.cfg.threshold_min+' min.</small>'
 return lead('01 / Model Lab','How much does the walking model change access?','Changing speed selects its approved model. Fill shows nearest clinic time. The threshold changes coverage and flags demand points.')+
 layout(control,'<div class="between">'+tools()+'<button data-action="full">Full screen · '+S.model+'</button></div>'+maps+'<small>● Red = over the limit · dark = within · × no route. Difference maps use the later model for points.</small><section id="info">'+info()+'</section>',result)+
 '<section class="pair"><div><h2>Coverage within '+S.t+' min</h2>'+table(['Model','18–64','65+','vs A0 · '+ages[S.age]],M.map(m=>[button('model',m,m),pct(coverage(m,'adult').ratio),pct(coverage(m,'older').ratio),pp(100*(coverage(m).ratio-coverage('A0').ratio))]))+'<button data-action="existing">Download coverage CSV</button></div><aside>'+speeds()+'</aside></section>'
}

const candidates=D.points.filter(p=>p.kind==='candidate')
const focusPin=()=>S.saved.find(p=>p.local_id===S.pin&&p.id===selected().id)
const refRows=()=>scores('ref')
function freeze(){
 let p=selected()
 let copy=Object.freeze({...p,sites:Object.freeze([...p.sites]),local_id:'LOCAL-'+Array.from(crypto.getRandomValues(new Uint32Array(4)),n=>n.toString(16).padStart(8,'0')).join(''),candidate_set:'DS-20261227-022',threshold:D.cfg.threshold_min,version:C.version,scope:'Pooled pilot · all adults',official_run:false})
 S.saved.push(copy);S.pin=copy.local_id
}
function inspectSite(){
 let p=S.point
 if(!p||p.kind!=='candidate')return siteInfo()
 if(route==='policy')return 'A2 first · '+p.id+' · '+esc(D.v[p.v].name)
 return '<strong>Site '+p.id+' · '+esc(D.v[p.v].name)+'</strong><p>'+join(M,m=>m+' '+(members(p.id).includes(m)?'selected':'—')+'　')+'</p>'
}
function locate(id){
 S.point=candidates.find(p=>p.id===id);if(!S.point)return
 S.v=S.point.v;S.pool=true;fit(S.v);view.x=S.point.x;view.y=S.point.y;render()
}
function choosePlan(id){
 let p=registry[id];S.model=p.model;S.role=p.role;S.scenario='ref';S.point=null;S.v='';fit();render()
}
const chooser=()=>'<label>Load verified plan<select data-action="load">'+join(Object.values(registry),p=>option(p.id,p.model+' · '+p.role+' · '+p.id.slice(-3),p.id===selected().id))+'</select></label>'
const pins=()=>S.saved.length?'<label>Session copies<select data-action="restore">'+option('','Choose a frozen copy',!focusPin())+join(S.saved,p=>option(p.local_id,p.model+' '+p.role+' · '+p.local_id.slice(6,14),focusPin()===p))+'</select></label>':''
function decisionLab(){
 let p=selected(),r=refRows(),x=r.find(x=>x.model===S.model),pin=focusPin()
 let left=chooser()+model()+select('plan','Overlay',{all:'Compare plans',one:'Focused plan'})+
 '<p class="fine">Locked · '+p.objective_id+' MCLP<br>Budget '+p.k+' sites · '+D.cfg.threshold_min+' min<br>'+candidates.length+' candidates · DS-20261227-022<br>Both districts · all adults<br>Other budgets unavailable.</p>'+
 tick('pool','All candidates')+'<label>Find candidate<select data-action="find">'+option('','Site ID or village',!S.point)+join(candidates,a=>option(a.id,a.id+' · '+D.v[a.v].name,S.point===a))+'</select></label>'+
 '<button data-action="freeze">Freeze selected plan</button>'+pins()+'<button data-action="save">Save experiment · JSON</button>'+
 (pin?'<small class="fine">'+pin.local_id+' · local copy only</small>':'')+
 (p.role==='first'?(pin?go('stress','Send to stress test'):'<small>Freeze to send a local copy to Stress Test Lab.</small>'):'<small>Alternative stress results unavailable.</small>')
 let center='<div class="between">'+tools()+trace(4)+'</div>'+map('decision')+'<div class="legend">✚ Clinic　◇ Candidate　● Shared in view '+join(M,m=>'<span style="color:'+colors[m]+'">◆ '+m+'</span>')+'</div><div id="info">'+inspectSite()+'</div><div class="chips">'+join(candidates.filter(a=>sites(a.id).length),a=>'<button data-site="'+a.id+'">'+a.id+' · '+members(a.id).join('/')+'</button>')+'</div>'
 let right='<h2>'+p.model+' · '+p.role+'</h2><small>'+p.id+'</small>'+metric(4,'Nominal objective · adults',fmt(p.covered))+'<p>'+p.solver_status+' · gap '+pct(p.gap)+'</p><h3>Common A2 reference</h3>'+metric(4,'Adults covered',fmt(x.covered))+metric(4,'Additional adults vs existing','+'+fmt(x.gain))+metric(4,'65+ coverage',pct(x.older))+metric(4,'Overall regret',pp(x.regret_pp))
 return lead('02 / Decision Lab','Which sites would each model choose?','Maximise covered adults under each model. Then evaluate all sites with the same age-specific walking assumptions.')+layout(left,center,right)+comparison(r)+definitions+
 '<div class="pair">'+similarity()+'<section><h2>Multiple optimal solutions</h2><p>'+D.ties[0].also_ref_optimal+' triples are optimal under every model. First-solution losses can be avoided.</p>'+table(['Model','Optimal triples','Min gain','Max gain'],D.ties.map(t=>[t.model,fmt(t.optimal_triples),fmt(t.min_ref_gain),fmt(t.max_ref_gain)]))+'<small>Gain in people under the A2 reference across tied solutions. Only archived examples are selectable.</small></section></div>'
}

const cases=Object.keys(scenarios).filter(k=>k!=='ref')
const worst=m=>D.stress.filter(x=>x.plan===m).sort((a,b)=>b.regret_pp-a.regret_pp)[0]
const caseControl=()=>select('scenario','Evaluation',scenarios)
function stressLab(){
 if(S.role!=='first')return lead('03 / Stress Test Lab','Alternative plans have no stress runs.','The archived reference scores remain in Decision Lab. Choose a verified first plan to inspect its six fixed-site tests.')+button('role','first','Load '+S.model+' first plan')+' '+go('decision','Back to plans')
 let x=scores().find(x=>x.model===S.model),p=selected(),pin=focusPin(),w=worst(S.model)
 let max=Math.max(...D.stress.map(x=>+x.regret_pp))
 let grid='<table class="heat"><thead><tr><th>Regret · pp</th>'+join(M,m=>'<th>'+m+'</th>')+'</tr></thead><tbody>'+join(cases,k=>'<tr><td>'+scenarios[k]+'</td>'+join(scores(k),r=>{
 let shade=+r.regret_pp/max
 return '<td><button data-action="cell" value="'+k+'|'+r.model+'" aria-pressed="'+(k===S.scenario&&r.model===S.model)+'" title="'+r.model+' · '+pct(r.ratio)+' covered · '+fmt(r.covered)+' adults" style="background:rgba(159,70,85,'+(.04+.68*shade)+');color:'+(shade>.8?'white':'#23343d')+'">'+(+r.regret_pp).toFixed(3)+'</button></td>'
 })+'</tr>')+'</tbody></table>'
 let left=model()+caseControl()+pins()+'<div class="fine">Frozen · '+p.id+'<br>'+p.sites.join('<br>')+'<br>'+(pin?pin.local_id:'Registered first solution')+'</div><button data-action="matrix">Save matrix · CSV</button>'+go('policy','Review trade-offs')
 let right='<h2>'+S.model+' · '+scenarios[S.scenario]+'</h2>'+metric(3,'Overall regret',pp(x.regret_pp))+metric(3,'Adults covered',fmt(x.covered))+metric(3,'Total coverage',pct(x.ratio))+metric(3,'Age 65+',pct(x.older))+metric(3,'Age gap',pp(x.age_gap_pp))+'<small>Benchmark only · '+(x.oracle_run||'REF_A2')+'</small>'+trace(3)
 return lead('03 / Stress Test Lab','Where does a fixed plan fall short?','Select a cell. Darker cells show greater shortfalls against each scenario’s own optimum. Only the benchmark may move sites.')+
 layout(left,grid+'<p class="fine">Regret in percentage points = 100 × (oracle coverage share − fixed coverage share). No occurrence probabilities are assigned.</p><div class="pair">'+metric(3,'Unweighted mean · six tests',pp(D.means[M.indexOf(S.model)]))+metric(3,'Worst · '+scenarios[w.scenario],pp(w.regret_pp))+'</div>',right)+
 '<section><h2>'+scenarios[S.scenario]+' · all first plans</h2>'+comparison(scores())+definitions+'</section>'
}

const strategy={
 eff:['Efficiency first','Maximise C under A2.','B3 · verified','Maximises overall reach at the reference threshold. A district can still have lower older-adult coverage.'],
 eq:['Equity first','Maximise E subject to C ≥ C* − ε. Break ties by C.','Pending experiment · E4 / T027–028','For a minimum district standard. An efficiency allowance may sacrifice total coverage.'],
 robust:['Robustness first','Maximise minₛ Eₛ with Cₛ ≥ C*ₛ − ε in every design case.','Pending experiment · E5 / T029','For a shared plan across conditions. The floors may be infeasible.'],
 mix:['Balanced','Maximise αC + βE + γ minₛ Eₛ under the same floors.','Pending experiment · CR-017','For explicit value judgements. Weights must be agreed in advance and can change the ranking.']
}
function policyLab(){
 let [title,formula,status,note]=strategy[S.policy]
 let left=select('policy','Strategy',Object.fromEntries(Object.entries(strategy).map(([k,v])=>[k,v[0]])))+
 '<p class="fine">Budget · '+D.cfg.primary_k+' facilities<br>Efficiency / equity weights · pending<br>Robust objective · pending<br>Design scenario set · pending<br>E3 evaluation only · '+cases.length+' tests</p><a href="CR017_POLICY_DESIGN.md">Design draft · 中文</a>'
 let right='<h2>'+title+'</h2><b>'+status+'</b><p>'+formula+'</p><p>'+note+'</p><small>C = adult coverage share. E = lower of the two district coverage shares at age 65+. C* = maximum C. ε = allowed loss. α, β, γ ≥ 0 and sum to one.</small>'
 let a=scores('ref','first'),baseline=D.scores.find(x=>x.role==='baseline')
 let center=S.policy==='eff'?'<h3>B3 · A2 efficiency solution</h3>'+map('decision')+'<div class="legend">✚ Clinic · ◆ A2 first plan '+tools()+'</div><div id="info">'+inspectSite()+'</div>':'<h2>Awaiting verified allocation</h2><p>No selected sites, gains or costs are available for this strategy. Budget curves require additional budgets. A Pareto frontier requires verified multi-objective solutions.</p>'+go('evidence','Check methods')
 return lead('04 / Policy Lab','What does maximising coverage leave out?','The completed experiment varies walking assumptions while keeping the objective fixed. Only the efficiency objective has verified solutions.')+layout(left,center,right)+
 '<section><h2>Observed trade-offs within B3</h2><p>These are first plans from three walking assumptions, evaluated under A2. Stress columns use all six E3 cases.</p>'+table(['Plan','Overall','Gain vs existing','Lowest district 65+','Mean regret','Worst regret'],a.map((r,i)=>[r.model,pct(r.ratio),pp((r.ratio-baseline.ratio)*100),pct(r.worst_district_older),pp(D.means[i]),pp(worst(r.model).regret_pp)]))+'<div class="pair">'+bars('Coverage under A2',a,r=>r.ratio)+bars('Lower district coverage · 65+',a,r=>r.worst_district_older)+'</div><div class="pair">'+bars('Worst regret · pp',a,r=>worst(r.model).regret_pp,pp,null)+bars('Mean regret · pp',a,r=>D.means[M.indexOf(r.model)],pp,null)+'</div>'+trace(4)+' · '+go('stress','Check first plans')+'</section>'
}

function planTable(){
 return '<h2>Plan registry</h2>'+table(['Plan ID','Model','Role','Sites','Objective','Run','Input datasets','Config SHA-256','Plan SHA-256'],Object.values(registry).map(p=>[p.id,p.model,p.role,p.sites.join(' / '),p.objective_id,p.run_id,p.dataset_ids,p.config_sha256,p.plan_sha256]))
}
function archive(){
 return evidence()+'<section>'+planTable()+'</section><details><summary>Research questions and equations</summary><p>RQ1–2 · How does the walking assumption change access and selected sites? For each village and age, t is the minimum eligible distance divided by assumed speed. A0 uses straight-line distance, A1 and A2 use walking paths. Unreachable trips are uncovered.</p><p>For binary site choices x with Σx = '+D.cfg.primary_k+', B3 maximises Σᵢ wᵢ yᵢ. Here yᵢ = 1 when an existing or selected facility is reachable within the threshold. C = Σᵢ wᵢ yᵢ / Σᵢ wᵢ.</p><p>RQ3 · Does a fixed x remain reliable? Regret = 100 × (C*ₛ − Cₛ(x)) pp. Each scenario oracle uses the same budget. RQ4 · What does protecting the least-covered district cost? Extended objectives await review.</p></details>'+
 '<details><summary>Research claims · registered wording</summary>'+join(D.claims,c=>'<p><b>'+c.claim_id+'</b> '+esc(c.claim_text)+'<small>'+esc(c.limitations)+' · '+c.evidence_ids+' · '+c.run_ids+'</small></p>')+'</details>'+
 '<details><summary>Reproduce this edition</summary><p>From the authorised repository verify the source audit, then run python -m dashboard.build and python -m dashboard.check. The static bundle contains display data only. No live solver or official run is started by saving a copy.</p><a href="USER_GUIDE.md">Setup and operation</a> · <a href="../boards/figures.json" download>Figure manifest</a></details>'
}
function saveRows(name,rows){
 const keys=Object.keys(rows[0])
 download(name+'.csv',[keys.join(','),...rows.map(r=>keys.map(k=>'"'+String(r[k]??'').replaceAll('"','""')+'"').join(','))].join('\r\n'))
}
function action(k,v){
 if(k==='speed')change('model',v)
 if(k==='load')choosePlan(v)
 if(k==='find'){if(v)locate(v);else change('v','')}
 if(k==='freeze'){freeze();render()}
 if(k==='restore'){
 S.pin=v
 if(v)choosePlan(S.saved.find(p=>p.local_id===v).id)
 else render()
 }
 if(k==='cell'){let [sc,m]=v.split('|');S.model=m;change('scenario',sc)}
 if(k==='matrix')saveRows('E3-fixed',D.stress.map(r=>({...r,plan_id:D.plans.find(p=>p.role==='first'&&p.model===r.plan).id})))
 if(k==='existing')saveRows('E1-access',D.cov.filter(r=>r.area===S.area&&r.threshold_min===S.t))
 if(k==='save')download((focusPin()?.local_id||selected().id)+'.json',JSON.stringify({mode:'Verified replay · local export only',plan:focusPin()||selected(),reference:refRows().find(x=>x.model===S.model),speeds:D.cfg.speeds_kmh,minutes:D.cfg.threshold_min,version:C.version},null,2))
 if(k==='full'){
 S.view='single';render()
 let box=$('.map')
 if(box.requestFullscreen)box.requestFullscreen().catch(()=>box.classList.add('large'))
 else box.classList.add('large')
 }
}
document.addEventListener('keydown',e=>{if(e.key==='Escape')$('.large')?.classList.remove('large')})
