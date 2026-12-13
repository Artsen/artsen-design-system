"""Pack the static documentation into a Worker and versioned KV asset chunks.

ZIP member payloads are shared across archives without changing the archives' bytes.
Run build_agent_packages.py and site/build_site.py first.
"""
import base64
import hashlib
import json
import mimetypes
import struct
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'site-build'
TARGET = ROOT / 'worker-build'
TARGET.mkdir(exist_ok=True)
buffer = bytearray()
chunks = {}
manifest = {}

def store(data):
    key = hashlib.sha256(data).digest()
    if key not in chunks:
        chunks[key] = [len(buffer), len(data)]
        buffer.extend(data)
    return chunks[key]

def zip_parts(path, data):
    with zipfile.ZipFile(path) as archive:
        members = sorted(archive.infolist(), key=lambda x:x.header_offset)
        cursor = 0
        for info in members:
            if info.header_offset > cursor:
                yield data[cursor:info.header_offset]
            fields = struct.unpack_from('<IHHHHHIIIHH',data,info.header_offset)
            assert fields[0] == 0x04034b50
            start = info.header_offset + 30 + fields[-2] + fields[-1]
            yield data[info.header_offset:start]
            cursor = start + info.compress_size
            yield data[start:cursor]
        yield data[cursor:]

for path in sorted(SOURCE.rglob('*')):
    if not path.is_file():
        continue
    data = path.read_bytes()
    relative = '/' + path.relative_to(SOURCE).as_posix()
    parts = list(zip_parts(path,data)) if path.suffix == '.zip' else [data]
    offsets = [store(part) for part in parts if part]
    mime = mimetypes.guess_type(path.name)[0] or 'application/octet-stream'
    if mime.startswith('text/') or mime in ('application/javascript','application/json','application/xml','image/svg+xml'):
        mime += '; charset=utf-8'
    manifest[relative] = {'parts': offsets, 'size':len(data),'type':mime,'etag':'"'+hashlib.sha256(data).hexdigest()+'"'}
    assert b''.join(buffer[o:o+n] for o,n in offsets) == data, relative
(TARGET/'asset-data.bin').write_bytes(buffer)
(TARGET/'manifest.json').write_text(json.dumps(manifest,separators=(',',':')))
SHARD_SIZE = 225000
prefix = 'site-' + hashlib.sha256(buffer).hexdigest()[:16] + '-'
shards = [buffer[i:i+SHARD_SIZE] for i in range(0, len(buffer), SHARD_SIZE)]
kv_entries = [{'key': prefix + f'{i:02d}', 'value': base64.b64encode(shard).decode('ascii'), 'base64': True} for i, shard in enumerate(shards)]
(TARGET/'kv-upload.json').write_text(json.dumps(kv_entries,separators=(',',':')))
worker = '''const files = '''+json.dumps(manifest,separators=(',',':'))+''';
const prefix = '''+json.dumps(prefix)+''';
const shardSize = '''+str(SHARD_SIZE)+''';
const shardLengths = '''+json.dumps([len(s) for s in shards])+''';
async function readAsset(asset, env) {
  const needed = new Set();
  for (const [offset,length] of asset.parts) {
    for (let index=Math.floor(offset/shardSize);index<=Math.floor((offset+length-1)/shardSize);index++) needed.add(index);
  }
  const chunks = new Map(await Promise.all([...needed].map(async index=>{
    const data=await env.ASSETS.get(prefix+String(index).padStart(2,'0'),'arrayBuffer');
    if(data===null || data.byteLength!==shardLengths[index]) throw new Error('Missing or incomplete asset chunk');
    return [index,new Uint8Array(data)];
  })));
  const parts=[];
  for (const [start,length] of asset.parts) {
    let offset=start, remaining=length;
    while(remaining>0){
      const index=Math.floor(offset/shardSize), local=offset%shardSize;
      const bytes=chunks.get(index), size=Math.min(remaining,bytes.length-local);
      if(size<=0) throw new Error('Invalid asset range');
      parts.push(bytes.subarray(local,local+size));
      remaining-=size; offset+=size;
    }
  }
  const body=new Blob(parts);
  if(body.size!==asset.size) throw new Error('Invalid asset length');
  return body;
} 
const common = {'X-Content-Type-Options':'nosniff','Referrer-Policy':'strict-origin-when-cross-origin','Content-Security-Policy':"default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; font-src 'self' https://fonts.gstatic.com; img-src 'self' data: blob:; object-src 'none'; base-uri 'none'; frame-ancestors 'self'; form-action 'self'"};
export default { async fetch(request, env) {
  if (!['GET','HEAD'].includes(request.method)) return new Response('Method not allowed',{status:405,headers:{...common,Allow:'GET, HEAD'}});
  let path;
  try { path=decodeURIComponent(new URL(request.url).pathname); } catch { return new Response('Bad request',{status:400,headers:common}); }
  if(path==='/') path='/index.html';
  let status=200;
  if(!Object.hasOwn(files,path)){path='/404.html';status=404;}
  const asset=files[path];
  const headers={...common,'Content-Type':asset.type,'Content-Length':String(asset.size),ETag:asset.etag,'Cache-Control':status===404?'no-store':path.startsWith('/downloads/')?'public, max-age=3600':'public, max-age=300'};
  if(path.startsWith('/downloads/')) headers['Content-Disposition']='attachment; filename="'+path.split('/').pop()+'"';
  if(status===200 && request.headers.get('If-None-Match')===asset.etag){delete headers['Content-Length'];return new Response(null,{status:304,headers});}
  try {
    const body=request.method==='HEAD'?null:await readAsset(asset,env);
    return new Response(body,{status,headers});
  } catch (error) {
    console.error('Asset unavailable',path,error.message);
    return new Response('Asset temporarily unavailable',{status:503,headers:{...common,'Content-Type':'text/plain; charset=utf-8','Cache-Control':'no-store'}});
  }
}};
'''
(TARGET/'worker.js').write_text(worker)
print(f'Packed {len(manifest)} verified files: {sum(x["size"] for x in manifest.values()):,} original bytes, {len(buffer):,} unique bytes.')
