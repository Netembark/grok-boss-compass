---
name: impeccable-design-review
description: >-
  Use when reviewing a site or landing page like a design director would:
  critique and score UX, then audit accessibility, speed and responsive
  behavior, and run polish passes on layout, type and color.
---
# Impeccable design review (Apache-2.0)

Source: `$SKILL_FILES/impeccable/` from github.com/pbakaus/impeccable (v4.13.1, updated Dec 8, 2026; the 4.9.2 skill folders are backed up in `<project-dir>/skill-backups/`).
Start with `cursor-plugin/skills/impeccable/SKILL.md`. Playbooks are in
`cursor-plugin/skills/impeccable/reference/` (the same files also live under `skill/reference/`). The main ones are
`critique.md` (with `critique-rubric.md`), `audit.md`, `polish.md`, `typeset.md`, `colorize.md`, `layout.md`, `harden.md`, `adapt.md`, `craft-floor.md`, `component-review.md`, `optimize.md`, `clarify.md` and `quieter.md`. Read `routing.md` when you're not sure which playbook fits.

Don't run the repo's `npx` installer, because it edits other tools' settings. Read the files in place.

This skill replaces web-design-guidelines for reviews. taste-design stays for new builds, and hallmark adds a floor and a lint checker against AI-looking pages.

## Steps
1. Read the impeccable SKILL and the playbook for the request (critique, audit, polish, etc.).
2. Review against the live or provided pages; score accessibility, performance and responsive behavior; recommend polish for layout, type and color.
3. Check spacing between cards and sections and the layout at 390px phone and desktop widths before calling a page done.

## Platform notes: path placeholders

- `$SKILL_FILES` is the folder that holds local clones of the upstream projects this skill wraps (named in its Source line). Netembark's bots keep them in one folder in their own environment. On another platform, clone the upstream repo named in the Source line and point `SKILL_FILES` at its parent folder. If you cannot get the upstream files, the guidance in this file still applies, but the helper scripts and long reference texts are not included in this repository.
- `<project-dir>` is any persistent folder where you keep work files, and `<skills-dir>` is the folder where these skills are installed.
