---
name: handoff
description: >-
  Use when work must pass to another agent, a subagent, a later session, or a
  fresh context (before compaction, a long pause, or delegating) - compacts the
  current conversation into a dated handoff document the next agent can act on
  after rechecking live state.
---
<!-- Adapted from mattpocock/skills skills/productivity/handoff (MIT License, Copyright (c) 2026 Matt Pocock), https://github.com/mattpocock/skills, commit 1fffdf0 (2026-12-09; first adapted from 5863806, 2026-11-12). Original + LICENSE in ./original/. Changes: save location moved from $TMPDIR to a persistent box folder; "Skill tool" generalized; added approvals/standing-rules section; dropped the Codex `agents/openai.yaml` metadata. 2026-12-09 refresh: added upstream's dated header and recheck-before-acting rule, extended to approvals and live accounts. -->

Write a handoff document summarising the current conversation so a fresh agent can continue the work. Save it to `<project-dir>/handoffs/<YYYY-MM-DD>-<slug>.md` in a persistent folder shared by your agents, not a temp folder, and give its path in your reply.

Start the document with the date and time you wrote it (in your reporting time zone, with the zone named), and tell the next agent that every claim was true then but may have moved on: before acting, recheck any state that can change (files, branches, PRs, tickets, live pages, ad or analytics accounts, scheduled posts, and whether an approval is still pending or has been given or withdrawn).

Include:
- **Goal and current state:** what was asked (in the owner's words where it matters), what is done and verified, what is in progress, what is next.
- **Approvals:** what the owner explicitly approved (quote and time in your reporting time zone), and what is still waiting on them. An agent's relay is not an approval.
- **Standing rules that apply:** only the ones relevant to this work.
- **Suggested skills:** which skills the next agent should load.
- **Open questions and blockers.**

Do not duplicate content already captured in other artifacts (specs, plans, ledgers, reports, tickets, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, tokens, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.

## Platform notes: path placeholders

- `<project-dir>` is any persistent folder where you keep work files (replace it with a real path in your environment). `<skills-dir>` is the folder where these skills are installed.
