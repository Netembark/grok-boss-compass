---
name: to-questionnaire
description: >-
  Use when a decision or task needs facts only someone else holds (a client, a
  vendor, a teammate, the owner) - e.g. intake details, account access, tracking
  setup, brand or offer details - to turn the gaps into a short, ordered
  questionnaire they can fill in async or walk through on a call.
---
<!-- Adapted from mattpocock/skills skills/productivity/to-questionnaire (MIT License, Copyright (c) 2026 Matt Pocock), https://github.com/mattpocock/skills, commit 1fffdf0 (2026-12-09). Original + LICENSE in ./original/. Changes: saves to <project-dir>/questionnaires/ instead of the current folder; made model-invocable with a when-to-use description (upstream is user-invoked only); added date, look-it-up-first and no-send/approval steps; engineering example replaced with a neutral one; dropped the Codex `agents/openai.yaml` metadata. -->

Turn something the user can't answer alone into a **questionnaire**: a Markdown document they hand to one person to fill in async, or fill out together over a meeting. The recipient holds knowledge the user lacks; the questionnaire pulls it out of them.

**Grill the send, not the subject.** Interview the user only about the _send_, which they can always answer: who it goes to, and what they need back. The questions in the document then target the **gap** between what the recipient knows and what the user needs.

1. **Who is it going to?** Ask, in one exchange, the recipient's role, expertise, and relationship to the user. This fixes the questionnaire's tone and how much context it must carry. Done when you know who the recipient is and what they know that the user doesn't.

2. **What do you need back?** Ask, in one exchange, the specific decisions or facts the user can't resolve alone and needs from this person. Done when you have a concrete list of what the user must walk away able to do or decide.

3. **Cut what you can look up.** Before drafting, check the facts you can find yourself (existing notes, files, connected accounts, the public website, memory). Drop any question those already answer, so the recipient only gets questions only they can answer. Done when every remaining question needs the recipient.

4. **Write the questionnaire.** Draft questions aimed at the gap from steps 1-3, following the Document structure below. Save it to `<project-dir>/questionnaires/<YYYY-MM-DD>-<slug>.md` (create the folder if missing; slug from the recipient and topic) and report the path. Done when the file exists and every item the user named in step 2 is covered by a question.

5. **Stop before sending.** Do not email, message, or share the questionnaire yourself. Hand the file back; sending it to the recipient needs the owner's explicit OK for that recipient and that text. When answers come back, save them next to the questionnaire and summarise what was decided and what is still open.

## Document structure

Frame the document as a **discovery questionnaire**: the user lacks context, the recipient holds it. Order questions most-important-first, since async means you may only get one pass, and group them under `##` headings by theme once there are more than a handful. Write it using the template below.

<questionnaire-template>

# <Questionnaire title>

**Purpose:** why this questionnaire exists and the decision riding on it.

**From:** <the user>, **To:** <the recipient>, **How your answers will be used:** <where they go>

## Context

One paragraph orienting a recipient who wasn't in the user's head. Enough to answer well, not a page.

## How to answer

Deadline and rough effort. Partial answers and "I don't know" are useful: flag anything you're unsure of rather than skipping it.

## <Theme heading>

One `##` section per theme. Under each, its questions, most-important-first. Every question is one idea, never compound, with an answer stub directly beneath, and a one-line _why this matters_ only where the question could be misread or invite a throwaway answer.

<question-example>
### Which action counts as a successful result for you: a call, a form submission, or a booked appointment?

_Why this matters: it decides what we measure and optimise toward from day one._

>
</question-example>

## Anything else?

A closing catch-all: anything we didn't ask that we should know?

</questionnaire-template>

Never ask the recipient for passwords, API keys, or payment card numbers in the questionnaire; ask them to grant access through the platform's own sharing instead.

## Platform notes: path placeholders

- `<project-dir>` is any persistent folder where you keep work files (replace it with a real path in your environment). `<skills-dir>` is the folder where these skills are installed.
