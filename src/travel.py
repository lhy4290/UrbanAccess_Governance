"""P2. Distances in EPSG:3826 metres. Infinite times keep unreachable pairs."""
import csv,json,sys,math
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

def read(p):
    with open(p,encoding='utf8') as f:return list(csv.DictReader(f))

def network(nodes,edges,orig,sites):
    idx={x['node']:i for i,x in enumerate(read(nodes))}
    pairs={}
    for e in read(edges):
        assert e['oneway_foot'] in ('','no')
        i,j=idx[e['u']],idx[e['v']]
        pairs[i,j]=pairs[j,i]=min(float(e['m']),pairs.get((i,j),math.inf))
    u,v=zip(*pairs)
    graph=csr_matrix((list(pairs.values()),(u,v)),shape=(len(idx),)*2)
    target=np.array([idx.get(x['node'],-1) for x in sites])
    end=np.array([float(x['distance_m']) for x in sites])
    dist=np.full((len(orig),len(sites)),np.inf)
    for i,a in enumerate(orig):
        if a['node']:
            dist[i]=dijkstra(graph,indices=idx[a['node']])[target]+float(a['distance_m'])+end
    dist[:,target<0]=np.inf
    return dist

def main(folder,model,demand,fac,candidates,*extra):
    d=Path(folder)
    cfg=json.loads((d/'config.json').read_text(encoding='utf8'))
    orig=read(demand)
    sites=[dict(x,kind='existing') for x in read(fac) if x['status'] in ('included','unreachable')]
    sites.extend(dict(x,kind='candidate',node=x['id'],distance_m='0') for x in read(candidates))
    assert len(set((x['kind'],x['id']) for x in sites))==len(sites)
    def points(rows):return [[float(x['x']),float(x['y'])] for x in rows]
    direct=cdist(points(orig),points(sites))
    keys=[(a['village'],b['kind'],b['id']) for a in orig for b in sites]
    if model=='A0':
        dist=direct
        assert np.allclose(cdist([[0,0]],[[720,960],[1201,0]])[0]/80,[15,1201/80])
    elif model=='A1':
        dist=network(*extra,orig,sites)
    else:
        a=read(extra[0])
        assert keys==[(x['village'],x['kind'],x['site']) for x in a]
        dist=np.array([float(x['metres']) for x in a]).reshape(direct.shape)
    assert np.all(dist+1e-6>=direct)
    speed=np.array(cfg['speeds_kmh'][model])*1000/60
    with (d/'times.csv').open('w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['village','kind','site','metres','adult_min','older_min','reachable'])
        for key,m in zip(keys,dist.flat):
            w.writerow([*key,m,m/speed[0],m/speed[1],int(math.isfinite(m))])
    qa=dict(model=model,speeds_m_min=speed.tolist(),origins=len(orig),existing=sum(x['kind']=='existing' for x in sites),candidates=sum(x['kind']=='candidate' for x in sites),pairs=len(keys),unreachable=int(np.isinf(dist).sum()),population=[sum(int(a[g]) for a in orig) for g in ['adult','older']])
    (d/'qa.json').write_text(json.dumps(qa,indent=2))
    print(qa)
if __name__=='__main__':main(*sys.argv[1:])
