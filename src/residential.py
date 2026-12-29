"""v3 E0-R. Add building coordinates to the v2 residential allocation (DS-20261227-035).

Rows, network nodes and population units are copied, never recomputed. The point is rebuilt from the same
raw OSM ways and accepted only if clipped area and distance to the recorded node agree with v2.
"""
import json,math,sys
from pathlib import Path
import pyproj,shapely
from network import blocks,deltas,fields
from sets import save
from travel import read

def outlines(raw,wanted):
    """Closed way polygons in EPSG:3826. Nodes come before ways in the snapshot, so two passes are used."""
    refs={}
    for _,g in blocks(raw):
        for k,b in fields(g):
            if k!=3:continue
            t=dict(fields(b))
            if t[1] in wanted:refs[t[1]]=deltas(t[8]).tolist()
    need={n for r in refs.values() for n in r};at={};project=pyproj.Transformer.from_crs(4326,3826,always_xy=True)
    for _,g in blocks(raw):
        for k,b in fields(g):
            if k!=2:continue
            t=dict(fields(b));ids=deltas(t[1]).tolist()
            hit=[i for i,n in enumerate(ids) if n in need]
            if not hit:continue
            x,y=project.transform((deltas(t[9])*1e-7)[hit],(deltas(t[8])*1e-7)[hit])
            at.update(zip([ids[i] for i in hit],zip(x.tolist(),y.tolist())))
    return {w:shapely.Polygon([at[n] for n in r]) for w,r in refs.items()}

def locate(rows,polygons,villages,nodes,tolerance=1e-6):
    out=[];worst=[0.,0.]
    for r in rows:
        part=polygons[int(r['way'])].intersection(villages[r['village']]);p=part.representative_point()
        gap=[abs(part.area-float(r['area_m2'])),abs(math.dist((p.x,p.y),nodes[r['node']])-float(r['distance_m']))]
        if max(gap)>tolerance:raise ValueError(f'does not match v2: {r["village"]} way {r["way"]} {gap}')
        worst=[max(a,b) for a,b in zip(worst,gap)];out.append([*r.values(),p.x,p.y])
    return out,worst

def main(folder,raw,villages,nodes,proxy):
    d=Path(folder);rows=read(proxy);assert all(r['way']!='0' and r['node'] for r in rows)
    shapes={x['village']:shapely.from_wkt(x['wkt_3826']) for x in read(villages)}
    xy={x['node']:(float(x['x3826']),float(x['y3826'])) for x in read(nodes)}
    out,worst=locate(rows,outlines(raw,{int(r['way']) for r in rows}),shapes,xy)
    save(d/'residential.csv',[*rows[0],'x','y'],out)
    (d/'qa.json').write_text(json.dumps(dict(rows=len(out),villages=len({r['village'] for r in rows}),largest_area_gap_m2=worst[0],largest_distance_gap_m=worst[1]),indent=2))

if __name__=='__main__':main(*sys.argv[1:])
