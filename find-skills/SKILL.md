---
name: find-skills
description: >-
  Use when the user asks "is there a skill for X", "find a skill for X", or
  wants to extend what the assistant can do: search the open agent skills
  ecosystem (skills.sh / npx skills), vet the results, and install the chosen
  one.
---
# Find Skills

Adapted from vercel-labs/skills `find-skills`. Discover and install skills from the open agent skills ecosystem.

## When to use
- "Is there a skill for X?", "find a skill for X", "can you do X" for a specialized capability.
- The user wants to extend capabilities or wishes they had help in a domain (design, testing, deployment, etc.).

## Steps
1. **Understand the need:** the domain, the specific task, and whether a skill likely exists for it.
2. **Check the leaderboard first:** https://skills.sh/ ranks skills by installs. Well-known sources include `vercel-labs/agent-skills` and `anthropics/skills`.
3. **Search** in a scratch folder: `npx -y skills find <query> [--owner <owner>]`. Try specific and alternative keywords (for example deploy, deployment, ci-cd).
4. **Verify quality before recommending:**
   - Prefer 1K+ installs, and be cautious under 100.
   - Prefer reputable sources (vercel-labs, anthropics, microsoft).
   - Check the repo's stars and treat repos under 100 stars with skepticism.
   - Read the skill's SKILL.md before you trust it, because skills run with full agent permissions.
5. **Present options:** give the name, what it does, the install count and source, and a skills.sh link. Write it in plain sentences.
6. **Install on a yes:**
   - Run `npx -y skills add <owner/repo> --skill <name> -y` in a scratch folder (for example <project-dir>/skills-cli). It writes to `./.agents/skills/<name>/`.
   - Read the downloaded SKILL.md, then save it to the skill library with the skill-save tool (name, a when-to-use description, and the body). The CLI install alone doesn't make it loadable here.
   - Copy any helper files the skill needs to a stable path, and point the body at them.
7. **When nothing is found:** say so, offer to do the task directly, and offer to write a custom skill if it's a repeated task.

## Search ideas
- Web: react, nextjs, typescript, tailwind
- Testing: playwright, jest, e2e
- DevOps: deploy, docker, ci-cd
- Docs: readme, changelog
- Design: ui, ux, accessibility
- Productivity: workflow, automation, git

## Platform notes: path placeholders

- `<project-dir>` is any persistent folder where you keep work files (replace it with a real path in your environment). `<skills-dir>` is the folder where these skills are installed.
