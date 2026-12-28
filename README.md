# Artsen Design System

[![License: MIT](https://img.shields.io/badge/code-MIT-4b5563)](LICENSE)
![Design contract 0.5.3](https://img.shields.io/badge/design%20contract-0.5.3-4b5563)
![Public preview](https://img.shields.io/badge/status-public%20preview-FF7096)

Artsen is a framework-independent design system for websites, research tools, and editorial publications. It defines a shared visual language through CSS design tokens, typography, Material Symbols Sharp, and a small set of reusable component styles. Developers and coding agents can use the same contract across different projects without imposing the same page layout on every application.

![Research workbench reference, showing the Slate theme, collapsible navigation, searchable records, and selected record details](brand/previews/workbench-desktop.png)

*The research workbench is a working reference with illustrative records. The capture uses available fonts; the full production font proof is still open.*

**[Browse the living documentation](https://brand.artsendesign.com/)** — foundations, component examples, token explorer and downloadable agent skills. See the [site build and deployment guide](site/README.md).

## Contents

- [Status and scope](#status-and-scope)
- [Design foundations](#design-foundations)
- [Quick start](#quick-start)
- [Agent skills](#agent-skills)
- [Reference examples](#reference-examples)
- [Repository layout](#repository-layout)
- [Development](#development)
- [Documentation](#documentation)
- [Contributing and license](#contributing-and-license)

## Status and scope

The public source preview contains the v0.5.3 design contract and the v0.5.5 distribution tooling. It is suitable for bounded adoption pilots. It is not a complete component framework or a certified accessible product.

| Area | Current state |
| --- | --- |
| Design tokens, root and scoped CSS, themes and density | Available |
| Starter styles for native controls and layouts | Available |
| Studio, publication, research workbench and embedded examples | Available |
| Implementation and review skills | Buildable from source; provider installation and activation not independently verified |
| Font loaders and Material Symbols Sharp SVG subset | Available; full real-font proof pending |
| Living documentation and starter component gallery | Public preview |
| Advanced interactive components and framework adapters | Planned |
| Accessibility | WCAG 2.2 AA target; bounded tests, not a compliance claim |

## Design foundations

The visual direction is called Symbolic Industrialism. Its recurring ideas are order, signal and transformation. Use geometry to explain information or as deliberate artwork. Give content, interaction and readability priority over decorative effects.

![Artsen theme and accent palette](docs/palette.svg)

| Theme | CSS attribute | Intended use |
| --- | --- | --- |
| Carbon | `data-theme="dark"` | Studio sites and expressive compositions |
| Slate | `data-theme="slate"` | Research tools and dense applications |
| Paper | `data-theme="light"` | Reading, documentation and print |

Signal Rose (`#FF7096`) is the signature accent. Ether Violet (`#B895F4`) is an optional expressive color. Use the semantic foreground and action roles for accessible contrast; the raw accent does not work for small text on every surface.

Montserrat is the heading family, and Open Sans is the body and interface family. Source Serif 4 is optional for long-form reading. IBM Plex Mono is optional for code and fixed-width data. Material Symbols Sharp is the functional icon family. Fonts are not bundled.

Choose standard, compact or expressive density according to the task. Use the [brand standards](brand/BRAND-STANDARDS.md) for exact rules and [token manifest](brand/artsen.tokens.json) for values.

## Quick start

Clone the repository. The static examples require no framework, API key, package manager or build step.

```sh
git clone https://github.com/Artsen/artsen-design-system.git
cd artsen-design-system
python -m http.server 8000 --bind 127.0.0.1
```

Open `http://127.0.0.1:8000/brand/specimen.html` to see the component and token reference. Use `brand/typography-google.html` in a connected browser to check the approved typefaces.

### Use the CSS in your project

Copy `brand/artsen.tokens.css` and, if you need the starter components, `brand/artsen.components.css` to your project's assets. Use a pinned commit when adopting the system. The CSS does not require a JavaScript framework.

```html
<!doctype html>
<html lang="en" data-theme="dark" data-density="standard">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Artsen example</title>
  <link rel="stylesheet" href="artsen.tokens.css">
  <link rel="stylesheet" href="artsen.components.css">
</head>
<body class="ad-root">
  <main class="ad-container ad-section">
    <h1>Research library</h1>
    <p>Read the source material and review the evidence.</p>
    <a class="ad-button" href="#sources">Open source list</a>
    <section id="sources"><h2>Sources</h2><p>Add your source records here.</p></section>
  </main>
</body>
</html>
```

For an existing host site, use `artsen.tokens.scoped.css` instead of `artsen.tokens.css`. Set `class="ad-root"`, `data-ad-scope`, `data-theme` and `data-density` on the container. Nested scopes have independent modes. Do not load both token stylesheets. See [implementation](brand/IMPLEMENTATION.md) for font loading, scope and framework guidance.

## Agent skills

Two skills share the same design contract. Use **Implement** to build or migrate an authorized interface. Use **Review** to assess an existing interface without editing it. Neither requires an MCP server.

| Skill source | Purpose |
| --- | --- |
| [artsen-design-implement](agents/skill-source/artsen-design-implement/SKILL.md) | Inspect a project, apply the exact contract, preserve behavior and test the result. |
| [artsen-design-review](agents/skill-source/artsen-design-review/SKILL.md) | Audit token use, accessibility, visual composition and evidence. Read-only by default. |

Generate the self-contained skill folders, provider ZIPs and no-ZIP Markdown reference:

```sh
python build_agent_packages.py
python tests/check_distribution.py
```

For Codex, copy the generated skill folders to the appropriate `.agents/skills/` directory. For Claude Code, use `.claude/skills/`. For a regular chat or project knowledge that cannot accept ZIP files, attach the generated `portable/Artsen-Design-System-v0.5.5-Agent-Reference.md`. The `dist/` folder contains separate skill ZIPs and provider plugin bundles. See [installation and sharing](DISTRIBUTION.md) for the exact paths. Local packaging checks do not establish successful provider-side installation.

## Reference examples

| Example | What to inspect |
| --- | --- |
| [John Crafts](brand/JOHN-CRAFTS.md) | Personal portfolio in Paper and Carbon. Compare the [desktop](site/previews/john-crafts-light-desktop.jpg) and [mobile](site/previews/john-crafts-dark-mobile.jpg) layouts. |
| [Studio](brand/examples/studio.html) | Public project content and an evidence diagram; Carbon, expressive density. |
| [Publication](brand/examples/research.html) | Reading measure, metadata, source references and relationship notation; Paper. |
| [Workbench](brand/examples/workbench.html) | Search, navigation rail, record inspector and status; Slate, compact density. |
| [Embedded interface](brand/scope-preview.html) | Nested theme and density boundaries within a host page. |
| [Typography and icons](brand/typography-google.html) | Online font loading and icon samples. |

<picture>
  <source media="(prefers-color-scheme: light)" srcset="brand/previews/research-desktop.png">
  <img src="brand/previews/studio-desktop.png" alt="Reference composition with a featured Site Ledger project and evidence relationships" width="960">
</picture>

The theme and density selectors in the reference pages are demonstration controls, not requirements for production navigation.

## Repository layout

```text
brand/                 Canonical tokens, starter CSS, assets, examples and tests
agents/                Skill source, reference index and provider manifests
docs/                  Documentation guidance and visual assets
site/                  Living documentation build and deployment guide
tests/                 Distribution checks
build_agent_packages.py  Generate skills, ZIPs and portable Markdown
```

Generated `skills/`, `dist/` and `portable/` folders are local build outputs. Edit the canonical files rather than generated copies. See [token lifecycle](brand/TOKEN-LIFECYCLE.md) and [changelog](CHANGELOG.md).

## Development

Python 3.10 or later is sufficient for token generation and agent packaging. Browser tests also require Python Playwright and Chromium. Use an isolated Python environment.

```sh
python brand/build_tokens.py
python brand/tests/check_tokens.py
python build_agent_packages.py
python tests/check_distribution.py
```

The brand manifest pins the release source. When changing the brand deliberately, regenerate its derived files, review changes, and run `python tools/update_brand_manifest.py` before generating agent packages. Do not use that command to hide unexplained changes.

For browser smoke tests, install the pinned development requirements and Chromium:

```sh
python -m pip install -r requirements-dev.txt
python -m playwright install chromium
python tools/run_browser_checks.py
```

The runner uses the Playwright Chromium binary or the `ARTSEN_CHROMIUM` environment variable. It runs in a scratch copy because some historical scripts write result files and screenshots. It does not overwrite committed evidence. See [validation](brand/VALIDATION.txt) for historical scope and [font proof](brand/FONT-PROOF.md) for the remaining real-font checks. Test the actual adopting project before a production release.

## Documentation

| Guide | Use it for |
| --- | --- |
| [Brand standards](brand/BRAND-STANDARDS.md) | Color, type, spacing, geometry, composition and component rules |
| [Typography and icons](brand/TYPOGRAPHY-ICONS.md) | Google Fonts, local SVGs and offline delivery |
| [Implementation](brand/IMPLEMENTATION.md) | CSS integration, nested themes, density and QA |
| [Review template](brand/REVIEW-TEMPLATE.md) | Recording implementation evidence and exceptions |
| [Adoption roadmap](brand/ADOPTION-ROADMAP.md) | Proposed components, adapters, documentation and release gates |
| [Documentation style](docs/WRITING.md) | Clear technical writing and evidence-based review |

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md) for issue reports, changes and review requirements. See [SECURITY.md](SECURITY.md) for security reporting.

Original implementation code, tokens, documentation and skill instructions are available under the [MIT license](LICENSE). [NOTICE.md](NOTICE.md) explains the separate terms for Artsen artwork, trademarks, third-party icons and fonts.
