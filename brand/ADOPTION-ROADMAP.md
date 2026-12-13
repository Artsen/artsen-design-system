# Adoption roadmap

The public source repository holds the v0.5.3 design contract and the cross-platform distribution. Use the existing CSS in small project pilots before adding components or changing token values.

| Next work | Exit criterion |
| --- | --- |
| Core packages | A consumer can pin a version, load root or scoped CSS, and pass the integration tests. |
| Interactive components | Implement menus, tabs, comboboxes or other controls when a pilot requires them. Test keyboard behavior, focus, errors and states. |
| Framework adapters | Test optional Tailwind mappings and a headless component integration against a real consumer. Do not require a framework migration. |
| Component gallery | Document each component's purpose, states, accessibility, tokens, code and known limits. |
| Adoption | Test an editorial page, studio page and research task. Review screenshots, task behavior and accessibility. |
| Stable release | Approve real fonts and tracking, test supported browsers and assistive technology, document migration and rollback. |

Native HTML and CSS remain the foundation. Astro is a candidate for content sites; Radix Primitives and Base UI are candidates for React interactions. These are proposals, not installed dependencies. Reuse the existing application stack where possible. Keep project-specific extensions under `--project-*`.

See [font proof](FONT-PROOF.md), [implementation](IMPLEMENTATION.md) and [review template](REVIEW-TEMPLATE.md) for the current gates.
