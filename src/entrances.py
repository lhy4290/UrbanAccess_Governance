import csv,json,sys,math,collections,shapely
from pathlib import Path
d,base,doors,pop,nhi,offset=sys.argv[1:]
d=Path(d)
cfg=json.loads(Path('configs/CR005.json').read_text('utf8'))
p=collections.defaultdict(list)
for k,x,y in list(csv.reader(open(doors)))[1:]:p[k].append((float(x),float(y)))
district=shapely.union_all([shapely.from_wkt(a['wkt_3826']) for a in csv.DictReader(open(pop)) if a['village'].startswith('63000030')])
keys={x[0] for x in csv.reader(open(nhi,encoding='utf-8-sig')) if x}
rows=list(csv.DictReader(open(base,encoding='utf8')))
reviews={}
for a in rows:
    k=a['id']
    if k not in cfg['review']:continue
    assert k in keys and a['scope']=='pilot'
    r=cfg['review'][k]
    reviews[k]=dict(r,old=[a['x3826'],a['y3826']],hits=len(p[k]))
    if r['door'] and len(p[k])==1 and district.covers(shapely.Point(*p[k][0])):
        x,y=p[k][0]
        a.update(source_or_failure='S006+'+r['source'],x3826=x,y3826=y)
        reviews[k]['selected']=[x,y]
    else:a.update(source_or_failure='unresolved',x3826='',y3826='')
assert len(reviews)==7
pilot=[a for a in rows if a['scope']=='pilot']
assert len(pilot)==len({a['id'] for a in pilot})==95
ok=sum(bool(a['x3826']) for a in pilot)
with (d/'reviewed.csv').open('w',encoding='utf8',newline='') as f:
    w=csv.DictWriter(f,rows[0].keys())
    w.writeheader()
    w.writerows(rows)
qa=dict(denominator=95,matched=ok,ratio=ok/95,missing=[a['id'] for a in pilot if not a['x3826']],review=reviews,source_dates='mixed, address proxies only',outside_disagreements=[a for a in csv.DictReader(open(offset)) if a['scope']!='pilot' and float(a['offset_m'])>100])
(d/'qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2),encoding='utf8')
print(ok,qa['missing'],p)
