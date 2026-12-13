from pathlib import Path
import json,re,html,collections
out=Path(__file__).resolve().parent
P={}; L={}; D={}; C={}; compact={}; expressive={}
def add(d,prefix,items):
 for k,v in items.items(): d[prefix+k]=str(v)
def v(x):return f'var(--ad-{x})'
add(P,'color-',dict(zip(['paper-0','paper-1','paper-2','paper-3','alloy-300','alloy-400','alloy-500','graphite-600','graphite-700','graphite-800','carbon-900','carbon-950','white','black'],['#FFFFFF','#F3F0E8','#E8E5DB','#D8D5CA','#B6B7AE','#A5A59A','#77796F','#585B53','#363833','#262824','#181916','#10110F','#FFFFFF','#000000'])))
add(P,'color-',{'signal-100':'#FFE3EB','signal-300':'#FFABC1','signal-400':'#FF7096','signal-500':'#F25A84','signal-600':'#B83B66','signal-700':'#A12E58','signal-800':'#792443','signal-950':'#421F30', 'green-100':'#E1EFE3','green-400':'#9AC9A2','green-700':'#31633C','green-950':'#1D3323','amber-100':'#F7EACB','amber-400':'#E9BF6D','amber-700':'#79520D','amber-950':'#3D3019','red-100':'#F8E0E3','red-400':'#F5A0A9','red-700':'#A02740','red-950':'#42222A','blue-100':'#DFEAF3','blue-400':'#A7C8E7','blue-700':'#315F87','blue-950':'#203445','violet-400':'#C8B8E3','violet-700':'#674C8C','teal-400':'#80C9C0','teal-700':'#246D66'})
add(P,'font-',{'display':'"Montserrat", "Helvetica Neue", Helvetica, Arial, sans-serif','sans':'"Open Sans", "Helvetica Neue", Helvetica, Arial, sans-serif','icon':'"Material Symbols Sharp"','serif':'"Source Serif 4", Georgia, serif','mono':'"IBM Plex Mono", "SFMono-Regular", Consolas, monospace','weight-regular':400,'weight-medium':500,'weight-semibold':600,'weight-bold':700})
add(P,'size-',{k:f'{n/16:g}rem' for k,n in zip(['11','12','13','14','16','18','20','24','28','32','40','48','64','80','96'],[11,12,13,14,16,18,20,24,28,32,40,48,64,80,96])})
add(P,'leading-',{'display':'1.04','heading':'1.16','compact':'1.35','ui':'1.45','body':'1.6','reading':'1.7'})
add(P,'tracking-',{'display':'-0.025em','heading':'-0.025em','normal':'0em','label':'0.055em','mono':'0em'})
add(P,'space-', {str(n):('0' if n==0 else f'{n/16:g}rem') for n in [0,2,4,6,8,12,16,20,24,32,40,48,56,64,80,96,112,128,160]})
add(P,'radius-',{'none':'0','xs':'2px','sm':'4px','md':'8px','lg':'12px','full':'9999px'})
add(P,'stroke-',{'hairline':'1px','medium':'2px','heavy':'4px'})
add(P,'icon-',{'xs':'12px','sm':'16px','md':'20px','lg':'24px','xl':'32px','stroke':'1.5px','stroke-strong':'2px','fill-default':0,'fill-selected':1,'weight':400,'grade':0,'optical-size':24})
add(P,'control-',{'compact':'2rem','small':'2.5rem','medium':'2.75rem','large':'3.25rem','touch':'2.75rem','min-target':'24px'})
add(P,'layout-',{'container-narrow':'44rem','container-standard':'76rem','container-wide':'96rem','measure':'65ch','measure-wide':'75ch','gutter-mobile':'1rem','gutter-tablet':'1.5rem','gutter-desktop':'2rem','grid-gap-mobile':'1rem','grid-gap-desktop':'1.5rem','columns-mobile':'4','columns-tablet':'8','columns-desktop':'12','sidebar':'16rem','inspector':'22rem'})
add(P,'breakpoint-',{'sm':'30rem','md':'48rem','lg':'64rem','xl':'80rem','xxl':'96rem'})
add(P,'aspect-',{'square':'1 / 1','portrait':'3 / 4','classic':'4 / 3','landscape':'3 / 2','video':'16 / 9','banner':'21 / 9'})
add(P,'time-',{'instant':'0ms','fast':'100ms','normal':'160ms','slow':'240ms','enter':'320ms'})
add(P,'ease-',{'standard':'cubic-bezier(0.2, 0, 0, 1)','enter':'cubic-bezier(0, 0, 0.2, 1)','exit':'cubic-bezier(0.4, 0, 1, 1)','linear':'linear'})
add(P,'opacity-',{'disabled':'0.55','subtle':'0.08','overlay':'0.62','muted-image':'0.8','opaque':'1'})
add(P,'z-',{'base':0,'raised':10,'sticky':20,'dropdown':30,'overlay':40,'dialog':50,'toast':60,'tooltip':70})
add(P,'shadow-',{'none':'none','low':'0 2px 6px rgba(0, 0, 0, 0.12)','high':'0 12px 32px rgba(0, 0, 0, 0.20)','dark-low':'0 2px 8px rgba(0, 0, 0, 0.35)','dark-high':'0 12px 36px rgba(0, 0, 0, 0.48)'})
# Semantic colors per theme: primitive keys without color- prefix
roles={
'canvas':('paper-1','carbon-900'),'surface':('paper-0','graphite-800'),'surface-subtle':('paper-2','carbon-950'),'surface-hover':('paper-2','graphite-700'),'surface-pressed':('paper-3','graphite-600'),'surface-inverse':('carbon-900','paper-1'),
'ink':('carbon-900','paper-1'),'ink-secondary':('graphite-600','alloy-300'),'ink-muted':('graphite-600','alloy-400'),'ink-inverse':('paper-1','carbon-900'),'ink-disabled':('alloy-500','alloy-500'),
'line':('paper-3','graphite-700'),'line-strong':('alloy-500','alloy-500'),'line-emphasis':('graphite-600','alloy-300'),
'accent':('signal-400','signal-400'),'accent-text':('signal-700','signal-400'),'accent-subtle':('signal-100','signal-950'),
'action':('carbon-900','paper-1'),'action-hover':('graphite-700','paper-2'),'action-pressed':('graphite-600','paper-3'),'action-ink':('paper-0','carbon-900'),
'signal-action':('signal-400','signal-400'),'signal-hover':('signal-300','signal-300'),'signal-pressed':('signal-500','signal-500'),'signal-ink':('carbon-900','carbon-900'),
'link':('signal-700','signal-400'),'link-hover':('signal-800','signal-300'),'link-visited':('violet-700','violet-400'), 'focus':('blue-700','blue-400'), 'selected':('signal-100','signal-950'),'selection-ink':('carbon-900','paper-1'),
'chart-grid':('paper-3','graphite-700'),'chart-axis':('graphite-600','alloy-300'),'chart-1':('signal-700','signal-400'),'chart-2':('blue-700','blue-400'),'chart-3':('teal-700','teal-400'),'chart-4':('violet-700','violet-400'),'chart-5':('amber-700','amber-400'),'chart-6':('graphite-600','alloy-300'),
}
for status,p in [('success','green'),('warning','amber'),('danger','red'),('info','blue')]:
 roles[status+'-text']=(p+'-700',p+'-400');roles[status+'-surface']=(p+'-100',p+'-950');roles[status+'-line']=(p+'-700',p+'-400')
