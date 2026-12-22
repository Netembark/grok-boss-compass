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
- `$SKILL_FILES/taste-skill/skills/taste-skill/SKILL.md` from github.com/Leonxlnx/taste-skill (MIT), version 2.6.0. Read it and its references in full before designing. Its sub-skills are in `subskills/` and the writing guide is `$SKILL_FILES/taste-skill/skills/taste-copywriting/SKILL.md`; both are summarized in "Taste Skill 2.6 additions" below.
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

## Taste Skill 2.6 additions
Folded in from taste-skill 2.6.0 (updated Dec 21, 2026): the main guide, its 15 sub-skills in `subskills/`, and the separate Taste Copywriting guide. The 2.6 main guide is short and points to the 2.5 kit (`references/kit.md`) only for existing kit builds. Where a 2.6 suggestion conflicts with the sections above or with a client's brand, the sections above and the brand win. For example, 2.6 allows a serif only for a supplied identity or on request, and our Typography section still lets a serif pairing be a deliberate choice when the brand or the subject supports it.

**Direction and opening (main guide)**
- The public opening makes the offer and the next step clear in three seconds. One subject or one typographic idea dominates, the words are grouped, and there is at most one short paragraph. Unless asked, prices with terms, captions, choices and controls go below the opening. Keep text alternatives for images.
- Study three peers past their opening and on their phone layouts. Borrow a relationship (how they pair image and text, how they pace sections), not a look, then close them. Credit licensed work.
- With Node 22+, `node "<taste-skill folder>/scripts/style.mjs" <kind> "<trade, distinctive facts, desired action>"` shortlists directions (kind: `site`, `product`, `place`, `portfolio`, `software`, `dashboard`; add `--media` for supplied material). Keep about five fits, repeat once with `--from id,id --start --type`, add `--story` for full pages, and build the first viable draw unless the brief or a viewport rules it out. Without Node, sketch desktop and phone by hand. Treat these scripts as optional helpers; never enable the Stop hook.
- Full websites, landing pages and portfolios: at least eight distinct sections including the opening unless asked for less (navigation, breaks, credits, dialogs and footer don't count). Each section answers one new question with evidence; explain the offer on the first scroll and change scale midway.
- Software marketing shows one outcome with the live demo, labels and chart together. A portfolio shows role, work, credits and contact. A dashboard starts inside the task, pairs answers with evidence, and has no section quota.
- Interaction: start from a working example, keep controls next to results, preview the actual difference on labeled buttons, restore choices, focus and position, keep native scroll, keys and touch, and go straight to the result under reduced motion.
- Finish: adjust width and line breaks before shrinking type. Skip decorative rules, invented marks, routine arrows, repeated giant names, accent italics, 01/02 numbering, eyebrows, uppercase mono labels, card trios, badges and glow. Use original or licensed assets, take color from the material or light, use one-color icons, match photo lighting, and label samples and proposals. Never invent claims, terms, features or success. Check with `look.mjs` (trusted local HTML only) at desktop and phone sizes, compare the weakest view to a peer, and test the main action and keyboard return.

**Sub-skills (open the named sub-skill only when the job calls for it)**
- `image-direction` and `photographic`: compose photos instead of placing them. One photo leads, filling its section or at least 60% of it; crop with `object-position` so the subject sits on a third and stays whole; put live type in the photo's quiet area with a scrim only where small text crosses a bright part; give a set of three to six pictures three sizes on one grid and grade them into one light; tie each picture to a fact and drop any picture whose absence changes nothing; crop again for phones with `picture`. A library photo stands in for a reference, material or process, never for the client's own room, product or people.
- `type`: let type carry the structure, try a title break where a name or quantity splits, and test 320px width and large text zoom with translations, prices and menu labels. New logotypes (`sign.mjs`, `cast.mjs`) only when the client has no mark.
- `brand-mark`: only for a client with no existing identity. One observable feature of the trade or name, one color, one to three filled paths, legible at 16px, the name as selectable text, horizontal lockup on the nav home link and once in the footer, `aria-hidden` on the inline mark next to a visible name. Deliver `mark.svg` and a light/dark `favicon.svg`.
- `data-picture`: finish "in one second I should see ..." first; use plain text for one number and a table for exact lookup; bars start at zero on one scale; print units and direct labels; label demo data as a sample; a time coincidence supports "after", not "because"; keep a complete static figure and make details keyboard-operable.
- `illustrate`: drawn pages only (games, mascot apps, illustrated brands). Photographic pages get photos, product UI or type-led sections instead. `mascot` and `character`: only when asked or when a recurring guide has a real job; bind motion to state changes and show the still under reduced motion.
- `objects`, `space`, `print`, `signal`, `index`: product and still-life views kept in sync with price and finish; real views or plans for architecture and venues, with directions written out; print proportions without fake marks; show one software result and label samples; collections lead with the strongest work and restore selection, filters and focus.
- `workspace` and `operations`: dashboards and tools. Open on work in progress, distinguish pending, stale, unavailable and zero, preserve drafts after errors, return focus to the control that opened a view, and recompute rates from filtered counts before rounding.

**Design copy (Taste Copywriting)**
- Hero: keep approved wording, name the subject, add one fact the picture can't tell you, check that a verb with two objects fits each one, and cut slogans and setup questions.
- Move detail to where it's used: one example carries the idea, prices appear with their terms where people choose, and required facts, credits and disclosures stay visible.
- Buttons: 2 to 4 words, naming the action and its object, readable alone ("Send" must send). Keep limits beside actions and flag missing contact details to the author.
- Errors say what changed and give the smallest fix; the retry button names the affected items; never assume success. Label scripted demos.
- One new fact or decision per section; keep names and meaning on phones. Plain language and familiar verbs.
- Verify claims and causes against the source, label samples, and never invent outcomes, timings, requirements, urgency or proof.

## Guardrails
- Do not enable the repo's automatic hook script; run checks manually.
- For live client sites, also follow website-change-guard, website-seo-build-standard and website-project-system; no live change without the owner's OK. For client sites, also follow the website project and streamlining skills. Pairs with apple-design for picking a visual style and impeccable-design-review for a review pass.

## Platform notes: path placeholders

- `$SKILL_FILES` is the folder that holds local clones of the upstream projects this skill wraps (named in its Source line). On another platform, clone the upstream repo named in the Source line and point `SKILL_FILES` at its parent folder. If you cannot get the upstream files, the guidance in this file still applies, but the helper scripts and long reference texts are not included in this repository.
- `<project-dir>` is any persistent folder where you keep work files, and `<skills-dir>` is the folder where these skills are installed.
