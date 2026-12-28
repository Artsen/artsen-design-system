# Artsen Design / Brand standards
Version 0.5.3 · December 2026 · Color direction approved; corrective working release

**Direction: Symbolic Industrialism.** Precision over decoration. Make the structure visible, make the content useful, and reserve expressive design for places where it communicates something. The system is deliberately independent of the logo. Artsen is the maker identity; Artsen Design is its commercial design and engineering expression. A project may adopt the foundations without adopting every visual convention. See the identity architecture and symbolic grammar below.


## 00 / Identity architecture and meaning

**Positioning:** Digital craftsmanship: building tools, systems and experiences that make complex things understandable and useful. Artsen derives from Crafts / arts and crafts, and the family identity should bridge creative making, technical precision and independent inquiry. The brand may be intellectually curious and a little subversive without sacrificing trust or usability.

**Working signature:** Find the signal. **Three conceptual operations:** Order → Signal → Transformation. Order is the structure, signal is the relevant observation or intentional intervention, transformation is the useful result. This is a creative metaphor, not a scientific model of cognition or a mystical claim. The established five-stage service process (Discover, Design, Develop, Deploy, Defend) can coexist; do not force every workflow into three stages. No new logo is proposed in this revision.

| Expression | Default direction | Symbolic intensity |
|---|---|---|
| [JohnCrafts.com](JOHN-CRAFTS.md) | Personal portfolio in Paper or Carbon, standard density, Montserrat and Open Sans | The JC dot connects the mark, greeting and navigation. A monochrome portrait sits over rose and teal. |
| ArtsenDesign | Paper or Carbon; vivid Signal, strong asymmetry, confident craft | Deliberate: construction studies and selected expressive compositions |
| h3x.xyz | Slate/Carbon; controlled distortion, procedural geometry and experiments | Experimental: recursive/animated motifs, opt-in effects and reduced motion |
| Research tools | Slate or Paper; compact or standard; task-first | Functional: selection, evidence relationships, provenance and transformation diagrams |
| Independent client brands | Client's own visual identity | Shared engineering foundations only where appropriate |

The family shares typography, spacing, component anatomy, navigation behaviors, accessible defaults and a geometric vocabulary. It need not share one UI layout, every color or a logo. Do not treat research tools as an excuse to decorate tasks with sigils.

### Color meaning and evidence

Distinguish three levels: (1) research-backed tendencies, (2) deliberate artistic meaning, and (3) observed usability or perception in an actual product. Color–emotion research supports associations, not predictions about the personality or behavior of every viewer. Warm saturated hues tend to be associated with higher arousal and power; dark tones may carry negative associations; pink can carry positive associations; cool hues tend toward lower arousal. Culture, language, context, lightness and saturation modify responses. The exact rose hue has not been validated as a personal-brand psychological instrument. No color communicates a fixed trait such as trust or genius. Test intended impressions with actual audiences.

| Family | Authored meaning | Use |
|---|---|---|
| Carbon / Void | Potential, unknown, beginnings | Dramatic negative space; dark canvas |
| Graphite / Matter | Structure, constraint, craft | Frameworks, surfaces, boundaries |
| Alloy / Measure | Precision, observation | Metadata, measuring marks, secondary elements |
| Paper / Knowledge | Clarity, manifestation | Long-form content, calm reading |
| Slate / Computation | Information, analysis | Dense technical applications |
| Signal / Vitality | Agency, attention, intervention, transformation | Selected moments, key findings, brand expression |
| Ether / Possibility | Abstraction, unexplored ideas, speculation | Optional expressive artwork and deliberately labeled abstract concepts; never a second default action color |

The visual tension between a nearly monochrome field and one warmer, vivid accent is intentional. Do not confuse this with a finding that the colors cause these psychological states. Red danger, amber warning, green success, blue information and blue keyboard focus retain their independent meanings. No color-only interaction or chart meaning.

### Approved chromatic identity

| Family | Primitive | Value | Role |
|---|---|---|---|
| Void | carbon-950 | #10110F | Potential / negative space |
| Carbon | carbon-900 | #181916 | Warm dark canvas |
| Matter | graphite-700 | #363833 | Structure |
| Alloy | alloy-400 | #A5A59A | Measurement |
| Paper | paper-1 | #F3F0E8 | Clarity |
| Signal Rose | signal-400 | #FF7096 | Agency / creative attention |
| Ether Violet | ether-400 | #B895F4 | Possibility / abstraction |

