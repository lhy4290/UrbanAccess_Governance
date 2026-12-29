"""T070. Desk-audit facts for the 20 v2 OD pairs and printable walk forms.

Run from the repository root: python -X utf8 tools/v3_routes.py [OUTPUT_FOLDER]   (default docs/T070, about 30 s)
Reads registered v2 paths and the raw OSM snapshot. Registers nothing, and computes no coverage, plan or v3 scenario.
"""
import csv,html,json,math,sys
from collections import defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from network import blocks,fields,packed,deltas
RUN='results/runs/RUN-20261227-{:03}/'
PBF='data/raw/S005/DS-20261227-005/source.osm.pbf'

def read(path,enc='utf-8-sig'):
    with open(ROOT/path,encoding=enc,newline='') as f:return list(csv.DictReader(f))

def osm_tags(ways,nodes):
    """Tags of the requested ways and nodes, straight from the raw snapshot."""
    w,n={},{}
    for keys,g in blocks(ROOT/PBF):
        text=lambda k,v:{keys[a].decode():keys[b].decode() for a,b in zip(k,v)}
        for kind,b in fields(g):
            t=dict(fields(b))
            if kind==3 and t[1] in ways and 2 in t:w[t[1]]=text(packed(t[2]),packed(t[3]))
            elif kind==2 and 10 in t:
                ids=deltas(t[1]).tolist()
                if nodes.isdisjoint(ids):continue
                i,cur=0,[]
                for v in packed(t[10]):
                    if v:cur.append(v)
                    else:
                        if cur and ids[i] in nodes:n[ids[i]]=text(cur[::2],cur[1::2])
                        i,cur=i+1,[]
    return w,n

FLAGS={'access':('private','permissive','no'),'tunnel':None,'bridge':('yes',),'layer':('-1',),'covered':None,'trail_visibility':('bad','horrible'),'fixme':None}

def facts(paths,routes,xy,names,clinics,ways,nodes):
    rows=[]
    for i,r in enumerate(routes,1):
        p=paths[r['origin']];kinds=defaultdict(float);flags=defaultdict(float);total=0
        for a,b,k in zip(p['nodes'],p['nodes'][1:],p['ways']):
            t=ways[int(k)];m=math.dist(xy[a],xy[b]);total+=m;kinds[t['highway']]+=m
            for key,allowed in FLAGS.items():
                if key in t and (allowed is None or t[key] in allowed):flags[f'{key}={t[key]}']+=m
        assert abs(total-float(r['network']))<1e-6
        tag=[nodes.get(int(n),{}) for n in p['nodes']]
        rows.append(dict(no=i,origin=r['origin'],village=names[r['origin']],clinic=r['destination'],clinic_name=clinics[r['destination']][0],
            straight_m=round(float(r['straight']),1),network_m=round(total,1),connector_from_m=round(float(r['from_m']),1),connector_to_m=round(float(r['to_m']),1),
            total_m=round(float(r['total']),1),detour=round(float(r['total'])/float(r['straight']),2),
            margin_to_1200_m=round(float(r['total'])-1200,1),margin_to_750_m=round(float(r['total'])-750,1),
            crossing_nodes=sum(t.get('highway')=='crossing' for t in tag),
            gates='; '.join(t.get('name',t['barrier']) for t in tag if t.get('barrier') not in (None,'kerb')),
            metres_by_type='; '.join(f'{k} {v:.0f}' for k,v in sorted(kinds.items(),key=lambda x:-x[1])),
            flagged_metres='; '.join(f'{k} {v:.0f}' for k,v in flags.items())))
    return rows

