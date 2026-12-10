---
name: claude-blog
description: >-
  Use when planning, briefing, writing, rewriting, fact-checking, scoring, or
  repurposing a blog post for Google search and AI citations, or when building a
  blog strategy, calendar, or style profile.
---
Adapted from github.com/AgriciDaniel/claude-blog (MIT, (c) 2025-2026 AgriciDaniel). Some editorial methods are adapted from impeccable (Apache 2.0); FLOW prompts are CC BY 4.0. The full repo is at `$SKILL_FILES/claude-blog/`.

# Which part to use
- Main router: read `$SKILL_FILES/claude-blog/skills/blog/SKILL.md` in full and follow it. Resolve its `references/` and `templates/` paths inside `skills/blog/`.
- New post: `skills/blog-write/SKILL.md`
- Rewrite or refresh: `skills/blog-rewrite/SKILL.md`
- Brief, outline, strategy, calendar: `skills/blog-brief/SKILL.md`, `skills/blog-outline/SKILL.md`, `skills/blog-strategy/SKILL.md`, `skills/blog-calendar/SKILL.md`
- Fact-check, score, SEO, AI-citation audit: `skills/blog-factcheck/SKILL.md`, `skills/blog-analyze/SKILL.md`, `skills/blog-seo-check/SKILL.md`, `skills/blog-geo/SKILL.md`
- Voice and brand: `skills/blog-style/SKILL.md`, `skills/blog-brand/SKILL.md`, `skills/blog-persona/SKILL.md`
- Repurpose (drafts only): `skills/blog-repurpose/SKILL.md`

# Notes for this setup
- Do not run `install.sh` or `install.ps1`. Those write into `~/.claude/` and may pip-install packages. Use the staged files above.
- Do not publish, deploy, or sync tags/categories to a live WordPress or other CMS without the author's explicit OK.
- Skip `blog-google` and `blog-notebooklm` unless the author explicitly authorizes credentialed Google access this turn.
- Paid Gemini, DataForSEO, or similar API calls need explicit consent first.
- Calls to action point to the site owner's chosen destination (see Customize for your business). Keep prices out of public site copy if the business's pricing policy says so (see Customize for your business). Treat any conversion-rate benchmark as an average, never a guarantee. Never invent quotes or results.


## Customize for your business

Set these before using the skill (or ask the user). Where this skill refers to "house rules", "your policy" or "the owner", use these values:
- **Brand name and spelling**, and who the work is prepared by.
- **Approval owner:** who must approve anything before it is published, sent, or changed on a live site or account.
- **CTA destination:** where calls to action point in your own marketing. Client work always uses the client's approved pages.
- **Public pricing policy:** whether prices may appear in public copy.
- **Approved claims:** credentials, awards, partner badges and benchmark figures you can prove, with their exact wording.
- **Approved tools:** which image, video and AI services may be used, and for which kinds of work.
- **Reporting time zone.**

## Platform notes: path placeholders

- `$SKILL_FILES` is the folder that holds local clones of the upstream projects this skill wraps (named in its Source line). On another platform, clone the upstream repo named in the Source line and point `SKILL_FILES` at its parent folder. If you cannot get the upstream files, the guidance in this file still applies, but the helper scripts and long reference texts are not included in this repository.
- `<project-dir>` is any persistent folder where you keep work files, and `<skills-dir>` is the folder where these skills are installed.
