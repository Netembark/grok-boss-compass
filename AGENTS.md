# AGENTS.md: how to use this skill library

This repository is a library of Agent Skills (the open `SKILL.md` format). Each top-level folder is one skill: `<name>/SKILL.md` plus optional helper files. Any agent can use it.

## Finding a skill

1. Read the `name` and `description` in the YAML frontmatter at the top of each `*/SKILL.md`. The description says what the skill does and when to use it. The table in `README.md` lists all of them.
2. Pick the skill whose description matches the task. If two match, load both and let the more specific one win. Rules from the user, the client's brand guidance or `DESIGN.md` override a skill's defaults.
3. Load only that skill's `SKILL.md` first. Open helper files (`references/`, `scripts/`, `templates/`, `assets/`) only when `SKILL.md` points to them. Paths in a skill are relative to that skill's folder.
4. Follow the steps in order. Do not run a script you have not read.

## Platforms that read skills natively

Copy or symlink the skill folders into the folder your agent scans. See "Using these skills" in `README.md` for exact paths (Claude Code, Claude.ai, Codex / ChatGPT, Gemini CLI, Cursor).

## Platforms that do not read skills natively

Paste the relevant `SKILL.md` into the system prompt or the conversation, and attach its helper files if it names any. Tool names and paths in a skill are generic; use whichever tool in your environment does the job (file read, web fetch, shell, browser).

## Conventions in this library

- **Platform notes.** Sections titled "Platform notes" describe the environment the library was first built in (sandbox limits, path placeholders). Treat them as examples and adapt or skip them elsewhere.
- **Placeholders.** `$SKILL_FILES` is a folder of upstream project clones that some wrapper skills read; the upstream repo is named in each skill's Source line and is not included here. `<project-dir>` is any persistent work folder. `<skills-dir>` is where these skills are installed.
- **Customize for your business.** Skills that need company context have a section with that title (brand name, approval owner, CTA destination, pricing policy, approved claims and tools, reporting time zone). Fill it in, or ask the user, before using the skill.
- **Owner approval.** Many skills say work needs "the owner's" approval before it goes out or changes a client account. Keep that rule: draft, show, then wait for an explicit yes.
- **Never print secrets.** Do not echo API keys, tokens or passwords into chat, files or logs.
- **Licenses.** Skills adapted from open-source projects keep their license files or credit lines. Keep them if you copy a skill.

## Checking the library

Run `python3 scripts/validate_skills.py` (needs `pip install pyyaml`). It checks that every skill has valid frontmatter, a `name` that matches its folder, a description of at most 1024 characters, links that resolve, no nested `SKILL.md`, and a `SKILL.md` of at most 500 lines. Add `--portability` to list platform-specific references.
