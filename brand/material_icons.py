"""Inline licensed Sharp symbols from the release's offline SVG subset."""
from pathlib import Path
import re, html
ROOT=Path(__file__).resolve().parent/'assets'/'icons'
def symbol(name, css_class='ad-material-svg'):
    if not re.fullmatch(r'[a-z0-9_]+',name): raise ValueError(name)
    source=(ROOT/(name+'.svg')).read_text()
    path=re.search(r'<path\b[^>]*/>',source).group(0)
    return f'<svg class="{html.escape(css_class,quote=True)}" viewBox="0 -960 960 960" fill="currentColor" stroke="none" aria-hidden="true" focusable="false">{path}</svg>'
