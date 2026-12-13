"""Verify the example and regenerate the self-contained scope preview (fallback fonts permitted)."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import os, shutil
p=Path(__file__).resolve().parents[1]; (p/'previews').mkdir(exist_ok=True); h=(p/'examples/embedded.html').read_text()
for rel,name in [('../artsen.tokens.scoped.css','artsen.tokens.scoped.css'),('../artsen.components.css','artsen.components.css')]: h=h.replace(f'<link rel="stylesheet" href="{rel}">','<style>'+ (p/name).read_text()+'</style>')
with sync_playwright() as w:
 binary=os.environ.get('ARTSEN_CHROMIUM') or shutil.which('chromium') or shutil.which('google-chrome'); b=w.chromium.launch(executable_path=binary,args=['--no-sandbox']) if binary else w.chromium.launch();page=b.new_page(viewport={'width':1440,'height':960});page.set_content(h);base=page.locator('#reading').evaluate('e=>getComputedStyle(e).backgroundColor');outer=page.locator('#workspace').evaluate('e=>getComputedStyle(e).backgroundColor');assert base=='rgb(243, 240, 232)' and outer=='rgb(8, 10, 18)';page.screenshot(path=str(p/'previews/embedded-desktop.png'));n=0
 for width in (320,390,768,1024,1440):
  page.set_viewport_size({'width':width,'height':900})
  for t in ('dark','slate','light'):
   page.locator('#workspace-theme').select_option(t)
   assert page.locator('#reading').evaluate('e=>getComputedStyle(e).backgroundColor')==base
   for d in ('standard','compact','expressive'):
    page.locator('#workspace-density').select_option(d)
    assert page.locator('#reading').evaluate('e=>getComputedStyle(e).fontSize')=='16px'
    assert page.evaluate('document.documentElement.scrollWidth<=document.documentElement.clientWidth'),(width,t,d);n+=1
  page.locator('#workspace-theme').select_option('slate');page.locator('#workspace-density').select_option('compact')
 page.locator('#reading-theme').select_option('dark');assert page.locator('#workspace').evaluate('e=>getComputedStyle(e).backgroundColor')==outer;page.locator('#reading-density').select_option('expressive');assert page.locator('#reading').evaluate('e=>getComputedStyle(e).fontSize')=='18px';assert page.locator('#workspace').evaluate('e=>getComputedStyle(e).fontSize')=='14px';page.locator('#reading-theme').select_option('light');page.locator('#reading-density').select_option('standard');page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(p/'previews/embedded-mobile.png'),full_page=True);b.close();print('PASS: '+str(n)+' embedding demo viewport/mode checks and child independence')
(p/'scope-preview.html').write_text(h)
