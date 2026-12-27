"""Create the reader edition without regenerating or editing approved assets."""
from pathlib import Path
import hashlib,csv
source=Path('portfolio/City3D.html')
with open('control/evidence.csv',encoding='utf8') as h:
    lock=next(r for r in csv.DictReader(h) if r['evidence_id']=='EV-0060')
assert hashlib.sha256(source.read_bytes()).hexdigest()==lock['sha256']
s=source.read_text(encoding='utf8')
data=s.split('const d=',1)[1].split(';\nconst $=',1)[0]
render=s[s.index('let W,H,zoom'):s.index('</script>')]
render=render.replace('右側顯示兩區方案成效','統計範圍仍為兩區').replace('查詢里別與人口','找我的里').replace('H-122','H-56').replace("b-=tab?80:22","b-=tab?64:13")
render=render.replace("if(focus==0&&zoom<1.4)","if(focus==0&&zoom<1.4&&!tab)")
render=render.replace("ctx.roundRect(a-34,b-14,68,28,8)","ctx.roundRect(a-34,b-14,68,28,3)")
out=Path('tools/reader.html').read_text(encoding='utf8').replace('/*RENDER*/',render).replace('/*CITY*/',data)
path=Path('portfolio/index.html')
if path.exists():
    with open('control/evidence.csv',encoding='utf8') as h:
        assert not any(r['path']==path.as_posix() for r in csv.DictReader(h))
path.write_text(out,encoding='utf8')
