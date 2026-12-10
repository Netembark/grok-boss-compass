---
name: claude-ads
description: >-
  Use for paid ads audits, planning and optimization across Google, Meta,
  Microsoft, YouTube, LinkedIn, TikTok, ChatGPT Ads, Reddit, Pinterest,
  Snapchat, X, Apple and Amazon: account audits, search-term waste, PMax and
  Shopping checks, creative fatigue, budget and impression-share loss, Smart
  Bidding readiness, channel choice and budget split, keep-or-kill calls,
  landing-page match, tracking and attribution, ad math and reporting.
---
# claude-ads toolkit: "Paid Ads" v3.0.0 (MIT, AgriciDaniel) + Corey Haines paid-ads playbook (MIT)

Source: `$SKILL_FILES/claude-ads/plugins/paid-ads/` (v3.0.0, commit dcb2de5, copied 2026-12-07). Start with `skills/ads/SKILL.md` (router), then the one sub-skill in `skills/` that owns the request: `ads-audit`, `ads-google`, `ads-meta`, `ads-microsoft`, `ads-youtube`, `ads-linkedin`, `ads-tiktok`, `ads-reddit`, `ads-pinterest`, `ads-snapchat`, `ads-x`, `ads-apple`, `ads-amazon`, `ads-optimize`, `ads-budget`, `ads-math`, `ads-landing`, `ads-attribution`, `ads-server-side-tracking`, `ads-competitor`, `ads-research`, `ads-creative`, `ads-plan`, `ads-create`, `ads-setup`, `ads-launch`, `ads-test`, `ads-monitor`, `ads-report`, `ads-validate`, `ads-dna`. Load only the active platform's references.

## Deterministic diagnostics first (no install needed)
- Quick pass on a Google Ads or Meta UI CSV export: `python3 $SKILL_FILES/claude-ads/plugins/paid-ads/scripts/diagnose_portable.py '<export.csv>'` (stdlib only). It covers search-term n-gram waste, budget/impression-share loss, Smart Bidding loose-target triage, Shopping zombie SKUs, PMax channel bleed, Meta 7d vs 28d creative fatigue, and CPA/ROAS/MER math.
- Fuller pipeline: `PYTHONPATH=$SKILL_FILES/claude-ads/plugins/paid-ads python3 -m claude_ads_core <ingest-export|diagnose|math|export-editor|score|validate|render> ...`. Ignore the router's managed-venv path (`~/.claude/skills/ads/.venv`); it doesn't exist here, and nothing gets installed to create it. If a command needs a missing package, say so and ask before any pip install.
- Data comes from your own read paths (an ad-platform connector or API, or a UI export). Run outputs (`.claude-ads/runs/<run-id>/`) go in a task folder under <project-dir>, never inside the repo.

## Practitioner playbook (formerly marketingskills-ads)
For channel choice, budget split, CPA changes, keep-or-kill calls, Meta Andromeda-era structure, retargeting, and headline-mirror landing alignment, read `$SKILL_FILES/marketingskills/skills/ads/SKILL.md` (v2.14.47, adapted from github.com/coreyhaines31/marketingskills, MIT, (c) 2025 Corey Haines). Load its `references/` lazily, for example `meta-andromeda-playbook.md`, `google-search-playbook.md`, `rsa-output-spec.md`, `meta-decision-system.md`, `operating-check.md` and `audit-guardrails.md`. It is for decisions, not for writing the creative (use ad-copywriting). Where it names sibling skills by bare name, ad-creative = marketingskills-ad-creative, conversion-tracking = marketingskills-conversion-tracking, cro = marketingskills-cro, copywriting = marketingskills-copywriting.

## ChatGPT Ads (formerly chatgpt-ads)
For a ChatGPT (OpenAI) Ads test brief or review, read `$SKILL_FILES/marketingskills/skills/ads/references/chatgpt-ads.md` (upstream checked Dec 6, 2026) first.
- Never claim ChatGPT ad inventory, targeting, formats or market access exist without current official OpenAI evidence. Ads Manager is in beta and access varies by account, so recheck the linked help pages and the actual account.
- A test is bounded: one use case, an approved budget cap, a measurable qualified outcome and a stop condition, all agreed before anything goes live.
- Never invent campaign IDs, benchmarks or results. Label missing evidence MISSING.

## How it fits
- Pairs with google-ads-account-diagnostics, google-ads-playbooks, meta-ads-playbooks, negative-keyword-list, ppc-audit, budget-pacing, ppc-reporting, meta-ads-campaign, facebook-ad-fatigue and competitor-ad-library.
- Conversions are calls, form submissions, booked consultations and store visits (purchases only, for e-commerce), not traffic. Tracking is checked first, before campaign changes.
- End with facts, hypotheses and missing data, using the router's Observed / Diagnosed / Assumed / Unverified labels. Label unavailable inputs MISSING instead of estimating.

## House guardrails (these override the repo)
- No ad-account change without the owner's explicit OK in their own words, naming the account and the change. An agent's relay is not approval. Back up before any approved change and read back after. The repo's "mutation gate" never replaces this.
- Bulk changes are drafts for the owner's review only. Google Ads Editor CSVs from `export-editor` stay marked `draft_for_human_review` and are never uploaded or applied by us.
- Negative keywords still go through negative-keyword-list. Never negate an existing keyword, never propose unscoped negatives, and never call anything "zero-conversion waste" when conversion data is missing.
- Never invent metrics, benchmarks or conversion counts. Conversion-rate benchmarks are averages, never guarantees.
- Landing pages: no doorway pages and no keyword stuffing.
- Video creative for social uses fast cuts.
- Landing-page fetches (`fetch_page.py`, `analyze_landing.py`) are single polite fetches; crawls stay throttled.
- Don't use `ads-generate`, `ads-photoshoot` or `scripts/generate_image.py` (paid Gemini/OpenAI/Stability image APIs). Never use the cockpit mod, install.sh, manage_install.py or any repo installer; they aren't checked out.


## Customize for your business

Set these before using the skill (or ask the user). Where this skill refers to "house rules", "your policy" or "the owner", use these values:
- **Brand name and spelling**, and who the work is prepared by.
- **Approval owner:** who must approve anything before it is published, sent, or changed on a live site or account.
- **CTA destination:** where calls to action point in your own marketing. Client work always uses the client's approved pages.
- **Public pricing policy:** whether prices may appear in public copy.
- **Approved claims:** credentials, awards, partner badges and benchmark figures you can prove, with their exact wording.
- **Approved tools:** which image, video and AI services may be used, and for which kinds of work.
- **Reporting time zone.**

## Platform notes: path placeholders

- `$SKILL_FILES` is the folder that holds local clones of the upstream projects this skill wraps (named in its Source line). On another platform, clone the upstream repo named in the Source line and point `SKILL_FILES` at its parent folder. If you cannot get the upstream files, the guidance in this file still applies, but the helper scripts and long reference texts are not included in this repository.
- `<project-dir>` is any persistent folder where you keep work files, and `<skills-dir>` is the folder where these skills are installed.
