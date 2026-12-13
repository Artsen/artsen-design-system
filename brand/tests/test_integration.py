"""Browser regression checks for v0.5.3 integration; no network required.
Run with Python Playwright and Chromium (ARTSEN_CHROMIUM or installed browser).
This tests actual computed CSS; it is not a complete accessibility/state audit.
"""
from pathlib import Path
import itertools, json, math, os, re, shutil
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
M=json.loads((ROOT/'artsen.tokens.json').read_text())
TOKENS=sorted(set(M['primitives'])|set(M['shared'])|set(M['themes']['light']))
THEMES=['light','dark','slate']; DENSITIES=['standard','compact','expressive']
MODES=list(itertools.product(THEMES,DENSITIES))
COMP=(ROOT/'artsen.components.css').read_text()
FULL=(ROOT/'artsen.tokens.css').read_text(); SCOPED=(ROOT/'artsen.tokens.scoped.css').read_text()
RESULTS={'nested_mode_pairs':0,'host_isolation':0,'button_states':0,'keyboard':0,'media_scope':0,'forced_colors':0,'scope_defaults':0}

def document(css,body,attrs='',host=''):
    return f'<!doctype html><html lang="en" {attrs}><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>{host}\n{css}\n{COMP}</style><body>{body}</body></html>'

def state(page,selector):
    return page.locator(selector).evaluate('''el=>{const s=getComputedStyle(el);let b=s.backgroundColor;for(let n=el.parentElement;b==='rgba(0, 0, 0, 0)'&&n;n=n.parentElement)b=getComputedStyle(n).backgroundColor;return {ink:s.color,bg:b,ownBg:s.backgroundColor,outline:s.outlineStyle,outlineWidth:s.outlineWidth,display:s.display,scheme:s.colorScheme,font:s.fontSize,opacity:s.opacity,decoration:s.textDecorationLine,cursor:s.cursor}}''')

def token_values(page,selector):
    return page.locator(selector).evaluate('(el,keys)=>{const s=getComputedStyle(el);return keys.map(k=>s.getPropertyValue("--ad-"+k).trim())}',TOKENS)

def rgba(s):
    a=[float(x) for x in re.findall(r'[\d.]+',s)]; assert len(a) in (3,4),s
    assert len(a)==3 or a[3]==1,s
    return a[:3]

def contrast(a,b):
    def luminance(x):
        v=[i/255 for i in rgba(x)];return sum(k*(c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4) for k,c in zip((.2126,.7152,.0722),v))
    x,y=sorted([luminance(a),luminance(b)]);return (y+.05)/(x+.05)

def mode(t,d): return f'data-theme="{t}" data-density="{d}"'
def scope(id,t,d,body='Sample',extra=''): return f'<section id="{id}" class="ad-root {extra}" data-ad-scope {mode(t,d)}>{body}</section>'

