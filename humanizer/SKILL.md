---
name: humanizer
description: >-
  Use when drafting, editing or reviewing prose (books, guidebooks, blog posts,
  scripts, emails, ads, web page copy) so it reads like a person wrote it
  without changing what it says: cut filler phrases, stock AI structures, staged
  openers, not-X-but-Y contrasts, forced triads, dash overuse, inflated claims,
  stock AI words, fake specifics and template headings. Includes the copy
  checklist, the draft, audit, final loop, and a final pass that strips
  invisible Unicode characters and AI text watermarks.
---
Adapted from github.com/blader/humanizer (MIT, (c) 2025 Siqi Chen), based on Wikipedia's "Signs of AI writing", with the phrase and structure lists from github.com/hardikpandya/stop-slop (MIT, (c) 2025 Hardik Pandya) merged in. The copy rules from github.com/miqdadbadjuber/anti-slop (MIT, skill `antislop-copywriting`, now retired) are folded in below and in `antislop-patterns.md`.
The invisible-character and AI watermark cleanup pass uses the scripts bundled in the sibling [ai-watermark-remover](../ai-watermark-remover/SKILL.md) skill (vendored from github.com/guillaumemeyer/watermarks-remover, MIT, commit `8320bad`).

# How to run
1. Read `$SKILL_FILES/humanizer/SKILL.md` in full (about 32 KB). It is the complete pattern list and rewrite method.
2. For a fast cut pass, or when the text is filler-heavy, also load the stop-slop lists as needed: `$SKILL_FILES/stop-slop/SKILL.md` (core rules + final checklist), `references/phrases.md` (filler and crutch phrases), `references/structures.md` (stock AI sentence structures) and `references/examples.md` (before/after).
3. For patterns those lists miss (copula avoidance, "serves as" and "boasts", scene-setting hypotheticals, theatrical takeaways, participial tack-ons, speculative gap-filling, colon-reveal headings, template section names, line-per-sentence posts), use `antislop-patterns.md` in this skill's folder. It has 53 patterns, each with the tell and a fix.
4. Rewrite the text so it reads like the writer, keeping every claim, number, name, quote and fact the same. Change only phrasing and structure. Never add facts.
5. Run the loop and checklist below, finish with stop-slop's final checklist, and run the invisible-character cleanup pass on any text file before delivery.
6. Ignore the repos' package, plugin and validation files; only the SKILL.md and reference files matter here.

# Draft, audit, final
1. **Draft.** Rewrite applying the patterns. It should read naturally aloud, vary sentence length, prefer specific detail and simple verbs, and keep the right register.
2. **Audit.** Answer two questions briefly: "What makes this obviously AI generated?" and "Does it state any fact, name, number, date or citation that is not in the source?" A fabrication is a defect even when it sounds more human than the vague original.
3. **Final.** Fix both answers, check for em dashes one last time, and run the invisible-character cleanup below on any written file.

# Invisible-character and AI watermark cleanup (final pass)
Run this deterministic Unicode pass after the humanizer rewrite on plain text, Markdown or HTML prose files (never on binary PDF, DOCX or image files). The scripts live in the `ai-watermark-remover` skill folder; paths below are relative to this skill's folder.
1. **Inspect** the file first:
   ```bash
   python3 ../ai-watermark-remover/scripts/inspect_text.py INPUT
   ```
   Check for zero-width spaces (U+200B), BOM (U+FEFF), word joiners (U+2060), soft hyphens (U+00AD), tag characters (U+E0000-U+E007F), private-use characters, exotic spaces, or stray bidi controls.
2. **Clean** to a new output file (never overwrite in place blindly; for mixed Markdown/HTML, verify no hits fall inside code blocks before cleaning prose):
   ```bash
   python3 ../ai-watermark-remover/scripts/clean_text.py INPUT -o OUTPUT --stats --no-normalize-spaces
   ```
   - Keeps emoji ZWJ sequences, flag tags, and skin-tone modifiers intact.
   - Leave aggressive flags (`--nfkc`, `--aggressive-homoglyphs`, `--strip-emoji-glue`, `--strip-bidi`) off unless explicitly requested, since they can alter multilingual, RTL, or emoji text.
   - Drop `--no-normalize-spaces` only when you also want non-breaking spaces (U+00A0) converted to regular spaces.
