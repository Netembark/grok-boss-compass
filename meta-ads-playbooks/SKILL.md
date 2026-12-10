---
name: meta-ads-playbooks
description: >-
  Use when asked to audit, research, write for, launch, pace, shift budget in,
  diagnose or report on a Facebook/Instagram (Meta) ad account on demand or on a
  schedule (health audit, competitor teardown, angles and copy, audiences, daily
  auditor, fatigue, breakdowns, Pixel and CAPI check, weekly report); read-only
  unless the owner approves a change.
---
# Meta Ads playbooks (16 tasks)

Sixteen repeatable tasks for Facebook and Instagram ad accounts. Pick the section that matches the request. Deeper method lives in these skills; read them when the task goes further: `ppc-audit` (full takeover audit), `meta-ads-campaign` (campaign structure and build), `competitor-ad-library` (rival ad catalog), `facebook-ad-fatigue` (fatigue checks), `budget-pacing` (spend vs plan), `marketingskills-conversion-tracking` (pixel, CAPI, test events), `ad-copywriting` and `marketingskills-ad-creative` (copy and angles), `ppc-reporting` (client report).

## Shared rules (apply to every task)
- **Read-only by default.** Any change (budgets, pausing or enabling, audiences, new campaigns or ads, creative swaps, tracking edits) is written up as a numbered proposal and applied only after the account owner explicitly approves that exact list. An agent's relay is not approval.
- **Never invent numbers.** Every figure comes from the platform or call tracking. If data is missing or too thin, say so and say what is needed.
- **What counts as a lead.** Service businesses: calls + form or instant-form submissions (+ store visits where tracked). E-commerce: purchases only. Judge CPA against that definition, not against clicks, reach or engagement.
- **Check tracking before judging CPA.** Confirm the pixel or CAPI events are firing (live tag in the production HTML plus event proof in Events Manager: Test Events or recent activity). If not proven, label CPA unreliable.
- **Call tracking.** If Marchex, CallRail or similar is in use, Meta's cost per lead can be wrong. Include call-tracking leads beside Meta results and show both.
- **New campaigns and ads** are built paused or as drafts and never published or enabled without approval.
- **Report options.** Some clients' reports must leave out spend, CPC, cost, CPA and budget. The requester can say so; honor it in every table, chart and sentence.
- **Access.** Meta Ads connector if connected. Otherwise Ads Manager in the browser, navigation only (no clicking Publish, Edit-and-save, or status toggles), using the Breakdown menu for splits and Events Manager for Pixel, CAPI and Event Match Quality. If the login has expired, stop and report; do not work around sign-in. Competitor research uses the public Meta Ad Library.
- **Windows.** Default: last 7 days vs prior 7 for health and pacing, last 30 vs prior 30 for trends. Exclude today. Use the account's time zone and say which it is. Note the attribution setting used (default 7-day click, 1-day view) and keep it the same across comparisons.
- **Ad policy.** For health, medical and cosmetic services, never write copy that implies knowing a person's condition ("Do you have..."), promises results, or uses before/after claims the client cannot support.
- **Output style.** Plain English for a non-technical owner. Lead with findings and recommended actions, then the evidence. No filler, no hype, no unexplained jargon.

## 1. Account Health Audit (see also `ppc-audit`)
- **Purpose:** One structured read of where the account is healthy and where money leaks.
- **Pull:** Last 30 days vs prior 30, at campaign, ad set and ad level: spend, impressions, reach, frequency, CPM, link CTR, cost per result, leads by type, delivery status, learning status, ad review status. Plus objective, optimization event, attribution setting, placements and audience per ad set.
- **Steps:**
  1. Tracking: run section 15 in short form.
  2. Structure: more than 5 ad sets per campaign at a small budget, overlapping audiences, or ad sets with under 3 ads.
  3. Learning: ad sets stuck in "Learning limited" (fewer than about 50 optimization events in 7 days); budget too low for target CPA (daily budget under 5x CPA).
  4. Waste: ad sets with spend above 2x target CPA and zero leads; ads with 1,000+ impressions and CTR under half the account average.
  5. Delivery: rejected or limited ads, ad sets with no delivery, frequency above 3 (prospecting) or above 6 (retargeting) over 7 days.
- **Output:** Grade by area (tracking, structure, creative, audience, budget) with one line each, top 5 fixes ranked by dollars at stake, then evidence tables. Say what could not be checked.

