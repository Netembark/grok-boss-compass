---
name: taste-design
description: >-
  Use when designing, mocking up or polishing a website, landing page or UI so
  it looks crafted and specific to the client rather than generic AI-made:
  visual direction grounded in the subject, layout, type (scale, line length,
  font loading, wrapping, punctuation, numerals), spacing, color, motion, design
  copy and a final visual check.
---
# Taste design (MIT) + Anthropic frontend-design principles

Sources:
- `$SKILL_FILES/taste-skill/skills/taste-skill/SKILL.md` from github.com/Leonxlnx/taste-skill (MIT). Read it and its references in full before designing.
- `references/frontend-design.md` (Anthropic, Apache-2.0; license in `references/LICENSE-frontend-design.txt`), merged in from the former frontend-design skill. Read its "Ground your designs in the subject matter", "Restraint and self-critique" and "More on writing in design" sections.
- Typography rules distilled from github.com/jakubkrehel/skills (better-typography, MIT); see the Typography section below.

## Steps
1. Read the brief and the client's brand (colors, fonts, logo). Brand overrides both skills' defaults.
2. Ground the direction in the subject (frontend-design): name the subject, audience and the page's primary job, and draw palette, type and imagery from that world. Propose this before designing if the brief doesn't say.
3. Apply taste-skill's page plan by business kind, plus its rules for layout, type scale, spacing, color and motion. Set type with the Typography section below, which refines taste-skill's type-scale rules (use whichever is stricter, and the client's brand fonts win over both). Avoid both first-order generic-AI patterns (single accented headline word, all-caps labels, fake 01/02/03 numbering, fade-up on every section) and overused second-order "anti-AI" clichés (dark mode + neon green/cyan accents, Inter/Space Grotesk everywhere, bento-grid everything, forced brutalist raw borders, fake terminal/code chrome on non-dev brands, or oversized serif editorial layouts pasted onto utilitarian local businesses). Every visual choice should come from this specific client and subject, not from trying to look trendy or "not AI."
4. Write real, specific design copy, not placeholder filler (frontend-design's writing section; calls to action point to the client's site).
5. Keep accessibility (WCAG 2.2 AA contrast, focus states) and mobile-first layouts.
6. Finish with taste-skill's checklist and visual review: screenshot desktop and mobile, critique against the brief, and fix what looks off.

## Typography
Rules for how text renders. They refine taste-skill's type-scale guidance; the client's brand fonts and scale win where they differ. Values marked exact are findings when missed; the rest are heuristics, so report them only where they break the project's own scale. Never propose a new typeface unless the task asks for a type change.

**Fonts and weights**
- Rarely more than three fonts (marketing pages can carry more than apps). Hierarchy comes from size and weight, so each extra weight or size dilutes it. Pair for contrast: a serif headline over a sans body reads as deliberate; two near-identical sans-serifs read as a mistake.
- Exact: body and UI text under 18px uses weight 400 or heavier. Weights 100 to 300 only at 28px and up, and checked against the background even there.
- Use the cut that matches the size (`Display` cuts for large type, `Text` cuts for small). Prefer `system-ui, sans-serif` or a licensed brand face with a full fallback stack.

**Scale**
- Define a small set of sizes and deviate from it as little as possible; each size pairs its own line-height and weight, so a role is one decision. Name sizes by role on a team (`text-body-sm`).
- Starting scale for a product UI: Display 2.25rem / 1.1 / 600, Title 1.5rem / 1.2 / 600, Heading 1.125rem / 1.3 / 600, Body 1rem / 1.5 / 400, Caption 0.8125rem / 1.4 / 400. Emphasis within a role is one weight step up, not a size change.
- Headings descend with level (a subordinate heading never outweighs its parent, and is never smaller than body unless it is a deliberate overline).
- Size floors: long-form body starts at 16px; inputs and menus 14px, captions 13px, rarely below 12px. Set sizes in `rem` so the reader's browser setting applies.
- Exact: unitless line-height (display 1.1, headings 1.2 to 1.3, body 1.5 to 1.6); anything that wraps to three or more lines gets at least 1.4, even in a tight row. Letter-spacing in `em`: headings 24px and up -0.01em to -0.02em, uppercase labels 14px or smaller +0.05em, body 0. Never `font-kerning: none`.

**Line length**
- Exact: cap long-form text at 60 to 75 characters per line (about 45ch to 60ch, or `max-w-md` and `max-w-lg` in Tailwind, or `65ch`). Any unit works as long as a cap exists.

**Font loading**
- Load every face the design uses; browsers synthesize missing weights or styles and distort them. Use `font-synthesis: none` only on a verified isolated treatment, or a single longhand such as `font-synthesis-weight`.
- Serve `.woff2` (`.woff` only if an old browser matrix requires it). Prefer one variable file when several weights or axes are used; static files can be smaller for one or two weights. Use `font-display: swap` with a metric-matched fallback so loading causes no layout shift (CLS).
- Use CSS properties over raw tags: `font-weight: 650`, not `font-variation-settings: "wght" 650`; `font-variant-numeric: tabular-nums`, not `"tnum"`. Leave `font-optical-sizing: auto`. Reserve raw tags for custom axes (`"GRAD" 80`) and features with no property (`"ss01" 1`).

**Wrapping**
- `text-wrap: balance` on headings and short descriptions (never on paragraphs; Chromium ignores it past six lines). `text-wrap: pretty` on paragraphs to avoid a lone last word. `overflow-wrap: break-word` where long words, links or IDs could escape. `white-space: nowrap` on labels and badges. `hyphens: auto` only with the correct `lang`.
- Keep interface text `text-align: start`; `justify` only in specific editorial layouts.
- Truncate with a way back to the full text: `truncate` for one line, `line-clamp-*` for several.

**Punctuation and text details**
- Store copy in natural case and style with `text-transform`. Rendered text uses typographic characters: curly quotes, en dash for ranges (2010 to 2020), em dash for asides, the single ellipsis character, and `&nbsp;` between a value and its unit (code keeps straight quotes).
- Underlines: `text-underline-position: from-font` and `text-decoration-thickness: from-font`, or tune `text-underline-offset`; never `text-decoration-skip-ink: none`.
- Exact: inputs at 16px on mobile or iOS Safari zooms the page (size up with `text-base sm:text-sm`, or keep 16px and scale down with a transform inside a wrapper that draws the field surface).
- Set `lang` and `dir`; wrap mixed-direction values (names, numbers, URLs) in `<bdi>`. Apply `-webkit-font-smoothing: antialiased` once on the root. Build drop caps, gradient or outlined text in CSS so it stays selectable. Keep text selectable (`user-select: none` only on drag surfaces). Optional: `text-box: trim-both cap alphabetic` to centre text in buttons and badges (Chromium and Safari; falls back gracefully).

**Numbers**
- Exact: `font-variant-numeric: tabular-nums` on timers, counters, prices and numeric table columns so digits keep one width and nothing shifts. Leave figures in running prose proportional. Use `oldstyle-nums` only in editorial or long-form serif text where the face ships them, and `slashed-zero` for codes and IDs; both need the font to include those features.

Before finishing a design, scan for: weight 100 to 300 under 18px, px line-heights, fixed-height rows with wrapped text at tight leading, balance on paragraphs, `...` or `--` in copy, stat counters without tabular figures, 14px inputs on mobile, and font weights that are not actually loaded.

## Guardrails
- Do not enable the repo's automatic hook script; run checks manually.
- For live client sites, also follow website-change-guard, website-seo-build-standard and website-project-system; no live change without the owner's OK. For client sites, also follow the website project and streamlining skills. Pairs with apple-design for picking a visual style and impeccable-design-review for a review pass.

## Platform notes: path placeholders

- `$SKILL_FILES` is the folder that holds local clones of the upstream projects this skill wraps (named in its Source line). On another platform, clone the upstream repo named in the Source line and point `SKILL_FILES` at its parent folder. If you cannot get the upstream files, the guidance in this file still applies, but the helper scripts and long reference texts are not included in this repository.
- `<project-dir>` is any persistent folder where you keep work files, and `<skills-dir>` is the folder where these skills are installed.
