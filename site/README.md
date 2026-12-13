# Living documentation

The site is generated from the canonical v0.5.3 brand contract and distribution v0.5.5. It adds documentation and live native HTML demonstrations without changing brand values, component styles, or agent skills.

## Build locally

```sh
python -m pip install -r site/requirements.txt
python build_agent_packages.py
python site/build_site.py
python -m http.server 8000 --directory site-build
```

The generated site has no runtime framework, database, or backend dependency. The token explorer reads the generated token index and resolves the values from the actual CSS. Theme and density preferences are stored in the browser. Google Fonts loading is optional; production actual-font approval remains open.

## Check the site

```sh
python -m pip install -r requirements-dev.txt
python -m playwright install chromium
python site/test_site.py
```

The test checks all ten documentation pages at five widths, with three themes and three density modes; it also checks token filtering and native demonstration interactions. In an environment that blocks browser navigation, set `ARTSEN_INLINE_TEST=1` to use exact local CSS and JavaScript embedded in the browser page and substitute the local token data for its fetch. This fallback does not verify HTTP serving or remote font loading. Set `ARTSEN_SCREENSHOTS` to an existing output directory to capture selected pages.

## Cloudflare

The preferred static asset deployment serves the complete `site-build/` output with the custom domain `brand.artsendesign.com`. When using direct module upload instead of Static Assets, run `python site/build_worker.py`. The generated `worker-build/worker.js` entry point imports `asset-data.bin` as a binary module. The packer deduplicates byte-identical content across the ZIP archives, then verifies reconstruction of each file. Upload both modules using the Cloudflare Workers script API. This fallback invokes a Worker for each request; normal Worker usage limits and charges apply. It does not create a paid plan, storage binding, or database.

Rebuild and redeploy after source changes; a repository push does not by itself publish to Cloudflare. Keep credentials outside the repository. Do not commit generated output directories. The public site is a bounded preview, not a production accessibility or font approval.
