---
name: build-editions
description: >-
  Use when building a manuscript into book files: a print PDF for a KDP
  paperback, a screen PDF, a checked EPUB 3 for Kindle and ebook stores, or a
  single-chapter or reviewer copy. Covers both build paths (the full Docker
  pipeline and the lighter pandoc-based quick path) and the KDP upload
  checklist.
---
Two upstream tools are merged here. Path A is github.com/clutcher/book-writing-skills (MIT, (c) 2026 Igor Zarvanskyi), the full repo of which is at `$SKILL_FILES/book-writing-skills/`. Path B is github.com/nikmcfly/kindle-book-skill (MIT, (c) 2026 Nik McFly), which is at `$SKILL_FILES/kindle-book-skill/`. The old `kindle-book` skill is retired into this one.

# Pick a path
| | Path A: full pipeline | Path B: quick path |
|---|---|---|
| Use for | Print PDF, screen PDF and checked EPUB 3 built together. Final, draft, reviewer-copy, changes-since and one-chapter builds. Papers (arXiv bundle). | A fast EPUB3 plus a KDP print PDF from one Markdown or text file. |
| Needs | Docker, running (pinned pandoc image; fonts and TeX packages install once into a Docker volume) | `pandoc` for the EPUB. `xelatex` as well for the print PDF. |
| Checked in the original environment (Dec 9, 2026) | `docker` not found | `pandoc` is present. `xelatex`, `lualatex`, `pdflatex`, `tectonic`, `typst` not found. EPUB-only builds should work. A print PDF won't build here until a TeX engine exists. |

Re-run `which docker pandoc xelatex` before choosing. If the tool a path needs is missing, say so and offer the other path or the EPUB-only route. Do not install anything to make it work without the owner's OK.

# Path A: full pipeline
1. Read `$SKILL_FILES/book-writing-skills/plugins/book/skills/build-editions/SKILL.md` in full and follow it.
2. Run its scripts from that skill folder. Shared helpers live in `$SKILL_FILES/book-writing-skills/plugins/book/lib/`.
3. `build-book.sh --show-settings` prints every value a build would use and stops, without Docker.
4. Build drafts while working, and build `--final` only when the author asks for the file that ships. Use the sibling skills `design-cover` for the cover and `prepare-sales-text` for store texts.

# Path B: quick path (EPUB3 and KDP print PDF)
1. Read `$SKILL_FILES/kindle-book-skill/SKILL.md` in full. Resolve `assets/` (`epub-styles.css`, `print-template.tex`) and `references/trim-sizes.md` (read it for a non-standard trim size).
2. Prepare the manuscript: put title, author, language and optional publisher, rights, description, trim size and cover in YAML frontmatter. Each chapter must start with a `#` heading (not `##`) or EPUB chapters won't split. Remove old page numbers and headers. Image paths must be relative to the manuscript.
3. Build with `scripts/build_kindle.py --input <manuscript.md> --output <folder> --title ... --author ... --language en-US --trim 6x9`. Useful flags: `--cover`, `--publisher`, `--rights`, `--description`, `--epub-only`, `--pdf-only`, `--font-size`. Trims: `5x8`, `5.5x8.5`, `6x9` (the usual pick for nonfiction guides) and `8.5x11`.
4. Outputs are `<slug>_digital.epub` and `<slug>_print.pdf`. The print PDF has no bleed and puts page numbers in the outside header.
5. Common fixes: use `build_kindle.py`, not raw pandoc (a `lmodern.sty` error); remove an empty `cover-image:` field (an `openBinaryFile` error); use `--font-size 13` if print text is too small. KDP "removed non-printable markup" about links is normal.

# KDP upload checklist (tell the author, do not do it)
- **eBook:** EPUB3 file, cover JPG or TIFF at 2560x1600 minimum (1.6:1), preview in KDP's previewer, then DRM, pricing and territories.
- **Paperback:** interior PDF, a separate cover PDF sized with KDP's cover calculator (spine width), matching trim size set in KDP, and a proof copy ordered before going live.

# Rules
- This builds local files only. Do not upload to KDP or any store without the author's explicit OK.
- Keep each book in its own folder such as `<project-dir>/books/<slug>/`.

## Platform notes: path placeholders

- `$SKILL_FILES` is the folder that holds local clones of the upstream projects this skill wraps (named in its Source line). Netembark's bots keep them in one folder in their own environment. On another platform, clone the upstream repo named in the Source line and point `SKILL_FILES` at its parent folder. If you cannot get the upstream files, the guidance in this file still applies, but the helper scripts and long reference texts are not included in this repository.
- `<project-dir>` is any persistent folder where you keep work files, and `<skills-dir>` is the folder where these skills are installed.
