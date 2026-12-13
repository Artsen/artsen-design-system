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

The public preview is published at [brand.artsendesign.com](https://brand.artsendesign.com/) using the `artsen-brand` Worker and a dedicated KV namespace, `artsen-brand-public-assets`, bound as `ASSETS`. The direct Static Assets upload was unavailable through the deployment connector, so this release uses versioned KV chunks. Workers and KV usage limits and charges apply. No database is required. Static Assets remains the preferred option for a future deployment pipeline.

Build and validate the complete site first, then run `python site/build_worker.py`. The packer deduplicates byte-identical ZIP payloads, verifies reconstruction of every file, and creates `worker-build/worker.js`, `manifest.json`, `asset-data.bin`, and `kv-upload.json`. Upload the entries in `kv-upload.json` using the Cloudflare KV bulk write API, in small batches if necessary. Verify that all new chunk keys exist before uploading the generated Worker as an ES module with the `ASSETS` KV binding and compatibility date `2026-12-13`. The Worker uses the new content-hash prefix, so older chunks can remain available during deployment or rollback. Keep credentials outside the repository.

The custom domain is already assigned to the Worker. Do not recreate the DNS record or replace unrelated Workers. After deployment, check HTTPS for the home page, token explorer, CSS, downloads and an unknown path. Compare downloaded bytes against the generated files. Rebuild and redeploy after source changes: a GitHub push does not automatically publish to Cloudflare. Do not commit generated output directories.

The public site is a bounded preview, not a production accessibility or font approval.
