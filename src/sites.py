import sys,csv,json,math,collections
from pathlib import Path
import shapely,numpy as np
from scipy.spatial import cKDTree
d,pop,clinics,nodes=sys.argv[1:]
d=Path(d)
cfg=json.loads((d/'config.json').read_text('utf8'))
def load(p):
    return list(csv.DictReader(open(p,encoding='utf8')))
def save(name,header,rows):
    with (d/name).open('w',newline='',encoding='utf8') as f:
        w=csv.writer(f)
        w.writerow(header.split())
        w.writerows(rows)
N=load(nodes)
xy=np.array([(float(a['x3826']),float(a['y3826'])) for a in N])
tree=cKDTree(xy)
def snap(x,y):
    r,i=tree.query([x,y])
    if r>cfg['snap_max_m']:return '',r
    i=min(tree.query_ball_point([x,y],r+1e-7),key=lambda j:(math.dist(xy[j],(x,y)),int(N[j]['node'])))
    return N[i]['node'],r
V=load(pop)
polys=[shapely.from_wkt(v['wkt_3826']) for v in V]
area=shapely.union_all(polys)
buf=area.buffer(cfg['buffer_m'])
shapely.prepare(area)
dem=[]
for v,b in zip(V,polys):
    x,y=b.representative_point().coords[0]
    assert b.covers(shapely.Point(x,y))
    dem.append([v['village'],v['p18_64'],v['p65plus'],x,y,*snap(x,y)])
save('demand.csv','village adult older x y node distance_m',dem)
fac=[]
for a in load(clinics):
    k=a['id']
    if not a['x3826']:
        fac.append([k,a['scope'],'no_coord','','','',''])
        continue
    x,y=float(a['x3826']),float(a['y3826'])
    if not buf.covers(shapely.Point(x,y)):
        fac.append([k,a['scope'],'outside_buffer',x,y,'',''])
        continue
    node,r=snap(x,y)
    fac.append([k,a['scope'],'included' if node else 'unreachable',x,y,node,r])
save('existing.csv','id scope status x y node distance_m',fac)
taken={a[-2] for a in fac if a[-2]}
step=cfg['grid_m']
l,b,r,t=area.bounds
within={a['node'] for a,k in zip(N,shapely.contains_xy(area,xy[:,0],xy[:,1])) if k}
seen=set()
grid=[]
for i in range(math.floor(l/step),math.ceil(r/step)):
    for j in range(math.floor(b/step),math.ceil(t/step)):
        x,y=(i+.5)*step,(j+.5)*step
        if not shapely.contains_xy(area,x,y):continue
        node,length=snap(x,y)
        why='too_far' if not node else 'outside' if node not in within else 'existing' if node in taken else 'duplicate' if node in seen else 'eligible'
        if why=='eligible':seen.add(node)
        grid.append([i,j,x,y,node,length,why])
save('grid.csv','i j x y node distance_m status',grid)
sites=sorted([(a['node'],a['x3826'],a['y3826'],1) for a in N if a['node'] in seen],key=lambda a:int(a[0]))
assert not seen.intersection(taken) and len(sites)>=cfg['primary_k']
save('candidates.csv','id x y cost',sites)
qa=dict(demand=len(dem),unreachable=[a[0] for a in dem if not a[-2]],population=[sum(int(a[i]) for a in dem) for i in (1,2)],grid=collections.Counter(a[-1] for a in grid),facilities={s:collections.Counter(a[2] for a in fac if a[1]==s) for s in ['pilot','other_taipei']},cross_border='Taipei coordinates only. Missing New Taipei locations. Outside pilot S003 offsets 3501174593 and 3401171107 uncertain, retained as registered.')
(d/'qa.json').write_text(json.dumps(qa,indent=2))
print(qa)
