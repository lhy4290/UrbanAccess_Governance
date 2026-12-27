"""T044. Extract OSM waterways and simple closed water ways for context only."""
import csv,sys,hashlib,datetime,json,subprocess,traceback
from pathlib import Path as P
import shapely as sh,pyproj
from src.network import blocks,fields,packed,deltas
def sha(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def read(n):
    with open('control/'+n+'.csv',encoding='utf8') as f:return list(csv.DictReader(f))
def append(n,row):
    with open('control/'+n+'.csv','a',newline='',encoding='utf8') as f:csv.writer(f).writerow(row)
def extract(raw,cfg,out):
    tr=pyproj.Transformer.from_crs(4326,3826,always_xy=True)
    a,b,c,d=cfg['extent']
    clip=sh.box(a,c,b,d)
    nodes={}
    with open(out,'x',encoding='utf8',newline='') as f:
        w=csv.writer(f)
        w.writerow(['way','kind','wkt'])
        for keys,g in blocks(raw):
            water=b'waterway' in keys or b'water' in keys
            for k,v in fields(g):
                if k==2:
                    t=dict(fields(v))
                    lat,lon=deltas(t[8])*1e-7,deltas(t[9])*1e-7
                    m=(lat>24.92)&(lat<25.16)&(lon>121.38)&(lon<121.65)
                    if m.any():
                        x,y=tr.transform(lon[m],lat[m])
                        nodes.update(zip(deltas(t[1])[m].tolist(),zip(x.tolist(),y.tolist())))
                if k!=3 or not water:continue
                t=dict(fields(v))
                if 2 not in t:continue
                attr={keys[i]:keys[j] for i,j in zip(packed(t[2]),packed(t[3]))}
                kind=attr.get(b'waterway',b'').decode()
                area=attr.get(b'natural')==b'water' or kind=='riverbank'
                if not area and kind not in cfg['waterways']:continue
                ids=deltas(t[8]).tolist()
                if not ids or any(i not in nodes for i in ids):continue
                coords=[nodes[i] for i in ids]
                if area and (len(ids)<4 or ids[0]!=ids[-1]):continue
                geom=sh.Polygon(coords) if area else sh.LineString(coords)
                if not geom.is_valid or not geom.intersects(clip):continue
                for part in sh.get_parts(geom.intersection(clip)):
                    if part.geom_type in ('Polygon','LineString') and part.length>0:
                        w.writerow([t[1],'surface' if area else kind,part.wkt])
if __name__=='__main__':
    rid=sys.argv[1]
    folder=P('results/runs')/rid
    folder.mkdir(exist_ok=False)
    ds=next(r for r in read('datasets') if r['dataset_id']=='DS-20261227-005')
    commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
    cfg,env,log,manifest,out=[folder/f for f in ('config.json','env.txt','log.txt','manifest.json','water.csv')]
    cfg.write_bytes(P('visualization/style.json').read_bytes())
    env.write_text(sys.version+'\n'+subprocess.check_output([sys.executable,'-m','pip','freeze'],text=True),encoding='utf8')
    start=now()
    try:
        assert sha(ds['path'])==ds['sha256']
        extract(ds['path'],json.loads(cfg.read_text(encoding='utf8')),out)
        rows=list(csv.DictReader(out.open()))
        assert rows and all(sh.from_wkt(r['wkt']).is_valid for r in rows)
        status='succeeded'
        log.write_text(str({k:sum(r['kind']==k for r in rows) for k in sorted({r['kind'] for r in rows})}))
    except Exception:
        status='failed';log.write_text(traceback.format_exc())
    manifest.write_text(json.dumps(dict(run_id=rid,inputs={ds['dataset_id']:ds['sha256']},outputs=[dict(path=out.as_posix(),sha256=sha(out))] if out.exists() else []),indent=2))
    append('runs',[rid,'E0','T044',status,'real','','','DaAn-Wanhua','','','','','',ds['dataset_id'],cfg.as_posix(),sha(cfg),commit,env.as_posix(),sha(env),'python -m visualization.water '+rid,'',start,now(),'','',manifest.as_posix(),sha(manifest),log.as_posix(),sha(log),'RUN-20261227-004','Deterministic cartographic extraction only. No solver.'])
    append('events',['EVT-%06d'%(len(read('events'))+1),now(),'Supervisor','run',rid,'',status,'T044 OSM water context extraction',manifest.as_posix()])
    print(status,log.read_text())
    sys.exit(status!='succeeded')
