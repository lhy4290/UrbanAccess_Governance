"""E0 route spot checks. No location optimization."""
import sys,csv,json,math,collections
from pathlib import Path
import networkx as nx
import numpy as np
from scipy.sparse.csgraph import dijkstra
d,nodes,edges,dem,fac=sys.argv[1:]
d=Path(d)
def read(p):return csv.DictReader(open(p,encoding='utf8'))
xy={x['node']:(float(x['x3826']),float(x['y3826'])) for x in read(nodes)}
g=nx.Graph()
for e in read(edges):
    assert e['oneway_foot'] in ('','no')
    u,v=e['u'],e['v']
    g.add_edge(u,v,m=float(e['m']),bridge=e['bridge'] not in ('','no'),way=e['way'],kind=e['highway'])
idx={k:i for i,k in enumerate(g)}
mat=nx.to_scipy_sparse_array(g,weight='m',format='csr')
orig=list(read(dem))
sites=[x for x in read(fac) if x['scope']=='pilot' and x['status']=='included']
def point(x):return float(x['x']),float(x['y'])
rows=[]
paths={}
for district in ['63000030','63000070']:
    options=sorted([x for x in orig if x['node'] and x['village'].startswith(district)],key=lambda x:float(x['x']))
    for j,i in enumerate(np.linspace(0,len(options)-1,10,dtype=int)):
        a=options[i]
        b=sorted(sites,key=lambda x:math.dist(point(a),point(x)))[[0,4,10,25,-1][j%5]]
        u,v=a['node'],b['node']
        length=dijkstra(mat,indices=idx[u])[idx[v]]
        row=dict(origin=a['village'],destination=b['id'],from_m=float(a['distance_m']),to_m=float(b['distance_m']),straight=math.dist(point(a),point(b)))
        for x in [a,b]:assert abs(math.dist(xy[x['node']],point(x))-float(x['distance_m']))<1e-6 and float(x['distance_m'])<=100
        if not np.isfinite(length):
            assert not nx.has_path(g,u,v)
            row.update(status='disconnected')
        else:
            path=nx.shortest_path(g,u,v,weight='m')
            seg=[g[s][t] for s,t in zip(path,path[1:])]
            m=sum(math.dist(xy[s],xy[t]) for s,t in zip(path,path[1:]))
            assert abs(m-length)<1e-6
            total=m+row['from_m']+row['to_m']
            assert total+1e-6>=row['straight']
            row.update(status='connected',network=m,total=total,min48=total/80,min30=total/50,bridge_edges=sum(e['bridge'] for e in seg),steps=sum(e['kind']=='steps' for e in seg))
            paths[a['village']]=dict(nodes=path,ways=[e['way'] for e in seg])
        rows.append(row)
components=list(nx.connected_components(g))
s,t=[next(iter(c)) for c in components[:2]]
assert not nx.has_path(g,s,t) and not np.isfinite(dijkstra(mat,indices=idx[s])[idx[t]])
assert [o['village'] for o in orig if not o['node']]==['63000070019']
assert 1200/80==15 and 750/50==15
with (d/'routes.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,['origin','destination','from_m','to_m','straight','status','network','total','min48','min30','bridge_edges','steps'])
    w.writeheader()
    w.writerows(rows)
(d/'paths.json').write_text(json.dumps(paths))
qa=dict(pairs=len(rows),connected=len(paths),bridge_pairs=sum(bool(r.get('bridge_edges')) for r in rows),disconnected_control=[s,t],unsnapped='63000070019',method='NetworkX path and coordinate sum vs scipy Dijkstra. Internal consistency only.')
(d/'qa.json').write_text(json.dumps(qa,indent=2))
print(qa)
