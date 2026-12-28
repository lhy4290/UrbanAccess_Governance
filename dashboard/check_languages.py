"""Offline language, state and map regression checks for the packaged site."""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

root=Path(sys.argv[1] if len(sys.argv)>1 else 'portfolio/decision')
errors=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='msedge')
    page=browser.new_page(offline=True)
    page.set_default_timeout(4000)
    page.on('pageerror',lambda err:errors.append(str(err)))
    page.on('requestfailed',lambda req:errors.append(req.url))
    page.goto((root/'index.html').resolve().as_uri())
    check=page.evaluate
    def choose(lang):
        page.click('#languages button[lang="'+lang+'"]')
        assert check('document.documentElement.lang')==lang
    def go(k):
        page.click('nav a[href="#'+k+'"]')
        page.wait_for_function('route==="'+k+'"')
        page.wait_for_timeout(100)
    for width in (375,820,1440):
        page.set_viewport_size(dict(width=width,height=960))
        for route in ('overview','model','decision','stress','policy','evidence'):
            go(route)
            for lang in ('zh-Hant','en'):
                choose(lang)
                assert check("document.documentElement.scrollWidth<=innerWidth"),(width,route,lang)
                assert check("/[一-鿿]/.test(document.querySelector('h1').textContent)")== (lang=='zh-Hant')
                if route=='model':
                    assert check("all('canvas').length===3&&new Set(all('canvas').map(c=>c.scale)).size===1")
    go('model')
    page.select_option('[data-key=model]','A1')
    page.select_option('[data-key=t]','10')
    page.click('[data-zoom="1.35"]')
    before=check('[S.t,S.age,S.model,view]')
    choose('zh-Hant')
    assert check('[S.t,S.age,S.model,view]')==before
    go('decision')
    page.click('[data-action=freeze]')
    go('stress')
    page.click('[data-action=cell][value="THRESHOLD_10|A1"]')
    frozen=check('[S.scenario,focusPin().local_id,selected().sites]')
    for lang in ['en','zh-Hant']:
        choose(lang)
        assert check('[S.scenario,focusPin().local_id,selected().sites]')==frozen
        assert '4.018' in page.locator('aside .metric').first.inner_text()
    page.click('aside .metric')
    assert '研究證據' in page.locator('dialog').inner_text()
    page.keyboard.press('Escape')
    page.reload()
    assert check("document.documentElement.lang")=='zh-Hant'
    go('evidence')
    with page.expect_download() as d:page.click('[data-summary]')
    assert '百分點' in d.value.path().read_text(encoding='utf8')
    assert not errors,errors
    print('PASS 36 language layouts, three-map sync, language persistence, frozen plan, scenario, dialog and Chinese summary')
    browser.close()
