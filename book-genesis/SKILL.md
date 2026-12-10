---
name: book-genesis
description: >-
  Use to take a book idea to a complete, commercial-length manuscript with blind
  simulated beta readers, an auditor, bounded revisions and an editorial package
  (logline, blurb, synopsis, query letter, cover brief), or to run a beta-reader
  pass, editorial package, or literary-agent panel on a book in progress.
---
Adapted from github.com/felipelobomotta-blip/book-genesis-studio (MIT, (c) 2026 Felipe Lobo). The full repo is at `/home/box/skill-files/book-genesis/`.

# Which part to use
- Full book from an idea, or resume, audit, revise or package one: read `/home/box/skill-files/book-genesis/skills/book-genesis/SKILL.md` in full and follow it. Resolve its `references/...` paths inside that skill folder.
- Simulated beta readers: `skills/beta-reader/SKILL.md`.
- Logline, blurb, synopsis, query letter, cover brief: `skills/editorial-package/SKILL.md`.
- Simulated literary-agent panel: `skills/literary-agent-panel/SKILL.md`.

# Notes for this setup
- Use the guided, host-owned workflow. Skip the Codex plugin, native Claude CLI and `autonomous_book.py` launcher paths, since those need other agent runtimes.
- Keep each book in its own folder, such as `/workspace/books/<slug>/`, with `PROJECT_STATE.yaml` so work can resume.
- Pairs well with the book-writer skill for voice and continuity rules.
- Check in with the author at each phase. Never publish, upload or submit to agents or stores without their explicit OK. Treat scores as estimates, never promises of sales.
