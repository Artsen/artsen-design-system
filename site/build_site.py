"""Build the public documentation from the pinned Artsen contract. Python 3.10+.
No deployment, credentials, or network requests. Output: site-build/ (generated).
"""
from pathlib import Path
import html, json, re, shutil, sys
from urllib.parse import urljoin
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
BRAND = ROOT / 'brand'
OUT = ROOT / 'site-build'
SRC = ROOT / 'site'
REPO = 'https://github.com/Artsen/artsen-design-system'
HOST = 'https://brand.artsendesign.com'
PROFILE = json.loads((BRAND/'brand-profile.json').read_text())
MANIFEST = json.loads((BRAND/'artsen.tokens.json').read_text())
VERSION = '0.5.5'
E = html.escape

NAV = [('Start', [('index.html','Overview'),('start.html','Quick start')]),
       ('Design', [('foundations.html','Foundations'),('components.html','Components'),('tokens.html','Token explorer'),('patterns.html','Page patterns'),('john-crafts.html','John Crafts'),('standards.html','Brand standards')]),
       ('Build and review', [('agents.html','Agent skills'),('validation.html','Validation'),('releases.html','Releases')])]

def icon(name):
    source = (BRAND/'assets/icons'/f'{name}.svg').read_text()
    path = re.search(r'<path\b[^>]*/>',source).group()
    return f'<svg viewBox="0 -960 960 960" fill="currentColor" aria-hidden="true" focusable="false" width="24" height="24">{path}</svg>'


def write(path,content):
    target=OUT/path;target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(content,encoding='utf-8',newline='\n')


def nav(current):
    return ''.join('<div class="nav-group"><p class="ad-caption">'+E(label)+'</p>'+''.join(
        f'<a class="ad-rail-item" href="/{file}"'+(' aria-current="page"' if file==current else '')+'>'+E(text)+'</a>'
        for file,text in links)+'</div>' for label,links in NAV)


def select(id, label, values):
    return f'<label class="ad-label" for="site-{id}">{E(label)} <select class="ad-input" id="site-{id}">'+''.join(f'<option value="{v}">{E(n)}</option>' for v,n in values)+'</select></label>'


def page(path,title,desc,content, optional_fonts=False):
    extra=''
    if optional_fonts:
        extra='<link rel="stylesheet" href="/brand/artsen.fonts.editorial.google.css"><link rel="stylesheet" href="/brand/artsen.fonts.mono.google.css">'
    canonical = '/' if path=='index.html' else '/'+path
    write(path,f'''<!doctype html>
<html lang="en" data-theme="dark" data-density="standard"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{E(title)} | Artsen Design System</title><meta name="description" content="{E(desc,quote=True)}"><link rel="canonical" href="{HOST+canonical}"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="/brand/artsen.fonts.google.css">{extra}<link rel="stylesheet" href="/brand/artsen.tokens.css"><link rel="stylesheet" href="/brand/artsen.components.css"><link rel="stylesheet" href="/site.css"><script src="/site.js" defer></script></head>
<body class="ad-root"><a class="ad-skip" href="#main">Skip to main content</a><header class="site-top"><div class="ad-stack"><a href="/" class="site-title">Artsen Design System</a><p class="ad-caption">Design contract {PROFILE['version']} · public preview</p></div><div class="site-controls">{select('theme','Theme',[('dark','Carbon'),('slate','Slate'),('light','Paper')])}{select('density','Density',[('standard','Standard'),('compact','Compact'),('expressive','Expressive')])}<a class="ad-button ad-button--secondary" href="{REPO}">GitHub</a></div></header>
<div class="site-layout"><aside class="site-nav"><div class="site-nav-title"><strong>Documentation</strong><button type="button" class="ad-button ad-button--secondary" id="site-nav-toggle" aria-controls="site-navigation">Contents</button></div><nav id="site-navigation" aria-label="Documentation">{nav(path)}</nav></aside><main class="site-main" id="main" tabindex="-1">{content}<p id="site-feedback" class="ad-caption" role="status" aria-live="polite"></p></main></div>
<footer class="site-footer"><p class="ad-caption">Artsen Design · Design contract {PROFILE['version']} · distribution {VERSION}</p><div class="ad-row"><a href="{REPO}/blob/main/LICENSE">License</a><a href="{REPO}/blob/main/NOTICE.md">Attribution</a><a href="{REPO}/issues">Report an issue</a></div></footer>
<dialog id="copy-dialog" aria-labelledby="copy-heading"><form method="dialog" class="ad-stack"><h2 id="copy-heading">Copy text</h2><p>Clipboard access is unavailable. Select and copy the text below.</p><div id="copy-content"></div><button class="ad-button ad-button--secondary">Close</button></form></dialog></body></html>''')


