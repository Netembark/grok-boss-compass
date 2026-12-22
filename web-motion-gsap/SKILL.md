---
name: web-motion-gsap
description: >-
  Use for smooth-scroll and scroll-driven motion on websites built with GSAP and
  Lenis: Lenis smooth scroll, ScrollTrigger pinned or scrubbed sections,
  parallax, horizontal galleries, timelines and sequencing, staggered text and
  image reveals, magnetic hover and cursor effects, and cinematic hero motion
  (luxury, editorial, portfolio feel). Heavy motion only on sites where the
  owner has approved it; never edit a live client WordPress site without
  website-change-guard; always support prefers-reduced-motion and check mobile
  performance and Core Web Vitals. For small UI micro-interactions use
  motion-polish instead.
---
# Web motion with GSAP, ScrollTrigger and Lenis

One reference for scroll-driven and choreographed motion: the GSAP core, timeline, ScrollTrigger and performance rules, plus a Lenis smooth-scroll "cinematic" system (tokens, reveals, parallax, pinned scenes, hover and cursor effects). GSAP and all its plugins are free for commercial use.

## Guardrails (read first; these override everything below)
1. **Approval.** Heavy scroll motion (smooth-scroll hijacking, pinned or scrubbed scenes, parallax, custom cursor, mouse-reactive layers) goes only on sites where the owner has approved it. Default to subtle reveals, or none. Medical, dental, legal and other trust-first sites get the calm tier only: short fades, no scroll hijack, no cursor effects. Show a preview first.
2. **Live client sites.** Never add or change motion on a live client WordPress (or other CMS) site without following the website-change-guard skill: read the ledger, work on staging or a preview, snapshot first, add the work to the ledger, never restore an old backup to undo it. Also follow website-seo-build-standard and website-project-system.
3. **Reduced motion.** Every build must honor `prefers-reduced-motion: reduce`: no Lenis, no pinning or scrubbing, no parallax, no blur or slide reveals; content is simply visible. Touch devices (`pointer: coarse`) get no cursor or mouse effects.
4. **No-JS and failure safety.** Content must be readable with JavaScript off or if the script fails. Only hide elements with a class that JavaScript adds itself, and only after confirming motion is allowed.
5. **Accessibility and speed come first.** WCAG 2.2 AA (focus states, no motion-only information, no content that traps scroll, pause/stop for anything that moves long) and the speed rules in website-seo-build-standard (mobile LCP under 2.5 s, INP under 200 ms, CLS under 0.1) win over any effect. If an effect costs a metric, simplify or drop it.
6. **Mobile performance check is mandatory** before calling any motion work done (see "Verify" below).

## When to use GSAP
Use it for sequencing, timelines, scroll-linked animation (ScrollTrigger), SVG, or animations that must be paused, reversed, seeked or coordinated across elements. For a simple hover or fade, CSS is enough (see motion-polish). GSAP runs in any framework or vanilla JS and powers Webflow Interactions, so GSAP patterns help when debugging Webflow animation behavior.

Install: `npm i gsap lenis`, or load both from a CDN with a pinned version (never an unpinned `latest`). Register plugins once: `gsap.registerPlugin(ScrollTrigger)`.

