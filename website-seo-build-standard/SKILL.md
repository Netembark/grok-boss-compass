---
name: website-seo-build-standard
description: >-
  Use on every new client website build, redesign or landing page (alongside
  website-project-system and website-project-streamlining): the required
  10-phase audit, technical, speed, on-page, schema, AEO, local, ADA/WCAG 2.2 AA
  accessibility, cookie policy (no pop-up), tracking, validation and monitoring
  steps, plus guardrails.
---
# Website SEO build standard

Every new site, redesign and landing page follows all of these steps. Add each phase to the project's master checklist at kickoff (website-project-system), and tick items off there.

## Phase 1: Audit and backup (before touching anything)
1. Back up the full site (files and database), or work on a staging copy.
2. Crawl every URL and export a URL inventory: status code, title, meta description, H1, word count, canonical, indexability.
3. Pull baseline data from Google Search Console and GA4: indexed pages, top pages, top queries, crawl errors, Core Web Vitals.
4. Flag broken pages (404s), redirect chains, duplicate titles and descriptions, thin pages, and orphan pages (no internal links pointing to them).

## Phase 2: Technical foundation
5. Force HTTPS sitewide and choose one version (www or non-www). 301 the other version to it.
6. Fix or create robots.txt: block admin, cart and search-result pages, allow everything important, and reference the sitemap.
7. 301 redirects: only for URLs that changed, were deleted or moved. Build an old→new mapping first, point each old URL to its closest relevant page (not the homepage), and collapse any redirect chains into a single hop.
8. Fix all internal links that point to redirects or 404s so they link directly to the final URL.
9. Add a self-referencing canonical tag on every indexable page, and canonicalize duplicates such as filtered, paginated or parameter URLs.
10. Remove accidental noindex tags from pages that should rank, and add noindex to thin or utility pages (thank-you pages, tag archives, internal search results).
11. Generate an XML sitemap with only indexable, 200-status, canonical URLs. Split by type (pages, posts, products) if the site is large.
12. Create a custom 404 page with links to key sections.

## Phase 3: Speed and Core Web Vitals
13. Compress images and convert them to WebP/AVIF, sized to their display dimensions.
14. Lazy-load below-the-fold images and video, but not the main hero image.
15. Minify CSS/JS, remove unused scripts and plugins, and defer non-critical JavaScript.
16. Enable browser caching, GZIP/Brotli compression, and a CDN.
17. Set width and height on images and embeds to prevent layout shift (CLS).
18. Re-test with PageSpeed Insights on mobile. Target LCP under 2.5s, INP under 200ms, CLS under 0.1.

## Phase 4: On-page optimization (every page)
19. Title tags: unique, primary keyword near the front, about 50–60 characters, brand at the end.
20. Meta descriptions: unique, about 140–160 characters, with a benefit and a call to action.
21. One H1 per page that matches the page's intent, then a logical H2/H3 structure.
22. URL slugs: short, lowercase, hyphenated, keyword-based. Only change existing slugs if you also add the 301 from step 7.
23. Image alt text: describe the image naturally and include a keyword only where it fits. Use empty alt (alt="") for purely decorative images.
24. Internal linking: link related pages with descriptive anchor text, and make sure every important page is within 3 clicks of the homepage.
25. Add Open Graph and Twitter Card tags (title, description, image) for clean social sharing.
26. Flag thin or duplicate content for a human to rewrite or merge. Don't let the bot auto-generate filler.

## Phase 5: Schema (structured data)
27. Sitewide: Organization (or LocalBusiness with NAP, hours and geo) and WebSite.
28. BreadcrumbList on all inner pages.
29. Page-specific types: Service, Product (price, availability), Article/BlogPosting, FAQPage where real FAQs exist, and Review/AggregateRating only if the reviews are on the page.
30. Validate everything with Google's Rich Results Test and the Schema.org validator. Fix all errors.

