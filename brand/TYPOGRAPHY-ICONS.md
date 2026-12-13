# Approved typography and iconography — v0.5.3

Owner-approved direction: **Montserrat** for display/headings (600–700 by default), **Open Sans** for body/UI (400–600 by default), **Source Serif 4** for optional long-form reading, **IBM Plex Mono** for optional fixed-width data and code. No Spline Sans Mono or Instrument Sans. Helvetica/Helvetica Neue/Arial are fallback faces, not additional brand families. Use existing semantic role sizes, weights and line heights; display and heading tracking remain provisional pending real-font proof. The approved palette and layout/geometry are unchanged.

## Online sites

Google Fonts provides the four typefaces. Load the core two; add optional families only where used. Place the following in the head of an online site; relative paths assume the CSS is served from the same directory as the page.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="artsen.fonts.google.css">
<link rel="stylesheet" href="artsen.tokens.css">
<link rel="stylesheet" href="artsen.components.css">
<!-- Optional on pages that use the relevant roles:
<link rel="stylesheet" href="artsen.fonts.editorial.google.css">
<link rel="stylesheet" href="artsen.fonts.mono.google.css">
-->
```

You can use direct Google Fonts CSS API links instead of the import files to reduce a request. Request only the weights/styles actually used. Google Fonts makes online prototyping convenient; for strict privacy/CSP, local-first apps or reproducible releases, use the same approved licensed local fonts, with version and license records. Do not bundle or send raw font binaries in the agent handoff. Do not rely on internet access for critical interactions.

## Material Symbols Sharp

Use Sharp for all functional interface icons. Default FILL=0, wght=400, GRAD=0, opsz=24. Standard sizes: 16, 20, 24, 32px; keep accessible hit areas independent of glyph size. For selected states, FILL=1 is optional, never required; labels and semantic states are still necessary. Use currentColor; selected colors follow semantic roles. Preserve the custom Artsen motifs as artistic/diagram assets. No mixture of functional icon families except third-party logos and specialist notation.

Prefer exact local SVGs from `assets/icons/` for controls: those assets are authentic Google Material Symbols Sharp glyphs, with Apache 2.0 license and recorded source blob hashes. Inline the path and use fill=currentColor, no stroke, aria-hidden=true, focusable=false for decorative glyphs. Include visible action labels or accessible control names. The original SVGs are not modified. `material_icons.py` implements this for the reference pages.

Optional icon font: `artsen.icons.google.css` requests only the seven included icons. If a project uses more icons, regenerate the alphabetically sorted `icon_names` parameter. Never expose raw ligature text if loading fails. Only set `data-ad-icon-ready="true"` after the exact glyph subset is verified to load; keep a visible label or local SVG fallback. Icon-only controls should use local SVGs, not rely on webfont loading. The axes tokens and scoped `.ad-material-symbol` class support the optional font; `.ad-material-svg` is the default.

## Source and proof

- https://fonts.google.com/specimen/Montserrat
- https://fonts.google.com/specimen/Open+Sans
- https://fonts.google.com/specimen/Source+Serif+4
- https://fonts.google.com/specimen/IBM+Plex+Mono
- https://developers.google.com/fonts/docs/css2
- https://developers.google.com/fonts/docs/material_symbols

See FONT-PROOF.md. The supplied online preview is a loading/composition check, not proof of every actual rendered glyph. Production approvals still require actual-face evidence and human review.
