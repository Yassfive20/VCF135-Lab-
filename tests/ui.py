from pathlib import Path
from playwright.sync_api import sync_playwright
import shutil
html=Path("firmware/lab/ui.h").read_text().split('R"HTML(')[1].split(')HTML"')[0]
with sync_playwright() as pw:
    browser=pw.chromium.launch(headless=True)
    for width in (360,1280):
        p=browser.new_page(viewport={"width":width,"height":920})
        p.route('http://bench/',lambda r:r.fulfill(content_type='text/html',body=html))
        p.route('http://bench/state',lambda r:r.fulfill(json={'status':'Idle','values':[3,40,12,80,6,50]}))
        def save(r):
            assert r.request.headers['x-lab']=='1'
            assert r.request.post_data=='t0=3&d0=0&t1=12&d1=80&t2=6&d2=50'
            r.fulfill(body="Saved until reboot")
        p.route('http://bench/recipe',save)
        p.goto("http://bench/")
        p.wait_for_function('window.loadedRecipe')
        assert p.evaluate("document.documentElement.scrollWidth<=innerWidth")
        p.fill('[name=d0]','0')
        assert p.get_attribute('#curve','d').startswith('M0 105')
        p.click('button')
        p.get_by_text("Saved until reboot").wait_for(timeout=2000)
        print(width,'PASS')
        p.close()
    browser.close()
