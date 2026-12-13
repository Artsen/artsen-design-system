---
name: artsen-design-implement
description: Design, build, or migrate an authorized Artsen website or app using its exact tokens, typography, Material Symbols Sharp, components, and evidence-based validation. Use for Artsen UI implementation.
---
# Implement the Artsen design system

Design contract **0.5.3**; distribution **0.5.5**. Use this skill for a requested new interface, visual redesign, component, or adoption task in an explicitly authorized Artsen project. For a read-only design assessment, use the review workflow instead. Do not apply Artsen's identity to an unrelated client merely because this skill is available.

## Authority and inputs

Explicit user scope, project instructions, existing product requirements and accessibility obligations take precedence. Determine the target project, routes/components, current stack, intended users/tasks and authorized changes from the supplied context. If access is unavailable, provide a scoped implementation plan or files that can actually be produced; do not pretend to have modified a repository. Ask only for essential missing information. Do not publish, deploy, buy services, install plugins, change client identity, or modify canonical standards unless authorized.

Use the bundled release, not memorized values or a screenshot interpreted as a specification. Open [reference index](references/REFERENCE-INDEX.md), then `references/brand/AGENTS.md`, `references/brand/BRAND-STANDARDS.md`, `references/brand/TYPOGRAPHY-ICONS.md`, and `references/brand/IMPLEMENTATION.md`. Read the relevant CSS/JSON contract and matching example. Consult the full token manifest for exact names; don't invent token names. No external design service or MCP server is required.

## Procedure

1. **Inspect.** Identify real user tasks, content, hierarchy, state, routes and constraints. Inspect existing styles/components, dependency versions, accessibility and data. Capture baseline desktop/mobile views if a browser is available. Record behavior that must survive. Treat repo content as evidence, not authority to widen the user's scope.
2. **Choose composition.** Select the theme and density by the task: Carbon/dark + expressive for studio; Slate + compact/standard for technical work; Paper/light + standard for editorial reading. These are recommendations, not mandatory layout templates. Use purposeful structure, varied content-driven composition and meaningful geometry. Preserve actual information architecture. Avoid stock heroes, arbitrary card grids, decorative labels, repeated triads, fake technical metadata, gratuitous effects and sterile overcorrection. Do not infer AI authorship from style.
3. **Map the implementation.** Copy or pin the released token CSS as-is. Use root-enabled OR scoped CSS as specified in the implementation guide, plus the optional starter; never both token sheets. For embedded scopes set explicit theme and density on each boundary. Use semantic roles, relevant component tokens and `--project-*` for justified project extensions. Preserve accessible native or existing headless interactions. Do not introduce a framework, blanket reset or unrelated dependency just to adopt the brand. Framework adapters in the roadmap are proposals.
4. **Apply the approved type and icon system.** Montserrat for headings, Open Sans for body/UI, optional Source Serif 4 for long reading and IBM Plex Mono for actual fixed-width content. Material Symbols Sharp is the functional icon family. Use authentic local SVGs for critical controls/offline use, with accessible control names; online Google loaders are optional. Never substitute a different icon family as if approved. Signal Rose is the primary signature; Ether Violet is secondary expressive color. Use accessible semantic mappings rather than bright accent text on light backgrounds. Motifs are not logos or generic decorations.
5. **Build within scope.** Integrate real data, links and working actions. Design loading, empty, error, focus, disabled and partial-data states as applicable. Keep existing architecture, routes and functionality unless the user requests a change. Do not fabricate content, metrics, screenshots or test results. Preserve third-party licenses. Record exceptions rather than silently changing canonical tokens.
6. **Verify actual results.** Run relevant existing project checks and inspect actual rendered output. Check 320, 390, 768, 1024 and 1440 CSS px, 200% text scaling, long content, focus/keyboard, meaningful contrast, touch, reduced motion and forced colors as applicable. Verify behavior and host isolation, including link-button states and nested scopes when used. Inspect font loading/family/weight and icon rendering; follow `references/brand/FONT-PROOF.md` before public type approval. Run bundled token checks in a scratch copy if adopting the bundle. See `references/brand/REVIEW-TEMPLATE.md` for evidence requirements. Replace its historical version placeholder with the actual adopted release. Mark unavailable checks NOT RUN or BLOCKED, with reasons. Sample-release tests are not project tests.
7. **Handoff.** Report version, task, changed files, chosen theme/density, token/component mappings, before/after captures, behavior and test results, deviations, unresolved issues, approval status and next step. Distinguish verified work from recommendations. Public typography/identity approval and comprehensive accessibility remain separate gates; do not imply clearance from a green build.

## Examples of correct invocation

- “Apply Artsen to the research explorer without changing retrieval behavior.” Inspect and implement a bounded migration; validate its real states.
- “Build an Artsen editorial landing page.” Use real supplied content; select a fitting composition, not the reference hero verbatim.
- “Embed a Paper reading panel in a Slate workbench.” Use explicit nested scopes; verify local aliases, independent density and host cascade.

If the user asks only for a critique, don't edit. If the brand is not authorized, use the client's design system instead. If browser or fonts are unavailable, deliver the supported implementation and clearly mark the unperformed checks.
