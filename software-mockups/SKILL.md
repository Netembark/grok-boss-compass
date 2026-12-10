---
name: software-mockups
description: >-
  Use for website-launch and case-study visuals of a client site: the site in
  accurate phone, tablet or laptop frames, realistic "photographed" device shots
  with real depth of field, and short fast-cut product films (MP4) of the site
  for social, case studies and launch posts.
---
# Software mockups (MIT, ibelick/skills: device-frames + photographing-software + filming-software)

Source: `$SKILL_FILES/ibelick-skills/skills/` (commit aa3806d of 2026-12-04, MIT; the repo was created 2026-11-30, so treat it as young and re-read it before relying on a detail). These are instruction-only skills, with no scripts and no API keys. Read the one that fits:
- `device-frames/SKILL.md`: flat device frames (outlines, screen sizes, corners, notches) for a screenshot in a phone or laptop.
- `photographing-software/SKILL.md`: a photo-real device shot (capture the page, screen texture, 3D device and room, depth blur).
- `filming-software/SKILL.md`: a product film of the site, made of moving shots joined by hard cuts and rendered frame by frame to MP4 with ffmpeg.

## Steps
1. Capture only pages that are live and approved, or staging that the owner approved for showing. Use headless Chrome at 390px for phone and 1440px for desktop, with one polite load per page and no crawling.
2. Frames and photos: follow the skill. For photographing-software, the 3D route needs a WebGL renderer such as three.js. Ask the owner before adding three.js or any other new dependency; if he declines, say so and use device-frames instead of faking depth of field. HDRI room photos from Poly Haven are CC0. Use 1k or 2k files, not 4k, and keep downloads in a temporary folder.
3. Films for social use fast cuts: 1080×1920 (Reels, Shorts, TikTok) or 1080×1350 (feed), 15–30 s, every cut changing scale or angle, and no slow full-screen push-ins. Use 1920×1080 for site and case-study embeds. Encode with ffmpeg (see ffmpeg-video-editing), then review it with video-design-review before showing the owner.
4. Show the owner the draft. Nothing is posted or uploaded without his OK, and YouTube uploads need specific approval.

## Guardrails
- No site changes to make a mockup look better. Mock up what's live, and design fixes go through the normal site-change process.
- Never invent metrics or results in captions or overlays (no fake "+300% leads"). Use only real, sourced numbers.
- On-screen CTAs for your own pieces point to your chosen destination and use your brand spelling. Respect client confidentiality: clients who have not agreed to be named stay anonymous, under a generic description.
- Device outlines are for illustration. Don't use Apple logos or trademarks as the subject of client ads.
- Only device-frames, photographing-software and filming-software are checked out from this repo. Don't fetch or run its other skills (session-reels has a local server and export code).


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
