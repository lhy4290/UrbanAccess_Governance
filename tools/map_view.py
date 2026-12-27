"""T037 · reuse the registered reader layout and immutable payload."""
import csv,hashlib
from pathlib import Path
p=Path('portfolio/index.html')
with open('control/evidence.csv',encoding='utf8') as f:
    ev={r['path']:r['sha256'] for r in csv.DictReader(f)}
assert hashlib.sha256(p.read_bytes()).hexdigest()==ev[p.as_posix()]
s=p.read_text(encoding='utf8')
s=s[:s.index('function draw(fast=')]+Path('tools/motion.js').read_text(encoding='utf8')+'\n</script></html>'
s=s.replace('id=hint hidden','id=hint role="status" hidden').replace('<div id=stage>', '<div id=stage><canvas id="hover" aria-hidden="true"></canvas>').replace("canvas=$('canvas')","canvas=$('canvas[tabindex]')")
s=s.replace('</style>',"""#hover{z-index:1;pointer-events:none}#hint,#cam{z-index:2}#hint{top:6px;bottom:auto;left:10px;max-width:95%;font-size:13px;padding:7px 10px;border-color:#ffdf69}
#hint b{color:#ffdf69}#clear{color:#ffdf69;margin-left:6px}
@media(max-width:600px){#hint{font-size:12px;left:4px;top:2px;padding:4px 7px}#village{max-width:138px}}
</style>""").replace('</select></div>\n<div id=clock','</select><button id=clear hidden>清除選里</button></div>\n<div id=clock')
s=s.replace('各里以一個位置估算','點里看範圍 · 每里以一個位置估算')
s=s.replace('selected=-1;panel();reset(0)','panel()')
s=s.replace("$('#village').onchange=e=>{selected=+e.target.value;if(selected>=0){const [,n,x,y]=d.places[selected];dx=x;dy=y;zoom=3;focus=-1}draw()}","$('#village').onchange=e=>choose(+e.target.value)")
target=Path('portfolio/Map.html')
assert target.as_posix() not in ev
target.write_text(s,encoding='utf8')
