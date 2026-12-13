"""Offline, structural and integrity validation for Artsen distribution v0.5.4."""
from pathlib import Path, PurePosixPath
import sys, tempfile, subprocess, re, json, zipfile, hashlib, shutil, xml.etree.ElementTree as ET
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import build_agent_packages as builder


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def safe_archive(path):
    with zipfile.ZipFile(path) as z:
        check(z.testzip() is None, f'CRC failure: {path.name}')
        names=z.namelist()
        check(len(names)==len(set(names)), f'Duplicate entry: {path.name}')
        for n in names:
            p=PurePosixPath(n)
            check(not p.is_absolute() and '..' not in p.parts and '\\' not in n and not p.parts[0].endswith(':'), f'Unsafe entry: {n}')
            check(p.suffix.lower() not in builder.FONT_EXTENSIONS, f'Font binary: {n}')
        return {n:z.read(n) for n in names}


def expected_tree(path,prefix=''):
    return {prefix+p.relative_to(path).as_posix():p.read_bytes() for p in builder.files(path)}


def check_skill(name):
    folder=ROOT/'skills'/name
    text=(folder/'SKILL.md').read_text(encoding='utf-8')
    match=re.match(r'\A---\nname: ([a-z0-9-]+)\ndescription: ([^\n]+)\n---\n',text)
    check(match and match.group(1)==name and len(name)<=64 and len(match.group(2))<=200, f'Invalid skill metadata: {name}')
    check(text.encode()==(ROOT/'agents/skill-source'/name/'SKILL.md').read_bytes(), f'Skill source drift: {name}')
    refs=folder/'references'
    snapshot=refs/'brand'
    actual=expected_tree(snapshot)
    expected={k:v for k,v in expected_tree(builder.BRAND).items() if k not in builder.EXCLUDE}
    check(actual==expected,f'Snapshot drift: {name}')
    check((refs/'REFERENCE-INDEX.md').read_bytes()==(ROOT/'agents/REFERENCE-INDEX.md').read_bytes(),'Reference index mismatch')
    expected_manifest=''.join(f'{builder.sha(p)}  brand/{p.relative_to(snapshot).as_posix()}\n' for p in builder.files(snapshot))
    check((refs/'SNAPSHOT.sha256').read_text(encoding='utf-8')==expected_manifest,'Snapshot manifest mismatch')
    for ref in set(re.findall(r'references/[\w./-]+\.(?:md|css|json|txt|csv)',text)):
        check((folder/ref).is_file(),f'Broken explicit reference: {ref}')
    check(len(list(folder.rglob('SKILL.md')))==1,'Nested skill manifest')
    archive=ROOT/'dist'/f'{name}-v{builder.VERSION}.zip'
    check(safe_archive(archive)==expected_tree(folder,name+'/'),f'Standalone skill archive differs: {name}')
    # The copied validation script works without access to the master folder.
    result=subprocess.run([sys.executable,str(snapshot/'tests/check_tokens.py')],cwd=snapshot,check=True,capture_output=True,text=True)
    print(f'PASS {name}: metadata, explicit references, {len(actual)} exact brand files, ZIP bytes, independent token validator.')
    print(result.stdout.strip())


def main():
    names=builder.verify_brand()
    print(f'PASS canonical design manifest: {len(names)} entries plus original manifest.')
    for name in builder.SKILL_NAMES:
        check_skill(name)
    expected=expected_tree(ROOT/'skills','skills/')
    for platform,manifest_path in [('openai','plugin.json'),('claude','.claude-plugin/plugin.json')]:
        z=safe_archive(ROOT/'dist'/f'artsen-design-system-{platform}-v{builder.VERSION}.zip')
        manifest=json.loads(z[manifest_path])
        check(manifest['name']=='artsen-design-system' and manifest['version']==builder.VERSION,'Manifest identity mismatch')
        check(z[manifest_path]==(ROOT/'agents/plugin-manifests'/f'{platform}.json').read_bytes(),'Manifest source mismatch')
        check({n:v for n,v in z.items() if n.startswith('skills/')}==expected,'Plugin skill payload mismatch')
        extra=set(z)-set(expected)
        if platform=='openai':
            check(manifest['$schema']=='https://agent-plugins.org/schemas/1.0.0/plugin.schema.json','Portable schema declaration missing')
            interface=manifest['extensions']['com.openai']['interface']
            for field in ('composerIcon','logo'):
                path=interface[field].removeprefix('./')
                check(path in z,'Missing icon')
                svg=ET.fromstring(z[path]);check(svg.attrib['width']==svg.attrib['height'],'Icon not square')
            check(extra=={manifest_path,'assets/plugin-icon.svg','LICENSE','NOTICE.md'},'Unexpected OpenAI payload')
        else:
            check(extra=={manifest_path,'LICENSE','NOTICE.md'},'Unexpected Claude payload')
        print(f'PASS {platform} plugin archive: exact skills, manifest identity, asset paths and ZIP safety.')
    portable=ROOT/'portable'/f'Artsen-Design-System-v{builder.VERSION}-Agent-Reference.md'
    text=portable.read_text(encoding='utf-8')
    pattern=r'<!-- BEGIN FILE: ([^\n]+?) -->\n````[^\n]*\n(.*?)\n````\n<!-- END FILE: \1 -->'
    parts=re.findall(pattern,text,re.S)
    expected_portable={q.relative_to(builder.BRAND).as_posix() for q in builder.files(builder.BRAND) if q.suffix in {'.md','.css','.json','.html','.svg','.py','.txt'} and q.relative_to(builder.BRAND).as_posix() not in {'MANIFEST.sha256','specimen.html','scope-preview.html','typography-google.html'}}
    check({n for n,s in parts}==expected_portable and len({n for n,s in parts})==len(parts),'Portable brand block inventory')
    for n,s in parts:
        check(s.encode()==(builder.BRAND/n).read_bytes(),f'Portable brand block drift: {n}')
    for name in builder.SKILL_NAMES:
        body=(ROOT/'skills'/name/'SKILL.md').read_text().rstrip()
        check(f'<!-- BEGIN SKILL: {name} -->\n\n{body}\n\n<!-- END SKILL: {name} -->' in text,'Portable skill drift')
    print('PASS no-ZIP edition: exact public brand blocks and 2 exact skill definitions.')
    with tempfile.TemporaryDirectory(prefix='artsen-repro-') as tmp:
        out=Path(tmp);builder.build(out)
        for folder in ('skills','dist','portable'):
            check(expected_tree(out/folder)==expected_tree(ROOT/folder),f'Non-reproducible generated tree: {folder}')
    print('PASS independent build: all generated directories byte-identical.')
    print('PASS distribution checks. NOT RUN: provider-side schema/installation checks, live model activation/evaluations, new browser/font proof, adopting-project verification.')

if __name__=='__main__':
    main()
