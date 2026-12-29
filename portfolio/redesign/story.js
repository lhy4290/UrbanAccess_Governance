const nav=()=>[['overview',T('研究總覽','Overview')],['questions',T('研究問題','Questions')],['methods',T('研究方法','Methods')],['labs',T('互動實驗','Experiments')],['findings',T('研究發現','Findings')],['conclusion',T('結論','Conclusion')],['evidence',T('研究證據','Evidence')]]
const intro=(label,title,body)=>`<div class="eyebrow">${label}</div><div class="grid intro"><h2 class="seven">${title}</h2><p class="five">${body}</p></div>`
function diagram(i){
 return `<svg viewBox="0 0 350 180" role="img" aria-label="${model(models[i])}"><rect width="350" height="180" fill="#ebe6dc"/>
 <path d="M-5 42H360 M-5 115H360 M54 0V180 M148 0V180 M250 0V180 M318 0V180" stroke="#c5bcae" stroke-width="13"/>
 ${i===0?'<circle cx="148" cy="115" r="112" fill="#dd7865" fill-opacity=".23" stroke="#b84939" stroke-dasharray="4 4"/><path d="M148 115L250 42" stroke="#222" stroke-width="3" stroke-dasharray="6 4"/>':
 '<path d="M148 115H250V42" fill="none" stroke="#b84939" stroke-width="9" stroke-linejoin="round"/>'}
 ${i===2?'<path d="M148 125H250V115" fill="none" stroke="#222" stroke-width="4"/><circle cx="250" cy="115" r="6"/><text x="213" y="150">65+</text>':''}
 <circle cx="250" cy="42" r="9" fill="#222" stroke="white" stroke-width="2"/><rect x="132" y="99" width="32" height="32" fill="#b84939"/><path d="M148 104V126 M137 115H159" stroke="white" stroke-width="6"/></svg>`
}
const questions=()=>[
 T('不同算法會如何改變醫療可及性估計？','How does the model change estimated access?'),
 T('模型不同，最佳選址一定不同嗎？','Do different models force different placements?'),
 T('更精細的模型能讓固定方案更可靠嗎？','Do finer models give more reliable decisions?'),
 T('總覆蓋率提高，高齡者就會受益嗎？','Does a gain overall always help older adults?')]
