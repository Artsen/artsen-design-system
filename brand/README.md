# Artsen Design System · 0.5.3

**Order / Signal / Transformation**  
Digital craftsmanship. A dark-first, symbolic, technically precise brand vocabulary for Artsen-owned projects. No logo required.

## Start here
- Human designer: in the full release, open `specimen.html` in a browser; read `BRAND-STANDARDS.md`. The examples work offline from their extracted folder and shared stylesheets. `previews/` contains actual browser captures.
- Coding agent: attach the portable Markdown edition, or extract the full release into a project reference folder, then point the agent at `AGENTS.md`. Copy `HANDOFF-PROMPT.md` into your instruction. `SKILL.md` is a portable skill description (not a platform registration).
- Developer: import `artsen.tokens.css`; optionally add `artsen.components.css`. `IMPLEMENTATION.md` covers common stacks and QA. `artsen.tokens.json` contains every CSS-valued token, all theme/density/media mappings. `artsen.colors.dtcg.json` is a color-only interchange subset.
- Brand assets: `assets/motifs/` contains theme-specific SVG construction plates, not logos. Use one only when purposeful.

## Accepted color direction
Signal Rose `#FF7096`; Ether Violet `#B895F4` expressive secondary; Carbon `#181916`, cool Slate `#080A12`, Paper `#F3F0E8`. All three themes share semantic/component roles. Standard, compact and expressive density modes. The token-only stylesheet defaults to Paper absent an explicit theme, while the studio reference defaults to Carbon.

## Files / ownership
`build_tokens.py` is the authoring source for token values; generated CSS/JSON are the release contract. `build_specimen.py`, `build_examples.py` and `build_motifs.py` produce the reference deliverables. `artsen.components.css` is a reusable, optional starter authored directly, not a full component library. The standards and agent instructions are authoritative for behavior, composition and scope. See `TOKEN-LIFECYCLE.md`, `CHANGELOG.md`, `VALIDATION.txt`, `contrast-report.csv`, `tests/` and `MANIFEST.sha256`. `brand-profile.json` is a machine-readable identity summary. `token-reference.csv` lists the names and resolved standard-density values by theme (the JSON remains the full contract, including responsive/media overrides). `REVIEW-TEMPLATE.md` is the adopting-project QA evidence template.

Public source preview. No external font files or new logo. See the repository license and brand-use notice. The research and WCAG references are linked in the standards. Sample content is illustrative. Human review and adopting-project tests are necessary.

The reference pages use shared relative CSS. Open them from the extracted directory or serve it locally. The preview controls are not production requirements. See `FONT-PROOF.md` for the outstanding production typeface gate.

The v0.5.3 typography and iconography patch is ready for a bounded pilot after the listed regression checks. Run `tests/prove_fonts.py` using official local font inputs as described in `FONT-PROOF.md`; the included diagnostic is blocked and does not approve public branding.

## v0.5.2 integration contract (retained)
`artsen.tokens.scoped.css` is the generated opt-in embed-only alternative to `artsen.tokens.css`. Both support explicit nested scopes. `tests/test_integration.py` checks the repaired contract. `ADOPTION-ROADMAP.md` describes the next implementation phases; framework packages remain proposed.

Open `scope-preview.html` (full release) to exercise a host page with nested independently themed Artsen scopes. In either distribution, `python tests/test_embed_demo.py` verifies the embedding example and regenerates this standalone preview.

## v0.5.3 typography and iconography
Read `TYPOGRAPHY-ICONS.md`. Montserrat and Open Sans are the core Google Fonts; Source Serif 4 and IBM Plex Mono are optional. Material Symbols Sharp is the sole functional icon family. `artsen.fonts.google.css` is an opt-in online core loader; optional loaders are separate. `typography-google.html` (full release only) is the live online proof preview. The offline examples contain verified upstream Sharp SVGs. Font binaries are not bundled.
