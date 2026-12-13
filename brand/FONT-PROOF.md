# Typeface proof — open release gate

Approved direction: Montserrat (display/headings), Open Sans (body/UI), Source Serif 4 (editorial), IBM Plex Mono (technical). Open Sans is installed in the build environment; the other approved faces were not available and the Google Fonts CDN could not be resolved. Installed-face diagnostics do not replace supplied official-font proof. The companion screenshots use installed Open Sans and fallbacks for the other approved families. `--ad-tracking-display: -0.025em` is provisional. Do not approve public typography based on fallback captures.

## Run the proof locally

1. Obtain the licensed upright 400/500/600/700 faces for Montserrat, Open Sans and Source Serif 4, plus 400/500 for IBM Plex Mono (static or variable), from their [Google Fonts](https://fonts.google.com/) specimen pages or verified upstream repositories. Keep the files in a separate local folder. Review licensing and language coverage. Do not send font files back as proof.
2. Extract the named source files from the portable edition, keeping `examples/`, `tests/` and the shared CSS relative paths intact. A local project can instead use the complete release.
3. Install the proof dependencies and run from the extracted project root:

```sh
python -m pip install playwright fonttools brotli
python -m playwright install chromium
python tests/prove_fonts.py --font-dir "PATH_TO_OFFICIAL_FONTS" --output font-proof-output
```

Optional `--browser "PATH_TO_CHROMIUM"` selects an existing Chromium executable. With no `--font-dir`, the script deliberately runs an installed-font diagnostic only and cannot close the gate. The script loads supplied faces privately into the test browser and emits no font binaries. Keep the raw fonts outside the output folder.

## Evidence and decision

The runner records source family names, versions, weights/variable axes and hashes, confirms browser-rendered glyph faces using Chromium's CSS protocol, compares 0/−0.015/−0.025/−0.035em tracking at 48/64/80px, tests difficult letter pairs, numbers and sample diacritics, and checks the three reference pages at 320/390/768/1024/1440px with 100% and 200% root text scaling. It writes `font-proof.json`, a glyph/tracking PNG and desktop/mobile screenshots. `--font-dir` is required for complete source metadata. A zero exit means automated checks passed, not brand approval. Human review must inspect the actual captures, settle display tracking, confirm visual line breaks and optical-size behavior, and exercise browser zoom/text-spacing and any additional language coverage or italic styles the project needs. Save the chosen tracking, rationale, browser/font versions, reviewer and evidence with the release. Amend the canonical token generator only if the proof justifies a change.

## v0.5.3

Open `typography-google.html` (full release only) in a network-enabled browser to check hosted loading. Actual font proof and human approval remain required; see VALIDATION.txt for the local diagnostic.
