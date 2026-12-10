---
name: meta-ads-campaign
description: >-
  Use when building a new Facebook/Instagram (Meta) campaign structure for a
  client or Netembark: prospecting, retargeting and conversion tiers with video
  or image creatives, existing custom/lookalike audiences and exclusions,
  pixel/CAPI verified first, built paused and launched only on the owner's explicit
  go; includes the video-ad method (hooks, one-change tests, placement specs).
  Runs through the Composio connector (MCP server).
license: MIT
compatibility: >-
  Works with any Agent-Skills-compatible client. Live ad-account actions run through an installed ad-platform connector (see Platform notes).
metadata:
  author: Adspirer (adapted for Netembark)
  version: 1.0.0-netembark
  source_raw: 'https://www.adspirer.com/skills/meta-ads-campaign.md'
  upstream_repo: 'https://github.com/amekala/ads-mcp'
  license: MIT
  copyright: Copyright (c) 2025-2026 Adspirer
---
# Meta Full-Funnel Launcher

## Platform notes (Netembark / Grok Bot setup; adapt or skip on other platforms)
Adapted from the Adspirer skill of the same id for Netembark LLC, a paid-ads and SEO/AEO agency. Source and license are unchanged.

- **License:** MIT. Copyright (c) 2025-2026 Adspirer.
- **Source:** https://www.adspirer.com/skills/meta-ads-campaign (raw: https://www.adspirer.com/skills/meta-ads-campaign.md). Upstream repo: https://github.com/amekala/ads-mcp.

**This skill depends on the Composio connector (an MCP server) with an ACTIVE Meta Ads toolkit (`metaads`).** On Dec 9, 2026 Meta Ads was NOT connected in Composio, so until the owner connects it this skill stops after planning (structure, audiences, budgets, copy) and says why. Route: `COMPOSIO_SEARCH_TOOLS` → `COMPOSIO_GET_TOOL_SCHEMAS` → `COMPOSIO_MULTI_EXECUTE_TOOL`. Run the toolkit's tools only with an ACTIVE connection that can see the named client's ad account (`METAADS_GET_AD_ACCOUNTS`). Never guess a slug. Don't add or re-link connections yourself, sign up, install plugins, or bypass auth through the browser, Shell, or cookies.

Composio Meta tools (found Dec 9, 2026 with `COMPOSIO_SEARCH_TOOLS`; re-run it to confirm slugs and parameters before use):
- Account state (read): `METAADS_GET_AD_ACCOUNTS`, `METAADS_LIST_CAMPAIGNS`, `METAADS_READ_ADSETS`, `METAADS_LIST_ADS`, `METAADS_GET_OBJECT`, `METAADS_GET_PAGE_ACCOUNTS`, `METAADS_LIST_AD_ACCOUNT_PIXELS`, `METAADS_GET_PIXEL_EVENT_STATS`, `METAADS_GET_INSIGHTS`. For lead forms or the linked Instagram account, search with `COMPOSIO_SEARCH_TOOLS`; if no tool exists, ask the owner for the IDs.
- Audiences: `METAADS_LIST_CUSTOM_AUDIENCES` and `METAADS_LIST_TARGETING_SEARCH` (read). `METAADS_CREATE_CUSTOM_AUDIENCE` exists but is a write: if a needed tier audience doesn't exist, list exactly which audiences must be built (source, window, exclusions) for the owner to approve, and create one only after he approves that exact audience.
- Creatives (read): `METAADS_LIST_AD_CREATIVES`, `METAADS_GET_AD_CREATIVE`, `METAADS_GET_AD_PREVIEW`.
- Build and launch (writes, only after the owner approves the exact build): `METAADS_CREATE_CAMPAIGN`, `METAADS_CREATE_AD_SET`, `METAADS_CREATE_AD`, `METAADS_UPDATE_CAMPAIGN`, `METAADS_UPDATE_AD_SET_TARGETING`. Create everything PAUSED.
- Competitor creative ideas: Composio has no equivalent of the old competitor research tool. Use the competitor-ad-library skill (public Meta Ad Library) and the competitor's real domain, never a guessed one.

