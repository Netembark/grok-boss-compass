---
name: hallmark
description: >-
  Use when building or redesigning a website, landing page or new page so it
  looks designed rather than AI-generated, or to lint existing HTML/CSS for
  generic AI-design tells.
---
# Hallmark design skill (MIT)

Source: `/home/box/skill-files/hallmark/`, from github.com/Nutlope/hallmark (skill v2.0.0, added Dec 8, 2026).
Start with `SKILL.md` there. It sets a floor of rules that always apply (tokens for every colour and font, no `transition: all`, `overflow-x: clip`, focus-visible on everything, and more). Deeper guides are in `references/`, such as `layout.md`, `responsive.md`, `fonts.md`, `gates.md`, `review-hero.md`, `review-finish.md` and `redesign.md`, with themes in `references/themes/`.

## Steps
1. **New builds:** read SKILL.md and follow The Floor plus the direction flow it describes. On an existing client design, use it only when asked to redesign, and keep the brand's real fonts, colours and content (see `references/brand-truth.md`).
2. **Lint check:** run `node /home/box/skill-files/hallmark/scripts/sloplint.mjs <file-or-dir>`. Options include `--genre`, `--scope page`, `--json` and `--render --url <url>` for a rendered check. Fix what it flags.
3. Pair it with impeccable-design-review for the critique and audit pass, and with ui-spacing for the phone and desktop spacing check.

## Don't
- Don't run `install.mjs` or `install-hook.mjs`. They change other tools' settings.
- Don't use the comp or image step (`imagegen.mjs`). It needs a paid TOGETHER_API_KEY, and we leave it unset.
