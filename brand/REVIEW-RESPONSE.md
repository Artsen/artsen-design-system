> Historical context through v0.5.2. Current font/icon choices and release gate are in TYPOGRAPHY-ICONS.md and FONT-PROOF.md.

# Disposition of Claude's v0.5.0 third antipattern review

Claude's supplied review independently verified A–I from the second review in the v0.5.0 source and found the bounded pilot ready. The v0.5.1 patch addresses the new findings without changing the approved palette, font families or any of the 488 token values.

| Finding | Action | Evidence / disposition |
|---|---|---|
| Real-font proof | Added executable `tests/prove_fonts.py`, face metadata and weight checks, Chromium rendered-font probes, tracking sheet and 100/200% root text-scale layout checks. | BLOCKED: approved font binaries unavailable in this runtime; the negative diagnostic has 0/18 matching face probes. See FONT-PROOF.md. Positive path requires official local fonts and human tracking review. |
| Findings shown as a peer | Move Findings below the evidence lattice, use a distinct derived arrow from Page and explicit output label; remove meaningless perimeter edges. | Corrected and browser-checked; mobile text equivalent remains. Diagram is conceptual, not a schema or pipeline. |
| Stock cube reading | Replace Order with open modular hexagonal cells; retain the other four motifs. | Corrected design decision; independent perception and public identifier review remain open. |
| Borrowed image opacity | Remove the nonsemantic decorative frame rather than merely restyling it. | No frame and no borrowed image-opacity use in the figure; token remains available for its intended role. |
| Private work entries | Separate public featured Site Ledger from a labeled private/local research list; provide substantive descriptions and no private repository links. | Corrected presentation; private descriptions omitted from the public edition; no fabricated demos. |
| Repeated motif caveats | Consolidate targeted-review history and the public-identifier gate in `assets/motifs/README.md`. | Corrected documentation. Historical notes retained as history. |
| Blind identity comparison | Leave for independent human review against matched dark/pink-accent references. | Pending; no self-certified differentiation claim. |

An additional text-scaling diagnostic found page overflow in four configurations. Shared stacks/groups, rail sizing, reference layout tracks and table containment were corrected; the final fallback diagnostic passed all 30 example/viewport/text-scale combinations. All regular browser and token checks pass. This is not a full accessibility audit.

**Disposition:** ready for bounded pilot subject to adopting-project QA. Public brand rollout remains blocked on real-font evidence and owner approval; independent motif review applies before public-identifier use. No live projects or library records were changed.

## Previous review history (historical)

# Disposition of Claude's v0.4 second antipattern review

| Finding | v0.5 action | Status / evidence |
|---|---|---|
| A — sterile neutral overcorrection | Featured Site Ledger evidence map on a true 60-degree construction; Signal marks the derived finding. Native text alternative at narrow widths. Asymmetric content-led composition and five-stage service descriptions. | Implemented and rendered; independent identity recognition not yet tested. |
| B — private repository links | Checked repository visibility via GitHub: Site Ledger public; other project references omitted. Remove the three private links, identify private/local work explicitly. | Corrected in the reference; private descriptions omitted from the public edition. Site Ledger source read, public visibility confirmed, browser external navigation not tested. |
| C — small labels/status | 14px compact and standard label role, labeled preview controls, textual status variants in records, library and inspector. | Implemented; browser checks labels and state change. |
| D — overbroad link wrapping | Remove generic `anywhere` link rule, opt-in URL/ID class. Real IDs use `ad-break-id`. | Implemented. |
| E — research provenance | Actual metadata, abstract, two real W3C citations (PROV-DM and WCAG 2.2), evidence/claim/hypothesis terminology and observed/inferred/uncertain edges; note remains illustrative. | Implemented and rendered; internal references resolve. |
| F — borrowed rail tokens | Add semantic selection-marker and selection-width aliases; rail aliases now refer to them, workbench and implementation guide use them directly. | Implemented; prior token names preserved. |
| G — copied helpers | Extract one examples/reference.css; mark theme/density controls as demo-only. | Implemented; linked example sources; test harness inlines the exact CSS in restricted environment. |
| H — numeric quota tests | Replace process/portfolio count assertions with content, link and semantic checks; derive library/record count comparisons from actual records. | Implemented; targeted filter test checks known sample identity. |
| I — stale references | Update current migration and chromatic headings; qualify full-release-only specimen, motif builder, previews and test files. | Corrected. |
| Original finding 10 — font proof | Keep actual font families and provisional tracking; add FONT-PROOF.md. | NOT RUN: no actual fonts installed; upstream retrieval unsuccessful. |
| Broader motif association | Simplify Order to open branches in hexagon and Relationship to linked triangle vertices without central ring. Document Deathly Hallows association. Orientation remains asymmetric. | Targeted check/redraw only; independent cultural/trademark review remains open. |

## Release disposition
Ready for a bounded research/documentation pilot subject to adopting-project checks. Expressive branding remains a candidate for human review, not an automatic production approval. The approved palette is unchanged. No existing project was edited. Full font proof, independent logo-less recognition, broader cultural clearance, forced-colors and screen-reader checks remain open. Review the screenshot sheet rather than infer visual quality from the test count.

## Previous review history

# Disposition of Claude's v0.3 antipattern review

| Finding | v0.4 action | Status / remaining work |
|---|---|---|
| 1 Tracked uppercase labels | Opt-in caps, semantic index restricted to genuine IDs, at most one justified kicker; remove labels from reference pages | Corrected; browser asserts record IDs and no default uppercase. Gallery labels identify specimens or token roles. |
| 2 Stock hero | Replace with real Artsen work index and featured Site Ledger conceptual flow; one neutral primary repository action | Corrected; actual repository target not live-tested. |
| 3 Five-cross arrangement | Redrawn asymmetric registration ticks; same new shape in specimen and generated variants | Corrected targeted resemblance; broader cultural review remains. |
| 4 Decorative technical plate | Replace with explicitly labeled conceptual assessment flow; remove fake numbers/grid/angle chrome | Corrected. |
| 5 Palette familiarity | Keep approved colors; use actual project content, geometry with information and restrained chrome | Improved; independent blind recognition test remains open. |
| 6 Forced triads | Five real portfolio projects, five process stages, four research sections, four workbench records; retain three actual navigation tasks | Corrected examples; no numeric quota. |
| 7 Arbitrary values | SVG graph type/stroke/edge styles reference tokens; local helpers moved outside ad- namespace | Corrected highlighted instances; intrinsic SVG coordinates and responsive literals remain legitimate geometry/build inputs. |
| 8 Portable contract | Mark full-release-only items; embedded examples and exact stylesheet/manifest available; include handoff and lifecycle | Corrected and extraction-tested. |
| 9 Repetition | Short agent contract delegates visual rules to standards; concise footers and skill | Improved; source of truth clarified, not mechanically removing all repetition. |
| 10 Display tracking | -0.025em provisional | Changed; actual Archivo proof not performed. |
| 11 Interactions | No forced headline breaks, no redundant modal, truthful inventory title, button semantics and explicit Clear | Corrected and tested. |
| 12 Token proliferation | Mark reserved by reference scan; preserve distinct semantic roles and compatibility | Deferred removals until cross-project usage evidence. |
| 13 CSS details | Root break-word, anywhere only on links/code/IDs; simplify status by removing redundant stripe | Corrected starter. |

No live Artsen projects or antipattern-library records changed. The original palette and philosophy remain authoritative. The supplied review was the basis for the corrective release; no claim that the revised samples independently pass every entry in the antipattern library.