## Phase 6: AI search visibility (AEO/GEO)
31. Create an llms.txt file at the site root summarizing the business and linking to key pages (low-effort emerging standard; Google doesn't officially use it, but it doesn't hurt).
32. In robots.txt, make sure AI crawlers you want (such as GPTBot, ClaudeBot, PerplexityBot and Google-Extended) aren't accidentally blocked.
33. Add concise, answer-first sections ("What is…", "How much does…", "How long does…") near the top of key pages.
34. Keep business name, address, phone, services and founding details identical everywhere: site, Google Business Profile, social profiles and directories.

## Phase 7: Local SEO (if they serve a local area)
35. Put NAP (name, address, phone) in the footer and on the contact page, matching Google Business Profile exactly.
36. Embed a Google Map on the contact page.
37. Create location or service-area pages only if each has genuinely unique content.

## Phase 8: Mobile, accessibility, consent and tracking
38. Check every template on mobile: tap targets, font sizes, no horizontal scrolling.
39. ADA compliance (required on every new site and landing page, the owner 2026-11-18): meet WCAG 2.2 AA before launch.
    - Text contrast at least 4.5:1 (3:1 for large text and UI controls); never rely on color alone.
    - Every form field has a visible label, errors are announced in text, and required fields are marked.
    - Full keyboard navigation with a visible focus ring, a "Skip to content" link, logical tab order, no keyboard traps; menus, tabs, sliders, galleries and pop-ups work by keyboard and close with Esc.
    - Semantic landmarks (header, nav, main, footer), one H1 and ordered headings, `lang` on `<html>`, meaningful alt text, descriptive link and button text, ARIA only where native HTML can't do it.
    - Tap targets at least 24×24 px (aim for 44), text zooms to 200% without breaking, respects `prefers-reduced-motion`, no auto-playing audio, captions on videos.
    - WCAG 2.2 additions, check each by hand:
      - 2.4.11 Focus Not Obscured: a focused link or field is never fully hidden behind a sticky header, sticky call bar, chat bubble or any banner. Tab through the page at 390px and desktop.
      - 2.5.7 Dragging Movements: anything that works by dragging (sliders, before/after images, carousels, maps) also works with simple taps or arrow buttons.
      - 2.5.8 Target Size: 24×24 px minimum, or enough spacing that a 24 px circle around each target doesn't overlap a neighbor.
      - 3.2.6 Consistent Help: phone number, contact link or chat sits in the same place on every page.
      - 3.3.7 Redundant Entry: multi-step forms and booking flows don't ask for the same information twice. Prefill it or offer "same as above".
      - 3.3.8 Accessible Authentication: any login (patient portal, client area) allows paste and password managers and has no memory or puzzle test without an alternative.
    - Dynamic content: form success and error messages, "added"/"sent" notices and filtered-result counts are announced to screen readers through a live region (`role="status"` / `aria-live="polite"`, or `role="alert"` for errors) without moving focus (SC 4.1.3).
    - Pop-ups, modals and mobile menus: focus moves into them when they open, stays inside while open, closes with Esc or a visible close button, and returns to the button that opened them. The same applies to dropdowns.
    - Reflow: content works at 320 px wide (about 400% zoom on desktop) with no sideways scrolling except for maps, data tables and diagrams (SC 1.4.10), in addition to the 200% text zoom check.
    - Icon-only buttons (call, menu, close, social icons) have an accessible name; decorative icons and SVGs get `aria-hidden="true"`. Alt text never starts with "Image of" or "Picture of".
    - Status is never shown by color alone: errors pair a red border with an icon and text, and the current menu item is marked by weight or underline as well as color.
    - Test: Lighthouse Accessibility 100 plus an axe scan with zero serious/critical issues, a keyboard-only pass, and a quick screen-reader pass (VoiceOver or NVDA). Note any items needing the client (video captions, PDF documents) in the launch report.
    - Don't install accessibility "overlay" widgets as a substitute; fix the code.