# Checkpoint nodes and questions. START and END are the first and last node of the path.
WALKS=[
 dict(id=1,title='大安　龍坡里 → 仁安診所',origin='63000030011',clinic='3501022496',
  why='模型總長 1,207.8 m，剛超過 15 分鐘門檻（1,200 m）。',
  stops=[('START','起點路段鋪面與寬度。這條通道能否自由通行，有沒有門或時段限制？'),
   ('3421627393','穿越新生南路三段：有沒有行人穿越道與號誌？'),
   ('3945589905','沿新生南路三段到 25 巷口：人行道是否連續？'),
   ('3945589915','建國南路高架橋下：能否直接穿越？若不能，要繞到哪裡？'),
   ('631736246','從 62 巷口穿越和平東路二段到瑞安街：有沒有行人穿越道？若沒有，要繞到哪裡？'),
   ('END','診所附近路段。只在外面確認門牌，不入內、不訪問。')]),
 dict(id=2,title='萬華　綠堤里 → 陳國賢診所',origin='63000070017',clinic='3501192368',
  why='模型總長 1,191.7 m，剛低於 15 分鐘門檻（1,200 m）。',
  stops=[('START','起點人行道是否連續、有沒有被占用？'),
   ('7782558471','穿越艋舺大道（鐵路高架旁）：能否一次通過？'),
   ('7723488153','西藏路與西園路二段路口：模型分兩段穿越，實際怎麼走？'),
   ('5713137798','東園街轉 35 巷：轉彎處是否相通？'),
   ('2078697525','東園街 73 巷到民和街：有沒有封閉、施工或占用？'),
   ('END','診所附近路段。只在外面確認門牌，不入內、不訪問。')]),
 dict(id=3,title='大安　黎和里的橋與階梯',origin='63000030048',clinic=None,until='6744094147',
  why='全程 8.3 km 不走完。只查和平東路三段 606 巷的橋與第一段階梯，並確認階梯後方是否有路。',
  stops=[('START','起點路段坡度與人車混行情形。'),
   ('6744094155','橋的起點：行人能否通行？橋面寬度？'),
   ('6744094148','階梯起點：數階數，有沒有扶手？有沒有坡道或替代路？'),
   ('END','階梯終點，**在這裡停止**。只站著看後方小徑是否存在，不要走進去（圖資標示小徑不明顯）。')]),
 dict(id=4,title='萬華　柳鄉里住宅區 → 河濱',start='2490691919',end='9383678745',clinic=None,
  why='柳鄉里的代表點在河面上，離最近步行路 142 m。這條查住宅區實際在哪裡、怎麼越過河堤。',
  stops=[('START','從住宅旁的步道出發。周圍是不是住宅區？'),
   ('2490691917','第一座天橋：上下的方式是階梯、坡道還是電梯？'),
   ('9334133615','沿和平西路三段側走來，人行空間是否連續？越堤天橋：數階數，有沒有坡道或電梯？'),
   ('2692245416','越堤後的落腳處：有沒有門、封閉或維修公告？'),
   ('END','最接近代表點的步行路。面向河面，確認前方是水域或泥灘。**不要離開步道、不要靠近水邊。**')]),
]

def path_length(nodes,xy):return sum(math.dist(xy[a],xy[b]) for a,b in zip(nodes,nodes[1:]))

def svg(walk,xy,edges,ways,extra):
    pts=[xy[n] for n in walk['nodes']]+extra
    pad=70;x0,x1=min(p[0] for p in pts)-pad,max(p[0] for p in pts)+pad;y0,y1=min(p[1] for p in pts)-pad,max(p[1] for p in pts)+pad
    s=min(1000/(x1-x0),640/(y1-y0));W,H=(x1-x0)*s,(y1-y0)*s
    f=lambda p:((p[0]-x0)*s,(y1-p[1])*s);line=lambda q:' '.join('%.1f,%.1f'%f(p) for p in q)
    out=[f'<svg viewBox="0 0 {W:.0f} {H:.0f}" role="img" aria-label="走測 {walk["id"]} 路線圖"><rect width="100%" height="100%" fill="#fff"/>'];best={}
    for e in edges:
        a,b=xy[e['u']],xy[e['v']]
        if not (x0<a[0]<x1 and y0<a[1]<y1) and not (x0<b[0]<x1 and y0<b[1]<y1):continue
        t=ways.get(int(e['way']),{});big=e['highway'] in ('primary','secondary','tertiary')
        out.append(f'<polyline points="{line([a,b])}" stroke="{"#b9bec4" if big else "#dcdfe3"}" stroke-width="{7 if big else 3}" fill="none" stroke-linecap="round"/>')
        c=f(((a[0]+b[0])/2,(a[1]+b[1])/2))
        if t.get('name') and 60<c[0]<W-60 and 15<c[1]<H-15 and float(e['m'])>best.get(t['name'],(0,))[0]:best[t['name']]=(float(e['m']),c,e['way'])
    on={w for w in walk['ways']};used=[];marks=[f(xy[n]) for n,_ in walk['points']]
    out.append(f'<polyline points="{line(xy[n] for n in walk["nodes"])}" stroke="#c2185b" stroke-width="5" fill="none" stroke-linejoin="round"/>')
    for name,(m,c,w) in sorted(best.items(),key=lambda x:(x[1][2] not in on,-x[1][0])):
        half=len(name)*6.5
        if any(abs(c[0]-u[0])<half+u[2] and abs(c[1]-u[1])<17 for u in used) or any(abs(c[0]-u[0])<half+14 and abs(c[1]-u[1])<20 for u in marks):continue
        used.append((*c,half));out.append(f'<text x="{c[0]:.0f}" y="{c[1]+4:.0f}" class="{"on" if w in on else "off"}">{html.escape(name)}</text>')
    for i,c in enumerate(marks,1):
        out.append(f'<circle cx="{c[0]:.0f}" cy="{c[1]:.0f}" r="12" fill="#1b3a57"/><text x="{c[0]:.0f}" y="{c[1]+5:.0f}" class="num">{i}</text>')
    bar=100*s;out.append(f'<path d="M15 {H-15:.0f}h{bar:.0f}" stroke="#222" stroke-width="4"/><text x="{15+bar/2:.0f}" y="{H-22:.0f}" class="off">100 m</text></svg>')
    return ''.join(out)

