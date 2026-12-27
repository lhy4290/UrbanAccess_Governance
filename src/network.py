"""Read sorted dense-node Geofabrik PBF, retaining local pedestrian edge candidates."""
import sys,zlib,json,csv,collections,math
from pathlib import Path
import numpy as np,shapely,pyproj
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree

def var(b,i):
    n=0
    shift=0
    while True:
        x=b[i]
        i+=1
        n|=(x&127)<<shift
        if x<128:return n,i
        shift+=7
        assert shift<70

def fields(b):
    i=0
    while i<len(b):
        k,i=var(b,i)
        t=k&7
        n,i=var(b,i)
        if t==0:yield k>>3,n
        else:
            assert t==2 and i+n<=len(b)
            yield k>>3,b[i:i+n]
            i+=n

def packed(b):
    i=0
    while i<len(b):
        v,i=var(b,i)
        yield v

def deltas(b):
    a=np.fromiter(packed(b),dtype=np.int64)
    return np.cumsum((a>>1)^-(a&1))

def blocks(path):
    with open(path,'rb') as f:
        while size:=f.read(4):
            h=dict(fields(f.read(int.from_bytes(size,'big'))))
            blob=dict(fields(f.read(h[3])))
            data=zlib.decompress(blob[3])
            assert len(data)==blob[2]
            if h[1]==b'OSMHeader':continue
            fs=list(fields(data))
            meta=dict(fs)
            assert meta.get(17,100)==100 and not meta.get(19,0) and not meta.get(20,0)
            strings=[v for k,v in fields(meta[1])]
            for k,g in fs:
                if k==2:yield strings,g

def main(d,path,pop):
    d=Path(d)
    villages=list(csv.DictReader(open(pop)))
    area=shapely.union_all([shapely.from_wkt(v['wkt_3826']) for v in villages]).buffer(3000)
    tr=pyproj.Transformer.from_crs(4326,3826,always_xy=True)
    nodes={}
    edges=[]
    counts=collections.Counter()
    allowed=set(b'footway service residential tertiary secondary path steps unclassified primary corridor pedestrian track secondary_link tertiary_link primary_link living_street platform elevator'.split())
    for keys,g in blocks(path):
        check=b'highway' in keys
        for kind,b in fields(g):
            if kind==2:
                t=dict(fields(b))
                lat=deltas(t[8])*1e-7
                lon=deltas(t[9])*1e-7
                counts['nodes']+=len(lat)
                mask=(lat>24.90)&(lat<25.18)&(lon>121.35)&(lon<121.75)
                if not mask.any():continue
                ids=deltas(t[1])[mask]
                x,y=tr.transform(lon[mask],lat[mask])
                inside=shapely.contains_xy(area,x,y)
                nodes.update(zip(ids[inside].tolist(),zip(x[inside].tolist(),y[inside].tolist())))
            elif kind==3:
                counts['ways']+=1
                if not check:continue
                t=dict(fields(b))
                if 2 not in t:continue
                ks=[keys[i] for i in packed(t[2])]
                if b'highway' not in ks:continue
                tags=dict(zip(ks,(keys[i] for i in packed(t[3]))))
                foot=tags.get(b'foot',tags.get(b'access',b'yes'))
                if tags[b'highway'] not in allowed and not (tags[b'highway']==b'cycleway' and tags.get(b'foot') in (b'yes',b'designated',b'permissive')):continue
                if tags.get(b'area')==b'yes' or foot not in (b'yes',b'permissive',b'designated',b'official','public'.encode()) or tags.get(b'sidewalk')==b'separate':continue
                a=None
                n=0
                for v in packed(t[8]):
                    n+=(v>>1)^-(v&1)
                    if a in nodes and n in nodes and a!=n:
                        dist=math.dist(nodes[a],nodes[n])
                        if dist>0:edges.append((a,n,dist,t[1],tags[b'highway'].decode(),tags.get(b'bridge',b'').decode(),tags.get(b'oneway:foot',b'').decode()))
                    a=n
            elif kind==4:counts['relations']+=1
            else:raise ValueError(kind)
    idx={v:i for i,v in enumerate(sorted({n for e in edges for n in e[:2]}))}
    with (d/'edges.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f)
        w.writerow(['u','v','m','way','highway','bridge','oneway_foot'])
        w.writerows(edges)
    xy=[nodes[n] for n in idx]
    graph=coo_matrix((np.ones(len(edges)),([idx[e[0]] for e in edges],[idx[e[1]] for e in edges])),shape=(len(idx),len(idx)))
    nc,labels=connected_components(graph,directed=False)
    with (d/'nodes.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['node','x3826','y3826','weak_component'])
        w.writerows((n,*nodes[n],labels[i]) for n,i in idx.items())
    pts=[shapely.from_wkt(v['wkt_3826']).representative_point().coords[0] for v in villages]
    distances,near=cKDTree(xy).query(pts)
    qa=dict(counts=counts,edges=len(edges),nodes=len(idx),weak_components=nc,largest=int(np.bincount(labels).max()),max_snap_m=float(max(distances)),over100=[v['village'] for v,x in zip(villages,distances) if x>100],directions_pending=sum(e[-1] not in ('','no') for e in edges),audit='OSM way-based pedestrian proxy. Node barriers, implicit permissions and turns not modeled. Route audit pending.')
    print(qa)
    (d/'qa.json').write_text(json.dumps(qa,indent=2))
if __name__=='__main__':main(*sys.argv[1:])
