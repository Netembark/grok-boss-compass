---
name: cross-model-build-loop
description: >-
  Use on bigger coding or website builds (new tools, apps, landing pages,
  integrations) to have one model plan and build while a different model reviews
  the plan and inspects the result, so whoever built it never grades it. Adapted
  from the MIT claudex-loop method.
---
# Cross-model build loop

Method adapted from github.com/chaseai-yt/claudex-loop (MIT). Don't install its scripts; it expects Claude Code plus Codex. Use whatever two different models are available. For example, the default coding tool builds and a second, different model reviews.

## Steps
1. **Recon.** Read the existing code, site and docs, or research assumptions for a new build. Write an assumptions list with sources.
2. **Requirements.** Settle decisions that change the outcome. Batch any questions for the owner. Write PLAN.md with observable acceptance criteria and a proof command or check (for example tests, a build, an axe scan or screenshots).
3. **Plan review.** Give PLAN.md and the relevant code to a different model, read-only. It returns evidence-backed findings and a verdict: APPROVED, REVISE or BLOCKED. Decide on each finding, update the plan, and re-review. Stop at 5 rounds or a verdict. Never treat an empty or failed review as approval.
4. **Build.** One model builds from the approved plan. A plan change after approval needs a fresh review.
5. **Proof checks.** Run the agreed checks yourself instead of trusting the builder's report.
6. **Inspection.** A fresh session of the other model inspects the final changes against the plan. Do at most 2 fix rounds. Any fix written by the coordinator gets inspected again.
7. **Log.** Keep PLAN-REVIEW-LOG.md with findings, decisions, which model wrote and reviewed each part, the proof results and any remaining doubts.
8. **Present.** Show the owner the diff or screenshots plus the open findings.

## Guardrails
- A request to review a plan does not authorize building it.
- Nothing goes live, gets published or touches a client account without the owner's approval. Live site edits follow the site's change-guard process.
- Zero findings is a valid outcome. A long findings list is not a quality score.
- Keep reviewers read-only, and never give them credentials.
