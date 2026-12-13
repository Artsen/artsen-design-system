from playwright.sync_api import sync_playwright
from pathlib import Path
p=Path(__file__).resolve().parent
log=[]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=__import__('os').environ.get('ARTSEN_CHROMIUM','/usr/bin/chromium'),headless=True,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1440,'height':960},color_scheme='light',accept_downloads=True)
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content((p/'specimen.html').read_text(),wait_until='load')
 assert page.locator('#source').text_content()==(p/'artsen.tokens.css').read_text()
 for theme in ['light','dark','slate']:
  page.locator('#theme').select_option(theme)
  for density in ['standard','compact','expressive']:
   page.locator('#density').select_option(density)
   for width in [320,390,768,1024,1440]:
    page.set_viewport_size({'width':width,'height':960})
    vals=page.evaluate('''()=>({width:document.documentElement.clientWidth,scroll:document.documentElement.scrollWidth,bg:getComputedStyle(document.body).backgroundColor,body:getComputedStyle(document.body).fontSize,button:getComputedStyle(document.querySelector('button')).minHeight,root:getComputedStyle(document.documentElement).getPropertyValue('--ad-semantic-control-height').trim()})''')
    assert vals['scroll']<=vals['width'], (theme,density,width,vals)
    assert vals['body']=={'standard':'16px','compact':'14px','expressive':'18px'}[density],vals
    assert vals['bg']=={'light':'rgb(243, 240, 232)','dark':'rgb(24, 25, 22)','slate':'rgb(8, 10, 18)'}[theme],vals
    assert vals['root']=={'standard':'2.75rem','compact':'2rem','expressive':'3.25rem'}[density],vals
    log.append(f'{theme}/{density}/{width}: PASS, {vals}')
 page.locator('#theme').select_option('light');page.locator('#density').select_option('standard');page.set_viewport_size({'width':1440,'height':960});page.evaluate('window.scrollTo(0,0)');page.wait_for_timeout(220);page.screenshot(path=str(p/'previews/paper.png'))
 page.locator('#theme').select_option('dark');page.evaluate('window.scrollTo(0,0)');page.wait_for_timeout(220);page.screenshot(path=str(p/'previews/carbon.png'))
 assert page.locator('#bad').evaluate('(el)=>getComputedStyle(el).borderColor')=='rgb(245, 160, 169)';page.locator('#atoms').scroll_into_view_if_needed();page.screenshot(path=str(p/'previews/atoms.png'))
 page.locator('button[data-demo="Primary action"]').click();assert 'acknowledged' in page.locator('#action-result').text_content()
 page.locator('#project').fill('Specimen test');page.locator('button[type=submit]').click();assert 'Specimen test' in page.locator('#form-status').text_content()
 page.locator('button[type=reset]').click();assert not page.locator('#project').input_value()
 page.locator('#filter').fill('Verified');assert '1 record shown' in page.locator('#filter-result').text_content();assert page.locator('#records tr:visible').count()==1
 page.locator('#filter').fill('zzzz');assert 'No matching records' in page.locator('#filter-result').text_content()
 with page.expect_download() as d:page.locator('#export').click()
 assert Path(d.value.path()).read_text()==(p/'artsen.tokens.css').read_text()
 page.emulate_media(reduced_motion='reduce');assert page.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--ad-time-normal').trim()")=='0ms'
 page.locator('#theme').select_option('slate');page.evaluate('window.scrollTo(0,0)');page.screenshot(path=str(p/'previews/slate.png'));page.locator('#rail-toggle').click();assert page.locator('#rail-workspace').get_attribute('data-collapsed')=='true'
 page.locator('[data-view="graph"]').click();assert page.locator('#view-graph').is_visible()
 page.locator('[data-view="search"]').click();assert page.locator('#view-search').is_visible()
 page.locator('#rail-query').fill('provenance');assert page.locator('#rail-papers article:visible').count()==1
 page.locator('#rail-toggle').click();assert page.locator('#rail-workspace').get_attribute('data-collapsed')=='false'
 page.set_viewport_size({'width':390,'height':844});page.locator('#rail-toggle').click();assert not page.locator('#rail-items').is_visible();page.locator('#rail-toggle').click();assert page.locator('#rail-items').is_visible()
 log.append('Rail view switching, filter, desktop collapse and mobile disclosure: PASS')
 page.close(); touch=b.new_page(viewport={'width':390,'height':844},has_touch=True,is_mobile=True);touch.set_content((p/'specimen.html').read_text(),wait_until='load');touch.locator('#density').select_option('compact');assert touch.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--ad-semantic-control-height').trim()")=='2.75rem';touch.close()
 assert not errors,errors
 b.close()
(p/'VALIDATION.txt').write_text('Chromium browser smoke checks, v0.5.3 typography release, December 2026\n45 theme × density × viewport checks; zero page-level horizontal overflow; verified computed background, body size, and control token.\nInteractive action, form submit/reset, filter (match/empty), CSS export byte equality, reduced motion and coarse pointer verified. No page errors.\nNot a comprehensive accessibility audit. Screen reader, forced colors, visual typeface proof, native platforms and full component state matrix remain untested.\n\n'+'\n'.join(log)+'\n')
print('PASS',sum('/' in x and ': PASS,' in x for x in log),'viewport combinations plus interactions')
