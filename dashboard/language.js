// Generated bilingual shell inserts the phrase table before this script.
(()=>{
 const original=new WeakMap(), attrs=new WeakMap(), key='UrbanAccess.language'
 const group=document.querySelector('#languages')
 let zh=false
 const word=x=>Object.hasOwn(phrases,x)?phrases[x]:x
 function translate(s){
  if(Object.hasOwn(phrases,s))return word(s)
  if(s===summary())return '在大安區與萬華區，各模型首解與 A2 參考最佳覆蓋率的差距為 '+scores('ref','first').map(r=>r.model+' '+pp(r.regret_pp).replace('pp','個百分點')).join('、')+'。共有 '+D.ties[0].also_ref_optimal+' 組選址在三種模型下都達到最佳，因此首解的落差可以避免。結果僅代表潛在可及性，無法推論實際就醫或健康效益。'
  if(s.includes('\n'))return s.split('\n').map(translate).join('\n')
  if(s.startsWith('A straight line can hide'))return '直線距離忽略繞路，統一步速也可能掩蓋年齡差異。選擇模型，找出 '+D.cfg.primary_k+' 個假想服務點，再看看情境改變後，原來的選址是否仍然可靠。'
  if(s.startsWith('Represent each village'))return '每里以一個需求點估計到最近診所的步行時間。從候選地點選出 '+D.cfg.primary_k+' 處，讓 '+D.cfg.threshold_min+' 分鐘內可達的戶籍成年人口最多。固定選址後，先以 A2 比較，再進行壓力測試。'
  if(s.startsWith('For binary site choices'))return '二元選址變數 x 滿足 Σx = '+D.cfg.primary_k+'。B3 最大化 Σᵢ wᵢ yᵢ。若時間門檻內可抵達現有或新增設施，yᵢ = 1。覆蓋率 C = Σᵢ wᵢ yᵢ / Σᵢ wᵢ。'
  if(s.startsWith('Local research edition'))return '研究版本 · '+C.version+' · '+C.analysis+'。點選指標即可查閱來源。'
  if(s.startsWith('Only model choice'))return '僅沿用所選模型。選址固定使用兩區全部成年人口與 '+D.cfg.threshold_min+' 分鐘門檻。'
  if(s.startsWith('Da’an 大安 · Wanhua'))return '臺北市大安區與萬華區　/　預先計算的試點結果 ·'
  if(s.includes('© OpenStreetMap'))return '/　© OpenStreetMap contributors, ODbL　/　離線研究版'
  if(s.includes(' registered adults.'))return s.split(' ')[0]+' 位戶籍成年人。地圖僅標示區內診所，基準覆蓋率也包含符合條件的區外診所。'
  if(s.includes(' triples are optimal'))return '共有 '+s.split(' ')[0]+' 組三點選址在各模型下均為最佳。選取其他並列解可能避免首解的落差。'
  if(s.includes(' · '))return s.split(' · ').map(translate).join(' · ')
  if(s.startsWith('· '))return '· '+translate(s.slice(2))
  if(s.startsWith('A')&&s.includes(' / '))return s.split(' / ').map(word).join(' / ')
  if(/^\d\d \/ /.test(s))return s.slice(0,5)+word(s.slice(5))
  return s.replace(/^Load (A\d) first plan$/,'載入 $1 首解').replace(/^Load (A\d) decision →$/,'載入 $1 選址 →')
   .replace(/^Coverage within (\d+) min$/,'$1 分鐘內的覆蓋率').replace(/^Within (\d+) min$/,'$1 分鐘內可達')
   .replace(/^Budget (\d+) sites$/,'預算上限 $1 處').replace(/^Budget$/,'預算').replace(/ facilities$/,' 處設施').replace(/^E3 evaluation only$/,'僅供 E3 評估').replace(/ tests$/,' 個情境')
   .replace(/^Site (\d+)/,'地點 $1').replace(/ candidates$/,' 個候選點').replace(/^vs A0$/,'相較 A0')
   .replace(/^optimal · gap /,'最佳解 · 求解差距 ').replace(/^optimal$/,'最佳解').replace(/^gap /,'求解差距 ')
   .replace(/ first$/,' 首解').replace(/ alternate$/,' 替代解').replace(/ selected/g,' 已選用').replace(/ covered$/,' 已覆蓋')
   .replace(/ adults$/,' 人（成年）').replace(/ aged 65\+$/,' 人（65 歲以上）').replace(/ pp$/,' 個百分點').replace(/ min\b/g,' 分鐘').replace(/ change$/,' 差值')
   .replace(/^Interactive map /,'互動地圖 ').replace(/^(\S+) to /,'$1 至 ')
 }
 function localise(root){
  if(!root||!root.isConnected||group.contains(root))return
  if(root.nodeType===3){
   if(!root.parentElement||root.parentElement.closest('script,style,noscript,#languages'))return
   if(!original.has(root))original.set(root,root.data)
   let raw=original.get(root),s=raw.trim()
   if(!s)return
   let value=zh?raw.replace(s,()=>translate(s)):raw
   if(root.data!==value)root.data=value
   return
  }
  if(root.nodeType!==1)return
  for(let name of ['title','aria-label','alt'])if(root.hasAttribute(name)){
   if(!attrs.has(root))attrs.set(root,{})
   let raw=attrs.get(root)[name]??=root.getAttribute(name)
   root.setAttribute(name,zh?translate(raw):raw)
  }
  for(let n of root.childNodes)localise(n)
 }
 function choose(code){
  zh=code==='zh-Hant'
  document.documentElement.lang=zh?'zh-Hant':'en'
  document.title=zh?'UrbanAccess · 城市選址決策實驗室':'UrbanAccess · Urban Decision Experiments'
  for(let b of group.children)b.setAttribute('aria-pressed',String(b.lang===document.documentElement.lang))
  localise(document.body)
  try{localStorage.setItem(key,document.documentElement.lang)}catch{}
  redraw()
 }
 group.onclick=e=>{if(e.target.lang)choose(e.target.lang)}
 let saved
 try{saved=localStorage.getItem(key)}catch{}
 choose(saved)
 new MutationObserver(list=>{if(zh)for(let change of list)for(let node of change.addedNodes)localise(node)}).observe(document.body,{childList:true,subtree:true})
 document.addEventListener('click',e=>{
  if(zh&&e.target.closest('[data-summary]')){
   e.stopImmediatePropagation()
   download('UrbanAccess-zh.txt',C.version+' · '+C.analysis+'\n'+translate(summary()))
  }
 },true)
})()
