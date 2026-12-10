---
name: marketingskills-pricing
description: >-
  Use when thinking through pricing and packaging (tiers, value metrics, trials,
  willingness to pay) for a client's offer or agency services, not for writing
  public site copy when the business keeps prices private.
---
Adapted from github.com/coreyhaines31/marketingskills (MIT, (c) 2025 Corey Haines). The upstream skills folder (v2.14.47) is at `$SKILL_FILES/marketingskills/skills/`.

# How to run
1. Read `$SKILL_FILES/marketingskills/skills/pricing/SKILL.md` in full and follow it.
2. Resolve its `references/` (and `assets/`, if present) inside that skill folder. Load reference files lazily.
3. Sibling upstream skills it names live next to it in that folder; locally, ads = claude-ads, ad-creative = marketingskills-ad-creative, copy-editing = humanizer, marketing-psychology = marketingskills-cro, launch = marketingskills-marketing-plan.

# Notes for this setup
- Also covers value-anchored tiers (formerly hormozi-pricing-strategy) and retainer margins (formerly retainer-economics-calculator). Follow the business's proposal format for prices (for example one monthly price plus the contract length, rather than itemized costs), as set in Customize for your business.
- If the business keeps prices off its public site, keep price discussion in private drafts or client work the author requested.
- Treat any conversion-rate benchmark as an average, never a guarantee. Do not invent willingness-to-pay numbers.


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