The palette moves toward pink, not a generic purple AI aesthetic. Rose is the single signature; Ether is a secondary expressive accent, not the default navigation, link, focus, or CTA color. No signature pink-to-purple gradient. On Paper, use darker accessible rose and ether foregrounds, never raw bright accents for small text or essential boundaries. Slate is derived from the the earlier research workspace saved interface. All Carbon, Slate, Paper neutrals and functional status families are unchanged from v0.2. Signal aliases intentionally retain their names but change values. Violet chart/visited-link primitives remain separate from Ether.

| Step | Signal Rose | Ether Violet |
|---|---|---|
| 100 | #FFE3EB | #E6D9FC |
| 300 | #FFABC1 | — |
| 400 | #FF7096 | #B895F4 |
| 500 | #F25A84 | — |
| 600 | #B83B66 | — |
| 700 | #A12E58 | #6B479E |
| 800 | #792443 | — |
| 950 | #421F30 | #302341 |

The symbolic contrast is intentional: **Void → Structure → Signal** describes the palette; **Order → Signal → Transformation** describes the creative process. These are different but related metaphors. Rose adds humanity and expression to the technical foundations; violet reinforces abstraction and mystery without competing with the main signal. No claim that color scientifically measures personality. No evidence of audience response to the exact palette yet.

## 01 / Design principles

- **Purpose before ornament.** Begin with a task, audience, content inventory and information hierarchy; choose components afterward.
- **Editorial hierarchy.** Use strong headlines, quiet body type, aligned metadata, a deliberate reading order and progressively disclosed details. Important conclusions belong early; technical detail follows.
- **Geometry and negative space.** Use a clear grid, 4px spatial rhythm, straight rules and relatively square controls. Align left edges, baselines and repeated boundaries. Let content determine a layout, not cards.
- **Restrained signal.** Neutral foundations with vivid Signal Rose accents used sparingly for emphasis, identification or selection. Primary actions are ink-on-paper or paper-on-ink by default. Signal is not a default error color.
- **Honest materials.** Use flat solid surfaces, meaningful photographic or technical illustration, real product screens and legible diagrams. Avoid faux depth, unnecessary gradients, excessive shadows, stock decorative AI illustrations and text baked into images.
- **Human review.** AI may propose a layout or code; a human approves the actual rendered page, interaction, content, and exceptions. Originality is judged by composition and usefulness, not by arbitrary visual novelty.

## 02 / Source of truth and scope

`build_tokens.py` is the authoring source; edit it and regenerate. `artsen.tokens.json` is the full released machine-readable CSS-value manifest. `artsen.tokens.css` is the equivalent generated implementation, using the `--ad-` namespace. `artsen.colors.dtcg.json` is a DTCG 2025.10 color-only interchange subset (not a full DTCG-compliant system or a Figma import guarantee). Token names express primitive values, semantic roles, type roles and component roles. Prefer component/semantic aliases in application code; primitives are appropriate when designing deliberate expressive assets. Do not introduce one-off raw hex, pixel or motion values into reusable components without documenting the reason.

Root usage: `<html data-theme="dark" data-density="compact">`. Theme defaults to light, density to standard. Use `data-theme="dark"` for warm Carbon and `data-theme="slate"` for the research-workspace-derived cool dark workbench theme. All three map the same semantic color roles; no project-specific raw colors are needed. `data-density="expressive"` increases body size, section spacing and control size. Set the root theme explicitly in Artsen reference applications (Carbon default for the studio, Slate for workbenches, Paper for publications). The stylesheet still defaults to light for backward compatibility if no theme attribute is supplied. Explicit nested boundaries are supported: use `class="ad-root" data-ad-scope data-theme="light" data-density="standard"` and set both mode attributes. At a scope boundary, omitted attributes reset to Paper/standard, not the parent’s choices. For host pages use `artsen.tokens.scoped.css` instead of the root-enabled file. It writes no document-root tokens or color-scheme. Import the optional starter only within `.ad-root`; ordinary prose links and action links have separate state styling. Responsive breakpoints remain viewport-based, not container-based. Portaled overlays must be mounted inside their owning scope or explicitly given that scope’s modes. Media breakpoints are literal 30/48/64/80/96rem build inputs (CSS custom properties cannot be used directly in media queries). Print media forces Paper semantic color roles independently of screen preferences. For native/print translate rem sizes using platform conventions rather than treating web CSS as a universal unit.

