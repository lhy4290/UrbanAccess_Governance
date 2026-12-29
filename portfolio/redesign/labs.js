const proof=(...ns)=>`<details class="proof"><summary>${T('查閱研究證據','Inspect evidence')}</summary>${join(ns,n=>{
 let c=D.claims.find(c=>c.claim_id.endsWith(n))
 return `<p>${T(c.claim_text,c.en)}</p><small>${c.claim_id} · ${c.evidence_ids} · ${c.run_ids.split(';').join(' · ')}</small>`})}<a href="#evidence">${T('資料與實驗紀錄','Data and experiment records')} ↘</a></details>`
const pop=()=>buttons('version',versions,ver)
const fixed=()=>S.plan==='OWN'&&S.own.length!==3?'B0':S.plan
const available=()=>['B0',...ids,...(S.own.length===3?['OWN']:[])]
const settings=()=>pop()+select('scenario',T('評估情境','Scenario'),D.scenarios.map(s=>s.id),k=>({reserved:T('保留','Held out'),nominal:T('基準','Design'),historical:T('歷史','Historical')})[D.scenarios.find(s=>s.id===k).role]+' · '+scenario(k))+select('plan',T('固定方案','Fixed plan'),available(),name)
const heading=(i,en,zh,question)=>`<div class="eyebrow">0${i} / ${en}</div><h3>${T(zh,question)}</h3>`
const fact=(label,value)=>`<div class="fact"><strong>${value}</strong><span>${label}</span></div>`
function modelLab(){
 let {version:v,model:m,group:g,minutes:n}=S,r=cov(v,m,n,g),x=score(v,'NOM_'+m,[])
 return heading(1,'Model Lab','如果重新配置人口，城市缺口會改變多少？','How much does the gap change when we move demand?')+
 `<div class="controls">${pop()}${buttons('group',['all','adult','older'],age)}${buttons('model',models,model)}</div>
 <div class="grid"><div class="seven"><h4>${ver(v)} · ${model(m)} · ${age(g)} / ${T('地圖固定 15 分鐘','Map fixed at 15 minutes')}</h4>
 ${geo('model',x,g)}<p class="note">${T('每里底色代表可達既有診所的人口占比。圖上只標區內診所，估算包含符合條件的區外診所。','Fill shows the share able to reach an existing clinic. Eligible nearby clinics count even outside the mapped districts.')}</p>
 ${select('village',T('查詢各里','Inspect a village'),D.villages.map(z=>z.id),id=>D.villages.find(z=>z.id===id).name)}
 <p>${villageInfo(x,g)}</p></div>
 <div class="five"><h4>${T('圖表時間門檻（分鐘）','Chart time limit in minutes')}</h4>${buttons('minutes',[5,10,15,20,30])}
 <div class="two">${fact(T('未覆蓋人數','Uncovered'),int(r.uncovered))}${fact(T('覆蓋率','Coverage'),pct(r.ratio))}</div>
 ${join(models,k=>{let row=cov(v,k,n,g);return bar(model(k),row.ratio,1,int(row.covered)+' · '+pct(row.ratio),tone(k))})}
 <h4>${T('覆蓋率隨步行時間變化','Coverage by walking time')} · min</h4>${curve()}
 <small>${T('線段僅連接五個已計算門檻。','Lines connect five tested limits only.')}</small></div></div>
 <p class="insight">${T('固定模型與時間，只改變人口位置。未覆蓋人數從里代表點的','Changing only where demand is placed changes the estimated gap from')} ${int(cov('P',m,n,g).uncovered)} → ${int(cov('R',m,n,g).uncovered)} ${T('人（住宅版）。診所沒有移動。','people with buildings. Clinics stayed put.')}</p>${proof(32,33)}`
}
S.village=D.villages[0].id
function villageInfo(x,g){let i=D.villages.findIndex(v=>v.id===S.village),a=share(x,i,g);return D.villages[i].name+' · '+int(a.n)+' / '+int(a.d)+' · '+pct(a.r)}
const setTable=(v,n)=>table([T('模型','Model'),T('最佳覆蓋率','Best coverage'),...['0.1','0.5','1.0'].map(x=>'≤ '+x+' '+unit())],models.map(m=>{let a=find('sets',{version:v,minutes:n,model:m});return [model(m),pct(a.best_ratio),...['0.1','0.5','1.0'].map(x=>int(a['near_'+x]))]}))
function decisionLab(){
 let v=S.version,n=S.dm,id=S.plan,own=id==='OWN',sites=planSites(id),other=planSites(S.other),r=score(v,'NOM_A2',sites),full=sites.length===3
 return heading(2,'Decision Lab','不同模型，真的會選出不同的診所位置嗎？','Do different models force different sites?')+
 `<div class="controls">${pop()}${buttons('dm',[10,15,20],n=>n+' min')}</div>
 <div class="grid"><div class="five">${logbars(v,n)}${fact(T('三種模型共同最佳的組合','Triples optimal in all three'),int(common(v,n)))}</div>
 <div class="seven"><h4>${T('最佳覆蓋率與接近最佳的組合數','Best coverage and near-best counts')}</h4>${setTable(v,n)}
 <p>${T('每欄計入與該模型最高覆蓋率相差不超過指定百分點的組合。共同解存在，仍須決定如何從同分組合中選出一組。','Counts include every triple within the stated loss from its own optimum. A shared optimum may exist, but a tie still needs a selection rule.')}</p></div></div>
 <h4>${T('檢視或自選三點 · 選址基準固定為 15 分鐘','Inspect or choose three sites · fixed 15-minute design')}</h4>
 <div class="controls">${select('plan',T('選址方案','Placement'),['OWN','B0',...ids],name)}
 ${own?`<label>${T('加入候選點','Add a site')}<select id="candidate"><option value="">${S.own.length}/3</option>${join(D.candidates,([k])=>`<option ${sites.includes(k)||full?'disabled':''}>${k}</option>`)}</select></label><button data-clear>${T('清除','Clear')}</button>`:''}
 ${full?select('other',T('比較位置','Compare locations'),ids,name):''}</div>
 <div class="grid"><div class="seven">${geo('decision',r,'older',sites,own)}<small>${T('分齡模型 · 65 歲以上覆蓋率 · 15 分鐘。編號方塊為所選位置。','Age-specific model · 65+ coverage · 15 min. Numbered squares mark sites.')}</small></div>
 <div class="five"><h4>${name(id)}</h4><div class="controls">${join(sites,(k,i)=>own?`<button data-site="${k}">${i+1} · ${k} ×</button>`:`<code>${i+1} · ${k}</code>`)}</div>
 ${own?`<p>${T('點選地圖或依編號加入，點已選點即可移除。自選結果僅供探索，不是登錄實驗。','Pick on the map or by ID. Select again to remove. Custom results are exploratory and unregistered.')}</p>`:''}
 ${full||id==='B0'?table([T('評估模型','Evaluation'),T('全體','All'),'65+',T('遺憾','Regret')],models.map(m=>{let a=result(v,'NOM_'+m,id);return [model(m),pct(a.ratio),pct(a.older),a.regret==null?'—':pp(a.regret)]})):T('選滿三個點後即可比較。','Choose three to compare.')}
 ${full?`<p>${T('與比較方案共用','Shared sites')} <b>${sites.filter(k=>other.includes(k)).length}/3</b> · ${T('配對平均距離','Mean matched distance')} ${int(apart(sites,other))} m</p><a href="#stress">${T('固定這三點，切換情境','Test these three sites')} ↓</a>`:''}
 <p class="note">${T('固定規則選編號排序最前的最佳組合。舊版首解由求解器傳回。兩者都只代表一組。遺憾單位為百分點。','The fixed rule picks the first optimal triple in numeric ID order. The legacy solver returned one tied plan. Regret uses percentage points.')}</p>
 <details><summary>${T('查看共同最佳組合 · 15 分鐘','Shared triples · 15 minutes')}</summary>${join(shared[v],(r,i)=>`<button data-triple="${i}">${Object.values(r).join(' / ')}</button>`)}</details></div></div>${proof(34,35)}`
}
function heat(v,rows,cols){
 let max=Math.max(...D.scores.map(x=>Number(x.regret_pp)),...rows.flatMap(id=>cols.map(k=>result(v,k,id).regret)))
 return table([unit(),...rows.map(name)],cols.map(k=>[scenario(k),...rows.map(id=>{
 let n=result(v,k,id).regret,z=n/(max||1)
 return `<button class="cell" data-cell="${k}|${id}" aria-pressed="${S.scenario===k&&S.plan===id}" style="background:${shade(z)};color:${z>.74?'white':'#222'}" ${tip(name(id)+' · '+scenario(k)+' · '+pp(n,3))}>${pp(n)}</button>`
 })]))
}
const scenarioTable=(v,s)=>table([T('選取方案','Select plan'),T('覆蓋人數','Covered'),T('全體','All'),'18–64','65+',T('年齡差距','Age gap'),T('兩區較低 65+','Lower district 65+'),T('遺憾','Regret')],available().map(id=>{
 let a=result(v,s,id);return [`<button data-key="plan" value="${id}" aria-pressed="${id===fixed()}">${name(id)}</button>`,int(a.covered),pct(a.ratio),pct(a.adult),pct(a.older),pp(a.gap),pct(weaker(a)),a.regret===null?'—':pp(a.regret)]
}))
function stressLab(){
 let v=S.version,s=S.scenario,id=fixed(),x=result(v,s,id),cfg=D.scenarios.find(r=>r.id===s)
 let series=tests.slice(0,6).map(k=>[k,result(v,k,id).regret]).sort((a,b)=>b[1]-a[1])
 return heading(3,'Stress Test Lab','當城市條件改變，原本的方案還可靠嗎？','Do the same sites hold up as conditions change?')+
 `<div class="controls">${settings()}</div><div class="grid"><div class="seven">
 <h4>${T('65 歲以上覆蓋率','Coverage for ages 65+')} · ${cfg.minutes} min · ${cfg.speeds_kmh.join(' / ')} km/h</h4>
 ${geo('stress',x,'older',planSites(id))}<small>${name(id)} · ${planSites(id).join(' / ')}</small><details><summary>${T("查閱跑次","Run reference")}</summary>${D.where[v+"/"+s]}</details>
 </div><div class="five"><div class="two">${fact(T('全體覆蓋率','Overall'),pct(x.ratio))}${fact('65+',pct(x.older))}</div>
 ${fact(T('所選方案遺憾 · 百分點','Regret · percentage points'),x.regret===null?'—':pp(x.regret,3))}
 ${intervals(v,s)}
 <p class="note">${T('每個情境可重新選址的最佳覆蓋率','Scenario optimum with relocation')} ${pct(best(v,s)/x.total)}。${T('減去固定方案覆蓋率就是遺憾。現況沒有新增預算，不計遺憾。','Subtract fixed coverage for regret. The no-build baseline has no regret score.')}</p>
 ${id==='B0'?'':`<small>${T('前六個保留情境 · 平均 / 最大','First six held-out tests · mean / worst')} ${pp(series.reduce((a,r)=>a+r[1],0)/6)} / ${pp(series[0][1])} ${unit()} · ${scenario(series[0][0])}</small>`}</div></div>
 <h4>${T('選一格比較固定方案 · 越深代表遺憾越大','Select a cell · darker means greater regret')}</h4>
 ${heat(v,available().slice(1),tests)}
 <details><summary>${T('原設定與歷史情境','Original and historical cases')}</summary>${heat(v,available().slice(1),D.scenarios.slice(0,8).map(z=>z.id))}</details>
 <details><summary>${T('本情境完整比較 · 差距與遺憾皆為百分點','All plans here · gaps and regret in percentage points')}</summary>${scenarioTable(v,s)}</details>
 <p class="insight">${T('情境只改變評分方式。所有登記方案均事先凍結，避開階梯另列，不納入前六項平均。','Scenarios change scoring only. Registered sites were frozen in advance. Avoiding steps is separate from the six-test mean.')}</p>${proof(36,37,39)}`
}
function policyLab(){
 let v=S.version,s=S.scenario,tr=pairs(v,s,ids),id=fixed(),r=result(v,s,id)
 return heading(4,'Policy Lab','覆蓋更多人，一定對高齡者更有利嗎？','Does reaching more adults also help older residents?')+
 `<div class="controls">${settings()}</div><div class="grid"><div class="six">${plot(v,s)}</div>
 <div class="six">${fact(T('登記方案間出現取捨的配對數','Pairs showing a trade-off'),tr.length)}
 <p>${T('兩方案各自在全體或高齡覆蓋率領先對方至少 0.5 個百分點，才算一次取捨。','One plan must lead overall and the other among older adults by at least 0.5 percentage points each.')}</p>
 <h4>${name(id)}</h4>${bar('18–64',r.adult,1,pct(r.adult),'#556877')}${bar('65+',r.older,1,pct(r.older))}
 <p>${T('18–64 歲減去高齡覆蓋率','18–64 minus 65+')} <b>${pp(r.gap)} ${unit()}</b></p>
 ${tr.length?`<details><summary>${T('比較有取捨的配對','Inspect pairs')}</summary>${table([T('全體領先','Overall lead'),T('高齡領先','65+ lead'),unit(),unit()],tr.map(([a,b,x,y])=>[name(a),name(b),pp(x),pp(y)]))}</details>`:''}</div></div>
 ${scenarioTable(v,s)}<small>${T('差距及遺憾為百分點。僅比較已完成的覆蓋率目標，不含公平或穩健最佳化。','Gaps and regret are percentage points. Coverage optimisation only. Equity and robustness objectives remain future work.')}</small>${proof(38)}`
}
