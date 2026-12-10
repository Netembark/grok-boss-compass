---
name: budget-pacing
description: >-
  Use when running a daily (or on-demand) spend-vs-plan check across connected
  ad accounts and raising evidence-backed alerts only when something needs a
  human. Read-only; hands off any budget change for the owner's approval.
license: MIT
compatibility: >-
  Works with any Agent-Skills-compatible client. Live ad-account actions run through an installed ad-platform connector (see Platform notes).
metadata:
  author: Adspirer (adapted for Netembark)
  version: 1.0.0-netembark
  source_raw: 'https://www.adspirer.com/skills/budget-pacing.md'
  upstream_repo: 'https://github.com/amekala/ads-mcp'
  license: MIT
  copyright: Copyright (c) 2025-2026 Adspirer
---
# The Daily Pacing Check

## Platform notes (Netembark / Grok Bot setup; adapt or skip on other platforms)
Adapted from the Adspirer skill of the same id for Netembark LLC, a paid-ads and SEO/AEO agency. Source and license are unchanged.

- **License:** MIT. Copyright (c) 2025-2026 Adspirer.
- **Source:** https://www.adspirer.com/skills/budget-pacing (raw: https://www.adspirer.com/skills/budget-pacing.md). Upstream repo: https://github.com/amekala/ads-mcp.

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

A good candidate for a morning routine. This skill never changes budgets. Off-pace accounts are handed back as proposals only.

## Use this when

Run this every morning across all connected ad accounts (Google, Meta, LinkedIn, TikTok, Amazon, Microsoft, and ChatGPT Ads when connected) to catch pacing problems before they become budget disasters — accounts burning through monthly budget too fast (will exhaust with 10+ days left), accounts pacing too slow (will underspend and miss delivery commitments), or campaigns that stopped spending entirely overnight (policy rejection, card decline, budget cap hit, audience exhaustion, disapproval). Best for accounts with defined monthly or flight budgets where a human is checking in daily or would want to know same-day if pacing breaks. Not a substitute for real-time budget alerts on accounts with hard compliance spend caps (e.g., co-op/MDF funded campaigns) — those need platform-native alerts too, since this only runs once per morning.

## What you need

- An ACTIVE Composio connection to each platform you want checked (Google Ads, Meta, LinkedIn, TikTok, Amazon Ads) — read access is sufficient, this workflow makes zero write calls.
- A stated budget reference for each account/campaign you want paced against — either (a) the platform's own campaign/daily budget fields (works out of the box, no setup), or (b) a separate monthly flight budget or IO amount if it differs from what's configured in-platform (tell the agent the number and the flight start/end dates; otherwise it defaults to the platform-configured daily/monthly budget × days elapsed).
- Netembark reports in America/New_York. Confirm each account's configured timezone and what "morning" means for this check (account timezone vs. America/New_York — platform "yesterday" spend can be split across two calendar days if they don't match).
- Tolerance thresholds if you have opinions beyond the defaults below (this workflow defaults to flagging accounts >15% ahead or >20% behind expected linear pace over a trailing 3-day window, not a single day — say so if you want tighter or looser bands, or a different lookback window).
- Optional: which accounts are "flight" campaigns with a hard end date (LinkedIn and some Meta/Amazon deals) vs. always-on monthly budgets — flight campaigns need day-of-flight pacing math, not calendar-month pacing.

## Procedure

