---
name: diagram-design
description: >-
  Use when a blog post, AEO page, social post, proposal or client report needs a
  branded diagram or chart: funnel, pyramid, timeline, steps, process,
  flowchart, customer journey, service blueprint, quadrant, Venn, Sankey,
  flywheel, org chart, bar, line, waterfall and more, as self-contained HTML+SVG
  exported to PNG, SVG or PDF.
---
# Diagram Design (MIT, Cathryn Lavery / LittleMight)

Source: `$SKILL_FILES/diagram-design/skills/diagram-design/` (plugin v2.6.194, commit bba73a8, copied 2026-12-07). Read `SKILL.md` there and follow it. Load `references/` lazily: the `type-*.md` file for the chosen chart, plus `style-guide.md`, `onboarding.md`, `profiles.md`, `output-spec.md` and `export.md` as needed. Templates are in `assets/`, and the local scripts (`export_png.py`, `export_svg.py`, `export_pdf.py`, `self_check.py`, `verify_geometry.py`, and the draw.io/Mermaid/Excalidraw/PlantUML importers) are in `scripts/`.

## Steps
1. Pick the semantic pattern, then the visual type (its section 3). Prefer one clear diagram over a decorative one.
2. Brand: use a saved profile in `~/.diagram-design/profiles/` (one per client, plus one for your own brand). If there isn't one, run onboarding from the client's own site with one polite fetch of a few pages, or from their brand files. Don't edit the repo's `style-guide.md`. Brand colors and logos come from the client, never invented.
3. Content: every number, percentage or step must come from the brief or a real source (GA4, Search Console, Google Ads, the client's data). Never invent metrics to fill a chart. If data is missing, label it or leave it out.
4. Run the pre-output checklist (its section 9), `self_check.py` and `verify_geometry.py`. Check WCAG 2.2 AA contrast, and that text is readable at phone width when the image sits on a web page.
5. Export to PNG or SVG at the size the placement needs (blog inline, OG 1200×630, square or 4:5 social). Show the owner the draft before anything is published.

## Guardrails
- GitHub bug reporting is off. `scripts/report_issue.py` is deliberately not checked out, so section 13 can't run. Never file or comment on GitHub issues, and never set `DIAGRAM_DESIGN_AUTO_REPORT`. If the skill misbehaves, note it in the task report.
- Don't run its MCP server or GitHub Action (neither is checked out). Never run repo installers.
- No telemetry. The only network call is the Google Fonts link in generated files. For client-private or offline output, use the system-font option in `style-guide.md` § Font source, and `self_check.py`'s flag that fails on the Google Fonts link.
- No site changes without the owner's OK. Adding a diagram to a live page follows website-change-guard.
- Diagram text on SEO and AEO pages must be plain and accurate: no keyword stuffing, and alt text that describes the diagram.
- CTAs on your own graphics point to your chosen destination and use your brand spelling.
- For animated or video versions for social, keep fast cuts (see software-mockups and ffmpeg-video-editing).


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
