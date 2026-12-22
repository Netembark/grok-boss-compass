---
name: modern-web-design
description: >-
  Use when making client sites and landing pages look modern, unique and
  advanced: concept and art direction, choreographed motion, scroll-driven CSS,
  page transitions, optional 3D, visual hierarchy, and a jury-style final score.
---
# Modern web design

One workflow from brief to final score: pick a concept that belongs only to this client, build an art direction system around it, give the page one signature moment, choreograph the motion, use modern CSS with fallbacks, add 3D only when the brief earns it, prove the page is stable, then score it like an award jury would. Make decisions and write down your assumptions. Don't hand the owner a questionnaire.

> **Hard requirements (every stage, every page; breaking one fails the build)**
> - **WCAG 2.2 AA:** 4.5:1 body text, 3:1 large text and UI parts (including text over images, video and canvas), semantic HTML, one `h1`, landmarks, alt text, a skip link.
> - **Phone layout designed at 390px**, not squished from desktop: no horizontal overflow, re-tuned type scale, tap targets 44px for primary actions (never under 24px), and a phone version of the signature moment (replaced, never just removed).
> - **Core Web Vitals on throttled mobile (4x CPU, slow 4G):** LCP under 2.5s, CLS under 0.1 as a hard limit with 0.05 as the target, INP under 200ms. No effect may cost these. If it does, simplify it or cut it.
> - **Reduced motion is a complete, calm path:** all content visible, no smooth scroll, scrub, parallax, GL or loader theatrics, and state changes still visible through color, underline or fill.
> - **Keyboard and focus:** everything reachable in visual order, a visible `:focus-visible` style in the system's accent, Escape closes overlays and focus returns to the trigger.
> - **The native cursor stays visible.** A follower may add to it, never replace it. Nothing depends on hover on touch.
> - **Honest content:** never invent credentials, awards, client logos, testimonials, metrics or reviews.
> - **No outside calls from the build:** no remote placeholder images, no hotlinked stock, no image or AI APIs called at runtime, no third-party scripts the brief didn't ask for. Every asset ships from the site itself.

**Related skills:** typography, line length, font loading and wrapping: see taste-design. Fake content, AI-template layouts, palette size, glass/glow/badge limits and the delivery gate: see antislop. Gaps, tap-target spacing and section padding: see ui-spacing. Easing curves, durations, scale/origin, stagger values, press feedback and basic scroll reveals: see motion-polish. Springs, velocity handoff, momentum projection, rubber-banding and materials: see apple-design. GSAP, Lenis, pinned or scrubbed scenes, parallax, magnetic hover and custom cursors: see web-motion-gsap. Design-director critique and polish passes: see impeccable-design-review.

## 1. Concept and art direction

**Brief (two minutes, no questions by default).** Extract or infer the subject, the audience, the site's job (get booked, sell, launch, get hired), the assets provided, the language and the constraints. Ask one question only if two plausible readings would produce fundamentally different sites. Missing facts become explicit, marked placeholders listed in your final message.

**Three concepts from three different territories.** A concept is a rule system borrowed from a world, not a style. "Minimal dark site with WebGL" is a style. Test: you can derive at least four design decisions (layout, motion, type, copy) from the sentence.

| Territory | Where the idea comes from |
|---|---|
| Name / identity | What the name means, sounds like, looks like as letterforms |
| Material of the trade | The profession's real objects and processes (plans, proofs, instruments, tools, ingredients) |
| Place and culture | Local signage, materials, climate, transit, street furniture; specific, never a flag or cliché |
| How they work | The process performed by the site: sketch to final, layers, workbench, field notebook |
| Formal system | One strict rule taken to the extreme: one typeface at one size, a 3x3 grid, one long sentence |

For each concept write: one sentence, layout rule, motion verb, type voice, palette source, signature moment, the screenshot frame, and the **anchor** (the specific fact about this client it depends on). Swap test: put another business into the sentence; if it still works, it's a style. Score each 1 to 5 on originality, fit, feasibility and portability (lower is better). Pick the best total with a one-line reason. You may borrow one runner-up idea for a detail (404, footer), never for the main structure. Kill any concept whose only expression is a hero effect: it must survive to the footer, the inner pages and the 404.

