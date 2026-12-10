---
name: marketing-attribution
description: >-
  Use when platform, analytics, and backend conversion numbers disagree and
  someone needs an evidence-backed reconciliation: how much of the gap is
  windows, measurement loss, or a real tracking fault, and which source answers
  which question.
license: MIT
compatibility: >-
  Works with any Agent-Skills-compatible client. Live ad-account actions run through an installed ad-platform connector (see Platform notes).
metadata:
  author: Adspirer (adapted for Netembark)
  version: 1.0.0-netembark
  source_raw: 'https://www.adspirer.com/skills/marketing-attribution.md'
  upstream_repo: 'https://github.com/amekala/ads-mcp'
  license: MIT
  copyright: Copyright (c) 2025-2026 Adspirer
---
# The Attribution Detective

## Platform notes (Netembark / Grok Bot setup; adapt or skip on other platforms)
Adapted from the Adspirer skill of the same id for Netembark LLC, a paid-ads and SEO/AEO agency. Source and license are unchanged.

- **License:** MIT. Copyright (c) 2025-2026 Adspirer.
- **Source:** https://www.adspirer.com/skills/marketing-attribution (raw: https://www.adspirer.com/skills/marketing-attribution.md). Upstream repo: https://github.com/amekala/ads-mcp.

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

Anchor lead-gen accounts on calls, forms, and booked consults, not soft events. Never flag call-tracking phone mismatches. GA4 comparison uses Composio's `GOOGLE_ANALYTICS_RUN_REPORT` (or the Google Analytics connector) when the property is visible to the connection.

## Use this when

Meta reports forty purchases. Analytics reports twenty-eight. Finance counts twenty-five actual orders. Someone senior is asking which one is right, and the honest answer — that they are measuring different things and all three can be correct — is not going to survive the meeting without evidence behind it.

Use this skill to account for the gap properly. It works out:

- how much of the difference is explained by attribution windows rather than error;
- how much is measurement loss from consent and tracking restrictions;
- how much is genuinely broken — missing tags, lost campaign parameters, double counting;
- which source should be trusted for which decision; and
- how much of the gap remains genuinely unexplained, stated rather than smoothed over.

This is for investigating a discrepancy someone has raised, or one that has drifted wide enough to matter. It is not a routine report, and it is not a substitute for fixing tracking that is already known to be broken.

## What you need

- An ACTIVE Composio connection to the ad accounts, with enough recent history that the gap is a pattern rather than a few days of noise.
- GA4 connected, with the same conversion event mapped and channel grouping working. Where campaign parameters are missing or inconsistent, that is frequently the answer rather than an obstacle.
- A backend count to anchor against — for most Netembark clients that means call-tracking answered/qualified calls, form submissions, and booked consults (CRM or calendar), not merely checkout-started events or button clicks. For documented e-commerce clients, use completed orders. Without a backend count, the investigation can compare two sources but cannot establish which is closest to reality.
- The attribution settings actually configured on each platform. Defaults get assumed far too often, and a customized window is a complete explanation for a gap that looks alarming.
- Context that changes the expected size of the gap: consent requirements in the markets you serve, tracking restrictions on the platforms you buy, and whether purchases recur — a subscription renewal counted by the backend but not by a first-purchase event will look like over-reporting in the opposite direction.

## Procedure

**Confirm the Composio connection before any live ad-account step.** Run `COMPOSIO_SEARCH_TOOLS` for the read you need and check that the platform's toolkit shows an ACTIVE connection and that a connected account can see the named client account (Google Ads: `GOOGLEADS_LIST_ACCESSIBLE_CUSTOMERS`; Meta: `METAADS_GET_AD_ACCOUNTS`). If it isn't connected or can't see the account, stop and report that. Don't create connection links or bypass auth. Then get exact parameters with `COMPOSIO_GET_TOOL_SCHEMAS` and run reads with `COMPOSIO_MULTI_EXECUTE_TOOL`, using the slugs in "Composio routes" above.