for k,(a,b) in roles.items():L['role-'+k]=v('color-'+a);D['role-'+k]=v('color-'+b)
L.update({'role-scrim':'rgba(16, 17, 15, 0.62)','role-shadow-low':v('shadow-low'),'role-shadow-high':v('shadow-high')}); D.update({'role-scrim':'rgba(0, 0, 0, 0.72)','role-shadow-low':v('shadow-dark-low'),'role-shadow-high':v('shadow-dark-high')})
# Shared semantic type roles, sizes and layout
for role,sz,wt,lead,track,family in [
('display','64','bold','display','display','display'),('h1','48','bold','heading','heading','display'),('h2','32','semibold','heading','heading','display'),('h3','24','semibold','heading','heading','display'),('h4','20','semibold','heading','heading','display'),('lead','20','regular','body','normal','sans'),('body','16','regular','body','normal','sans'),('body-sm','14','regular','ui','normal','sans'),('label','14','semibold','ui','normal','sans'),('caption','12','regular','ui','normal','sans'),('index','12','medium','compact','mono','mono'),('code','14','regular','body','mono','mono'),('reading','18','regular','reading','normal','serif')]:
 for prop, val in {'family':v('font-'+family),'size':v('size-'+sz),'weight':v('font-weight-'+wt),'leading':v('leading-'+lead),'tracking':v('tracking-'+track)}.items():C[f'type-{role}-{prop}']=val
