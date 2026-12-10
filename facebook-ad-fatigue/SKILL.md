---
name: facebook-ad-fatigue
description: >-
  Use when checking Meta or TikTok creatives for fatigue: watch frequency and
  CTR/CPA decay per ad, flag creatives that should be refreshed, and show the
  evidence. Read-only and alert-only; pausing or launching replacements needs
  the owner's approval.
license: MIT
compatibility: >-
  Works with any Agent-Skills-compatible client. Live ad-account actions run through an installed ad-platform connector (see Platform notes).
metadata:
  author: Adspirer (adapted for Netembark)
  version: 1.0.0-netembark
  source_raw: 'https://www.adspirer.com/skills/facebook-ad-fatigue.md'
  upstream_repo: 'https://github.com/amekala/ads-mcp'
  license: MIT
  copyright: Copyright (c) 2025-2026 Adspirer
---
# Creative Fatigue Monitor

## Platform notes (Netembark / Grok Bot setup; adapt or skip on other platforms)
Adapted from the Adspirer skill of the same id for Netembark LLC, a paid-ads and SEO/AEO agency. Source and license are unchanged.

- **License:** MIT. Copyright (c) 2025-2026 Adspirer.
- **Source:** https://www.adspirer.com/skills/facebook-ad-fatigue (raw: https://www.adspirer.com/skills/facebook-ad-fatigue.md). Upstream repo: https://github.com/amekala/ads-mcp.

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

Measure CPA against the ad set's real optimization event, which for most Netembark clients is a lead (call, form, or booked consult). Follow-up creative production can use existing `banner-design`, `marketing-image`, or `ad-copywriting` skills — this skill only flags.

## Use this when

You're running 3+ active ad sets/campaigns per platform with creatives that have been live 5+ days and want an early warning before performance decay shows up in blended account numbers. Best run 2-3x/week on always-on accounts (prospecting or retargeting) — not useful in the first 3-4 days of an ad's life (Meta learning phase) or on accounts with <1,000 impressions/day per ad, where frequency and CTR are too noisy to trust. Most valuable for DTC/lead-gen accounts running the same 3-8 creatives for weeks, where nobody is watching frequency daily and the first sign of fatigue is usually a CPA spike someone notices too late.

## What you need

Meta and/or TikTok ad account(s) connected via Composio with at least one active campaign that's been running 5+ days with stable daily spend (so frequency/CTR trends are readable, not noise). Know your platform's optimization event so CPA decay is measured against the right conversion, not a proxy. For most Netembark clients that event is a lead — a call, form, or booked consult — not a page view or soft click. Optional but useful: your own fatigue thresholds if they differ from platform norms — e.g., a retargeting account expects higher frequency ceilings than cold prospecting, so a blanket "frequency > 3" rule will false-flag it.

## Procedure

**Confirm the Composio connection before any live ad-account step.** Run `COMPOSIO_SEARCH_TOOLS` for the read you need and check that the platform's toolkit shows an ACTIVE connection and that a connected account can see the named client account (Google Ads: `GOOGLEADS_LIST_ACCESSIBLE_CUSTOMERS`; Meta: `METAADS_GET_AD_ACCOUNTS`). If it isn't connected or can't see the account, stop and report that. Don't create connection links or bypass auth. Then get exact parameters with `COMPOSIO_GET_TOOL_SCHEMAS` and run reads with `COMPOSIO_MULTI_EXECUTE_TOOL`, using the slugs in "Composio routes" above.

