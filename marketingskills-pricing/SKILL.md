---
name: marketingskills-pricing
description: >-
  Use when thinking through pricing and packaging (tiers, value metrics, trials,
  willingness to pay) for a client's offer or agency services, not for writing
  public netembark.com copy.
---
Adapted from github.com/coreyhaines31/marketingskills (MIT, (c) 2025 Corey Haines). The upstream skills folder (v2.14.47) is at `$SKILL_FILES/marketingskills/skills/`.

# How to run
1. Read `$SKILL_FILES/marketingskills/skills/pricing/SKILL.md` in full and follow it.
2. Resolve its `references/` (and `assets/`, if present) inside that skill folder. Load reference files lazily.
3. Sibling upstream skills it names live next to it in that folder; locally, ads = claude-ads, ad-creative = marketingskills-ad-creative, copy-editing = humanizer, marketing-psychology = marketingskills-cro, launch = marketingskills-marketing-plan.

# Notes for this setup
- Also covers value-anchored tiers (formerly hormozi-pricing-strategy) and retainer margins (formerly retainer-economics-calculator). The owner's proposals show one flat monthly price and the contract length, never itemized costs.
- netembark.com copy never mentions pricing. Keep price discussion in private drafts or client work the author requested.
- Treat 12–16% as an average, never a guarantee. Do not invent willingness-to-pay numbers.

## Platform notes: path placeholders

- `$SKILL_FILES` is the folder that holds local clones of the upstream projects this skill wraps (named in its Source line). Netembark's bots keep them in one folder in their own environment. On another platform, clone the upstream repo named in the Source line and point `SKILL_FILES` at its parent folder. If you cannot get the upstream files, the guidance in this file still applies, but the helper scripts and long reference texts are not included in this repository.
- `<project-dir>` is any persistent folder where you keep work files, and `<skills-dir>` is the folder where these skills are installed.
