"""Update the pinned brand manifest after reviewing intentional changes."""
from pathlib import Path
import hashlib
root = Path(__file__).resolve().parents[1] / "brand"
files = sorted(q for q in root.rglob("*") if q.is_file() and q.name != "MANIFEST.sha256" and "__pycache__" not in q.parts and q.suffix != ".pyc")
for q in files:
    if q.is_symlink() or q.suffix.lower() in {".ttf", ".otf", ".woff", ".woff2", ".ttc", ".eot"}:
        raise SystemExit(f"Unexpected brand file: {q}")
(root / "MANIFEST.sha256").write_text("".join(f"{hashlib.sha256(q.read_bytes()).hexdigest()}  {q.relative_to(root).as_posix()}\n" for q in files), encoding="utf-8", newline="\n")
print(f"Manifest: {len(files)} files")