**Concept card** (write it into the project's design notes):
```
Idea:        one sentence a stranger understands
Metaphor:    the world the site borrows its rules from
Signature:   the one interaction or moment
Emotion:     what the first 3 seconds should feel like
Motion verb: how things move here ("settle like paper", "snap like a shutter")
Screenshot:  the frame someone would share
```

**Art direction system** (also into the design notes):
- **Palette:** 4 to 6 named roles: `ground`, `ink`, `muted` (passes AA on ground), `line` (about 10 to 16% ink), one `accent` used rarely, `curtain`. Derive it from the concept's world and name the reference. Pure black and white are allowed. Color changes between sections must be motivated (a chapter change) and animated, never hard-cut; if the background changes, all text color follows one global variable on `<html>`.
- **Type:** 1 to 2 families with assigned roles and real, licensed sources; display type is an active design element (details in taste-design).
- **Grid and rhythm:** columns, gutter, one alignment rule, and a section rhythm that varies on purpose. Plan each section as a small ASCII wireframe, with a different layout family per section.
- **Shape:** one radius rule. **Motion language:** one easing family and how the motion verb plays out in hovers, reveals and transitions.
- **Interaction vocabulary:** one treatment per role, reused. Primary targets (CTAs, nav, work links) answer in the motion verb: inner text rolls inside a clipped line, a fill floods from the pointer side, an underline draws, an arrow travels 4 to 6px, a variable-font axis shifts, media reveals behind a word. Utility links (legal, social, cookie) may only change color. Inline links keep an underline at rest. Two or three treatments for the whole site is typical; shipping every effect on the menu is the generic answer.
- **Genericness test:** "Would a generic model given a similar prompt land here?" Change every part where the answer is yes, and note what you changed.

**One signature moment, executed perfectly.** Everything around it stays quiet and precise. Pick one: an index list with a pointer-following preview; scroll-scrubbed light, color or time of day; a shared-element transition (thumbnail grows into the next page's hero); a pinned sequence where one object transforms across chapters; kinetic display type; a draggable canvas (with a list-view alternative); a generative system seeded by time or pointer. Build it as one driver: a single variable (scroll progress, time, pointer, chapter) mapped to every visual that carries the concept, so they always agree. If the concept keeps a slow idle motion at rest, keep it small, pause it off screen, stop it under reduced motion, and give any prominent loop over 5 seconds a pause control.

**Scale the theatre to the brief.** A portfolio, studio or product launch earns a short loader (under 2.6s, reflecting real loading), a signature transition and maybe 3D. A local business, clinic or restaurant earns the same craft in type, layout and motion, with no loader, no GL and no scroll hijack. Trust-first sites (medical, dental, legal, finance) stay calm. The bar stays the same; only the spectacle changes.

**Every static frame is a poster.** Motion amplifies a composition; it never rescues one. The first frame after any intro is the best frame of the site. Build the full static layout with motion off first.

**Avoid unless the concept demands it** (on top of the antislop and taste-design lists): cream plus high-contrast serif plus terracotta accent; near-black with one acid-green or vermilion accent as the whole identity; broadsheet hairlines with zero radius everywhere; a tracked uppercase eyebrow over every heading; "A · B · C" meta strings and "WORD / fragment" labels; mono type for every small label; Inter, Fraunces or Instrument Serif as the reflex choice; accenting one headline word in italic serif as the only type idea; a horizontal-scroll gallery as the only idea; scroll-jacking that fights the user; long loaders; bolting "fade-up on every section" on. Award-site conventions (corner nav, index lists, vertical labels, coordinates) are fine when they carry real information.

**Images, in this order:**
1. The client's own photos and assets.
2. Royalty-free Pexels photos, downloaded and served from the site, credited where the license asks. Never use Pexels people as fake patients, customers, staff, testimonials or before-and-after results.
3. AI-generated images only as a last resort, never photoreal people presented as real, and never anything that implies a real result.
4. Otherwise honest typographic or generative compositions. Never fake product screenshots built from divs.
Flag every stand-in image in the final message for replacement. One aspect-ratio family, one reveal and one hover treatment for all imagery.

## 2. Hierarchy, spacing, color and tokens

**An existing system always wins.** Detect the framework, Tailwind version, existing tokens, component library and dark mode first. Map these rules onto what exists; never overwrite or silently migrate.

**Hierarchy (the job, not the styling):**
- Rank content into primary, secondary, tertiary, and actions into one primary, a few secondary, several tertiary per view. A destructive action isn't automatically loud.
- Size is not the only lever. Two weight bands (400/500 and 600/700) and three text colors (dark, grey, lighter grey) carry most UI hierarchy. Never below 400 for UI text.
- Emphasize by de-emphasizing: soften what competes instead of shouting louder.
- Choose elements semantically, style them hierarchically: section titles often behave as small labels. Labels on data are often unnecessary; let the value lead.
- Never grey text on a colored background: hand-pick a color of the background's hue with adjusted saturation and lightness, not white at lower opacity.
- Never rely on color alone; color supports a signal already carried another way.
- Design in grayscale first, then color, then depth, then finishing touches.

**Spacing and sizing:**
- Every value from a scale. Spacing on a 16px base: `4 8 12 16 24 32 48 64 96 128 192 256`. No two adjacent steps closer than 25%.
- Start with too much white space and remove it. Space around a group must exceed space within it.
- Don't fill the screen because it's there: give elements the width they need (a form can be 600px on a 1400px screen). Start at about 400px wide, then relax for larger screens.
- Don't scale everything proportionally: a 2.5x headline-to-body ratio on desktop becomes about 1.5 to 1.7x on a phone. Big elements shrink faster than small ones.

**Type scale:** hand-picked steps, not a strict modular ratio, for UI (for example 12, 14, 16, 18, 20, 24, 30, 36, 48, 60, 72). Use `rem` or `px`, never nested `em`. Measure 45 to 75 characters; line-height falls as size rises (headlines can sit near 1). Typeface and rendering details: taste-design.

**Color palettes with shades:**
- 8 to 10 greys (darkest is a very dark grey, not #000 for UI text), one primary (maybe two) with 5 to 10 shades, plus semantic ramps (danger, warning, success, info).
- Build a ramp: base = 500, then pick 900 and 100 against real uses, then midpoints 700 and 300, then 800, 600, 400, 200. Don't invent shades by eye after that.
- As shades move away from 50% lightness, raise saturation. To lighten, rotate hue toward 60/180/300°; to darken, toward 0/120/240°; never more than 20 to 30°.
- Greys can be warm or cool by tinting them slightly toward the accent's hue.
- Check every text-on-background pair the system actually produces as a matrix, not per component. In dark mode, re-pick shades; don't invert.

**Depth:** light comes from above. Raised = lighter top edge plus a small, sharp shadow below; inset (inputs, wells, checkboxes) = shadow at the top, lighter bottom lip. Shadows are a z-axis with about five levels (button, card, dropdown, sticky header, modal), assigned by elevation, not taste; two-part shadows (one large soft, one small tight) read more natural. Overlap elements and use color (lighter = closer) for depth without shadows. Use the minimum depth that conveys the relationship.

**Design tokens:** the twelve systems: font size, weight, line height, color, margin, padding, width, height, shadow, radius, border width, opacity (the last two are the most often forgotten). Emit them as CSS custom properties (or the project's theme format) and reference only tokens in components. If no token fits a decision, that gap is a finding.

**Finishing touches:** replace bullets with icons only when they carry meaning; accent borders sparingly; fewer borders (use spacing, background shifts or shadows instead); design empty states as part of the feature; selection color, focus ring and favicon in the identity; the footer and the 404 as final compositions that carry the concept.

## 3. Motion and transitions

Values for individual animations (curves, durations, scale, travel, stagger gaps) come from motion-polish. This section covers how several moving parts relate, interruption, gestures, naming, libraries and ready-made patterns.

**Choreography: cast every element before writing timing.**

| Role | What it is | Treatment |
|---|---|---|
| Lead | The one thing the user must notice | Moves first, travels most, stays longest |
| Support | Subtitle, CTAs, rest of a list | Follows with shorter, smaller motion |
| Decoration | Pills, dividers, background accents | Fade only, or nothing |
| Static | Everything else, including containers whose content animates | Doesn't animate |

If two elements want to be the lead, the design has a hierarchy problem motion can't fix.

Relate each moving pair:
- **Together** (default): same object or same moment, or order carries no meaning. An element that leaves stops taking space immediately so siblings close the gap while it fades. Swapping views in one container is a crossfade, not old-then-new. Sub-animations of one component share one timing family.
- **Overlap** (stagger): order means something and showing both at once is fine. Gaps shrink as the group goes on; vary distance by role, not just delay. Order follows importance, not DOM order. Direction follows reading or the cause (outward from the click).
- **Sequence**: only when overlap would look broken (two dense views in a container changing width and height, one thing passing through another, a box that draws before its checkmark). Start the second just before the first ends.
- **Carry**: when you can't steer a child's motion, move its parent and let the child come along.

Budgets and rules:
- Product UI groups finish in about 300ms total; long lists stagger only the first five or so. Marketing and first-visit moments (hero, intro) may run 100 to 150ms steps on 0.5 to 0.6s entrances.
- One entrance per container: if the panel slides in, its content is already there.
- **No stagger on frequent or keyboard-triggered UI** (menus, dropdowns, tabs, list rows, command palettes).
- Choreography never blocks interaction: anything visible is clickable.
- Sync secondary motion to the moment it belongs to (the press, the landing), not to a delay that looks about right. Scale duration with distance (clamp it) when a container resizes by varying amounts.
- Forward moves content left, back moves it right. Exits are simultaneous, shorter and simpler than entries, and leave the way they came.
- Reduced motion collapses choreography: no delays, no travel, opacity only, everything together.
- Write the timeline as a table (element, role, start, duration, motion, relationship) before coding, then list what you deliberately left still and why.

**Interruptible animations.** Test every animated surface by interrupting it at about 30% and 70%: close while opening, toggle five times in a second (it ends in the last click's state), switch to a third tab mid-flight, press Escape halfway (it closes and focus returns), click the page behind a closing overlay (the click goes through).

| Symptom | Cause | Fix |
|---|---|---|
| Jumps to fully open, then closes | `@keyframes` always restart at frame one | Transition between two states, with `@starting-style` for the entry |
| Restarts from zero each click | Changing `key` or re-applied initial values | Keep it mounted; change state |
| Clicks ignored until done | `isAnimating` guard or disabled trigger | Delete the guard |
| New content waits for old | Sequential presence mode | Let both move at once (pop-layout or sync) |
| Page blocked after closing | Overlay catches clicks while fading | `pointer-events: none` as soon as closing starts |
| Disappears or sticks after fast toggles | Old timeout or `animationend` still fires | Cancel on every change; check current state before unmounting |
| Drawer stops dead on grab or release | Fixed duration from zero speed | Spring from current position and velocity |

State changes on the click, never when the animation ends. Keyframes are fine only for what can't be reversed (spinners, marquees, one-time entrances).

**Gestures (drag, swipe, sheets).** For drawers and bottom sheets use an accessible library (snap points, focus trap, Escape) instead of hand-rolling; build custom only for bespoke drags.
- Two phases. **Track** while the pointer is down: position is the finger, 1:1, no easing, no transition (turn transitions off while a `data-swiping`-style flag is set), no framework state per move, `transform` written on the dragged element itself. **Release**: physics finishes the motion, seeded with release velocity (spring physics: apple-design).
- Dismiss on distance (about 40 to 50% of travel) **or** velocity (a fast flick over a short distance). Snap-back is fast.
- Bounce only after a drag that applied force (0.1 to 0.3); the same element closed by a button gets none.
- Derive linked values (overlay opacity, background scale) from drag progress, never as separate animations.
- Dismiss along the axis the element entered on. Hold-to-confirm runs `linear` while held and snaps back fast on release.
- `touch-action` on the drag axis, 44px hit areas via an invisible `::before`, hover gated behind `(hover: hover) and (pointer: fine)`, a single-pointer or keyboard alternative for every drag, and a test on a real phone.
- Reduced motion keeps direct tracking (the user makes that motion) but drops flings, bounce and decorative motion around it.

**Animation vocabulary** (name the effect before you prompt or brief it):

| Term | Means |
|---|---|
| Origin-aware | Grows out of its trigger, not its own center |
| Stagger / Orchestration | Items start one after another / several animations timed as one gesture |
| Crossfade / Morph | Two states fade in one spot / one shape becomes another |
| Shared element transition | An element travels and transforms into its place on the next view |
| Layout animation | Size or position change animates instead of snapping |
| Continuity transition | Before and after are visibly connected so the user stays oriented |
| Direction-aware | Forward slides one way, back the other |
| Scroll reveal / Scroll-driven | Plays on entering view / progress tied to scroll position |
| View transition | The browser morphs between two DOM states or pages |
| Clip-path reveal / Mask | Hard-edged uncover / soft, fadeable uncover |
| Rubber-banding | Resistance and snap-back past a boundary |
| Fill mode | Whether first/last keyframe styles apply before/after the run |
| Follow-through / Anticipation | Parts settle after the main move / small wind-up before it |
| Idle animation | Subtle motion while nothing is touched |
| Tabular numbers | Fixed-width digits so counters don't jitter |
| Jank / Layout thrashing | Dropped frames / read-after-write layout loops |

**Picking a UI or animation library.** Check what the project already uses first; don't churn dependencies. Plain CSS for hovers, fades and one-shot entrances. For React: Motion for springs, layout and exit animations and gesture values; an unstyled accessible primitives library (Base UI or the Radix family) for dialogs, popovers, menus and drawers; Sonner for toasts; cmdk for command menus; NumberFlow for animated numbers; dnd kit for drag and drop; Virtuoso for long lists. GSAP for multi-step timelines and scroll scenes (web-motion-gsap). Three.js or R3F only for real 3D (section 5). Never hand-roll a toast system, a div-based dialog with manual focus handling, or a number animation that re-renders text.

**Ready-made transition patterns (transitions.dev).** Portable CSS snippets namespaced `t-*`, each with a reduced-motion block. Match the visible element first, then the verb; when two fit, take the lighter one.

| Need | Pattern |
|---|---|
| Surface grows from its trigger / centered dialog | Menu dropdown / Modal open-close |
| Panel slides into a region / list to detail or step to step | Panel reveal / Page side-by-side |
| Container changes size / collapsible section | Card resize / Accordion (grid-rows 0fr to 1fr) |
| Text or icon changes in place | Text states swap, Text swap soft, Text morph / Icon swap |
| Number changes: noticed / quiet / an event | Number pop-in / Number subtle change / Spinning counter |
| Success, error, cleared field | Success check, Checkbox check / Error state shake / Input clear dissolve |
| Loading | Skeleton reveal, Shimmer text, Matrix dot loader, Thinking states |
| Hint, segmented control, notices | Tooltip / Tabs sliding / Toast, Banner stacking, Notification badge |
| Hero copy entering with rhythm | Texts reveal |
| Pointer playfulness (use sparingly) | Card hover tilt, Avatar group hover, Learn-more hover, Like button, Plus-to-menu morph |
| Direct manipulation | To-do reorder, Magnetic slider, Toggle |
| AI interfaces | Reasoning stream, Streaming text |

Keep each snippet's enumerated properties (never `transition: all`) and its reduced-motion block. **License (Transitions.dev License):** free for unlimited personal and commercial projects, including client websites, with no plan needed. Never repackage or publish the collection (or a substantial part) as a library, motion pack or animation kit. The repository LICENSE requires a Pro, Business or Lifetime plan to put the transitions inside templates, themes, starter kits or UI kits you sell or give away, and only if the transitions are part of a larger design, only the ones used are included, and the transitions.dev comment stays in the code. The skill folder's own LICENSE.txt is looser on templates; follow the stricter repository terms.

## 4. Modern CSS, always progressive

Every technique below is an enhancement: content is complete and visible without it, guarded by `@supports`, and calm under `prefers-reduced-motion`. Animate `transform`, `opacity`, `clip-path`, `filter` only.

**Scroll-driven animations.** `scroll()` tracks a scroller's progress (`scroll(root block)` for a reading bar); `view()` tracks an element crossing the scrollport. Ranges: `entry`, `exit`, `contain`, `cover`, `entry-crossing`, `exit-crossing` (for example `entry 10% entry 90%`). Use `both` fill, never `forwards`. They follow scroll speed, so they suit scrubbed effects; for "play once on entering view" use an observer plus a timed transition (motion-polish).
```css
@media (prefers-reduced-motion: no-preference) {
  @supports (animation-timeline: view()) {
    .chapter-img { animation: lift linear both; animation-timeline: view(); animation-range: entry 0% cover 50%; }
  }
}
@keyframes lift { from { scale: 1.08; opacity: .6; } }
```

**View Transitions.** Same-document: wrap the DOM update and fall back to an instant update.
```js
const go = (update) => document.startViewTransition ? document.startViewTransition(update) : update();
```
Cross-document (multi-page sites): opt in on both pages; unsupported browsers just navigate.
```css
@view-transition { navigation: auto; }
.card-img  { view-transition-name: case-hero; }   /* list page   */
.case-hero { view-transition-name: case-hero; }   /* detail page */
@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*), ::view-transition-old(*), ::view-transition-new(*) { animation: none; }
}
```
Rules: each `view-transition-name` must be unique on the page at once; group styling with `view-transition-class`; `match-element` auto-naming works only for same-document; keep the LCP element real HTML on the new page; move focus to `main` (or announce the title) after a custom route change. This is the cheapest way to get the "continuous motion between pages" award sites rely on.

**`@starting-style` + `allow-discrete`** for entering from `display: none` (popovers, dialogs) with no JavaScript. Guard the discrete part: some engines skip the exit and just hide the element, which is acceptable.
```css
[popover] { transition: opacity .2s, translate .2s, display .2s allow-discrete, overlay .2s allow-discrete;
  @starting-style { opacity: 0; translate: 0 .5rem; } }
[popover]:not(:popover-open) { opacity: 0; translate: 0 .5rem; }
```

**Container queries.** Components respond to their container, not the viewport; `cqi`/`cqw` units size display type to its column (check at 390px). Size queries are safe everywhere; style queries on custom properties are an enhancement.
```css
.card-wrap { container: card / inline-size; }
@container card (min-width: 28rem) { .card { grid-template-columns: 2fr 3fr; } }
```

**`:has()`** for parent and sibling state without JavaScript: `.field:has(:user-invalid)` for error styling, `body:has(dialog[open])` for scroll lock, `.card:has(img)` for layout variants. Keep selectors shallow.

**Anchor positioning** for tooltips and menus tied to their trigger: always with `position-try-fallbacks` and an `@supports (anchor-name: --a)` guard with a plain `position: absolute` fallback. Watch the renames (`inset-area` is now `position-area`, `position-try-options` is now `position-try-fallbacks`).

**Also worth knowing:** `sibling-index()` for staggers without nth-child ladders (degrades to no stagger); `interpolate-size: allow-keywords` to animate to `height: auto` (Chromium only, a bonus on top of a `grid-template-rows: 0fr` to `1fr` accordion); scroll-state container queries for a sticky header that changes when stuck (Chromium only, build the un-stuck state as default); `mix-blend-mode: difference` to keep fixed UI legible over changing imagery; `clip-path` shape transitions between matching shape types.

**Reduced-motion baseline** in every project, then design the calm path on purpose (keep color, underline and fill state changes):
```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important;
    transition-duration: .01ms !important; scroll-behavior: auto !important; }
}
```

## 5. Optional 3D (showpiece sites only)

**When it's allowed:** the concept genuinely needs depth or a real object (a product to rotate, a material, a spatial idea), the owner approved it, and the brief earned the theatre (portfolio, launch, studio). Never on local service, clinic or trust-first sites, and never as decoration. First ask whether CSS 3D transforms, a video or Canvas 2D would do; a shader-only image effect is lighter than a scene.

**Budgets (on a mid-range phone, throttled):**
- JS: whole page under 300KB gzipped before 3D; load the 3D library and models lazily with a dynamic import after the hero has painted. Compressed models (Draco) and textures (KTX2); page weight under 3MB.
- Under 100 draw calls; instancing for repeated meshes; under 1M triangles (far fewer on phones); one canvas per page.
- Device pixel ratio capped at 2 (1.5 or adaptive on phones); antialias off if the scene allows.
- 60fps target, never under about 55 on desktop or a visibly smooth rate on the phone; render on demand for static scenes; drop DPR or effects when frame rate falls.
- Pause the render loop when the canvas is off screen or the tab is hidden; dispose geometries, materials and textures on unmount; never allocate or set framework state inside the frame loop.

**Fallback and access:**
- The LCP element stays HTML text or an `<img>`, never the canvas. All content and headings live in the DOM; the canvas is `aria-hidden` and decorative.
- A designed static fallback (a still render, poster image or gradient) for reduced motion, Save-Data, no WebGL and slow devices. It must look finished, not broken: it's what crawlers and many visitors see.
- Under reduced motion the 3D never starts. Pointer-driven rotation gets keyboard or button controls; drag-to-rotate never traps page scroll.
- Text over a canvas needs a DOM scrim for contrast.

**ThreeUI components (added Dec 21, 2026).** ThreeUI (https://threeui.com, source https://github.com/MengTo/threeui, MIT) is a library of ready-made 3D, shader and canvas scenes: 50 Community parent components with 164 free variants, plus generated per-component build guides (`src/components/buildSkillMarkdown.js`). The same limits as above apply: only on showpiece sites the owner approved, never on local service, clinic or trust-first sites, and never as decoration.
- Use only Community (free) components and their free variants. Pro and Beta components need a paid ThreeUI account and its CLI login; don't use them or sign in.
- Don't run the ThreeUI CLI or `npm install` it just to read a component. Read the source in the repository or the generated guide, and copy only the component and assets you need.
- Self-host everything. Some Community scenes load images, video or textures from threeui.com or ThreeUI-managed endpoints, and catalog thumbnails and preview videos served from threeui.com are not covered by the MIT license (`ASSET-LICENSES.md`). Download only assets the license allows, keep a copy on the site, replace any hotlinked URL, and never ship catalog thumbnails or preview media.
- Respect asset and font licenses: bundled fonts are SIL OFL 1.1 (keep their notices), bundled Three.js is MIT, and open-source libraries loaded from public CDNs should be pinned and served from the site where practical (`THIRD_PARTY_NOTICES.md`). Record the source and license of each borrowed component in the project notes.
- Performance: lazy-load the component with a dynamic import after the hero has painted, or when it nears the viewport; keep the budgets above; show the designed static fallback for reduced motion, Save-Data, no WebGL and slow phones; pause rendering off screen. Check the component's own code for remote requests, autoplay and heavy textures before using it.

## 6. Stability: no layout shift, and break it before users do

**Layout shift.** Test cold (cache off), slow (Slow 4G, 4x CPU on mobile) at 390px and 1440px, and watch the load, not just the CLS number; the measurement misses transforms, iframes and text that changes width in place. Fix the cause by making the final size known before content arrives. Never hide, fade or delay content to mask a shift.

| Shift | Fix |
|---|---|
| Web font swap reflows text | Metric-matched fallback `@font-face` (`size-adjust`, ascent/descent/line-gap overrides generated from the real files); preload only the one or two above-the-fold fonts |
| Images, video, iframes, inline SVG pop in | `width`/`height` attributes or `aspect-ratio`; embeds in a wrapper with a reserved height |
| Late banners, conditional sections, counts | Reserve the space, render on the server, or move it where it pushes nothing (fixed overlay, end of page) |
| Skeleton swaps to a different size | Skeleton built from the real component, with full line-height bars and the real item count |
| Button label changes (Send, Sending, Sent) | All labels stacked in one grid cell, inactive ones `visibility: hidden` |
| Bold on hover or selection | Hidden bold copy reserves the width |
| Numbers update (prices, timers, counters) | `tabular-nums` and a `min-width` in `ch` |
| Border appears on hover or focus | Transparent border always present, or `outline`/`box-shadow` |
| Form errors push the submit button | Reserve one line under each field, or an error summary |
| Toasts, cookie notices, chat widgets push content | Fixed overlays only |
| Scrollbar appears or a dialog locks scroll | `scrollbar-gutter: stable` on `html` |
| Full-height sections resize while scrolling on phones | `svh` for layout heights; `dvh` only for full-screen overlays; `width: 100%`, never `100vw` |
| Server and client render different layouts (theme, auth, breakpoints) | Set theme before paint, read state on the server, CSS media queries for layout |
| Sticky header changes height | Keep its in-flow height constant; scale contents with `transform` |
| Split-text or JS reveals reflow the hero | Never hide the LCP element waiting for script; split text without changing line boxes |

Also check after interaction: errors, "Copied" labels, live counters, opening dialogs and menus, and anything that loads above the reader (`scroll-margin-top` for anchor links under a sticky header).

**Break-it stress test.** Feed the worst realistic data through the same path the real content uses (never hand-edit markup to fake it), then check each case at the real container width, 320px, the widest layout, 200% zoom, dark mode and RTL if supported.
- **Long text:** long double-barrelled names, long business names, a long email or URL with no break points, long translated button labels, long headings at 390px.
- **Short and missing:** a one-letter name, missing optional fields (no orphaned dash or empty line), a missing or broken image (falls back to initials or a designed placeholder).
- **Empty, one, many:** zero items with a designed empty state, exactly one ("1 review", not "1 reviews": `Intl.PluralRules`), the realistic maximum (virtualize or paginate long lists).
- **Numbers and dates:** locale formatting with `Intl.NumberFormat`, huge values, null guarded.
- **Scripts and symbols:** emoji, diacritics and tall scripts (not clipped by tight line-height), RTL direction.
- **Slow network and failure:** slow 4G with cache off, failed requests, forms submitting slowly (pending state at final size, no double submit).
- **Rapid input:** double clicks, rapid toggles, Back mid-transition, resize and rotate mid-animation.
- **Environment:** keyboard only, 200% zoom and larger root font size, reduced motion, high contrast, touch with no hover, JavaScript failing (content still readable).

Typical fixes: `min-width: 0` on flex/grid text columns (`minmax(0, 1fr)`), `flex-shrink: 0` on avatars, icons and trailing actions, `overflow-wrap: anywhere` on emails and URLs, `white-space: nowrap` on badges, top-align rows once text wraps, widths from content not fixed `width`. Decide per field: wrap identifying text, end-truncate secondary metadata (with a way to read it in full), middle-truncate file names and emails, clamp card previews, never truncate prices, dates or anything compared.

## 7. Final jury score

Score like an award jury: from what a visitor sees and what the browser measures, never from the code, the design notes or what was intended. Scores are estimates; this rubric borrows the public weighting used by award juries and has no affiliation with any award body.

**Evidence first.** Production build, not a dev server. Headless-browser screenshots of every page type (home, each top-level page, one inner page per collection, the 404) at 1440 desktop and 390 phone (throttled 4x CPU and slow 4G), plus reduced-motion frames, keyboard-focus frames, hover rest/hover pairs for primary targets, transition frames, and the end of each page. Measure LCP, CLS, INP, frame rate while scrolling, page weight and JS weight, and run Lighthouse and axe. Note console errors, failed requests and horizontal overflow.

**Blind critic.** Use a fresh reviewer that never saw the code or the design notes, if available; give it only the screenshots, the measurements and this rubric. Otherwise self-score from the evidence before rereading any notes, and say so on the card. Before scoring, the critic writes in one sentence what it thinks the site's idea is; if that doesn't match the concept card, the site isn't saying it (a Creativity fix to make in the site, not an argument with the critic).

**Rules:** no evidence, no points. Every score cites a screenshot or a measurement. Start every category at 6 and make the evidence earn each point above it. Don't argue a score up; dispute one only by pointing at a misread screenshot. Leave out what stills can't show (how motion feels, sound) instead of assuming it's good. A hard-requirement failure caps Usability and Accessibility at 6.

| Category | 6 | 7 | 8 | 9 |
|---|---|---|---|---|
| Design 40% | Clean but could be any template; safe type, uniform spacing | Clear type system, intentional palette, good hierarchy, one or two memorable compositions | Every frame composed, type used as image, varied rhythm, every detail designed (hover, focus, footer, 404) | Inevitable: nothing to add or remove; recognizable from a crop |
| Usability 30% | Works, but long loader, unclear nav, squished phone or dropped frames | Fast, clear nav, phone works, reduced motion acceptable | Instant orientation, phone composed for the hand, transitions never block, accessibility complete, smooth, primary targets answer in the motion verb | All of 8 plus delightful feedback and zero friction everywhere |
| Creativity 20% | Known patterns, competently assembled | One subject-specific idea, partly carried through | Concept drives layout, motion and the signature moment | A new interaction idea others will reference |
| Content 10% | Placeholder-feeling or generic | Specific copy, honest imagery, clear story | Copy with voice and substance; work and services explain problem, idea, outcome | Content and design inseparable |

| Developer area | An 8 needs |
|---|---|
| Semantics/SEO | `lang`, one `h1`, ordered headings, landmarks, unique title and description per page, canonical, sitemap, robots, structured data, a real 404 status |
| Animations/Transitions | Continuous transitions between pages and states, no primary target with a color-only hover, interruptible, smooth scroll, no layout properties animated |
| Accessibility | Zero serious or critical axe issues, skip link first, every focus stop visible, nothing hidden or still moving under reduced motion, AA contrast everywhere |
| WPO | Throttled mobile LCP under 2.5s, CLS under 0.05 (0.1 is a fail), INP under 200ms, any intro done within 2.6s, JS under 300KB gzipped, page under 3MB |
| Responsive | No overflow, targets at least 24px (44px primary), phone layout composed at 390px, large screens capped and not sparse |
| Markup/Meta-data | Open Graph and social tags with a loading OG image, favicon set, viewport, alt text, accessible names on every control |

**Weighted overall = 0.4 Design + 0.3 Usability + 0.2 Creativity + 0.1 Content.** The target is 8 or more in every category, all hard requirements passing.

**Output format:**
```
Estimate only. <Fresh reviewer | Self-score>, <n> pages, <date>.
Idea, as the critic read it: <one sentence>
| Criterion | Score | Evidence |   (Design, Usability, Creativity, Content)
| Developer area | Score | Evidence |   (six rows)
Weighted overall: <x.x>
Fixes, most score gained first:
1. [Category] <screenshot or metric>: what is wrong, and exactly what to change
Measured: mobile LCP, CLS, INP, frame rate, axe serious/critical count, overflow, weights.
Not scored: what stills can't show.
```
Fixes are concrete ("phone home: the case title wraps to five lines at 390px; drop the display size to 14cqi"), never generic ("improve typography"), and judge the site on screen rather than proposing a new concept. **Re-score after fixes with a new fresh reviewer** that never sees the earlier card, then show the change per category. Final pass: remove the weakest decorative effect (hover, press and focus feedback are not accessories; restyle them, never cut them).

---
Credits: distilled from juliobsz/skills (MIT), emilkowalski/skills (MIT), AThevon/genjutsu (MIT), Jakubantalik/transitions.dev (Transitions.dev License: free in personal and commercial projects including client sites; no redistribution as a library or pack; templates and themes you sell or give away need a Pro, Business or Lifetime plan) and edisonmbli/refactoring-ui-skill (MIT; rules from the book Refactoring UI by Adam Wathan and Steve Schoger).
