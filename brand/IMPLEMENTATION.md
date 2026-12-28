# Applying Artsen v0.5.3

## Quick start (any web stack)
Copy the versioned `artsen.tokens.css` into your project. Import it once before the project's component styles. The starter is optional. Reference pages share `examples/reference.css` for demo-only scaffolding; keep the preview controls out of production unless explicitly needed. Set theme/density on `<html>`; add `ad-root` to the body if using the starter CSS. The CSS-only default with no theme attribute is Paper for compatibility. Reference studio uses Carbon, tools Slate, editorial Paper. See the real examples for code.

```html
<!doctype html>
<html lang="en" data-theme="dark" data-density="standard">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <link rel="stylesheet" href="artsen.tokens.css">
  <link rel="stylesheet" href="artsen.components.css">
</head>
<body class="ad-root">
  <main class="ad-container">
    <h1>Project title</h1>
    <p>Explain the actual task.</p>
    <button class="ad-button" type="button">Primary action</button>
  </main>
</body>
</html>
```

Connect a real action before shipping. Keep forms/links accessible and native. Use framework-specific accessible components if already in the project instead of rebuilding them. Project CSS should reference aliases rather than hardcode visual values:

```css
.project-inspector {
  background: var(--ad-panel-bg);
  color: var(--ad-role-ink);
  padding: var(--ad-panel-pad);
  border-inline-start: var(--ad-stroke-hairline) solid var(--ad-role-line);
}
.project-selected {
  background: var(--ad-role-selected);
  color: var(--ad-role-selection-ink);
  border-inline-start: var(--ad-semantic-selection-width) solid var(--ad-semantic-selection-marker);
}
```

## Platform integration
| Environment | Use |
|---|---|
| HTML / JS | CSS links, native elements, optional classes and progressive enhancement. |
| React / Vue / Svelte | Global tokens at app entry; use accessible component primitives and map their styles to semantic variables. Preserve framework state/routing. |
| WordPress | Enqueue the tokens once; map block styles and theme.json settings deliberately; don't replace a site's existing page builder or client palette. |
| Tailwind / CSS-in-JS | Map framework semantic colors, font roles, spacing and radii to variables; do not generate arbitrary hex/size utilities. Media-query breakpoints are build-time literals. |
| Figma / design tooling | Import the color-only DTCG subset if supported, or use the full JSON manifest as source for variables and styles. Not all aliases or CSS units translate directly. Verify imported values and modes. |
| Native apps | Map primitives into platform color/dimension/font systems; use native scaling and accessibility conventions. Do not treat rem as device pixels. |
| PDF / print / decks | Map visual roles into page styles, print size, page grid, folios, source captions. Use black/white-safe semantics and verify reading order, printer profile and contrast separately. |

## Theme / density decisions
- [John Crafts](JOHN-CRAFTS.md) uses Paper or Carbon at standard density. Give the dark work sections and footer their own `data-ad-scope`, `data-theme="dark"` and `data-density="standard"`. Keep the custom display tracking, pill action and dot behavior local.
- Studio: Carbon + expressive, real project identification and work index first; a purposeful artifact or diagram; neutral primary action only if justified.
- Workbench: Slate + compact or standard, rail, flat lists and inspector; collapse on small screens; minimum touch hit area 44px on coarse pointer.
- Publication/docs: Paper + standard, Source Serif 4 for sustained reading, limited line length, evidence/source metadata and progressive disclosure. Do not force reading text into cards.
- Commerce / client: content first, clear product journey; use client branding when appropriate. Separate reusable behavior from identity.
- H3X experiments: optional Ether and controlled procedural forms; provide opt-in or pause for motion, no essential information dependent on effect.

## Symbolic assets
`assets/motifs/` contains transparent SVG plates in three ink treatments (Paper, Carbon, Slate). Their viewBox and geometry are editable, but they are not logos or replacement action icons. External SVG files cannot inherit host CSS variables: select the right theme-specific asset or inline the geometry and map strokes to `--ad-semantic-motif-ink` and `--ad-semantic-motif-signal`. Add alt text for informational graphics, or empty alt/aria-hidden for decoration. Do not make culturally ambiguous symbols the brand identifier. See BRAND-STANDARDS.md for construction rules.

