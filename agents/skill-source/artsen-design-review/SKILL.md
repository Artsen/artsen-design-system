---
name: artsen-design-review
description: Audit an Artsen interface, design proposal, or implementation against its tokens, accessibility, composition, and anti-generic standards. Use for read-only design reviews and rollout checks.
---
# Review the Artsen design system in use

Design contract **0.5.3**; distribution **0.5.5**. This is a read-only review workflow by default. Evaluate the actual target rather than assuming a style guide or previous review proves conformance. A request to review does not authorize edits, commits, public comments, deployments or installation.

## Establish scope and evidence

1. Identify the project, URL/file, revision or commit, platform, intended user task and explicit review scope. Record the actual source and version inspected, available tools, whether a browser/code execution is possible, and any access blockers. If the target cannot be opened, stop the target-specific audit rather than inventing findings. If only screenshots are supplied, distinguish visual observations from untested behavior/source claims.
2. Open [reference index](references/REFERENCE-INDEX.md). Read `references/brand/BRAND-STANDARDS.md` (particularly the acceptance gate), `references/brand/TYPOGRAPHY-ICONS.md`, `references/brand/IMPLEMENTATION.md`, relevant tokens and `references/brand/REVIEW-TEMPLATE.md`. Consult `references/brand/TOKEN-LIFECYCLE.md` for reserved roles and `references/brand/FONT-PROOF.md` for the approval gate. Use the actual adopted version when available; identify version mismatches rather than silently scoring against a different release.
3. Inspect the requested source, relevant implementation and rendered views. Use scratch copies for tests that create files, after reviewing commands and dependencies. Don't run untrusted scripts, make paid calls, access credentials or change the target. If an authorized copy of the AI Antipattern Library is available, use its current relevant records as a secondary lens, recording the revision. Do not invent pattern IDs or claim it was reviewed if inaccessible. Avoid reading prior assessments before forming an independent assessment when independence is requested.

## Evaluation

- **Brand and composition:** exact typography/semantic colors/themes; content-driven hierarchy and density; appropriate use of Signal and Ether; coherent functional Material Symbols Sharp; purposeful geometry and honest diagrams. Distinguish a justified distinctive feature from an overused generic pattern. Check both decoration excess and sterile neutral overcorrection. Do not judge authorship from visual or writing style.
- **Implementation contract:** check token names and resolved values, reserved-role misuse, hardcoding, cascade and host isolation, root/scoped import choice, nested aliases, project-specific namespaces, links, real behavior and component states. Report relevant source path/selector/line evidence.
- **Usability and accessibility:** test actual labels, semantics, keyboard and focus, state transitions, contrast, responsive reflow and text scaling, long content, touch, reduced motion and forced colors where tools allow. Verify actual loaded fonts and rendered icon behavior when possible. Separate automated smoke checks from manual/assistive-technology evidence. Test real adopting-project routes; don't count the bundled reference tests as project coverage.
- **Evidence and release readiness:** identify blockers, scope limitations, unverified claims and whether the implementation is fit for a bounded pilot. Public brand rollout still requires the real-font/owner approval gate; broader cultural review is needed before promoting motifs to identifiers. Do not assert full WCAG certification or independent human approval without evidence.

## Report

Start with the verdict, tested revision and capability limits. Rank concrete findings by severity and group them as demonstrable defects, standards contradictions, generic-pattern risks, subjective preferences, and justified brand decisions. For each material finding record location/evidence, user impact, a proportionate fix and a verification criterion. Include what is working; do not manufacture issues to meet a quota.

Complete the evidence matrix in `references/brand/REVIEW-TEMPLATE.md` (use the actual release version). Mark PASS, FAIL, NOT RUN or BLOCKED with the evidence and reason. Provide screenshots only when actually captured. Separate pilot readiness from public-brand and production-accessibility readiness. End with prioritized fixes and outstanding human judgments. Do not edit unless explicitly authorized in a separate implementation request.

Examples: “Review this Artsen homepage against the brand”, “Check the research interface for design drift”, “Independently verify these reported fixes”, “Is this Artsen component ready for rollout?” A generic code-security audit, unrelated client logo or non-Artsen review does not automatically invoke this skill.
