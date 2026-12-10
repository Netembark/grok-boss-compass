---
name: verification-before-completion
description: Use when about to say any work is done, fixed, live, sent, scheduled, or passing (site edits, ad changes, posts, files, code, a subagent's report) - requires fresh evidence checked in this turn before any success claim; evidence before assertions, always.
---
<!-- Adapted from obra/superpowers skills/verification-before-completion (MIT License, Copyright (c) 2025 Jesse Vincent), https://github.com/obra/superpowers, commit 22f0b46 (2026-11-03). Original + LICENSE in ./original/. Changes: generalized from code/tests/commits to all agency work; added non-code evidence table; removed nothing of the core rule. -->

# Verification Before Completion

## Overview
**Core principle:** Evidence before claims, always.
**Violating the letter of this rule is violating the spirit of this rule.**

## The Iron Law
```
NO COMPLETION CLAIMS WITHOUT FRESH VERIFICATION EVIDENCE
```
If you haven't run the check in this turn, you cannot claim it passes.

## The Gate Function
```
BEFORE claiming any status or expressing satisfaction:
1. IDENTIFY: What check proves this claim? (command, live page load, API readback, screenshot, file open)
2. RUN: Execute the FULL check (fresh, complete)
3. READ: Full output / page / readback; count failures and missing items
4. VERIFY: Does it confirm the claim?
   - If NO: State actual status with evidence
   - If YES: State claim WITH evidence (link, ID, readback value, screenshot)
5. ONLY THEN: Make the claim
Skip any step = lying, not verifying
```

## Common Failures
| Claim | Requires | Not Sufficient |
|---|---|---|
| Page edit is live | Fresh load of the public URL (cache-busted) shows the change; ledger updated | Editor said "saved", preview looked right |
| Schema/SEO fix done | Validator or page source shows it on the live URL | Plugin setting changed |
| Ad/campaign change made | API or UI readback of the exact IDs and statuses (e.g. PAUSED) | Mutation returned 200, "should be paused" |
| Post scheduled/published | The platform's queue or live post shows the right time (ET), media, proportions | Scheduler call succeeded |
| Email/draft ready | Draft opened and read back (recipients, subject, body, attachment) | "Draft created" |
| File delivered | File opened/rendered (PDF pages, XLSX formulas, image viewed) | File exists |
| Tests/build pass | Command output: 0 failures / exit 0 | Previous run, "should pass" |
| Bug fixed | Original symptom re-tested and gone | Code changed, assumed fixed |
| Subagent completed | Independent check of its output (diff, live page, readback) | Agent reports "success" |
| Requirements met | Line-by-line checklist against the request | Most items done |

## Red Flags - STOP
- Using "should", "probably", "seems to", "looks like"
- Expressing satisfaction before verification ("Great!", "Done!", "All set!")
- About to report done to the owner, a client, or another bot without verification
- Trusting a subagent's or connector's success message
- Relying on partial verification (checked 3 of 12 pages)
- Thinking "just this once"
- **ANY wording implying success without having run verification**

## Rationalization Prevention
| Excuse | Reality |
|---|---|
| "Should work now" | RUN the check |
| "I'm confident" | Confidence ≠ evidence |
| "Just this once" | No exceptions |
| "The tool returned success" | Read back the actual state |
| "Agent said success" | Verify independently |
| "Partial check is enough" | Partial proves nothing; say what was and wasn't checked |
| "Different words so rule doesn't apply" | Spirit over letter |

## Key Patterns
```
✅ [Load live URL] [See: new H1 present on desktop + mobile] "Live and verified at <url>"
❌ "Updated the page, should be live"
✅ [Readback: ad group 123 → 15 ads, all PAUSED] "Created 15 paused ads (IDs ...)"
❌ "Ads created"
✅ Re-read the request → checklist → verify each → report gaps or completion
❌ "Main parts done, finished"
```
For code: write → run (pass) → revert fix → run (MUST FAIL) → restore → run (pass) proves a regression test.

## When To Apply
ALWAYS before any success/completion claim or positive statement about work state, before moving to the next task, before reporting to the owner or another agent, and after delegating. When something can't be verified (no access, auth blocked), say exactly that instead of claiming done.
