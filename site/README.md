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

The test checks all eleven documentation pages at five widths, with three themes and three density modes; it also checks token filtering, native demonstrations and the independent John Crafts preview at enlarged text sizes. In an environment that blocks browser navigation, set `ARTSEN_INLINE_TEST=1` to use exact local CSS and JavaScript embedded in the browser page and substitute the local token data for its fetch. This fallback does not verify HTTP serving or remote font loading. Set `ARTSEN_SCREENSHOTS` to an existing output directory to capture selected pages.

## John Crafts preview

The guide uses `brand/JOHN-CRAFTS.md` and the application entry in `brand/brand-profile.json`. The four images under `site/previews/` show the published homepage masthead and introduction in Chromium at 1440px and 390px, with reduced motion. The captured area excludes the scrollbar gutter. Open the full-size images to review the mark and portrait. Keep the source artwork and font binaries out of the distribution.

## Cloudflare

The public preview uses the `artsen-brand` Worker at [brand.artsendesign.com](https://brand.artsendesign.com/). The repository is connected to Workers Builds. The native Static Assets configuration is in `wrangler.jsonc`; no Worker entry point, database or KV binding is required by the new deployment.

| Setting | Value |
| --- | --- |
| Repository | `Artsen/artsen-design-system` |
| Production branch | `main` |
| Root directory | `/` |
| Build command | `python -m pip install -r site/requirements.txt && python build_agent_packages.py && python tests/check_distribution.py && python site/build_site.py` |
| Deploy command | `npx wrangler deploy` |
| Preview deploy command | `npx wrangler preview` |
| Asset directory | `site-build/` |

Keep the empty `previews` block in `wrangler.jsonc` so the branch preview command can use the same static assets.

The build copies `site/_headers` and `site/_redirects` into the output. Cloudflare serves existing `.html` paths directly, rewrites `/` to `/index.html`, and returns the custom 404 page for missing paths. Downloads are served as attachments. Do not commit generated output directories.

Push changes to `main` to trigger a production build. Inspect the Workers Builds log and deployment history after each release. Check the homepage, a documentation page, CSS, token data, a download and a missing path. Compare downloadable files with the generated archives when validating a release.

For rollback, use the previous deployment in Cloudflare. The original KV-backed build remains available in repository history and its namespace must be retained until the new deployment is verified and rollback is no longer needed. Do not upload KV chunks during normal development. Keep credentials outside the repository and preserve the existing custom domain.

The public site is a bounded preview, not a production accessibility or font approval.