const labIDs=['model','decision','stress','policy']
function topStory(){
 let x=score('R','NOM_A2',[]),total=D.sets[0].feasible
 let steps=[
 [T('城市資料','City data'),T('戶籍人口、里界、診所、開放街圖步行路網與住宅。','Registers, boundaries, clinics, walking streets and housing.')],
 [T('人口分布','Place people'),T('每里一點，或依住宅占地面積分配同一批人口。','Use one point per village or weight by residential footprint.')],
 [T('步行時間','Model walks'),T('用三種步行假設，判斷誰能在時限內到達。','Compute reachability under three walking assumptions.')],
 [T('完整枚舉','Test every triple'),T('從 282 點恰選 3 點，找出覆蓋最多人的全部組合。','Choose exactly three of 282 sites. Keep every maximum-coverage tie.')],
 [T('固定後評估','Freeze & test'),T('先鎖定位置，再測試覆蓋率、遺憾與年齡差距。','Fix sites before measuring coverage, regret and age gaps.')]]
 return `<section id="overview"><div class="grid cover"><div class="six">
 <div class="eyebrow">Urban Science　/　Taipei</div>
 <h1>${T('診所該設在<br>哪裡？<em>模型會改變<br>城市決策嗎？</em>','When does a finer walking model <em>change where clinics should go?</em>')}</h1>
 <p>${T('在臺北市大安區與萬華區，如果只能新增三個服務點，怎樣估算步行時間，會讓我們選到不同的地方嗎？','Three hypothetical clinics in Da’an and Wanhua, Taipei. Would you choose different sites if you changed how you measured a walk?')}</p>
 <small>Iris Liu 劉姮妤　 /　 2026　 /　 ${T('學生研究','Student research')}</small>
 <a class="cta" href="#labs">${T('探索研究實驗','Explore the experiments')}　↓</a></div>
 <div class="six plate"><div class="between"><h4>${T('醫療步行可及性','Walking access to clinics')}</h4><b>TAIPEI<br>15 MIN</b></div>
 ${geo('cover',x,'older',[],false,true)}
 <small>${T('65 歲以上覆蓋率 · 分齡步速 · 住宅人口估計。淺色表示覆蓋率較低。','Age 65+ coverage · age-specific speeds · residential estimates. Lighter means lower coverage.')}</small></div></div>
 <div class="scale">${[fact(T('戶籍成年人口','Registered adults'),int(x.total)),fact(T('65 歲以上人口','Adults aged 65+'),int(x.of.reduce((s,n,i)=>s+(i%2?n:0),0))),fact(T('假想候選點','Candidate sites'),D.candidates.length),fact(T('三點配置組合','Possible triples'),int(total))].join('')}</div></section>
 <section id="questions">${intro('Research Motivation',T('一樣的城市，<br>三種不同的觀察方式。','One city, three ways to measure a walk.'),T('診所在街對面，行人卻可能得繞路。即使走同一條路，十五分鐘能走多遠，也會隨假設步速而改變。','A clinic can be across the block yet require a detour. Even along the same route, the distance covered in fifteen minutes depends on walking speed.'))}
 <div class="three">${join(models,(m,i)=>`<article><h4>${model(m)}${T('模型','')}</h4>${diagram(i)}<p>${[T('4.8 km/h · 以診所為圓心畫出直線可達範圍。','4.8 km/h · Draw a circle around the clinic.'),T('4.8 km/h · 沿街道走，轉角會增加距離。','4.8 km/h · Follow streets around the block.'),T('18–64 歲 4.8 km/h，65 歲以上 3.0 km/h。','4.8 km/h at 18–64 and 3.0 km/h at 65+.')][i]}</p></article>`)}</div>
 <small>${T('模型示意圖，非真實街區。十字為診所，黑點為目的地，步速均為假設。','Schematics only. Cross = clinic, dot = destination. All speeds are assumptions.')}</small>
 <h3 class="sub">${T('研究問題','Research questions')}</h3><div class="two qs">${join(questions(),(q,i)=>`<a href="#${labIDs[i]}"><b>0${i+1}</b>${q}<span>↘</span></a>`)}</div></section>
 <section id="methods">${intro('Research Methodology',T('從城市資料到決策實驗。','From city data to decisions.'),T('兩個人口版本使用同一組候選地點、同一預算和同一目標。改變假設，觀察結果能否重現。','Both population versions use the same sites, budget and objective. Which results survive the change in assumptions?'))}
 <div class="process">${join(steps,([a,b],i)=>`<article><b>0${i+1}　${['DATA','DEMAND','MODEL','OPTIMIZE','EVALUATE'][i]}</b><h4>${a}</h4><p>${b}</p></article>`)}</div>
 <details><summary>${T('方法附錄 · 資料日期、公式與參數','Methods appendix · dates, equations and assumptions')}</summary>
 <p>${T('2025 年 6 月戶籍人口搭配 2026 年圖資。時間＝距離 ÷ 步速，不加固定時間。無路徑者仍在分母。里代表點中有八個在堤外或河道，兩里無路網路徑，差異不能只歸因於步速。','June 2025 population and 2026 geography. Time equals distance divided by speed. Disconnected demand stays in the denominator. Eight village points fall outside the levee or in the river and two villages lack network routes. Speed alone cannot explain gaps.')}</p>
 <p>Maximum Coverage Location Problem　 max Σ wᵢ yᵢ　 /　 Σ xⱼ = 3</p><p>${T('每個候選點以 x 表示是否選用。需求點在門檻內可達既有或新增診所時 y 為 1，w 為人口。固定規則按地點編號排序，同分時取第一組。情境最佳值僅供對照。','Each x selects a candidate. A demand group with weight w has y = 1 if any existing or added site is in reach. Ties are resolved by numeric site ID. Each scenario optimum serves only as a benchmark.')}</p>
 <a href="../../docs/PROTOCOL_LOCK_v3.0.md">${T('鎖定研究協定','Locked protocol')}</a></details></section>`
}
function findings(){
 let v=S.sample,n=S.limit
 return intro('Research Findings',T('模型更精細，<br>決策就一定更好嗎？','Does more detail mean a better decision?'),T('改變人口放置方式後，有些結果維持不變，有些則消失。比較前，先分清一組選址與全部並列解。','Some findings survive moving demand. Others disappear. The key distinction is between all tied plans and one choice from that set.'))+
 `<div class="two findings"><article><b>01 / ${T('人口位置','Population')}</b>
 <h3>${T('換一種人口分配方式，缺口估計大幅改變。','The estimated gap depends on where people are placed.')}</h3>
 <div class="two">${join(versions,k=>`<div><h4>${ver(k)}</h4>${geo('pairs'+k,score(k,'NOM_A2',[]),'older',[],false,true)}</div>`)}</div>
 <small>${T('圖為 65 歲以上覆蓋率。下方為未覆蓋的全體成年人。','Maps show coverage at 65+. Bars count all uncovered adults.')}</small>
 ${join(versions,k=>bar(ver(k),cov(k,'A2').uncovered,cov('P','A2').uncovered,int(cov(k,'A2').uncovered)))}
 <p>${T('分齡模型、15 分鐘、既有診所。位置假設改變了估計，現實中的醫療服務沒有因此增加。','Age-specific model, 15 minutes, existing clinics. The estimate changed without adding any real services.')}</p>${proof(32,33)}</article>
 <article><b>02 / ${T('同分解','Tied optima')}</b><h3>${T('最佳組合減少，三種模型仍可能選到同一組。','Fewer ties can still leave shared choices.')}</h3>
 <div class="controls">${buttons('sample',versions,ver)}${buttons('limit',[10,15,20],x=>x+' min')}</div>${logbars(v,n)}
 ${fact(T('三模型共同最佳解','Shared optimal triples'),int(common(v,n)))}
 <p>${T('15 分鐘時，代表點版有 8 組、住宅版有 2 組共同最佳解。縮短至 10 分鐘，兩版都歸零。這些組數不代表選中機率。','At 15 minutes, eight triples are shared with village points and two with buildings. At ten minutes neither version has a shared triple. Counts are not probabilities.')}</p>${proof(34,35)}</article>
 <article><b>03 / ${T('穩健性','Robustness')}</b><h3>${T('排除較差同分解，不保證選出的那一組更好。','Avoiding poor ties does not guarantee a better pick.')}</h3>
 ${buttons('sample',versions,ver)}
 <div class="two">${fact(T('最差同分解達標','Worst ties'),count(v,0))}${fact(T('固定規則單一方案達標','Single ID pick'),count(v,1))}</div>
 <p>${T('分齡相較統一步速路網，遺憾至少降低 0.5 個百分點的情境數。切換下表可檢視各情境。','Tests with at least a half-point regret reduction from uniform to age-specific network speeds. Select a cell for the range.')}</p>
 ${heat(v,models.map(m=>'T1-'+v+'-'+m),tests.slice(0,6))}<h4>${scenario(S.scenario)}</h4>${intervals(v,S.scenario)}
 <p>${T('分齡最佳解是路網最佳解的子集，最差遺憾不會增加，重點是降幅。六個情境偏向分齡設定，住宅版第六項僅降 0.504 個百分點。','The age-specific optima are a subset of network optima, so only the size of the decrease is informative. All six tests favour age-specific assumptions. The sixth building result barely clears the threshold at 0.504 points.')}</p>${proof(36,37)}</article>
 <article><b>04 / ${T('公平性','Equity')}</b><h3>${T('全體與高齡者的覆蓋率不一定同步。','Overall and older coverage can diverge.')}</h3>
 <div class="two">${join(versions,k=>fact(ver(k),count(k,2)))}</div>
 <p>${T('七個保留情境中，至少一對方案在全體和高齡覆蓋率上各領先 0.5 個百分點的情境數。','Cases out of seven in which a pair of plans leads in opposite directions by at least half a point on each measure.')}</p>
 <div class="controls">${buttons('sample',versions,ver)}${select('scenario',T('散點情境','Scatter scenario'),D.scenarios.map(z=>z.id),scenario)}</div>
 ${plot(v,S.scenario)}
 ${table([T('取捨配對數','Trade-off pairs'),...versions.map(ver)],tests.map(k=>[scenario(k),...versions.map(z=>find('rq',{version:z,scenario:k}).tradeoff_pairs)]))}
 <p>${T('觀察到的取捨都牽涉直線方案或跨人口版本的方案。住宅版未達門檻，不能據此宣稱沒有不公平。','Observed trade-offs involve straight-line or cross-version plans. No building case met the threshold. This does not establish fairness.')}</p>${proof(38)}</article></div>`
}