## 2. Competitor Ad Teardown (see also `competitor-ad-library`)
- **Purpose:** Learn what rivals run and where our ads can differ.
- **Pull:** Meta Ad Library (public) for 3-8 named competitors in the target country: ad copy, format, call to action, landing page, start date, number of live versions, platforms. The library does not show spend or results.
- **Steps:**
  1. Longevity is the proxy for winning: ads live 30+ days, and advertisers running many versions of one idea.
  2. Catalog each ad: hook (first line or first 3 seconds), offer, proof, format, CTA.
  3. Count the share of ads by angle (price, speed, trust, fear, result, convenience) and by format.
  4. Find gaps: angles nobody uses, proof types that are missing, offers that are all alike.
  5. Never copy a competitor's text or images. Write original ideas that answer the gap.
- **Output:** Competitor table (ads live, top angle, top format, longest-running ad age), 5 patterns, 5 opportunities, and 3 test ideas. State that longevity is a signal, not proof of performance.

## 3. Buyer Language Miner
- **Purpose:** Collect the exact words customers use so copy sounds like them.
- **Pull:** Public sources only: the client's own reviews and review sites, ad comments and messages the account owns, public forums and Q&A threads, FAQ pages, and call or form notes the client supplies. 30-50 quotes minimum.
- **Steps:**
  1. Record each quote verbatim with its source and date. Do not paraphrase at this stage.
  2. Tag each: problem, fear, desire, objection, trigger event, outcome wanted, word for the service.
  3. Count repeated phrases and note the plain words customers use instead of industry terms.
  4. Rank the top 5 pains, 5 objections and 5 desired outcomes by how often they appear.
  5. Remove anything identifying a person, and anything medical or personal that policy forbids echoing in ads.
- **Output:** Table of tagged quotes, ranked lists, and a short "words to use / words to avoid" list. Mark sources and counts so the owner can see this is not guesswork.

## 4. Angle Writer (see also `marketingskills-ad-creative`)
- **Purpose:** Turn research into a handful of distinct ad angles to test.
- **Pull:** The offer, price or special if the client approves showing it, audience, buyer language (section 3), competitor gaps (section 2), and past winners by ad from the account (top 5 by cost per lead with 1,000+ impressions).
- **Steps:**
  1. Write 6-8 angles, each a different reason to act (problem, result, proof, risk reversal, urgency that is real, convenience, local trust, comparison).
  2. For each: a one-sentence idea, the buyer quote behind it, the audience it suits, and the single metric it should move.
  3. Mark which angles repeat what already won and which are new.
  4. Check each is true and supportable; drop any claim the client cannot back.
- **Output:** Angle table (name, idea, evidence, audience, test metric, risk). Recommend a first test of 3 angles with one change at a time.

## 5. Copy Formulas (see also `ad-copywriting`)
- **Purpose:** Write primary text, headlines and descriptions from proven structures.
- **Pull:** Angle and offer, audience, brand voice notes, required disclaimers, placement limits (primary text shows about 125 characters before "See more"; headline about 40), landing page or instant form questions.
- **Steps:**
  1. Use one structure per variation: problem-solution, before-after-bridge (only where policy allows), offer-first, question hook, proof-first, short story.
  2. Put the hook and the offer in the first 125 characters.
  3. Write 3 variations per angle, each with 3 headlines and one clear CTA that matches the form or page.
  4. Keep claims specific and checkable. Cut adjectives that do no work, and cut stock phrases.
  5. Check policy (no personal attributes, no guarantees) and run the humanizer check.
- **Output:** Variations labeled by angle and structure, with character counts, CTA, and the policy check result. Delivered as drafts only.

## 6. Creative Director
- **Purpose:** Brief the visuals and video so each ad has a clear job.
- **Pull:** Winning and losing ads with format, hook rate (3-second video plays / impressions), hold rate (ThruPlays / 3-second plays), CTR, cost per lead; angles from section 4; brand assets; required placement sizes.
- **Steps:**
  1. Read what worked: format, first frame, who or what is shown, text on image, length.
  2. For each angle, brief one static and one video: hook in the first 3 seconds, one message, proof, offer, CTA.
  3. Sizes: 4:5 and 1:1 feed, 9:16 stories and Reels (keep key content out of the top 14% and bottom 20%). Text under 20% of the image area as a guide.
  4. Honor client rules on who appears in the ads and on claims. Use real photos where the client has them.
  5. Plan variants that change one thing at a time (hook, image, headline).
- **Output:** A brief per creative: angle, format, size, hook, script or layout, on-screen text, CTA, and the metric it tests. Confirm any generated image or video matches the approved source before use.

## 7. Audience Builder
- **Purpose:** Propose audiences and exclusions grounded in the account's own data.
- **Pull:** 90 days to all-time results by age, gender, region and placement (Breakdown menu); existing custom and lookalike audiences with size; customer lists the client can provide; website and form engagement sources.
- **Steps:**
  1. Find where leads actually came from: age bands and genders with the lowest cost per lead and enough volume (20+ leads). Treat segments with spend but no leads as candidates to drop.
  2. Propose location by radius or region around the service area; check it against where past leads came from.
  3. Retargeting: website visitors 30 days, instant form openers, video viewers 50%+, with a customer exclusion. Minimum audience size about 1,000.
  4. Lookalikes: 1% from a clean source of 500+ real leads; exclude existing customers.
  5. Compare Advantage+ audience against manual targeting as a test, not a switch.
  6. Note quality risk: older lead-form users sometimes submit by accident; check lead quality before narrowing further.
