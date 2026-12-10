---
name: ai-visual-prompting
description: >-
  Use when writing prompts for AI image or video generation or editing
  (your image and video generation tools, Nano Banana, GPT Image, Veo, Kling, Seedance):
  consistent characters, product shots, image edits, shot language and camera
  moves.
---
# AI visual prompting (image + video)

Credit: based on visual-skills by smixs (github.com/smixs/visual-skills), licensed CC-BY-4.0. Keep this credit line if this skill is copied or adapted.

Source: `$SKILL_FILES/visual-skills/`
- Images: `image/SKILL.md` and its reference files (per-model guides, editing, consistent characters, product photography)
- Video: `video/SKILL.md` and its references (shot language, camera movement, per-model guides)

## Steps
1. Identify the target model/tool and read that model's section; prompts differ by model.
2. Write the prompt with subject, setting, composition, lighting, lens/camera, style, and (video) motion and duration. For edits, say exactly what changes and what must stay.
3. For a recurring person or product, use reference images and the consistency technique from the guide.
4. Generate, review the result at full size for artifacts (hands, text, faces), iterate.
5. Real people only with permission; social video should feel fast-paced.

## Guardrails
- No paid image/video APIs unless the owner approves.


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
