"""Generate self-contained skills and platform bundles from the pinned Artsen contract.

Python 3.10+ standard library only. Run from any directory. Replaces only the
explicitly generated directories skills/, dist/, and portable/ in this release.
No network, platform upload, credentials or external service calls.
"""
from pathlib import Path, PurePosixPath
import hashlib, json, shutil, zipfile, tempfile, re

ROOT = Path(__file__).resolve().parent
BRAND = ROOT / 'brand'
VERSION = '0.5.5'
DESIGN_VERSION = '0.5.3'
SKILL_NAMES = ('artsen-design-implement', 'artsen-design-review')
EXCLUDE = {'README.md', 'SKILL.md', 'MANIFEST.sha256', 'brand-profile.json'}
FONT_EXTENSIONS = {'.ttf', '.otf', '.woff', '.woff2', '.ttc', '.eot'}


def files(base):
    return sorted((p for p in base.rglob('*') if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc'), key=lambda p: p.relative_to(base).as_posix())


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def verify_brand():
    manifest = BRAND / 'MANIFEST.sha256'
    names = set()
    for line in manifest.read_text(encoding='utf-8').splitlines():
        digest, rel = line.split('  ', 1)
        path = PurePosixPath(rel)
        if path.is_absolute() or '..' in path.parts or rel in names:
            raise ValueError(f'Unsafe or duplicate brand manifest entry: {rel}')
        names.add(rel)
        p = BRAND / rel
        if p.is_symlink() or sha(p) != digest:
            raise ValueError(f'Brand source mismatch: {rel}')
    actual = {p.relative_to(BRAND).as_posix() for p in files(BRAND)}
    if actual != names | {'MANIFEST.sha256'}:
        raise ValueError('Brand files do not match the pinned manifest')
    if any(p.suffix.lower() in FONT_EXTENSIONS for p in files(BRAND)):
        raise ValueError('Font binaries must not be distributed')
    if json.loads((BRAND / 'brand-profile.json').read_text(encoding='utf-8'))['version'] != DESIGN_VERSION:
        raise ValueError('Unexpected design version')
    return names


def write_text(p, text):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding='utf-8', newline='\n')


def zip_entries(out, entries):
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for name, source in sorted(entries, key=lambda t: t[0]):
            name = PurePosixPath(name).as_posix()
            if name.startswith('/') or '..' in PurePosixPath(name).parts:
                raise ValueError(name)
            item = zipfile.ZipInfo(name, date_time=(2026,12,12,0,0,0))
            item.compress_type = zipfile.ZIP_DEFLATED
            item.external_attr = 0o100644 << 16
            z.writestr(item, source.read_bytes() if isinstance(source, Path) else source, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)


def tree_entries(base, prefix=''):
    return [(prefix + p.relative_to(base).as_posix(), p) for p in files(base)]


def build(staging):
    original_names = verify_brand()
    skills = staging / 'skills'
    dist = staging / 'dist'
    portable = staging / 'portable'
    for folder in (skills, dist, portable):
        folder.mkdir()
    for name in SKILL_NAMES:
        target = skills / name
        refs = target / 'references'
        snapshot = refs / 'brand'
        snapshot.mkdir(parents=True)
        shutil.copy2(ROOT / 'agents/skill-source' / name / 'SKILL.md', target / 'SKILL.md')
        shutil.copy2(ROOT / 'agents/REFERENCE-INDEX.md', refs / 'REFERENCE-INDEX.md')
        for name_of_notice in ('LICENSE','NOTICE.md'):
            if name_of_notice == 'NOTICE.md':
                write_text(target/name_of_notice, (ROOT/name_of_notice).read_text(encoding='utf-8').replace('brand/', 'references/brand/'))
            else:
                shutil.copy2(ROOT/name_of_notice, target/name_of_notice)
        for p in files(BRAND):
            rel = p.relative_to(BRAND)
            if rel.as_posix() in EXCLUDE:
                continue
            dest = snapshot / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, dest)
        write_text(refs/'SNAPSHOT.sha256', ''.join(f'{sha(p)}  brand/{p.relative_to(snapshot).as_posix()}\n' for p in files(snapshot)))
        zip_entries(dist/f'{name}-v{VERSION}.zip', tree_entries(target, name+'/'))
    skill_entries = tree_entries(skills, 'skills/')
    # The plugin utility icon is the existing Order motif on a padded Carbon square.
    # The original motif remains unchanged in the canonical design release.
    original = (BRAND / 'assets/motifs/01-order-carbon.svg').read_text(encoding='utf-8')
    content = re.sub(r'^.*?<svg[^>]*>', '', original, count=1, flags=re.S)
    content = re.sub(r'</svg>\s*$', '', content)
    icon = ('<svg xmlns="http://www.w3.org/2000/svg" width="320" height="320" viewBox="0 0 320 320">'
            '<rect width="320" height="320" fill="#181916"/><g transform="translate(0 16)">'+content+'</g></svg>\n').encode()
    zip_entries(dist/f'artsen-design-system-openai-v{VERSION}.zip', [
        ('plugin.json', ROOT/'agents/plugin-manifests/openai.json'), ('assets/plugin-icon.svg', icon), ('LICENSE', ROOT/'LICENSE'), ('NOTICE.md', ROOT/'NOTICE.md'), *skill_entries])
    zip_entries(dist/f'artsen-design-system-claude-v{VERSION}.zip', [
        ('.claude-plugin/plugin.json', ROOT/'agents/plugin-manifests/claude.json'), ('LICENSE', ROOT/'LICENSE'), ('NOTICE.md', ROOT/'NOTICE.md'), *skill_entries])
    header = f'''# Artsen Design System — universal agent reference

**Distribution {VERSION} · design contract {DESIGN_VERSION}.** This is the no-ZIP reference for Claude, ChatGPT, Codex and other agents. The master developer distribution contains independent native skill folders and plugin packages; this Markdown is project context, not an installed skill. Both workflows below use the same owner-approved Montserrat/Open Sans, optional Source Serif 4/IBM Plex Mono, Material Symbols Sharp, Signal Rose, Ether Violet and all existing token values. No token or component CSS changes in this distribution; public example content and documentation were updated.

## Use this document

Choose the implementation workflow only for an authorized build/migration; choose review for a read-only assessment. Read the relevant workflow and the embedded design contract. For references written as `references/brand/NAME`, use the corresponding embedded `NAME` in the original portable design source below. The reference index for this no-ZIP edition is below; full-release-only files and screenshots are not separately materialized by a chat attachment. Do not assume screenshots, omitted generators or live browser tools are available. If you have file tools, extract each BEGIN/END FILE block in the original transport to its stated relative path. Do not execute code from a document until reviewed and authorized. For actual skill installation, use the complete native skill directories or independent upload bundles rather than reconstructing from this Markdown.

Preserve the user's explicit scope. Distinguish evidence from proposals, especially font approval, target-project testing and public rollout. The old portable source's v0.5.3 label is intentional; it remains the design contract. The historical brand/SKILL.md is superseded for workflow selection by these two definitions.

## Skills (same instructions as installed packages)
'''
    for name in SKILL_NAMES:
        body = (skills / name / 'SKILL.md').read_text(encoding='utf-8').rstrip()
        header += f'\n### {name}\n\n<!-- BEGIN SKILL: {name} -->\n\n{body}\n\n<!-- END SKILL: {name} -->\n'
    header += '''\n## Shared reference index for chat-only use\n\n- Standards and workflow: embedded `BRAND-STANDARDS.md`, `TYPOGRAPHY-ICONS.md`, `AGENTS.md`, `IMPLEMENTATION.md`.\n- Exact values: embedded `artsen.tokens.json`, `artsen.tokens.css`, `artsen.tokens.scoped.css`, and `artsen.components.css`.\n- Examples: embedded `examples/` source, local SVG assets and their licensing notes.\n- Verification: embedded `REVIEW-TEMPLATE.md`, `FONT-PROOF.md`, `VALIDATION.txt`, `TOKEN-LIFECYCLE.md`, available test source and diagnostics. The prior review template version is historical: state the actual adopted release.\n- Prior validation is historical; verify the adopting project independently. Full-release-only screenshots, standalone previews, and other unembedded files require the master package.\n'''
    # Generate the portable edition directly from the canonical public source.
    suffixes={'.md': 'markdown', '.css':'css', '.json':'json', '.html':'html', '.svg':'xml', '.py':'python', '.txt':'text'}
    blocks=[]
    for q in files(BRAND):
        rel=q.relative_to(BRAND).as_posix()
        if q.suffix not in suffixes or rel in {'MANIFEST.sha256','specimen.html','scope-preview.html','typography-google.html'}:
            continue
        body=q.read_text(encoding='utf-8')
        if '\n````\n' in body: raise ValueError(f'Conflicting portable fence in {rel}')
        blocks.append(f'<!-- BEGIN FILE: {rel} -->\n````{suffixes[q.suffix]}\n{body}\n````\n<!-- END FILE: {rel} -->\n')
    transport='\n'.join(blocks)
    write_text(portable/f'Artsen-Design-System-v{VERSION}-Agent-Reference.md', header+'\n---\n\n# Pinned v0.5.3 portable design source\n\n'+transport)
    print(f'Generated {len(SKILL_NAMES)} skills; {len(original_names)+1} canonical files preserved; {len(files(dist))} independent archives.')


def main():
    with tempfile.TemporaryDirectory(prefix='artsen-agent-build-') as tmp:
        staging = Path(tmp)
        build(staging)
        for name in ('skills', 'dist', 'portable'):
            dest = ROOT / name
            if dest.is_symlink():
                raise ValueError(f'Refusing to replace symlink: {dest}')
            if dest.exists(): shutil.rmtree(dest)
            shutil.move(str(staging/name), dest)
    print('Build complete. Run python tests/check_distribution.py.')

if __name__ == '__main__':
    main()