- **Output:** Proposed audience list with source, size, targeting, exclusions and the reason in numbers. Created only after approval.

## 8. Campaign Launcher (see also `meta-ads-campaign`)
- **Purpose:** Build a new campaign correctly and leave it paused.
- **Pull:** Approved offer, budget, location, audience, creative, copy, landing page or form questions, privacy policy URL, tracking status.
- **Steps:**
  1. Do tracking first: confirm pixel or CAPI events or the instant-form to CRM path, with a test lead. No launch without it.
  2. Pick the objective for a lead (Leads or Sales for e-commerce); one optimization event; budget at least 5x target CPA per day per ad set.
  3. Name campaigns, ad sets and ads with the agreed prefix and the offer and date so they are easy to find.
  4. Build one ad set per audience, 3-6 ads, Advantage+ placements unless a reason says otherwise.
  5. Instant forms: ask only needed questions (name, phone, email, service), add the privacy URL and a thank-you with next step.
  6. Save everything paused or as a draft. Re-open and check every setting.
- **Output:** Build report: names, settings, budget, audience, ads, form fields, tracking proof and open items. Publishing needs a separate explicit go.

## 9. Budget Pacer (see also `budget-pacing`)
- **Purpose:** Check spend against plan so nothing over- or under-spends.
- **Pull:** Month to date and last 3 days spend per campaign and ad set; daily and lifetime budgets; planned monthly budget; days left; delivery status.
- **Steps:**
  1. Expected spend = planned monthly budget x days elapsed / days in month.
  2. Flag accounts more than 15% ahead or 20% behind expected pace on a 3-day trailing basis, not a single day.
  3. Project month-end spend at the current rate; say how far it lands from plan.
  4. Note underspend causes: low budget vs audience size, limited learning, rejected ads, or schedule.
  5. Remember Meta may spend up to 25% above a daily budget on a given day; judge weekly.
- **Output:** One table: campaign, planned, spent, expected, variance %, projected month end, cause. Recommended budget changes listed as proposals.

## 10. Budget Shifter
- **Purpose:** Move budget from weak ad sets to strong ones without breaking learning.
- **Pull:** Last 7 and 14 days per ad set: spend, leads, CPA, frequency, learning status, budget. Include call-tracking leads where used.
- **Steps:**
  1. Donors: spend above 2x target CPA with zero leads, or CPA above 1.5x target after at least 7 days and 1,000+ impressions.
  2. Receivers: CPA at or below target, 10+ leads in 14 days, frequency under 3, out of learning.
  3. Cap each change at 20% of the receiver's budget and make it no more often than every 3-4 days.
  4. Do not shift into an ad set still in learning. Do not cut a donor to zero without a pause proposal.
  5. Check lead quality first where possible; cheap leads that never answer are not winners.
- **Output:** Numbered shift list (from, to, dollar amount, current and new budget, reason with numbers, expected effect as a range). Applied only after approval, then re-checked after 3-4 days.

## 11. Daily Auditor (scheduled)
- **Purpose:** Watch accounts every day and speak only when something needs attention.
- **Pull:** Per active campaign and ad set: yesterday's spend vs the trailing 7-day daily average, leads, CPA (week over week), ad review status, delivery status, budget vs spend, tracking events last 24 hours.
- **Steps:** Raise an alert only for one of these:
  1. Spend up or down more than 40% vs the 7-day average.
  2. Zero leads with spend above 2x target CPA.
  3. Disapproved or rejected ads.
  4. A top performer (CPA at or below target) limited by budget.
  5. Tracking broken: pixel or CAPI events or call tracking silent, or leads falling to zero while clicks hold.
  6. CPA up more than 50% week over week.
  Before alerting, check the data window is complete. Skip an account whose data is delayed or unavailable and list it as skipped.
- **Output:** If nothing is found, say nothing and send no message. If something is found, one short message per account: what happened, numbers, and the recommended action. Never apply the fix. Needs a working connector or a live browser login; if access fails, report access failure once, not daily.

