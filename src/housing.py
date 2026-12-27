"""E0 preparation for E3. Public OSM footprints, no household observations."""
import sys,csv,json,collections,math
from pathlib import Path
import numpy as np,shapely,pyproj
from scipy.spatial import cKDTree
from network import blocks,fields,deltas,packed
from travel import read

def apportion(area,total):
    quotas=np.array(area,dtype=float)*total/math.fsum(area)
    units=np.floor(quotas).astype(np.int64)
    rest=total-int(units.sum())
    assert 0<=rest<=len(units)
    units[np.argsort(units-quotas,kind='stable')[:rest]]+=1
    assert units.sum()==total
    return units

def main(folder,raw,pop,nodes,dem):
    d=Path(folder)
    cfg=json.loads((d/'config.json').read_text(encoding='utf8'))
    scale=cfg['proxy']['scale']
    tags={x.encode() for x in cfg['proxy']['tags']}
    villages=read(pop)
    shapes=[shapely.from_wkt(x['wkt_3826']) for x in villages]
    tree=shapely.STRtree(shapes)
    project=pyproj.Transformer.from_crs(4326,3826,always_xy=True)
    coords={}
    pieces=collections.defaultdict(list)
    counts=collections.Counter()
    for keys,g in blocks(raw):
        for k,b in fields(g):
            if k==2:
                t=dict(fields(b))
                lat=deltas(t[8])*1e-7
                lon=deltas(t[9])*1e-7
                mask=(lat>24.90)&(lat<25.18)&(lon>121.35)&(lon<121.75)
                if not mask.any():continue
                ids=deltas(t[1])[mask]
                x,y=project.transform(lon[mask],lat[mask])
                coords.update(zip(ids.tolist(),zip(x.tolist(),y.tolist())))
            elif k==3:
                t=dict(fields(b))
                if 2 not in t:continue
                attr={keys[i]:keys[j] for i,j in zip(packed(t[2]),packed(t[3]))}
                if attr.get(b'building') not in tags:continue
                ids=deltas(t[8]).tolist()
                if not ids or not all(i in coords for i in ids):continue
                if len(ids)<4 or ids[0]!=ids[-1]:
                    counts['open_in_bbox']+=1
                    continue
                poly=shapely.Polygon([coords[i] for i in ids])
                if not poly.is_valid:
                    counts['invalid_in_bbox']+=1
                    continue
                for i in tree.query(poly,predicate='intersects'):
                    clip=poly.intersection(shapes[i])
                    if clip.area<=0:continue
                    pt=clip.representative_point()
                    assert shapes[i].covers(pt)
                    pieces[villages[i]['village']].append((t[1],clip.area,pt.x,pt.y))
                    counts[attr[b'building'].decode()]+=1
    n=read(nodes)
    xy=np.array([(float(a['x3826']),float(a['y3826'])) for a in n])
    kd=cKDTree(xy)
    fallback=[]
    rows=[]
    for a in read(dem):
        v=a['village']
        parts=sorted(pieces[v])
        if not parts:
            fallback.append(v)
            parts=[(0,1.,float(a['x']),float(a['y']))]
        areas=[x[1] for x in parts]
        adult,older=[apportion(areas,int(a[g])*scale) for g in ('adult','older')]
        for (way,area,x,y),u,o in zip(parts,adult,older):
            r,_=kd.query((x,y))
            node=''
            if r<=cfg['snap_max_m']:
                i=min(kd.query_ball_point((x,y),r+1e-7),key=lambda j:(math.dist(xy[j],(x,y)),int(n[j]['node'])))
                node=n[i]['node']
            rows.append([v,way,area if way else '',node,r,int(u),int(o)])
    with (d/'proxy.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow('village way area_m2 node distance_m adult_units older_units'.split())
        w.writerows(rows)
    qa=dict(counts=counts,fallback=fallback,rows=len(rows),unsnapped=sum(not x[3] for x in rows),scale=scale,totals=[sum(x[i] for x in rows)/scale for i in (-2,-1)])
    print(qa)
    (d/'qa.json').write_text(json.dumps(qa,indent=2))
if __name__=='__main__':main(*sys.argv[1:])
