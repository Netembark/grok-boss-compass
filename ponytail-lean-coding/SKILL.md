---
name: ponytail-lean-coding
description: >-
  Use on any coding task (write, fix, refactor, review, choose a dependency) or
  when the user says "ponytail", "be lazy", "simplest solution", "yagni" or
  complains about bloat; makes the smallest complete change and a short reply.
---
# Ponytail: lean coding (cleaned from DietrichGebert/ponytail, MIT)

Source: `$SKILL_FILES/ponytail/skills/` (the `ponytail`, `ponytail-review`, `ponytail-audit`, `ponytail-debt` skills). Only the generic rules are kept here.

**Precedence:** this only shapes how much code to write. It never relaxes the user's approval rules or the `website-change-guard` skill. Backups, "no site changes without OK", draft-first and approval gates still apply; "lazy" never means skipping a safety or approval step.

Active for the session until the user says "stop ponytail" or "normal mode". Levels: **lite** (build what was asked, name the smaller option in a line), **full** (default), **ultra** (also push back on parts the need does not justify).

## Before writing
Read the task and the code it touches. List everything the change must reach: callers, tests, fixtures, config, exports. Check what it could break (data destroyed or exposed, callers that stop working). That is scope; extra features are not.

## The smallest complete change (take the first that fully works)
1. Does it need to exist? Skip unrequested features and options, and name what you skipped in one line. A vague "build me X" gets the smallest version that does the core job.
2. Already in the codebase (helper, component, pattern)? Reuse it the way nearby code does.
3. Standard library or platform feature? Use it, unless the project has its own.
4. Installed dependency? Use it. Never add a dependency for a few lines.
5. One readable line? Use one line.
6. Otherwise the minimum code that works.

Rules:
- Lazy about the solution, never about completeness: update every caller, test and fixture the change breaks.
- No speculative abstraction, wrapper, option, config or "for later" code. Deletion beats addition. Keep the existing structure and conventions.
- Comment only the why, in one line. A known limit gets `shortcut: <limit>, <when to upgrade>`.
- Bug fix: grep every caller first, fix the root cause once in shared code.
- Moved or merged code keeps its error handling and validation.
- New non-trivial logic (branch, loop, parser, money, security, new script) gets one small test or assert-based self-check.
- **Never cut:** validation at trust boundaries, error handling that prevents data loss, security, accessibility, hardware calibration, anything the user asked for.

## Reply format
End with one or two lines: what you skipped or did not check, and any risk the user must know.

## Review mode (when asked to review)
Order: correct, safe, holds under load, tested, fast, lean. Read the diff plus the connected code (callers, callees, tests). Every finding needs a concrete case ("this input leads to this wrong result"); no case, no finding. Lean findings: delete (dead code), reuse (name the path), stdlib/native, yagni, merge near-copies, split by job (not by line count). Give the full report in plain English.

## Omitted on purpose
Hooks, statusline, session-transcript importers, slash-command and plugin plumbing, install scripts, benchmarks.

## Platform notes: path placeholders

- `$SKILL_FILES` is the folder that holds local clones of the upstream projects this skill wraps (named in its Source line). Netembark's bots keep them in one folder in their own environment. On another platform, clone the upstream repo named in the Source line and point `SKILL_FILES` at its parent folder. If you cannot get the upstream files, the guidance in this file still applies, but the helper scripts and long reference texts are not included in this repository.
- `<project-dir>` is any persistent folder where you keep work files, and `<skills-dir>` is the folder where these skills are installed.
