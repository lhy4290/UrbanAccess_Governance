"""Re-use the approved offline scoring code, without the dashboard UI."""
from pathlib import Path
import csv,hashlib,json,sys
P=Path('portfolio/v3')
with open('control/evidence.csv',encoding='utf-8-sig') as f:
    ev={r['path']:r['sha256'] for r in csv.DictReader(f) if r['status']=='verified'}
def checked(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==ev[path.as_posix()]
    return path.read_text(encoding='utf8')
checked(P/'data.js')
with open('control/runs.csv',encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        if r['run_id'] in ('RUN-20261229-005','RUN-20261229-006'):
            ev[r['manifest_path']]=r['manifest_sha256']
            ev.update({o['path']:o['sha256'] for o in json.loads(checked(Path(r['manifest_path'])))['outputs']})
import subprocess
key='git/40fa78756f0f1ed22449159470ca37556edb2ae8/portfolio/v3/app.js'
raw=subprocess.check_output(['git','--no-replace-objects','cat-file','blob',key[4:].replace('/',':',1)])
assert hashlib.sha256(raw).hexdigest()==ev[key]
code=raw.decode('utf8')
blocks=[code[code.index(a):code.index(b)] for a,b in [('const int=', 'const COLOR='),('const scenarioName=', 'const SHORT='),('const plan=id','const TEAL=')]]
blocks.extend(line for line in code.splitlines() if line.startswith(('function pairs(','function apart(','const weaker=')))
blocks.insert(0,'// Extracted from EV-0240. Run python portfolio/redesign/extract.py --check from repository root.')
blocks.append('const shared='+json.dumps({v:list(csv.DictReader(checked(Path('results/runs/RUN-20261229-'+run+'/members_A2.csv')).splitlines())) for v,run in [('P','005'),('R','006')]})+';')
target=Path(__file__).with_name('engine.js')
data='\n'.join(blocks).encode()
if '--check' in sys.argv or target.exists():
    assert target.read_bytes()==data
else:
    target.write_bytes(data)
