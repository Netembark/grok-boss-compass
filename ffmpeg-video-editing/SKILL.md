---
name: ffmpeg-video-editing
description: >-
  Use when editing or finishing a video file locally: cutting, trimming, 9:16
  reframe, captions/subtitles, silence removal for jump cuts, loudness
  normalizing, joining clips, thumbnails or format conversion.
---
# ffmpeg video editing (MIT)

Source: `$SKILL_FILES/ffmpeg-skill/` from github.com/kajisho5/ffmpeg-skill (v3.10.1).
Read `SKILL.md` (and `skills/ffmpeg-skill/SKILL.md`) for the 42 recipes and their scripts.
Ignore the repo's `.claude/skills/` folder (that is dev tooling for the repo itself).

## Steps
1. `ffprobe` the input first: resolution, fps, duration, audio streams.
2. Pick the matching recipe (reframe, captions, silence cut, loudnorm, concat, etc.) and run it on a copy. Never overwrite the original; write `<name>_<edit>.mp4` beside it.
3. Reels/shorts: 1080x1920, keep the speaker's face centered and all text inside safe zones. Social edits should be fast-paced with tight cuts.
4. Target loudness about -14 LUFS for social, check audio sync after cuts.
5. Verify output: ffprobe dims/duration, sample frames into a contact sheet and look at them before delivering.

## Guardrails
- Local only, no paid APIs. Don't upload or post anything without the owner's OK.

## Update notes (Nov 30, 2026 versions; apply these over older text above)
- Change the Source line to: `Source: $SKILL_FILES/ffmpeg-skill/ from github.com/kajisho5/ffmpeg-skill (v4.37.2, MIT, copied 2026-11-30).`
- Replace "Read `SKILL.md` (and `skills/ffmpeg-skill/SKILL.md`) for the 42 recipes and their scripts." with: "Read `SKILL.md` (and `skills/ffmpeg-skill/SKILL.md`) for the recipes. Scripts are in `scripts/`."
- Keep the `.claude/` ignore line, and add `.agents/` and `.codex-plugin/`. These weren't copied because they're dev-only.
- Add to Steps:
  - "Joining: `join.py` now joins with **hard cuts by default** (the old 0.5 s crossfade is gone). Keep the default for social. Only add `--transition` when a client asks, and never use slow fades on social."
  - "9:16 reframe: `fit.py --aspect 9:16 --fit crop` and, to follow a moving speaker, `--crop-path <json>`. `crop.py` is now `fit.py --rect W:H:X:Y` (the old name still works)."
  - "Text placement: the vertical-app safe zones now clear the status bar, the header and the right icon column. Caption and overlay scripts report where text landed, so check that report."
  - "Finding a moment: `scenes.py --find "word" --words words.json` finds when a word is said."
  - "Audio: a true-peak limiter, parametric EQ, pan and gain envelope are available. Still target about -14 LUFS for social with a true peak of -1 dBTP or lower."
- Add to Guardrails: "Leave the usage record off (don't set `FFMPEG_SKILL_USAGE_LOG`). Don't run `npx ffmpeg-skill setup` or `bin/install.js`." Also add: "Use only the video tools the business has approved. CTAs point to the destination the brand chose."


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