CSS='''body{font:15px/1.6 "Microsoft JhengHei","PingFang TC",sans-serif;color:#1c2126;max-width:900px;margin:auto;padding:20px}
h1{font-size:24px}h2{font-size:21px;margin:0 0 4px}h3{font-size:16px;margin:14px 0 4px}p{margin:4px 0}
table{border-collapse:collapse;width:100%}td,th{border:1px solid #9aa1a8;padding:5px 7px;vertical-align:top;text-align:left}th{background:#eef1f4}
svg{width:100%;max-height:115mm;border:1px solid #9aa1a8;display:block;margin:6px 0}text{font-size:13px;text-anchor:middle;paint-order:stroke;stroke:#fff;stroke-width:4px}
.on{fill:#8a0f3e;font-weight:700}.off{fill:#4a5259}.num{fill:#fff;stroke:none;font-weight:700}.blank td{height:30px}.w{width:42%}.n{white-space:nowrap}.rec{break-before:page;padding-top:10px}
section{break-before:page;padding-top:10px}@media print{body{padding:0;font-size:12.5px;line-height:1.45}a{color:inherit;text-decoration:none}tr{break-inside:avoid}@page{size:A4;margin:12mm}}'''

def form(walk,xy,edges,ways,clinics,geo):
    e=html.escape;bold=lambda s:e(s).replace('**','<b>',1).replace('**','</b>',1)
    row='';cum={n:path_length(walk['nodes'][:i+1],xy) for i,n in reversed(list(enumerate(walk['nodes'])))}
    for i,(n,q) in enumerate(walk['points'],1):
        lon,lat=geo(*xy[n]);row+=f'<tr><td>{i}</td><td class="n">{cum[n]:.0f} m</td><td><a href="https://www.google.com/maps?q={lat:.6f},{lon:.6f}">{lat:.5f}, {lon:.5f}</a></td><td>{bold(q)}</td><td class="w"></td></tr>'
    c=clinics.get(walk['clinic']);length=path_length(walk['nodes'],xy)
    end=f'<p><b>終點</b>　{e(c[0])}，{e(c[1])}</p>' if c else ''
    fields_=['日期、開始與結束時間','天氣與光線','長度測量方式（工具與型號）','實測長度（m）','實測減模型（m、%）','照片編號','整體判定（相符／部分不符／不通）','最大的不確定性']
    return f'''<section><h2>走測 {walk["id"]}　{e(walk["title"])}</h2><p>{e(walk["why"])}</p>{end}
<p><b>模型路網長度 {length:.0f} m</b>，只算步行路，從檢查點 1 到檢查點 {len(walk["points"])}。5% 以內是 {math.ceil(length*.95)}–{math.floor(length*1.05)} m。{"" if not walk.get("links") else e(walk["links"])}</p>
{svg(walk,xy,edges,ways,[])}
<table><tr><th>點</th><th>累計</th><th>座標（可點開）</th><th>要看什麼</th><th>實際情形</th></tr>{row}</table>
<h3 class="rec">走測 {walk["id"]}　整體紀錄</h3><table class="blank">{"".join(f"<tr><th style='width:34%'>{x}</th><td></td></tr>" for x in fields_)}</table>
<h3>與模型不同的地方</h3><table class="blank"><tr><th>位置（點或路名）</th><th>障礙或繞行原因</th><th>多走幾公尺</th></tr>{"<tr><td></td><td></td><td></td></tr>"*4}</table></section>'''