with sync_playwright() as w:
    path=os.getenv('ARTSEN_CHROMIUM') or shutil.which('chromium') or shutil.which('google-chrome')
    b=w.chromium.launch(executable_path=path,headless=True,args=['--no-sandbox']) if path else w.chromium.launch(headless=True)
    page=b.new_page(viewport={'width':1024,'height':900},reduced_motion='reduce')
    RESULTS['browser']=b.version
    # Compare every named resolved token in each explicit child to the same isolated document-root mode.
    for width in (390,1024):
        page.set_viewport_size({'width':width,'height':900})
        refs={}
        for t,d in MODES:
            page.set_content(document(FULL,'<main class="ad-root" id="reference">Reference</main>',mode(t,d)))
            refs[(t,d)]=token_values(page,'#reference')
            assert all(refs[(t,d)]), (t,d,'empty token')
        for css in (FULL,SCOPED):
            for outer_t,outer_d in MODES:
                children=''.join(scope(f'child{i}',t,d) for i,(t,d) in enumerate(MODES))
                page.set_content(document(css,scope('parent',outer_t,outer_d,children)))
                assert token_values(page,'#parent')==refs[(outer_t,outer_d)]
                for i,pair in enumerate(MODES):
                    actual=token_values(page,f'#child{i}');want=refs[pair]
                    assert actual==want,(width,outer_t,outer_d,pair,[(k,a,e) for k,a,e in zip(TOKENS,actual,want) if a!=e][:4])
                    RESULTS['nested_mode_pairs']+=1
            page.set_content(document(css,scope('parent','slate','compact','<article class="ad-root" id="default" data-ad-scope>Default</article>')))
            assert token_values(page,'#default')==refs[('light','standard')]; RESULTS['scope_defaults']+=1
    # Host outside an opted-in boundary: root tokens/scheme and ordinary elements unaffected.
    host='html{color-scheme:dark} body{font-family:serif;color:#eeddbb;background:#201e24} h1{font-size:31px;margin:13px} a{color:#ddbbee} input{border:3px solid #ccbbaa} .host-block{display:block;padding:7px}'
    outside='<header id="host" class="host-block ad-stack"><h1 id="host-title">Host title</h1><a id="host-link" href="#other">Host link</a><input id="host-input" value="host"><div id="host-rail" class="ad-workspace" data-collapsed="true">Host layout</div></header>'
    for width in (390,1024):
        page.set_viewport_size({'width':width,'height':900})
        page.set_content(f'<!doctype html><style>{host}</style><body>{outside}</body>')
        selectors=['html','body','#host','#host-title','#host-link','#host-input','#host-rail']
        before=[state(page,s) for s in selectors]
        page.set_content(document(SCOPED,outside+scope('island','light','compact','<div id="stack" class="ad-stack">Artsen layout</div>'),host=host))
        assert [state(page,s) for s in selectors]==before
        assert not any(token_values(page,'html'));assert not any(token_values(page,'#host'))
        assert state(page,'#stack')['display']=='grid';RESULTS['host_isolation']+=1
    # Variant contrast, default/hover/active/focus states in three themes and two element types.
    # Reduced motion prevents intermediate transition colors affecting sampled state.
    page.set_viewport_size({'width':1024,'height':900})
    variants=['primary','secondary','signal','danger']
    for t in THEMES:
        for variant,kind in itertools.product(variants,['button','a']):
            cl='ad-button'+(' ad-button--'+variant if variant!='primary' else '')
            action=f'<a id="target" class="{cl}" href="#destination">Action</a>' if kind=='a' else f'<button id="target" class="{cl}" type="button">Action</button>'
            page.set_content(document(FULL,'<main class="ad-root"><button id="first">First</button> '+action+' <a id="prose" href="#destination">Ordinary link</a><p id="destination">Destination</p></main>',mode(t,'standard')))
            page.mouse.move(1000,850)
            normal=state(page,'#target');assert normal['decoration']=='none'
            assert contrast(normal['ink'],normal['bg'])>=4.5,(t,variant,kind,normal)
            RESULTS['button_states']+=1
            page.locator('#target').hover();hover=state(page,'#target')
            assert hover['ink']==normal['ink'] and contrast(hover['ink'],hover['bg'])>=4.5,(t,variant,kind,'hover',hover,normal)
            RESULTS['button_states']+=1
            page.mouse.down();active=state(page,'#target');assert active['ink']==normal['ink'] and contrast(active['ink'],active['bg'])>=4.5,(t,variant,kind,'active',active)
            RESULTS['button_states']+=1;page.mouse.up();page.mouse.move(1000,850)
            page.locator('#first').focus();page.keyboard.press('Tab');assert page.locator('#target').evaluate('el=>el===document.activeElement')
            focus=state(page,'#target');assert focus['outline']=='solid' and float(focus['outlineWidth'][:-2])>=2 and contrast(focus['ink'],focus['bg'])>=4.5,(t,variant,kind,focus)
            RESULTS['button_states']+=1;RESULTS['keyboard']+=1
            assert state(page,'#prose')['decoration']=='underline'
        page.set_content(document(FULL,'<main class="ad-root"><button id="disabled" disabled class="ad-button">Unavailable</button><button id="next">Next</button></main>',mode(t,'standard')))
        assert state(page,'#disabled')['cursor']=='not-allowed';assert float(state(page,'#disabled')['opacity'])<1;page.keyboard.press('Tab');assert page.locator('#next').evaluate('e=>e===document.activeElement');RESULTS['keyboard']+=1
    # Coarse pointer, reduced-motion and print values rebind at every boundary.
    touch=b.new_page(viewport={'width':390,'height':844},has_touch=True,is_mobile=True,reduced_motion='reduce')
    for css in (FULL,SCOPED):
        touch.set_content(document(css,scope('outer','dark','expressive',scope('inner','slate','compact','<button id="touch-btn" class="ad-button">Touch</button>'))))
        assert touch.evaluate('matchMedia("(pointer: coarse)").matches')
        for id in ('#outer','#inner'):
            s=touch.locator(id).evaluate('e=>[getComputedStyle(e).getPropertyValue("--ad-time-normal").trim(),getComputedStyle(e).getPropertyValue("--ad-role-canvas").trim()]')
            assert s[0]=='0ms';RESULTS['media_scope']+=1
        assert touch.locator('#touch-btn').evaluate('e=>getComputedStyle(e).minHeight')=='44px';RESULTS['media_scope']+=1
        touch.emulate_media(media='print')
        for id in ('#outer','#inner'):
            assert state(touch,id)['scheme']=='light'; assert touch.locator(id).evaluate('e=>getComputedStyle(e).getPropertyValue("--ad-role-ink").trim()')=='#181916';RESULTS['media_scope']+=1
        touch.emulate_media(media='screen')
    touch.close()
    page.emulate_media(forced_colors='active')
    for t in THEMES:
        page.set_content(document(FULL,'<main class="ad-root"><button id="button" class="ad-button">Action</button><a class="ad-rail-item" id="selected" aria-current="page" href="#main">Current page</a><p id="main">Main</p></main>',mode(t,'standard')))
        assert page.evaluate('matchMedia("(forced-colors: active)").matches')
        page.keyboard.press('Tab');assert page.locator('#button').evaluate('e=>e===document.activeElement');assert state(page,'#button')['outline']=='solid'
        values=page.locator('#selected').evaluate('e=>{let s=getComputedStyle(e);return [s.borderInlineStartColor,s.borderInlineStartWidth,s.borderInlineStartStyle,s.backgroundColor]}')
        assert values[0]!=values[3] and float(values[1][:-2])>=2 and values[2]=='solid',values
        RESULTS['forced_colors']+=1
    page.close();b.close()
print(json.dumps(RESULTS,indent=2))
(ROOT/'tests'/'INTEGRATION-RESULTS.json').write_text(json.dumps(RESULTS,indent=2)+'\n')
