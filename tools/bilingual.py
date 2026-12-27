"""T041. Compile an offline bilingual page from registered local inputs."""
from pathlib import Path
import csv,hashlib,json,shapefile
def load(table):
    with open('control/'+table+'.csv',encoding='utf8') as f:return list(csv.DictReader(f))
def verified(row):
    p=Path(row['path'])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256']
    return p
ev=load('evidence')
s=verified(next(r for r in ev if r['evidence_id']=='EV-0083')).read_text(encoding='utf8')
zipfile=verified(next(r for r in load('datasets') if r['dataset_id']=='DS-20261227-002'))
reader=shapefile.Reader(zipfile.as_posix()+'/VILLAGE_NLSC_1151126.shp')
names={r.VILLCODE:r.VILLENG.strip().removesuffix(' Vil.') for r in reader.iterRecords()}
places=json.JSONDecoder().raw_decode(s.split('const d=',1)[1])[0]['places']
en=[names[v] for v,*_ in places]
assert len(en)==89 and all(en)
def edit(old,new):
    global s
    assert old in s,old
    s=s.replace(old,new)
edit('<button id=help>', '<div id=language role=group aria-label="Language / 語言"><button lang=zh-Hant>繁中</button><button lang=en>English</button></div><button id=help>')
edit('</style>',"""#language{display:flex;flex:none;border:1px solid var(--line);border-radius:4px}#language button{font-size:13px;padding:5px 9px}#language button[aria-pressed=true]{background:var(--active);color:#090b0c}
:lang(en) #village{max-width:195px}
html[lang=en] #legend{gap:6px 12px}
html[lang=en] .tools{max-width:100%}
@media(max-width:1100px){html[lang=en] nav{gap:12px;margin-left:0}html[lang=en] nav button{font-size:14px}html[lang=en] .brand{font-size:16px}html[lang=en] header{gap:7px}}
@media(max-width:930px){header{flex-wrap:wrap;padding-top:7px}nav{order:5;width:100%;margin:0;justify-content:space-between}nav button{padding:6px 0}.brand{margin-right:auto}}
@media(max-width:790px){#language button{font-size:12px;padding:4px 6px}html[lang=en] #village{max-width:128px}html[lang=en] .tools button{padding:5px 4px}html[lang=en] .tools{max-width:96%}html[lang=en] #legend{font-size:11px;gap:4px 8px}html[lang=en] nav button{font-size:13px}html[lang=en] #drawer{font-size:11px}html[lang=en] #help{font-size:11px}}
@media(max-width:480px){header .brand{font-size:0!important;gap:0}header .brand svg{width:26px}html[lang=en] #village{max-width:110px}html[lang=en] .tools button{font-size:11px}html[lang=en] #clock button{padding:5px 8px}}
@media(max-width:365px){html[lang=en] #village{max-width:82px}html[lang=en] nav button{font-size:12px}html[lang=en] .tools button{padding:5px 2px}}
</style>""")
edit("const district=v=>v.startsWith('63000030')?'大安區':'萬華區'","function district(v){return v.startsWith('63000030')?(en?'Da’an':'大安區'):(en?'Wanhua':'萬華區')}")
edit("const [v,n]=d.places[selected],rs=lookup[selected]","""const [v,n]=d.places[selected],rs=lookup[selected]
 if(en){
  $('#hint').innerHTML='<b>'+district(v)+' · '+englishVillages[selected]+'</b>'+(tab?'<br>Chart covers both districts':rs.map(r=>'<br>Ages '+(r.group==='adult'?'18–64':'65+')+' · '+num(r.weight)+' people · '+(isFinite(+r.nearest_min)?(+r.nearest_min).toFixed(1)+' min to clinic':'No route')).join(''))
  return
 }""")
edit("m.ids.length+' 間診所 · 點擊放大'","m.ids.length+(en?' clinics · Zoom in':' 間診所 · 點擊放大')")
edit("label(n,a,b)","label(en?(x<0?'Wanhua':'Da’an'):n,a,b)")
edit("c.fillRect(a-38,b-14,76,28)","c.fillRect(a-(en?56:38),b-14,en?112:76,28)")
edit("Math.max(42,Math.min(W-42,u))","Math.max(58,Math.min(W-58,u))")
edit("c.fillText(name,a,b)","c.fillText(en?englishVillages[i]:name,a,b,105)")
edit(' update()\n}', ' if(en)englishPanel(r,den,delta)\n update()\n}')
js=Path('tools/language.js').read_text(encoding='utf8').replace('/*VILLAGES*/',json.dumps(en))
edit('const scenes=', 'let en=false\nconst scenes=')
edit('\npanel()\n\n</script>', '\n'+js.replace('let en=false','')+'\n</script>')
out=Path('portfolio/Bilingual.html')
assert out.as_posix() not in [r['path'] for r in ev]
out.write_text(s,encoding='utf8')