## 1. Core tweens
- `gsap.to` (current to vars), `gsap.from` (vars to current; good for entrances), `gsap.fromTo` (explicit both ends), `gsap.set` (instant). Use camelCase property names (`backgroundColor`, `rotationX`).
- Common vars: `duration` (seconds, default 0.5), `delay`, `ease`, `stagger`, `overwrite` (`"auto"` kills only conflicting properties), `repeat` (-1 forever), `yoyo`, `onStart/onUpdate/onComplete`, `clearProps` (remove inline styles at the end; clearing any transform property clears the whole transform).
- Prefer transform aliases over a raw `transform` string: `x`, `y`, `xPercent`, `yPercent`, `scale`, `rotation`, `rotationX/Y`, `skewX/Y`, `transformOrigin`. Relative values work: `x: "+=20"`. Directional rotation: `"-170_short"`, `"_cw"`, `"_ccw"`.
- Use `autoAlpha` instead of `opacity` for fades: at 0 it also sets `visibility: hidden`, so invisible elements never block clicks.
- Eases: built-ins `power1..4`, `back`, `bounce`, `circ`, `elastic`, `expo`, `sine`, each with `.in`, `.out`, `.inOut`; `"none"` is linear. Custom curves: `CustomEase.create("name", ".17,.67,.83,.67")` (cubic-bezier values) or SVG path data.
- Stagger: `stagger: 0.1`, or `{ each: 0.1, from: "center" | "start" | "end" | "edges" | "random" | index }`, or `{ amount: 0.3 }` for a fixed total.
- Function-based values run once per target: `x: (i, el, all) => i * 50`.
- `gsap.defaults({ duration: 0.6, ease: "power2.out" })` sets project-wide defaults.
- Several `from()`/`fromTo()` tweens on the same property of the same element: set `immediateRender: false` on the later ones, or they will never be visible. `from()` uses the current state as the end state.
- Store the return value to control playback: `.pause() .play() .reverse() .kill() .progress(0.5) .time(0.2)`.
- Do not use both `svgOrigin` and `transformOrigin` on one SVG element. Do not invent ease names.

## 2. Responsive and reduced motion: `gsap.matchMedia()`
Runs setup only while a media query matches and reverts everything it created when it stops matching. Use it for breakpoints and for reduced motion. Do not nest `gsap.context()` inside it; call `mm.revert()` on teardown.

```js
const mm = gsap.matchMedia();
mm.add(
  {
    desktop: "(min-width: 800px)",
    reduce: "(prefers-reduced-motion: reduce)",
    fine: "(pointer: fine)",
  },
  (ctx) => {
    const { desktop, reduce, fine } = ctx.conditions;
    if (reduce) return;                 // static content, nothing animated
    // build scroll scenes only here; pin/scrub only if desktop
    return () => { /* optional cleanup */ };
  }
);
```
`gsap.matchMediaRefresh()` re-runs matching handlers after a reduced-motion toggle.

## 3. Timelines
```js
const tl = gsap.timeline({ defaults: { duration: 0.6, ease: "power3.out" } });
tl.to(".a", { x: 100 })
  .to(".b", { y: 50 }, "<0.1")     // 0.1s after the previous start
  .addLabel("end", "+=0.3")
  .to(".c", { autoAlpha: 0 }, "end");
```
- Position parameter (3rd argument): absolute `1`; relative `"+=0.5"`, `"-=0.2"`; label `"intro"`, `"intro+=0.3"`; placement `"<"` (same start as previous), `">"` (after previous end, default), `"<0.2"`.
- Options: `paused`, `repeat`, `yoyo`, `defaults`, callbacks. A timeline's duration comes from its children, not a constructor value.
- Nest with `master.add(child, 0)`. Control with `play, pause, reverse, restart, time(), progress(), kill()`, and `tweenFromTo("a","b")`.
- Prefer a timeline and position parameter over chaining with `delay`. Use labels for readable sequences.

## 4. ScrollTrigger
```js
gsap.to(".box", {
  x: 500,
  scrollTrigger: {
    trigger: ".box",
    start: "top 82%",            // "triggerPos viewportPos"
    end: "bottom center",
    toggleActions: "play none none none", // onEnter onLeave onEnterBack onLeaveBack
    once: true,
  },
});
```
Key options: `trigger`, `start`, `end` (also `"+=300"`, `"+=100%"`, `"clamp(top bottom)"`, or a function), `endTrigger`, `scrub` (true or seconds of catch-up), `pin`, `pinSpacing`, `anticipatePin`, `snap`, `toggleClass`, `once`, `id`, `refreshPriority`, `invalidateOnRefresh`, `horizontal`, `scroller`, `containerAnimation`, `markers` (dev only).

