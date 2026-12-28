const thresholds=()=>select('t','Minutes',Object.fromEntries(D.cov.map(r=>[r.threshold_min,r.threshold_min])))
const scenarios={ref:'A2 reference',SLOW_2_4:'Slower older walkers',OLDER_3_6:'Faster older walkers',THRESHOLD_10:'Shorter walk',THRESHOLD_20:'Longer walk',CROSS_BOUNDARY:'Pilot clinics only',ALT_DEMAND_ALLOCATION:'Residential footprint'}
for(let [k,r] of Object.entries(D.cfg.heldout))scenarios[k]+=r.minutes?' · '+r.minutes+' min':r.older_kmh?' · '+r.older_kmh+' km/h':''
const scenario=()=>select('scenario','Fixed-plan evaluation',scenarios)
const model=()=>select('model','Focus model',Object.fromEntries(M.map(m=>[m,m+' · '+models[m]])))
const coverage=(m,g=S.age)=>D.cov.find(r=>r.model===m&&r.group===g&&r.area===S.area&&r.threshold_min===S.t)
const scores=(sc=S.scenario,role=S.role)=>sc==='ref'?D.scores.filter(r=>r.role===role):D.stress.filter(r=>r.scenario===sc).map(r=>({...r,model:r.plan}))
const delta=(k,m)=>{let a=time(k,m.slice(0,2)),b=time(k,m.slice(-2));return a==null||b==null?null:a-b}
function shade(k,m){
 let diff=m.includes('-'),v=diff?delta(k,m):time(k,m)
 if(v==null)return null
 return diff?C.diverging[v< -5?0:v<0?1:v===0?2:v<=5?3:4]:C.ramp[v<=5?0:v<=10?1:v<=15?2:v<=20?3:4]
}
const describe=(k,m)=>m.includes('-')?(delta(k,m)==null?'Unavailable':mins(delta(k,m))+' change'):mins(time(k,m))
function access(){
 let ms=S.view==='compare'?M:[S.view==='single'?S.model:S.view],diff=S.view.includes('-')
 let bins=diff?['< −5','−5 to <0','0','>0 to 5','>5']:['≤5','>5–10','>10–15','>15–20','>20']
 return lead('02 / Accessibility Lab','How long is the walk to a clinic?','Compare nearest-clinic times from the same village points. The time limit changes coverage. Map colours always show minutes.')+
 '<div class="filters">'+area()+age()+thresholds()+select('view','Maps',{compare:'Three models',single:'One model','A1-A0':'A1 − A0','A2-A1':'A2 − A1'})+(!diff?model():'')+village()+tools()+'</div><div class="'+(ms.length===3?'trio':'')+'">'+join(ms,m=>'<div><h3>'+m+' · '+(models[m]||'Change in minutes')+'</h3>'+map(m)+'</div>')+'</div><div class="legend">Minutes '+join(bins,(b,i)=>'<span><i style="background:'+(diff?C.diverging:C.ramp)[i]+'"></i>'+b+'</span>')+' ◩ Hatched = unreachable or undefined '+trace(2)+'</div><section class="trio"><aside><h2>Covered within '+S.t+' min</h2>'+join(M,m=>bar(m,m,+coverage(m).ratio,1,pct(coverage(m).ratio)))+'<small>'+fmt(coverage(S.model).covered)+' of '+fmt(coverage(S.model).denominator)+' · '+S.model+' · '+ages[S.age]+'</small></aside><aside id="info">'+info()+'</aside><aside>'+speeds()+'</aside></section>'
}
function bar(m,label,n,max,value,key='model'){
 let title=esc(label+' · '+value)
 return '<button class="bar" data-set="'+key+'" value="'+m+'" title="'+title+'" aria-pressed="'+(S[key]===m)+'"><span class="between">'+label+'<b>'+value+'</b></span><span class="track"><i style="width:'+100*Math.abs(n)/(max||1)+'%;background:'+(colors[m]||colors[S.model])+'"></i></span></button>'
}
function bars(title,r,f,format=pct,max=1){
 return '<section class="panel"><h3>'+title+'</h3>'+join(r,x=>bar(x.model,x.model+' · '+models[x.model],f(x),max??Math.max(...r.map(x=>Math.abs(f(x)))),format(f(x))))+'</section>'
}
function stress(){
 let a=D.stress.filter(x=>x.plan===S.model),max=Math.max(...D.stress.map(x=>+x.regret_pp))
 return '<section class="panel"><h3>'+S.model+' · First plan regret by stress test</h3>'+join(a,x=>bar(x.scenario,scenarios[x.scenario],x.regret_pp,max,pp(x.regret_pp),'scenario'))+'<small>Equal-weight mean · '+pp(D.means[M.indexOf(S.model)])+' across held-out cases. No scenario probabilities assumed.</small></section>'
}
const plans=()=>D.plans.filter(p=>p.role===S.role)
function similarity(){
 let ids=plans().map(p=>p.id),r=D.sim.filter(x=>ids.includes(x.plan1)&&ids.includes(x.plan2))
 return '<section class="panel"><h3>Site overlap · Jaccard</h3>'+join(r,x=>bar(M[ids.indexOf(x.plan2)],M[ids.indexOf(x.plan1)]+' / '+M[ids.indexOf(x.plan2)],x.jaccard,1,fmt(x.jaccard)))+'<small>Shared sites divided by distinct sites. Select a pair to focus its second model.</small></section>'
}
function results(){
 if(S.mode==='existing')return M.map(m=>{let a=coverage(m,'adult'),o=coverage(m,'older'),r=coverage(m);return {...r,adult:a.ratio,older:o.ratio,age_gap_pp:100*(a.ratio-o.ratio),gap_vs_A0_pp:100*(r.ratio-coverage('A0').ratio)}})
 return scores().map(x=>({...x,scenario:S.scenario,plan_id:plans().find(p=>p.model===x.model).id,focus_age:S.age,focus_ratio:x[S.age]}))
}
const comparison=(a,existing=false)=>table(['Model',existing?'Age covered':'Adults covered',existing?'Age coverage':'Overall','18–64','65+','Age gap (pp)',existing?'vs A0 (pp)':'Regret (pp)'],a.map(r=>['<button data-set="model" value="'+r.model+'">'+r.model+'</button>',fmt(r.covered),pct(r.ratio),pct(r.adult),pct(r.older),pp(r.age_gap_pp),pp(existing?r.gap_vs_A0_pp:r.regret_pp)]))
const definitions='<small>Age gap = coverage at 18–64 minus coverage at 65+. Regret = best achievable overall coverage in the same scenario minus fixed-plan coverage. Both use percentage points (pp). Bar lengths show magnitude, labels retain signs. Residential weighting can produce fractional counts.</small>'
function experiment(){
 let ex=S.mode==='existing',r=results(),x=r.find(a=>a.model===S.model),val=a=>ex?a.ratio:a[S.age]
 return lead('03 / Experiment Lab',ex?'Who can reach an existing clinic?':'Which plan holds up under stress?',ex?'Compare differences between model outputs at a common time limit.':'Both districts combined. The selected age changes coverage only. Regret uses all adults and fixed first solutions.')+
 '<div class="filters">'+select('mode','Network',{existing:'Existing clinics',fixed:'Fixed allocation'})+model()+age()+(ex?area()+thresholds():scenario()+select('weight','Population weighting',{base:'Village register',alt:'Residential footprint'}))+'</div><div class="numbers">'+metric(3,S.model+' · '+ages[S.age],pct(val(x)))+metric(3,ex?'Age group covered':'Adults covered',fmt(x.covered))+metric(3,'Age gap',pp(x.age_gap_pp))+metric(3,ex?'Difference vs A0':'Overall regret',pp(ex?x.gap_vs_A0_pp:x.regret_pp))+'</div><div class="between"><div class="tools"><button data-table>'+ (S.table?'Show charts':'Show table')+'</button><button data-csv>Export CSV</button></div>'+trace(3)+'</div><section>'+(S.table?comparison(r,ex):'<div class="matrix">'+bars('Coverage · '+ages[S.age],r,val)+bars('Age gap · pp',r,a=>a.age_gap_pp,pp,null)+bars(ex?'Coverage vs A0 · pp':'Decision regret · pp',r,a=>ex?a.gap_vs_A0_pp:a.regret_pp,pp,null)+bars('Coverage · '+ages[S.age==='adult'?'older':'adult'],r,a=>a[S.age==='adult'?'older':'adult'])+(ex?'':similarity()+stress())+'</div>')+'</section>'+definitions
}
