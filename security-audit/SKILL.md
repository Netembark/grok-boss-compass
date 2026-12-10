---
name: security-audit
description: >-
  Use for security questions, focused security reviews, or a full security audit
  of source code we own or build: static sites, WordPress child themes and
  mu-plugins, scripts, apps and APIs. Source-first and read-only; never for
  probing live or third-party sites.
---
# Security audit

Adapted from Cloudflare's security-audit skill (https://github.com/cloudflare/security-audit-skill, MIT, (c) 2025-2026 Cloudflare, Inc.). The full original instructions are `ORIGINAL-SKILL.md` in this skill's folder, with its companion guides (RECONNAISSANCE.md, HUNTING.md, ATTACK-CLASSES.md, VALIDATION-AND-REPORTING.md, WEB-PROTOCOL-AND-AUTH.md, CLIENT-SIDE.md, CLOUD-AND-DEPLOYMENT.md, SUPPLY-CHAIN-AND-RELEASE.md, AI-AND-LLM.md, DATA-ISOLATION-AND-LIFECYCLE.md, RESOURCE-EXHAUSTION-AND-AVAILABILITY.md, and others), `report-schema.json`, and the validators `validate-findings.cjs` and `validate-coverage-ledger.cjs` (run with node). Read `ORIGINAL-SKILL.md` and the relevant companions before any review.

## Two modes
- **Guidance mode (default):** answer a security question or review specific code using only the relevant parts. Don't create audit folders or run the whole workflow.
- **Full audit mode:** only when the user explicitly asks for a full, comprehensive or end-to-end audit, a pen test of a codebase, or report files. Run all six phases: reconnaissance, coverage-led hunting waves, candidate validation, structured output (findings.json validated against the schema), independent record verification, and the report (REPORT.md, FINDINGS-DETAIL.md, NEEDS-VALIDATION.md). Pick a profile (quick, standard or deep) and say which. Output goes outside the target, for example `<project-dir>/security-audits/<repo>/run-<N>/`.
- If it's unclear which mode is meant, ask one question first.

## Hard safety rules
- Read-only source inspection. Never modify the target code during the audit; describe fixes.
- Never probe deployed sites, live endpoints, client production servers, other people's systems or shared hosting. Never test availability against a live site (remember a crawl once took a client site down). A fact that needs the live environment becomes `needs_validation` with a safe plan for the owner.
- Run target code only in a proper sandbox (no network, empty environment, read-only target, resource limits). If that can't be enforced, don't execute it.
- Use dummy users, fixtures and secrets. Never print or copy real credentials or environment values.
- Don't install dependencies or spend paid API quota.

## Evidence bar
- A finding needs a lower-trust actor, an input, the control it defeats, the boundary crossed, the affected resource, and a concrete result. Missing best practices aren't findings.
- Only confirmed findings get severity (critical, high, medium, low or informational, per the anchors in ORIGINAL-SKILL.md). Severity can't exceed what was demonstrated.
- Recommend the smallest source fix at the last trusted decision point, plus a regression test.
- Never imply one run covers everything; scoped or quick runs say they're partial.

## Report to the user
In plain words: what was reviewed, the confirmed issues by severity with the fix for each, what needs validation and why, and what was out of scope. Changes to any site still need the owner's OK before they're made.

## Platform notes: path placeholders

- `<project-dir>` is any persistent folder where you keep work files (replace it with a real path in your environment). `<skills-dir>` is the folder where these skills are installed.
