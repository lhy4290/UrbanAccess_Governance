"""T036 offline UI and data parity check."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json,sys
def payload(name):
    return json.JSONDecoder().raw_decode(Path('portfolio/'+name+'.html').read_text(encoding='utf8').split('const d=',1)[1])[0]
d=payload('index')
assert d==payload('City3D')
def pct(r):return '%.2f%%'%(100*float(r['ratio']))
with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='msedge')
    print(browser.version,flush=True)
    for width,height in [(1440,940),(390,844)]:
        p=browser.new_page(viewport=dict(width=width,height=height),offline=True,has_touch=True)
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(Path('portfolio/index.html').resolve().as_uri())
        assert not errors,errors
        if '--capture' in sys.argv:
            out=Path('portfolio/reader-%d.png'%width)
            assert not out.exists()
            p.screenshot(path=out,full_page=True)
        assert p.locator('#hero').bounding_box()['y']<height
        p.click('#help')
        assert 'A0' in p.inner_text('dialog')
        p.keyboard.press('Escape')
        p.select_option('#village','22')
        assert p.is_visible('#hint')
        p.click('[data-op="Home"]')
        p.click('[data-key="time"][data-value="10"]')
        p.click('[data-key="age"][data-value="adult"]')
        p.locator('#compare button').nth(0).click()
        assert p.evaluate("model=='A0' && time==10 && age=='adult'")
        for i,rs in enumerate([[r for r in d['coverage'] if r['area']=='all'],d['scores'][1:],d['matrix']]):
            p.locator('nav button').nth(i).click()
            if i==1:p.click('[data-value=alternate]')
            if i==2:p.select_option('#filters select','CROSS_BOUNDARY')
            assert not any(x in p.inner_text('body') for x in ['A0','A1','A2'])
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
            for r in rs:
                result=p.evaluate("""([i,r])=>{
                  model=r.model||r.plan
                  if(!i){age=r.group;time=+r.threshold_min}
                  else if(i==1)role=r.role
                  else scenario=r.scenario
                  panel()
                  return [$('#hero').textContent,$('#compare [aria-pressed=true] b').textContent,$('#why').textContent]
                }""",[i,r])
                assert result[0]==(f"{int(r['gain']):,} 人" if i==1 else pct(r)),result
                assert result[1]==pct(r)
                if i==2 and float(r['regret_pp']):assert '%.2f'%float(r['regret_pp']) in result[2]
        assert not errors,errors
        assert all((Path('portfolio')/a.get_attribute('href')).is_file() for a in p.locator('a').all())
        print(width,'PASS 45 + 6 + 18',flush=True)
        p.close()
    browser.close()