- **Scrub** ties progress to scroll: `scrub: true` is direct; `scrub: 1` adds smooth lag. Use `scrub` or `toggleActions`, not both (scrub wins).
- **Pin** an element for a scroll range: `{ trigger: ".section", start: "top top", end: "+=1000", pin: true, scrub: 1 }`. Do not animate the pinned element itself, animate its children.
- **Timeline + scroll:** put the ScrollTrigger on the timeline, never on a child tween: `gsap.timeline({ scrollTrigger: {...} }).to(...)`. ScrollTriggers belong only on top-level tweens or timelines; never nest them inside a parent timeline.
- **Batch** elements that enter together (good IntersectionObserver alternative):
```js
ScrollTrigger.batch(".card", {
  start: "top 85%", once: true, interval: 0.1, batchMax: 4,
  onEnter: (els) => gsap.to(els, { autoAlpha: 1, y: 0, stagger: 0.08, overwrite: true }),
});
```
  Do not pass `trigger`, `animation`, `scrub`, `snap` or `toggleActions` to `batch`.
- **Horizontal "fake" scroll** with `containerAnimation`: pin a panel, animate an inner wrapper's `x` with `ease: "none"` (required for 1:1 sync), and reference that tween as `containerAnimation` for nested triggers. Pinning and snapping are not available on `containerAnimation` triggers.
- **Refresh and order:** create ScrollTriggers top to bottom, or set `refreshPriority`. Call `ScrollTrigger.refresh()` after images, fonts or content change layout (resize is automatic, debounced 200 ms), not on every resize.
- **Cleanup:** kill stray triggers on route change (`ScrollTrigger.getAll().forEach(t => t.kill())` or `getById(id)?.kill()`). In React use the `useGSAP()` hook from `@gsap/react` (or `gsap.context()` and `ctx.revert()`).
- **Third-party smooth scroll:** GSAP's own ScrollSmoother needs no proxy. For another scroller, use `ScrollTrigger.scrollerProxy` and call `ScrollTrigger.update` on its scroll event. (Lenis on the document scroller needs only the `lenis.on("scroll", ScrollTrigger.update)` line below.)
- Remove `markers: true` before shipping.

## 5. Lenis smooth scroll + GSAP (cinematic setup)
Drive Lenis from the GSAP ticker so scroll and ScrollTrigger stay in sync. Initialize once, after the DOM exists, and only when motion is allowed.

