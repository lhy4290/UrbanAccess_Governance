// T041: retain the local interface as the Traditional Chinese source.
let en=false
const englishVillages=/*VILLAGES*/
const localLabels=[]
function localize(selector,text,attr){
 const nodes=all(selector)
 const values=Array.isArray(text)?text:[text]
 if(nodes.length!==values.length)throw Error(selector)
 nodes.forEach((node,i)=>{
  const initial=attr?node.getAttribute(attr):node.textContent
  localLabels.push(()=>{const value=en?values[i]:initial
   if(attr)node.setAttribute(attr,value);else node.textContent=value
  })
 })
}
localize('title','UrbanAccess | Taipei clinic map')
localize('nav','Research questions','aria-label')
localize('nav button',['Walk to a clinic','Add sites','Test scenarios'])
localize('#help','Methods')
localize('#drawer','Data & settings')
localize('[data-focus]',['Both districts','Wanhua','Da’an'])
localize('#village','Find a village','aria-label')
localize('#clear','Clear')
localize('#clock','Walking time','aria-label')
localize('canvas[tabindex]','Da’an and Wanhua. Drag or use arrow keys to pan. Press plus or minus to zoom.','aria-label')
localize('[data-op]',['Zoom out','Zoom in','Reset view'],'aria-label')
localize('[data-op=Home]','Reset view','title')
localize('#factor','Zoom level','aria-label')
localize('#close','Close panel ×')
localize('footer span','Taipei · Da’an and Wanhua · June 2025 registered population · North up · © OpenStreetMap contributors')
localize('footer a','Research brief')
localize('dialog h2','How to read the map')
localize('dialog button','Close')
localize('dialog p',[
 'Each village has one starting point. Coverage is the share of registered residents in the selected age group who can reach the nearest clinic within the time limit. The denominator includes both districts and people with no route. Zooming does not change it.',
 'Straight-line and street estimates assume 4.8 km/h. The age-based estimate uses 3 km/h for people aged 65 and over. These are assumptions. Household walking times were not measured.',
 'Each method selects three of 282 possible sites to reach as many adults as possible. All plans are then evaluated at 15 minutes using age-based speeds. This favours the age-based plan. Eight combinations are optimal under all three methods, so results can depend on which tied plan is chosen.',
 'Scenario tests keep the first three sites chosen by each method. The gap is the best coverage possible if we could choose again in that scenario minus coverage with the fixed sites, in percentage points. Residential weighting can produce fractional estimates.',
 'The map shows 93 clinics located within the two districts. Names match the Chinese health insurance register. The baseline also includes known clinics outside the districts, where records are incomplete. Potential access cannot establish actual visits or clinic capacity.',
 'Drag to pan. Scroll or pinch to zoom. Select a cross for a clinic name or a blue number to zoom in on nearby clinics. Select the map to inspect a village.',
 '2026 boundaries and streets · Results computed 27 Dec 2026 · Taipei City Government, National Land Surveying and Mapping Center, National Health Insurance Administration and OpenStreetMap (ODbL).'
])
localize('dialog a',['Walking data','Site plans','Scenarios'])
const englishScenes={THRESHOLD_10:'10-minute walk',THRESHOLD_20:'20-minute walk',SLOW_2_4:'Age 65+ at 2.4 km/h',OLDER_3_6:'Age 65+ at 3.6 km/h',CROSS_BOUNDARY:'Local clinics only',ALT_DEMAND_ALLOCATION:'Weight by residential area'}
const englishAges={older:'Ages 65+',adult:'Ages 18–64',all:'All adults'}
const englishMethods=['Straight line','Streets · same speed','Streets · slower at 65+']
function englishPanel(r,den,delta){
 const method=models.indexOf(model)
 $('h1').textContent=['Who can walk to a clinic in '+time+' minutes?','Who gains access with three new sites?','Who can still get there if conditions change?'][tab]
 const group={older:'people aged 65+',adult:'adults aged 18–64',all:'all adults'}[age]
 $('#answer').textContent=['Share of '+group+' within walking distance','More adults within a 15-minute walk','Share of adults who can reach a clinic or new site'][tab]
 $('#hero').textContent=tab===1?'+'+num(delta):pct(r.ratio)
 $('#count').textContent=tab===1?'From '+num(+r.covered-delta)+' to '+num(r.covered)+' adults':(tab===2&&scenario==='ALT_DEMAND_ALLOCATION'?'Weighted estimate · about ':'')+num(Math.round(r.covered))+' of '+num(den)+' people'
 $('#action').textContent=tab?'How were the sites chosen?':'Compare walking assumptions'
 all('#compare .row').forEach((node,i)=>node.lastChild.textContent=englishMethods[i])
 if(!tab)$('#why').textContent=['Straight lines ignore detours. Try a street route to see how the estimate changes.','Everyone walks at 4.8 km/h along streets.',age==='adult'?'Both street methods use 4.8 km/h for ages 18–64 and give the same result.':'People aged 65+ walk at 3 km/h. Other adults walk at 4.8 km/h.'][method]
 else if(tab===1){
  const older=d.groups.find(g=>g.plan===r.plan&&g.district==='63000070'&&g.group==='older')
  $('#why').textContent='All plans are scored using age-based speeds. In Wanhua, '+pct(older.ratio)+' of residents aged 65+ are within reach.'
 }else $('#why').textContent='Sites stay fixed. Coverage for ages 65+ is '+pct(r.older)+'. Overall coverage '+(+r.regret_pp?'is '+(+r.regret_pp).toFixed(2)+' percentage points below the best possible for this scenario.':'matches the best possible for this scenario.')
 const labels=tab?['1–3 · Proposed sites']:['Within time','Too far or no route',...(age==='all'?['One age group only']:[])]
 all('#legend span:not(.clinic)').forEach((node,i)=>node.textContent=labels[i])
 $('#legend small').textContent=tab?'Map colours do not indicate coverage':'One starting point per village'
 $('#legend .clinic').textContent='Clinic · Numbers count clinics'
 $('#context').title='Open data and settings'
 $('#context').textContent=(tab===0?englishAges[age]:tab===1?(role==='first'?'First plan':'Tied plan'):englishScenes[scenario])+' · '+englishMethods[method]
 all('#clock button').forEach(b=>b.textContent=b.dataset.value+' min')
 all('#filters button').forEach(b=>b.textContent=tab?(b.dataset.value==='first'?'First plan':'Alternative with same score'):englishAges[b.dataset.value])
 if(tab===2){
  $('#filters select').setAttribute('aria-label','Choose a scenario')
  all('#filters option').forEach(o=>o.textContent=englishScenes[o.value])
 }
}
function switchLanguage(next){
 en=next
 document.documentElement.lang=en?'en':'zh-Hant'
 for(const translate of localLabels)translate()
 all('#language button').forEach((b,i)=>b.setAttribute('aria-pressed',i===Number(en)))
 all('#village option').forEach((o,i)=>{
  if(!i)o.textContent=en?'Find a village':'找我的里'
  else{
   const [code,name]=d.places[i-1]
   o.textContent=district(code)+' · '+(en?englishVillages[i-1]:name)
  }
 })
 try{localStorage.setItem('urbanaccess.locale',document.documentElement.lang)}catch{}
 preview(-1);resize();panel()
}
all('#language button').forEach((b,i)=>b.onclick=()=>switchLanguage(Boolean(i)))
let initialEnglish=false
try{initialEnglish=localStorage.getItem('urbanaccess.locale')==='en'}catch{}
switchLanguage(initialEnglish)
