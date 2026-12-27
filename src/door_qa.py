import csv,json,sys,collections,math
from pathlib import Path
import numpy as np,pyproj,shapefile,shapely
from shapely.geometry import Point,shape
d,base,doors,z=sys.argv[1:]
xy=collections.defaultdict(list)
for a in csv.DictReader(open(doors)):
    xy[a['id']].append((float(a['x']),float(a['y'])))
tr=pyproj.Transformer.from_crs(3824,3826,always_xy=True)
areas=collections.defaultdict(list)
for rec in shapefile.Reader(z+'/VILLAGE_NLSC_1151126.shp').iterShapeRecords():
    if rec.record[1]=='臺北市':areas[rec.record[2]].append(shape(rec.shape.__geo_interface__))
areas={k:shapely.transform(shapely.union_all(v),tr.transform,interleaved=False) for k,v in areas.items()}
delta=[]
checks=[]
out=[]
for a in csv.DictReader(open(base,encoding='utf8')):
    if a['status'] not in ('pass','unmatched','ambiguous','bad_coord','wrong_district','duplicate_id'):continue
    src=a['status']
    p=None
    matches=xy[a['id']]
    if src=='pass':
        p=tr.transform(float(a['lon']),float(a['lat']))
        src='S003'
        if len(matches)==1:
            delta.append(math.dist(p,matches[0]))
            checks.append([a['id'],a['scope'],delta[-1]])
    elif src=='unmatched' and len(matches)==1:
        if areas[a['district']].covers(Point(*matches[0])):
            p=matches[0]
            src='S006'
        else:src='wrong_district'
    out.append([a['id'],a['scope'],a['district'],src,*(p or ['',''])])
with (Path(d)/'facilities.csv').open('w',encoding='utf8',newline='') as f:
    w=csv.writer(f)
    w.writerow(['id','scope','district','source_or_failure','x3826','y3826'])
    w.writerows(out)
qa={k:dict(collections.Counter(a[3] for a in out if a[1]==k)) for k in ['pilot','other_taipei']}
qa.update(overlap=len(delta),offset_m_median_p90_max=np.percentile(delta,[50,90,100]).tolist(),unresolved_pilot=[a[0] for a in out if a[1]=='pilot' and a[4]==''])
print(qa)
with (Path(d)/'offsets.csv').open('w',newline='') as f:
    w=csv.writer(f)
    w.writerow(['clinic','scope','offset_m'])
    w.writerows(sorted(checks,key=lambda x:-x[2]))
(Path(d)/'qa.json').write_text(json.dumps(qa,indent=2))