INTRO='''<h1>T070 走測記錄表</h1><p>UrbanAccess v3.0，由 Iris Liu 本人實地填寫。尚未填寫的表不是證據。</p>
<h3>這次要回答的問題</h3><p>模型畫的路線實際上走不走得通？有哪些障礙？實際路徑比模型長還是短？</p>
<p><b>不判定是否在 15 分鐘內。</b>走測 1、2 離門檻只有約 8 m，手機定位誤差比這大。</p>
<h3>出發前</h3><ul><li>白天、天氣穩定時走，帶手機、筆、水和行動電源。走測 4 避開颱風、大雨和疏散門關閉期間。</li>
<li>走測 3、4 較偏僻，建議有人陪同。</li><li>寫下長度測量工具。測距輪較準。沒有的話，走完後在國土測繪圖資或其他地圖上，沿實際走過的路線量一次。手機軌跡只作輔助。</li></ul>
<h3>現場</h3><ul><li>安全和交通規則優先。模型路線若需違規穿越，請走合法路線，記下多走的距離。</li>
<li>照片只拍路面、階梯、號誌和障礙，不拍人臉、車牌、門戶內部。</li><li>不訪問任何人，不進診所，不記錄別人的行動能力。</li>
<li>從檢查點 1 才開始記錄軌跡，不要從住家開始。</li><li>步行時間只作自己的紀錄，不能代表高齡者速度，也不會用來修改模型速度。</li></ul>
<h3>判定標準（走之前先定好）</h3><table><tr><th>結果</th><th>條件</th></tr>
<tr><td>相符</td><td>全程走得通，實測與模型路網長度相差 5% 以內</td></tr><tr><td>部分不符</td><td>走得通，但相差超過 5%，或需要繞行、違規穿越、經過有時段限制的通道</td></tr><tr><td>不通</td><td>任一段無法通行，且附近沒有替代路</td></tr></table>
<p><b>5% 標準已由 Iris Liu 於 2026-12-29 走測前確認採用（DEC-010）。</b>差距 =（實測長度 − 模型路網長度）÷ 模型路網長度。看到結果後不再修改標準。</p>'''

def main(out):
    import networkx as nx,pyproj
    out=Path(out);out.mkdir(parents=True,exist_ok=True)
    paths=json.loads((ROOT/RUN.format(11)/'paths.json').read_text('utf8'));routes=read(RUN.format(11)+'routes.csv')
    xy={r['node']:(float(r['x3826']),float(r['y3826'])) for r in read(RUN.format(5)+'nodes.csv')};edges=read(RUN.format(5)+'edges.csv')
    names={}
    with open(ROOT/'data/raw/S001/DS-20261227-001/source.csv',encoding='cp950',newline='') as f:
        for x in csv.reader(f):
            if len(x)>5 and len(x[2])==11:names[x[2]]=x[3]
    ids={r['destination'] for r in routes}
    clinics={r['醫事機構代碼']:(r['醫事機構名稱'],r['地址']) for r in read('data/raw/S004/DS-20261227-004/source.csv') if r['醫事機構代碼'] in ids}
    g=nx.Graph()
    for e in edges:
        m=float(e['m'])
        if not g.has_edge(e['u'],e['v']) or m<g[e['u']][e['v']]['m']:g.add_edge(e['u'],e['v'],m=m,way=e['way'])
    link={r['origin']:r for r in routes}
    for w in WALKS:
        if 'origin' in w:
            n=paths[w['origin']]['nodes'];w['nodes']=n[:n.index(w['until'])+1] if 'until' in w else n
            if w['clinic']:w['links']='兩端直線連接段另計 %.0f m 與 %.0f m，可能穿過建物，不必走。'%(float(link[w['origin']]['from_m']),float(link[w['origin']]['to_m']))
        else:w['nodes']=nx.shortest_path(g,w['start'],w['end'],weight='m')
        w['points']=[({'START':w['nodes'][0],'END':w['nodes'][-1]}.get(n,n),q) for n,q in w['stops']]
        order=[w['nodes'].index(n) for n,_ in w['points']];assert order==sorted(order)
        w['ways']=[g[a][b]['way'] for a,b in zip(w['nodes'],w['nodes'][1:])]
    boxes=[]
    for w in WALKS:
        p=[xy[n] for n in w['nodes']];boxes.append((min(a for a,b in p)-80,max(a for a,b in p)+80,min(b for a,b in p)-80,max(b for a,b in p)+80))
    need={int(k) for p in paths.values() for k in p['ways']}|{int(e['way']) for e in edges if any(a<xy[e['u']][0]<b and c<xy[e['u']][1]<d for a,b,c,d in boxes)}
    ways,nodes=osm_tags(need,{int(n) for p in paths.values() for n in p['nodes']})
    rows=facts(paths,routes,xy,names,clinics,ways,nodes)
    with open(out/'route_facts.csv','w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,rows[0]);w.writeheader();w.writerows(rows)
    geo=pyproj.Transformer.from_crs(3826,4326,always_xy=True).transform
    body=INTRO+''.join(form(w,xy,edges,ways,clinics,geo) for w in WALKS)+'<p>路線與底圖資料 © OpenStreetMap contributors（ODbL）。診所名稱與地址來自衛生福利部中央健康保險署開放資料。</p>'
    (out/'walk_forms.html').write_text(f'<!doctype html><html lang="zh-Hant"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>T070 走測記錄表</title><style>{CSS}</style><body>{body}</body></html>','utf8',newline='\n')
    print(len(rows),'routes',[round(path_length(w['nodes'],xy)) for w in WALKS])

if __name__=='__main__':main(*(sys.argv[1:] or [ROOT/'docs/T070']))
