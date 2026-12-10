---
name: sales-proposal-writer
description: >-
  Use when writing a B2B sales proposal or turning discovery notes into a
  proposal with a restated problem, cost of inaction, anchored options, and one
  dated next step.
---
Adapted from github.com/SkillMedev/agency-operating-system (MIT, (c) 2026 Alexander Ouellet). The full files are at `$SKILL_FILES/agency-operating-system/`.

# How to run
1. Read `$SKILL_FILES/agency-operating-system/skills/sales-proposal-writer/SKILL.md` in full and follow it.
2. Keep placeholders marked until the author supplies real names, numbers, and case studies.

# Notes for this setup
- Do not send the proposal unless the author explicitly approves the recipient and the exact text.
- If the business keeps prices off its public site, keep fees in the proposal draft only.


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
