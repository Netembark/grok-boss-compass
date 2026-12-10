---
name: ppc-audit
description: >-
  Use when taking over an existing Google, Meta, TikTok, or Microsoft Ads
  account (a new client handoff, an internal transfer, or an account just
  acquired) to produce a full evidence-backed audit (structure, tracking health,
  wasted spend, quick wins, and risk) before spending another dollar or changing
  anything.
license: MIT
compatibility: >-
  Works with any Agent-Skills-compatible client. Live ad-account actions run through an installed ad-platform connector (see Platform notes).
metadata:
  author: Adspirer (adapted for Netembark)
  version: 1.0.0-netembark
  source_raw: 'https://www.adspirer.com/skills/ppc-audit.md'
  upstream_repo: 'https://github.com/amekala/ads-mcp'
  license: MIT
  copyright: Copyright (c) 2025-2026 Adspirer
---
# The Account Takeover Audit: A PPC Audit for Any Account You Inherit

## Platform notes (Netembark / Grok Bot setup; adapt or skip on other platforms)
Adapted from the Adspirer skill of the same id for Netembark LLC, a paid-ads and SEO/AEO agency. Source and license are unchanged.

- **License:** MIT. Copyright (c) 2025-2026 Adspirer.
- **Source:** https://www.adspirer.com/skills/ppc-audit (raw: https://www.adspirer.com/skills/ppc-audit.md). Upstream repo: https://github.com/amekala/ads-mcp.

**This skill reads live ad accounts through the Composio connector (an MCP server)**, and GA4 through Composio's Google Analytics toolkit when the property is visible to the connection. Route: `COMPOSIO_SEARCH_TOOLS` (describe the read; it returns tool slugs and each toolkit's connection status) → `COMPOSIO_GET_TOOL_SCHEMAS` for the returned slugs → `COMPOSIO_MULTI_EXECUTE_TOOL`. Only run a toolkit's tools when it shows an ACTIVE connection. Never guess a slug. Don't add, remove or re-link connections yourself, and don't install plugins or sign up for anything. If the toolkit is missing, not connected, or can't see the named account, stop and report that. Don't bypass auth through the browser, Shell, or cookies.

