---
name: client-onboarding
description: >-
  Use when a newly signed paid-media client needs onboarding: inventory the
  accounts they actually have, audit tracking before any launch, surface
  blockers, propose a first campaign plan, and agree a reporting cadence.
  Complements `new-account-seo-audit` rather than replacing it.
license: MIT
compatibility: >-
  Works with any Agent-Skills-compatible client. Live ad-account actions run through an installed ad-platform connector (see Platform notes).
metadata:
  author: Adspirer (adapted for Netembark)
  version: 1.0.0-netembark
  source_raw: 'https://www.adspirer.com/skills/client-onboarding.md'
  upstream_repo: 'https://github.com/amekala/ads-mcp'
  license: MIT
  copyright: Copyright (c) 2025-2026 Adspirer
---
# Agency New Client Onboarding

## Platform notes (Netembark / Grok Bot setup; adapt or skip on other platforms)
Adapted from the Adspirer skill of the same id for Netembark LLC, a paid-ads and SEO/AEO agency. Source and license are unchanged.

- **License:** MIT. Copyright (c) 2025-2026 Adspirer.
- **Source:** https://www.adspirer.com/skills/client-onboarding (raw: https://www.adspirer.com/skills/client-onboarding.md). Upstream repo: https://github.com/amekala/ads-mcp.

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

Do not create even paused campaigns in a live client account until the owner approves the exact plan. Do not send Slack or email from this skill. If the engagement includes SEO or the website, run `new-account-seo-audit` alongside this.

## Use this when

The contract is signed, the kickoff call went well, and the client has said their accounts are "all set up and ready to go". Experience says at least one of those accounts has a dormant campaign from a previous agency, an expired card, or a policy strike nobody mentioned — and the fastest way to lose a new client is to launch on top of tracking that was already broken.

Use this skill to get from signed to live in a defensible order. It works out:

- what actually exists across the platforms in scope, including the accounts nobody mentioned;
- whether conversion tracking is genuinely working before any budget moves;
- what would block a launch — policy strikes, billing, category restrictions — while there is still time to fix it;
- a first plan sized to the stated budget and goal; and
- the reporting cadence, so the first month does not become a series of ad-hoc questions.

This is for onboarding a new client onto existing or newly created accounts. It is not an ongoing optimization routine, and it is not a substitute for a full account audit on a mature account with years of history.

## What you need

- An ACTIVE Composio connection to every platform account in scope, with the access level the work requires rather than read-only.
- The client's account identifiers, or admin access so they can be granted. Dormant and legacy accounts count — those are usually where the surprises are.
- Access to whoever owns the website or tag management, since verifying tracking almost always needs someone on the client side.
- A stated monthly budget and at least one primary conversion goal. Without a named goal the plan can only describe activity, not outcomes.
- Any category constraints known up front — regulated industries, restricted products, and special ad categories change what can be targeted and should be surfaced before a plan is built around them.
- Optional Slack access to post the onboarding status and the agreed cadence where the team will actually see it.

## Procedure

**Confirm the Composio connection before any live ad-account step.** Run `COMPOSIO_SEARCH_TOOLS` for the read you need and check that the platform's toolkit shows an ACTIVE connection and that a connected account can see the named client account (Google Ads: `GOOGLEADS_LIST_ACCESSIBLE_CUSTOMERS`; Meta: `METAADS_GET_AD_ACCOUNTS`). If it isn't connected or can't see the account, stop and report that. Don't create connection links or bypass auth. Then get exact parameters with `COMPOSIO_GET_TOOL_SCHEMAS` and run reads with `COMPOSIO_MULTI_EXECUTE_TOOL`, using the slugs in "Composio routes" above.

