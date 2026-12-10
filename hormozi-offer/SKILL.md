---
name: hormozi-offer
description: >-
  Use when building a Hormozi-style Grand Slam Offer from an idea or a weak
  existing offer (market, avatar, value stack, pricing logic, guarantee,
  messaging), or improving perceived value, time to first result, or effort, or
  turning an idea into a product. Unofficial; do not copy book text.
---
Adapted from github.com/alexsmedile/hormozi-skills (MIT, (c) 2026 Alessandro Smedile). This pack is unofficial and is not affiliated with Alex Hormozi or Acquisition.com. The staged files are at `$SKILL_FILES/hormozi-skills/`.

# How to run
1. Read `$SKILL_FILES/hormozi-skills/skills/hormozi-offer/SKILL.md` in full and follow it. Resolve any `references/` inside that skill folder.
2. Related skills in this pack include hormozi-offer (also covers offer audits, bonus stacks and angles), hormozi-pitch (also covers objections), ad-copywriting (hook formulas), hormozi-business-model and hormozi-market-research; for pricing use marketingskills-pricing. Start a new offer at `hormozi-offer` unless a narrower task is named.
3. The optional orchestrator prompt is at `$SKILL_FILES/hormozi-skills/agents/hormozi-orchestrator.md`. Do not treat it as a second copy of a book.

# Notes for this setup
- Unofficial. Use the frameworks (value equation, value stack, guarantee design) as working methods only.
- Never copy, quote, or closely paraphrase text from Hormozi's books into a manuscript, guidebook, lead magnet, or post.
- Do not invent results, testimonials, or guarantees. Keep prices out of public site copy if the business's pricing policy says so (see Customize for your business). Treat any conversion-rate benchmark as an average, never a guarantee.

# Value-equation levers (merged from 4 removed skills)
Value = (dream outcome × perceived likelihood) ÷ (time delay × effort and sacrifice). After drafting the offer, run whichever lever fits the problem. Full steps are in `$SKILL_FILES/hormozi-skills/skills/<folder>/SKILL.md`.

**1. Make it feel more valuable without adding cost** (`value-perception`; use when the offer is good but isn't converting, or the price "feels high"):
- **Name:** move from a generic name like "course" to an outcome-based one like "30-Day Client Acquisition System". Write 5–10 names for the offer, its modules and its bonuses.
- **Package:** group the parts into a named system ("3-Step …") instead of a flat list.
- **Frame:** turn features into outcomes, content into results and effort into ease.
- **Stack:** order the parts as core, then tools, then support, then bonuses.
- **Anchor:** compare to the alternative (hiring, DIY time, cost of doing nothing). Where public pricing is off-limits, anchor public copy on time and outcomes, never on prices.
- **Show contrast:** before vs after, slow vs fast.
- **Name the hidden value:** spell out the time saved and the mistakes avoided.

**2. Shorten the time to the first result** (`value-accelerator`; use when results feel far away or buyers drop off after paying):
- Map each step from purchase to result, with the friction and delay it causes.
- Define a first win the buyer can get within 5–30 minutes or one day. It should be visible and feel like progress.
- Build one quick-win asset (checklist, template, audit, script or setup).
- Plan the first 24 hours: hour 0, what they see; hour 1, what they do; day 1, what they achieve.
- Put the fast win first in the offer and the pitch. Name the time frame honestly.

**3. Make it feel easier** (`effort-reduction`; use when buyers feel overwhelmed or the offer feels heavy):
- List each friction point, then remove steps that don't move the result.
- Use a template wherever the buyer would start from scratch.
- Automate repetitive tasks.
- Add a done-for-you piece where the task is hard or mistakes are costly.
- Cut decisions by giving default paths and exact instructions.
- Rule: remove friction first, add value second.

**4. Idea to a sellable offer in one pass** (`idea-to-product`): run market-research, then hormozi-offer, then the levers above, then marketingskills-pricing, then ad-copywriting (hook formulas), then hormozi-pitch. Output a one-page offer, a pitch and three hooks.

Guardrails:
- Don't invent results, testimonials or guarantees.
- Follow the pricing policy for public copy.
- Describe partner badges and certifications exactly as currently held.
- Never copy book text.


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