Token architecture: primitive → semantic → component → atom → molecule → organism → template/page. A token is a named value, an atom is a functional UI building block. In this release named variables cover the foundation and baseline component hooks; the system is not a complete production component library. Add specialized tokens only when there is a demonstrated cross-project need. Do not force an unrelated client's identity into Artsen's palette.

### Modes

| Mode | Role | Default body | Control min height | Section spacing |
|---|---|---:|---:|---:|
| Standard | General site, forms, documentation | 16px | 44px | 80px |
| Compact | Dense mouse/keyboard workbench | 14px | 32px | 48px |
| Expressive | Studio, marketing, editorial | 18px | 52px | 112px |

Sizes in CSS are rem except where a physical CSS pixel is appropriate. Compact mode on coarse-pointer devices restores 44px control/target sizes; dense controls elsewhere must still meet WCAG target-size and spacing requirements. Density affects rhythm, not accessibility or content hierarchy. On narrow viewports use less section padding where needed; avoid fixed heights for text.

## 03 / Color

The visual anchors are Carbon 900 #181916, Graphite 700 #363833, Alloy 400 #A5A59A, Paper 1 #F3F0E8 and Signal 400 #FF7096 (Signal Rose). Paper is intentionally warm; Carbon is subtly warm-green. The full palette, statuses, chart colors and semantic mappings are in the token files. For light mode small links use Signal 700 #A12E58; for dark mode use Signal 400 #FF7096. Use underlines for inline links, not color alone. Success, warning, danger and information all have separate foreground, surface and line roles. Use labels and icons where useful in addition to color. Chart palette has six series; do not rely on color alone: use direct labels, patterns, marker shapes or line styles. Chart gridlines are intentionally subdued; important axes use chart-axis. Decorative rules do not need control-boundary contrast. Use line-strong for essential control boundaries, never line alone. Signal buttons use dark ink and `--ad-button-signal-line`; important light-theme rose markers use `--ad-role-accent-boundary` rather than raw Signal 400. Signal is not sufficient as a small-text or sole state indicator on Paper. The accent remains common to all themes. Ether has separate expressive, ink, text, subtle and boundary aliases. Use `--ad-role-ether-text` for legible text, `--ad-role-ether-boundary` for meaningful strokes, `--ad-role-ether` with `--ad-role-ether-ink` for an intentional expressive color field. Its graph use must still include labels or shapes. Do not use disabled ink for enabled text. Focus uses a blue semantic role (not rose) so focus is distinct from selection and warning. Use a neutral gap around the focus ring and check contrast on the actual adjacent background.

As a composition heuristic, dominant neutral occupies ~75%, contrasting structure ~20%, and accent ~5%. These proportions are not a WCAG requirement and need not apply to data visualizations or expressive posters. No routine gradients, glows, glass, neon or heavy layered shadows. A gradient may encode a defined transformation in a diagram or progress visualization when it has a textual equivalent; it is not a default decorative treatment. A standalone editorial image may depart with a documented art-direction reason.

## 04 / Typography

Approved typefaces (not bundled): Montserrat for display and headings, Open Sans for body, controls and navigation, Source Serif 4 for optional sustained editorial reading, IBM Plex Mono for code, identifiers and genuinely fixed-width technical data. Use the Google Fonts CSS API via the optional loaders for online sites; use licensed local WOFF2 or SVG assets for local-first/offline applications. See TYPOGRAPHY-ICONS.md for loading, licensing and proof. The offline specimen uses installed faces or fallbacks. Choose appropriate language coverage before deployment. Body copy and navigation are not all-caps. Avoid excessive tracking in normal body text. Do not compress text to fit a rigid box.

| Role | Font | Default size | Weight | Line-height | Tracking |
|---|---|---:|---:|---:|---:|
| Display | Montserrat | 64px (fluid 40–80px) | 700 | 1.04 | -.025em (provisional) |
| H1 | Montserrat | 48px (fluid 32–48px) | 700 | 1.16 | -.025em |
| H2 | Montserrat | 32px | 600 | 1.16 | -.025em |
| H3 | Montserrat | 24px | 600 | 1.16 | -.025em |
| H4 | Montserrat | 20px | 600 | 1.16 | -.025em |
| Lead | Open Sans | 20px | 400 | 1.6 | 0 |
| Body | Open Sans | 16px | 400 | 1.6 | 0 |
| Small body | Open Sans | 14px | 400 | 1.45 | 0 |
| Label | Open Sans | 14px | 600 | 1.45 | 0 |
| Caption | Open Sans | 12px | 400 | 1.45 | 0 |
| Index | IBM Plex Mono | 12px | 500 | 1.35 | 0 (opt-in caps: .055em) |
| Code | IBM Plex Mono | 14px | 400 | 1.6 | 0 |
| Reading | Source Serif 4 | 18px | 400 | 1.7 | 0 |

