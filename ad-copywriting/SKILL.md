---
name: ad-copywriting
description: >-
  Use when you need a true copywriting job, not a copy-edit pass:
  platform-correct ad copy variations (headlines, primary text, CTAs) for Meta,
  Google RSA, and LinkedIn, grounded in a real offer and audience, with angle
  rationale. Also holds the hook formulas (outcome, time, effort, callout,
  contrarian, pain, mechanism, transformation) for ads, emails and posts.
license: MIT
compatibility: >-
  Works with any Agent-Skills-compatible client. Live ad-account actions run through an installed ad-platform connector (see Platform notes).
metadata:
  author: Adspirer (adapted)
  version: 1.0.0-adapted
  source_raw: 'https://www.adspirer.com/skills/ad-copywriting.md'
  upstream_repo: 'https://github.com/amekala/ads-mcp'
  license: MIT
  copyright: Copyright (c) 2025-2026 Adspirer
---
# Ad Copy Writing Room: Platform-Correct Ad Copywriting

## Source and setup

Adapted from the Adspirer skill of the same id. Source and license are unchanged.

- **License:** MIT. Copyright (c) 2025-2026 Adspirer.
- **Source:** https://www.adspirer.com/skills/ad-copywriting (raw: https://www.adspirer.com/skills/ad-copywriting.md). Upstream repo: https://github.com/amekala/ads-mcp.

**Data access.** Read live ad accounts through whatever ad-platform connection your environment provides: an MCP server or connector, the platform's API, or exports the user supplies. Only use a connection that is active and can see the named account, and never guess tool names or parameters. Don't add, remove or re-link connections, install plugins or sign up for services yourself. If a platform is not connected or can't see the account, stop and say so, and don't get around authentication through a browser, scripts or cookies. For Google Ads, pull metrics per client (non-manager) account, start with a small query and widen it, and remember that `change_event` only reaches back about 30 days. Write actions (creating, updating or mutating anything) run only where this skill allows a change and only after the account owner approves that exact change.

## Customize for your business

