---
name: book-writer
description: >-
  Use for writing a book or any long-form manuscript (fiction, non-fiction,
  business, children's): starting a new book, outlining, drafting or revising
  chapters, keeping a book memory bank for continuity, compiling the manuscript,
  blurbs and query letters.
---
Adapted from github.com/kshanxs/book-writer-skill (MIT, (c) 2026 Shubhanshu Shukla).

# How to run
1. Read `UPSTREAM-SKILL.md` in this skill's folder in full. It is the complete workflow: initialization (Story Forge), writing and outlining, compilation, memory updating, chapter review, continuity check, parallel drafting, completion, spinoffs, and chapter titles guide.
2. Its `references/` and `assets/book-memory-bank/` paths resolve inside this skill's folder. Load reference files lazily, as its Context Efficiency Rule says, and no more than 3–4 at once.
3. Put each book project in its own workspace folder, such as `<project-dir>/books/<slug>/`, and copy `assets/book-memory-bank/` there at initialization.
4. Skip the upstream step that offers to install the research-dojo and calligraph-sensei companions with npx unless the user asks for them. For non-fiction, verify facts with web research instead.
5. Compile with `assets/book-memory-bank/Production/Scripts/combine_chapters.sh`, then `generate_docx.sh` (needs pandoc).
6. Ask the Story Forge questions one at a time. Draft prose chapters sequentially. Show the author drafts for review, and never publish or submit anything without their explicit OK.

## Platform notes: path placeholders

- `<project-dir>` is any persistent folder where you keep work files (replace it with a real path in your environment). `<skills-dir>` is the folder where these skills are installed.
