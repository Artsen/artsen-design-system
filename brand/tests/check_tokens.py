"""Validate generated CSS/manifest agreement, all aliases/modes, contrast CSV and DTCG references."""
from pathlib import Path
import re,json,csv,itertools
p=Path(__file__).resolve().parents[1]; m=json.loads((p/'artsen.tokens.json').read_text()); css=(p/'artsen.tokens.css').read_text(); c=(p/'artsen.components.css').read_text(); refs=re.compile(r'var\(--ad-([\w-]+)\)')
assert m['version']=='0.5.3'; P=m['primitives']; C=m['shared']; T=m['themes']; assert set(T['light'])==set(T['dark'])==set(T['slate']); known=set(P)|set(C)|set(T['light']); assert len(known)==495
assert P['color-signal-400']=='#FF7096' and P['color-ether-400']=='#B895F4'
assert set(re.findall(r'--ad-([\w-]+)\s*:',css))==known
assert set(refs.findall(c))<=known
# compare literal blocks for each layer; compare repeated definitions, not simply names
for layer in [P,C,*T.values(),*m['density'].values(),*m['responsiveMinWidth'].values(),*m['media'].values()]:
 for k,v in layer.items():assert f'--ad-{k}: {v};' in css,(k,v)
def resolve(k,d,seen=()):
 assert k in d,(k,'missing'); assert k not in seen,(k,'cycle')
 s=d[k]
 for r in refs.findall(s): resolve(r,d,seen+(k,))
 return resolve(s[9:-1],d,seen+(k,)) if re.fullmatch(r'var\(--ad-[\w-]+\)',s) else s
for theme,density,wide,coarse,motion in itertools.product(T,['standard','compact','expressive'],[False,True],[False,True],[False,True]):
 d=P|T[theme]|C|m['density'].get(density,{})
 if wide:
  for vals in m['responsiveMinWidth'].values():d|=vals
 if coarse and density=='compact':d|=m['media']['(pointer: coarse)']
 if motion:d|=m['media']['(prefers-reduced-motion: reduce)']
 for k in d:resolve(k,d)
# Independent contrast calculation
with (p/'contrast-report.csv').open() as f: rows=list(csv.DictReader(f))
def luminance(h):
 a=[int(h[i:i+2],16)/255 for i in (1,3,5)];return sum(w*(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4) for w,v in zip((.2126,.7152,.0722),a))
for r in rows:
 d=P|T[r['theme']]|C; a,b=(resolve('role-'+r[key],d) for key in ['foreground','background']); assert a==r['foreground_hex'] and b==r['background_hex'];lo,hi=sorted([luminance(a),luminance(b)]); ratio=(hi+.05)/(lo+.05);assert ratio>=float(r['minimum']) and abs(ratio-float(r['ratio']))<.000051 and r['pass']=='true',r
j=json.loads((p/'artsen.colors.dtcg.json').read_text()); colors=j['color']
for theme,roles in j['theme'].items():
 for k,v in roles.items(): assert v['$value'][7:-1] in colors,(theme,k,v)
print(f'PASS: {len(known)} names, {len(rows)} defined contrast pairs, 72 combined alias-resolution configurations, CSS declarations, starter references, DTCG color aliases.')

scoped=(p/"artsen.tokens.scoped.css").read_text()
assert ":root" not in scoped
assert set(re.findall(r"--ad-([\w-]+)\s*:",scoped))==known
for layer in [P,C,*T.values(),*m["density"].values(),*m["responsiveMinWidth"].values(),*m["media"].values()]:
 for k,v in layer.items():assert f"--ad-{k}: {v};" in scoped,(k,v)
print("PASS: embed-only stylesheet declares all canonical values without root selectors.")
