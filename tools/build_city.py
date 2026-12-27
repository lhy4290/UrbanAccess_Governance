"""python -X utf8 tools/build_city.py from project root to build a fresh copy."""
from city import *
def build(data,path):
    with open('control/datasets.csv',encoding='utf8') as f:
        raw=next(r for r in csv.DictReader(f) if r['dataset_id']=='DS-20261227-001')
    with open(raw['path'],'rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==raw['sha256']
    with open(raw['path'],encoding='cp950') as f:
        names={r[2]:r[3] for r in csv.reader(f) if r[:2]==['114','6'] and r[4]=='計'}
    demand={r['village']:xy(r['x'],r['y']) for r in rows(9,'demand')}
    data['places']=[[r['village'],names[r['village']],*demand[r['village']]] for r in pop]
    data['clinics']=[xy(r['x'],r['y']) for r in rows(9,'existing') if r['scope']=='pilot' and r['status']=='included']
    sites={r['id']:xy(r['x'],r['y']) for r in rows(9,'candidates')}
    data['plans']={}
    for n in range(17,23):
        p=json.loads(Path(f'results/runs/RUN-20261227-{n:03}/plan.json').read_text())
        data['plans'][p['role']+p['model']]=[sites[k] for k in p['sites']]
    for n,f in [(15,'coverage'),(15,'villages'),(24,'scores'),(24,'groups'),(32,'matrix')]:
        data[f]=rows(n,f)
    html=Path('tools/city.html').read_text(encoding='utf8')
    with open(path,'x',encoding='utf8') as out:
        out.write(html.replace('/*CITY*/',json.dumps(data,ensure_ascii=False,separators=(',',':'))))
if __name__=='__main__':
    build(geometry(),'portfolio/City3D.html')
