'use strict'
const $=q=>document.querySelector(q),all=q=>[...document.querySelectorAll(q)]
let lang='zh'
try{lang=localStorage.getItem('exhibit-lang')==='en'?'en':'zh'}catch{}
const T=(a,b)=>lang==='zh'?a:b, t=(a,b)=>T(b,a)
const join=(a,f)=>a.map(f).join(''),esc=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('"','&quot;')
const models=['A0','A1','A2'],versions=['P','R'],ids=D.plans.map(p=>p.id)
const model=m=>T(['直線距離','步行路網','分齡步行'][models.indexOf(m)],['Straight line','Street network','Age-specific'][models.indexOf(m)])
const ver=v=>v==='P'?T('里代表點','Village points'):T('住宅建築','Buildings')
const age=g=>g==='all'?T('全體成年人','All adults'):g==='adult'?'18–64':'65+'
const unit=()=>T('百分點','percentage points')
const name=id=>id==='B0'?T('不新增','No new sites'):id==='OWN'?T('自選三點','Your sites'):model(plan(id).model)+' · '+(plan(id).rule==='T0'?T('舊版首解','Legacy first'):T('編號規則','ID rule')+' / '+ver(plan(id).version))
const scenario=k=>k.startsWith('NOM_')?model(k.slice(4))+T('原設定',' baseline'):scenarioName(k)
const tests=D.scenarios.filter(x=>x.role==='reserved').map(x=>x.id)
const S={version:'R',group:'all',minutes:15,model:'A2',dm:15,plan:'T1-R-A2',other:'T1-R-A1',own:[],scenario:'H1',sample:'P',limit:15}
const tone=m=>'var(--'+m+')'
const cov=(version,model,minutes=15,group='all')=>find('coverage',{version,model,minutes,group,area:'all'})
const count=(v,i)=>{let x=D.verdicts.filter(d=>d.version===v)[i];return x.hits+'/'+x.of}
const common=(version,minutes)=>find('relations',{version,minutes,model1:'all'}).common
const table=(h,rs)=>`<div class="scroll" tabindex="0"><table><thead><tr>${join(h,x=>`<th>${x}</th>`)}</tr></thead><tbody>${join(rs,r=>`<tr>${join(r,x=>`<td>${x}</td>`)}</tr>`)}</tbody></table></div>`
const buttons=(key,values,fn=x=>x)=>`<div class="switch">${join(values,x=>`<button data-key="${key}" value="${x}" aria-pressed="${S[key]===x}">${fn(x)}</button>`)}</div>`
const select=(key,label,values,fn)=>`<label>${label}<select data-key="${key}">${join(values,x=>`<option value="${x}" ${S[key]===x?'selected':''}>${esc(fn(x))}</option>`)}</select></label>`
const tip=x=>`data-tip="${esc(x)}"`
const shade=n=>mix(['#f6ebe3','#f1d8d1','#dd7865','#b84939','#852d25'],n)
function geo(key,x,g,sites=[],pick=false,compact=false){
 let [w,h]=D.size
 let paths=join(D.villages,(v,i)=>{let a=share(x,i,g);return `<path d="${v.path}" fill="${shade(a.r)}" ${tip(v.name+' · '+age(g)+' '+pct(a.r)+' · '+int(a.n)+' / '+int(a.d))}/>`})
 let dots=join(D.clinics,c=>`<circle class="clinic" cx="${c[0]}" cy="${c[1]}" r="31"/>`)
 let pins=pick?join(D.candidates,([id,a,b])=>`<circle class="candidate" data-site="${id}" cx="${a}" cy="${b}" r="39" ${tip(T('候選點 ','Site ')+id)}/>`):''
 pins+=join(sites,(id,i)=>{let [a,b]=spot[id];return `<g transform="translate(${a} ${b})" ${pick?'data-site="'+id+'"':''} ${tip(T('新增點 ','New site ')+id)}><rect x="-118" y="-118" width="236" height="236" stroke="white" stroke-width="22"/><text y="61" fill="white" text-anchor="middle" font-size="176" font-weight="800">${i+1}</text></g>`})
 return `<div class="geo" data-map="${key}"><svg tabindex="0" role="img" aria-label="${T('萬華與大安區里級覆蓋率，方向鍵平移，加減鍵縮放','Village coverage. Arrow keys pan, plus and minus zoom')}" viewBox="-210 -210 ${w+420} ${h+420}"><g class="land">${paths}</g>${dots}${pins}</svg>
 <div class="legend"><span>0% ${join([0,.25,.5,.75,1],v=>`<i style="background:${shade(v)}"></i>`)} 100%</span><button data-dots aria-pressed="true">○ ${T('診所','Clinics')}</button>${sites.length?T('■ 新增點','■ Added'):''}${pick?T('◎ 候選','◎ Candidate'):''}
 ${compact?'':`<div class="zoom">${join(['+','−','↺'],(l,i)=>`<button data-zoom="${i}" aria-label="${[T('放大','Zoom in'),T('縮小','Zoom out'),T('重設','Reset')][i]}">${l}</button>`)}</div>`}</div>
 <output aria-live="polite"></output></div>`
}
const bar=(label,n,max,value,color='var(--red)')=>`<div class="bar"><div>${label}<strong>${value}</strong></div><div class="track" ${tip(label+' · '+value)}><i style="background:${color};width:${max?100*n/max:0}%"></i></div></div>`
const logbars=(v,min)=>`<h4>${T('並列最佳組數 · 對數刻度','Optimal triples · log scale')}</h4>`+join(models,m=>{let r=find('sets',{version:v,minutes:min,model:m});return bar(model(m),Math.log10(r.optimal_sets),Math.log10(r.feasible),int(r.optimal_sets),tone(m))})+`<small>1 ⟶ ${int(D.sets[0].feasible)} · log₁₀</small>`
function curve(){
 const X=m=>42+(m-5)*12.6,Y=r=>15+(1-r)*155
 return `<svg class="chart" viewBox="0 0 385 210" role="img" aria-label="${T('時間與覆蓋率','Minutes and coverage')}">${join([0,.5,1],y=>`<path class="gridline" d="M42 ${Y(y)}H358"/><text x="36" y="${Y(y)+5}" text-anchor="end">${y*100}%</text>`)}
 ${join([5,10,15,20,30],n=>`<text x="${X(n)}" y="193" text-anchor="middle">${n}</text>`)}
 <path d="M${X(S.minutes)} 12V170" stroke="var(--ink)" stroke-dasharray="2 4"/>
 ${join(models,(m,i)=>{let pts=D.coverage.filter(r=>r.area==='all'&&r.group===S.group&&r.version===S.version&&r.model===m).sort((a,b)=>a.minutes-b.minutes)
 return `<polyline points="${join(pts,r=>X(r.minutes)+','+Y(r.ratio)+' ')}" stroke="${tone(m)}" stroke-width="${S.model===m?3:2}" stroke-dasharray="${['5 4','2 2','none'][i]}" fill="none"/>${join(pts,r=>`<circle data-curve="${m}" data-min="${r.minutes}" cx="${X(r.minutes)}" cy="${Y(r.ratio)}" r="4" fill="${tone(m)}" ${tip(model(m)+' · '+r.minutes+' min · '+pct(r.ratio))}/>`)}`})}</svg>`
}
function intervals(v,s){
 let rows=D.bounds.filter(r=>r.version===v&&r.scenario===s),scale=Math.max(.01,...rows.map(r=>r.max_regret_pp))
 return `<h4>${T('同分解遺憾區間 · 百分點','Regret range of ties · percentage points')}</h4>`+join(rows,r=>{
 let fixed=result(v,s,'T1-'+v+'-'+r.set).regret
 return `<div class="bar"><div>${model(r.set)}<strong>${pp(r.min_regret_pp)} – ${pp(r.max_regret_pp)}　◆ ${pp(fixed)}</strong></div><div class="track"><i style="margin-left:${100*r.min_regret_pp/scale}%;width:${100*(r.max_regret_pp-r.min_regret_pp)/scale}%;background:${tone(r.set)}"></i><b style="left:${100*fixed/scale}%">◆</b></div></div>`})+`<small>0 — ${pp(scale)} · ◆ ${T('固定規則選出的方案','Plan picked by ID')}</small>`
}
function plot(v,s){
 let list=['B0',...ids,...(S.own.length===3?['OWN']:[])],data=list.map(id=>({id,...result(v,s,id)}))
 function axis(k){let a=data.map(r=>100*r[k]),lo=Math.max(0,Math.floor(Math.min(...a))-1),hi=Math.min(100,Math.ceil(Math.max(...a))+1);return [lo,hi]}
 let [xl,xh]=axis('ratio'),[yl,yh]=axis('older')
 return `<svg class="chart" viewBox="0 0 400 280" role="img" aria-label="${T('全體與高齡覆蓋率','All adults vs older residents')}"><text x="12" y="16">65+ (%)</text>${join([0,.5,1],n=>`<path class="gridline" d="M52 ${222-n*183}H368 M${52+n*316} 39V222"/><text x="44" y="${227-n*183}" text-anchor="end">${yl+n*(yh-yl)}</text><text text-anchor="middle" x="${52+n*316}" y="243">${xl+n*(xh-xl)}</text>`)}
 <text x="210" y="270" text-anchor="middle">${T('全體成年人','All adults')} (%)</text>
 ${join(data,r=>{let m=plan(r.id)?.model,i=models.indexOf(m),x=52+316*(r.ratio*100-xl)/(xh-xl),y=222-183*(r.older*100-yl)/(yh-yl)
 return `<g transform="translate(${x} ${y})" data-select="${r.id}" ${tip(name(r.id)+' · '+pct(r.ratio)+' / '+pct(r.older))} stroke="${m?tone(m):'black'}" stroke-width="2" fill="${r.id===S.plan?'#f1d8d1':'none'}" pointer-events="all">${['<rect x="-6" y="-6" width="12" height="12"/>','<path d="M0 -8L7 6H-7Z"/>','<circle r="5"/>'][i]||'<path d="M-6 0H6 M0 -6V6"/>'}${r.id===S.plan?'<circle r="10" fill="none" stroke-dasharray="3 3"/>':''}</g>`})}</svg><small>${join(models,(m,i)=>`<span style="color:${tone(m)}">${['□','△','○'][i]} ${model(m)}　</span>`)}+ ${T('現況或自選。重疊點見表格。','Existing or custom. See table for overlaps.')}</small>`
}
