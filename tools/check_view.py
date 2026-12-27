from playwright.sync_api import sync_playwright
from pathlib import Path
from itertools import product
from PIL import Image
import csv
def rows(n,f):
    return list(csv.DictReader(open(f'results/runs/RUN-20261227-{n:03}/{f}.csv',encoding='utf8')))
def pct(v):return '%.2f%%'%(100*float(v))
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='msedge',headless=True)
    print(b.version)
    errors=[]
    for w in [1240,390]:
        p=b.new_page(viewport=dict(width=w,height=910),offline=True)
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(Path('portfolio/Dashboard.html').resolve().as_uri())
        for i in range(4):
            p.locator('nav button').nth(i).click()
            assert not errors,errors
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),(w,i)
            if w==1240 or i==2:
                target=f'portfolio/view-{w}-{i}.png'
                p.screenshot(path=target,full_page=True)
                im=Image.open(target)
                im.thumbnail((680,640))
                im.save(target)
            def opts(**kwargs):
                for k,v in kwargs.items():p.select_option('#'+k,v)
                assert not errors,errors
                return p.inner_text('main')
            if i==0:
                for r in rows(15,'coverage'):
                    s=opts(area=r['area'],age=r['group'],time=r['threshold_min'],model=r['model'])
                    assert f"{int(r['covered']):,} / {int(r['denominator']):,}" in s and pct(r['ratio']) in s and p.locator('path').count()==89
            elif i==1:
                for r in rows(24,'scores')[1:]:
                    s=opts(role=r['role'],model=r['model'])
                    assert pct(r['ratio']) in s and pct(r['older']) in s and p.locator('circle').count()==3
            elif i==2:
                for r in rows(32,'matrix'):
                    s=opts(scenario=r['scenario'])
                    assert pct(r['older']) in s and pct(r['ratio']) in s and '%.3f'%float(r['regret_pp']) in s
            else:
                links=p.locator('a').all()
                assert len(links)==7 and all((Path('portfolio')/a.get_attribute('href')).is_file() for a in links)
            print(w,i,'pass',flush=True)
    b.close()
