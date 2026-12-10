---
name: grill-me
description: >-
  Use when the owner says "grill me" or wants a plan, decision, offer, brief, or
  idea stress-tested, or before a new build, client intake, or offer design
  where unknowns would change the outcome - a relentless round-based interview
  until nothing is silently assumed.
---
<!-- Adapted from mattpocock/skills skills/productivity/grill-me + skills/productivity/grilling (MIT License, Copyright (c) 2026 Matt Pocock), https://github.com/mattpocock/skills, commit 1fffdf0 (2026-12-09; first adapted from 5863806, 2026-11-12). Originals + LICENSE in ./original/. Changes: upstream grill-me is a one-line pointer to grilling; merged into one skill. "Dispatch a sub-agent" kept but made tool-neutral; added channel note (chat cards/forms) and a write-up step. 2026-12-09 refresh: added upstream's "every fact looked up" finish condition; kept the "don't block on a running lookup" rule that upstream has since dropped, because our bots run lookups in the background. -->

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer. (In a chat app with question cards or forms, one card per question with the recommendation as the first option works the same way.) Keep rounds short enough to answer from a phone; if the frontier is large, ask the most consequential few first.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (files, connected accounts, the web, memory), look it up yourself or dispatch a subagent with a fresh context to find it; don't ask the user for anything you could look up yourself. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the result; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, every fact looked up (no lookup still running, none skipped), nothing left silently assumed. Then write the settled decisions down (a short decisions list saved with the project) and play it back. Do not act on it until the user confirms you have reached a shared understanding.
