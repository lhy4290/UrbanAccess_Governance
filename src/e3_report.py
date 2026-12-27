import sys,json,csv,statistics
from pathlib import Path
from travel import read

def report(folder,mode,*files):
    d=Path(folder)
    cfg=json.loads((d/'config.json').read_text(encoding='utf8'))
    plans=[json.loads(Path(x).read_text()) for x in files[-6:]]
    assert all(p['fixed']==cfg['fixed'] and p['status']=='optimal' and p['gap']==0 for p in plans)
    assert {p['scenario'] for p in plans}==set(cfg['heldout'])
    scores=[x for path in files[:12:2] for x in read(path) if x['plan'] in ['A0','A1','A2']]
    assert len(scores)==len({(x['scenario'],x['plan']) for x in scores})==18
    (d/'plan.json').write_text(json.dumps(dict(id='SET-'+d.name[4:],fixed=cfg['fixed'],status='optimal',gap=0,oracle_runs=sorted({x['oracle_run'] for x in scores})),indent=2))
    if mode=='charts':
        from e3_charts import plot
        plot(d,scores,cfg,*files[12:-6])
    else:
        with (d/'matrix.csv').open('w',newline='') as f:
            w=csv.DictWriter(f,scores[0].keys())
            w.writeheader()
            w.writerows(scores)
        with (d/'summary.csv').open('w',newline='') as f:
            w=csv.writer(f)
            w.writerow(['plan','metric','min','mean','max','range','min_scenarios','max_scenarios'])
            for label in ['A0','A1','A2']:
                for key in list(scores[0])[2:-1]:
                    values={x['scenario']:float(x[key]) for x in scores if x['plan']==label}
                    a,b=min(values.values()),max(values.values())
                    w.writerow([label,key,a,statistics.mean(values.values()),b,b-a,*[';'.join(k for k,v in values.items() if v==z) for z in (a,b)]])
    (d/'qa.json').write_text(json.dumps(dict(mode=mode,rows=len(scores),rule='six equally weighted heldouts only, reference excluded',sources=[p['id'] for p in plans]),indent=2))
if __name__=='__main__':report(*sys.argv[1:])
