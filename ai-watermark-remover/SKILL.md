---
name: ai-watermark-remover
description: Use when written content (blog posts, web copy, ads, emails, scripts, books, Markdown or HTML files) needs a final check for hidden Unicode characters or invisible AI text watermarks before delivery or publishing. Inspects and strips zero-width spaces, BOM, word joiners, soft hyphens, tag characters, private-use characters, stray control and bidi characters, and exotic spaces, while keeping emoji sequences intact, then verifies that no hidden characters remain.
---
Scripts (`scripts/common.py`, `scripts/text_unicode.py`, `scripts/inspect_text.py`, `scripts/clean_text.py`, `scripts/score_stylometry.py`) and `LICENSE` are vendored unchanged from [github.com/guillaumemeyer/watermarks-remover](https://github.com/guillaumemeyer/watermarks-remover) (`skills/clean-user-facing-text/`, MIT, (c) 2026 Guillaume Meyer and contributors, commit `8320bad`). They use only the Python 3 standard library, so nothing needs to be installed. Keep `LICENSE` with every copy.

# AI watermark remover

AI tools and copy-paste from web pages, word processors and chat apps can leave invisible Unicode characters in text. Some of them can carry hidden markers, and they also break search, diffs, anchor links and exact string matches. This skill finds those characters and removes them deterministically, then checks the result.

It only removes **invisible characters**. It does not change wording, and it cannot detect or prove the removal of statistical (token-sampling) watermarks, which live in word choice. Use it as the last step after a style pass such as the `humanizer` skill.

Paths below are relative to this skill's folder.

## What it looks for

- Zero-width space (U+200B), byte order mark / zero-width no-break space (U+FEFF), word joiner (U+2060)
- Soft hyphen (U+00AD)
- Tag characters (U+E0000 to U+E007F), often used to hide text
- Private-use characters, stray control characters, and bidirectional overrides that are not needed
- Exotic spaces (for example thin space, figure space, ideographic space) and non-breaking spaces (U+00A0)
- Look-alike (confusable) letters, reported for review

By default, cleaning keeps characters that text needs: emoji zero-width-joiner sequences (family emoji and similar), flag tag sequences, skin-tone modifiers, variation selectors used by emoji and CJK, script joiners, and directional marks in right-to-left text.

## Workflow

Use this on plain text, Markdown or HTML files only. Never run it on binary files such as PDF, DOCX or images.

1. **Inspect** the file first:

   ```bash
   python3 scripts/inspect_text.py INPUT
   ```

   The report lists each suspicious character with its code point, name, count and position. The exit code is 1 when it finds anything to report and 0 when the file is clean. Add `--json` for machine-readable output. If the file mixes prose with code, note whether any hits fall inside fenced or inline code before cleaning.

2. **Clean** to a new output file:

   ```bash
   python3 scripts/clean_text.py INPUT -o OUTPUT --stats --no-normalize-spaces
   ```

   - `--stats` prints a JSON summary to stderr with the count of each character removed or replaced.
   - `--no-normalize-spaces` keeps non-breaking and other special spaces as they are. Drop it when those spaces should become normal spaces.
   - Use `-o OUTPUT` (or `--in-place`, which saves a `.bak` copy unless `--no-backup` is set) so the original stays available.
   - Leave the aggressive flags off unless they are explicitly requested, because they can change multilingual, right-to-left or emoji text: `--nfkc`, `--aggressive-homoglyphs`, `--strip-emoji-glue`, `--strip-bidi`.
   - Never use `--force-text` on a file that is not plain text.

3. **Verify** the output:

   ```bash
   python3 scripts/inspect_text.py OUTPUT
   ```

   Confirm that no hidden characters remain. With `--no-normalize-spaces`, informational space hits such as U+00A0 can still appear; they are reported but not hidden markers. Check that emoji, links, code blocks and formatting are unchanged, for example with `diff INPUT OUTPUT`.

4. **Report** what was removed, using the stats, for example "removed 3 zero-width spaces and 1 soft hyphen".

## Optional: style score

`inspect_text.py --stylometry INPUT` and `scripts/score_stylometry.py` add a zero-LLM estimate of how AI-like the prose style is. Treat it as a rough gauge, not a verdict. Do not add extra paraphrase or back-translation passes to chase statistical watermarks; they flatten the writer's tone and can hurt marketing and SEO copy. One normal editing pass is enough.

## Rules

- Clean only text the user owns or is authorized to process.
- Change only invisible characters. Do not rewrite wording, rename identifiers, or alter code, commands, URLs, citations or verbatim quotations.
- Invisible-character removal is deterministic and verifiable. Never claim that text is certified "undetectable" or proven "human-written".
- Keep required academic, legal, platform or regulatory disclosures.
