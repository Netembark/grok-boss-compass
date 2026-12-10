---
name: google-ads-playbooks
description: >-
  Use when asked to audit, score, mine, fix or report on a Google Ads account on
  demand or on a schedule (weekly audit, wasted spend, search terms, negatives,
  Quality Score, RSA copy, conversion tracking, bid strategy, Performance Max
  assets); read-only unless the owner approves a change.
---
# Google Ads playbooks (12 tasks)

Twelve repeatable tasks for Google Ads accounts. Pick the section that matches the request. Deeper method lives in these skills; read them when the task goes further than the section below: `google-ads-account-diagnostics` (GAQL workflows and queries), `ppc-audit` (full account takeover audit), `negative-keyword-list` (match types and applying approved negatives), `ppc-reporting` (client-ready monthly report), `budget-pacing` (spend vs plan), `marketingskills-conversion-tracking` (setup and test conversions), `ad-copywriting` and `marketingskills-ad-creative` (ad copy), `competitor-ad-library` (rival ads).

## Shared rules (apply to every task)
- **Read-only by default.** Any change (budgets, bids, keywords, negatives, pausing or enabling, new campaigns, audiences) is written up as a numbered proposal and applied only after the account owner explicitly approves that exact list. An agent's relay is not approval.
- **Never invent numbers.** Every figure comes from the platform or call tracking. If data is missing, thin or blocked, say so and say what is needed.
- **What counts as a lead.** Service businesses: calls + form submissions (+ store visits where tracked). E-commerce: purchases only. Judge CPA against that definition, not against every conversion action in the account.
- **Check tracking before judging CPA.** Confirm the conversion tag is on the live page (GTM container or tag ID in the production HTML) and that an event actually fired (Tag Assistant, GTM preview, or a test conversion). If not proven, report CPA as unreliable.
- **Call tracking.** If Marchex, CallRail or similar is in use, platform CPL can be wrong. Include call-tracking leads next to platform conversions and show both.
- **Negatives.** Skip brand terms, competitor-doctor or competitor-business names, and town or city names unless told otherwise. Prefer phrase match. Show the full list for approval before anything is added.
- **New campaigns** are built paused or as drafts and never enabled without approval.
- **Report options.** Some clients' reports must leave out spend, CPC, cost, CPA and budget. The requester can say so; honor it in every table, chart and sentence.
- **Access.** Google Ads API (GAQL) first; another approved connector's Google Ads actions when the API connection fails, expires or is rate limited. Use only actions that are actually available. Never print tokens or secrets. Competitor research uses the Google Ads Transparency Center.
- **Call conversions.** The v26 API cannot create AD_CALL conversions, and GAQL does not return Google's newer "AI-qualified call leads" calls-from-ads actions. Before saying a call conversion is missing, check Goals > Conversions in the UI.
- **Dates and time.** Default windows exclude today. State the date range and the account time zone in every output.
- **Output style.** Plain English for a non-technical owner. Lead with findings and recommended actions, then the evidence. No filler, no hype, no jargon without a one-line explanation.