C['type-display-fluid']='clamp(2.5rem, 6vw, 5rem)';C['type-h1-fluid']='clamp(2rem, 4.5vw, 3rem)'
add(C,'semantic-',{'section-gap':v('space-80'),'group-gap':v('space-32'),'stack-gap':v('space-16'),'inline-gap':v('space-8'),'component-pad':v('space-16'),'gutter':v('layout-gutter-mobile'),'grid-gap':v('layout-grid-gap-mobile'),'columns':v('layout-columns-mobile'),'control-height':v('control-medium'),'target-min':v('control-touch'),'focus-width':v('stroke-medium'),'focus-offset':v('space-2'),'panel-radius':v('radius-none'),'control-radius':v('radius-xs'),'popover-radius':v('radius-sm'),'surface-shadow':v('shadow-none'),'transition-duration':v('time-normal'),'transition-ease':v('ease-standard'),'rule-accent-width':v('space-32'),'rule-accent-thickness':v('stroke-heavy')})
# Component alias roles; all use shared semantic/primitive tokens
components={
'button':{'height':'semantic-control-height','radius':'semantic-control-radius','pad-x':'space-16','gap':'space-8','text-size':'type-label-size','weight':'type-label-weight','primary-bg':'role-action','primary-ink':'role-action-ink','primary-hover':'role-action-hover','primary-pressed':'role-action-pressed','secondary-bg':None,'secondary-line':'role-line-strong','secondary-ink':'role-ink','secondary-hover':'role-surface-hover','signal-bg':'role-signal-action','signal-ink':'role-signal-ink','signal-hover':'role-signal-hover','signal-pressed':'role-signal-pressed','danger-bg':'role-danger-surface','danger-ink':'role-danger-text','danger-line':'role-danger-line'},
'field':{'height':'semantic-control-height','radius':'semantic-control-radius','pad-x':'space-12','bg':'role-surface','ink':'role-ink','placeholder':'role-ink-muted','line':'role-line-strong','line-hover':'role-line-emphasis','error':'role-danger-line','label-gap':'space-6'},
'check':{'size':'icon-md','radius':'radius-xs','line':'role-line-strong','selected-bg':'role-action','selected-ink':'role-action-ink'},
'panel':{'radius':'semantic-panel-radius','bg':'role-surface','line':'role-line','pad':'semantic-component-pad','shadow':'semantic-surface-shadow'},
'nav':{'height':'control-large','ink':'role-ink-secondary','active-ink':'role-ink','active-line':'role-accent-text','gap':'space-24'},
'badge':{'radius':'radius-xs','size':'size-12','pad-x':'space-8','pad-y':'space-4','bg':'role-surface-subtle','ink':'role-ink-secondary'},
' table'.strip():{'row-height':'semantic-control-height','pad-x':'space-12','line':'role-line','head-bg':'role-surface-subtle','hover':'role-surface-hover','selected':'role-selected','numeric-font':'font-mono'},
'dialog':{'bg':'role-surface','radius':'semantic-popover-radius','shadow':'role-shadow-high','pad':'space-24','max-width':'layout-container-narrow','scrim':'role-scrim'},
'popover':{'bg':'role-surface','radius':'semantic-popover-radius','shadow':'role-shadow-low','line':'role-line-strong','pad':'space-12'},
' tooltip'.strip():{'bg':'role-surface-inverse','ink':'role-ink-inverse','radius':'radius-xs','size':'size-12','pad':'space-8'},
'progress':{'track':'role-line','fill':'role-accent-text','height':'space-4','radius':'radius-none'},
'avatar':{'size':'space-40','radius':'radius-full'},
'code':{'bg':'role-surface-subtle','ink':'role-ink','line':'role-line','pad':'space-16'},
'link':{'ink':'role-link','hover':'role-link-hover','visited':'role-link-visited'},
'icon':{'color':'role-ink-secondary'},
'alert':{'pad':'space-16','line-width':'stroke-medium','radius':'radius-none'},
}
for component,props in components.items():
 for prop,val in props.items():C[f'{component}-{prop}']=v(val) if val else 'transparent'