Netembark rules that override any conflicting step below:

- Approvals count only in the owner's own words. An agent's relay is never approval. Client ad account changes, including creating paused campaigns, ad sets, ads or audiences, budget or bid edits, and enabling anything, need the owner's explicit approval of the exact change before they're applied. Show the plan before building and the pre-launch summary before unpausing.
- Most Netembark clients are lead-gen: the conversion is a call, form submission, or booked consult. For them, adapt the funnel: BOFU is "visited contact/booking page or opened the lead form but didn't submit" (1-14 days) and lead-form or Lead-event converters are excluded, instead of cart-abandon and Purchase. Use cart/purchase tiers only for documented e-commerce clients.
- Video creatives: client videos are made in Canva by default (Canva connector); HeyGen is only for Netembark's own videos; never use Muapi. Social and ad videos must be fast-paced with quick cuts. Supply 9:16 for Stories/Reels and 4:5 or 1:1 for Feed, keeping text and CTA out of the top 14% and bottom 20% of 9:16.
- For Netembark's own ads, the CTA and destination point to netembark.com (not /contact-us/). For clients, use the client's approved landing page.
- Never flag call-tracking phone mismatches. No doorway pages or keyword stuffing in copy or landing pages.
- Report every time in America/New_York and name the zone; state the ad account's timezone if different.
- Never print access tokens or secrets.

## Use this when

Use when you have a written creative brief AND finished (or near-finished) assets — at minimum 3-5 prospecting statics/videos in the right aspect ratios — for a Meta campaign that needs a full-funnel structure: cold prospecting to warm retargeting to conversion/remarketing, built correctly the first time. Best fit for launches with a real budget commitment ($50/day+) where getting CBO/ABO, audience overlap, exclusions, and pixel/CAPI wiring wrong on day one burns learning-phase spend and poisons the algorithm's early signal. Not the right tool for a single ad-set boost, a UGC/video-only campaign with no funnel logic, or an account with no pixel/Conversions API and no intent to fix that first — this skill hard-stops on broken tracking rather than launching blind. If assets aren't ready yet and only need resizing/cropping to spec, the optional Canva leg covers that; if assets don't exist at all, run a creative-production skill first.

## What you need

- A written brief: objective (leads, purchases, app installs, etc.), target CPA/ROAS or budget ceiling, geo, funnel stages wanted (typically TOFU prospecting + MOFU retargeting + BOFU conversion/cart-abandon), and any brand/legal exclusions (competitor terms, restricted content categories).
- Finished or near-finished creative assets per funnel stage — minimum 3 prospecting variants (mix of static + video/motion strongly recommended for Advantage+ delivery), 2-3 retargeting variants, 1-2 BOFU/urgency variants. If assets exist only in one aspect ratio, the Canva leg will resize to Feed (1:1/4:5), Story/Reel (9:16), and if used, right-column (1.91:1) — say which placements you're actually running so we don't resize for waste.
- Approved budget and duration (daily or lifetime, CBO vs ABO decision, start/end date).
- Meta Pixel + Conversions API already installed and firing on the destination site/app, OR explicit sign-off to pause and fix tracking first — this skill will not launch on unverified tracking.
- **Confirm the Composio connection** (see Netembark setup) before any live ad-account step.
- **Canva (optional):** use the installed Canva connector only if assets need resizing/cropping to placement specs; skip cleanly if assets are already delivered in all required ratios.
- **Optional — GA4:** use Composio's `GOOGLE_ANALYTICS_RUN_REPORT` (or the Google Analytics connector) only if the client's property is visible to the connection; never sign up or install anything if you want post-launch conversion cross-checks against GA4 as a secondary signal to Meta's own attribution; the launch and its checks run fully without it.

## Procedure

