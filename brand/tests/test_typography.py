"""Verify chosen families, authentic SVGs, and failure-safe preview behavior without network."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json, re, hashlib, shutil
p=Path(__file__).resolve().parents[1];m=json.loads((p/'artsen.tokens.json').read_text());assert m['primitives']['font-display'].startswith('"Montserrat"');assert m['primitives']['font-sans'].startswith('"Open Sans"');assert m['primitives']['font-icon']=='"Material Symbols Sharp"';assert all(m['shared']['type-'+r+'-family']=='var(--ad-font-display)' for r in ['display','h1','h2','h3','h4'])
for n,sha in re.findall(r'- \[([^\]]+)\]\([^\n]+\) — `([a-f0-9]{40})`',(p/'assets/icons/README.md').read_text()):
 data=(p/'assets/icons'/f'{n}.svg').read_bytes();assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==sha
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=__import__('os').environ.get('ARTSEN_CHROMIUM') or shutil.which('chromium') or None,args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':960});page.route('https://**/*',lambda r:r.abort());page.set_content((p/'typography-google.html').read_text());n=0
 assert page.locator('#display').evaluate('e=>getComputedStyle(e).fontFamily').startswith('Montserrat');assert page.locator('body').evaluate('e=>getComputedStyle(e).fontFamily').startswith('"Open Sans"');assert page.locator('#reading').evaluate('e=>getComputedStyle(e).fontFamily').startswith('"Source Serif 4"')
 assert page.locator('.icon-list svg').count()==7
 for t in ['dark','slate','light']:
  page.locator('#theme').select_option(t)
  for d in ['standard','compact','expressive']:
   page.locator('#density').select_option(d)
   for width in [320,390,768,1024,1440]:
    page.set_viewport_size({'width':width,'height':960});assert page.evaluate('document.documentElement.scrollWidth<=document.documentElement.clientWidth'),(t,d,width);n+=1
    assert page.locator('.icon-list svg').evaluate_all('(es)=>es.every(e=>getComputedStyle(e).fill===getComputedStyle(e).color&&getComputedStyle(e).stroke==="none"&&e.getBoundingClientRect().width>0)')
 page.locator('#theme').select_option('dark');page.locator('#density').select_option('standard');page.set_viewport_size({'width':1440,'height':960});page.screenshot(path=str(p/'previews'/'typography-desktop.png'),full_page=True)
 page.locator('#load-fonts').click();page.wait_for_function('document.getElementById("load-status").textContent.startsWith("0 of 4")',timeout=20000);assert page.locator('.icon-list svg:visible').count()==7
 page.set_content('<style>'+ (p/'artsen.tokens.css').read_text()+(p/'artsen.components.css').read_text()+'</style><body class="ad-root"><button class="ad-button"><span class="ad-material-symbol" aria-hidden="true">search</span>Search</button></body>');assert page.locator('.ad-material-symbol').evaluate('e=>getComputedStyle(e).visibility')=='hidden';assert page.get_by_role('button',name='Search').count()==1;b.close()
print(f'PASS: {n} typography preview layouts; 7 upstream SVGs, currentColor, failure-safe labels and hidden unverified ligature; no hosted font success claimed.')
