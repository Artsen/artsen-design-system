"""Run the reference browser suite without altering committed evidence."""
from pathlib import Path
import os, shutil, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
root = Path(__file__).resolve().parents[1] / "brand"
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
with sync_playwright() as playwright:
    env["ARTSEN_CHROMIUM"] = env.get("ARTSEN_CHROMIUM") or shutil.which("chromium") or playwright.chromium.executable_path
with tempfile.TemporaryDirectory(prefix="artsen-browser-") as tmp:
    brand = Path(tmp) / "brand"
    shutil.copytree(root, brand, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    for test in ("test_specimen.py", "tests/test_examples.py", "tests/test_integration.py", "tests/test_embed_demo.py", "tests/test_typography.py"):
        print(f"Running {test}", flush=True)
        subprocess.run([sys.executable, str(brand / test)], cwd=brand, env=env, check=True)
print("Reference browser checks complete. Real-font proof and assistive-technology review are separate.")