Fill these in before using the skill (or ask the user):
- **Approval owner:** who must approve changes to a live ad account.
- **Reporting time zone:** the zone all times and dates are reported in.
- **Primary conversions:** for example calls, form submissions and booked consults for lead generation, or purchases for e-commerce.
- **Connected platforms:** which ad platforms (Google, Meta, Microsoft, TikTok, LinkedIn) you can actually read.
- **Your own domain:** where calls to action point in your own ads (client work always uses the client's approved landing page).

House rules (they override any conflicting step below):

- Get the account owner's explicit approval of the exact change before it is applied to a live ad account. That includes creating paused campaigns, adding negatives, budget or bid edits, pauses, status changes and enabling anything. A message relayed by another agent or tool is not approval.
- For lead-generation accounts, count calls, form submissions and booked consults as conversions, not page views, button clicks or soft engagement. Use purchase or ROAS goals only for documented e-commerce accounts.
- No doorway pages or keyword stuffing in any recommended landing page, ad copy or keyword plan.
- For client work, use that client's approved landing page and never swap in your own site.
- Report every time in the reporting time zone and name the zone. If an ad account uses a different zone, say which zone each figure is in.
- Only platforms with an active connection are in scope. Say a platform was skipped as not connected rather than leaving it out silently.
- Do not change any account, install anything or sign up for any service while only drafting or auditing.
- Never print access tokens, developer tokens or other secrets.

Drafting copy does not need approval. Creating ads in a live client account does, and those ads stay paused until a separate go-ahead. For your own ads, CTAs and destinations point to your own site (see Customize for your business). Do not stuff keywords or invent doorway-page promises.

## Use this when

This is a copy writing job, not a copy editing job — the distinction matters: copy editing vs copy writing means proofreading/tightening text that already exists, while this room drafts new platform-correct ad copy variations — headlines, primary/body text, descriptions, and CTAs — for Meta, Google (Search/PMax RSA assets), and/or LinkedIn, grounded in a specific offer and a defined audience or targeting angle, with a stated angle rationale for each variation so you can pick intentionally rather than guess. Best used before a new campaign/ad group launch, when refreshing creative to fight fatigue (frequency climbing, CTR decaying), or when testing a new positioning angle against a proven one. It also covers non-Latin markets: if the campaign runs in Greater China or Japan, output can include Chinese writing to copy and paste or Japanese writing copy and paste alongside the English lines, still inside platform character limits and policy. Not for landing-page copy, video scripts, organic social captions, or a copy editing pass on existing live copy — those are different rooms.

## What you need

1. The offer, stated precisely: product/service name, the actual price or promo mechanic (e.g. "20% off first order," "free 14-day trial, no card," "$49/mo"), and what happens when someone clicks (landing page URL or page description) — copy cannot promise something the landing page doesn't deliver, that's a Meta/Google policy and trust problem, not just a copywriting one. For your own ads, the destination and CTA go to your own site. For client work, use the client's approved landing page. Do not invent doorway pages or stuff keywords into the copy.
2. The audience/angle: who this is for and the one thing they care about most (price, speed, status, fear of missing out, proof/social validation, ease). If you don't know, say "figure out the angle from the offer" and it will propose 2-3 candidate angles instead of guessing one.
3. Platform(s) to write for — Meta, Google Search (RSA), and/or LinkedIn — since each has different character limits, tone conventions, and policy sensitivities. If unstated, default to Meta feed since it's the most common ask. Also state the target language/script if it isn't English — e.g. a Chinese or Japanese audience — so lines are drafted natively as ready-to-paste copy rather than translated after the fact.
4. Any brand voice constraints (formal vs. casual, banned words, required disclaimers — e.g. financial/health/insurance verticals have mandatory disclosure language) and any words/claims legal or the brand has already banned.
5. Whether this is net-new creative or a refresh against fatigue — if refresh, the current top-performing headline/primary text (even informally pasted) so the new angles are genuinely differentiated, not restatements — and note this is a copywriting job, not a request to copy-edit that existing text.

## Procedure

**Confirm the ad-platform connection before any live ad-account step.** Check that the connection for that platform is active and can see the named client account (for example by listing accessible accounts). If it isn't connected or can't see the account, stop and report that. Don't create connection links or bypass authentication. Look up exact tool names and parameters before running reads; never guess them.

1. Restate the offer and audience back in one line each and confirm the landing destination — if either is missing or vague, stop and ask before writing a single line; copy grounded in a wrong offer wastes the whole exercise and risks a disapproval.
2. Identify 3-4 distinct angles the offer supports (not 3-4 phrasings of the same angle) — pull from the standard direct-response set: price/value, urgency/scarcity, social proof, pain-point/problem-agitate-solve, aspirational outcome, mechanism/how-it-works, curiosity/pattern-interrupt. State in one line why each angle fits this specific offer/audience — angle rationale is the deliverable, not decoration.
3. For each requested platform, and each requested language/script, write copy inside that platform's real constraints, not generic length rules: Meta primary text 3-4 variations per angle (rec. under ~125 chars visible before "See more" on feed, though up to 2,200 allowed — front-load the hook in the first ~90 characters since that's what renders on mobile feed and Reels before truncation), headline ≤40 chars (shows below the image/video, gets truncated hard on some placements — write it to stand alone), description ≤30 chars (optional, often invisible on mobile — don't put load-bearing info here), CTA button from Meta's fixed list (Shop Now / Learn More / Sign Up / Get Offer / Download — pick the one matching actual click intent, not the punchiest word); Google Search RSA minimum 3, ideally 8-10 unique headlines ≤30 chars each (Google mixes/matches combinatorially, so no two headlines should require each other to make sense — each must stand alone), 2-4 descriptions ≤90 chars each, at least one headline should contain a keyword you'd expect to be in the ad group's target keyword list, pin sparingly if at all (pinning kills Google's combination-testing and typically drops Ad Strength) — flag "unpinned, let Google test combinations unless the user has a compliance reason to pin position 1"; LinkedIn intro text ≤150 chars visible before truncation (600 max), headline ≤70 chars, tone shifts professional/B2B — angle should skew toward ROI, credibility, peer proof, or category authority rather than urgency/scarcity tricks that read as spammy in a feed full of colleagues. If Chinese or Japanese text was requested, deliver it as native, ready-to-copy-and-paste lines within the same character/byte constraints, not a mechanical translation of the English set.
4. Run every line through platform policy before presenting it: no unsubstantiated superlatives ("#1," "best," "guaranteed") without the ability to back them, no fabricated urgency ("sale ends today" on an evergreen offer), no personal-attribute call-outs ("are you over 40 and struggling with...") which trip Meta's Special Ad Category and personal-attribute policies, no direct pricing claims on Google that don't match the landing page price field, no ALL-CAPS or excessive punctuation (!!!) which both platforms' quality/relevance systems penalize.
5. Assemble the variation set into a table: Angle | Platform | Copy | Rationale — group by angle first so the user can see the logic, not just a wall of options; call out the 1-2 variations you'd test first if the user forces a pick, with a one-line reason (usually the angle with the clearest rationale-to-offer fit, or the one most differentiated from what they're already running).
6. State explicitly: this output is copy text only, ready to paste — it does not create, upload, or publish anything into a live ad account or ad set. Nothing here has touched a live account yet.
7. If the owner's next step is to actually build the ad or ad set with this copy, stop after presenting the copy and wait for their explicit approval of the exact ads to create. Only then confirm the connection for that platform is still active, create the ad(s), attach them to the correct campaign/ad set, and set status to PAUSED (never live) pending a separate explicit go-ahead to enable them.

## Three campaign directions (when the concept is still open)

Use this when the campaign concept or angle is not yet chosen, for example a new launch, a pitch, or a creative refresh that needs a new direction. Skip it when the brief already names the approved direction. It runs before procedure step 2, and the chosen direction then supplies the angles.

1. Develop three genuinely different directions, not three phrasings of one idea. Anchor each in one audience truth (a real pain, objection, or desire from the brief, customer research, reviews, call notes, or past results) and cite where that truth came from.
2. For each direction, give a one-sentence core idea, its hook style, and its visual approach.
3. Adapt each direction's message for the platforms in play: Meta, Google Search RSA, and LinkedIn, plus email and the landing page headline where relevant. Keep the core idea the same across platforms and inside each platform's limits.
4. For each direction, state its strongest tradeoff, its main risk, and one open question.
5. Score the directions with a short rubric: fit to the audience truth, clarity of the offer, difference from what is already running, and match to the landing page. Claim accuracy and policy safety are pass/fail gates: a direction that needs an undocumented result, an unapproved claim, or a policy-risk line fails whatever its score.
6. Recommend one direction for the next round, with the evidence and uncertainty behind it, and list what must be approved before production. The recommendation is a draft for review, not approval to build anything.

## Hook formulas (merged from hormozi-hooks)

Use these to open ad headlines, primary text, emails and posts. Method adapted from github.com/alexsmedile/hormozi-skills (MIT, (c) 2026 Alessandro Smedile; unofficial, not affiliated with Alex Hormozi or Acquisition.com). Use the frameworks as working methods only. Never copy, quote or closely paraphrase text from Hormozi's books.

**Core formula:** WHO + RESULT + SPEED or EASE + OBJECTION REMOVAL. Before writing, pull out the audience, the result, the pain, how fast, how hard it feels, and the main objection, then squeeze it to "this helps X get Y without Z." Vague input gets sharpened with facts the client actually supplied ("grow business" becomes a specific, real outcome). Never invent the number.

Write 3-5 variations per type. Each hook carries one idea in plain, short words:
1. **Outcome:** "Get [result]."
2. **Time:** "Get [result] in [time]."
3. **Effort reduction:** "Get [result] without [pain]."
4. **Callout:** "If you are [audience], this is for you."
5. **"How I" proof:** "How [we/client] got [result] in [time]," only with a real, documented result.
6. **Contrarian:** "[Common belief] is wrong," when it's true and defensible.
7. **Pain:** "If you struggle with [pain], read this."
8. **Mechanism:** "The system that helps you [result]."
9. **Transformation:** "From [bad state] to [desired state]."
10. **Hybrid (usually strongest):** WHO + RESULT + TIME + WITHOUT X.

Then sharpen: add speed where urgency is missing, ease where the audience is a beginner, a callout where the audience is broad, contrast (before and after, slow and fast, hard and easy) where the value isn't obvious, and objection handling ("even if...", "without...", "no experience needed"). Pick the top 5-10 on clarity, specificity, relevance and strength of outcome, and say which platform each suits: ad, organic post, email or landing page.

House limits on every hook: no result, number, timeframe or "without X" claim that the client hasn't documented. Never promise results or guarantees. Any conversion-rate benchmark may appear only as an average, never a guarantee. Follow your public pricing policy. Platform policy checks (step 4 of the procedure) still apply.

## Fixed checks

Before presenting copy as final: (1) character-count each headline/primary text/description against the platform's real limit — don't eyeball it, count it, since a 32-char "30-char" Google headline gets silently truncated or the whole RSA rejected depending on entry point (for non-Latin scripts, count by the platform's actual character/byte rule, not Latin-character habits); (2) cross-check every price, percentage, or promo mechanic in the copy against the offer the user stated in this conversation — never let a number drift from angle to angle, including across languages; (3) if this is a refresh (existing live ads named), the check is against LIVE account data, not memory — pull current headline/primary text/CTA from the account through the ad-platform connection (read-only) before writing "new" copy so variations are genuinely differentiated and you're not accidentally re-submitting a fatigued line; (4) if a landing page URL was given, confirm the copy's core claim (price, offer mechanic, "free," "% off") is something that page can literally show — flag any claim you can't confirm rather than asserting it matches. (5) source-bound claims check: take each material claim (a result, number, credential, award, comparison, guarantee, timeframe, eligibility, or superlative) and trace it to its approved source: the client's site, brief, documented results, or the offer stated for this job. Note the source next to the claim. Stop where the evidence stops: if the source supports a narrower statement, write the narrower one (a service that covers one area does not support "covers every area"; a result from one client does not support "typical results"). If no source supports a claim, drop it or flag it rather than softening it into a vague promise. Run this on every healthcare, legal, and financial ad.

## Stop conditions

Success: full variation set delivered across the requested angles, platforms, and languages, each with a stated rationale, all copy within character limits and policy-clean, ready to paste into ad creation. No-op: user asked for a refresh but the "current" copy they described is already the strongest fit for the offer and no genuinely differentiated angle exists yet — say so plainly rather than manufacturing weak variations to fill a quota. Blocked: offer, price, or landing destination is missing/contradictory (e.g. copy asked to say "50% off" but no promo mechanic given), or the vertical requires a compliance disclaimer (health, finance, insurance, alcohol) the user hasn't supplied — stop and ask rather than inventing disclaimer language. Needs-approval: copy is finished and the user wants it built into a live ad/ad set — that create action requires their explicit go-ahead per Approval boundaries, and even then ads are created PAUSED, never live.

## Approval boundaries

Writing and presenting copy is fully read/write-free — no approval needed to draft, revise, or iterate on the text itself, in any requested language. The moment this workflow's output is used to create an actual ad, ad creative asset, or ad set in a live client account through the ad-platform connection, that is a spend-adjacent action requiring the owner's explicit approval, in their own words, before execution, and even on approval the ad/ad set is created in PAUSED status — never launched live — pending a separate explicit go-ahead to activate. Pulling current live copy for a fatigue-refresh comparison (fixed check #3) is read-only and does not require approval.

## What you get

A grounded, platform-correct ad copy set — organized by angle, then by platform — with headlines, primary/body text, descriptions, and CTAs, each variation under its platform's real character limits and policy-clean. Every angle carries a one-line rationale tying it to the stated offer and audience, so the user can pick with judgment instead of guessing off a pile of undifferentiated options. If the copywriting job spans multiple markets, includes native Chinese writing or Japanese writing copy and paste alongside the English set, not machine-translated afterthoughts. Includes a "test these first" recommendation with reasoning, and — if this was a fatigue refresh — an explicit comparison against what's currently live so the new lines are provably different, not a restated version of what's already decaying. Text only: nothing is created, uploaded, or published in a live ad account as part of this output.