1. Pull the live ad account state via Composio before building anything: existing campaign/ad-set naming conventions, current pixel status, existing custom/lookalike audiences, active campaigns in the same objective (to check for audience overlap and budget cannibalization), and account spend history (to judge if this is a cold account needing a conservative CBO ramp or an established one that can absorb a bigger day-one budget).
**Confirm the Composio connection** (see Netembark setup) before any live ad-account step.
2. Verify pixel and Conversions API health for real, not by trusting the brief: confirm the pixel ID matches the destination domain, confirm event match quality (EMQ) score, confirm the primary conversion event (Purchase/Lead/CompleteRegistration) has fired at least once in the trailing 7 days, and confirm CAPI deduplication (event_id) is configured if both browser and server events are sending. If EMQ is below ~6.0 or the conversion event hasn't fired recently, stop and report — do not build a campaign structure on top of unverified tracking, since Meta's optimization will silently fail or misattribute for weeks before it's visible in reporting.
3. If assets need resizing, produce the placement-specific crops now: 1:1 and 4:5 for Feed/Explore, 9:16 for Stories/Reels, keeping safe zones clear of text/logo for the 9:16 crop (top 14% and bottom 20% get covered by UI on Reels — don't let CTA text land there).
4. Build the funnel structure paused, matching it to what the account can actually support:
   - **TOFU Prospecting**: 1 campaign, Advantage+ audience or broad targeting (avoid stacking 5+ interest layers — Meta's ML outperforms manual stacking at this budget tier in 2026), CBO by default unless the brief specifies ABO for creative testing isolation. 3-5 ad sets max at launch to avoid budget fragmentation below the ~1 conversion/day/ad-set threshold needed to exit learning phase.
   - **MOFU Retargeting**: separate campaign, custom audiences built from 180-day website visitors / video viewers (75%+) / engaged-with-page, EXCLUDING anyone in the BOFU purchase-event audience from the last 30-90 days (window depends on typical purchase cycle from the brief) to stop showing conversion ads to people who already converted.
   - **BOFU Conversion/Cart-Abandon**: tightest audience (cart-abandon 1-14 day, checkout-initiated-no-purchase), urgency/offer creative, smallest budget allocation of the three (typically 10-15% of total).
   - Apply audience exclusions between all three tiers explicitly — do not rely on Meta's "Advantage+ audience" auto-dedup alone, since overlap between prospecting and retargeting inflates frequency and CPMs on the same users within days.
   - Set frequency caps or budget pacing conservative enough that BOFU/retargeting audiences (usually small, <50k) don't get burned out in the first week — flag if the retargeting pool size makes the requested budget mathematically unspendable without frequency spiking past 4-5/week.
5. Name every campaign/ad set/ad using the account's existing naming convention pulled in step 1 (fallback: `[Funnel]_[Objective]_[Audience]_[Date]` if none exists) so this launch doesn't create an orphaned naming pattern the account team has to untangle later.
6. Set all campaigns, ad sets, and ads to PAUSED at creation — nothing goes live during build regardless of urgency in the brief.
**Confirm the Composio connection** (see Netembark setup) before any live ad-account step.
7. Assemble a pre-launch summary against the approved plan: total daily/lifetime budget across all three tiers vs. approved budget, funnel allocation split, audience sizes and overlap %, creative count per ad set, pixel/EMQ status, and any deviations from the brief (e.g., "reduced ad sets from 6 to 4 to avoid learning-phase fragmentation — flag if you want the original count"). Surface this to the user and do not proceed past this point without it.
8. On explicit user go-ahead only, unpause the campaigns in launch order (TOFU first, MOFU and BOFU can go live simultaneously since they depend on pixel-driven audiences already populated from historical data, not from this campaign's own traffic).
**Confirm the Composio connection** (see Netembark setup) before any live ad-account step.
9. Immediately post-launch, re-pull the ad account via Composio to confirm each campaign/ad set actually shows ACTIVE delivery status (not just "not rejected") and that at least one ad per ad set passed policy review — Meta's ad review can silently reject individual ads while the ad set itself shows active, which reads as "launched" but delivers zero impressions.
10. If **Google Analytics 4** is connected, cross-check that GA4 is recording sessions/conversions from the new campaign UTMs within the first 24-48 hours as a secondary signal against Meta's own pixel data; if not connected, skip this check and rely on Meta reporting alone — note this in the final report.

## Fixed checks
- Brand and brand-defense campaigns are expected to show zero or low direct conversions — their return is denied competitor clicks and SERP defense, not last-click conversions. Never classify spend on the advertiser's own brand terms as waste, and never propose excluding or negating them. If brand spend looks genuinely high, raise it as a bid-strategy and impression-share question in prose instead.
- Live pixel/CAPI status pulled from the account (EMQ score, last-fired timestamp for the primary event, dedup config) — never inferred from the brief's claim that "tracking is set up."
- Live audience size for every custom/lookalike audience used, pulled at build time, not assumed from a prior brief or memory — audiences shrink/expire (custom audiences can silently drop below the ~1,000-user activation minimum).
- Live overlap check between TOFU and MOFU/BOFU audiences (Meta's Audience Overlap tool or equivalent via API) before launch, not assumed from exclusion logic alone.
- Live budget math: sum of ad-set budgets actually equals the approved total; CBO minimum daily budget floor (varies by ad-set count, roughly $5-10/day/ad-set minimum) isn't silently violated by the split.
- Post-launch, live campaign/ad-set/ad status pulled from the account to confirm ACTIVE + at least one approved ad per ad set — not just "created without error."
- If GA4 connected: live session/conversion counts from GA4 for the new campaign's UTM parameters, compared against Meta's reported numbers for gross sanity (not exact match — attribution windows differ).


## Video-ad method (hooks, one-change tests, placement specs)
Method adapted from iart-ai/ad-video-skills `ad-creative-video` (MIT, (c) 2026 iart.ai), rewritten for our setup. Don't use its Remotion code. Render with Canva for clients, HeyGen/HyperFrames only for Netembark's own ads. Never Muapi.

**Ad shape (15–30 s, fast-paced, hard cuts):**
1. Hook, 0–3 s. Stop the scroll. The main idea has to land before about 2 s.
2. Problem, about 3–8 s. Name the pain so the viewer feels it.
3. Answer, about 8–18 s. Show the product or service doing one clear benefit.
4. Proof, about 18–25 s. Give one concrete number, demo or result. Only use real, sourced results. For Netembark, 12–16% is an average, never a guarantee.
5. CTA, last 3 s, on screen at least 2 s. Give one action. For Netembark, it points to netembark.com.

**Hook types (the field you test most):**
- Problem-first: "I didn't notice what X was costing me until…" Use it when the pain is felt but not named.
- Pattern interrupt: "This will sound backwards, but…" Use it in a crowded feed or a generic category.
- Curiosity gap: "The one thing nobody checks in…" Use it for skeptical, informed buyers.
- Immediate benefit: "Get X in 7 days." Use it when the result is clear and measurable. Only make claims we can back.
- Direct callout: "If you run a [business type], stop doing X." Use it for a sharp audience segment.

Write 5–10 hooks for one identical body.

**Message match:** the CTA pays off the exact promise the hook made. For example, a "stop losing calls" hook ends on "Get every call answered", not on a generic "Learn more". Fill in a small table for each variant before building: hook, hook type, one benefit, proof, and matching CTA.

**Change one thing per ad version:** within a test, keep layout, motion, colors, music, timing and length the same, and swap only the field under test. Test in this order, one wave at a time:
1. Hook (5–8 versions).
2. Offer or benefit, using the winning hook.
3. CTA.
4. Format or placement.

Let each version get a real sample before calling a winner: several hundred impressions each, and about a week to smooth out daily swings. A common budget split is about 60% to proven winners, 30% to variations of winners and 10% to new concepts. That's a guide only. Never change a client's budget or ads without the owner's explicit approval.

**Placement specs:** design the hook, product and CTA inside the center 1:1 square so one design re-centers to every ratio. Never letterbox into a vertical feed.

| Placement | Ratio / size | Keep text and CTA out of | Length sweet spot |
|---|---|---|---|
| FB/IG Reels and Stories | 9:16, 1080×1920 | top ~14% (~270 px), bottom ~20–35% (~384–672 px), sides ~6% (~65 px) | 8–15 s (Reels max 90 s, Stories max 2 min) |
| Meta Feed | 4:5, 1080×1350 (preferred) or 1:1, 1080×1080 | 4:5: top ~5%, bottom ~10%, sides ~5%. 1:1: keep inside the center 90% | 6–15 s |
| TikTok In-Feed (if used) | 9:16, 1080×1920 | top ~130 px, bottom ~484 px, right ~140 px | 15–30 s |
| YouTube in-stream (if used) | 16:9, 1920×1080 | keep inside the center 90% | 15–30 s, skippable after 5 s |

Format: MP4/MOV, H.264. Recheck the specs against current Meta Ads Manager docs before a big spend, because placements shift.

**Checks for each version before upload:**
- The hook lands before 2 s and is no more than about 60 characters on 9:16.
- The CTA matches the hook's promise.
- Nothing important sits in a keep-out band.
- The length fits the placement.
- Every ratio the ad sets need has been exported.
- Exactly one field differs from the other versions in the wave.
- Look at a contact sheet of frames (hook, middle, CTA) before upload. After launch, check the live ad's proportions.

## Stop conditions

- Success: Full funnel structure built, verified against live account data, approved by user, launched, and post-launch check confirms ACTIVE delivery with at least one approved ad per ad set.
- No-op: User brief and current live account state already match (e.g., an identical paused structure already exists) — report this instead of duplicating campaigns.
- Blocked — tracking: Pixel not installed, primary conversion event hasn't fired in 7+ days, or EMQ score is too low to trust optimization. Stop before building; report exactly what's broken and what fixing it requires.
- Blocked — audience: A required custom/retargeting audience is below Meta's minimum size to activate, or overlap between funnel tiers is high enough (>30-40%) that the requested budget split can't function as designed. Report the numbers and ask how to proceed (widen audience, merge tiers, adjust budget).
- Blocked — assets: Fewer creative variants than the funnel structure needs (e.g., only 1 asset for 4 planned prospecting ad sets), or aspect ratios missing for placements requested and Canva isn't connected to fix it.
- Needs-approval: Pre-launch summary assembled and presented; campaigns remain PAUSED until the user gives explicit go-ahead. This is the default resting state after build — never auto-launch.
- Blocked — policy: Post-launch check finds one or more ads rejected by Meta policy review even though the ad set shows active; report which ads and the stated rejection reason, do not attempt to silently edit and resubmit without user input on creative changes.

## Approval boundaries

Every spend-committing action requires the user's explicit go-ahead before it happens: campaigns, ad sets, and ads are built and remain in PAUSED status through the entire structure-build and verification phase (steps 1-7). Step 8's unpause/launch action only executes after the user has reviewed the pre-launch summary (budget totals, funnel split, audience overlap, deviations from brief) and given explicit confirmation — no ambiguous "sounds good" from earlier in the conversation counts as launch approval for a structure that was subsequently modified. If the user later asks for mid-flight budget changes, audience edits, or pausing/resuming as a follow-up, that also requires explicit approval per change — this skill does not grant standing authority to modify the campaign after initial launch.

## What you get

A complete Meta full-funnel campaign structure (TOFU prospecting, MOFU retargeting, BOFU conversion/cart-abandon) built in the live ad account with correct audience exclusions between tiers, budget allocated per the approved plan, naming aligned to the account's existing convention, and creative assets in the right placements/aspect ratios (resized via Canva if needed). A pre-launch summary comparing the built structure against the approved brief (budget, audience sizes/overlap, deviations) for sign-off. On explicit go-ahead, the campaigns launch and a post-launch verification confirms real ACTIVE delivery status and ad-level policy approval — not just successful creation. If GA4 is connected, an early cross-check of campaign UTM sessions/conversions against Meta's own reporting. If tracking, audience size, or asset coverage is broken, a clear stop with the specific live-data reason instead of a launch built on bad assumptions.
