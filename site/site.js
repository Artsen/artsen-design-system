'use strict';
const root = document.documentElement;
const THEMES = ['dark','slate','light'];
const DENSITIES = ['standard','compact','expressive'];
const get = id => document.getElementById(id);
function stored(key, choices, fallback) { try { const v = localStorage.getItem(key); return choices.includes(v) ? v : fallback; } catch (_) { return fallback; } }
function persist(key,value) { try { localStorage.setItem(key,value); } catch (_) {} }
function feedback(message) { const el = get('site-feedback'); if (el) el.textContent=message; }
for (const [key, choices, fallback] of [['theme',THEMES,'dark'],['density',DENSITIES,'standard']]) {
 const el = get('site-'+key); if (!el) continue;
 const apply = v => { root.dataset[key]=v; el.value=v; persist('artsen-docs-'+key,v); document.dispatchEvent(new Event('artsen-mode')); };
 apply(stored('artsen-docs-'+key,choices,fallback));
 el.addEventListener('change',()=>apply(el.value));
}
const nav=get('site-nav-toggle');
if(nav) { nav.setAttribute('aria-expanded','false'); nav.addEventListener('click',()=>{const next=nav.getAttribute('aria-expanded')!=='true'; nav.setAttribute('aria-expanded',String(next)); nav.textContent=next?'Close contents':'Contents';}); }
async function copyText(value) {
 try { await navigator.clipboard.writeText(value); feedback('Copied to clipboard.'); }
 catch (_) { const area=document.createElement('textarea'); area.value=value; area.setAttribute('aria-label','Copy this text'); area.readOnly=true; const dialog=get('copy-dialog'); if(!dialog){feedback('Clipboard unavailable. Select the code and copy it manually.');return;} get('copy-content').replaceChildren(area); area.className='ad-input'; dialog.showModal(); area.focus(); area.select(); }
}
for(const button of document.querySelectorAll('[data-copy-target]')) button.addEventListener('click',()=>{const source=get(button.dataset.copyTarget);if(source)copyText(source.textContent);});
for (const button of document.querySelectorAll('[data-demo-action]')) button.addEventListener('click',()=>{ get('demo-action-status').textContent=button.textContent.trim()+' selected. No project data was changed.'; });
const dialog=get('demo-dialog');
if(dialog){ get('demo-open').addEventListener('click',()=>dialog.showModal());dialog.addEventListener('close',()=>{get('dialog-status').textContent=dialog.returnValue==='confirm'?'Example confirmed.':'Example closed.';get('demo-open').focus();});}
const form=get('demo-form');
if(form){ form.addEventListener('submit',e=>{e.preventDefault();get('form-status').textContent='Example validated. No information was sent.';});form.addEventListener('reset',()=>get('form-status').textContent='Example reset.'); }
const fontStatus=get('font-status');
if(fontStatus && document.fonts){
 const fonts=['Montserrat','Open Sans','Source Serif 4','IBM Plex Mono'];
 Promise.all(fonts.map(async f=>{try{const matches=await document.fonts.load('400 16px "'+f+'"','Artsen Design 0123'); return [f,matches.length>0 && matches.every(x=>x.status==='loaded')];}catch(_){return [f,false];}})).then(results=>{fontStatus.replaceChildren(); for(const [f,ok] of results){const row=document.createElement('p'); row.textContent=f+': '+(ok?'requested webfont loaded':'webfont not verified; fallback may be in use');fontStatus.append(row);} });
}
for(const img of document.querySelectorAll('[data-motif]')){const update=()=>{img.src='/brand/assets/motifs/'+img.dataset.motif+'-'+({dark:'carbon',slate:'slate',light:'paper'}[root.dataset.theme])+'.svg';};update();document.addEventListener('artsen-mode',update);}
const table=get('token-rows');
if(table){
 const filter=get('token-query'), group=get('token-group'), count=get('token-count'), empty=get('token-empty');
 let rows=[];
 const varPattern=/var\(--ad-([\w-]+)\)/g;
 const render=()=>{
  const q=filter.value.toLowerCase().trim(); const cat=group.value;
  const styles=getComputedStyle(root); const frag=document.createDocumentFragment(); let shown=0;
  for(const item of rows){const [name,kind,declared,reserved]=item;const resolved=styles.getPropertyValue('--ad-'+name).trim(); if(cat!=='all'&&cat!==kind) continue;if(q&&!['--ad-'+name,kind,declared,resolved,reserved?'reserved':''].join(' ').toLowerCase().includes(q))continue;shown++;
   const tr=document.createElement('tr'); const cell=document.createElement('td');const code=document.createElement('code');code.textContent='--ad-'+name;cell.append(code);if(reserved){const s=document.createElement('span');s.className='ad-caption token-reserved';s.textContent='Reserved';cell.append(s);}tr.append(cell);
   const val=document.createElement('td');if(/^#[0-9a-f]{6}$/i.test(resolved)){const chip=document.createElement('span');chip.className='token-chip';chip.style.backgroundColor=resolved;chip.setAttribute('aria-hidden','true');val.append(chip);} const value=document.createElement('code');value.textContent=resolved||'(not defined in this scope)';val.append(value);if(declared!==resolved){const alias=document.createElement('code');alias.className='token-declared';alias.textContent=declared;val.append(alias);}tr.append(val);
   const c=document.createElement('td');c.className='token-copy-cell';const b=document.createElement('button');b.type='button';b.className='ad-button ad-button--secondary site-copy';b.textContent='Copy';b.setAttribute('aria-label','Copy token '+name);b.addEventListener('click',()=>copyText('var(--ad-'+name+')'));c.append(b);tr.append(c);frag.append(tr);
  }
  table.replaceChildren(frag);count.textContent=shown+' of '+rows.length+' tokens';empty.hidden=shown!==0;
 };
 fetch('/data/token-index.json').then(r=>{if(!r.ok)throw Error('Token data unavailable');return r.json();}).then(data=>{rows=data;const groups=[...new Set(rows.map(x=>x[1]))].sort();for(const k of groups){const opt=document.createElement('option');opt.value=k;opt.textContent=k;group.append(opt);}filter.disabled=false;group.disabled=false;render();}).catch(()=>{count.textContent='Token data could not load. Download the JSON manifest instead.';});
 filter.addEventListener('input',render);group.addEventListener('change',render);document.addEventListener('artsen-mode',render);get('token-clear').addEventListener('click',()=>{filter.value='';group.value='all';render();filter.focus();});
}
