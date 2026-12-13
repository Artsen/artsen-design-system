"""Collect real-font evidence for Artsen. No font binaries are emitted or bundled.
Run from extracted release with official user-supplied TTF/OTF/WOFF2 faces.
Exit 2 for missing/fallback font or failed reflow; passing automated checks still
requires a person to select tracking after inspecting the captures.
"""
import argparse, base64, hashlib, html, json, os, re, shutil, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
FAMILIES = ('Montserrat', 'Open Sans', 'Source Serif 4', 'IBM Plex Mono')
WEIGHTS = {f: ((400, 500) if f == 'IBM Plex Mono' else (400, 500, 600, 700)) for f in FAMILIES}
WIDTHS = (320, 390, 768, 1024, 1440)
TRACKINGS = (0, -.015, -.025, -.035)
SIZES = (48, 64, 80)
TEXT = 'Artsen Design — WA AV To Ty fi fl Æ Ø Å É naïve façade 0123456789'
EXAMPLES = {'studio': [('h1', 'Montserrat'), ('.feature-copy p', 'Open Sans')],
            'research': [('h1','Montserrat'), ('.ad-reading p','Source Serif 4')],
            'workbench': [('h1','Montserrat'), ('.record .ad-index','IBM Plex Mono')]}

def normalized(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())