1. **Make the three numbers actually comparable before comparing them.** Establish the date range, timezone, currency, and conversion definition each source is using, then restate all three on the same basis. A large share of alarming discrepancies dissolve at this step, because one source was counting in a different timezone or over a different window than the others. Report what had to be adjusted, since that adjustment is itself part of the answer.
2. **Account for the windows first, because they explain the most.** Read the attribution settings actually configured on each platform rather than assuming defaults, and work out how much of the gap follows directly from them. A platform crediting a conversion days after the click, against analytics crediting only the session that converted, will disagree permanently and correctly. Quantify that portion rather than describing it.
3. **Account for measurement loss next.** Estimate what is going uncounted rather than uncaused — consent refusals, tracking restrictions, cross-device journeys that break the link between click and conversion. This portion is real and largely irreducible, and naming it prevents a team from chasing a fix for something that is not broken.
4. **Then look for what is genuinely broken.** Check whether campaign parameters survive to the destination, whether the conversion event fires once rather than twice, whether server-side and browser events are being deduplicated, and whether the backend is counting things the platform never claimed — recurring orders being the usual culprit on e-commerce accounts, duplicate form or call events on lead-gen accounts. Never treat a call-tracking number that differs from the public business number as a defect. Separate these findings sharply from the previous two categories: this is the only portion anyone can actually fix.
5. **Say which source answers which question, and what remains unexplained.** Give the reconciliation as a breakdown rather than a verdict — this much is windows, this much is measurement loss, this much is broken and here is who fixes it, this much is unexplained. Then state plainly which source to use for judging campaigns, which for judging channels, and which for reporting revenue. Where a gap remains unaccounted for, say so rather than assigning it to a category to make the arithmetic close.

## Fixed checks

- Restate every source on the same timezone, currency, date range, and conversion definition before comparing, and report the adjustments made.
- Read attribution settings from each platform rather than assuming defaults.
- Confirm the analytics conversion event is genuinely the same event the platform is counting, not a similarly named one.
- Anchor against completed backend records rather than intent events such as checkout started.
- Check whether campaign parameters survive to the destination before attributing a gap to channel grouping.
- Check for double counting from browser and server events before concluding a platform over-reports.
- Account for recurring or repeat orders explicitly where the business has them.
- State the residual unexplained portion as its own number rather than distributing it to make totals reconcile.

## Stop conditions

- **Success:** the gap is broken into windows, measurement loss, genuine faults, and residual, with a stated recommendation on which source to trust for which decision.
- **No change needed:** the gap is fully explained by windows and expected measurement loss, and nothing is broken.
- **Blocked — no ground truth:** no reliable backend count exists, so the investigation cannot establish which source is closest to reality.
- **Blocked — access:** an account or property cannot be reached, or the windows are too short for the gap to be distinguishable from noise.
- **Needs a handoff:** the fault is in tags, consent configuration, campaign parameters, or server-side events, all of which need whoever owns the site.
- **Still uncertain:** a material portion remains unexplained after all four categories. Report its size and what evidence would resolve it.

## Approval boundaries

This skill is read-only. It reads ad accounts, analytics, and backend counts, and produces an explanation — it does not change attribution settings, conversion configuration, budgets, or campaigns. It cannot repair tags or containers, alter consent configuration, add or correct campaign parameters, deduplicate server-side events, or change how the backend records orders; where one of those is the fault it writes the handoff naming what to fix and who owns it. It does not adjust a reported figure to make sources agree, and it never presents a reconciliation as complete when a residual remains.

## What you get

A reconciliation rather than a verdict — the gap split into the part explained by attribution windows, the part lost to consent and tracking restrictions, the part that is genuinely broken, and the part still unexplained. That last number is stated rather than quietly distributed into the others to make the arithmetic close, which is the difference between an analysis that holds up under questioning and one that falls apart on the first follow-up. The genuinely broken portion comes with what to fix and who owns it, separated clearly from the portions nobody can fix and should stop trying to. You also get a direct answer to the question actually being asked in the room: which source to use for judging campaigns, which for judging channels, and which for reporting revenue — so three numbers that will never agree stop being treated as a problem to solve and start being used for the different jobs they are each good at.
