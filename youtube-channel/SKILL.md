---
name: youtube-channel
description: >-
  Use for any YouTube work: scripting a video and scoring its hook, writing or
  checking a title and thumbnail, video SEO (description, tags, chapters),
  finding Shorts inside a long video, edit lists from a transcript, reading a
  retention export, comment replies, an upload plan, finding outlier videos in a
  niche, or a full channel audit.
---
# YouTube channel toolkit

Adapted from youtube-agent-skill by Jake Schincariol (https://github.com/jakeschincariol/youtube-agent-skill, MIT). It's eleven modes plus six dependency-free Python tools, all in this skill's folder under `modes/<name>/`. Pick the mode that fits, read its `SKILL.md` in full, and follow it.

| mode | use it for |
| --- | --- |
| `yt-script` | An idea into a script: 5 hooks from 21 formulas (`hooks.json`), scored with `python3 modes/yt-script/hookscore.py --hook "..."`, then the spoken script with retention beats |
| `yt-package` | Title and thumbnail as one pairing, linted with `python3 modes/yt-package/title.py --title "..." --thumb "..."` |
| `yt-seo` | Description, worthwhile tags, and the 3 queries the video should win |
| `yt-chapters` | Chapters from a transcript, validated with `python3 modes/yt-chapters/chapters.py transcript.srt` |
| `yt-shorts` | Shorts already inside a long video, each with a new first line |
| `yt-edit` | A transcript into an edit decision list (dead air, filler, retakes) with `python3 modes/yt-edit/deadair.py transcript.srt` |
| `yt-retention` | A Studio retention CSV read with `python3 modes/yt-retention/retention.py retention.csv` (hook leak, cliffs, what to change) |
| `yt-comment` | Comments triaged into four piles, with replies drafted in the channel's voice and a pin pick |
| `yt-plan` | A week or month of uploads that fits the hours available |
| `yt-viral` | What's working in a niche, ranked by multiple over each channel's own median (`modes/yt-viral/swipe.py`). Use TubeAlfred or public data to collect it |
| `yt-audit` | A whole-channel audit ending in ONE fix |

## Voice
Every mode reads a voice file. The template is `templates/voice.md`. Keep one voice file per channel in `<project-dir>/youtube/voice/<channel>.md` (for example `my-channel.md`), filled in from the channel's own videos. Write it before first use.

## Rules
- These modes write; nothing gets published, uploaded or replied to without the owner's explicit OK. Comment replies are drafts.
- Don't invent stats, view counts or claims. Pull real numbers from YouTube Studio, TubeAlfred or the owner's exports.
- Follow the owner's standing preferences for each channel's videos, such as pacing, CTAs and branding.

## Platform notes: path placeholders

- `<project-dir>` is any persistent folder where you keep work files (replace it with a real path in your environment). `<skills-dir>` is the folder where these skills are installed.
