// Extracted from EV-0240. Run python portfolio/redesign/extract.py --check from repository root.
const int=n=>Math.round(n).toLocaleString('en-US'),pp=(n,d=2)=>(Math.abs(n)<.5*10**-d?0:n).toFixed(d),pct=n=>n===1?'100%':(100*n).toFixed(2)+'%';

const scenarioName=id=>({NOM_A0:t('A0 as designed','A0 原設定'),NOM_A1:t('A1 as designed','A1 原設定'),NOM_A2:t('A2 as designed','A2 原設定'),SLOW_2_4:t('65+ at 2.4 km/h','65+ 2.4 km/h'),OLDER_3_6:t('65+ at 3.6 km/h','65+ 3.6 km/h'),THRESHOLD_10:t('10 minutes','10 分鐘'),THRESHOLD_20:t('20 minutes','20 分鐘'),CROSS_BOUNDARY:t('Clinics inside the two districts only','只計兩區內診所'),H1:t('65+ at 2.7 km/h','65+ 2.7 km/h'),H2:t('65+ at 3.3 km/h','65+ 3.3 km/h'),H3:t('13 minutes','13 分鐘'),H4:t('17 minutes','17 分鐘'),H5:t('2.7 km/h and 13 minutes','2.7 km/h 且 13 分鐘'),H6:t('3.3 km/h and 17 minutes','3.3 km/h 且 17 分鐘'),H7:t('65+ avoid steps','65+ 避開階梯')})[id];

const plan=id=>D.plans.find(p=>p.id===id),planSites=id=>id==='OWN'?S.own:id==='B0'?[]:plan(id).sites,spot=Object.fromEntries(D.candidates.map(c=>[c[0],[c[1],c[2]]])),order=Object.fromEntries(D.candidates.map((c,i)=>[c[0],i]));
const find=(table,q)=>D[table].find(r=>Object.entries(q).every(([k,v])=>r[k]===v));

function score(version,scenario,sites){
  const r=D.reach[version],s=r.scenarios[scenario],got=s.base.slice(),cols=sites.map(x=>order[x]);
  for(const [group,mass,hex] of s.rest)if(cols.some(c=>parseInt(hex[c>>2],16)>>(3-(c&3))&1))got[group]+=mass;
  const sum=(a,k)=>a.reduce((n,x,i)=>k===2||i%2===k?n+x:n,0),people=[0,1,2].map(k=>sum(got,k)/r.scale),all=[0,1,2].map(k=>sum(r.total,k)/r.scale);
  return{got:got.map(x=>x/r.scale),of:r.total.map(x=>x/r.scale),adult:people[0]/all[0],older:people[1]/all[1],covered:people[2],total:all[2],ratio:people[2]/all[2],gap:100*(people[0]/all[0]-people[1]/all[1])};
}
const best=(v,s)=>{const x=D.scores.find(r=>r.version===v&&r.scenario===s&&r.regret_people!=='');return x.covered+x.regret_people};
const regret=(v,s,x)=>100*(best(v,s)-x.covered)/x.total;
const result=(v,s,id)=>{const x=score(v,s,planSites(id));return{...x,regret:id==='B0'?null:regret(v,s,x)}};
const share=(x,i,g)=>{const k=g==='adult'?[0]:g==='older'?[1]:[0,1],n=k.reduce((a,j)=>a+x.got[2*i+j],0),d=k.reduce((a,j)=>a+x.of[2*i+j],0);return{n,d,r:n/d}};

const mix=(stops,x)=>{x=Math.max(0,Math.min(1,x))*(stops.length-1);const i=Math.min(stops.length-2,Math.floor(x)),f=x-i,h=c=>[1,3,5].map(j=>parseInt(c.slice(j,j+2),16)),a=h(stops[i]),b=h(stops[i+1]);return'#'+a.map((v,j)=>Math.round(v+(b[j]-v)*f).toString(16).padStart(2,'0')).join('')};

function pairs(v,s,ids){const x=ids.map(id=>[id,result(v,s,id)]),out=[];x.forEach(([a,p],i)=>x.slice(i+1).forEach(([b,q])=>{const w=100*(p.ratio-q.ratio),o=100*(p.older-q.older);if(Math.min(w,-o)>=.5)out.push([a,b,w,-o]);if(Math.min(-w,o)>=.5)out.push([b,a,-w,o])}));return out}
function apart(a,b){const p=a.map(x=>spot[x]),q=b.map(x=>spot[x]),d=(u,v)=>Math.hypot(u[0]-v[0],u[1]-v[1]);return Math.min(...[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]].map(o=>o.reduce((n,j,i)=>n+d(p[i],q[j]),0)/3))}
const weaker=r=>Math.min(...['63000030','63000070'].map(d=>{let n=0,m=0;D.villages.forEach((v,i)=>{if(v.id.startsWith(d)){n+=r.got[2*i+1];m+=r.of[2*i+1]}});return n/m}));
const shared={"P": [{"site1": "2384153370", "site2": "7107777004", "site3": "11521819972"}, {"site1": "2384153370", "site2": "11515228061", "site3": "11521819972"}, {"site1": "2490691869", "site2": "7107777004", "site3": "11521819972"}, {"site1": "2490691869", "site2": "11515228061", "site3": "11521819972"}, {"site1": "3169080469", "site2": "7107777004", "site3": "11521819972"}, {"site1": "3169080469", "site2": "11515228061", "site3": "11521819972"}, {"site1": "7107777004", "site2": "11521819972", "site3": "12757879964"}, {"site1": "11515228061", "site2": "11521819972", "site3": "12757879964"}], "R": [{"site1": "761128920", "site2": "6761329956", "site3": "7205002568"}, {"site1": "3169080469", "site2": "6761329956", "site3": "7205002568"}]};