Use semantic HTML heading structure independently of visual sizes; generally one descriptive page-level H1, no skipped heading levels for style. Left-align text; body measure 65ch (75ch upper target), avoid full justification, preserve zoom and text spacing overrides. Tabular numerals for numeric comparisons; no mono for normal paragraphs. Use the 11px primitive only for rare nonessential dense annotations, not controls or content required to complete tasks. Typography is a system, not a reason to use every size on one screen. Index typography is reserved for actual record IDs, figure/table identifiers, codes and meaningful sequences; never use it for marketing copy, section eyebrows, navigation or decorative version chrome. Use sentence case by default; `.ad-index--caps` is opt-in when the identifier requires uppercase. Use at most one editorial kicker per page, only when it clarifies context. Display tracking is provisionally −0.025em until proofed in actual Montserrat across sizes and language samples.

## 05 / Geometry, layout, and rhythm

Spacing in nominal px: 0, 2, 4, 6, 8, 12, 16, 20, 24, 32, 40, 48, 56, 64, 80, 96, 112, 128, 160. The 2/6px values are for optical microadjustments; most elements use 4px multiples. Semantic spacing: inline 8, stack 16, group 32, section 80, panel 16. Separate different ideas with more space than related ideas. Use spacing before adding borders. On mobile use one-column composition as the default. At 48rem use an 8-column grid; at 64rem use 12 columns; 4 columns at small widths. Gutters 16/24/32px; grid gaps 16/24px. Suggested maximum containers 44rem reading, 76rem standard, 96rem wide. Sidebar 16rem, inspector 22rem; collapse or rearrange both where content requires it. Avoid automatic equal-column bento grids; use asymmetric proportions with intentional alignments.

Radii 0, 2, 4, 8, 12px, full. Default panels square, controls 2px, popovers 4px, circular avatars only where roundness is meaningful. Radius 8/12px are exceptions for cases with explicit ergonomic or media requirements. Borders 1px, meaningful emphasis/focus 2px, signal rules 4px. Use rules, indentation and surface tone for hierarchy; elevation only for a floating layer or dialog. Never give each section a shadowed container. Z-layer sequence 0, 10, 20, 30, 40, 50, 60, 70; native modal dialogs use the browser top layer rather than a magic z-index. Standard aspect ratios 1:1, 3:4, 4:3, 3:2, 16:9, 21:9; never crop essential content or data.


### Symbolic geometry — construction rules

| Motif | Authored meaning | Permitted use | Constraint |
|---|---|---|---|
| Hexagon and 60°/120° axes | Order, connection, modular structure | Isometric diagrams, image masks, editorial plates, research graphics | Do not use hexagons as default controls or tile backgrounds everywhere |
| Three marked points or repeated units | Three operations / relationships | Editorial sequences, visual punctuation, series identifiers | Group by meaning first; three is not a required count |
| Asymmetric nested registration marks and interrupted axes | Axis, orientation, focus, recurrence | Registration marks, diagram anchors, subtle personal art | Never replace standard add/close/medical/navigation icons with ambiguous marks |
| Nested frames / convergence | Recursion and transformation | Input-process-output diagrams, stages, before/after, procedural media | Every nested boundary must add information; avoid nesting panels for decoration |
| Negative space / interruption | The unknown, deliberate absence | Asymmetric layouts, cutouts, cropped motifs | No loss of text, navigation, hit areas or accessibility |