1. **Inventory what exists rather than what was described.** List every ad account across the platforms in scope, including dormant ones, and read each account's status, currency, timezone, and any campaigns still sitting in it. A new client rarely means an empty account — old campaigns, a lapsed payment method, or a policy strike are common and all of them affect what can launch. Record the currency and timezone now, because every number reported later depends on them.
2. **Audit conversion tracking before touching campaigns.** Check that the conversion signals each platform relies on are actually firing, deduplicated where both browser and server events exist, and attributed to the right actions. This comes before planning deliberately: launching onto broken tracking produces a month of spend nobody can defend, and the fix usually needs a client-side developer whose time has to be booked early. Report what is broken, what is merely suboptimal, and who has to fix each one. Never flag call-tracking phone mismatches. Treat calls, forms, and booked consults as the primary conversion set unless the client is a documented e-commerce account.
3. **Establish what would block a launch.** Check for policy disapprovals, account restrictions, billing validity, and any category rules that constrain targeting. Surface these while there is still time to resolve them rather than discovering them at launch. Confirm the stated budget and goal are realistic against whatever history the accounts hold, and say so plainly if they are not.
4. **Build the first plan against the findings.** Propose the initial campaign structure sized to the stated budget and goal, informed by what the audit found rather than by a standard template. Where tracking gaps mean a goal cannot be measured yet, either propose a measurable interim goal or recommend delaying that part of the launch — do not build a campaign optimizing toward a signal that is not working. Present the plan as a proposal. Do not create campaigns — even paused — in a live client account until the owner explicitly approves the exact plan. After that approval, build them paused; nothing is enabled in this step. Destination URLs for Netembark's own ads point to netembark.com; for client work, use the client's approved landing pages. Do not propose doorway pages or keyword-stuffed location pages.
5. **Agree the cadence and hand over.** Present the inventory, the tracking findings with owners, the launch blockers, and the proposed plan together, and agree the reporting rhythm and what each report will contain. Do not post the summary to Slack or email it to the client from this skill; deliver it in the conversation. Enabling any campaign is a separate, explicit approval from the owner after he has seen the plan.

## Fixed checks

- Record each account's currency and timezone before reporting any figure, and state the basis used.
- Enumerate accounts from the platforms themselves rather than from the client's description, including dormant ones.
- Verify conversion tracking against live platform status rather than inferring health from the presence of past conversions.
- Confirm billing validity and any policy or restriction flags on every account before proposing a launch date.
- Confirm every campaign built during onboarding is paused, read back from the live account.
- Separate what this skill can fix from what needs a client-side developer, and name the owner for each item.
- Where an account has spend history, state the window and basis of any figure quoted from it rather than presenting it as current performance.

## Stop conditions

- **Success:** accounts inventoried, tracking audited with owners assigned, first-campaign plan proposed (and, only after the owner's explicit approval, built paused), and a reporting cadence agreed.
- **No change needed:** the accounts are already healthy and correctly tracked, and onboarding reduces to agreeing the plan and cadence.
- **Blocked — access:** access has not been granted to one or more accounts in scope, and proceeding would produce a partial and misleading picture.
- **Blocked — tracking:** conversion tracking is broken and the goal depends on it. Report it and hold the affected launch rather than spending against a signal that does not work.
- **Blocked — account health:** a policy strike, restriction, or billing failure prevents launch until the client resolves it.
- **Needs approval:** the plan is built and paused, waiting for client sign-off before anything is enabled.
- **Needs a handoff:** tag or pixel installation, site changes, billing, policy appeals, or creative production belong to the client or another specialist.

## Approval boundaries

This skill reads account state and builds campaigns paused. It does not create, enable, or spend on campaigns until the owner approves the exact plan in his own words — every launch requires its own explicit approval after he has seen the plan. It cannot install or repair tags, pixels, or tag-manager containers, change the client's website, fix billing, appeal a policy decision, grant its own account access, or produce creative. Those are named with an owner and a reason, because the value of the onboarding audit is an honest list of what must be fixed by whom, not an implied promise that it has been handled. Do not send Slack or email from this skill.

## What you get

An honest picture of what the client actually has, drawn from the platforms rather than from the kickoff call — including the dormant accounts, the lapsed billing, and the policy strike that nobody mentioned. Conversion tracking is audited before any budget is planned, with findings split into what is broken, what is merely weak, and who has to fix each one, so client-side developer time can be booked in the first week instead of the fourth. Anything that would block a launch is surfaced while it can still be resolved. The first campaigns are built and left paused, sized to the stated budget and goal and shaped by what the audit found — and where a goal cannot yet be measured, you get that said plainly rather than a campaign quietly optimizing toward a broken signal. Finally you get the reporting cadence agreed up front, which is the difference between a first month of steady updates and a first month of ad-hoc questions.
