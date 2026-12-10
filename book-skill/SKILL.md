---
name: book-skill
description: >-
  Use when turning a topic into a designed, illustration-ready, Typst-set PDF
  book (cover, table of contents, chapter art, infographics, layout, and a
  fact-check pass), when generating chapter illustrations and a print layout for
  a manuscript that already exists, or when planning and directing book
  illustration (style, character design, color, composition, print specs).
---
Adapted from github.com/chesley-veko/book_skill (MIT, (c) 2026 songhuichen7); full files at `$SKILL_FILES/book_skill/`. The illustration direction section merges the retired `book-illustrator` skill, adapted from github.com/jamesrochabrun/skills (MIT, (c) 2025 James Rochabrun), staged at `$SKILL_FILES/jamesrochabrun-skills/skills/book-illustrator/`.

# How to run (designed PDF book)
1. Read `$SKILL_FILES/book_skill/SKILL.md` in full and follow it. The upstream instructions are largely in Chinese; follow the workflow, not a language requirement for the manuscript.
2. Resolve `references/` (start with `pipeline.md`, then `template-api.md`, `illustrations.md` and `diagrams.md`), `styles/` and `scripts/` inside that folder.
3. Layout is Typst (`scripts/build_book.py --project <folder> --style <style>`). The original environment had no `typst` binary as of Dec 9, 2026, so say so before promising a PDF. Illustration scripts call a local `codex exec` image generator if present. If it isn't available, skip image generation or use a tool the author has approved, and say so.

# Illustration direction (merged from book-illustrator)
Use this for briefs, palettes, character sheets and art direction, before any image is generated.
1. Read `$SKILL_FILES/jamesrochabrun-skills/skills/book-illustrator/SKILL.md`. Load its `references/color_theory.md`, `character_design.md`, `composition.md` and `illustration_styles.md` as needed.
2. Its focus is children's books (ages 0-12). For a business guidebook, take the layout, color and composition guidance and skip the juvenile style defaults.
3. For each book, write one short art brief first: audience, style, palette, how chapter art repeats, print and digital specs. Keep character and style consistent across pages, and get the author's OK before generating the full set.

# Notes for this setup
- Example and demo images were not copied. Start from a new project folder such as `<project-dir>/books/<slug>/`.
- Do not invent facts or quotes in the fact-check pass. Do not publish or upload the PDF, artwork or a cover without the author's explicit OK.
- Overlaps with book-writer and book-genesis on drafting: prefer those for English guidebook prose, and this skill for designed PDF layout and chapter art. For KDP files from a finished manuscript, use build-editions.

## Platform notes: path placeholders

- `$SKILL_FILES` is the folder that holds local clones of the upstream projects this skill wraps (named in its Source line). Netembark's bots keep them in one folder in their own environment. On another platform, clone the upstream repo named in the Source line and point `SKILL_FILES` at its parent folder. If you cannot get the upstream files, the guidance in this file still applies, but the helper scripts and long reference texts are not included in this repository.
- `<project-dir>` is any persistent folder where you keep work files, and `<skills-dir>` is the folder where these skills are installed.
