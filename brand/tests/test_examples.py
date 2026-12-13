from pathlib import Path
import os
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parents[1];log=[]
def document(name):
 h=(p/'examples'/f'{name}.html').read_text()
 for rel,path in [('../artsen.tokens.css',p/'artsen.tokens.css'),('../artsen.components.css',p/'artsen.components.css'),('reference.css',p/'examples/reference.css')]:
  link=f'<link rel="stylesheet" href="{rel}">';assert link in h;h=h.replace(link,'<style>'+path.read_text()+'</style>')
 return h
with sync_playwright() as w:
 browser=w.chromium.launch(executable_path=os.environ.get('ARTSEN_CHROMIUM','/usr/bin/chromium'),headless=True,args=['--no-sandbox'])
 for name in ['studio','research','workbench']:
  page=browser.new_page(viewport={'width':1440,'height':960});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(document(name),wait_until='load')
  page.screenshot(path=str(p/'previews'/f'{name}-desktop.png'),full_page=False)
  assert page.locator('.project-kicker').count()<=1
  assert all(__import__('re').fullmatch(r'R-\d+',t.strip()) for t in page.locator('.ad-index').all_text_contents()),name
  assert page.evaluate("getComputedStyle(document.querySelector('.ad-index') || document.body).textTransform")!='uppercase' 
  # Exercise full matrix per example
  for theme in ['dark','slate','light']:
   page.locator('#theme').select_option(theme)
   for density in ['standard','compact','expressive']:
    page.locator('#density').select_option(density)
    for width in [320,390,768,1024,1440]:
     page.set_viewport_size({'width':width,'height':900})
     vals=page.evaluate('''()=>({client:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth,bg:getComputedStyle(document.body).backgroundColor,body:getComputedStyle(document.body).fontSize})''')
     assert vals['scroll']<=vals['client'],(name,theme,density,width,vals)
     assert vals['bg']=={'light':'rgb(243, 240, 232)','dark':'rgb(24, 25, 22)','slate':'rgb(8, 10, 18)'}[theme],vals
     assert all(float(x.rstrip('px'))>=14 for x in page.locator('.project-settings label').evaluate_all('(els)=>els.map(e=>getComputedStyle(e).fontSize)'))
     assert vals['body']=={'standard':'16px','compact':'14px','expressive':'18px'}[density],vals
     log.append(f'{name}/{theme}/{density}/{width}: PASS')
  theme,density={'studio':('dark','expressive'),'research':('light','standard'),'workbench':('slate','compact')}[name];page.locator('#theme').select_option(theme);page.locator('#density').select_option(density);page.set_viewport_size({'width':390,'height':844});page.evaluate('window.scrollTo(0,0)');page.screenshot(path=str(p/'previews'/f'{name}-mobile.png'),full_page=False)
  if name=='studio':
   assert page.locator('#work').is_visible();assert page.get_by_role('link',name='Explore Site Ledger').get_attribute('href')=='https://github.com/Artsen/site-ledger'
   assert all(href.startswith(('https://github.com/Artsen/site-ledger','https://github.com/Artsen/web-video-optimizer')) for href in page.locator('a[href^="https://github.com/"]').evaluate_all('(els)=>els.map(e=>e.getAttribute("href"))'))
   assert page.locator('.ledger-mobile').is_visible() and not page.locator('.ledger-map').is_visible()
   page.set_viewport_size({'width':1440,'height':960});assert page.locator('.ledger-map').is_visible();assert page.locator('.ledger-map .signal-node').count()==1
   assert page.locator('.ledger-map svg').get_attribute('aria-labelledby')
   assert page.locator('.evidence-node').count()==len(page.locator('.ledger-channels li').all())
   assert page.locator('.ledger-frame').count()==0
   assert page.locator('.signal-spoke[data-relationship=derived]').count()==1
   assert page.locator('.signal-node').evaluate('(e)=>e.getBBox().y')>max(page.locator('.evidence-node').evaluate_all('(els)=>els.map(e=>e.getBBox().y+e.getBBox().height)'))
   assert 'derived from retained evidence' in page.locator('.ledger-map svg').text_content()
   assert all(t.strip() for t in page.locator('.project-process li p').all_text_contents())
  if name=='research':
   assert page.locator('.paper-meta dt').count()>0;assert all(page.locator(href).count()==1 for href in page.locator('a[href^="#ref-"]').evaluate_all('(els)=>els.map(e=>e.getAttribute("href"))'));assert page.locator('path[style*="graph-edge-dash-uncertain"]').count()>0;page.get_by_role('link',name='Method').click();assert page.evaluate('location.hash')=='#method';page.evaluate('window.print=()=>window.printCalled=true');page.locator('#print').click();assert page.evaluate('window.printCalled')
  if name=='workbench':
   page.set_viewport_size({'width':1440,'height':900});total=page.locator('.record').count();assert total==page.locator('.record .ad-status').count();assert total==page.locator('#view-library tbody tr').count();page.locator('#query').fill('provenance');assert page.locator('.record:visible').count()==1;assert page.locator('#selected-id').text_content().startswith('R-002');assert page.locator('#selected-title').text_content()=='Provenance in research workflows';assert 'ad-status--warning' in page.locator('#selected-status').get_attribute('class');assert page.locator('#selected-status').text_content()=='Needs review';assert page.locator('dialog').count()==0;page.locator('#query').fill('nothing-matches');assert page.locator('#empty').is_visible() and not page.locator('.inspector').is_visible();page.locator('#clear-query').click();assert page.locator('#query').input_value()=='' and page.locator('.record:visible').count()==total and page.locator('.inspector').is_visible();page.locator('#rail-toggle').click();assert page.locator('#main').get_attribute('data-collapsed')=='true';page.locator('[data-view="library"]').click();assert page.locator('#view-library').is_visible();page.locator('[data-view="graph"]').click();assert page.locator('#view-graph').is_visible();page.screenshot(path=str(p/'previews'/'workbench-relationships.png'));page.locator('[data-view="search"]').click();page.set_viewport_size({'width':390,'height':844});assert not page.locator('#rail-items').is_visible();page.locator('#rail-toggle').click();assert page.locator('#rail-items').is_visible()
  page.locator('#theme').select_option('dark');page.emulate_media(media='print');assert page.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--ad-role-ink').trim()")== 'var(--ad-color-carbon-900)' or page.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--ad-role-ink').trim()")== '#181916';page.emulate_media(media='screen');page.emulate_media(reduced_motion='reduce');assert page.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--ad-time-normal').trim()")=='0ms';assert not errors,errors;page.close()
 browser.close()
(p/'tests'/'EXAMPLE-RESULTS.txt').write_text('135 example/theme/density/viewport combinations; checked page overflow, computed canvas and body size. All passed.\nStudio public-only GitHub targets, responsive evidence map with distinct derived output outside evidence lattice and no perimeter edges, content-bearing process steps, publication metadata and citation anchors, uncertain edge, 14px labels, status variants, anchor navigation, print invocation (stub), record filtering, empty state, selection and explicit clear, desktop rail collapse, mobile disclosure, view switching print Paper-role override and reduced motion passed. No JavaScript page errors.\n'+ '\n'.join(log)+'\n')
print(f'PASS: {len(log)} example layout combinations + selected interactions')
