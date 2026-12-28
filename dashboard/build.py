"""Incremental offline v2, using hash-locked v1 assets and the same GIS exporter."""
from pathlib import Path
import csv,hashlib,json,sys
src=Path('dashboard')
out=Path(sys.argv[1] if len(sys.argv)>1 else 'portfolio/decision')
from tools.history_blob import historical_bytes
v1=Path('git/1f80d03c5f9eaa7d578e87c72b93031807b4d7a1/portfolio/research')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def records(n):return list(csv.DictReader(open('control/'+n+'.csv',encoding='utf8')))
verified={Path(r['path']):r['sha256'] for r in records('evidence') if r['status']=='verified'}
def write(name,s):
    p=out/name
    if p.resolve() in {k.resolve() for k in verified} and (not p.exists() or p.read_bytes()!=s.encode()):raise ValueError('Choose a fresh output folder')
    p.write_bytes(s.encode())
def get(name):
    p=v1/name
    return historical_bytes(Path.cwd(),p.as_posix(),verified[p]).decode('utf8').replace('\r\n','\n')
out.mkdir(exist_ok=True,parents=True)
if out.resolve()==Path('portfolio/research').resolve():
    raise ValueError('Retired output directory')
for name in ('data.js','streets.js','atlas.css','labs.js','base.js'):write(name,get(name))
data=json.loads(get('data.js')[8:-1])
meta={}
for p in data['plans']:
    r=next(x for x in records('runs') if x['plan_id']==p['id'] and x['status']=='succeeded')
    assert sha(r['plan_path'])==r['plan_sha256'] and sha(r['config_path'])==r['config_sha256']
    a=json.loads(Path(r['plan_path']).read_text())
    assert all(a[k]==v for k,v in p.items()) and a['status']=='optimal' and a['gap']==0
    meta[p['id']]={**a,**{k:r[k] for k in 'run_id dataset_ids config_path config_sha256 plan_sha256 objective_id k code_commit solver_status optimality_gap'.split()}}
assert len(meta)==6
claims=[{k:r[k] for k in ('claim_id','claim_text','evidence_ids','run_ids','limitations')} for r in records('claims') if r['status']=='verified']
write('plans.js','const registry='+json.dumps(meta,ensure_ascii=False)+';D.claims='+json.dumps(claims,ensure_ascii=False)+';')
html=get('index.html')
for a,b in [('Taipei research atlas','Urban Decision Experiments'),('#urban','#model'),('Urban Explorer','Model Lab'),('<a href="#access">Accessibility Lab</a>',''),('<a href="#experiment">Experiment Lab</a>',''),('Decision Lab</a>','Decision Lab</a><a href="#stress">Stress Test Lab</a><a href="#policy">Policy Lab</a>'),('</head>','<link rel="stylesheet" href="workspace.css"></head>'),('<main>', '<div id="context"></div><main>'),('src="pages.js"></script>','src="plans.js"></script><script src="shared.js"></script><script src="workflow.js"></script><script src="app.js"></script>')]:
    html=html.replace(a,b)
assert html.count('<a href=')==7
phrases=dict(line.split('|',1) for line in (src/'zh.tsv').read_text(encoding='utf8').splitlines() if line)
toolbar='<div role="group" aria-label="Language / 語言" id="languages"><button lang="en">EN</button><button lang="zh-Hant">繁中</button></div>'
html=html.replace('</header>',toolbar+'</header>').replace('</head>','<link rel="stylesheet" href="language.css"></head>')
html=html.replace('Local review only','Offline research edition').replace('</body>','<script src="language.js"></script></body>')
write('index.html',html)
write('language.css',(src/'language.css').read_text(encoding='utf8'))
write('language.js','const phrases='+json.dumps(phrases,ensure_ascii=False)+';\n'+(src/'language.js').read_text(encoding='utf8'))
write('CR017_POLICY_DESIGN.md',Path('docs/CR017_POLICY_DESIGN.md').read_text(encoding='utf8'))
write('USER_GUIDE.md',Path('docs/USER_GUIDE.md').read_text(encoding='utf8'))
old=get('pages.js').replace(' No public repository has been authorised.','')
old=old.replace("route==='overview'||S.scenario==='ref'","route==='overview'&&i===3?'048 / 049 · six tests':route==='policy'?'030 / 048 / 049 · B3 first plans':route==='overview'||S.scenario==='ref'")
write('shared.js',old[:old.index('function decision()')].replace("plans().filter","(route==='policy'?D.plans.filter(p=>p.role==='first'&&p.model==='A2'):plans()).filter").replace("S.plan==='all'","route==='policy'||S.plan==='all'")+old[old.index('const summary='):old.index('function overview()')]+old[old.index('function lineage'):old.index('const routes=')]+old[old.index('function download'):old.index('document.onchange')])
geo=get('geo.js')
for a,b in [
 ("r=ms.length?9:clinic?(plan?3:5):4","r=!base?(w<420?2.1:3):ms.length?9:clinic?(plan?3:5):4"),
 ("a.lineWidth=2;a.strokeStyle='white';a.stroke()","a.lineWidth=base?2:1;a.strokeStyle='white';a.stroke()"),
 ('for(let p of base?D.points:[])','for(let p of D.points)'),
 ("u?layers[p.kind]:p.kind==='clinic'||(p.kind==='candidate'&&sites(p.id).length)","u?layers[p.kind]:plan?p.kind==='clinic'||p.kind==='candidate'&&((S.pool&&route!=='policy')||sites(p.id).length):p.kind==='origin'&&(S.nodes||time(p.v,m.includes('-')?m.slice(0,2):m)==null)"),
 ('if(plan)c.hits.reverse()', "if(plan)c.hits.sort((a,b)=>sites(a.p.id).length-sites(b.p.id).length)"),
 ("plan&&t.p.kind==='candidate'","plan&&sites(t.p.id).length"),
 ("c.hits.push({x,y,p})","if(!base&&S.low){let t=time(p.v,m.slice(0,2));if(t!==null&&t<=+S.t)continue}c.hits.push({x,y,p})"),
 ("a.save();a.translate(x,y);a.beginPath()", """if(!base){
 let t=time(p.v,m.includes('-')?m.slice(0,2):m)
 if(t===null){a.font='bold 15px Arial';a.lineWidth=3;a.strokeStyle='white';a.strokeText('×',x-5,y+5);a.fillStyle='#512c37';a.fillText('×',x-5,y+5);continue}
 if(S.low&&t<=+S.t)continue
 }
 a.save();a.translate(x,y);a.beginPath()"""),
 ("p.kind==='origin'?C.primary","p.kind==='origin'?(base?C.primary:time(p.v,m.slice(0,2))>+S.t?'#a5303a':'#23343d')"),
 ("if(!u||layers.water)","if((base&&!u)||layers.water)"),
 ("if(!u||layers.boundary)","if((base&&!u)||layers.boundary)"),
 ("m==='decision'?siteInfo():info()","m==='decision'?inspectSite():info()")]:
    assert a in geo,a
    geo=geo.replace(a,b)
write('geo.js',geo)
for name in ['app.js','workflow.js','workspace.css']:
    write(name,(src/name).read_text(encoding='utf8'))

