# John Crafts

## The mark and the dot

On [JohnCrafts.com](https://johncrafts.com/), the circle inside the JC monogram also ends the greeting “Hi, I’m John.” The same dot points to a navigation item and marks section links. Use it where it helps the reader follow the page. Leave ordinary headings and list items alone.

Keep the original vector mark beside the two-line name. Let the outline follow the text color and keep the circle Signal Rose in both themes. The whole lockup links home with the accessible name “John Crafts home”. Keep the mark, portrait and playful ink effects specific to this site.

## Paper and Carbon

Use standard density. The page starts with Paper as its fallback. Follow the device theme until the reader chooses a theme, then keep that choice across pages. The [homepage](https://johncrafts.com/#projects) uses an independent dark scope for the TechSmith and Spark Boyz sections and the footer. Those bands deepen to Void on a Carbon page. Independent work and writing follow the page theme.

| Use | Artsen role | Paper | Carbon |
| --- | --- | --- | --- |
| Page and text | `--ad-role-canvas` and `--ad-role-ink` | #F3F0E8 and #181916 | #181916 and #F3F0E8 |
| Monogram circle and punctuation | `--ad-role-accent` | #FF7096 | #FF7096 |
| Underlined prose links | `--ad-role-link` | #A12E58 | #FF7096 |
| Primary action and label | `--ad-role-action` and `--ad-role-action-ink` | #181916 and #FFFFFF | #F3F0E8 and #181916 |
| Divider | `--ad-role-line` | #D8D5CA | #363833 |
| Dark bands | Dark scope, then `--ad-color-carbon-950` on dark pages | #181916 | #10110F |

Keep the bright dot decorative on Paper. Its contrast is too low for small text. In the sticky masthead, show the current link in `--ad-role-link` on `--ad-role-surface-hover`. Use `aria-current="page"` for an exact match and `aria-current="location"` for a parent section. Let hover or keyboard focus move the dot while that current-page state stays in place.

## Type and proportion

Use Montserrat 700 for the name and headings. Set navigation, body copy and articles in Open Sans. The tighter tracking and larger headings below belong to this site. Keep the shared display tracking unchanged.

| Element | Site settings |
| --- | --- |
| Stacked name | 1.13rem with 0.99 line height and −0.04em tracking. The mark occupies a 3.12rem square. |
| Greeting | `clamp(3.5rem, 6.7vw, 5rem)` with 1.05 line height and −0.046em tracking. At 42rem and below use `clamp(2.875rem, 12.8vw, 4rem)`. |
| Section heading | Start at `clamp(2rem, 3.25vw, 2.75rem)` with 1.13 line height and −0.033em tracking. Allow smaller headings in narrow sections. |
| Introduction | Up to 1.25rem with 1.59 line height and about 48 characters per line. |
| Body and articles | Body copy uses 1rem with 1.62 line height. Articles use 1.72 line height and a centered 42.75rem reading column inside a 58rem story. |
| Actions | Open Sans 600. The main link uses a full radius and a neutral fill. Keep supporting links flat. |

## Page structure

Start the homepage with a first-person introduction and links to examples of the work. Align the copy with the masthead inside a centered 73rem maximum width. Anchor the monochrome portrait to the lower edge of the introduction. The portrait and halftone stay still. Only the soft fields of Signal Rose and teal (`--ad-color-teal-400`) drift behind them. Keep teal out of action styling.

- At 62rem and below, the masthead steps from 88px to 78px and the homepage primary action from 48px to 44px at the default text size.
- At 50rem and below, use a 74px masthead, a 44px mark and a 17px stacked name. Keep Contact and the theme switch visible beside the menu button. Escape closes the menu and returns focus.
- At 42rem and below, put the introduction and actions above the portrait. Let the primary action fill the row at 24rem and below.

On [Projects](https://johncrafts.com/projects/), lead with section links and unboxed, illustrated case studies. Let the three-column layout collapse to a single column. On [Writing](https://johncrafts.com/writing/), separate entries with fine rules and keep each date, title and source together as one link.

## Activity and interaction

The [activity calendar](https://johncrafts.com/projects/#activity) uses a separate rose scale for each theme. A teal dot marks a published video. A dashed square means the reading is missing. A muted neutral square means zero. Keep the legend, date control and text readout available so readers can inspect a day without interpreting color.

Keep the GitHub, Videos and Codex options tied to available data. Use pressed states for the selected measure and day. Support arrow keys and touch, and contain horizontal scrolling inside the calendar. Keep the calendar colors and 24% cell radius local to this chart.

Use the shared focus ring by default. This site uses `--ad-role-accent-boundary` on the masthead, solid actions and writing rows, and an ink outline on calendar days. Check each outline against its adjacent surface. Keep the focus ring visible when the dot moves.

Preserve the portrait pause control. With reduced motion, keep the portrait background still and suppress the ink spill. The corner dot opens “Surprise me” by keyboard or touch. Escape returns focus to the button. Every destination must remain reachable through ordinary links.

## Using this profile

Apply these choices only to John Crafts pages. Use the [brand standards](BRAND-STANDARDS.md) for other Artsen projects. Set both theme and density on dark sections and resolve any local `--project-*` aliases inside each scope. Review the [implementation guide](IMPLEMENTATION.md) before embedding a section.

This profile records the public site as reviewed on 28 December 2026. The shared typeface proof and independent identity review remain open.
