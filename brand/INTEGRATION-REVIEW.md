> Historical context through v0.5.2. Current font/icon choices and release gate are in TYPOGRAPHY-ICONS.md and FONT-PROOF.md.

# v0.5.2 review of the integration assessment

The supplied assessment inspected v0.5.0 and recovered the v0.5.1 release summary. This patch reopened the actual v0.5.1 archive and used it as the implementation baseline. The approved identity is unchanged.

| Finding | v0.5.1 evidence | v0.5.2 disposition |
| --- | --- | --- |
| Prose-link rules override action link states | Reproduced in Chromium: primary link-button foreground was replaced by the prose-link hover color on a light button fill, producing low contrast. | Restrict prose-link styling; regression tests sample button and anchor states in all themes. |
| Layout helpers leak outside Artsen | Reproduced: an unrelated host element matching a layout helper received grid display. | Scope layout helpers to opted-in roots. Optional scoped-only token file avoids document-root variables and color-scheme changes. |
| Nested theme/density aliases | Reproduced: nested light/standard boundary in dark/compact inherited dark background and 14px body type. | Generate complete local alias declarations for explicit `[data-ad-scope]` boundaries. Light/standard defaults at a new scope; set both modes explicitly. |
| Actual fonts | Approved families unavailable to proof runner. | Still BLOCKED: 0/18 real-family probes; 30/30 fallback reflow checks. Follow FONT-PROOF.md; no change to display tracking. |
| Overdeveloped tokens | No usage-driven justification to remove or add roles in this patch. | Preserve every manifest value. Prioritize actual component and adopting-project evidence. |
| Automated validation limited | Prior coverage was primarily reference layouts. | Extend to nested scopes, isolation, actual action states, keyboard, coarse pointer, motion, print and forced colors. Still bounded Chromium checks. |
| Adapters/distribution/living gallery | Proposed; not implemented in baseline. | ADOPTION-ROADMAP.md establishes phases, integration boundaries and exit criteria. No packages or repository existed at the time of this historical review. |

The scoped entrypoint is an opt-in alternative, not an automatically isolated subtree or a universal host-style reset. Complex components should be chosen from real app requirements. Before a public identity release, complete real-font proof and human visual approval. Independent identity/motif reviews and adopting-project accessibility tests remain applicable.