1. Pull the full list of connected accounts across all five platforms and confirm which are active/eligible (skip anything paused, disapproved fleet-wide, or with zero live campaigns — note skipped accounts, don't silently drop them).
**Confirm the Composio connection before any live ad-account step.** Run `COMPOSIO_SEARCH_TOOLS` for the read you need and check that the platform's toolkit shows an ACTIVE connection and that a connected account can see the named client account (Google Ads: `GOOGLEADS_LIST_ACCESSIBLE_CUSTOMERS`; Meta: `METAADS_GET_AD_ACCOUNTS`). If it isn't connected or can't see the account, stop and report that. Don't create connection links or bypass auth. Then get exact parameters with `COMPOSIO_GET_TOOL_SCHEMAS` and run reads with `COMPOSIO_MULTI_EXECUTE_TOOL`, using the slugs in "Composio routes" above.
2. For each active account, pull live campaign-level spend for the current billing period to date (calendar month for standard budgets, days-into-flight for flight campaigns) plus a trailing 3-day daily spend series — the 3-day window matters because a single low-spend day is normal noise (weekend dip, one slow auction day) but three days in a row is a real signal.
3. For each account, pull the budget reference: platform-configured daily/monthly budget by default, or the user-supplied flight/IO amount if one was given in setup. Compute expected spend-to-date using linear pacing (days elapsed ÷ total days in period × total budget) — note in the output when a campaign has known non-linear delivery (e.g., accelerated delivery setting, dayparting, a mid-month budget change) since linear pacing isn't the right yardstick there and should be flagged as "pacing math not applicable" rather than forced into the model.
4. Compute the pacing ratio (actual spend-to-date ÷ expected spend-to-date) per campaign and per account rollup. Classify: on-pace (within the tolerance band), overpacing (ahead of band — will exhaust budget before period end at current burn rate; compute the projected exhaust date), underpacing (behind band), or dark (spend = $0 in the last 24-48h on a campaign that has spent every prior day this period — this is the most urgent case, it usually means disapproval, card decline, budget cap already hit, or audience/inventory exhaustion, not benign pacing).
5. For every dark or overpacing/underpacing-outside-band campaign, pull the specific root-cause signal before writing the alert: campaign/ad status and any disapproval or rejection reason, ad set/ad group delivery status, payment/billing status on the account, and — for Meta/TikTok especially — whether the campaign is still inside learning phase (< 50 optimization events in 7 days) since erratic day-to-day spend during learning is expected, not a pacing bug, and should be labeled as such rather than alarmed on.
6. Cross-check each finding against what actually changed in-platform in the last 48h if that history is available (recent budget edits, bid strategy changes, audience edits, new ad launches) — a spend drop the same day someone cut a daily budget in half is a known cause, not a mystery; say so in the alert instead of raising it as unexplained.
7. Draft one alert per account that needs a human (not per campaign, unless a single campaign is a large % of account spend) — plain language, the actual numbers pulled in step 2-3, the classification from step 4, the root cause from step 5-6 if found, and — for overpacing — the projected exhaust date and the dollar/percent gap to closing it back to on-pace. No alert is raised for accounts that are on-pace; those get a one-line "checked, on pace" rollup entry, not a full alert.
8. Hand off: overpacing and underpacing accounts route to the reallocator/reallocation workflow as candidates (this workflow does not itself propose or make budget changes); dark campaigns route to a root-cause/policy-check workflow if the cause wasn't resolvable from status fields alone; do not take any action on any account — output the findings and stop.

## Fixed checks
- Establish each account's configured timezone **before** reporting any day-bounded number, not only when a day looks dark. If the account timezone differs from the user's, say so explicitly and state which timezone every figure is expressed in — a mismatch silently splits "yesterday" across two calendar days and manufactures both false dark days and false spikes. Never report a daily figure whose timezone basis you have not confirmed.
- Check learning status before raising any alert about volatility. A campaign or ad set created or materially edited in the last 7-14 days is likely still in the learning phase, where erratic day-to-day delivery is expected behaviour rather than a fault. Label these "in learning — re-check after it exits" and exclude them from alarm counts; do not attribute a cause to volatility that the learning phase already explains.
- Spend-to-date, daily spend series, campaign/ad status, disapproval reasons, and budget fields are all pulled live from the platform via Composio at run time — never inferred, cached from a prior run, or asserted from memory.
- A "dark" classification requires confirming $0 spend via the live daily series for the account's actual timezone, not a UTC/local mismatch artifact — cross-check the account's configured timezone before concluding a day was truly zero-spend.
- Learning-phase status (Meta/TikTok) is checked live via the ad set/campaign optimization event count before any erratic-spend day is escalated as a pacing anomaly — never assumed from campaign age alone.
- Root-cause fields (disapproval reason, billing status, recent edit history) are pulled and quoted verbatim from the platform response in the alert — never paraphrased into a guessed cause when the platform gives no reason.
- Every "on-pace" claim is derived from the actual computed ratio in that run, not carried over from yesterday's alert state — an account that was flagged yesterday and shows on-pace today gets a fresh "resolved" note, not silence.

## Stop conditions

- Success: all connected accounts checked; each classified on-pace, overpacing, underpacing, or dark; alerts drafted only for accounts needing a human; on-pace accounts logged in the rollup with no alert noise.
- No-op: every connected account is on-pace within tolerance for the day — output is the rollup summary only, zero alerts, run ends cleanly.
- Blocked: one or more platform connections fail, return stale/error data, or an account's timezone/budget reference is unknown and wasn't supplied in setup — that account is reported as "could not verify pacing" with the specific reason (auth failure, API error, missing budget reference), not silently skipped or guessed at.
- Needs-approval: not applicable to this workflow's own actions (it is read-only and proposes nothing), but any account flagged overpacing or underpacing is explicitly handed off as "needs a budget-change decision" for the reallocator workflow to bring to the user for approval — this workflow never decides or requests approval for a budget change itself.

## Approval boundaries

Read-only. This workflow takes no spend actions, changes no budgets, pauses no campaigns, and edits nothing in any connected ad account — it only reads live performance and status data and produces alerts/rollup output. Any budget reallocation, pause, or other spend action it identifies as needed is explicitly hand-off-only to a separate workflow (the reallocator) that carries its own explicit user-approval requirement before touching a live account.

## What you get

A daily rollup across every connected account (one line each: on-pace / overpacing / underpacing / dark / could-not-verify) plus a full alert for each account that needs attention — containing the live spend-to-date and expected-spend numbers, the pacing ratio, the root cause if one was found in platform data (disapproval reason, billing issue, recent budget/bid edit, learning-phase noise), and for overpacing accounts a projected budget-exhaust date. Dark and off-pace accounts are flagged as hand-off candidates for the reallocation or root-cause workflows — no changes are made to any account by this workflow itself.