## Color rules and aliases
`--ad-color-signal` resolves to #FF7096. Use `--ad-role-accent-text`, `--ad-role-link`, `--ad-role-accent-boundary`, `--ad-role-selected` and `--ad-role-signal-action` according to role. Paper foreground #A12E58; dark foreground #FF7096. Bright rose has insufficient contrast as small text on Paper; use dark ink on rose fill. Ether is #B895F4, light-text alternative #6B479E. Use `--ad-role-ether-text`, `--ad-role-ether-boundary` and `--ad-role-ether-ink` for appropriate contrast. Do not equate Ether with hypotheses unless explicitly labeled in a particular chart. Red/warning/success/info/focus remain independent. Low-contrast grid lines are decorative, not essential boundaries.

## Release and QA
From either distribution run `python build_tokens.py` and `python tests/check_tokens.py`. The complete release additionally includes `build_specimen.py`, `build_examples.py`, and `build_motifs.py`; run these to regenerate the visual references. Generated CSS/JSON/HTML and SVGs are deterministic. Run `python tests/check_tokens.py` to verify references, paired contrast, and CSS/manifest agreement. Complete-release-only browser smoke tests need Python Playwright and a Chromium binary (`ARTSEN_CHROMIUM` environment variable, defaults to `/usr/bin/chromium`): `python test_specimen.py` and `python tests/test_examples.py`. A test suite here is evidence about the sample, not certification of any adopting project.

Record version, source paths, selected theme/density, component mapping, actual screenshots, keyboard/reflow results, deviations, unresolved issues, and human review status in the consuming repo. Do not force implementation changes into canonical tokens to solve a one-off problem. Avoid hardcoded color and spacing drift; document semantic exceptions. Print media maps the semantic roles to Paper regardless of the screen theme; actual page-breaking and accessibility still require document-specific review. Explicit `[data-ad-scope]` boundaries rebind primitive, semantic and component values. See the embedding contract below. Media queries require literal breakpoint values. Font files are not distributed; the examples use installed fonts or fallbacks. See `FONT-PROOF.md` for the production typeface gate.

## Embedding and integration contract (since v0.5.2)

For a fully Artsen page, import `artsen.tokens.css` and use the document root theme/density. For an island in a host app, import **only** `artsen.tokens.scoped.css` plus the optional `artsen.components.css`. The scoped file is generated from the same canonical values, not a fork. It leaves the document root and unrelated siblings alone. Within an Artsen page, the root-enabled file also supports nested islands.

```html
<section class="ad-root" data-ad-scope data-theme="slate" data-density="compact">
  <h2>Research workspace</h2>
  <article class="ad-root" data-ad-scope data-theme="light" data-density="standard">
    <h3>Reading view</h3>
    <p class="ad-reading">A Paper article inside a Slate workbench.</p>
  </article>
</section>
```

Set both attributes on each boundary. Default is light/standard; scopes do not automatically inherit mode attributes. Nested aliases resolve locally. Do not use both generated token stylesheets together. The starter scopes its base selectors and layout classes to `.ad-root` (including matching layout classes on the root itself). It is not a Shadow DOM reset or a guarantee against arbitrary host CSS; test cascade order, host rules, portals, native controls, and local width. Workspace breakpoints remain viewport-based; use project-specific container layouts when embedding narrow workspaces. Print remaps every scope to Paper; motion and coarse pointer overrides apply at every scope.

Links styled as buttons use real destinations and variant state styling. Use a native disabled button for an unavailable action, not a disabled-looking anchor. Menu and other complex patterns should use established accessible behavior rather than CSS-only imitations.

Run `python tests/test_integration.py` (Python Playwright plus Chromium) for the scope, button and forced-color smoke tests. The portable edition includes this test. See `ADOPTION-ROADMAP.md` for package and adapter direction; proposed adapters are not installed dependencies.

## Typography and icons (v0.5.3)
Use the canonical loaders and SVG subset described in `TYPOGRAPHY-ICONS.md`. Google-hosted font files are never a runtime requirement for offline applications.