compact.update({'semantic-section-gap':v('space-48'),'semantic-group-gap':v('space-24'),'semantic-stack-gap':v('space-12'),'semantic-component-pad':v('space-12'),'semantic-control-height':v('control-compact'),'semantic-target-min':v('control-compact'),'type-body-size':v('size-14'),'type-body-leading':v('leading-ui'),'type-label-size':v('size-14')})
expressive.update({'semantic-section-gap':v('space-112'),'semantic-group-gap':v('space-48'),'semantic-stack-gap':v('space-24'),'semantic-component-pad':v('space-24'),'semantic-control-height':v('control-large'),'semantic-target-min':v('control-large'),'type-body-size':v('size-18')})
responsive={'48rem':{'semantic-gutter':v('layout-gutter-tablet'),'semantic-columns':v('layout-columns-tablet'),'semantic-grid-gap':v('layout-grid-gap-desktop')},'64rem':{'semantic-gutter':v('layout-gutter-desktop'),'semantic-columns':v('layout-columns-desktop')}}
reduced={k:v('time-instant') for k in ['time-fast','time-normal','time-slow','time-enter']}
# reduced references direct 0ms to avoid alias cycle; CSS root scope.
coarse={'semantic-target-min':v('control-touch'),'semantic-control-height':v('control-touch')}

# v0.2: symbolic grammar, research workbench colors, navigation and graph aliases.
add(P,'color-',{'slate-100':'#E6E8EC','slate-300':'#B7BECA','slate-400':'#9AA3B2','slate-500':'#778394','slate-600':'#566170','slate-700':'#343B47','slate-800':'#222833','slate-850':'#151923','slate-900':'#11131A','slate-925':'#0F1115','slate-950':'#080A12'})
add(P,'geometry-',{'angle-acute':'60deg','angle-obtuse':'120deg','angle-third':'120deg','motif-stroke':'1.5px','motif-stroke-strong':'3px','register-unit':'0.75rem','register-gap':'0.25rem','register-dot':'0.375rem','motif-ratio':'3 / 2','symbol-opacity':'0.18'})
# full theme map, rather than a partial override; unchanged functional status colors
S=D.copy()
for k,val in {'canvas':'slate-950','surface':'slate-900','surface-subtle':'slate-925','surface-hover':'slate-850','surface-pressed':'slate-800','surface-inverse':'slate-100','ink':'slate-100','ink-secondary':'slate-300','ink-muted':'slate-400','ink-inverse':'slate-950','ink-disabled':'slate-500','line':'slate-700','line-strong':'slate-500','line-emphasis':'slate-300','action':'slate-100','action-hover':'slate-300','action-pressed':'slate-400','action-ink':'slate-950','selection-ink':'slate-100','chart-grid':'slate-700','chart-axis':'slate-300','chart-6':'slate-300'}.items(): S['role-'+k]=v('color-'+val)
for theme,light in [(L,True),(D,False),(S,False)]:
 theme['role-accent-boundary']=v('color-signal-700' if light else 'color-signal-400')
 theme['role-nav-active-marker']=theme['role-accent-boundary']
 theme['role-graph-edge']=theme['role-line-strong']
 theme['role-graph-node-label']=theme['role-ink']
 theme['role-graph-selection']=theme['role-accent-boundary']
 theme['role-graph-node-bg']=theme['role-surface']
 theme['role-graph-node-line']=theme['role-line-strong']
 theme['role-graph-edge-muted']=theme['role-line']
add(C,'rail-',{'width-collapsed':'3.5rem','width-expanded':'16rem','item-height':v('control-touch'),'icon-size':v('icon-lg'),'gap':v('space-8'),'pad':v('space-6'),'active-line-width':v('stroke-medium'),'bg':v('role-surface-subtle'),'line':v('role-line'),'ink':v('role-ink-secondary'),'active-ink':v('role-ink'),'active-bg':v('role-selected'),'active-marker':v('role-nav-active-marker'),'hover-bg':v('role-surface-hover'),'radius':v('radius-xs'),'mobile-height':v('control-touch')})
add(C,'graph-',{'node-size':'12px','node-size-selected':'16px','node-stroke':v('stroke-medium'),'edge-width':v('stroke-hairline'),'edge-selected-width':v('stroke-medium'),'edge-dash-inferred':'6 3','edge-dash-uncertain':'2 3','edge-solid':'none','label-size':v('size-12'),'label-font':v('font-sans'),'label-ink':v('role-graph-node-label'),'edge-ink':v('role-graph-edge'),'edge-muted':v('role-graph-edge-muted'),'node-bg':v('role-graph-node-bg'),'node-line':v('role-graph-node-line'),'selection-line':v('role-graph-selection')})
C['button-signal-line']=v('role-accent-boundary')
C['semantic-motif-ink']=v('role-ink-secondary')
C['semantic-motif-signal']=v('role-accent-boundary')
C['semantic-motif-stroke']=v('geometry-motif-stroke')