Geometry primitives: `--ad-geometry-angle-acute: 60deg`, `--ad-geometry-angle-obtuse: 120deg`, `--ad-geometry-angle-third: 120deg`, motif stroke 1.5px, strong motif stroke 3px, registration unit 12px, gap 4px, dot 6px, ratio 3:2, decorative opacity 0.18. All have named values in the manifest. The 4px orthogonal UI grid remains canonical; 60-degree geometry belongs in intentional graphics, not angled reading columns. Use the same geometry through multiple scales; keep symbols independently understandable where used for information. Registration motifs are personal authored marks, not claims of historically unique or supernatural meaning. Check proposed graphics for established religious, political, medical or other cultural meanings before publishing. Intersecting equilateral triangles, for example, may read as a hexagram rather than a unique Artsen motif; use the open, modular hexagonal lattice instead for the default Order construction. Its incomplete cell suggests extensibility without reading as a closed isometric cube. The v0.3 Orientation motif resembled the five-cross Jerusalem cross; v0.4 replaced it with asymmetric registration ticks. v0.5 removes the enclosed triangle/circle/axis combination from Order and Relationship; v0.5.3 revises Order into an open lattice to avoid the stock cube reading. Review remaining and new motifs for cultural meanings; see the motif README for the targeted check. Screen readers receive a meaningful description or decorative exclusion as applicable.

Do not add fake coordinates, figure numbers, grids or brackets to make art look technical. A signature graphic should answer: what is being structured, where is the signal, what changes? If the graphic cannot answer, use it only as explicitly decorative editorial art or remove it. Do not use low-contrast opacity for essential information.

## 06 / Atoms and behavior

All sizes and colors below have corresponding CSS tokens. Atoms should keep native behavior and semantics rather than recreating standard browser controls. Use component aliases for consistency.

| Element | Visual contract | Behavior and states |
|---|---|---|
| Button | 44px standard min height, 2px radius, 16px inline padding, 14px semibold; neutral primary, outline secondary, Signal special, danger explicit | Default, hover, active, focus-visible, disabled, pending; label describes action; pending preserves label or conveys status |
| Inline link | Semantic link ink, underline | Hover, focus, visited where relevant; navigate rather than trigger actions |
| Input / select / textarea | Surface, 1px strong border, 2px radius, 12px inline padding, visible 14px label, 6px label gap | Default, hover, focus, populated, disabled, readonly, invalid; associate hint and error, never substitute placeholder for label |
| Checkbox / radio | 20px visible indicator with 44px hit area standard; square box vs round radio | Checked/unchecked, mixed for checkbox, focus, disabled; native semantics |
| Switch | Reserve for immediate reversible on/off setting; visible label and state | Space toggles, no ambiguous toggle icons, no toggle for irreversible submit |
| Icon | Material Symbols Sharp; 16/20/24/32px, standard weight 400, fill 0, grade 0, optical size 24 | Text alternatives or accessible name for icon-only buttons, decorative icons aria-hidden |
| Divider / signal rule | 1px neutral separation, 4px accent rule | Decoration only unless semantic separator conveys structure |
| Status label | 12px, 2px radius, 4px block and 8px inline padding; status color plus text | Noninteractive status not a button; labels describe state |
| Progress | 4px track with labeled value; distinguish loading vs measured progress | Native progress or correct role; announce meaningful updates, indeterminate has no fabricated percentage |
| Tab / navigation | Flat nav, active underline and strong ink; no pill cluster | Correct tab or link semantics, selected/current state, documented keyboard behavior |
| Tooltip | Inverse surface, 12px text, 2px radius, 8px padding | Hover and focus, dismissible, no critical information exclusively in tooltip |
| Table row | 44px minimum standard, subtle row separators, numbers right-aligned with tabular figures | Real headers and caption, sort state announced, horizontal scroll on small screens if needed |
| Code | Subtle surface, 14px mono, 16px padding | Select/copy, horizontal scroll only if needed, preserve wrapping for ordinary text |
| Dialog / popover | Flat surface, 4px radius, limited shadow, 24px dialog padding | Dialog focus trap/return, Escape if appropriate, nonmodal popover doesn't trap; use native or proven primitives |
| Avatar | 40px, round | Meaningful alternative if identity not already conveyed by text; initials fallback |

Design each component for loading, empty, error, disabled, long content, narrow layouts, keyboard, touch and reduced motion as applicable. Use native buttons, links, labels and inputs, and WAI-ARIA APG for custom patterns. Atoms form labeled fields, search/filter controls, alert notices and menus; these compose into forms, navigation, tables, workbenches and report templates. This release includes an optional, framework-neutral `artsen.components.css` starter and, in the full release only, the interactive specimen. The starter covers typography, buttons, links, fields, native selection controls, progress, statuses, tables, dialogs, navigation rail, layout utilities and focus. The other components are behavioral/design contracts, not production-ready implementations. Do not replace native semantics with custom elements just to use the stylesheet.


