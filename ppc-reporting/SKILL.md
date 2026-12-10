---
name: ppc-reporting
description: >-
  Use when producing a client-ready monthly (or contract-cadence) paid-media
  report: performance vs goals, what changed and why, wins and learnings, and
  next month's plan; clear, honest, and defensible. Read-only; recommended
  budget moves stay proposals.
license: MIT
compatibility: >-
  Works with any Agent-Skills-compatible client. Live ad-account actions run through an installed ad-platform connector (see Platform notes).
metadata:
  author: Adspirer (adapted for Netembark)
  version: 1.0.0-netembark
  source_raw: 'https://www.adspirer.com/skills/ppc-reporting.md'
  upstream_repo: 'https://github.com/amekala/ads-mcp'
  license: MIT
  copyright: Copyright (c) 2025-2026 Adspirer
---
# Client-Ready Monthly Report

## Platform notes (Netembark / Grok Bot setup; adapt or skip on other platforms)
Adapted from the Adspirer skill of the same id for Netembark LLC, a paid-ads and SEO/AEO agency. Source and license are unchanged.

- **License:** MIT. Copyright (c) 2025-2026 Adspirer.
- **Source:** https://www.adspirer.com/skills/ppc-reporting (raw: https://www.adspirer.com/skills/ppc-reporting.md). Upstream repo: https://github.com/amekala/ads-mcp.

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

Default structure is `assets/monthly-report-template.md` in this skill folder, unless the client already has a template. Do not email or Slack the finished report from this skill.

## Use this when

Use this at the start of each calendar month (or per contract-defined reporting cadence) for any client account running Google, Meta, LinkedIn, Microsoft, TikTok, and/or ChatGPT Ads with at least one full month of spend history. Best suited when there's a stated goal (CPA, ROAS, lead volume, MQLs) to report against — pure brand-awareness accounts without a target metric still work but the "vs goals" section degrades to trend-only. Do not run mid-month for a partial-period snapshot — pacing math and MoM comparisons assume a closed month; if the current month isn't finished, this produces a misleading report and should wait, or run in an explicit "in-flight" mode you flag as such in the output.

## What you need

- An ACTIVE Composio connection to every ad platform in scope (Google, Meta, LinkedIn) with the correct client account(s) selected — for agencies managing multiple clients, confirm the account/account-group before running, this is not automatic.
- The reporting month and the comparison basis: prior month (MoM) and/or same month last year (YoY) if the account has 12+ months of history — ask which the client's report format expects, don't assume.
- The stated goal(s) for the account: target CPA, target ROAS, lead volume target (calls, form submissions, and booked consults unless the client is a documented e-commerce/ROAS account), or pipeline/revenue number if known — pull it from the client's status note or the account's conversion-goal settings if one is on file, otherwise ask. Without a goal, the report can only say "here's what happened," not "here's how we did against plan."
- **GA4, if needed:** use Composio's Google Analytics toolkit (`GOOGLE_ANALYTICS_RUN_REPORT`) or the Google Analytics connector when the client's GA4 property is visible to the connection. If it is not, say so and continue with platform-only numbers (or ask the owner to connect it) — do not send anyone to sign up or change connections yourself. — GA4 property access, if the client wants site-side conversion/revenue cross-checked against platform-reported conversions (recommended for any account with GA4 already installed; skip cleanly to platform-only numbers if GA4 isn't connected).
- Any known account-level context the agent can't see in the data: budget changes approved by the client mid-month, seasonal SKUs, a site outage, a competitor event — ask the user for these before finalizing "what changed and why," since the agent should never guess at causation it can't verify.
- Sign-off: who this report goes to (client contact) and the format expected (deck, PDF, doc) — this skill produces the content/narrative; final formatting into the client's template is a separate step unless a template is supplied.
- Use this skill folder's `assets/monthly-report-template.md` as the default report structure when the user has not supplied a client template. Preserve the client's own template when one is provided.

## Procedure

1. Confirm scope: reporting month, which platforms/accounts are in this client's contract, and the comparison basis (MoM, YoY, or both). If multiple ad accounts per platform (agency multi-account), confirm which ones roll into this client's report — do not silently aggregate accounts that don't belong together.

**Confirm the Composio connection before any live ad-account step.** Run `COMPOSIO_SEARCH_TOOLS` for the read you need and check that the platform's toolkit shows an ACTIVE connection and that a connected account can see the named client account (Google Ads: `GOOGLEADS_LIST_ACCESSIBLE_CUSTOMERS`; Meta: `METAADS_GET_AD_ACCOUNTS`). If it isn't connected or can't see the account, stop and report that. Don't create connection links or bypass auth. Then get exact parameters with `COMPOSIO_GET_TOOL_SCHEMAS` and run reads with `COMPOSIO_MULTI_EXECUTE_TOOL`, using the slugs in "Composio routes" above.

2. Pull the full month's performance for every in-scope platform: spend, impressions, clicks, CTR, conversions, conversion rate, CPA/CPL, ROAS (if e-commerce), and revenue where trackable. Pull the same metric set for the comparison period(s). Use platform-native conversion counting per account (don't blend Google's and Meta's attribution windows into one number — report them side by side, labeled).

