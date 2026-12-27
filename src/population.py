import sys,csv,json,shapefile,shapely,pyproj,zipfile
from pathlib import Path
from shapely.geometry import shape
from shapely.ops import transform
d,p,z=sys.argv[1:]
d=Path(d)
rows=[x for x in csv.reader(open(p,encoding='cp950')) if x]
assert rows[0][24]=='18歲數量' and rows[0][71]=='65歲數量' and len(rows[0])==107
data={}
for x in rows[1:]:
    if x[:2]!=['114','6'] or x[2][:8] not in ['63000030','63000070']:continue
    k=(x[2],x[4])
    assert k not in data
    a=list(map(int,x[6:]))
    assert sum(a)==int(x[5]) and min(a)>=0
    data[k]=a
vs=[v for v,g in data if g=='計' and len(v)==11]
for v in vs:
    assert data[v,'計']==[a+b for a,b in zip(data[v,'男'],data[v,'女'])]
for district in ['63000030','63000070']:
    assert data[district,'計']==list(map(sum,zip(*(data[v,'計'] for v in vs if v.startswith(district)))))
r=shapefile.Reader(z+'/VILLAGE_NLSC_1151126.shp')
project=pyproj.Transformer.from_crs(3824,3826,always_xy=True).transform
bounds={}
for rec in r.iterShapeRecords():
    v=rec.record['VILLCODE']
    if v[:8] in ['63000030','63000070']:
        assert v not in bounds
        bounds[v]=transform(project,shape(rec.shape.__geo_interface__))
out=[]
for v in sorted(vs):
    a=data[v,'計']
    b=bounds.get(v)
    out.append([v,sum(a[18:65]),sum(a[65:]),b.wkt if b else ''])
with (d/'population.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['village','p18_64','p65plus','wkt_3826'])
    w.writerows(out)
qa=dict(month='2025-06',district_age_and_sex_balance=True,villages=len(vs),boundaries=len(bounds),missing=sorted(set(vs)-bounds.keys()),extra=sorted(bounds.keys()-set(vs)),invalid=[k for k,b in bounds.items() if not b.is_valid],p18_64=sum(x[1] for x in out),p65plus=sum(x[2] for x in out),matched=sum(x[1]+x[2] for x in out if x[3]),fields=[rows[0],[x[0] for x in r.fields]])
(d/'qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2),encoding='utf8')
del qa['fields']
print(qa)