### research-workspace-derived navigation and workbench pattern

Observed in the an archived research-workspace source and render: a collapsible vertical icon rail (52px / 260px), 36px navigation rows and 25px icons; useful paper list and research views. Rounded 18/24px containers and desktop-like fixed widths produced excess nesting and mobile overlap. Preserve the navigation affordance and cool palette, not the defects. Updated pattern: collapsed rail 56px, expanded 256px, 44px row target, 24px icon, 1.5px stroke, 2px active marker, 8px icon gap, 6px rail pad, 2px control radius. Use `--ad-rail-*` aliases. Label all destinations, preserve accessible names when labels collapse, use current-page semantics for routing (the specimen uses local view-toggle buttons), expose the rail toggle with an accessible name/state, and retain keyboard focus. On narrow screens, use a full-width disclosure or drawer rather than squeezing the content into a second narrow column. Long paper titles must wrap or truncate with a usable full-text affordance; primary content remains scrollable and takes precedence over a fixed inspector. A navigation rail is optional, never default for editorial pages. No requirement that every site has three destinations.

### Graph and data grammar

Use dedicated `--ad-graph-*` aliases for visible edges, node boundaries, labels, selection, node sizes (12px default / 16px selected), stroke (2px), edge widths (1px/2px), inferred dash (6 3), uncertain dash (2 3), and label size (12px). For an evidence graph, a project may use circle = claim, square = evidence, diamond = hypothesis, solid = observed link, dashed = inferred, dotted = uncertain. Define an explicit legend and preserve meaning in non-graph alternatives. These are suggested schema-dependent mappings, not universal definitions; other graph domains must declare their own mapping. Use the accent as a highlight or a selected-node ring, not as a substitute for evidence or confidence. Categorical series must also use shapes, labels or patterns; contrast against canvas alone does not prove series are distinguishable. Subdued edges can be decorative context only; meaningful relationships require sufficient contrast. Provide keyboard-accessible search/list or table alternatives for canvas visualizations; make labels zoomable or disclosed. Avoid fake data in shipped products.

## 07 / Motion, iconography, imagery, and data

Time tokens: 0, 100, 160, 240, 320ms. Ease standard cubic-bezier(.2,0,0,1); enter (0,0,.2,1); exit (.4,0,1,1). Default 160ms color/border transitions. Use motion to clarify causality, state or orientation—not to make a page feel alive. Avoid parallax, endless shimmer, bounce, entrance animations for every section, and transitions on all properties. Reduced motion sets durations to zero. No essential information may depend on animation. Decorative motion may be paused or removed. Skeletons need truthful loading states, and failures need usable recovery.

Use Material Symbols Sharp as the single functional icon family; do not mix Sharp, Rounded, Outlined or other libraries. The default is unfilled, weight 400, grade 0, optical size 24. Retain SVG stroke tokens for diagram geometry, not as Material font axes. Use filled selected icons only when state meaning warrants it; text and accessible state remain required. Brand logos, scientific notation and Artsen's own expressive motifs are exceptions, not competing UI icon systems. Use familiar icons for recognizable actions and words when recognition is uncertain. Technical diagrams favor orthogonal rules, numbered callouts, restrained line weights and honest scale. Charts show units, source, time range, denominator, labels and accessible data alternative. Don't fabricate trends or meaningless metrics for decorative effect.

Signature motif (optional): real index numbers, register marks and short Signal rules. Use it in one intentional location per composition, not behind every heading. Real photography: controlled light, deliberate cropping, documentary intent, subtle desaturation if useful. Editorial illustration should arise from a concept; do not default to a random abstract AI-generated image. Avoid meaningless wireframes, fake code, generic glowing orbs, pseudo-scientific graphics and repeating grain that reduces contrast.

## 08 / Application-specific composition

**John Crafts.** Pair the stacked name and JC mark with a first-person introduction. Keep the greeting’s period Signal Rose in both themes. Use underlined link text in the theme’s link color and a neutral, fully rounded primary action. Alternate the page canvas with dark work sections, show projects through illustrations and use ruled rows for writing. The [John Crafts profile](JOHN-CRAFTS.md) covers responsive type, the portrait, focus, motion and the activity calendar. These choices apply only to the personal site.