def intro(title,description):
    return f'<header class="page-intro ad-stack"><h1>{E(title)}</h1><p class="ad-lead">{E(description)}</p></header>'


def code_block(id,code):
    return f'<div class="ad-stack"><pre><code id="{id}">{E(code)}</code></pre><div><button class="ad-button ad-button--secondary site-copy" type="button" data-copy-target="{id}">Copy code</button></div></div>'


def example(id,title,description,demo,source=None,note=''):
    if source is None: source=demo
    return f'<section id="{id}" class="ad-stack"><h2>{E(title)}</h2><p>{E(description)}</p><div class="specimen"><div class="specimen-live">{demo}</div><details><summary>HTML source</summary>{code_block(id+"-code",source)}</details></div>'+(f'<p class="ad-caption">{E(note)}</p>' if note else '')+'</section>'


def john_crafts_comparison():
    """Compare the site's two themes independently of the documentation theme."""
    modes = [('light', 'Paper'), ('dark', 'Carbon')]
    controls = ''.join(
        f'<label><input type="radio" name="jc-theme" value="{mode}"'
        f'{" checked" if mode == "light" else ""}> {name}</label>' for mode, name in modes
    )
    layouts = [
        ('desktop', 1440, 1425, 750, 'John’s portrait starts level with the greeting beside the introduction and AI Work Autopsy announcement.'),
        ('mobile', 390, 375, 957, 'Contact stays beside the menu. The AI Work Autopsy announcement sits between the introduction and portrait.'),
    ]
    views = []
    for mode, name in modes:
        figures = []
        for device, viewport, width, height, alt in layouts:
            image = f'john-crafts-{mode}-{device}.jpg'
            shutil.copy2(SRC/'previews'/image, OUT/'brand/previews'/image)
            figures.append(f'''<figure class="jc-{device}">
              <a href="/brand/previews/{image}" aria-label="Open full-size {name} {device} screenshot">
                <img src="/brand/previews/{image}" width="{width}" height="{height}" alt="{alt}">
              </a>
              <figcaption class="ad-caption">{device.title()} · {viewport}px</figcaption>
            </figure>''')
        views.append(f'''<div class="jc-view" data-ad-scope data-theme="{mode}" data-density="standard">
          <div class="jc-shots">{''.join(figures)}</div>
          <div class="jc-links">
            <a class="jc-action" href="https://johncrafts.com/" aria-label="Visit site at JohnCrafts.com">Visit site</a>
            <a href="https://johncrafts.com/projects/">Projects</a>
            <a href="https://johncrafts.com/writing/">Writing</a>
          </div>
        </div>''')
    return f'''<fieldset class="jc-compare">
      <legend>Homepage theme</legend>
      <div class="jc-controls">{controls}</div>
      {''.join(views)}
    </fieldset>
    <p class="ad-caption">Open either screenshot at full size. These previews use the JohnCrafts.com homepage with reduced motion. The mark and portrait are specific to John Crafts.</p>'''


def markdown_doc(file, title,desc, preview=""):
    md = MarkdownIt('commonmark',{'html':False}).enable('table')
    # Preserve source links relative to their original public repository path.
    source = file.read_text(encoding='utf-8')
    source = re.sub(r'\A# [^\n]+\n+','',source,count=1)
    rendered=md.render(source)
    base=REPO+'/blob/main/'+file.relative_to(ROOT).as_posix()
    def href(m):
        target=html.unescape(m.group(1))
        if target == 'JOHN-CRAFTS.md': return 'href="/john-crafts.html"'
        if target == 'BRAND-STANDARDS.md': return 'href="/standards.html"'
        if target.startswith(('#','http://','https://','mailto:')): return m.group(0)
        return 'href="'+E(urljoin(base,target),quote=True)+'"'
    rendered=re.sub(r'href="([^"]+)"',href,rendered)
    rendered=rendered.replace('<table>','<div class="ad-table-scroll" role="region" aria-label="Reference table" tabindex="0"><table class="ad-table">').replace('</table>','</table></div>')
    return intro(title,desc)+preview+'<article class="doc-prose">'+rendered+'</article>'


def palette():
    colors=[('Carbon','--ad-color-carbon-900','--ad-color-paper-1'),('Slate','--ad-role-graph-node-bg','--ad-color-paper-1'),('Paper','--ad-color-paper-1','--ad-color-carbon-900'),('Signal Rose','--ad-color-signal-400','--ad-color-carbon-900'),('Ether Violet','--ad-color-ether-400','--ad-color-carbon-900')]
    # Slate canvas is a primitive; select by exact canonical value, not a themed role.
    slate_key=next(k for k,v in MANIFEST['primitives'].items() if v.upper()==PROFILE['themes']['slate']['canvas'])
    colors[1]=('Slate','--ad-'+slate_key,'--ad-color-paper-1')
    return '<div class="site-palette">'+''.join(f'<div class="swatch" style="background:var({bg});color:var({fg})"><strong>{name}</strong><code>{MANIFEST["primitives"][bg[5:]]}</code></div>' for name,bg,fg in colors)+'</div>'


