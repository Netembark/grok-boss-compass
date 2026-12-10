---
name: logo-design
description: >-
  Use when designing, redesigning or critiquing a logo, wordmark, monogram,
  brand mark, symbol, app icon or favicon, or when building a logo kit, favicon
  set or identity system from an approved concept.
---
# Logo design (MIT)

Source: `$SKILL_FILES/logo-design-skill/` from github.com/kaankiziltug/logo-design-skill.
Read `skills/logo-design/SKILL.md` first, then the reference it names for the mode
(`references/discovery-brief.md`, `mark-types.md`, `svg-construction.md`,
`testing-checklist.md`, `redesign.md`, `identity-system.md`,
`presentation-delivery.md`, `critique.md`). Scripts live in
`skills/logo-design/scripts/` (stdlib Python: `svg_audit.py`, `concept_sheet.py`,
`export_variants.py`, `preview_sheet.py`, `presentation_board.py`,
`render_png.py`, `search_library.py`).

## Steps
1. Start with a short brief, then show 3 concepts and stop at the concept checkpoint. Build the full kit only after a direction is chosen.
2. Test marks at 16px, one-colour and reversed. Render the SVGs and actually look at the PNGs before delivering.
3. Calls to action point to the brand's chosen destination. Keep prices out of public site copy if the business's pricing policy says so (see Customize for your business). Describe partner badges and certifications exactly as currently held.

## Guardrails
- The SVG library in `skills/logo-design/assets/library/` is trademarks, for study only. Do not copy, trace or ship those marks.
- Use only image services the business has approved.
- Client site edits follow website-change-guard and need the owner's OK. Fixes are preview-only until the owner approves them. Never restore old backups.
- Never run repo install scripts, hooks or curl|bash.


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