**Studio/marketing:** lead with identification and real work, not a generic benefit promise. Use a primary action only when a user has an obvious next task. A project index, real artifact or genuine diagram may lead; contact and proof follow the actual information architecture. Vary section heights and proportions with content. Avoid cookie-cutter hero → three cards → logos → testimonials → CTA when it is not the right narrative.

**Research/docs:** standard mode, reading measure, title/abstract and source metadata, numbered sections, evidence links, tables, figure captions and clear limitations. Use serif selectively for sustained reading. Details after findings, clear close. A report should work in black and white and not rely on full-bleed screen backgrounds.

**Workbench/software:** compact mode only where density earns its keep. Use a purposeful workspace, flat lists, tables, aligned data, side-by-side comparison when useful, progressive disclosure in inspectors and a prominent task action. Reserve cards for independent objects, not layout wrappers. Give meaningful empty/error states and undo or confirmation for destructive actions. Map/research/data products can have different layout architectures without different fundamental tokens.

**E-commerce:** standard mode, legible price and product title, clear variants and availability, trustworthy shipping/returns information, accessible cart and checkout. Don't turn product comparisons into marketing cards with arbitrary badges.

**Print/PDF:** use Paper/Carbon or pure white/black as output demands; 10–12pt body target, 1.4–1.6 line spacing, 18–24mm margins as a starting point, numbered headings, consistent figure captions and page folios, source notes. Convert to printer profile/proof for CMYK; hex values are not certified CMYK equivalents. No mandatory large dark fills. Verify PDF structure, bookmarks, reading order and accessibility separately; WCAG web checks alone do not certify a PDF.

## 09 / Anti-generic design acceptance gate

Before shipping, answer these questions with actual evidence, not an automated self-rating:

1. **Purpose:** Can a reviewer state the page's main purpose and next action after a brief scan? Is there content specific to the project rather than invented filler?
2. **Composition:** Does the hierarchy work in grayscale? Are edges and type baselines aligned? Is each panel justified by grouping or function? Remove unnecessary frames, badges, pills and icons. No repeated default card layouts, gratuitous gradients, glassmorphism, rounded-everything, excessive eyebrows, generic slogans or icon-driven decoration.
3. **Identity:** Use shared geometry, type, restraint and accent deliberately. A page should be recognizable without the logo; symbols should be meaningful or explicitly decorative, but it should not look like a reskin of every other Artsen project. Compare adjacent products at matched viewport sizes. Count kickers and monospace labels; justify each as real metadata, and verify that count and composition follow content rather than forced triads. Check for generic slogan/CTA/diagram stacks and ornamental technical chrome. A motif must either encode real information or be explicitly decorative.
4. **Accessibility:** Test WCAG 2.2 AA criteria, including keyboard-only operation, visible/not-obscured focus, target size (24 CSS px minimum subject to WCAG exceptions; Artsen aims 44 by default), contrast, zoom/reflow, text spacing, reduced motion, accessible names, and screen-reader smoke tests. Use automated tools plus manual review. No color-only meaning. Test forced-colors where relevant. Don't mistake a contrast report for full WCAG conformance.
5. **Robustness:** Test 320, 390, 768, 1024 and 1440 CSS px widths, real long content, localization expansion, empty/partial/error/loading data, and touch. No page-level horizontal overflow; contained tables and code may scroll when necessary. Don't obscure focused controls under sticky bars.
6. **Engineering:** Token references resolve, no unauthorized colors or sizes, actual browser screenshots reviewed, interaction tests pass, no inert UI or fake controls. Respect platform conventions, use native behavior first, monitor performance and avoid unnecessary dependencies. Human reviewer signs off on content and behavior; record exceptions and owner.

## 10 / Adoption, versioning and research

Start with the CSS in one pilot website, one research/documentation experience and one compact product view. Collect screenshots and notes on actual content, not a blank component gallery. Then proof the approved typefaces, validate color appearance on target displays, build accessible component implementations, automate contrast and token linting, and create a visual regression baseline. Use version tags: 0.x experimental, major for breaking token contracts, minor for additive tokens, patch for compatible corrections; retain aliases for deprecation and document migration. Store project-specific extensions separately (`--project-*`). No new primitive unless a real need cannot be met by the existing scale. Source-of-truth manifest and CSS must stay in sync. Record token proposal, rationale, usage, contrast evidence, and reviewer. A brand decision can be revisited when user evidence or content needs justify it.

### v0.5.3 migration and validation