```js
import Lenis from "lenis";
import "lenis/dist/lenis.css";
import { gsap } from "gsap";
import { ScrollTrigger } from "gsap/ScrollTrigger";

gsap.registerPlugin(ScrollTrigger);
gsap.defaults({ ease: "power3.out", duration: 0.85 });

const reduceMotion = matchMedia("(prefers-reduced-motion: reduce)").matches;
const coarse = matchMedia("(pointer: coarse)").matches;
let lenis;

if (!reduceMotion) {
  document.documentElement.classList.add("has-motion"); // only now are items hidden
  lenis = new Lenis({ lerp: 0.08, smoothWheel: true, wheelMultiplier: 0.9, anchors: true });
  lenis.on("scroll", ScrollTrigger.update);
  gsap.ticker.add((t) => lenis.raf(t * 1000));
  gsap.ticker.lagSmoothing(0);
}
addEventListener("load", () => ScrollTrigger.refresh());
```
- Easing options: `lerp` (0.05 slow and heavy to 0.12 snappy; 0.08 is the cinematic default) or `duration` with a custom `easing`. Pick one style.
- Keep touch scrolling native (Lenis's default); do not boost `touchMultiplier`.
- Put `data-lenis-prevent` on nested scrollable areas (modals, menus, code boxes) so they scroll normally. Call `lenis.stop()` while a modal or menu is open and `lenis.start()` after. Use `lenis.scrollTo(target, { offset, duration })` for anchors; keep `#hash` links and focus working.
- On route change or teardown: `lenis.destroy()` and kill ScrollTriggers before initializing the next view.

## 6. Motion taste and tokens (cinematic tier)
Smooth, elegant, slightly delayed, intentional. Staggers guide reading order; layered movement adds depth without busyness; scenes start when they enter the viewport. Subtlety over intensity. Avoid bounce, elastic or springy ease, abrupt transitions, large scale jumps, gaming-style effects.

| Token | Value |
|---|---|
| Eases | `power3.out`, `power4.out`, `expo.out` (scrubbed movement: `"none"`) |
| Reveal duration | 0.75 to 1.1 s |
| Hover duration | 0.35 to 0.6 s |
| Scroll scrub | `scrub: 0.8` to `1.4` |
| Cursor lag | 0.25 to 0.45 s |
| Text stagger | words 0.035 to 0.07 s; lines 0.08 to 0.14 s |
| Card stagger | 0.06 to 0.1 s |
| Reveal trigger | `start: "top 82%"`, `once: true` |
| Pin hand-off | `anticipatePin: 1` |

Choreography order: hero media first, headline lines second, supporting copy third, CTA last. Sections: label, heading, media, then cards. Pinned scenes: one idea per viewport. Parallax: background slower, foreground slightly faster, text mostly stable. Hover and cursor effects must support navigation intent, not fight it.

## 7. Recipes
Markup uses small data attributes so the system is reusable: `data-motion-text="lines|words"`, `data-reveal="fade-up|blur-in|scale|slide-left|slide-right"`, `data-reveal-group` / `data-reveal-item`, `data-image-reveal`, `data-parallax-section` / `data-parallax-image` / `data-parallax-speed`, `data-magnetic`, `data-cursor` / `data-cursor-label`, `data-mouse-parallax` / `data-mouse-depth`, `data-horizontal-gallery` / `data-horizontal-track`, `data-story-scene` / `data-story-panel`.

CSS foundation (items hidden only when JavaScript has added `has-motion`):
```css
html.has-motion [data-motion-text], html.has-motion [data-reveal],
html.has-motion [data-reveal-item], html.has-motion [data-image-reveal] { visibility: hidden; }
.motion-line-mask, .motion-word-mask { display: inline-block; overflow: hidden; vertical-align: top; }
.motion-line, .motion-word { display: inline-block; will-change: transform, opacity; }
[data-image-reveal] { overflow: hidden; }
[data-parallax-image] { display: block; width: 100%; height: 115%; object-fit: cover; will-change: transform; }
[data-cursor] { position: fixed; left: 0; top: 0; z-index: 9999; pointer-events: none;
  mix-blend-mode: difference; transform: translate3d(-50%, -50%, 0); will-change: transform; }
@media (prefers-reduced-motion: reduce), (pointer: coarse) { [data-cursor] { display: none; } }
```

**Text reveal** (split into words or lines in masked wrappers; keep the full text in `aria-label` on the parent and `aria-hidden` on the pieces):
```js
gsap.utils.toArray("[data-motion-text='words']").forEach((el) => {
  splitWords(el);                                  // wraps each word in .motion-word-mask > .motion-word
  gsap.set(el, { autoAlpha: 1 });
  gsap.fromTo(el.querySelectorAll(".motion-word"),
    { yPercent: 110, autoAlpha: 0, filter: "blur(8px)" },
    { yPercent: 0, autoAlpha: 1, filter: "blur(0px)", duration: 0.9, ease: "power4.out",
      stagger: 0.055, scrollTrigger: { trigger: el, start: "top 82%", once: true } });
});
```
Lines work the same with `.motion-line`, `duration: 1`, `stagger: 0.11`, `start: "top 84%"`. Use hand-written line wrappers when exact breaks matter.

**Scroll reveals** from a preset map (use `autoAlpha` and transforms; blur only on text or small elements):
```js
const presets = {
  "fade-up":     { from: { y: 32, autoAlpha: 0 }, to: { y: 0, autoAlpha: 1 } },
  "blur-in":     { from: { y: 18, autoAlpha: 0, filter: "blur(10px)" }, to: { y: 0, autoAlpha: 1, filter: "blur(0px)" } },
  "scale":       { from: { scale: 0.96, autoAlpha: 0 }, to: { scale: 1, autoAlpha: 1 } },
  "slide-left":  { from: { x: 48, autoAlpha: 0 }, to: { x: 0, autoAlpha: 1 } },
  "slide-right": { from: { x: -48, autoAlpha: 0 }, to: { x: 0, autoAlpha: 1 } },
};
// each [data-reveal]: gsap.fromTo(el, p.from, { ...p.to, duration: 0.9, ease: "power4.out",
//   scrollTrigger: { trigger: el, start: "top 84%", once: true } })
// each [data-reveal-group]: fromTo its [data-reveal-item]s with y:36, blur(8px), duration 0.95, stagger 0.075
```

**Clip image reveal:**
```js
gsap.timeline({ scrollTrigger: { trigger: figure, start: "top 82%", once: true } })
  .fromTo(figure, { clipPath: "inset(0 0 100% 0)" }, { clipPath: "inset(0 0 0% 0)", duration: 1.1, ease: "power4.out" })
  .fromTo(img, { scale: 1.08, autoAlpha: 0.75 }, { scale: 1, autoAlpha: 1, duration: 1.2, ease: "power4.out" }, 0);
```

**Parallax** (speed differences, not drama):
```js
gsap.to(layer, {
  y: () => innerHeight * speed * -1,         // speed default 0.18
  ease: "none",
  scrollTrigger: { trigger: section, start: "top bottom", end: "bottom top", scrub: 1.2, invalidateOnRefresh: true },
});
```

**Pinned horizontal gallery** (story moments only):
```js
gsap.to(track, {
  x: () => -(track.scrollWidth - innerWidth), ease: "none",
  scrollTrigger: { trigger: section, start: "top top", end: () => `+=${track.scrollWidth}`,
    scrub: 1, pin: true, anticipatePin: 1, invalidateOnRefresh: true },
});
```

**Sticky story scene** (one idea per viewport):
```js
gsap.timeline({ scrollTrigger: { trigger: scene, start: "top top",
    end: () => `+=${panels.length * innerHeight}`, scrub: 1.1, pin: true, anticipatePin: 1 } })
  .to(panels, { yPercent: -100 * (panels.length - 1), ease: "none" })
  .to(depthLayers, { yPercent: -16, ease: "none" }, 0);
```

**Magnetic hover** with `quickTo` (translate only, scale under 1.03; cards rotate under 4 deg; pointer devices only):
```js
const xTo = gsap.quickTo(el, "x", { duration: 0.45, ease: "power3.out" });
const yTo = gsap.quickTo(el, "y", { duration: 0.45, ease: "power3.out" });
el.addEventListener("pointermove", (e) => {
  const r = el.getBoundingClientRect();
  xTo((e.clientX - r.left - r.width / 2) * strength);   // strength about 0.18
  yTo((e.clientY - r.top - r.height / 2) * strength);
});
el.addEventListener("pointerleave", () => { xTo(0); yTo(0); });
```
Other hover recipes: image zoom `scale 1` to `1.06` over 0.7 s `power3.out`; animated arrow `x: 0` to `6`; directional hover under 16 px; grayscale-to-color only on small or medium media.

**Custom cursor** (atmosphere, not decoration; `quickTo` x/y with 0.35 s lag; scale to 1.75 and show a label on `[data-cursor-label]` targets; hidden for reduced motion and touch). Keep the real cursor and focus rings usable.

**Mouse-reactive layers:** one `pointermove` listener per section, `quickTo` per layer with `duration: 0.8`, offset = distance from center times a depth of about 0.04. Barely visible depth.

Init order: text reveals, scroll reveals, image reveals, parallax, galleries, story scenes, magnetic, cursor, mouse parallax, then `ScrollTrigger.refresh()`.

## 7b. Official GSAP plugins (added Dec 21, 2026)
From the official plugin skill in github.com/greensock/gsap-skills (MIT). Every GSAP plugin, including the formerly paid SplitText and MorphSVG, is now free for commercial use and ships in the public `gsap` npm package (`gsap/SplitText`, `gsap/MorphSVGPlugin`, and so on). Never add a GreenSock auth token, an `.npmrc` for `npm.greensock.com`, or a Club GSAP signup. The guardrails at the top still apply to every plugin: heavy motion only where approved, reduced motion, mobile performance, and website-change-guard on live client sites. Register each plugin once, before first use: `gsap.registerPlugin(SplitText, Flip)`. Load only the plugins a page uses.

**SplitText (letter-by-letter, word or line headlines)**
- `SplitText.create(target, { type: "words, chars" })` returns `chars`, `words`, `lines` and, with `mask`, `masks`. Split only the units you animate. `mask: "lines" | "words" | "chars"` wraps each unit in an `overflow: clip` wrapper for reveal effects.
- Use `autoSplit: true` with `onSplit(self)` and build the animation inside `onSplit`, returning it, so the split reruns after fonts load or the width changes and the animation stays in sync. Without `autoSplit`, split after `document.fonts.ready`.
- Accessibility: the default `aria: "auto"` puts an `aria-label` on the element and `aria-hidden` on the pieces. Use `aria: "none"` plus a screen-reader-only copy when the heading holds links or other semantics. Splitting chars only can cause mid-word breaks; include words or set `smartWrap: true`. `ignore: "sup"` leaves parts unsplit. Avoid `text-wrap: balance` on split text. No support for SVG `<text>`.
- Call `split.revert()` (or let `gsap.context()` / `useGSAP()` revert) on teardown or route change.
- Hero headline caution: don't hide the LCP heading behind a split that waits for JavaScript or fonts; animate it in quickly or leave it visible (see Performance rules). Under reduced motion, don't split; show the plain heading. Prefer line or word reveals on phones; char staggers on long headlines add many elements.

**Flip (animate between two layout states)**
- `const state = Flip.getState(".item")`, change the DOM (reorder, filter, add or remove, toggle a class, move an element between containers), then `Flip.from(state, { duration: 0.6, ease: "power3.inOut" })`. Options: `absolute`, `nested`, `scale` (default true, avoids stretching), `simple`, `onEnter` / `onLeave` for items that appear or disappear, `stagger`. Give items `data-flip-id` when the same item is re-created.
- Good for gallery filters, card-to-detail expansion and list reordering. Keep it keyboard-operable and move focus sensibly after the change.

**Draggable and Inertia (drag interactions)**
- `Draggable.create(".box", { type: "x", bounds: "#container", inertia: true, edgeResistance: 0.8 })`; `type` can be `"x"`, `"y"`, `"x,y"`, `"rotation"` or `"scroll"`. `inertia: true` needs InertiaPlugin. Callbacks: `onDragStart`, `onDrag`, `onDragEnd`, `snap`.
- WCAG 2.5.7: anything draggable also needs a non-drag control (previous/next buttons, arrow keys). Don't trap vertical page scroll on touch; use `type: "x"` for horizontal carousels and test on a phone. Provide visible buttons or labels.

**Observer (swipe, wheel and pointer gestures)**
- `Observer.create({ target: "#area", onUp, onDown, onLeft, onRight, tolerance: 10, type: "touch,pointer" })` normalizes swipes and scroll direction. Never use it to hijack normal page scrolling unless the owner approved heavy motion; keep native scroll, keyboard and focus working.

**DrawSVG (draw or erase strokes)**
- The `drawSVG` value is the visible segment of the stroke, `"start end"` in percent or length: `gsap.from("#path", { duration: 1.2, drawSVG: 0 })` draws from nothing; `gsap.fromTo("#path", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%" })` is explicit. The element needs a visible `stroke` and `stroke-width`. Only strokes are affected, not fills. Prefer single-segment `<path>` elements; contents of `<use>` can't be changed. Good for signature underlines, route lines on maps and logo outlines; decorative SVGs stay `aria-hidden="true"`.

**MorphSVG (morph one shape into another)**
- `gsap.to("#menu", { duration: 0.4, morphSVG: "#close" })`; the object form takes `shape`, `type: "rotational"` (avoids kinks), `map`, `shapeIndex` (`"log"` prints the auto value; use it when a morph twists or inverts), `smooth` and `curveMode` (v3.14+). Shapes need not have the same point count. Convert `circle`, `rect`, `ellipse` and `line` with `MorphSVGPlugin.convertToPath()`. Typical uses: menu-to-close icons and shape transitions between sections.

**MotionPath (move along a path)**
- `gsap.to(".dot", { duration: 2, motionPath: { path: "#route", align: "#route", alignOrigin: [0.5, 0.5], autoRotate: true } })`; `path` is a selector, element, path string or array of points; `curviness` smooths point arrays. Can be scrubbed with ScrollTrigger for a marker travelling a route. MotionPathHelper is for development only.

**ScrollToPlugin and ScrollSmoother**
- `gsap.to(window, { duration: 1, scrollTo: { y: "#section", offsetY: 80 } })` animates scrolling to a position or element. With Lenis, prefer `lenis.scrollTo()` so the two don't fight, and skip the animation under reduced motion. ScrollSmoother is GSAP's own smooth scroll and needs a `#smooth-wrapper` / `#smooth-content` structure; this skill uses Lenis instead, so don't run both.

**Other plugins**
- ScrambleTextPlugin: scramble or decode text reveals (`scrambleText: { text: "New message", chars: "01", revealDelay: 0.5 }`). Keep the readable text available to screen readers and skip it under reduced motion.
- TextPlugin: types or replaces text content. CustomEase (already covered in core), CustomWiggle and CustomBounce: custom eases; bounce and wiggle don't fit the cinematic tier. EasePack adds named eases.
- Physics2DPlugin and PhysicsPropsPlugin: simple physics motion; rarely right for client sites.
- GSDevTools and MotionPathHelper: development only; never ship them.

## 8. Performance rules
- Animate `transform`, `opacity` and short-lived `clip-path`. Never animate `width`, `height`, `top`, `left`, `margin` or `padding` for movement. Use `filter: blur()` only on text or small elements.
- `will-change` in CSS only on elements that actually animate; do not set `force3D` everywhere.
- Use `stagger` instead of many tweens with manual delays. For long lists animate only visible items or use `ScrollTrigger.batch`. Do not create hundreds of overlapping tweens or ScrollTriggers.
- Use `gsap.quickTo()` for values updated on every pointer move.
- Batch reads before writes to avoid layout thrashing; reuse timelines instead of creating them every frame.
- Pin sparingly (`pin: true` promotes the element); `scrub: 1` is cheaper than direct scrub on slow devices. Limit pinned sections and test them on mobile.
- Pause or kill off-screen and finished animations. Call `ScrollTrigger.refresh()` only when layout really changed.
- Above the fold: never hide the LCP element (hero heading or image) with `visibility: hidden` waiting for JavaScript. Show it, or animate it in under about 0.5 s. Delaying LCP, or adding layout shift from late-loading split text, fails the speed rules.
- Load GSAP, ScrollTrigger and Lenis with `defer` or as a module, from the site itself or a pinned-version CDN; load only the plugins used. Do not block first paint.
- React or SPA: wrap setup in `useGSAP()` or `gsap.context()`, and `revert()` on cleanup. Kill triggers before the next route.

## 9. Verify before done
1. Reduced motion on (DevTools rendering emulation): content visible, no Lenis, no pin, no parallax.
2. JavaScript disabled: all text and images visible.
3. Mobile (real device or throttled emulation at 4x CPU slowdown): smooth scroll, no jank, pinned sections do not overlap the next section, no horizontal overflow, hover and cursor effects off on touch.
4. Scroll-checkpoint visual QA (0%, 25%, 50%, 75%, 100%): on scroll-driven or pinned builds, capture desktop and mobile screenshots at 0%, 25%, 50%, 75% and 100% scroll progress (after `ScrollTrigger.refresh()` settles) to confirm nothing stays stuck invisible (`autoAlpha: 0`), clips, overlaps the next section, or breaks mid-scrub.
5. Lighthouse or PageSpeed on mobile before and after: LCP under 2.5 s, INP under 200 ms, CLS under 0.1, and no score regression versus the baseline.
6. Keyboard: tab order and focus rings intact, anchor links and in-page search land correctly (Lenis `anchors: true`), nested scrollers work.
7. No layout properties animated during scroll; `markers` removed; no console errors.
8. The page still reads well with all decorative motion removed.
9. Live client sites: ledger updated per website-change-guard.

## Do not
- Put ScrollTrigger on a child tween or nest ScrollTriggered animations in a parent timeline.
- Use `scrub` with `toggleActions`, or a non-`"none"` ease on a `containerAnimation` tween.
- Leave `markers: true`, stray tweens or un-reverted contexts in production.
- Apply this on a live client site, or across a whole site, without approval and the change guard.

Related skills: motion-polish (micro-interactions, CSS-only motion), apple-design (interface philosophy, springs and gestures), taste-design and hallmark (visual direction), website-change-guard, website-seo-build-standard.

Sources (MIT): https://github.com/greensock/gsap-skills (gsap-core, gsap-timeline, gsap-scrolltrigger, gsap-performance, gsap-plugins); https://github.com/MengTo/Skills (cinematic-gsap-lenis-motion-system); Lenis: https://github.com/darkroomengineering/lenis.