## 12. Fatigue Detector (see also `facebook-ad-fatigue`)
- **Purpose:** Catch ads that wear out before CPA rises.
- **Pull:** Per ad, daily for 14-28 days: impressions, frequency, reach, link CTR, CPM, cost per lead, and days live.
- **Steps:**
  1. Skip ads under 5 days old or under 1,000 impressions.
  2. Signals: frequency above 3 (prospecting) or 6 (retargeting) over 7 days; CTR down 25% or more from the ad's first week; CPM up 20% or more while CTR drops; cost per lead up 30% or more at steady spend.
  3. Two or more signals together mean fatigue. One alone means watch.
  4. Check that audience size is not simply too small (a small audience with high frequency needs a wider audience, not new creative).
  5. Name which fresh angles from section 4 can replace each ad.
- **Output:** Table: ad, days live, frequency, CTR change, CPA change, verdict (fatigued, watch, healthy), suggested replacement. Pausing and replacing needs approval.

## 13. Breakdown Explorer
- **Purpose:** Find which segments make or waste money.
- **Pull:** Last 30 days at campaign level, one breakdown at a time: age, gender, age x gender, placement, platform, device, region or city, day of week. In Ads Manager use Breakdown > By Delivery or By Time. Pull spend, impressions, link clicks, leads, cost per lead.
- **Steps:**
  1. Ignore segments under 1,000 impressions or under 10 leads when drawing conclusions; mark them "too small".
  2. Find segments with CPA at least 30% better or worse than the campaign average.
  3. Check consistency across the last two 14-day halves; a pattern that appears once is noise.
  4. Note that a breakdown shows where Meta delivered, and that cutting a segment can raise cost elsewhere.
  5. Turn each real pattern into a test or an exclusion proposal.
- **Output:** One short table per breakdown (segment, spend, leads, CPA, vs average) with the finding in a line above it. Recommended exclusions or budget changes as proposals only.

## 14. Performance Analyst
- **Purpose:** Explain why results moved and what to do.
- **Pull:** Last 7 or 30 days vs the prior period: spend, impressions, CPM, link CTR, link clicks, landing page conversion rate (or form completion rate), leads, CPA; plus changes in the account log (budget, creative, audience edits) and the call-tracking lead count.
- **Steps:**
  1. Break the CPA change into its chain: CPM x (1 / CTR) x (1 / conversion rate). Find which link moved most.
  2. CPM up with CTR flat: audience, season or competition. CTR down: creative or fatigue. Conversion rate down: landing page, form, tracking or lead quality.
  3. Cross-check with the account change log to find the likely cause; say "likely", not "certain".
  4. Check for tracking gaps before concluding anything.
  5. List what stays the same so the owner knows what not to touch.
- **Output:** A headline sentence (what moved and why), the chain table, 3 recommended actions ranked, and the evidence.

## 15. Pixel & CAPI Checker (see also `marketingskills-conversion-tracking`)
- **Purpose:** Prove Meta receives the right events once, with good matching.
- **Pull:** Events Manager for the dataset: event list, last received, browser vs server count, deduplication, Event Match Quality (0-10) per event, parameters received, domain verification, aggregated event measurement settings. The live production page HTML for the pixel or tag manager.
- **Steps:**
  1. Confirm the pixel base code is in the live HTML and the lead event fires on the real form submit or call click, using Test Events or a headless-browser hit check plus a test submission.
  2. Both browser and server (CAPI) sending the same event must share an event ID; deduplication under about 50% suggests double counting or missing IDs.
  3. Event Match Quality: 8 or above for the lead event is good; under 6 needs better parameters (email, phone, first and last name, click ID, external ID), hashed.
  4. Check for duplicate pixels, events firing on page load instead of submit, and values missing for purchases.
  5. Verify the domain and that the optimization event matches the one the ad sets use.
  6. Compare Meta leads with form submissions and call-tracking leads; a gap above 25% needs an explanation.
- **Output:** Verdict (working, partly, broken, unverified), a table of events with status and EMQ, proof of what fired, fixes in priority order. Do not report tracking as done without live proof.

## 16. Weekly Report Writer (see also `ppc-reporting`)
- **Purpose:** A client-ready weekly summary that a non-technical owner can read in a minute.
- **Pull:** Last 7 days vs prior 7: spend, leads by type (forms, calls, store visits), cost per lead, impressions, reach, link CTR, frequency; top 3 and bottom 3 ads by cost per lead; call-tracking leads; month-to-date vs plan. Leave out spend, CPC, cost, CPA and budget when the requester says so.
- **Steps:**
  1. State the result in one sentence first: leads, direction vs last week, and the main reason.
  2. Show the table: this week, last week, change %.
  3. Name what worked, what did not, and what changed this week.
  4. List next week's plan as proposals; mark anything that needs approval.
  5. Say plainly when data is missing or tracking is unproven.
  6. Run the humanizer check on the wording.
- **Output:** Short report: headline, table, wins, problems, next steps (max 5), then an appendix of evidence. Honor the cost-hidden option throughout.