# v0.3: approved Signal Rose and optional expressive Ether Violet.
add(P,'color-',{'ether-100':'#E6D9FC','ether-400':'#B895F4','ether-700':'#6B479E','ether-950':'#302341'})
for k,val in {'void':'carbon-950','carbon':'carbon-900','matter':'graphite-700','alloy':'alloy-400','paper':'paper-1','signal':'signal-400','ether':'ether-400','signal-light-ink':'signal-700','signal-dark-ink':'signal-400','on-signal':'carbon-900'}.items(): C['color-'+k]=v('color-'+val)
for theme,light in [(L,True),(D,False),(S,False)]:
 theme['role-ether']=v('color-ether-400')
 theme['role-ether-text']=v('color-ether-700' if light else 'color-ether-400')
 theme['role-ether-subtle']=v('color-ether-100' if light else 'color-ether-950')
 theme['role-ether-boundary']=theme['role-ether-text']
 theme['role-ether-ink']=v('color-carbon-900')

# v0.5: shared selection geometry and ink; independent component aliases remain.
C['semantic-selection-marker']=v('role-accent-boundary')
C['semantic-selection-width']=v('stroke-medium')
C['rail-active-marker']=v('semantic-selection-marker')
C['rail-active-line-width']=v('semantic-selection-width')

def block(selector,d,indent=''):
 return indent+selector+' {\n'+''.join(indent+'  --ad-'+k+': '+val+';\n' for k,val in d.items())+indent+'}\n'
def stylesheet(embedded_only=False):
 # Redeclare every primitive, theme and shared alias on each explicit boundary.
 # Inherited computed aliases alone would preserve the parent's colors/density.
 roots=['[data-ad-scope]'] if embedded_only else [':root','[data-ad-scope]']
 def sel(suffix=''): return ', '.join(r+suffix for r in roots)
 css='/* Artsen Design System v0.5.3 | generated; do not hand-edit.\n * '+('Embed-only: no declarations on the document root.' if embedded_only else 'Document root plus explicit nested data-ad-scope boundaries.')+'\n * Each scope defaults to light / standard; set both attributes explicitly.\n */\n\n'
 css+=block(sel(),P)+'\n'+block(sel(),L)+'\n'+block(sel('[data-theme="dark"]'),D)+'\n'+block(sel('[data-theme="slate"]'),S)+'\n'+block(sel(),C)+'\n'+block(sel('[data-density="compact"]'),compact)+'\n'+block(sel('[data-density="expressive"]'),expressive)+'\n'
 for bp,vals in responsive.items():css+='@media (min-width: '+bp+') {\n'+block(sel(),vals,'  ')+'}\n'
 css+='@media (pointer: coarse) {\n'+block(sel('[data-density="compact"]'),coarse,'  ')+'}\n'
 css+='@media (prefers-reduced-motion: reduce) {\n'+block(sel(),reduced,'  ')+'}\n'
 css+=sel()+' { color-scheme: light; }\n'+sel('[data-theme="dark"]')+', '+sel('[data-theme="slate"]')+' { color-scheme: dark; }\n'
 print_sel=sel()+', '+sel('[data-theme]')
 css+='@media print {\n'+block(print_sel,L,'  ')+'  '+print_sel+' { color-scheme: light; }\n}\n'
 return css
