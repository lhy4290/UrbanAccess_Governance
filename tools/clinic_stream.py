"""CR-004. Stream address reference, persist only public clinic keys."""
import re,unicodedata,csv,hashlib,urllib.request,json,collections,datetime
from pathlib import Path
url='https://data.taipei/api/frontstage/tpeod/dataset/resource.download?rid=ce76ca0c-7f94-4935-ab47-1d2a41ca2abb'
def norm(s):
    s=unicodedata.normalize('NFKC',s).replace('台','臺').replace('之','-').replace(' ','')
    def number(m):
        s=m[0].translate(str.maketrans('〇零一二三四五六七八九','00123456789'))
        if '十' in s:
            a,b=s.split('十',1)
            return (a or '1')+(b or '0')
        return s
    return re.sub('[〇零一二三四五六七八九十]+(?=段|巷|弄|號|-)',number,s)
def key(a):
    s=norm(a)
    m=re.fullmatch('臺北市(.+?區)(.+?)([0-9]+(?:-[0-9]+)?)號(.*)',s)
    if not m or '號' in m[4] or m[4].startswith('-'):return None
    return (m[1],m[2],m[3])
audit=list(csv.DictReader(open('results/runs/RUN-20261227-003/clinic_audit.csv',encoding='utf8')))
ids={x['id'] for x in audit if x['status'] in ('pass','unmatched')}
target=collections.defaultdict(list)
for x in csv.reader(next(Path('data/raw/S004').rglob('*.csv')).open(encoding='utf-8-sig')):
    if x and x[0] in ids and key(x[4]):target[key(x[4])].append(x[0])
districts={x[2]:x[3] for x in csv.reader(next(Path('data/raw/S001').rglob('*.csv')).open(encoding='cp950')) if x and x[:2]==['114','6'] and len(x[2])==8}
out=[]
sha=hashlib.sha256()
def lines(f):
    for b in f:
        sha.update(b)
        yield b.decode('utf8')
def suffix(s,tail):
    return s+tail if s and not s.endswith(tail) else s
with urllib.request.urlopen(url,timeout=180) as r:
    assert int(r.headers['Content-Length'])==124808307
    a=csv.reader(lines(r))
    fields=next(a)
    for i,x in enumerate(a,1):
        if not x:continue
        assert len(x)==11
        district=districts.get(x[1],x[1].replace('臺北市',''))
        k=key('臺北市'+district+(x[4] or x[5])+suffix(x[6],'巷')+suffix(x[7],'弄')+suffix(x[8],'號'))
        if k in target:
            for clinic in target[k]:out.append([clinic,x[9],x[10]])
d=Path('data/raw/S006/DS-20261227-013')
d.mkdir(parents=True)
with (d/'clinic_only.csv').open('x',newline='',encoding='utf8') as f:
    w=csv.writer(f)
    w.writerow(['id','x','y'])
    w.writerows(out)
meta=dict(url=url,source_sha256=sha.hexdigest(),source_rows=i,fields=fields,retained=len(out),acquired=datetime.datetime.now(datetime.timezone.utc).isoformat())
(d/'snapshot.json').write_text(json.dumps(meta,ensure_ascii=False),encoding='utf8')
print(i,len(out),len(target),out[:1])