function endStory(){
 const docs=[['../v3/Brief-v3.pdf','研究簡介 PDF','Research brief'],['../../docs/T080_robustness.md','穩健性研究報告','Robustness report'],['../../docs/T084_literature_matrix.md','文獻比較','Literature review'],['../../control/sources.csv','資料來源','Data sources'],['../../docs/V3_RESEARCH_ARCHITECTURE.md','研究方法','Methods'],['../../control/runs.csv','實驗紀錄','Experiment records'],['../../docs/T081_reproduction.md','重現報告','Reproduction report'],['../../docs/V3_REPOSITORY.md','重建說明','Build guide'],['../v3/index.html','原版研究平台','Original research labs'],['https://github.com/lhy4290/UrbanAccess_Governance','GitHub · 僅公開舊版，需連線','GitHub · earlier release, online']]
 return `<section id="conclusion"><div class="grid"><div class="six"><div class="eyebrow">Conclusion</div><h2>${T('可靠的城市決策，<br>不只是一個最佳解。','A reliable decision takes more than one optimum.')}</h2>
 <p>${T('先問人口放在哪裡，再問哪些地點同分。固定所選位置後，才能看清楚條件改變時，誰還走得到。','Locate demand, identify tied choices and freeze the sites. Then test who stays within reach when conditions change.')}</p></div>
 <div class="six">${join([T('檢查空間聚合與模型假設的敏感度。','Test sensitivity to demand aggregation and walking assumptions.'),T('比較全部最佳解、共同解及固定選址的跨情境表現。','Compare optimal sets, shared solutions and fixed sites across scenarios.'),T('重現實驗，同時揭露效率與高齡覆蓋的取捨。','Reproduce results and check who benefits from overall gains.')],a=>`<p class="rule">${a}</p>`)}</div></div>
 <h4>${T('解讀限制','Limits of inference')}</h4><p>${T('步速為假設。住宅人口按占地面積估算，未計樓層。路線只做圖資核對，未實地驗證。候選點不代表可施工位置。可達不等於實際就醫、診所容量或健康效益。兩區的保留情境不構成獨立外部驗證。','Speeds are assumed. Residential weights use footprints without floor counts. Routes were checked on maps only. Hypothetical sites need not be buildable. Access does not measure use, capacity or health. Held-out scenarios in two districts are not external validation.')}</p></section>
 <section id="evidence" class="grid"><div class="five"><div class="eyebrow">Researcher</div><h3>Iris Liu · 劉姮妤</h3><p>National Taipei University of Technology<br>Information and Finance Management</p>
 <p>${T('研究動機是了解看似細微的步行假設，何時會影響有限醫療資源的分配。研究結合地理分析、離散最佳化、情境測試及互動製圖。','The study asks when small differences in walking assumptions affect scarce resource allocation. It combines GIS, discrete optimisation, scenario testing and interactive cartography.')}</p>
 <p>${T('Iris 負責研究方向與關鍵審核，確認了兩種人口表示和測試前的方案凍結。AI 協助程式、測試與整理結果。個人操作日誌待本人確認。','Iris supervised the study and approved the two demand representations and the pre-test freeze. AI assisted with code, testing and documentation. The personal exercise log awaits owner review.')}</p>
 <h4>Future work</h4><p>${T('公平優先與穩健優先的獨立最佳化尚未執行。','Separate equity-first and robust optimisations have not been run.')}</p></div>
 <div class="seven"><div class="eyebrow">Research Evidence</div>
 <div class="links">${join(docs,([url,z,e])=>`<a target="_blank" rel="noopener" href="${url}">${T(z,e)} ↗</a>`)}</div>
 <details><summary>${T('原始圖表 · 本次與歷史對照','Original figures and historical comparisons')}</summary>${join([1,2,3,4],i=>`<p><a href="../v3/figures/FIG-V3-0${i}.svg">Figure 0${i} ↗</a>　<a href="../boards/FIG-0${i}.svg">v2 · 0${i} ↗</a></p>`)}</details>
 <details><summary>${T('研究主張、證據與限制','Claims, evidence and limits')}</summary>${join(D.claims,c=>`<p>${c.claim_id} · ${esc(T(c.claim_text,c.en))}</p><small>${esc(c.limitations)} · ${c.evidence_ids}</small>`)}${table(['ID',T('資料完整性驗證','File integrity')],D.evidence.map(e=>[e.evidence_id,e.sha256]))}</details>
 <details><summary>${T('實驗、指令與固定方案','Runs, commands and frozen plans')}</summary>${table(['ID','Commit',T('指令','Command')],D.runs.map(r=>[r.run_id,r.code_commit,esc(r.command)]))}${table(['ID',T('地點','Sites'),'SHA-256'],D.plans.map(p=>[p.id,p.sites.join(', '),p.sha256]))}</details></div></section>
 <footer>UrbanAccess　/　Taipei · 2026　 /　© OpenStreetMap contributors · ODbL　/　${T('學生研究，未經同儕審查','Student research, not peer reviewed')}</footer>`
}
function paint(){
 document.documentElement.lang=T('zh-Hant','en')
 $('header').innerHTML=`<a class="brand" href="#overview">Urban<em>Access</em></a><nav>${join(nav(),([id,n])=>`<a href="#${id}">${n}</a>`)}</nav><button data-language>${T('EN','繁中')}</button>`
 $('main').innerHTML=topStory()+`<section id="labs"><div class="eyebrow">Interactive Experiments</div><div class="labnav">${join(labIDs,(id,i)=>`<a href="#${id}">0${i+1}　${T(['模型','選址','壓力','公平'][i],['Model','Decision','Stress','Equity'][i])} ↘</a>`)}</div>${join(labIDs,id=>`<article class="lab" id="${id}"></article>`)}</section><section id="findings"></section>`+endStory()
 update()
}
function update(){
 const active=document.activeElement,sel=active?.closest('article,section')?.id
 const anchor=active?.closest('.lab,section'),y=anchor?.getBoundingClientRect().top
 const keep=active?.dataset.key,value=active?.value
 let opened=all('details').map(x=>x.open)
 ;[modelLab,decisionLab,stressLab,policyLab].forEach((fn,i)=>$('#'+labIDs[i]).innerHTML=fn())
 $('#findings').innerHTML=findings()
 all('details').forEach((x,i)=>x.open=!!opened[i])
 if(keep&&sel)all('#'+sel+' [data-key="'+keep+'"]').find(x=>x.tagName==='SELECT'||x.value===value)?.focus({preventScroll:true})
 if(anchor?.isConnected)window.scrollBy(0,anchor.getBoundingClientRect().top-y)
 all('.geo').forEach(bindMap)
 $('#tip').hidden=true
}
const views={}
function bindMap(box){
 let svg=box.querySelector('svg'),key=box.dataset.map,state=views[key]??={z:1,x:0,y:0},drag
 const [w,h]=D.size
 function zoom(f){
  if(!f)Object.assign(state,{z:1,x:0,y:0})
  state.z=Math.max(1,Math.min(14,state.z*(f||1)))
  let dx=(w+420)/state.z,dy=(h+420)/state.z
  state.x=Math.max(-(w+420-dx)/2,Math.min((w+420-dx)/2,state.x))
  state.y=Math.max(-(h+420-dy)/2,Math.min((h+420-dy)/2,state.y))
  svg.setAttribute('viewBox',[w/2-dx/2+state.x,h/2-dy/2+state.y,dx,dy].join(' '))
 }
 zoom(1)
 box.querySelectorAll('[data-zoom]').forEach(b=>b.onclick=()=>zoom([1.4,1/1.4,0][b.dataset.zoom]))
 let dots=box.querySelector('[data-dots]')
 function visibility(){dots.setAttribute('aria-pressed',String(!state.hide));svg.classList.toggle('hide',!!state.hide)}
 dots.onclick=()=>{state.hide=!state.hide;visibility()};visibility()
 svg.onwheel=e=>{if(!e.ctrlKey&&!e.shiftKey)return;e.preventDefault();zoom(e.deltaY>0?.82:1.22)}
 svg.onkeydown=e=>{
 let k=e.key
 if(!['ArrowLeft','ArrowRight','ArrowUp','ArrowDown','+','=','-','0'].includes(k))return
 e.preventDefault()
 state.x+=({'ArrowRight':1,'ArrowLeft':-1}[k]||0)*500/state.z
 state.y+=({'ArrowDown':1,'ArrowUp':-1}[k]||0)*500/state.z
 zoom(({'+':1.4,'=':1.4,'-':.72,'0':0})[k]??1)
 }
 svg.onpointerdown=e=>{drag=[e.clientX,e.clientY,state.x,state.y,e.target];svg.setPointerCapture(e.pointerId)}
 svg.onpointermove=e=>{
 if(!drag)return
 let k=(w+420)/state.z/svg.clientWidth
 state.x=drag[2]+(drag[0]-e.clientX)*k;state.y=drag[3]+(drag[1]-e.clientY)*k;zoom(1)
 }
 svg.onpointercancel=()=>drag=null
 svg.onpointerup=e=>{
 if(drag&&Math.hypot(drag[0]-e.clientX,drag[1]-e.clientY)<5){
 let a=drag[4].closest('[data-tip]')
 if(a?.dataset.site)toggle(a.dataset.site)
 else box.querySelector('output').textContent=a?.dataset.tip||''
 }
 drag=null
 }
}
function toggle(id){
 if(S.own.includes(id))S.own=S.own.filter(x=>x!==id)
 else if(S.own.length<3)S.own.push(id)
 update()
}
function change(key,x){S[key]=['minutes','limit','dm'].includes(key)?Number(x):x;update()}
document.onchange=e=>{
 let el=e.target
 if(el.id==='candidate'&&el.value)toggle(el.value)
 else if(el.dataset.key)change(el.dataset.key,el.value)
}
document.onclick=e=>{
 let el=e.target.closest('button,[data-curve],[data-select]')
 if(!el)return
 let a=el.dataset
 if('language'in a){
 let here=all('main>section,.lab').filter(x=>x.getBoundingClientRect().top<100).at(-1)
 lang=lang==='zh'?'en':'zh';try{localStorage.setItem('exhibit-lang',lang)}catch{}
 paint();if(here&&here.id!=='overview')$('#'+here.id).scrollIntoView()
 $('[data-language]').focus({preventScroll:true});return
 }
 if(a.key)return change(a.key,el.value)
 if(a.site)return toggle(a.site)
 if('clear'in a)S.own=[]
 else if('triple'in a){S.own=Object.values(shared[S.version][+a.triple]);S.plan='OWN'}
 else if(a.cell){[S.scenario,S.plan]=a.cell.split('|');if(el.closest('#findings'))S.version=S.sample}
 else if(a.curve){S.model=a.curve;S.minutes=+a.min}
 else if(a.select)S.plan=a.select
 else return
 update()
}
document.onpointermove=e=>{
 let a=e.target.closest('[data-tip]'),b=$('#tip')
 b.hidden=!a||!!e.buttons
 if(!b.hidden){b.textContent=a.dataset.tip;b.style.left=Math.min(innerWidth-b.offsetWidth-8,e.clientX+14)+'px';b.style.top=Math.max(5,Math.min(innerHeight-b.offsetHeight-8,e.clientY+14))+'px'}
}
document.addEventListener('scroll',()=>$('#tip').hidden=true)
paint()
if(location.hash)document.getElementById(location.hash.slice(1))?.scrollIntoView()