3. Pull spend pacing: budgeted spend for the month vs actual spend, per platform. Flag under-pacing (<90% of budget delivered) and over-pacing (>105%) — both are reportable events, not just overspend. For Google/Meta, note if a campaign was budget-capped or learning-limited for part of the month, since that explains under-delivery without it being "we didn't try."

4. If **Google Analytics 4** is connected: pull GA4 sessions, conversions, and revenue for the same period, segmented by channel/source-medium matching each platform's traffic. Cross-check platform-reported conversions against GA4's — a gap of more than ~15-20% either direction is worth flagging in the report as a measurement note (iOS/ATT undercounting on Meta, GCLID loss, cross-domain tracking gaps), not silently reconciled or hidden. If GA4 isn't connected, state platform-reported numbers only and note that revenue/conversion figures are platform-attributed, not independently verified — that caveat belongs in the report, not buried.

5. Compute performance vs goal for each platform and blended: if target CPA was $40 and actual blended CPA is $52, say so plainly with the % variance — don't reframe a miss as a "learning period" unless the account genuinely was in an active learning/exploration phase that period (new campaign <50 conversions on Meta, <30 days on Google Smart Bidding switch, etc. — check campaign creation/edit dates, don't assert this from vibes).

6. Identify what changed during the month by pulling the account's change history (budget edits, bid strategy changes, new campaigns launched, audiences/creative refreshed, negative keywords added, exclusions applied) for each platform. Match timing of changes to timing of performance inflections where there's a real correlation (e.g., CPA dropped 18% in the 10 days after switching to Target ROAS) — flag correlation as correlation, not proven causation, especially with n=1 changes.