39b. Cookie consent: follow the consent law that applies to the site's visitors (a consent banner is required in many regions). Where the business has decided, with that in mind, not to show a banner, the Privacy Policy gets a plain "Cookies and tracking" section that names the tools used (for example Google Tag Manager, Google Analytics 4, Google Ads), what they collect, and how visitors can opt out through browser settings or Google's ad settings. Don't set a Consent Mode "denied" default that would block tracking without a banner. Confirm the conversion tags fire on the live site.
39c. Pre-launch legal protection checklist (Dec 21, 2026, from Ben Gusberg's "Protect yourself before you launch" checklist, required on every website build, redesign and landing page before launch):
    - Privacy Policy and Terms of Service: both pages exist, are linked in the footer on every page, and match what the site actually collects and does. Where the business follows the no-cookie-banner approach in step 39b, the Privacy Policy includes its "Cookies and tracking" section, and no cookie consent banner or pop-up is added.
    - Every form: near the submit button, say what the submitted data is used for and link to the Privacy Policy. Add a consent checkbox where consent is needed, for example for marketing emails or text messages. Form notifications still go to the business's own lead inbox as well as the client, if the business has that rule.
    - Accessibility: complete step 39, including alt text on every image, enough color contrast, labels on every form field, keyboard-only use, and a screen-reader pass.
    - Images and fonts: check every image and font for usage rights. Use the client's own photos first, then properly licensed royalty-free sources such as Pexels, and fonts with a license that allows web use. Flag anything whose rights can't be confirmed and replace it or list it for the owner.
    - Claims: check every claim on the site, including results, reviews, testimonials, words like "best", awards, and prices. Flag anything that can't be backed up, and never invent reviews or results.
    - If the site sells anything: include refund or return details and contact details, linked from the footer and the checkout or order pages.
    - Lawyer questions: list the open legal questions the client should take to a lawyer before going live, such as industry-specific disclaimers, medical or legal advertising rules, or unclear image rights. Present the legal pages as drafts for review, and don't describe them as legal advice.
    - Include the result of each item in the launch report.
40. Confirm GA4, Google Tag Manager, Search Console and conversion tracking (calls, forms, purchases) all fire correctly after the changes.

## Phase 9: Validate and submit
41. Re-crawl the full site and compare against the Phase 1 baseline. There should be zero new 404s, no redirect chains, and no missing titles or H1s.
42. Submit the new sitemap in Google Search Console and Bing Webmaster Tools.
43. Request indexing for the most important updated pages.
44. Log every change made (URL, field, old value, new value) so anything can be rolled back.

## Phase 10: Monitor
45. Check Search Console weekly for 4–6 weeks: coverage errors, rankings, CTR changes.
46. Rewrite titles and descriptions on pages with high impressions but low CTR.
47. Re-run the crawl monthly.

## Guardrails
- Never change a URL without creating its 301 at the same time.
- Never mass-redirect pages to the homepage. Google treats that as a soft 404.
- Don't overwrite human-written page content without approval. Metadata, alt text and schema are safe to automate; body copy goes to review.
- No keyword stuffing, and respect the character limits in steps 19–20.
- Work on staging first, then push to live.
- No site or landing page launches without passing step 39 (ADA / WCAG 2.2 AA), step 39b (cookie consent as described there), and step 39c (pre-launch legal protection checklist).
- Call tracking numbers that differ across a site and its listings are intentional for some clients (e.g. car dealers); don't treat them as NAP errors.

## Customize for your business

Set these before using the skill (or ask the user). Where this skill refers to "house rules", "your policy" or "the owner", use these values:
- **Brand name and spelling**, and who the work is prepared by.
- **Approval owner:** who must approve anything before it is published, sent, or changed on a live site or account.
- **CTA destination:** where calls to action point in your own marketing. Client work always uses the client's approved pages.
- **Public pricing policy:** whether prices may appear in public copy.
- **Approved claims:** credentials, awards, partner badges and benchmark figures you can prove, with their exact wording.
- **Approved tools:** which image, video and AI services may be used, and for which kinds of work.
- **Reporting time zone.**
