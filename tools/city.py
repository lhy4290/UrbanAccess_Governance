"""T035. Render local presentation geometry from the locked OSM snapshot."""
import sys,json,csv,hashlib,tempfile
from pathlib import Path
import shapely as sh
import pyproj
sys.path.insert(0,str(Path('src').resolve()))
from network import blocks,fields,packed,deltas

def rows(n,f):
    with open(f'results/runs/RUN-20261227-{n:03}/{f}.csv',encoding='utf8') as h:
        return list(csv.DictReader(h))
def xy(x,y):return [round(float(x)-303000),round(2769100-float(y))]
def ring(p):return [xy(x,y) for x,y in p.exterior.coords[:-1]]
pop=rows(1,'population')
polys=[sh.from_wkt(x['wkt_3826']) for x in pop]
tree=sh.STRtree(polys)
def geometry():
    with open('control/datasets.csv',encoding='utf8') as f:
        raw=next(r for r in csv.DictReader(f) if r['dataset_id']=='DS-20261227-005')
    with open(raw['path'],'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==raw['sha256']
    transform=pyproj.Transformer.from_crs(4326,3826,always_xy=True)
    coords={}
    buildings=[]
    for keys,g in blocks(raw['path']):
        for k,b in fields(g):
            if k==2:
                t=dict(fields(b))
                lat,lon=deltas(t[8])*1e-7,deltas(t[9])*1e-7
                m=(lat>24.98)&(lat<25.085)&(lon>121.46)&(lon<121.59)
                x,y=transform.transform(lon[m],lat[m])
                coords.update(zip(deltas(t[1])[m].tolist(),zip(x.tolist(),y.tolist())))
            if k!=3:continue
            t=dict(fields(b))
            if 2 not in t:continue
            tags={keys[i]:keys[j] for i,j in zip(packed(t[2]),packed(t[3]))}
            if tags.get(b'building',b'no')==b'no':continue
            ids=deltas(t[8]).tolist()
            if len(ids)<4 or ids[0]!=ids[-1] or any(i not in coords for i in ids):continue
            p=sh.Polygon([coords[i] for i in ids])
            if not p.is_valid or p.area<45:continue
            c=p.representative_point()
            hits=tree.query(c,predicate='within')
            if len(hits):
                buildings.append([int(hits[0]),*xy(c.x,c.y),t[1]%17,ring(p.simplify(2))])
    nodes={r['node']:xy(r['x3826'],r['y3826']) for r in rows(5,'nodes')}
    streets=[[] for _ in range(2)]
    for r in rows(5,'edges'):
        a,b=nodes[r['u']],nodes[r['v']]
        if abs(a[0])<4350 and abs(a[1])<2500:
            streets[int(r['highway'] in ('primary','secondary','tertiary','trunk'))].append(a+b)
    return dict(buildings=buildings,streets=streets,land=[[ring(p) for p in sh.get_parts(g.simplify(4))] for g in polys])
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        data=geometry()
        print(len(data['buildings']),flush=True)
        stage=Path(tmp)/'geometry.json'
        stage.write_text(json.dumps(data,separators=(',',':')))
        print(stage,flush=True)
        if len(sys.argv)>1:
            Path(sys.argv[1]).write_bytes(stage.read_bytes())
