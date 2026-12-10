---
name: geo-visibility-score
description: >-
  Use when scoring a site from 0 to 100 on visibility in ChatGPT, Perplexity and
  Google AI Overviews, checking whether AI crawlers can reach it, or drafting
  llms.txt and schema fix previews for a client report.
---
# AI search visibility score (MIT)

Source: `$SKILL_FILES/geo-optimizer-skill/` from github.com/Auriti-Labs/geo-optimizer-skill (v4.31.1, MIT). CLI: pipx package `geo-optimizer-skill==4.31.1`, installed 2026-11-30 (the `geo` command).
Read `SKILL.md`, then `docs/scoring-rubric.md` and `references/` (`ai-bots-list.md`,
`princeton-geo-methods.md`, `schema-templates.md`). The CLI is `geo` from the
`geo-optimizer-skill` package.

claude-seo's `seo-geo` remains the guidance layer; this skill adds the measurable score.

## Add-on references (adapted from agency-agents, MIT)
In `$SKILL_FILES/agency-agents-borrowed/`:
- `aeo-readiness-scorecard.md`: Discovery / Parsability / Capability score out of 12, 30-day target, Wave 1/2/3 order. Report it alongside the 0-100 score.
- `ai-crawler-robots.md`: which AI crawlers to allow, decide on, or block; robots.txt, token budget and llms.txt templates.
- `lost-prompt-fix-pack.md`: prompts where the client isn't cited, plus a 7-day fix pack and day-14 recheck.
- `agent-friction-map.md`: where AI agents get stuck on booking/contact flows.

## Steps
1. If `geo` is missing, run `pipx install geo-optimizer-skill==4.31.1` (ask first). Never run `install.sh`, `update.sh`, or any curl|bash installer.
2. Run `GEO_QUIET=1 GEO_NO_PLUGINS=1 geo audit --url <site> --no-plugins --format json --concurrency 1`. Add `--max-pages N`, with N at 10 or fewer for a first pass. Crawls stay throttled. `GEO_QUIET=1` stops the stderr advert for hosted monitoring.
3. Draft llms.txt and schema or robots fixes as previews only (`geo fix` and `geo schema` without `--apply` or `--inject`).
4. Calls to action point to the site owner's chosen destination. Keep prices out of public site copy if the business's pricing policy says so (see Customize for your business). Describe partner badges and certifications exactly as currently held, never a lapsed status.

## Guardrails
- The paid `citations` command (LLM/SERP API) stays off unless the owner separately approves spending a key. If approved, use `--runs 1` (the default samples 8 times).
- Always pass `--no-plugins` on audit.
- Client site edits follow website-change-guard and need the owner's OK. Fixes are preview-only until the owner approves them. Never restore old backups.
- Never print secrets or API keys.
- Never run repo install scripts, hooks or curl|bash.

## Platform notes: limits of the original sandbox (recheck in your environment)
- **DNS limit:** the original sandbox's DNS resolves every public site to 198.18.0.1, a sandbox range. geo-optimizer's anti-SSRF guard refuses that range and has no opt-in setting, so `geo audit` can't score a live site from that sandbox. Don't patch the guard. Run the score from a machine with normal DNS, or report it as "not measured". Say this up front instead of returning an empty or failed score.
- The same guard blocks claude-seo's `fetch_page.py`, `transport_check.py` and `preload_check.py`. The opt-in `CLAUDE_SEO_LOCAL_TARGETS=<exact hostnames being audited>` gets past the DNS check, but IP-pinned TLS still fails through that sandbox's proxy. Fetch with a plain paced fetcher (3 s gaps) and run `page_checks.py --file` and `parse_html.py --file` offline. Scripts are in `$SKILL_FILES/claude-seo/scripts/` (v2.7.1) and a paced-fetch kit is at `<project-dir>/seo-audits-2026-11-30/tools/`.
- The original sandbox's egress answered 500 for every plain `http://` request, so http to https redirects can't be tested from that sandbox.
- These were found Nov 30, 2026. Recheck once before relying on them.

## Score comparability
Scores use **rubric v5** (the default since 4.27.1). New scores aren't comparable with reports made before 2026-11-30 (v2 rubric). Say so in every report that shows a trend. To compare with an old report, re-run with `--score-version 2` or `1` and label it. A soft-404 `llms.txt` (an HTML page) no longer counts as found, and visible "Published/Updated" dates now count.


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
