"""Check scientific inputs, output bindings, A3 print properties and optional rebuild."""
import sys,json,xml.etree.ElementTree as ET
from pathlib import Path
from PIL import Image
import pymupdf
from .bind import bind,Layers,read,sha
def verify(replay=None):
    L=bind(Layers())
    ev={r['evidence_id']:r for r in read('evidence')}
    claims={r['claim_id']:r for r in read('claims')}
    ds={r['dataset_id']:r for r in read('datasets')}
    runs={r['run_id']:r for r in read('runs')}
    figs=json.loads(Path('portfolio/boards/figures.json').read_text())
    assert len(figs)==4
    for f in figs:
        assert len(f['files'])==4
        for k,v in f['datasets'].items():assert ds[k]['sha256']==v
        for k,v in f['source_runs'].items():assert runs[k]['config_sha256']==v
        assert all(claims[i]['status']=='verified' for i in f['claims'])
        assert all(ev[i]['status']=='verified' for i in f['evidence'])
        for record in f['files']:
            p=Path(record['path'])
            e=ev[record['evidence_id']]
            assert e['status']=='verified' and e['path']==p.as_posix()
            assert sha(p)==record['sha256']==e['sha256']
            if replay:assert sha(Path(replay)/p.name)==sha(p),p
            if p.suffix=='.png':
                with Image.open(p) as im:
                    if 'preview' in p.name:assert im.size==(1920,1080)
                    else:assert im.size==(4961,3508) and all(abs(n-300)<.01 for n in im.info['dpi'])
                    im.verify()
            if p.suffix=='.svg':
                doc=ET.parse(p)
                assert doc.getroot().tag.endswith('svg') and not doc.findall('.//{http://www.w3.org/2000/svg}image')
            if p.suffix=='.pdf':
                with pymupdf.open(p) as doc:
                    page=doc[0]
                    assert len(doc)==1 and not page.get_images()
                    assert abs(page.rect.width*25.4/72-420)<.01 and abs(page.rect.height*25.4/72-297)<.01
                    words=page.get_text('words')
                    assert words and all(page.rect.contains(pymupdf.Rect(w[:4])) for w in words)
                    s=page.get_text()
                    tokens=[['387,629','282','93'],['99,001','109,017','10,016'],['3.514','1.572','0.317','13.62'],['354,792','364,827','369,389','4,562']]
                    assert all(t in s for t in tokens[int(f['figure_id'][-1])-1])
        print(f['figure_id'],'PASS', 'including matching rebuild' if replay else '')
if __name__=='__main__':verify(*sys.argv[1:])
