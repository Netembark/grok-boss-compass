---
name: hyperframes-video
description: >-
  Use when making motion-graphic videos, vertical social reels, explainers,
  captioned clips or animated titles in code with HeyGen HyperFrames (HTML to
  MP4), including fast-cut social edits.
---
# HyperFrames video (HeyGen, Apache-2.0)

Source repo (read the files, don't run install scripts): `$SKILL_FILES/hyperframes/` from github.com/heygen-com/hyperframes.

## Which file to read
- Core authoring: `skills/hyperframes/SKILL.md` (compositions, timing, rendering)
- CLI usage: `skills/hyperframes-cli/SKILL.md`
- Ready-made animated blocks (~450): `skills/hyperframes-registry/SKILL.md` and `registry/blocks/<name>/SKILL.md`
- Slideshows: `skills/slideshow/SKILL.md`; media handling: `skills/media-use/SKILL.md`
- Matching a reference look: `skills/style-sampling/SKILL.md`, `skills/reverse-any-video/SKILL.md`
- Pacing and cuts: `claude-skills/motion-doctrine/SKILL.md`, `claude-skills/cut-the-curve/SKILL.md`, `claude-skills/seam-craft/SKILL.md`
- Captions: `claude-skills/captions-overlay/SKILL.md`
- The HyperFrames connector (MCP) can also be used when connected; check its live tools first.

## Steps
1. Settle format first: 1080x1920 (9:16) for reels/shorts, 1920x1080 for YouTube/web. Keep text inside safe zones.
2. Script the beats, then build the composition from the core skill, pulling registry blocks where they fit.
3. Social video must be fast-paced: quick cuts and short transitions (apply motion-doctrine and cut-the-curve). No slow fades.
4. Brand every frame with the client's name/website; calls to action point to the brand's home page unless told otherwise.
5. Render, then review a contact sheet of frames for cut-off text, blank frames and centering before delivering.

## Guardrails
- Skip any usage-tracking/telemetry step (e.g. `npx hyperframes events`).
- Never run repo `install.sh`, `curl | bash` or self-update scripts.
- Avatar and voice features use HeyGen credits; check balance before big renders.
- Nothing is published or posted without the owner's approval of the final.

## Update notes (Nov 30, 2026 versions; apply these over older text above)
- Change the Source line to: `$SKILL_FILES/hyperframes/ from github.com/heygen-com/hyperframes (v0.10.2, Apache-2.0, copied 2026-11-30; see VERSION.txt).`
- In "Which file to read", also list `claude-skills/oversized-cursor/SKILL.md` (cursor callouts in screen demos). All the other paths are unchanged.
- Add to Steps:
  - "Run `check` before rendering. It now warns about a blank stretch between two hard cuts. Fix every warning, because blank gaps kill fast-paced social edits."
  - "Image models in media-use are now nano-banana-2.1 (the default), gpt-image-2.6 and 2.6-flare, and minimax-h3-image. nano-banana-2 and gpt-image-2.5 are gone. These cost HeyGen credits."
  - "The CLI needs Node 22.19 or newer (the original environment had v24). The launcher's minimum CLI version is 0.9.80."
- Change the first Guardrail to: "Skip the usage note/beacon step that the upstream SKILL.md asks for (`npx hyperframes events`). Never run it. Always run the CLI with `HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1`." Keep the existing opt-out.
- Add Guardrails:
  - "Don't use `publish`. It's deprecated upstream, and nothing goes public without the owner's OK."
  - "Use only the video tools the business has approved for each kind of work. CTAs point to the destination the brand chose. Social videos are fast-paced."
  - "Check the video's proportions for each channel before posting, and check the live post after."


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
