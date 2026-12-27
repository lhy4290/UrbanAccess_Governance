"""Build the offline pilot view from locked outputs."""
import csv,json,shapely
from pathlib import Path
def root(n):return Path(f'results/runs/RUN-20261227-{n:03}')
def rows(n,f):
    with (root(n)/(f+'.csv')).open(encoding='utf8') as h:return list(csv.DictReader(h))
def xy(x,y):return [round((float(x)-295000)/20,1),round((2780000-float(y))/20,1)]
shapes={}
for r in rows(1,'population'):
    g=shapely.from_wkt(r['wkt_3826']).simplify(6)
    shapes[r['village']]=''.join('M'+'L'.join('%s,%s'%tuple(xy(x,y)) for x,y in ring.coords)+'Z' for part in shapely.get_parts(g) for ring in [part.exterior,*part.interiors])
sites={r['id']:xy(r['x'],r['y']) for r in rows(9,'candidates')}
data={f:rows(n,f) for n,f in [(15,'coverage'),(15,'villages'),(24,'scores'),(24,'groups'),(24,'distance'),(24,'ties'),(32,'matrix')]}
data.update(shapes=shapes,sites=sites,plans=[json.loads((root(i)/'plan.json').read_text()) for i in range(17,23)])
out=Path('portfolio/Dashboard.html')
out.parent.mkdir(exist_ok=True)
out.write_text(Path('tools/view.html').read_text(encoding='utf8').replace('/*PAYLOAD*/',json.dumps(data,separators=(',',':'))),encoding='utf8')
