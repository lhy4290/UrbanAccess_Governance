"""Deterministic export. A registered run and a read-only replay use the same render path."""
from .boards import build,bind,Layers,C,DS,read,sha
from .water import now,append
from pathlib import Path as P
import sys,json,subprocess,traceback,argparse,shutil,datetime
base=[0,6]
network=[11,12,19,20,22]
plans=[17,18,19]
stress=list(range(26,33))
spec={
 1:('RQ1;RQ2','E0',base+network,[1,5,8,9],[11,15,18,19,90],[8,13,14]),
 2:('RQ1;RQ2','E1',base+[19,28,29],[1,9,12,13,14,15],[11,19,24,26,90],[8,16,17,18]),
 3:('RQ1;RQ2;RQ3','E1;E2;E3',[28,30,34,48,49],[15]+plans+[24]+stress,[26,29,30,31,35,40,41,42,43,44,45,46],[17,18,19,20,22,24,25,26]),
 4:('RQ1;RQ2;RQ3','E2;E3',base+network+[30,32,34,48,49],[1,5,9]+plans+[24]+stress,[11,15,19,29,30,31,35,40,41,42,43,44,45,46,90],[8,14,19,20,21,22,24,27])}
def ids(prefix,ns):
    return [prefix+('-20261227-%03d'%i if i else '-20261228-001') for i in ns]
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--out',type=P,required=True)
    ap.add_argument('--register',help='New RUN id in a writable governance checkout only')
    a=ap.parse_args()
    folder=a.out
    rid=a.register
    commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
    if rid:
        assert not any(r['run_id']==rid for r in read('runs'))
        assert not subprocess.call(['git','diff','--quiet','HEAD','--','visualization'])
        assert not folder.is_absolute() and '..' not in folder.parts
    folder.mkdir(parents=True,exist_ok=False)
    start=now()
    cfg=folder/'config.json';env=folder/'env.txt';log=folder/'log.txt';manifest=folder/'manifest.json'
    shutil.copyfile('visualization/style.json',cfg)
    env.write_text(sys.version+'\n'+subprocess.check_output([sys.executable,'-m','pip','freeze'],text=True),encoding='utf8')
    ds=ids('DS',sorted(set(i for v in spec.values() for i in v[2])))
    parents=ids('RUN',sorted(set(i for v in spec.values() for i in v[3])|{0}))
    runs={r['run_id']:r for r in read('runs')}
    evidence={r['evidence_id']:r for r in read('evidence')}
    trace=[]
    try:
        for r in parents:
            x=runs[r]
            assert x['status']=='succeeded' and sha(x['manifest_path'])==x['manifest_sha256']
        for i in set(i for v in spec.values() for i in v[4]):
            e=evidence['EV-%04d'%i]
            assert e['status']=='verified' and sha(e['path'])==e['sha256']
        L=bind(Layers())
        for n in [4,1,2,3]:
            rq,experiments,inputs,used,ev,cl=spec[n]
            for wide in [False,True]:
                page=build(n,L,wide)
                page.save(folder)
            files=sorted(folder.glob(f'FIG-{n:02}*'))
            assert len(files)==4
            lineage=ids('RUN',used+([0] if n!=3 else []))
            trace.append(dict(figure_id='FIG-%02d'%n,rq=rq,experiments=experiments,render_run=rid or 'local check',
                datasets={k:DS[k]['sha256'] for k in ids('DS',inputs)},
                source_runs={k:runs[k]['config_sha256'] for k in lineage},
                evidence=['EV-%04d'%i for i in ev],claims=['CL-%03d'%i for i in cl],
                config=C['version'],config_sha256=sha(cfg),commit=commit,generated_utc=now(),
                files=[dict(path=p.as_posix(),sha256=sha(p),evidence_id=('EV-%04d'%(92+(n-1)*4+j)) if rid=='RUN-20261228-002' else None) for j,p in enumerate(files)]))
            print('Rendered',n,flush=True)
        (folder/'figures.json').write_text(json.dumps(sorted(trace,key=lambda r:r['figure_id']),indent=2),encoding='utf8')
        log.write_text('PASS. Four analytical boards. Deterministic postprocessing only. No optimization or random sampling.\n')
        status='succeeded'
    except Exception:
        log.write_text(traceback.format_exc(),encoding='utf8');status='failed'
    outputs=[dict(path=p.as_posix(),sha256=sha(p)) for p in sorted(folder.iterdir()) if p not in [cfg,env,log]]
    manifest.write_text(json.dumps(dict(run_id=rid or 'local check',inputs={k:DS[k]['sha256'] for k in ds},outputs=outputs),indent=2))
    if rid:
        append('runs',[rid,'E0','T046',status,'real_modeled','A0;A1;A2','B3','DaAn-Wanhua',3,'QA_EXPORT','','','',';'.join(ds),cfg.as_posix(),sha(cfg),commit,env.as_posix(),sha(env),'python -m visualization --out '+folder.as_posix()+' --register '+rid,'',start,now(),'','',manifest.as_posix(),sha(manifest),log.as_posix(),sha(log),';'.join(parents),'E0 export QA only. Original solver and scenario provenance per figures.json. No random step.'])
        append('events',['EVT-%06d'%(len(read('events'))+1),now(),'Supervisor','run',rid,'',status,'T046 export checks',manifest.as_posix()])
    if status!='succeeded':sys.exit(log.read_text(encoding='utf8'))
if __name__=='__main__':main()