## 1. Weekly Account Auditor
- **Purpose:** One weekly health check that says what changed and what needs attention.
- **Pull:** Campaign level, last 7 days vs prior 7 days: cost, clicks, impressions, CTR, average CPC, conversions (lead actions only), cost per lead, search impression share, budget-lost and rank-lost share. Plus ad disapprovals, campaigns with status limited, recommendations count, and conversion-action status.
- **Steps:**
  1. Flag any campaign with spend or leads up or down more than 30% week over week and cost per lead up more than 40%.
  2. Flag zero leads with spend above 2x target CPA (or above 2x the account's average CPA if no target is set).
  3. List disapproved or limited ads, and budget-limited campaigns that beat the account average CPA.
  4. Run Conversion Tracking Check (section 10) in short form.
  5. Add the top 3 wasted search terms from section 2.
- **Output:** "Needs attention" list (max 5 items, each with the recommended action), then a one-table scorecard, then evidence. If nothing needs attention, say so in one line.

## 2. Wasted Spend Finder
- **Purpose:** Find money spent with no leads and say how to stop it.
- **Pull:** Last 30 days (90 if volume is low). Search terms (`search_term_view`): query, match type, campaign, ad group, cost, clicks, conversions. Keywords: cost, conversions. Also geo, device and hour-of-day cost vs leads, and display or partner network spend on Search campaigns.
- **Steps:**
  1. Search terms with zero leads and cost above 2x target CPA (or above $50 if no target and fewer than 5 leads in the account).
  2. Keywords with cost above 2x target CPA and zero leads.
  3. Segments (location, device, hour, network) with at least 100 clicks and CPA above 1.5x account average.
  4. Group waste into themes (job seekers, DIY, free, other service, wrong location, insurance programs) so a negative list is obvious.
  5. Total the waste in dollars and as a share of spend. Never count terms still inside a lead cycle: mark terms under 30 days old as "watch".
- **Output:** Total wasted dollars and percent first, then the top 10 items with cost, clicks and the recommended action (negative, pause keyword, bid adjustment). Hand themes to section 5.

## 3. Account Scorecard
- **Purpose:** A one-page grade for the account that a new or returning client can read in two minutes.
- **Pull:** Last 30 days vs prior 30. Spend, leads, CPA, conversion rate, CTR, impression share, Quality Score average (impression-weighted), share of spend on exact/phrase vs broad, number of active ads per ad group, negative list coverage, conversion tracking status.
- **Steps:** Score six areas 0-5 with the rule shown beside each score.
  1. Tracking (5 = proven live and firing; 0 = broken or unverified).
  2. Search term quality (share of spend on terms with leads or clear intent; 5 = above 80%).
  3. Structure (single theme ad groups, 2+ RSAs each).
  4. Quality Score (5 = weighted average 7 or higher; under 5 scores 1).
  5. Budget and bidding fit (limited campaigns, strategy matches conversion volume).
  6. Cost trend (CPA vs prior 30 days and vs target).
- **Output:** Overall grade with the six scores, three biggest problems, three quick wins. Mark any area as "not scored" when data is missing; never guess a score.

## 4. Search Term Miner
- **Purpose:** Read the search terms report for intent: what converts, what is junk, what is new.
- **Pull:** Last 30 days of `search_term_view` rows: term, status (added, excluded, none), match type, impressions, clicks, cost, conversions, conversion value. Compare with the previous 30 days for new terms.
- **Steps:**
  1. Sort by cost and by leads. Mark converting terms, near misses (3+ clicks, no lead), and zero-lead high cost.
  2. Tag every term with an intent: ready to buy, comparing, research, wrong service, wrong place, job or DIY, brand, competitor.
  3. Rank intent groups by leads per dollar.
  4. Flag terms that triggered an ad group they do not belong to (wrong ad, wrong landing page).
  5. Send converting terms to section 6 and junk to section 5.
- **Output:** Three short lists (promote, block, watch) with numbers, plus a one-paragraph read on what customers are really searching for.

## 5. Negative Keyword Builder (see also `negative-keyword-list`)
- **Purpose:** Build a negative list the owner can approve in one pass.
- **Pull:** Last 30-90 days of search terms with cost, clicks and conversions; the existing negative lists (campaign, ad group, shared lists); current keywords so a negative never blocks a live keyword.
- **Steps:**
  1. Candidates are zero-lead terms with cost above 2x target CPA, plus clear intent mismatches (jobs, free, DIY, wrong service, unrelated programs) even at low spend.
  2. Exclude from the list: brand terms, competitor-doctor or competitor-business names, and town or city names, unless the requester says otherwise. Never include a term that has produced a lead.
  3. Use phrase match by default. Exact only for a single bad query whose phrase would block good traffic. Avoid broad match negatives.
  4. Check each candidate against the keyword list and converting terms for collisions.
  5. Group by theme and by where it applies (account list, campaign, ad group).
- **Output:** Numbered list: negative, match type, theme, 30-day cost, clicks, where it applies. State what was excluded and why. Add nothing until the owner approves; after approval, apply, then read back and report the count.

## 6. Query to Keyword Promoter
- **Purpose:** Turn converting search terms into keywords so they get their own bid and ad copy.
- **Pull:** 90 days of search terms with 2+ leads, or 1 lead at below-target CPA with 5+ clicks; existing keywords and match types; ad group themes.
- **Steps:**
  1. Drop terms already added as keywords or excluded.
  2. Pick the match type: exact for proven terms, phrase for the pattern behind them. Skip broad.
  3. Place each in the ad group whose ad copy and landing page fit the query. If none fits, propose a new ad group (built paused).
  4. Suggest a starting bid near the term's observed CPC, within the strategy's limits; under smart bidding no bid is needed.
  5. Flag terms where Quality Score data on a similar keyword is under 5.
- **Output:** Table: term, leads, cost, CPA, proposed match type, ad group, notes. Applied only after approval.

## 7. Search Intent Mapper
- **Purpose:** Match what people search to the page and ad they land on.
- **Pull:** Last 90 days of search terms by ad group with leads and cost; the ad copy and final URL for each ad group; text of each landing page (fetch the page politely).
- **Steps:**
  1. Cluster terms into intents: service + place, price or cost, near me, symptoms or problem, emergency, comparison, insurance or payment.
  2. For each cluster, record spend, leads, CPA and the ad group that received it.
  3. Check that the headline and landing page address the cluster's words and promise (price, speed, location, insurance).
  4. Flag clusters landing on a page that does not answer them, and clusters with leads but no dedicated ad group.
  5. Recommend splits, new ad groups or landing page changes. No doorway pages and no keyword stuffing.
- **Output:** Intent map table (cluster, share of spend, leads, CPA, current page, fit: good, partial, poor) and a prioritized list of fixes.

## 8. Quality Score Fixer
- **Purpose:** Raise Quality Score where it costs money.
- **Pull:** Keywords with 500+ impressions in 30 days: `quality_info.quality_score`, `creative_quality_score`, `post_click_quality_score`, `search_predicted_ctr`, cost, clicks, conversions, ad group, final URL.
- **Steps:**
  1. List keywords at Quality Score 5 or below, sorted by cost. Ignore ones with no score.
  2. Read which component is "below average": expected CTR, ad relevance, or landing page experience.
  3. Expected CTR: check position, ad copy match, and whether a stronger headline is possible.
  4. Ad relevance: check the keyword appears in headlines and the ad group has one theme.
  5. Landing page: fetch the page, check message match, load speed on mobile, and clear call or form above the fold.
  6. Say plainly that Quality Score is a diagnostic, not a bid input, and only chase it where spend is meaningful.
- **Output:** Top 10 keywords by cost with component and one specific fix each, grouped by ad group. Note the API gives current score only, not history.

## 9. RSA Headline Writer (see also `ad-copywriting`)
- **Purpose:** Write responsive search ad headlines and descriptions that fit the keywords and the offer.
- **Pull:** Current RSAs per ad group with asset performance labels (`ad_group_ad_asset_view`: Best, Good, Low, Learning), top converting search terms, landing page text, approved offer and claims from the client.
- **Steps:**
  1. Keep assets labeled Best and Good. Replace Low after 2,000+ impressions.
  2. Draft 15 headlines (max 30 characters each) and 4 descriptions (max 90): include the main keyword, a location, a concrete offer, proof the client can back up, and a call to action.
  3. Pin only where required (legal text or one location headline). Over-pinning limits testing.
  4. Check policy: no unverifiable claims, no superlatives without proof, no medical or legal guarantees, correct trademarks.
  5. Run the text through the humanizer check: no filler, no hype.
- **Output:** Headline and description lists with character counts and the angle each tests, ready to add as a paused new ad or a replacement asset set. Apply only after approval.

## 10. Conversion Tracking Check (see also `marketingskills-conversion-tracking`)
- **Purpose:** Prove the account records real leads before anyone judges performance.
- **Pull:** All conversion actions: name, type, status, primary vs secondary, counting (one vs every), attribution model, conversion window, and last 30 days conversions per action. Also the live site HTML for the Google tag or GTM container, and the call-tracking setup.
- **Steps:**
  1. Check which actions are primary and in "Include in conversions". Page views, clicks on buttons and other soft actions should not be primary for service businesses.
  2. Check for duplicates (the same form counted by two actions) and actions with zero conversions for 30 days.
  3. Confirm the tag or container is in the live production HTML and a test event arrives (Tag Assistant, GTM preview, or test conversion).
  4. For calls: check Goals > Conversions in the UI before saying a call conversion is missing. The API will not list AI-qualified call leads, and v26 cannot create AD_CALL conversions.
  5. Compare platform conversions with call-tracking and CRM leads; a gap above 25% needs an explanation.
- **Output:** Verdict (working, partly working, broken, unverified), the list of actions with their role, proof of what fired, and fixes in priority order. Never say tracking is done without live proof.

## 11. Bid Strategy Advisor
- **Purpose:** Say whether each campaign's bid strategy fits its data.
- **Pull:** Per campaign, last 30 days: bidding strategy type and target, conversions, cost per lead, impression share lost to budget and to rank, budget, average daily spend, learning status, conversion lag if known.
- **Steps:**
  1. Under 15 leads in 30 days: manual CPC, enhanced CPC where available, or Maximize Conversions without a target. Do not set a tCPA.
  2. 30+ leads in 30 days with stable tracking: target CPA is reasonable; start at current average CPA, not below.
  3. Actual CPA more than 20% above target for 2+ weeks: target too tight or tracking issue; check tracking first.
  4. Lost impression share to budget above 20% with CPA at or below target: propose a budget increase.
  5. Lost to rank above 30%: check Quality Score, ad relevance and bids before raising targets.
  6. Warn against changing a strategy more than once in 2 weeks, or by more than 20% in one step.
- **Output:** Table per campaign: current strategy, data volume, verdict (keep, change, wait), the specific proposed change and expected effect stated as a range, not a promise. Applied only after approval.

## 12. PMax Asset Reviewer
- **Purpose:** Review Performance Max asset groups and say what to replace.
- **Pull:** `asset_group` and `asset_group_asset` with performance label (Best, Good, Low, Learning, Pending), field type, text or image; asset group status and ad strength; campaign cost, conversions and cost per lead for 30 days; `campaign_search_term_insight` categories (the API gives search categories, not individual queries); listing group, audience signals, URL expansion and brand exclusion settings.
- **Steps:**
  1. Keep Best and Good assets; list Low assets with 2+ weeks live and mark them for replacement.
  2. Check every asset group has the minimum mix: 5+ headlines, 4+ descriptions, images in landscape, square and portrait, a logo, and a video (an auto video is often weak).
  3. Check ad strength is Good or Excellent, and that claims match the landing page.
  4. Review search categories for off-topic themes and share of spend going to brand.
  5. Check that lead conversion actions, not soft actions, drive the campaign, and that URL expansion is not sending traffic to unrelated pages.
- **Output:** Per asset group: what to keep, what to replace, what to add, with the reason and the label evidence. Say when a label is still "Learning" and the data is not ready.