def build():
    if OUT.is_symlink(): raise SystemExit('Refusing to replace a symlink')
    if OUT.exists():shutil.rmtree(OUT)
    OUT.mkdir()
    for p in ('site.css','site.js','_headers','_redirects'):shutil.copy2(SRC/p,OUT/p)
    for name in ('artsen.tokens.css','artsen.tokens.scoped.css','artsen.tokens.json','artsen.components.css','artsen.colors.dtcg.json','artsen.fonts.google.css','artsen.fonts.editorial.google.css','artsen.fonts.mono.google.css','artsen.icons.google.css','specimen.html','scope-preview.html','typography-google.html','contrast-report.csv','token-reference.csv'):
        dest=OUT/'brand'/name;dest.parent.mkdir(exist_ok=True);shutil.copy2(BRAND/name,dest)
    for name in ('examples','assets'):
        shutil.copytree(BRAND/name, OUT/'brand'/name)
    for name in ('studio-desktop.png','research-desktop.png','workbench-desktop.png','embedded-desktop.png'):
        dest=OUT/'brand/previews'/name;dest.parent.mkdir(exist_ok=True);shutil.copy2(BRAND/'previews'/name,dest)
    for name in ('BRAND-STANDARDS.md','JOHN-CRAFTS.md','IMPLEMENTATION.md','TYPOGRAPHY-ICONS.md','VALIDATION.txt','FONT-PROOF.md','REVIEW-TEMPLATE.md','TOKEN-LIFECYCLE.md','ADOPTION-ROADMAP.md'):
        shutil.copy2(BRAND/name,OUT/'brand'/name)
    for name in ('LICENSE','NOTICE.md','DISTRIBUTION.md','CHANGELOG.md'):
        shutil.copy2(ROOT/name,OUT/name)
    if not (ROOT/'dist'/f'artsen-design-implement-v{VERSION}.zip').is_file():
        raise SystemExit('Run python build_agent_packages.py first')
    for p in [*sorted((ROOT/'dist').glob('*.zip')),*sorted((ROOT/'portable').glob('*.md'))]:
        dest=OUT/'downloads'/p.name;dest.parent.mkdir(exist_ok=True);shutil.copy2(p,dest)
    write('favicon.svg','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" fill="#181916"/><path d="M12 35L24 10l12 25M17 25h14" stroke="#F3F0E8" stroke-width="3" fill="none"/><circle cx="24" cy="10" r="3" fill="#FF7096"/></svg>')
    # A functional diagram of the actual architecture, rather than a decorative plate.
    diagram='''<figure class="home-diagram"><svg viewBox="0 0 380 270" role="img" aria-labelledby="system-graph-title"><title id="system-graph-title">The token manifest defines themes and shared styles. Those styles are used by examples and agent skills.</title><g fill="none" stroke="var(--ad-role-line-strong)" stroke-width="1.3"><path d="M190 57V93L90 135M190 93L290 135M90 175V204H190M290 175V204H190V222"/><path d="M158 13H222L254 68H126Z" stroke="var(--ad-role-accent-boundary)"/></g><g fill="var(--ad-role-surface)" stroke="var(--ad-role-line-strong)"><rect x="19" y="132" width="142" height="45"/><rect x="219" y="132" width="142" height="45"/><rect x="104" y="222" width="172" height="36"/></g><g font-family="var(--ad-font-sans)" font-size="14" fill="var(--ad-role-ink)" text-anchor="middle"><text x="190" y="39" font-weight="600">Tokens</text><text x="190" y="55" font-size="11">Source manifest</text><text x="90" y="158">Themes &amp; density</text><text x="290" y="158">Starter CSS</text><text x="190" y="244">Examples &amp; skills</text></g><circle cx="190" cy="93" r="4" fill="var(--ad-role-accent-boundary)"/></svg><figcaption class="ad-caption">The same values feed the CSS, reference pages and agent packages.</figcaption></figure>'''
    home=f'''<header class="home-hero"><div class="ad-stack"><h1 class="ad-display">A design system for digital craftsmanship.</h1><p class="ad-lead">Use a shared visual language for websites, research tools and publications. Build with the same tokens, typography and component rules, regardless of framework.</p><div class="ad-row"><a class="ad-button" href="/start.html">Get started</a></div></div>{diagram}</header><section class="ad-stack"><h2>Explore the system</h2><div class="home-index">'''+''.join(f'<article><a href="/{p}">{t}</a><p class="ad-muted">{d}</p></article>' for p,t,d in [('foundations.html','Foundations','Color, typography, spacing, geometry and iconography.'),('components.html','Components','Live native controls, variants and copyable HTML.'),('tokens.html','Token explorer','Search the exact canonical CSS variables and see their resolved values.'),('patterns.html','Page patterns','Compare the John Crafts portfolio, studio, publication and research workbench.'),('agents.html','Agent skills','Download implementation and read-only review skills for Claude and OpenAI.'),('validation.html','Validation','Inspect the recorded checks and outstanding release gates.')])+f'''</div></section><section class="ad-stack"><h2>Color and material</h2>{palette()}<p>Signal Rose identifies an intentional action or selection. Ether Violet is a secondary expressive color. The foundation remains neutral.</p><a href="/foundations.html">Read the foundations</a></section><section class="ad-stack"><h2>Current scope</h2><p>The source is available for controlled pilots. The starter CSS and reference behaviors are implemented; framework adapters and a larger accessible component library remain planned. The full real-font proof is open.</p><a href="/releases.html">Release history and roadmap</a></section>'''
    page('index.html','Overview','Artsen design standards, components, tokens and agent skills.',home)
    setup='''<!doctype html>
<html lang="en" data-theme="dark" data-density="standard">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="stylesheet" href="artsen.tokens.css">
  <link rel="stylesheet" href="artsen.components.css">
</head>
<body class="ad-root">
  <main class="ad-container ad-section">
    <h1>Research library</h1>
    <a class="ad-button" href="#sources">Open source list</a>
    <section id="sources"><h2>Sources</h2></section>
  </main>
</body>
</html>'''
    embed='''<article class="ad-root" data-ad-scope
         data-theme="light" data-density="standard">
  <h2>Reading pane</h2>
  <p>Paper uses its own semantic colors and density.</p>
</article>'''
    quick=intro('Quick start','Adopt the CSS without replacing your application framework.')+f'''<section class="ad-stack"><h2>1. Get the source files</h2><p>Choose a token stylesheet. Use the root-level version for a standalone Artsen page, or the scoped version for an interface inside another website. Import the starter after the tokens.</p><div class="ad-row"><a class="ad-button" href="/brand/artsen.tokens.css" download>Root tokens</a><a class="ad-button ad-button--secondary" href="/brand/artsen.tokens.scoped.css" download>Scoped tokens</a><a class="ad-button ad-button--secondary" href="/brand/artsen.components.css" download>Starter CSS</a></div><p>Pin a repository commit for reproducible adoption. Do not load both token stylesheets.</p></section><section class="ad-stack"><h2>2. Set the theme and density</h2>{code_block('setup-code',setup)}<p>Use <code>artsen.fonts.google.css</code> if your site loads the approved Google Fonts. For offline use, obtain the approved families from their official sources and retain their licenses.</p><p><a href="/brand/TYPOGRAPHY-ICONS.md">Font and icon delivery instructions</a></p></section><section class="ad-stack"><h2>3. Embed in an existing interface</h2><p>Import the scoped token stylesheet and set an explicit boundary. A nested scope can have its own theme and density.</p>{code_block('embed-code',embed)}<a href="/brand/scope-preview.html">Try the embedding example</a></section><section class="ad-stack"><h2>4. Verify the adopting project</h2><p>Test actual behavior, keyboard access, focus, contrast, reflow and font rendering. Use the review template and record checks that could not run.</p><a href="/brand/IMPLEMENTATION.md">Full implementation guide</a><a href="/agents.html">Use the implementation and review skills</a></section>'''
    page('start.html','Quick start','Import the Artsen tokens and starter CSS.',quick)
    fonts=[('Montserrat','display','Headings and display type'),('Open Sans','sans','Body copy, navigation and interface labels'),('Source Serif 4','serif','Optional long-form editorial text'),('IBM Plex Mono','mono','Optional code, identifiers and measurements')]
    typeplates=''.join(f'<div class="type-plate"><div><h3>{n}</h3><p class="ad-muted">{desc}</p></div><div style="font-family:var(--ad-font-{token})"><p class="letterforms">Aa Bb Cc 012345</p><p>Design, engineering and independent research.</p></div></div>' for n,token,desc in fonts)
    spacing=''.join(f'<div class="space-row"><code>--ad-space-{i}</code><div class="space-rule" style="width:var(--ad-space-{i})"></div></div>' for i in [4,8,12,16,24,32,48,64,80,112])
    motifs=''.join(f'<figure><img src="/brand/assets/motifs/{key}-carbon.svg" data-motif="{key}" alt="{name} construction study"><figcaption>{name}</figcaption></figure>' for key,name in [('01-order','Order'),('02-orientation','Orientation'),('03-transformation','Transformation'),('04-potential','Potential'),('05-relationship','Relationship')])
    icons=''.join(f'<figure>{icon(name)}<figcaption class="ad-caption">{E(name.replace("_"," "))}</figcaption></figure>' for name in ['search','library_books','hub','menu_open','check','close','open_in_new'])
    foundations=intro('Foundations','The approved visual contract: color, type, geometry and rhythm.')+f'''<section class="ad-stack"><h2>Color</h2>{palette()}<p>Use semantic roles for foregrounds, surfaces, actions and states. Raw Signal Rose is not a small-text color on Paper.</p><a href="/tokens.html">Inspect theme mappings</a></section><section class="ad-stack"><h2>Typography</h2>{typeplates}<div id="font-status" class="font-status ad-stack" aria-live="polite"><p>Checking requested Google Fonts…</p></div><p class="ad-caption">This loading diagnostic is not full production typeface proof. See the font proof guide for rendered-family, weight, tracking and reflow checks.</p><a href="/brand/FONT-PROOF.md">Font proof procedure</a></section><section class="ad-stack"><h2>Spacing</h2><p>The scale follows a 4px base rhythm, with smaller optical adjustments. Density changes role sizes without changing the primitives.</p>{spacing}</section><section class="ad-stack"><h2>Symbolic geometry</h2><p>Use the constructions as intentional artwork or to communicate relationships. Do not treat them as functional icons or a mandatory logo.</p><div class="motif-grid">{motifs}</div></section><section class="ad-stack"><h2>Material Symbols Sharp</h2><div class="icon-line">{icons}</div><p>These seven SVGs are from the official Google library. They inherit text color. Keep a visible label or accessible control name for each action.</p><a href="/brand/TYPOGRAPHY-ICONS.md">Typography and icon requirements</a></section>'''
    page('foundations.html','Foundations','The Artsen color, typography, spacing, geometry and icons.',foundations,True)
    buttons='''<div class="ad-row"><button type="button" class="ad-button" data-demo-action>Primary</button><button type="button" class="ad-button ad-button--secondary" data-demo-action>Secondary</button><button type="button" class="ad-button ad-button--signal" data-demo-action>Signal</button><button type="button" class="ad-button ad-button--danger" data-demo-action>Danger</button><button type="button" class="ad-button" disabled>Unavailable</button></div><p id="demo-action-status" class="ad-caption" role="status">Select an available button to test its action.</p>'''
    button_source='''<button class="ad-button" type="button">Primary</button>
<button class="ad-button ad-button--secondary" type="button">Secondary</button>
<button class="ad-button ad-button--signal" type="button">Signal</button>
<button class="ad-button ad-button--danger" type="button">Danger</button>
<button class="ad-button" type="button" disabled>Unavailable</button>'''
    form='''<form class="ad-stack demo-form" id="demo-form"><div class="ad-field"><label for="sample-name">Record title</label><input class="ad-input" id="sample-name" name="title" required placeholder="Enter a title"></div><div class="ad-field"><label for="sample-type">Evidence type</label><select id="sample-type" class="ad-input" name="type"><option>Observation</option><option>Reference</option><option>Hypothesis</option></select></div><div class="ad-field"><label for="sample-error">Identifier</label><input class="ad-input" id="sample-error" aria-invalid="true" aria-describedby="sample-error-help" value="Example invalid identifier" readonly><p id="sample-error-help" class="ad-caption">Demonstration of the invalid state. Use a unique identifier.</p></div><div class="ad-field"><label for="sample-disabled">Unavailable field</label><input id="sample-disabled" class="ad-input" disabled value="Disabled"></div><div class="ad-row"><button class="ad-button" type="submit">Validate example</button><button type="reset" class="ad-button ad-button--secondary">Reset</button></div><p id="form-status" class="ad-caption" role="status">No information is sent by this example.</p></form>'''
    choices='''<div class="ad-stack"><label class="ad-choice"><input type="checkbox" checked> Include source metadata</label><label class="ad-choice"><input type="checkbox" disabled> Unavailable option</label><fieldset class="ad-stack"><legend>Review mode</legend><label class="ad-choice"><input type="radio" name="review-mode" value="source" checked> Source review</label><label class="ad-choice"><input type="radio" name="review-mode" value="visual"> Visual review</label></fieldset></div>'''
    status='''<div class="ad-row"><span class="ad-status">Unreviewed</span><span class="ad-status ad-status--success">Reviewed</span><span class="ad-status ad-status--warning">Needs review</span><span class="ad-status ad-status--danger">Invalid</span><span class="ad-status ad-status--info">Information</span></div>'''
    prog='''<div class="ad-stack"><label for="example-progress">Example review progress: 3 of 4 records</label><progress id="example-progress" max="4" value="3">75%</progress></div>'''
    table='''<div class="ad-table-scroll" role="region" aria-label="Example records" tabindex="0"><table class="ad-table"><caption>Illustrative evidence records</caption><thead><tr><th scope="col">Record</th><th scope="col">Status</th></tr></thead><tbody><tr><td>Source inventory</td><td><span class="ad-status ad-status--success">Reviewed</span></td></tr><tr><td>Method comparison</td><td><span class="ad-status ad-status--warning">Needs review</span></td></tr></tbody></table></div>'''
    dialog='''<div class="ad-stack"><div><button id="demo-open" type="button" class="ad-button">Open dialog</button></div><p id="dialog-status" role="status" class="ad-caption">A native modal demonstrates focus and keyboard dismissal.</p><dialog id="demo-dialog" aria-labelledby="dialog-title"><form method="dialog" class="ad-stack"><h2 id="dialog-title">Confirm example</h2><p>No data will be changed. Use Escape or Close to dismiss this demonstration.</p><div class="ad-row"><button class="ad-button" value="confirm">Confirm</button><button class="ad-button ad-button--secondary" value="cancel" autofocus>Close</button></div></form></dialog></div>'''
    comps=intro('Components','The current starter CSS, with native HTML semantics and working demonstrations.')+'''<section class="ad-stack"><h2>Component index</h2><div class="ad-row"><a href="#buttons">Buttons</a><a href="#fields">Fields</a><a href="#choices">Choices</a><a href="#statuses">Status</a><a href="#progress">Progress</a><a href="#tables">Tables</a><a href="#dialogs">Dialogs</a></div><p>Theme and density controls apply to the examples. Copy the markup, then implement behavior for your actual project. These are starter styles and demonstrations, not a complete production interaction library.</p></section>'''+example('buttons','Buttons','Use a neutral primary action by default. Reserve Signal for intentional emphasis and danger for destructive actions.',buttons,button_source,'Tab to test focus. The example only reports the selected variant.')+example('fields','Fields','Use a visible label, meaningful hint or error, and native validation where appropriate.',form,note='Example form submits locally; a real application must connect its own data and error handling.')+example('choices','Checkboxes and radios','Use the native controls so labels and keyboard behavior remain available.',choices)+example('statuses','Status indicators','Pair semantic colors with text. Status must not depend on color alone.',status)+example('progress','Progress','Show a known amount of completed work. Use indeterminate progress when the amount is unknown.',prog)+example('tables','Tables','Use headers and a caption. Preserve access to the table on narrow screens.',table)+example('dialogs','Dialogs','Use a modal for a task that requires the user to leave the current context. Restore focus after closing.',dialog,note='The gallery wires the native dialog with showModal() and returns focus to its trigger. Copy the markup and add the appropriate action in your project.')+'''<section class="ad-stack"><h2>More patterns</h2><p>The research workbench demonstrates an interactive rail, filtering and selection. Advanced comboboxes, tooltips, date pickers and framework adapters are planned.</p><a href="/brand/examples/workbench.html">Open the workbench</a><a href="/brand/specimen.html">Open the complete original specimen</a></section>'''
    page('components.html','Components','Interactive native starter components and copyable source.',comps)
    base=MANIFEST['primitives']|MANIFEST['themes']['light']|MANIFEST['shared']
    reserved=set(re.findall(r'`--ad-([\w-]+)`',(BRAND/'TOKEN-LIFECYCLE.md').read_text().split('## Reserved',1)[1].split('\n## ',1)[0]))
    rows=[]
    for key,value in sorted(base.items()):
        category='Semantic colors' if key.startswith('role-') else 'Colors' if key.startswith('color-') else 'Typography' if key.startswith(('font-','type-','size-','leading-','tracking-')) else 'Spacing and layout' if key.startswith(('space-','layout-','breakpoint-','aspect-')) else 'Geometry and motion' if key.startswith(('geometry-','radius-','time-','ease-','stroke-','opacity-','shadow-','z-')) else 'Components and roles'
        rows.append([key,category,value,key in reserved])
    assert len(rows)==495
    write('data/token-index.json',json.dumps(rows,ensure_ascii=False,separators=(',',':')))
    tokens=intro('Token explorer','Inspect the exact CSS variables and their computed values in the current theme and density.')+'''<section class="ad-stack"><div class="ad-row"><a class="ad-button ad-button--secondary" href="/brand/artsen.tokens.css" download>CSS</a><a class="ad-button ad-button--secondary" href="/brand/artsen.tokens.json" download>JSON</a><a class="ad-button ad-button--secondary" href="/brand/token-reference.csv" download>CSV</a></div><p>Values come from the loaded stylesheet. The smaller line shows the default Paper/standard declaration where it differs. Reserved roles are contracts without demonstrated usage in the original reference scan.</p><div class="token-controls"><div class="ad-field"><label for="token-query">Search tokens</label><input class="ad-input" id="token-query" type="search" placeholder="Name, value or role" disabled></div><div class="ad-field"><label for="token-group">Category</label><select id="token-group" class="ad-input" disabled><option value="all">All categories</option></select></div></div><div class="ad-row ad-between"><p id="token-count" role="status">Loading token data…</p><button id="token-clear" class="ad-button ad-button--secondary" type="button">Clear filters</button></div><div class="token-scroll ad-table-scroll" role="region" aria-label="Token values" tabindex="0"><table class="ad-table token-table"><thead><tr><th scope="col">Token</th><th scope="col">Current value / default declaration</th><th scope="col" class="token-copy-cell">Copy</th></tr></thead><tbody id="token-rows"></tbody></table></div><p id="token-empty" hidden>No matching tokens. Clear filters to see the inventory.</p><noscript><p>JavaScript is required for the explorer. Download the CSS or JSON above for the complete reference.</p></noscript></section>'''
    page('tokens.html','Token explorer','Search and inspect the current values of the Artsen CSS tokens.',tokens,True)
    patterns=intro('Page patterns','Different compositions from the same visual foundations.')+''.join(f'<section class="pattern-row"><div class="ad-stack"><h2>{t}</h2><p class="ad-muted">{mode}</p><p>{d}</p><div class="ad-row"><a class="ad-button" href="{link}">Open example</a></div></div><figure><img src="/brand/previews/{image}" alt="{alt}" loading="lazy"><figcaption class="ad-caption">Captured reference using available fonts; not an actual-font proof.</figcaption></figure></section>' for t,mode,d,link,image,alt in [('Studio','Carbon / expressive','A public project index and a diagram about Site Ledger’s evidence relationships.','/brand/examples/studio.html','studio-desktop.png','Studio reference with public project list'),('Publication','Paper / standard','Editorial reading measure, source attribution, document metadata and uncertainty.','/brand/examples/research.html','research-desktop.png','Publication reference with readable prose and diagrams'),('Research workbench','Slate / compact','A collapsible navigation rail, search, review statuses and an inspector.','/brand/examples/workbench.html','workbench-desktop.png','Research workbench with selected record'),('Embedded interface','Independent scopes','A Paper pane inside a Slate workspace with separate mode controls.','/brand/scope-preview.html','embedded-desktop.png','Nested light and dark theme reference')])
    patterns += '''<section class="pattern-row"><div class="ad-stack">
      <h2>John Crafts</h2><p class="ad-muted">Paper and Carbon / standard</p>
      <p>See how the dot in the JC mark carries through to the greeting, navigation and project links.</p>
      <div><a class="ad-button" href="/john-crafts.html">Compare layouts</a></div>
    </div><figure>
      <img src="/brand/previews/john-crafts-light-desktop.jpg" alt="John Crafts homepage in Paper with a rose period and monochrome portrait" width="1425" height="750" loading="lazy">
      <figcaption class="ad-caption">JohnCrafts.com in Paper</figcaption>
    </figure></section>'''
    page('patterns.html','Page patterns','Reference applications for portfolio, studio, editorial and research workflows.',patterns)
    profile = PROFILE['applications']['johncrafts.com']
    description = 'Compare the personal site on desktop and mobile. Switch between Paper and Carbon without changing the documentation theme.'
    page('john-crafts.html', 'John Crafts', description,
         markdown_doc(BRAND/profile['profile'], 'John Crafts', description, john_crafts_comparison()))
    downloads=[('Implementation skill',f'artsen-design-implement-v{VERSION}.zip','Build or migrate an authorized interface.'),('Review skill',f'artsen-design-review-v{VERSION}.zip','Audit an implementation without editing it.'),('OpenAI plugin bundle',f'artsen-design-system-openai-v{VERSION}.zip','Both skills in the OpenAI package format.'),('Claude plugin bundle',f'artsen-design-system-claude-v{VERSION}.zip','Both skills in the Claude package format.'),('Universal Markdown reference',f'Artsen-Design-System-v{VERSION}-Agent-Reference.md','Complete portable source for chat or project knowledge; no ZIP extraction.')]
    agent_intro=intro('Agent skills','Use the same pinned design contract with Claude, OpenAI and other coding agents.')+'''<section class="ad-stack"><h2>Downloads</h2><p>Each skill contains its own source references. Choose Implement for an authorized build, and Review for a read-only assessment. Installation and automatic activation have not been independently verified on every provider.</p>'''
    for name,file,desc in downloads:
        p=OUT/'downloads'/file
        agent_intro+=f'<div class="download-row"><div class="ad-stack"><h3>{E(name)}</h3><p>{E(desc)}</p><p class="ad-caption">{p.stat().st_size/1024:.0f} KiB · {file.split(".")[-1].upper()}</p></div><a class="ad-button ad-button--secondary" href="/downloads/{file}" download>Download</a></div>'
    agent_intro+='''</section><section class="ad-stack"><h2>Use in a project</h2><p>For a chat that cannot extract ZIP archives, upload the Markdown reference. Ask the agent to use the exact source, inspect existing functionality, and verify the rendered result.</p>'''+code_block('agent-prompt','Use Artsen Design System v0.5.3 (distribution v0.5.5) as the design contract for this project. Read the implementation skill and relevant standards. Preserve existing behavior and use the exact semantic tokens. Test the actual rendered interface and report evidence, deviations and unresolved checks.')+f'''<a href="/DISTRIBUTION.md">Full installation and sharing instructions</a><a href="{REPO}/tree/main/agents/skill-source">Inspect the skill source</a></section>'''
    page('agents.html','Agent skills','Download Artsen implementation and review skills and the portable reference.',agent_intro)
    page('standards.html','Brand standards','The canonical brand standards from the approved design contract.',markdown_doc(BRAND/'BRAND-STANDARDS.md','Brand standards','The complete published design contract, v0.5.3.'),True)
    validation=intro('Validation','Read the evidence for the design contract and the remaining approval gates.')+'''<section class="ad-stack"><h2>Recorded reference checks</h2><p>These results describe the v0.5.3 release reference, not every adopting website. The public distribution retains the token contract.</p><div class="ad-table-scroll"><table class="ad-table"><thead><tr><th scope="col">Check</th><th scope="col">Recorded result</th></tr></thead><tbody>'''+''.join(f'<tr><td>{E(n)}</td><td>{E(v)}</td></tr>' for n,v in [('Token declarations and aliases','495 names checked'),('Defined contrast pairs','249/249 passed'),('Reference layouts','270/270 passed'),('Nested theme and density comparisons','324/324 passed'),('Button and link states','96/96 passed'),('Actual production font proof','Open; fallback captures are not approval')])+'''</tbody></table></div><a href="/brand/VALIDATION.txt">Read the historical validation report</a><a href="/brand/contrast-report.csv" download>Download contrast measurements</a></section><section class="ad-stack"><h2>Before production use</h2><p>Verify the actual project's accessibility, keyboard behavior, cross-browser layouts, font families and weight coverage. Obtain human approval for identity and motif use. Use the review template to record PASS, FAIL, NOT RUN or BLOCKED with evidence.</p><a href="/brand/REVIEW-TEMPLATE.md">Implementation review template</a><a href="/brand/FONT-PROOF.md">Actual-font proof procedure</a>'''+f'<a href="{REPO}/actions">Current repository CI</a></section>'
    page('validation.html','Validation','Reference evidence, accessibility and production approval gates.',validation)
    page('releases.html','Releases','Artsen public source and design contract release history.',markdown_doc(ROOT/'CHANGELOG.md','Releases','The design contract and distribution evolve independently.')+f'''<section class="ad-stack"><h2>Development roadmap</h2><p>Use bounded adopting-project pilots to determine the next components. Framework adapters and advanced interactions are proposals until implemented and tested.</p><a href="/brand/ADOPTION-ROADMAP.md">Read the roadmap</a><a href="{REPO}/commits/main">Repository commits</a></section>''')
    write('404.html','<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Page not found | Artsen</title><link rel="stylesheet" href="/brand/artsen.tokens.css"><link rel="stylesheet" href="/brand/artsen.components.css"></head><body class="ad-root"><main class="ad-container ad-section ad-stack"><h1>Page not found</h1><p>The requested page is unavailable.</p><p><a href="/">Return to the design system</a></p></main></body></html>')
    write('robots.txt','User-agent: *\nAllow: /\nSitemap: '+HOST+'/sitemap.xml\n')
    write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+HOST+('/' if p=='index.html' else '/'+p)+'</loc></url>' for _,links in NAV for p,_ in links)+'</urlset>')
    print('Built',len([p for p in OUT.rglob('*') if p.is_file()]),'public files from design contract',PROFILE['version'])

if __name__=='__main__':build()