1. Pull the account's active ad set structure and confirm which ads are still in delivery (not paused, not learning-limited) — fatigue analysis on a paused or newly-launched ad is meaningless.
2. Confirm the Composio connection from the prerequisite above is still active before this step touches the live account.
3. For each active ad with 5+ days of delivery, pull daily-granularity frequency, CTR (link click-through for Meta, or the platform-equivalent outbound click rate for TikTok), CPA/CPL against the account's actual optimization event, and spend — going back 14 days where available, 7 minimum.
4. Segment ads by delivery volume before judging fatigue: an ad with under ~1,000 impressions/day is too thin for CTR/frequency trend to be reliable — flag it as "insufficient data" rather than forcing a verdict either way.
5. For each ad with sufficient volume, compute the trend, not a single-day snapshot: CTR and CPA compared as a trailing-3-day average against the trailing-3-day average from the prior week (or against the first 3 days of the flight if under 10 days old) — single-day dips are noise, especially around weekends or platform algorithm re-optimization events.
6. Apply the fatigue signature, not any one metric alone — the classic pattern is frequency climbing past ~3.5-4x on Meta prospecting (or ~2.5-3x on TikTok, which decays faster) WHILE CTR is down 20%+ off its trailing average WHILE CPA is up 20%+ in the same window. One metric moving alone (e.g., frequency up but CTR flat) is often just audience saturation setting in slowly, not full fatigue — note it as "watch" not "fatigued."
7. Cross-check for confounds before flagging: did the advertiser change budget or bid strategy in this window (budget jumps push frequency and CPA around independent of creative wear-out), is the ad set still in or re-entering Meta's learning phase (post-edit resets reduce reliability of the CTR/CPA read for ~3-7 days or 50 conversions), and did the audience size shrink (a narrowed custom audience will show rising frequency that's a targeting artifact, not creative fatigue)? Exclude or caveat any ad where a confound is present in the same window as the metric decay.
8. Rank flagged creatives by spend-at-risk (daily spend × days since decay onset) so the highest-dollar-impact fatigue surfaces first, not just the most statistically "fatigued."
9. Produce the fatigue report: per flagged ad, show the actual numbers (frequency trend, CTR trend, CPA trend, days live, spend/day) side by side with the platform average for that ad set, plus a one-line verdict (fatigued / watch / insufficient data) and the evidence it's based on — never a bare "this is fatigued" without the underlying trend.

## Fixed checks
- Establish each account's configured timezone **before** reporting any day-bounded number, not only when a day looks dark. If the account timezone differs from the user's, say so explicitly and state which timezone every figure is expressed in — a mismatch silently splits "yesterday" across two calendar days and manufactures both false dark days and false spikes. Never report a daily figure whose timezone basis you have not confirmed.
- Check learning status before raising any alert about volatility. A campaign or ad set created or materially edited in the last 7-14 days is likely still in the learning phase, where erratic day-to-day delivery is expected behaviour rather than a fault. Label these "in learning — re-check after it exits" and exclude them from alarm counts; do not attribute a cause to volatility that the learning phase already explains.
Every frequency, CTR, and CPA number in the report is pulled live from the platform in the same run — never carried over from a prior report or estimated. Confirm each flagged ad is still active (not already paused by the advertiser) at report time, so the alert isn't stale. Confirm the optimization event used for CPA matches the ad set's actual configured conversion event (pulled from the ad set, not assumed) — mixing up "purchase" vs "add to cart" CPA silently invalidates the whole verdict. Confirm the comparison window has no budget or bid-strategy change logged in the same period (via change history where the platform exposes it) before calling it fatigue rather than a budget-driven metric shift. Confirm delivery volume (impressions/day) meets the minimum threshold used for that ad before including it in a firm verdict, not just an "insufficient data" note.

## Stop conditions

Success: report delivered listing every active ad status (fatigued / watch / healthy / insufficient data) with evidence, and at least one fatigued or watch flag, or an explicit "no fatigue detected this cycle" if all clear. No-op: fewer than 2 active ads with 5+ days delivery and sufficient volume exist in the account — report that monitoring isn't yet viable and state when it will be (e.g., after day 5 or once daily impressions clear the threshold). Blocked: Composio connection fails, ad platform API returns errors, or account has no active campaigns — report the specific failure, do not guess at a verdict. Needs-approval: this skill is read-only and ends at the report — any resulting action (pausing a creative, launching a replacement, shifting budget) is a separate decision for the user, not taken by this skill.

## Approval boundaries

Read-only. This skill takes no spend actions, pauses no ads, and changes no budgets or bids — it only reads account data and produces a flagged report. Any follow-up action (pause a fatigued creative, launch a refresh, reallocate budget) requires a separate, explicit user approval and is outside this skill's scope.

## What you get

A ranked creative fatigue report: per active ad, a verdict (fatigued / watch / healthy / insufficient data) with the underlying evidence — frequency trend, CTR trend vs trailing average, CPA trend vs trailing average against the correct optimization event, days live, daily spend — plus any confound caveats (recent budget/bid change, learning-phase reset, audience narrowing) that affect confidence in the verdict, sorted by spend-at-risk so the costliest fatigue is at the top.
