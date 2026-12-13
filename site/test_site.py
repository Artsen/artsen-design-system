"""Smoke-check the built documentation with a browser and exact local assets."""
from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlsplit, unquote
import mimetypes, os, shutil, json, hashlib, re, base64
BASE = Path(__file__).resolve().parents[1] / 'site-build'
PAGES = ['index','start','foundations','components','tokens','patterns','standards','agents','validation','releases']
with sync_playwright() as w:
    browser = w.chromium.launch(executable_path=os.environ.get('ARTSEN_CHROMIUM') or shutil.which('chromium') or w.chromium.executable_path, headless=True, args=['--no-sandbox'])
    page = browser.new_page(viewport={'width':1440,'height':900})
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    def route(r):
        u = urlsplit(r.request.url)
        if u.hostname != 'brand.test': return r.abort()
        path = (BASE / (unquote(u.path).lstrip('/') or 'index.html')).resolve()
        if path.is_relative_to(BASE) and path.is_file():
            r.fulfill(status=200,body=path.read_bytes(),content_type=mimetypes.guess_type(path.name)[0] or 'application/octet-stream')
        else: r.fulfill(status=404,body='Not found')
    page.route('**/*',route)
    def load(filename):
        if not os.getenv('ARTSEN_INLINE_TEST'):
            page.goto(f'https://brand.test/{filename}.html',wait_until='load'); return
        # Inline exact local files when the sandbox prohibits browser navigation.
        html=(BASE / (filename+'.html')).read_text()
        def css(m):
            path=BASE/m.group(1).lstrip('/')
            return '<style>'+re.sub(r'@import[^;]*;', '',path.read_text())+'</style>'
        html=re.sub(r'<link rel="stylesheet" href="(/[^"]+)">',css,html)
        def script(m):
            source=(BASE/m.group(1).lstrip('/')).read_text()
            data=(BASE/'data/token-index.json').read_text()
            return '<script>window.addEventListener("DOMContentLoaded",()=>{window.fetch=async()=>({ok:true,json:async()=>'+data+'});'+source+'});</script>'
        html=re.sub(r'<script src="(/[^"]+)" defer></script>',script,html)
        def img(m):
            path=BASE/m.group(1).lstrip('/')
            if not path.is_file(): return m.group(0)
            return 'src="data:'+(mimetypes.guess_type(path.name)[0] or 'application/octet-stream')+';base64,'+base64.b64encode(path.read_bytes()).decode()+'"'
        html=re.sub(r'src="(/[^"]+)"',img,html)
        page.set_content(html,wait_until='load')
    count=0
    for filename in PAGES:
        load(filename)
        if filename=='tokens': page.wait_for_function("document.querySelector('#token-count').textContent==='495 of 495 tokens'")
        for theme in ['dark','slate','light']:
            page.locator('#site-theme').select_option(theme)
            for density in ['standard','compact','expressive']:
                page.locator('#site-density').select_option(density)
                for width in [320,390,768,1024,1440]:
                    page.set_viewport_size({'width':width,'height':900})
                    dim=page.evaluate('''()=>({w:document.documentElement.clientWidth,s:document.documentElement.scrollWidth})''')
                    assert dim['s']<=dim['w'], (filename,theme,density,width,dim)
                    count+=1
        page.locator('#site-theme').select_option('dark');page.locator('#site-density').select_option('standard')
        page.set_viewport_size({'width':1440,'height':900});page.evaluate('scrollTo(0,0)')
        if os.getenv('ARTSEN_SCREENSHOTS') and filename in ['index','tokens','components','foundations']:
            page.screenshot(path=str(Path(os.environ['ARTSEN_SCREENSHOTS'])/f'artsen-docs-{filename}.png'))
        print('PASS',filename,flush=True)
    load('tokens');page.wait_for_function("document.querySelector('#token-count').textContent==='495 of 495 tokens'")
    page.locator('#token-query').fill('role-canvas');assert page.locator('#token-rows tr').filter(has=page.locator('td:first-child code:text-is("--ad-role-canvas")')).count()==1
    assert '#181916' in page.locator('#token-rows').text_content()
    page.locator('#site-theme').select_option('light');assert '#F3F0E8' in page.locator('#token-rows').text_content()
    page.locator('#token-query').fill('zz-no-token');assert page.locator('#token-empty').is_visible()
    page.locator('#token-clear').click();assert page.locator('#token-rows tr').count()==495
    page.locator('#token-group').select_option(index=1);assert 0<page.locator('#token-rows tr').count()<495
    load('components');page.locator('[data-demo-action]').first.click();assert 'Primary selected' in page.locator('#demo-action-status').text_content()
    page.locator('#demo-open').click();assert page.locator('#demo-dialog').is_visible();page.keyboard.press('Escape');assert not page.locator('#demo-dialog').is_visible()
    page.locator('#sample-name').fill('Example');page.locator('#demo-form button[type=submit]').click();assert 'validated' in page.locator('#form-status').text_content()
    page.set_viewport_size({'width':390,'height':844});assert not page.locator('#site-navigation').is_visible();page.locator('#site-nav-toggle').click();assert page.locator('#site-navigation').is_visible()
    assert not errors, errors
    print(f'PASS: {count} responsive combinations and navigation, token filter/theme, buttons, form and modal interaction.',flush=True)
    browser.close()
