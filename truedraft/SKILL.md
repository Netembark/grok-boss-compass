---
name: truedraft
description: >-
  Use when drafting a non-fiction essay, chapter, case study, or report with an
  originality-first workflow: claim plan first, outline approval, then prose
  that avoids formulaic phrasing and invented citations.
---
Adapted from github.com/kshanxs/skill-dojo (MIT, (c) 2026 Shubhanshu Shukla), the same author as book-writer. The full files are at `$SKILL_FILES/skill-dojo/`.

# How to run
1. Read `$SKILL_FILES/skill-dojo/skills/truedraft/SKILL.md` in full and follow it.
2. Show the author the claim plan or outline and wait for review before open-ended drafting, as the upstream skill requires.
3. Never invent citations. Pair with check-facts or research-dojo when claims need a source pass.

# Notes for this setup
- Keep each book in `<project-dir>/books/<slug>/`. Do not publish without the author's explicit OK.

## Platform notes: path placeholders

- `$SKILL_FILES` is the folder that holds local clones of the upstream projects this skill wraps (named in its Source line). Netembark's bots keep them in one folder in their own environment. On another platform, clone the upstream repo named in the Source line and point `SKILL_FILES` at its parent folder. If you cannot get the upstream files, the guidance in this file still applies, but the helper scripts and long reference texts are not included in this repository.
- `<project-dir>` is any persistent folder where you keep work files, and `<skills-dir>` is the folder where these skills are installed.