def faces(directory):
    """Inspect family, version, weight range, and style before creating local face CSS."""
    declarations, metadata = [], []
    if not directory:
        return '', metadata
    for path in sorted(directory.rglob('*')):
        if path.suffix.lower() not in {'.ttf','.otf','.woff','.woff2'} or not path.is_file():
            continue
        try:
            with TTFont(path) as font:
                name = font['name']
                names = [name.getDebugName(i) or '' for i in (1,16,4,6)]
                family = next((f for f in FAMILIES if any(normalized(n).startswith(normalized(f)) for n in names)), None)
                if not family: continue
                os2 = font['OS/2']; axes = {a.axisTag:(a.minValue,a.maxValue) for a in font['fvar'].axes} if 'fvar' in font else {}
                low,high = axes.get('wght',(os2.usWeightClass,os2.usWeightClass))
                italic = bool(os2.fsSelection & 1) or 'italic' in ' '.join(names).lower()
                if italic: continue # current reference proof tests upright typography
                weight = str(int(low)) if low==high else f'{int(low)} {int(high)}'
                meta={'file':path.name,'family':family,'font_names':names,'version':name.getDebugName(5), 'weight_min':low,'weight_max':high,'axes':axes,'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
                metadata.append(meta)
                mime={'.ttf':'font/ttf','.otf':'font/otf','.woff':'font/woff','.woff2':'font/woff2'}[path.suffix.lower()]
                payload=base64.b64encode(path.read_bytes()).decode('ascii')
                declarations.append(f'@font-face{{font-family:"{family}";font-style:normal;font-weight:{weight};font-display:block;src:url(data:{mime};base64,{payload})}}')
        except Exception as exc:
            print(f'Cannot inspect {path.name}: {exc}', file=sys.stderr)
    return '\n'.join(declarations), metadata

def source(name, face_css):
    doc=(ROOT/'examples'/f'{name}.html').read_text()
    for rel,path in [('../artsen.tokens.css',ROOT/'artsen.tokens.css'),('../artsen.components.css',ROOT/'artsen.components.css'),('reference.css',ROOT/'examples/reference.css')]:
        link=f'<link rel="stylesheet" href="{rel}">'
        assert link in doc, rel
        doc=doc.replace(link,'<style>'+path.read_text()+'</style>')
    return doc.replace('</head>',f'<style>{face_css}\n*{{font-synthesis:none}}</style></head>')

def ready(page):
    page.evaluate('async () => { await document.fonts.ready; }')

def rendered(cdp, selector):
    doc=cdp.send('DOM.getDocument', {'depth':0})
    node=cdp.send('DOM.querySelector', {'nodeId':doc['root']['nodeId'],'selector':selector})['nodeId']
    if not node: raise ValueError(f'Missing probe selector: {selector}')
    return cdp.send('CSS.getPlatformFontsForNode', {'nodeId':node})['fonts']

def match_fonts(fonts, family, require_custom):
    used=[f for f in fonts if f.get('glyphCount',0)>0]
    return bool(used) and all(normalized(f['familyName']).startswith(normalized(family)) and (not require_custom or f.get('isCustomFont')) for f in used)

def launch(w, executable):
    if executable:
        return w.chromium.launch(executable_path=executable,headless=True,args=['--no-sandbox'])
    system=shutil.which('chromium') or shutil.which('google-chrome') or shutil.which('chromium-browser')
    if system: return w.chromium.launch(executable_path=system,headless=True,args=['--no-sandbox'])
    return w.chromium.launch(headless=True)

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--font-dir', type=Path, help='Directory of official font files, outside the release. Omit only to diagnose installed faces; gate remains open.')
    ap.add_argument('--browser', default=os.getenv('ARTSEN_CHROMIUM'), help='Optional Chromium executable path')
    ap.add_argument('--output', type=Path, default=Path('font-proof-output'))
    args=ap.parse_args();out=args.output.resolve();out.mkdir(parents=True,exist_ok=True)
    face_css, metadata=faces(args.font_dir)
    coverage={f:{str(w):any(m['family']==f and m['weight_min']<=w<=m['weight_max'] and m['version'] for m in metadata) for w in WEIGHTS[f]} for f in FAMILIES}
    report={'status':'NOT RUN','font_source':'supplied official files (user responsible for provenance)' if args.font_dir else 'installed system fonts only; diagnostic', 'font_metadata':metadata,'weight_coverage':coverage,'probes':[],'layouts':[],'errors':[],'tracking':'Human decision required; canonical -0.025em remains provisional.'}
    failures=[]
    try:
        with sync_playwright() as w:
            browser=launch(w,args.browser);report['browser']=browser.version
            page=browser.new_page(viewport={'width':1440,'height':1000});cdp=page.context.new_cdp_session(page);cdp.send('DOM.enable');cdp.send('CSS.enable')
            probe_markup=''.join(f'<p id="probe-{i}-{weight}" style="font-family:\'{family}\';font-size:24px;font-weight:{weight}">{html.escape(TEXT)}</p>' for i,family in enumerate(FAMILIES) for weight in WEIGHTS[family])
            tracking_markup=''.join(f'<section style="margin:18px 0"><small>{size}px / {tracking:g}em</small><p style="font-family:Montserrat;font-size:{size}px;font-weight:700;letter-spacing:{tracking}em;line-height:1.1;margin:3px 0">Artsen Design — AV To WA</p></section>' for size in SIZES for tracking in TRACKINGS)
            page.set_content(f'<!doctype html><html lang="en"><meta charset="utf-8"><style>{face_css}body{{background:#181916;color:#F3F0E8;margin:24px;font-family:Arial,sans-serif;font-synthesis:none}}p{{overflow-wrap:break-word}}</style><h1>Actual font and tracking proof</h1>{probe_markup}<h2>Montserrat display tracking comparison</h2>{tracking_markup}</html>');ready(page)
            for i,family in enumerate(FAMILIES):
                for weight in WEIGHTS[family]:
                    selector=f'#probe-{i}-{weight}'
                    fs=rendered(cdp,selector);ok=match_fonts(fs,family,bool(args.font_dir))
                    report['probes'].append({'family':family,'weight':weight,'rendered':fs,'pass':ok})
                    if not ok:failures.append(f'Font fallback/missing: {family} {weight}')
            report['tracking_samples']={'sizes':SIZES,'tracking_em':TRACKINGS}
            page.screenshot(path=str(out/'tracking-and-glyphs.png'),full_page=True)
            # This intentionally runs even if fonts fail, but marks results as fallback diagnostics.
            for name,checks in EXAMPLES.items():
                page.set_viewport_size({'width':1440,'height':960});page.set_content(source(name,face_css));ready(page)
                for selector,family in checks:
                    fs=rendered(cdp,selector);ok=match_fonts(fs,family,bool(args.font_dir));report['probes'].append({'example':name,'selector':selector,'family':family,'rendered':fs,'pass':ok})
                    if not ok:failures.append(f'{name} {selector}: wrong rendered family')
                for width in WIDTHS:
                    page.set_viewport_size({'width':width,'height':900});ready(page)
                    for zoom in (100,200):
                        page.evaluate('(z)=>{document.documentElement.style.fontSize=z+"%"}',zoom)
                        vals=page.evaluate('()=>({viewport:document.documentElement.clientWidth,scrollWidth:document.documentElement.scrollWidth})')
                        ok=vals['scrollWidth']<=vals['viewport'];report['layouts'].append({'example':name,'width':width,'text_scale':zoom,**vals,'pass':ok})
                        if not ok:failures.append(f'{name} {width}px at {zoom}%: horizontal overflow')
                    page.evaluate('document.documentElement.style.fontSize=""');ready(page)
                    if width in (390,1440): page.screenshot(path=str(out/f'{name}-{width}.png'),full_page=False)
            browser.close()
    except Exception as exc:
        report['errors'].append(f'{type(exc).__name__}: {exc}');failures.append('Browser proof did not complete')
    if not args.font_dir:failures.append('No supplied font metadata; diagnostic only')
    elif not all(all(v.values()) for v in coverage.values()):failures.append('Incomplete versioned upright face coverage for requested family weights')
    report['failures']=failures;report['status']='BLOCKED' if failures else 'AUTOMATED CHECKS PASS — HUMAN TRACKING REVIEW REQUIRED'
    (out/'font-proof.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    print(report['status']);print('Rendered-family probes:',sum(x['pass'] for x in report['probes']),'/',len(report['probes']));print('Layout checks:',sum(x['pass'] for x in report['layouts']),'/',len(report['layouts']));print('Evidence:',out/'font-proof.json')
    if failures: print('\n'.join(failures));return 2
    return 0

if __name__=='__main__': sys.exit(main())
