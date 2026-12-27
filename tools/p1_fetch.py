import json,hashlib,datetime,urllib.request,concurrent.futures
from pathlib import Path
def fetch(s):
    i=int(s['id'][-1])
    d=Path('data/raw')/s['id']/f'DS-20261227-{i:03}'
    p=d/('source.'+['','csv','zip','csv','csv','osm.pbf'][i])
    if p.exists():return
    with urllib.request.urlopen(s['url'],timeout=90) as r:
        assert int(r.headers['Content-Length'])==s['bytes']
        if i in (2,5): assert datetime.datetime.strptime(r.headers['Last-Modified'],'%a, %d %b %Y %H:%M:%S GMT').isoformat()+'Z' in s['version']
        if i==2:assert r.headers['ETag'] in s['version']
        d.mkdir(parents=True,exist_ok=True)
        sha=hashlib.sha256()
        md=hashlib.md5()
        with p.open('xb') as out:
            while b:=r.read(1048576):
                out.write(b)
                sha.update(b)
                md.update(b)
        assert p.stat().st_size==s['bytes']
        if i==5:assert md.hexdigest() in s['version']
        s.update(sha256=sha.hexdigest(),acquired=datetime.datetime.now(datetime.timezone.utc).isoformat(),path=p.as_posix())
        (d/'snapshot.json').write_text(json.dumps(s,indent=2),encoding='utf8')
        print(p,sha.hexdigest(),flush=True)
if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(5) as pool:
        list(pool.map(fetch,json.loads(Path('configs/G1_versions.json').read_text())['sources']))
