---
name: check-facts
description: >-
  Use when fact-checking claims, quotes, numbers, and citations in a non-fiction
  book or paper against cached source files, for one chapter or the whole
  manuscript.
---
Adapted from github.com/clutcher/book-writing-skills (MIT, (c) 2026 Igor Zarvanskyi). The full repo, including shared `plugins/book/lib/`, is at `$SKILL_FILES/book-writing-skills/`.

# How to run
1. Read `$SKILL_FILES/book-writing-skills/plugins/book/skills/check-facts/SKILL.md` in full and follow it.
2. Run its scripts from that skill folder. Shared helpers live in `$SKILL_FILES/book-writing-skills/plugins/book/lib/`.
3. Keep each book in its own project folder, such as `<project-dir>/books/<slug>/`.

# Notes for this setup
- Only treat a claim as verified when it appears in a source you actually opened or cached this sitting.
- Do not invent citations. Flag unsourced load-bearing claims instead of filling them in.

## Platform notes: path placeholders

- `$SKILL_FILES` is the folder that holds local clones of the upstream projects this skill wraps (named in its Source line). Netembark's bots keep them in one folder in their own environment. On another platform, clone the upstream repo named in the Source line and point `SKILL_FILES` at its parent folder. If you cannot get the upstream files, the guidance in this file still applies, but the helper scripts and long reference texts are not included in this repository.
- `<project-dir>` is any persistent folder where you keep work files, and `<skills-dir>` is the folder where these skills are installed.
