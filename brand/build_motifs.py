"""Generate transparent, theme-specific SVG construction plates (not logos)."""
from pathlib import Path
import json
p=Path(__file__).resolve().parent
m=json.loads((p/'artsen.tokens.json').read_text()); P=m['primitives']; C=m['shared']
def resolve(k,allx):
 v=allx[k]
 return resolve(v[9:-1],allx) if v.startswith('var(--ad-') and v.endswith(')') else v
motifs={
'01-order':('Order / modular structure','<path d="M102 36L148.765 63 M148.765 117L148.765 63 M102 144L148.765 117 M102 144L55.235 117 M55.235 117L55.235 63 M55.235 63L102 36 M195.531 36L242.296 63 M242.296 63L242.296 117 M242.296 117L195.531 144 M148.765 117L195.531 144 M148.765 63L195.531 36 M195.531 144L195.531 198 M148.765 225L102 198 M102 198L102 144"/>','<circle cx="148.765" cy="171" r="6"/>'),
'02-orientation':('Orientation / registration and reference','<path d="M48 108V48H108 M80 108V80H108 M208 216H272V152 M224 184H240V168 M108 144H144 M160 104V128"/>','<circle cx="160" cy="144" r="7"/>'),
'03-transformation':('Transformation / convergence','<rect x="32" y="56" width="100" height="176"/><rect x="80" y="88" width="92" height="112"/><rect x="128" y="120" width="64" height="48"/><path d="M192 144H240"/>','<rect x="240" y="128" width="32" height="32"/>'),
'04-potential':('Potential / point and field','<circle cx="160" cy="144" r="120" stroke-dasharray="2 6"/><circle cx="160" cy="144" r="40" stroke-dasharray="2 6"/>','<circle cx="160" cy="144" r="7"/>'),
'05-relationship':('Relationship / triad','<path d="M160 24L263.923 204H56.077Z"/>','<circle cx="160" cy="24" r="5"/><circle cx="263.923" cy="204" r="5"/><circle cx="56.077" cy="204" r="5"/>')}
for theme,mode in [('paper','light'),('carbon','dark'),('slate','slate')]:
 x=P|m['themes'][mode]|C
 ink=resolve('semantic-motif-ink',x);signal=resolve('semantic-motif-signal',x)
 for name,(title,lines,points) in motifs.items():
  s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 288" role="img" aria-labelledby="title"><title id="title">{title}</title><g stroke="{ink}" stroke-width="1.5" fill="none" stroke-linejoin="miter">{lines}</g><g fill="{signal}">{points}</g></svg>\n'
  (p/'assets'/'motifs'/f'{name}-{theme}.svg').write_text(s)
