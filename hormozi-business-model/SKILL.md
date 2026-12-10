---
name: hormozi-business-model
description: >-
  Use when choosing how to monetize expertise (DFY, DWY, DIY, subscription,
  high-ticket, or hybrid) for an agency or consultancy, or productizing custom
  services into an offer ladder. Unofficial; do not copy book text.
---
Adapted from github.com/alexsmedile/hormozi-skills (MIT, (c) 2026 Alessandro Smedile). This pack is unofficial and is not affiliated with Alex Hormozi or Acquisition.com. The staged files are at `$SKILL_FILES/hormozi-skills/`.

# How to run
1. Read `$SKILL_FILES/hormozi-skills/skills/business-model/SKILL.md` in full and follow it. Resolve any `references/` inside that skill folder.
2. Related skills in this pack include hormozi-offer (also covers offer audits, bonus stacks and angles), hormozi-pitch (also covers objections), ad-copywriting (hook formulas), hormozi-business-model and hormozi-market-research; for pricing use marketingskills-pricing. Start a new offer at `hormozi-offer` unless a narrower task is named.
3. The optional orchestrator prompt is at `$SKILL_FILES/hormozi-skills/agents/hormozi-orchestrator.md`. Do not treat it as a second copy of a book.

# Notes for this setup
- Unofficial. Use the frameworks (value equation, value stack, guarantee design) as working methods only.
- Never copy, quote, or closely paraphrase text from Hormozi's books into a manuscript, guidebook, lead magnet, or post.
- Do not invent results, testimonials, or guarantees. Keep prices out of public site copy if the business's pricing policy says so (see Customize for your business). Treat any conversion-rate benchmark as an average, never a guarantee.

# Delivery model and offer ladder (merged from 2 removed skills)
Full steps are in `$SKILL_FILES/hormozi-skills/skills/dfy-dwy-diy/SKILL.md` and `.../productize/SKILL.md`.

**Pick the delivery model.** Score DIY, DWY and DFY on speed, ease for the buyer, perceived value and scalability, given the buyer's skill, time, urgency and willingness to pay.
- **DIY** (course, template, toolkit): use it when the problem is simple, the buyer likes to learn, or the price must be low. It scales well, but completion and perceived value are low.
- **DWY** (coaching, cohort, feedback calls): use it when guidance and accountability raise the success rate.
- **DFY** (agency, setup, implementation): use it when speed is critical, the task is complex, or the buyer lacks time or skill. It has the highest perceived value and the lowest scalability.
- **Hybrids** fix weak models: DIY plus templates plus an audit, DWY plus templates plus group calls, or DFY plus a dashboard plus reporting. Propose 2–4.

**Productize a service:**
1. Find the steps that repeat in the work.
2. Standardize them into a named step-by-step system with a clear outcome, format and support level.
3. Remove complexity and give it a simple onboarding.

**Build the offer ladder:**
- Entry offer: low risk with a fast result, such as an audit or a template.
- Core offer: the main transformation, sold in the highest volume.
- Premium offer: DFY with the most support and the fastest results.
- Each level should lead to the next with no overlap.
- Upsells: 1–2 at most, framed as a logical upgrade (more support, faster or DFY).
- Downsells: one, such as a lighter version or a smaller product. A downsell should feel helpful, not desperate.

Guardrails:
- If public pricing is off-limits, describe the ladder in public copy by outcome and level of support, not by price.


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
