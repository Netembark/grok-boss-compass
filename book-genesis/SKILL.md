---
name: book-genesis
description: >-
  Use to take a book idea to a complete, commercial-length manuscript with blind
  simulated beta readers, an auditor, bounded revisions and an editorial package
  (logline, blurb, synopsis, query letter, cover brief), or to run a beta-reader
  pass, editorial package, or literary-agent panel on a book in progress.
---
Adapted from github.com/felipelobomotta-blip/book-genesis-studio (MIT, (c) 2026 Felipe Lobo). The full repo is at `$SKILL_FILES/book-genesis/`.

# Which part to use
- Full book from an idea, or resume, audit, revise or package one: read `$SKILL_FILES/book-genesis/skills/book-genesis/SKILL.md` in full and follow it. Resolve its `references/...` paths inside that skill folder.
- Simulated beta readers: `skills/beta-reader/SKILL.md`.
- Logline, blurb, synopsis, query letter, cover brief: `skills/editorial-package/SKILL.md`.
- Simulated literary-agent panel: `skills/literary-agent-panel/SKILL.md`.

# Notes for this setup
- Use the guided, host-owned workflow. Skip the Codex plugin, native Claude CLI and `autonomous_book.py` launcher paths, since those need other agent runtimes.
- Keep each book in its own folder, such as `<project-dir>/books/<slug>/`, with `PROJECT_STATE.yaml` so work can resume.
- Pairs well with the book-writer skill for voice and continuity rules.
- Check in with the author at each phase. Never publish, upload or submit to agents or stores without their explicit OK. Treat scores as estimates, never promises of sales.

## Platform notes: path placeholders

- `$SKILL_FILES` is the folder that holds local clones of the upstream projects this skill wraps (named in its Source line). Netembark's bots keep them in one folder in their own environment. On another platform, clone the upstream repo named in the Source line and point `SKILL_FILES` at its parent folder. If you cannot get the upstream files, the guidance in this file still applies, but the helper scripts and long reference texts are not included in this repository.
- `<project-dir>` is any persistent folder where you keep work files, and `<skills-dir>` is the folder where these skills are installed.
