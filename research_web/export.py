"""Build the offline pilot atlas from registered tables."""
import csv,json,sys,shapefile,shapely as sh
from pathlib import Path
from visualization.bind import bind,Layers,rows,read,sha,DS,C

out=Path(sys.argv[1] if len(sys.argv)>1 else 'portfolio/research')
out.mkdir(exist_ok=True,parents=True)
src=Path(__file__).parent
def write(name,data):
    dst=out/name
    if dst.exists() and dst.read_bytes()!=data and any(r['status']=='verified' and Path(r['path']).resolve()==dst.resolve() for r in read('evidence')):
        raise ValueError('Choose a new output folder')
    dst.write_bytes(data)
def js(name,key,obj):
    write(name,(key+'='+json.dumps(obj,ensure_ascii=False,allow_nan=False,separators=(',',':'))+';').encode())
def raw(i):
    d=DS[f'DS-20261227-{i:03}']
    assert sha(d['path'])==d['sha256']
    return d['path']
def coords(g):return sh.get_coordinates(g).round(2).tolist()
def polygons(g):return [[coords(p.exterior)]+[coords(i) for i in p.interiors] for p in sh.get_parts(g)]
def registry(n,keys):return [{k:r[k] for k in keys.split()} for r in read(n)]
L=bind(Layers())
names={r.VILLCODE:r.VILLNAME+' '+r.VILLENG for r in shapefile.Reader(raw(2)+'/VILLAGE_NLSC_1151126.shp').iterRecords() if r.VILLCODE in L.v}
clinics={r[0]:r[1] for r in csv.reader(open(raw(4),encoding='utf-8-sig'))}
v={r['village']:dict(name=names[r['village']],pop=int(r['adult'])+int(r['older']),old=int(r['older']),poly=polygons(L.v[r['village']]),time={}) for r in rows(19)}
for r in rows(29):
    v[r['village']]['time'][r['model']+r['group']]=None if r['nearest_min']=='inf' else float(r['nearest_min'])
points=[]
for kind,items in [('origin',L.origins),('candidate',L.candidates),('clinic',{r['id']:(float(r['x']),float(r['y'])) for r in rows(20) if r['scope']=='pilot' and r['status']=='included'})]:
    for k,pt in items.items():
        code=k if kind=='origin' else next((i for i,p in L.v.items() if p.covers(sh.Point(pt))),None)
        points.append(dict(kind=kind,id=k,x=pt[0],y=pt[1],v=code,name=clinics[k] if kind=='clinic' else names[k] if kind=='origin' else k))
plans=L.plans.copy()
for r in read('runs'):
    if r['run_id'] in [f'RUN-20261227-0{i}' for i in range(20,23)]:
        assert sha(r['plan_path'])==r['plan_sha256']
        plans.append(json.loads(Path(r['plan_path']).read_text()))
for p in plans:
    assert set(p['sites'])<=L.candidates.keys() and p['gap']==0 and p['status']=='optimal'
    assert any(r['plan']==p['id'] and r['role']==p['role'] for r in rows(30))
assert len(plans)==6
fig=json.loads(Path('portfolio/boards/figures.json').read_text(encoding='utf8'))
for i,extra in enumerate([[],['CL-029'],['CL-029','CL-030','CL-031'],['CL-025','CL-026','CL-028','CL-030','CL-031']]):
    fig[i]['claims']=list(dict.fromkeys(fig[i]['claims']+extra))
ids=set().union(*(f['datasets'] for f in fig))
runs=set().union(*(f['source_runs'] for f in fig))
ids.update(f'DS-20261227-{n:03}' for n in [2,4,28,29,30,32,34,48,49])
runs.update(f'RUN-20261227-{n:03}' for n in range(1,34))
data=dict(v=v,points=points,style=C,districts=list(map(polygons,L.districts)),
 water=[[k,coords(p)] for k,g in L.water for p in sh.get_parts(g)],
 cfg=json.loads(Path('configs/E3.json').read_text(encoding='utf8')),
 cov=rows(28),scores=rows(30),ties=L.ties,sim=rows(34),stress=rows(48),means=L.means,
 plans=[{k:p[k] for k in ('id','role','model','sites')} for p in plans],fig=fig,
 ds=[r for r in registry('datasets','dataset_id as_of path sha256 qa_evidence_ids') if r['dataset_id'] in ids],
 runs=[r for r in registry('runs','run_id experiment_id ended_at status scenario_ids') if r['run_id'] in runs or r['run_id'].startswith('RUN-20261228')],
 sources=registry('sources','source_id title provider url license'),
 claims=[r for r in registry('claims','claim_id claim_text run_ids evidence_ids') if r['claim_id'] in set().union(*(f['claims'] for f in fig))])
js('data.js','const D',data)
js('streets.js','window.streets',[sh.get_coordinates(a).round(1).reshape(-1,4).tolist() for a,_ in L.roads])
for name in ['shell.html','atlas.css','base.js','geo.js','labs.js','pages.js']:
    write('index.html' if name=='shell.html' else name,(src/name).read_bytes())
print(len(v),len(points),sum(p['pop'] for p in v.values()),len(data['claims']),sum(p['v']==None for p in points))

