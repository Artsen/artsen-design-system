# Skill reference index

These files are generated snapshots of the v0.5.3 canonical brand release. Distribution 0.5.5 does not alter the token values, colors, fonts, motifs or existing CSS. The top-level skill defines workflow; the released design contract defines design and implementation. Follow explicit user/project scope first.

Start with `brand/BRAND-STANDARDS.md`, `brand/TYPOGRAPHY-ICONS.md`, `brand/AGENTS.md` and `brand/IMPLEMENTATION.md`. Read only the supporting files relevant to the task:

| Need | Reference relative to this directory |
|---|---|
| Exact values and theme/density mappings | `brand/artsen.tokens.json`, `brand/artsen.tokens.css`, `brand/artsen.tokens.scoped.css`, `brand/token-reference.csv` |
| JohnCrafts.com identity, page layouts, activity and interaction | `brand/JOHN-CRAFTS.md` |
| Starter components | `brand/artsen.components.css` |
| Font and icon delivery | `brand/TYPOGRAPHY-ICONS.md`, `brand/artsen.fonts*.google.css`, `brand/artsen.icons.google.css`, `brand/assets/icons/` |
| Symbolic geometry | `brand/assets/motifs/` and its README |
| Examples and browser captures | `brand/examples/`, `brand/previews/`, `brand/specimen.html`, `brand/scope-preview.html`, `brand/typography-google.html` |
| Verification and exceptions | `brand/REVIEW-TEMPLATE.md`, `brand/FONT-PROOF.md`, `brand/VALIDATION.txt`, `brand/TOKEN-LIFECYCLE.md`, `brand/tests/` |
| Implementation priorities | `brand/ADOPTION-ROADMAP.md`, `brand/INTEGRATION-REVIEW.md` |

The release README, old root SKILL.md, original root checksum list and brand-profile.json are intentionally not duplicated inside this skill: they are distribution-level entry points in the complete package, not additional skill manifests. All included brand files are exact copies. The reference version in the historical REVIEW-TEMPLATE is a placeholder; always report the actual adopted version. Prior validation reports are historical evidence, not new adoption tests. Font binaries are not included. The bundled scripts are optional, require the documented local dependencies, and should be inspected and run only in authorized scratch space. No paid calls or external service access is required to use the skill.