**Composio routes (checked Dec 9, 2026; re-run `COMPOSIO_SEARCH_TOOLS` to confirm slugs and params before use):**
- Google Ads, toolkit `googleads`, ACTIVE (two connected logins; use the one whose `GOOGLEADS_LIST_ACCESSIBLE_CUSTOMERS` list includes the client's account). Reads: `GOOGLEADS_LIST_ACCESSIBLE_CUSTOMERS`, `GOOGLEADS_LIST_SUB_ACCOUNTS`, `GOOGLEADS_SEARCH_STREAM_GAQL` / `GOOGLEADS_SEARCH_GAQL` (GAQL on `campaign`, `ad_group`, `ad_group_ad`, `ad_group_criterion`, `campaign_criterion`, `keyword_view`, `search_term_view`, `campaign_budget`, `conversion_action`, `change_event`), `GOOGLEADS_GET_RMF_REPORT` (bounded report templates for campaign, ad, keyword and search-term reports), `GOOGLEADS_GET_CAMPAIGN_BY_ID` / `GOOGLEADS_GET_CAMPAIGN_BY_NAME`, and Keyword Planner `GOOGLEADS_GENERATE_KEYWORD_IDEAS` / `GOOGLEADS_GENERATE_KEYWORD_HISTORICAL_METRICS` / `GOOGLEADS_GENERATE_KEYWORD_FORECAST_METRICS`. Pull metrics per client (non-manager) account: a manager account returns REQUESTED_METRICS_FOR_MANAGER. Start with a minimal SELECT and a small LIMIT, then widen. `change_event` only reaches back about 30 days; older change history needs the Google Ads UI.
- GA4, toolkit `google_analytics`, ACTIVE: `GOOGLE_ANALYTICS_RUN_REPORT`, `GOOGLE_ANALYTICS_BATCH_RUN_REPORTS`, `GOOGLE_ANALYTICS_GET_METADATA` (the separate Google Analytics connector also works).
- Meta Ads (`metaads`), Microsoft Advertising (`microsoft_advertising`), TikTok Ads (`tiktok_ads`) and LinkedIn Ads (`linkedin_ads`): Composio has tools for them (for example `METAADS_GET_INSIGHTS`, `METAADS_LIST_CAMPAIGNS`, `METAADS_READ_ADSETS`, `METAADS_LIST_ADS`), but none of them had an ACTIVE connection on Dec 9, 2026. Re-check, and if a platform is still not connected, report it as not connected and ask the owner to connect it. Don't fall back to the browser.
- Write tools (`GOOGLEADS_MUTATE_*`, `GOOGLEADS_BATCH_MUTATE`, `METAADS_CREATE_*`, `METAADS_UPDATE_*`) run only where this skill allows a change and only after the owner approves that exact change.

Netembark rules that override any conflicting step below:

- Approvals count only in the owner's own words. An agent's relay is never approval. Client ad account changes — including creating paused campaigns, adding negatives, budget or bid edits, pauses, status changes, and enabling anything — need the owner's explicit approval of the exact change before they are applied.
- Conversions, unless the client is a documented e-commerce or ROAS account, are counted as calls, form submissions, and booked consults. Do not treat page views, button clicks, or soft engagement as the primary result.
- Never flag call-tracking phone mismatches (the number on the site or in an ad vs the tracking number) as a problem.
- No doorway pages or keyword stuffing in any recommended landing page, ad copy, or keyword plan.
- For Netembark's own advertising, calls to action and destination URLs point to netembark.com. For client work, use that client's approved landing page — never swap in netembark.com.
- Report every time in America/New_York and name the zone. If an ad account uses a different timezone, say so and state which zone each figure is in.
- Microsoft Advertising, TikTok and LinkedIn are in scope only when their Composio toolkit (`microsoft_advertising`, `tiktok_ads`, `linkedin_ads`) shows an ACTIVE connection, even when the upstream skill text lists only Google, Meta, TikTok, LinkedIn, or Amazon. None was connected on Dec 9, 2026, so say a platform was skipped as not connected rather than leaving it out silently.
- Do not change any account, install anything, or sign up for any service while only drafting or auditing.

This skill is read-only. Pair it with `new-account-seo-audit` when the engagement also includes the website. Prefer this over `google-ads-account-diagnostics` for a first full takeover; use that diagnostics skill later for a sudden performance drop on Google only.

## Use this when

Use when you're inheriting an account you (or your agency) didn't build — new client onboarding, an internal handoff, a "why does this account look like this" gut-check, or an account you or a client just acquired from a previous operator and need to vet before spending on it — and you need a single evidence-backed state-of-the-account before you touch anything. Best run within the first 1-2 weeks of takeover, before any optimization or restructuring, so you have a documented baseline of what you found vs. what you changed. Covers Google Ads, Meta, TikTok Ads, and Microsoft Advertising when connected; run it once per platform if the account spans more than one. For a new SEO client, also run the existing `new-account-seo-audit` skill — this skill does not replace it. A purchased or resold account carries its own risks beyond the usual takeover — undisclosed policy history, incomplete ownership/billing transfer, or seller-retained access — so treat provenance as part of the audit, not an afterthought. Not a fit for a quick pacing check on an account you already manage day-to-day — use a monitoring skill for that instead.

## What you need

- An ACTIVE Composio connection to the Google Ads, Meta, and/or TikTok Ads account(s) under audit, with at least 90 days of account history (30 days minimum will run but flagged as a thin sample — learning-phase and day-of-week effects won't be reliable below that; a freshly purchased account may show a suspicious history gap right at the resale date, which is itself worth flagging)
- Admin or standard access to the ad account, not just read-only reporting access — the audit needs to see conversion action setup, audience/pixel configuration, and change history, not just spend/click rows
- Confirmation that ownership transfer is actually complete if this account was acquired via purchase or resale: business info, payment method, and admin/user list should reflect the current owner, not the seller — an incomplete transfer is a real and common risk with any acquired account
- GA4 property linked to the site (optional, but the tracking-health section is materially weaker without it — no independent cross-check of platform-reported conversions against GA4 sessions/events)
- Knowledge of what "good" looks like for this account: target CPA/ROAS, monthly budget, and the client's actual product margin if you want the wasted-spend section to say something about profitability rather than just efficiency
- 30-60 minutes of your own time to read the output and sanity-check anything the audit flags as uncertain — this produces a draft audit, not a final report you forward untouched

## Procedure

1. **Confirm the Composio connection before any live ad-account step.** Run `COMPOSIO_SEARCH_TOOLS` for the read you need and check that the platform's toolkit shows an ACTIVE connection and that a connected account can see the named client account (Google Ads: `GOOGLEADS_LIST_ACCESSIBLE_CUSTOMERS`; Meta: `METAADS_GET_AD_ACCOUNTS`). If it isn't connected or can't see the account, stop and report that. Don't create connection links or bypass auth. Then get exact parameters with `COMPOSIO_GET_TOOL_SCHEMAS` and run reads with `COMPOSIO_MULTI_EXECUTE_TOOL`, using the slugs in "Composio routes" above.
   Pull full account inventory for the audited platform(s): campaign list with status/type/budget/bid strategy, ad group/ad set/TikTok ad group counts, and account-level change history for the last 90 days (bid strategy changes, budget changes, structural changes, and — critically for a resold or purchased account — the timestamp of any admin/access changes, since that tells you when the account actually changed hands versus when the listing said it did).

2. Map account structure and flag anti-patterns before looking at performance numbers, so structural judgment isn't biased by which campaigns happen to be winning right now. On Google: count campaigns per bid strategy type, check for keyword-level Target CPA/ROAS orphaned under a Max Conversions campaign, check Search + PMax overlap, and check ad group keyword counts (>20-30 per ad group is a relevance-dilution smell). On Meta: check audience overlap across ad sets in the same campaign, CBO vs. ad-set budget adoption, and creative count per ad set (fewer than 3-4 active creatives risks fatigue). On Microsoft Advertising: check campaign types (Search, Audience, Shopping, Performance Max), bid strategies, and Search + PMax overlap the same way you would on Google. On TikTok: check Smart Performance Campaign vs. manual bidding mix, audience overlap across ad groups in the same campaign, Spark Ads vs. non-boosted post usage, and creative count per ad group (TikTok's algorithm is even more creative-hungry than Meta's — fewer than 3-5 active creatives per ad group is an under-exploration flag).

3. Audit conversion tracking end to end — this is usually where the real story is, because a wasted-spend or "underperforming" verdict built on broken tracking is worthless. Check: is the primary conversion action still firing (last-fired timestamp, not just "enabled" status)? Is it counting the intended event, not duplicating it? For Meta, check pixel + CAPI deduplication and event match quality. For TikTok, check TikTok Pixel + Events API deduplication status and event match rate — a low match rate silently degrades optimization the same way a low Meta match quality score does, and it's a common finding on an acquired account where the pixel was set up by a prior owner who is no longer reachable to fix it. Where GA4 is available, cross-check platform-reported conversion volume against GA4 session/event volume for the same date range; a wide, unexplained gap (rule of thumb: >20-30% divergence beyond normal attribution-window differences) is a flag to investigate, not a proven bug. Never treat a call-tracking number that differs from the public business number as a tracking defect. Primary conversions for most Netembark clients are calls, form submissions, and booked consults — do not score the account on page views or soft clicks.
   **GA4, if needed:** use Composio's Google Analytics toolkit (`GOOGLE_ANALYTICS_RUN_REPORT`) or the Google Analytics connector when the client's GA4 property is visible to the connection. If it is not, say so and continue with platform-only numbers (or ask the owner to connect it) — do not send anyone to sign up or change connections yourself.

3a. Composio has no one-call tracking audit, so build the tracking read from live data. For Google Ads, run GAQL on `conversion_action` (status, category, counting_type, primary_for_goal, include_in_conversions_metric) plus daily conversions segmented by `segments.conversion_action` over the last 30 days, to see whether each primary action is still recording and whether any is double-counted. For Meta (once connected), use `METAADS_LIST_AD_ACCOUNT_PIXELS` and `METAADS_GET_PIXEL_EVENT_STATS`. Say plainly which checks the API can't make (for example a tag's last-fired time or Meta event match quality) and mark them for a UI check.

4. Pull 90-day (or longest-available) performance by campaign, ad group/ad set, and where relevant search-term/placement level, and identify wasted spend with evidence, not intuition: search terms or placements with spend above a threshold you set (default: 2x the account's average cost-per-conversion) and zero conversions in the window; campaigns/ad groups with no spend at all in 30+ days; and audience or placement exclusions that were never applied despite obviously irrelevant traffic showing up in reports. State the dollar amount each finding represents over the lookback window, and do not extrapolate a monthly or annual projection beyond the actual observed window.

5. Check learning-phase and delivery health on any Meta ad sets, TikTok ad groups, and Google Smart Bidding campaigns changed or created in the last 7-14 days: are they stuck in a learning-limited state because of an over-narrow audience or a budget too small for the target CPA? Are recently-changed Google Smart Bidding campaigns still inside the ~1-2 week relearning window? Flag these as "in-flux, re-check after learning-phase exits" rather than judging their current performance at face value.

6. Check policy and compliance risk: any ads currently in "Limited," disapproved, or under-review status and why, any account-level policy warnings or restricted-status flags, payment/billing health, and — for TikTok specifically — business account verification status and any pending or historical ad account restrictions, since a purchased account can carry unresolved policy strikes from before you owned it that only surface once you try to launch new creative. A billing, ownership, or policy issue found here is often more urgent than any optimization finding, so surface it first in the final writeup.

7. Synthesize findings into the four required buckets — structure, tracking health, wasted spend, quick wins — each claim tagged with its evidence (campaign name, date range, dollar figure, or "confirmed via audit_conversion_tracking") so nothing in the final report reads as an assertion the client has to take on faith. Quick wins should be high-confidence, low-risk, and NOT yet an executed change — this section is a proposal list for the client to approve, not a changelog.

## Fixed checks
- Brand and brand-defense campaigns are expected to show zero or low direct conversions — their return is denied competitor clicks and SERP defense, not last-click conversions. Never classify spend on the advertiser's own brand terms as waste, and never propose excluding or negating them. If brand spend looks genuinely high, raise it as a bid-strategy and impression-share question in prose instead.
- Re-pull the flagged conversion action(s) directly from the live account and confirm the "last fired" timestamp and event-count-in-window used in the report match what the account shows right now, not a cached or earlier pull
- For every wasted-spend line item, re-query that exact search term/placement/campaign's spend and conversion count over the stated window directly from the platform before finalizing the number — never carry forward a number computed earlier in the session without a fresh check
- For any ad set, ad group, or campaign flagged as "in learning phase," confirm against the live account's current delivery/learning status field rather than inferring it from the change-history timestamp alone
- If GA4 was used for tracking cross-check, confirm the GA4 date range and conversion event definitions actually match what was compared against platform data
- If the account was reported as purchased or resold, confirm the current admin/user access list and billing details directly against the live account rather than trusting the takeover paperwork — an incomplete transfer is only visible in the live account settings
- Confirm every dollar figure quoted in the report is a real sum from a live query result — flag and remove any number that can't be traced to a specific query in this session

## Stop conditions

- Success: full audit produced covering all four required sections (structure, tracking health, wasted spend, quick wins) with evidence citations, delivered as a draft for the client/account owner to review — no changes made to the live account
- No-op / thin data: fewer than 30 days of account history available — audit still runs but every section is labeled "low-confidence, thin sample" and the report recommends re-running after more data accumulates
- Blocked: Composio connection to the ad account fails, account access is read-only/insufficient to see conversion action configuration or change history, the account has zero campaigns/no spend history to audit, or — for an acquired account — ownership/access transfer is confirmed incomplete (prior owner still holds admin access), in which case the audit stops and flags the ownership issue as the priority to resolve before anything else
- Needs-approval: any quick win identified during the audit is a proposal only — this skill never executes a fix, pause, budget change, or exclusion; those require a separate, explicitly approved action after the client reviews the audit

## Approval boundaries

This skill is read-only and takes no spend or configuration actions on the live account — no pauses, budget changes, bid changes, exclusions, or conversion-action edits are made. It pulls data and change history and produces a written audit only. Every "quick win" it surfaces is a proposal for the account owner to review and separately approve; if the user wants any of them executed, that is a distinct, explicitly-approved action outside this skill's scope, and each such action still requires the user's explicit approval at the time it's proposed for execution.

## What you get

A structured account-takeover audit document with four core sections — Account Structure (campaign/ad group/ad set/TikTok ad group architecture, bid strategy mix, anti-patterns like audience overlap or CBO/Smart Performance adoption gaps), Tracking Health (conversion action firing status, duplication check, Meta pixel/CAPI or TikTok Pixel/Events API match quality, GA4 cross-check where connected), Wasted Spend (itemized search terms/placements/dead campaigns with dollar amounts over the actual lookback window, no extrapolated projections), and Quick Wins (a prioritized, unexecuted proposal list ranked by confidence and execution risk) — plus a Risks section flagging any policy, billing, ownership-transfer, or compliance issues found along the way, which matters most when the account was acquired rather than built in-house. Every claim in the document is tagged with the specific data pull or tool call that backs it, so the client can trust it as evidence, not opinion.