css=stylesheet()
(out/'artsen.tokens.css').write_text(css)
(out/'artsen.tokens.scoped.css').write_text(stylesheet(embedded_only=True))
manifest={'$schemaVersion':'artsen-css-token-manifest/1','version':'0.5.3','prefix':'--ad-','description':'CSS-valued manifest, not a DTCG conformance claim. Use token keys prefixed with --ad-. Values may reference other CSS variables.','primitives':P,'themes':{'light':L,'dark':D,'slate':S},'shared':C,'density':{'compact':compact,'expressive':expressive},'responsiveMinWidth':responsive,'media':{'(pointer: coarse)':coarse,'(prefers-reduced-motion: reduce)':reduced,'print':L}}
(out/'artsen.tokens.json').write_text(json.dumps(manifest,indent=2)+'\n')
# DTCG color-only interoperable sample, actual spec type names and values; canonical CSS manifest remains complete.
colors={}
for k,val in P.items():
 if not k.startswith('color-'):continue
 color=val.lstrip('#');colors[k[6:]]={'$type':'color','$value':{'colorSpace':'srgb','components':[round(int(color[i:i+2],16)/255,8) for i in (0,2,4)],'hex':val}}
(out/'artsen.colors.dtcg.json').write_text(json.dumps({'$description':'Artsen v0.5.3 color primitives and light/dark/slate role aliases; DTCG 2025.10 color subset only.','color':colors,'theme':{mode:{k[5:]:{'$type':'color','$value':'{color.'+val[15:-1]+'}'} for k,val in data.items() if val.startswith('var(--ad-color-')} for mode,data in [('light',L),('dark',D),('slate',S)]}},indent=2)+'\n')
# WCAG contrast report

def resolve(key,d):
 s=d[key]
 if s.startswith('var(--ad-'):return resolve(s[9:-1],d)
 return s

def lum(h):
 rgb=[int(h[i:i+2],16)/255 for i in (1,3,5)]
 return sum(a*(b/12.92 if b<=.04045 else ((b+.055)/1.055)**2.4) for a,b in zip((.2126,.7152,.0722),rgb))
def ratio(a,b):
 l=sorted([lum(a),lum(b)]);return (l[1]+.05)/(l[0]+.05)
checks=[]
for ink in ['ink','ink-secondary','ink-muted','accent-text','link','link-hover','link-visited','ether-text']:
 for bg in ['canvas','surface','surface-subtle']:checks.append((ink,bg,4.5))
for bg in ['action','action-hover','action-pressed']:checks.append(('action-ink',bg,4.5))
for bg in ['signal-action','signal-hover','signal-pressed']:checks.append(('signal-ink',bg,4.5))
checks += [('ether-ink','ether',4.5),('ether-text','ether-subtle',4.5),('ink-inverse','surface-inverse',4.5),('selection-ink','selected',4.5)]
for ink in ['success','warning','danger','info']:
 for bg in ['canvas','surface',ink+'-surface']:checks.append((ink+'-text',bg,4.5))
for ink in ['line-strong','focus']:
 for bg in ['canvas','surface','surface-subtle']:checks.append((ink,bg,3))
for i in range(1,7):
 for bg in ['canvas','surface']:checks.append((f'chart-{i}',bg,3))
for ink in ['accent-boundary','nav-active-marker','graph-edge','graph-selection','graph-node-line']:
 for bg in ['canvas','surface','surface-subtle']:checks.append((ink,bg,3))
checks += [('graph-node-label','graph-node-bg',4.5),('nav-active-marker','selected',3),('ink','selected',4.5),('accent-boundary','selected',3)]
report=[]
for mode,d in [('light',L),('dark',D),('slate',S)]:
 allx=P|d|C
 for a,b,threshold in checks:
  x,y=resolve('role-'+a,allx),resolve('role-'+b,allx);r=ratio(x,y)
  report.append((mode,a,b,x,y,r,threshold,r>=threshold))
for r in report:
 if not r[-1]:print('FAIL',r)
print('token count',len(set(P)|set(L)|set(C)), 'checks',len(report),'failed',sum(not r[-1] for r in report))
(out/'contrast-report.csv').write_text('theme,foreground,background,foreground_hex,background_hex,ratio,minimum,pass\n'+'\n'.join(','.join([*r[:5],f'{r[5]:.4f}',str(r[6]),str(r[7]).lower()]) for r in report)+'\n')
# machine validation: all var references in all modes, no cycles, DTCG alias paths.
for d in [P|L|C,P|D|C,P|L|C|compact,P|D|C|expressive,P|S|C,P|S|C|compact,P|S|C|expressive]:
 for k,val in d.items():
  for ref in re.findall(r'var\(--ad-([\w-]+)\)',val):assert ref in d,(k,ref)
  if val.startswith('var('):resolve(k,d)

assert all(r[-1] for r in report), 'Defined color contrast pairs must pass.'
assert set(L)==set(D)==set(S), 'Theme role sets must match.'