All 488 v0.5.2 token names remain available. v0.5.3 changes six existing literal font values or aliases and adds seven font/icon primitives; the palette and all other existing values and mode mappings are unchanged. Display tracking remains −0.025em (provisional), and index tracking remains normal. The two shared selection aliases introduced in v0.5.0 separate selected-state appearance from rail-specific tokens. Compact field labels now retain the 14px minimum. The index component now defaults to sentence case and normal tracking; use the opt-in modifier for required uppercase. See `TOKEN-LIFECYCLE.md` for reserved contracts and candidate aliases. Do not remove same-valued tokens that serve different semantic roles without usage and migration evidence. `build_tokens.py` is the source; generated CSS, JSON and DTCG subset are the contract. `AGENTS.md` governs agent workflow; `IMPLEMENTATION.md` describes integration; `VALIDATION.txt` records measured checks.

References (consulted 10 December 2026):
- Jonauskaite & Mohr, *Do we feel colours? A systematic review of 128 years of psychological research linking colours and emotions* (2025): https://doi.org/10.3758/s13423-024-02615-z
- Jonauskaite et al., *Universal Patterns in Color-Emotion Associations Are Further Shaped by Linguistic and Geographic Proximity* (2020): https://doi.org/10.1177/0956797620948810
- Elliot & Maier, *Color Psychology: Effects of Perceiving Color on Psychological Functioning in Humans* (2014): https://doi.org/10.1146/annurev-psych-010213-115035
- DTCG Format 2025.10, stable community specification, not W3C Recommendation: https://www.designtokens.org/tr/2025.10/format/
- WCAG 2.2: https://www.w3.org/TR/WCAG22/
- WAI ARIA Authoring Practices: https://www.w3.org/WAI/ARIA/apg/
- USWDS tokens and principles: https://designsystem.digital.gov/design-tokens/ and https://designsystem.digital.gov/design-principles/
- Carbon typography, spacing, and geometry: https://www.carbondesignsystem.com/building-blocks/foundations/typography/type-sets ; https://www.carbondesignsystem.com/building-blocks/foundations/spacing/overview ; https://www.carbondesignsystem.com/building-blocks/foundations/2x-grid/overview
- GOV.UK layout and spacing: https://design-system.service.gov.uk/styles/layout/ and https://design-system.service.gov.uk/styles/spacing/
- Brad Frost, Atomic Design: https://atomicdesign.bradfrost.com/chapter-2/

**Limitations:** Artsendesign.com was not accessible during initial research; this is an authored brand direction informed by prior Artsen design preferences and the an offline research-workspace example, not an extraction of a complete existing identity. No font files, logo, proprietary imagery, full component framework, complete DTCG conversion, native implementation or formal accessibility certification are included. Contrast CSV measures specified solid-color pairs only. The color direction has been accepted; individual project layouts and exceptions still require human review. The supplied v0.5.3 captures use installed Open Sans and fallback fonts for the other families. The executable proof in FONT-PROOF.md records actual rendered faces, not just declared CSS families; public brand typography remains provisional.

## Expressive composition gate (v0.5)
For Artsen studio and expressive editorial work, preserve at least one purposeful visual decision distinctive to the content: an asymmetric composition, an actual artifact, or a construction that explains relationships. Do not require a motif for every page. Geometry must either convey information or be honestly presented as decorative artwork. The studio reference uses 60-degree placement to organize Site Ledger evidence around persistent Page identity; the finding is a distinct derived output below that evidence structure, connected by an explicit directional dependency. It is the single focal Signal moment. Perimeter edges are omitted because neighboring channels do not assert relationships with one another. This is an authored conceptual illustration, not a product architecture diagram. Do not invent public portfolio details or link inaccessible/private repositories. Confirm actual public routes and owner approval before publishing private project descriptions.

Keep visible field labels at 14px or larger in all densities. Status text is meaningful and uses the status component rather than caption styling. Ordinary prose links inherit break-word; use `.ad-break-url` for literal URLs and `.ad-break-id` for long identifiers only. Use `--ad-semantic-selection-marker` and `--ad-semantic-selection-width` for non-rail selected states. `examples/reference.css` and preview theme/density selectors are reference-only scaffolding. Do not copy them blindly into a product.

For identity review, compare rendered pages at matched viewports with names/logos removed, using an independent reviewer; ask which structural traits they recognize and why. Test recognition rather than stipulating a motif count or a fixed layout. This independent perception check is pending. See FONT-PROOF.md for the open typeface gate.
