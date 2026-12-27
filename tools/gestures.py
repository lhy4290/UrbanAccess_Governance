from pathlib import Path
import csv,hashlib
source=Path('portfolio/Atlas.html')
target=Path('portfolio/Explore.html')
with open('control/evidence.csv',encoding='utf8') as f:
    locks={r['path']:r['sha256'] for r in csv.DictReader(f)}
assert hashlib.sha256(source.read_bytes()).hexdigest()==locks[source.as_posix()]
assert target.as_posix() not in locks
s=source.read_text(encoding='utf8')
s=s[:s.index('function pair()')]+Path('tools/gestures.js').read_text(encoding='utf8')+'\n'+s[s.index('function pane(show)'):]
s=s[:s.index('<button id=mode')]+s[s.index('<button data-op="-"'):]
s=s.replace('點「平移」切換旋轉，或按住 Shift 拖曳旋轉。滾輪以游標為中心縮放，手機可雙指縮放。','右鍵或 Shift 拖曳旋轉與俯仰。左右鍵一起拖曳可同時平移和旋轉。滾輪以游標為中心縮放。雙指移動、捏合和轉動可以同時操作。')
s=s.replace('可拖曳平移或使用方向鍵旋轉','左鍵平移、右鍵旋轉、雙鍵同時操作，也可使用方向鍵旋轉')
s=s.replace('<div id=cam>','<div id=cam><small class="gesture">左鍵平移 · 右鍵旋轉</small>')
s=s.replace('</style>','.gesture{color:var(--dim);padding:0 8px;font-size:12px}@media(max-width:1100px),(pointer:coarse){.gesture{display:none}}@media(min-width:1101px){#legend{max-width:calc(100% - 365px)}}\n</style>')
target.write_text(s,encoding='utf8')