7. Surface wins and learnings: 2-4 concrete wins (a specific campaign, ad, or audience that outperformed, with the number), and 1-3 honest learnings (what underperformed and was paused/fixed, or what test didn't work and why). A report with zero learnings reads as unreviewed, not as a flawless month — include at least one even in a strong month.

8. Draft next month's plan: 3-5 specific actions tied to this month's data (e.g., "shift $2,000/mo from Campaign X (CPA $61) to Campaign Y (CPA $28)," "launch retargeting audience for cart abandoners — GA4 shows 340 qualifying users/mo," "test LinkedIn Message Ads given InMail open rate of 41% this month"). Each action should reference the specific number that justifies it — no generic "continue optimizing" filler.

9. Assemble the report narrative: Executive summary (1 paragraph, plain-English verdict) → Performance vs goals (table + narrative) → What changed and why (account activity timeline) → Wins → Learnings → Next month's plan. Flag any metric pulled from a platform still in an active data-processing or attribution-modeling change window (e.g., Meta rolling out a new attribution setting) so the client doesn't compare it apples-to-apples against a prior month using different rules.

10. Before finalizing, re-verify every number in the draft against a fresh pull from the live account data (not the numbers cached from step 2-3) — catches any mid-draft platform data revision (Google and Meta both revise conversion counts retroactively for several days after month-end; pulling a report on day 1-3 of the new month risks stale numbers settling differently by day 5-7).

## Fixed checks
- Establish each account's configured timezone **before** reporting any day-bounded number, not only when a day looks dark. If the account timezone differs from the user's, say so explicitly and state which timezone every figure is expressed in — a mismatch silently splits "yesterday" across two calendar days and manufactures both false dark days and false spikes. Never report a daily figure whose timezone basis you have not confirmed.
- Brand and brand-defense campaigns are expected to show zero or low direct conversions — their return is denied competitor clicks and SERP defense, not last-click conversions. Never classify spend on the advertiser's own brand terms as waste, and never propose excluding or negating them. If brand spend looks genuinely high, raise it as a bid-strategy and impression-share question in prose instead.
- Every headline number (spend, conversions, CPA, ROAS) is re-pulled from live platform data at finalization time, not carried from an earlier draft — Google/Meta both retroactively revise conversion counts for 3-7 days post month-end.
- Spend-vs-budget pacing is checked against the account's actual budget setting for that month, not assumed from run-rate — a mid-month budget change makes naive run-rate math wrong.
- Any "learning phase" explanation for underperformance is checked against actual campaign creation/edit timestamps and conversion-volume thresholds (Meta ~50 conversions/week, Google ~30 days on a bid strategy change) — never asserted without checking the account.
- GA4 vs platform conversion counts, if GA4 is connected, are compared and any >15-20% gap is flagged explicitly rather than silently using whichever number looks better.
- "What changed" claims are matched against the platform's actual change history log for that account/date range — no inferred changes that didn't happen in the account.
- If multiple ad accounts feed one client report, confirm the account list matches the client's contracted scope before aggregating — no accidental cross-client bleed.

## Stop conditions

- Success: full report narrative assembled (exec summary, vs-goals, what-changed, wins, learnings, next-month plan) with every number freshly verified against live data, ready for the user to drop into their client template or export.
- No-op / insufficient data: fewer than ~2 weeks of spend in the reporting month for a given platform (new account, or paused most of the month) — report that platform's section as "insufficient data for a full monthly read" rather than drawing conclusions from a partial sample, and ask whether to proceed with the other platforms only.
- Blocked: no goal/target on file and the user doesn't supply one when asked — the agent can still produce a trend-and-activity report but must label it as goal-less rather than silently inventing a target to compare against; also blocked if the account list for a multi-account client is ambiguous and unconfirmed.
- Needs-approval: this skill is read-only and drafts a narrative — no spend action is taken, but if step 8's "next month's plan" recommendations imply budget shifts, those are proposals for the client conversation, not executed changes; nothing here touches live budgets or bids.

## Approval boundaries

Read-only. This skill takes no spend actions — it does not change budgets, bids, campaigns, or targeting on any platform. It pulls live performance and account-activity data via Composio (and optionally GA4) and produces a narrative report and a set of next-month recommendations. Any recommended action in "next month's plan" (budget reallocation, new campaign, audience launch) requires separate explicit user approval and a separate skill/step to execute — this skill only proposes and documents, never applies.

## What you get

A client-ready monthly report narrative covering: (1) an executive summary in plain English with an honest verdict on the month, (2) a performance-vs-goals table and writeup per platform and blended, with pacing flags, (3) a "what changed and why" timeline correlating account activity to performance shifts, (4) 2-4 concrete wins with numbers, (5) 1-3 honest learnings from what underperformed, (6) 3-5 specific, number-justified recommendations for next month, and (7) explicit measurement caveats (GA4-vs-platform gaps, learning-phase context, data-revision windows) so the client sees an honest, defensible picture rather than a polished-but-fragile one. Delivered as report content/copy — final visual formatting into a deck or PDF template is a separate step.
