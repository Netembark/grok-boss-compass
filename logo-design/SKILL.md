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
3. For Netembark work, calls to action point to netembark.com. Do not put pricing on netembark.com. Never claim current Google Premier status (use "Google Premier Partner 2016–2023, verified Google Partner today").

## Guardrails
- The SVG library in `skills/logo-design/assets/library/` is trademarks, for study only. Do not copy, trace or ship those marks.
- Never use Muapi.
- Client site edits follow website-change-guard and need the owner's OK. Fixes are preview-only until the owner approves them. Never restore old backups.
- Never run repo install scripts, hooks or curl|bash.

## Platform notes: path placeholders

- `$SKILL_FILES` is the folder that holds local clones of the upstream projects this skill wraps (named in its Source line). Netembark's bots keep them in one folder in their own environment. On another platform, clone the upstream repo named in the Source line and point `SKILL_FILES` at its parent folder. If you cannot get the upstream files, the guidance in this file still applies, but the helper scripts and long reference texts are not included in this repository.
- `<project-dir>` is any persistent folder where you keep work files, and `<skills-dir>` is the folder where these skills are installed.
