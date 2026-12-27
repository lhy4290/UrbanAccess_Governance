from playwright.sync_api import sync_playwright
from pathlib import Path
import sys,re
def data(name):
    return Path('portfolio/'+name+'.html').read_text(encoding='utf8').split('const d=',1)[1].split(';\nconst $=',1)[0]
assert data('Bilingual')==data('Clinics')
def state():
    return p.evaluate('[tab,model,age,time,role,scenario,selected,zoom,dx,dy,activeClinic,document.querySelector("#hero").textContent.replace(/[^0-9.]/g,"")]')
def language(lang):
    before=state()
    p.click('#language button[lang='+lang+']')
    assert state()==before and p.evaluate('document.documentElement.lang')==lang
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    if lang=='en':
        assert not re.search('[一-鿿]',p.inner_text('body').replace('繁中',''))
def snap(name):
    if '--capture' in sys.argv:
        f=Path('portfolio/Bilingual-'+name+'.png')
        assert not f.exists()
        p.screenshot(path=f)
with sync_playwright() as pw:
    b=pw.chromium.launch(channel='msedge')
    print(b.version)
    for w,h in [(1440,940),(390,844)]:
        p=b.new_page(viewport=dict(width=w,height=h),offline=True)
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.goto(Path('portfolio/Bilingual.html').resolve().as_uri())
        assert p.evaluate('englishVillages.length===89 && d.clinics.length===93')
        language('en')
        p.reload()
        assert p.evaluate("en===true")
        if w==1440:
            p.click('#drawer');snap('en');p.click('#close')
        p.select_option('#village','22')
        language('zh-Hant')
        assert '新龍里' in p.inner_text('#hint')
        language('en')
        assert 'Xinlong' in p.inner_text('#hint')
        if w==390:snap('mobile')
        p.click('#help')
        assert 'percentage points' in p.inner_text('dialog')
        p.keyboard.press('Escape')
        p.click('[data-value="10"]')
        for i in range(3):
            p.locator('nav button').nth(i).click()
            if i==0:p.click('[data-value=adult]')
            if i==1:p.click('[data-value=alternate]')
            if i==2:p.select_option('#filters select','ALT_DEMAND_ALLOCATION')
            p.locator('#compare button').nth(1).click()
            language('zh-Hant')
            language('en')
            p.click('#close')
        p.click('[data-op=Home]')
        p.evaluate('()=>{const m=markers.find(g=>g.ids.length===1);selectMap(m.x,m.y)}')
        name=p.inner_text('#clinicName')
        p.click('#language button[lang=zh-Hant]')
        assert name and p.inner_text('#clinicName')==name
        assert not errors,errors
        print(w,'PASS')
        p.close()
    b.close()
