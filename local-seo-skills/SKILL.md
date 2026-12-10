---
name: local-seo-skills
description: >-
  Use for local business SEO: Google Business Profile optimization and posts,
  Local Services Ads, service-area and multi-location SEO, citations, reviews,
  local schema, geogrid rankings, local keyword research and local reporting.
---
# Local SEO skills (MIT, garrettjsmith)

Source: `$SKILL_FILES/localseoskills/skills/`. Start with `dispatch/SKILL.md` to route, then e.g. `local-seo-audit`, `gbp-optimization`, `gbp-posts`, `gbp-suspension-recovery`, `lsa-ads`, `local-ppc-ads`, `local-search-ads`, `service-area-seo`, `multi-location-seo`, `local-citations`, `review-management`, `local-schema`, `local-keyword-research`, `local-competitor-analysis`, `geogrid-analysis`, `local-link-building`, `local-content-strategy`, `local-content-briefs`, `ai-local-search`, `bing-places`, `apple-business-connect`, `local-reporting`, `client-deliverables`.

## Guardrails
- Never use the README's `curl | bash` installer or any install script.
- The `*-tool` sub-skills (BrightLocal, Whitespark, Semrush, Ahrefs, SerpApi, DataForSEO, Local Falcon, etc.) need paid APIs; don't wire them without the owner's OK.
- `local-landing-pages`: no doorway pages or keyword stuffing; never describe a town as an office location unless it really is one.
- Leave review schema, GBP reviews and business names alone unless the owner asks. Posting to GBP or editing a listing needs approval per client rules.
- Site edits follow website-change-guard.

## Platform notes: path placeholders

- `$SKILL_FILES` is the folder that holds local clones of the upstream projects this skill wraps (named in its Source line). Netembark's bots keep them in one folder in their own environment. On another platform, clone the upstream repo named in the Source line and point `SKILL_FILES` at its parent folder. If you cannot get the upstream files, the guidance in this file still applies, but the helper scripts and long reference texts are not included in this repository.
- `<project-dir>` is any persistent folder where you keep work files, and `<skills-dir>` is the folder where these skills are installed.