3. **Re-inspect** `OUTPUT` with `inspect_text.py` to verify zero remaining suspicious characters, and report what was removed (e.g., "removed 3 zero-width spaces").
4. **No extra paraphrase passes:** do not run extra heavy-paraphrase or back-translation passes to chase statistical watermarks. The humanizer rewrite is enough, and extra passes flatten tone and hurt SEO/marketing copy.
5. **Honest reporting:** invisible-character removal is deterministic and verifiable; never claim text is certified "undetectable" or "human-written."

# Judgment rules
- **Look for clusters, not single tells.** One em dash, one "however" or one short punchy sentence proves nothing. Em dashes plus a forced triad plus "vibrant tapestry" plus a generic conclusion is a confession.
- **Don't flag these on their own:** perfect grammar, mixed casual and formal register, plain dry prose, formal vocabulary, one transition word, curly quotes, unsourced claims, or phrases inside quotations, titles and names being discussed.
- **Leave alone when you see human signs:** specific, hard-to-fabricate detail (a real address, an odd quote), mixed feelings and unresolved tension, era-bound references, varied sentence length, genuine asides and self-corrections. Over-editing destroys these.
- **Don't over-sterilize.** Copy with no voice is as obviously machine-made as copy full of tells. When the writer supplies a voice or a sample, read it first, match its sentence lengths, vocabulary, openings and punctuation, and let it outrank these rules, except for the em dash rule below.
- **Em dashes:** replace each one in agent-written copy with a period, comma, colon or parentheses (or restructure). Also catch spaced ` — ` and ` -- ` used the same way. If the author's own sample uses them, name the character, say so, and ask whether to keep them. Don't keep or cut them silently.

# Copy checklist (run before handing back)
- No fabricated numbers, testimonials, names, dates or claims. Everything real or a labeled placeholder.
- Buzzwords ("AI powered", "seamless", "revolutionary", "cutting edge", "powerful", "effortless") and empty vocabulary replaced with specific, evidenced wording.
- No all-caps emphasis, stacked exclamation marks, or quotation marks used as emphasis.
- Every sentence names its actor: no actorless passive, no abstraction given a human verb.
- CTAs specific to the action, not "Get Started" or "Learn More".
- No forced rule of three, not-X-but-Y contrasts, staccato drama, theatrical takeaways, aphorism formulas or false ranges.
- No manufactured suspense: no deferred subjects, teaser reveals ("The result?"), self-answered questions, or hypothetical scenes standing in for a real example.
- No participial tack-ons praising the point, mic-drop closers or summary echoes.
- No chatbot openers or closers, faux-intimate reader address, audience sweeps, straw-man setups, reflexive concessions or knowledge-cutoff disclaimers.
- No temporal runway clichés ("in today's fast-paced world") and no keynote cadence (anaphora stacks, "But that's not all").
- Plain verbs and real quantities: no "serves as" or "boasts" for "is" or "has", no vague "a myriad of".
- Headings label the content: no colon-reveal titles, no "Key Takeaways" or "Final Thoughts", arguments in prose rather than bullets, sentence case in list items.
- Invisible Unicode characters and text watermarks checked and stripped on delivered text, Markdown and HTML files.
- The copy has a real voice (the author's or a chosen tone), and it sounds like a person when read aloud.

## Platform notes: path placeholders

- `$SKILL_FILES` is the folder that holds local clones of the upstream projects this skill wraps (named in its Source line). On another platform, clone the upstream repo named in the Source line and point `SKILL_FILES` at its parent folder. If you cannot get the upstream files, the guidance in this file still applies, but the helper scripts and long reference texts are not included in this repository.
- `<project-dir>` is any persistent folder where you keep work files, and `<skills-dir>` is the folder where these skills are installed.
