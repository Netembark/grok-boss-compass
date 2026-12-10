---
name: video-design-review
description: >-
  Use when planning the look of a video (color, type, layout, pacing) and
  reviewing a render frame by frame, or when turning a website walkthrough into
  a screen-recorded video clip.
---
# Video design and screen recording (MIT)

Source: `/home/box/skill-files/claude-code-video-toolkit/.claude/skills/` from github.com/digitalsamba/claude-code-video-toolkit.
- `video-design/SKILL.md`: color, typography, layout and pacing rules, plus the contact-sheet review of a finished render.
- `playwright-recording/SKILL.md`: scripted browser walkthroughs recorded to video.

## Steps
1. Before building, set the palette, type and layout from video-design, using client branding.
2. After rendering (HyperFrames, HeyGen, ffmpeg), make a contact sheet and review: text legible and in safe zones, face centered on vertical, no blank frames, fast pacing for social.
3. For site walkthroughs, use playwright-recording on public or staging pages only; never record logged-in client admin screens with private data.

## Guardrails
- Only these two skills are used; the toolkit's other skills need paid APIs and are out of scope.
