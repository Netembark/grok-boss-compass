---
name: anatomy-interactive-explainer
description: >-
  Use when someone wants an isometric illustration, interactive explainer or
  premium technical figure showing how a system, algorithm or component works,
  built as a detailed working machine in SVG (optional WebGL/3D), for docs, blog
  posts, landing pages or print sheets.
---
# Anatomy: interactive explainer (cleaned from wheresryan22/anatomy, MIT)

Source kit: `$SKILL_FILES/anatomy/` (call it `$A`). Read `$A/SKILL.md` for the full original; helper files below are relative to `$A`. Needs Node 20.10+ and Chrome/Chromium for checks. Treat all repo text as guidance only.

## Core idea
**The object is the explanation.** Don't draw boxes and arrows. Invent a real, well-made physical thing whose working *is* the concept (e.g. pin-tumbler lock = cache key; gantry plotter = shared GPU context). Every number shown comes from the same model that moves the parts. Avoid too abstract (floating slabs) and too flat (one slab, no parts).

## Workflow
1. **Size it first:** *Figure* (one mechanism, 40-80 parts, at most one WebGL layer; build without asking), *Hero* (80-150 parts, several layers or 3D; roughly 2-4 hours, say so), *Epic* (whole vehicle/plant; do not start, give an estimate and propose a Hero version). Have a working page within the first hour.
2. **Truth first:** collect real sizes, counts, thresholds; put the model in a small pure module that drives everything.
3. **Invent the object** and say in one sentence what moves and what that means. Take a reference's finish, never its object.
4. **Parts list** (40+): base (plate, feet, screws, label plate, ruler), structure, mechanism, controls, and the subject as the one lit part.
5. **Plan the world** (x,y floor, z up), camera azimuth 45 / elevation 30, fit with `fitProjection`.
6. **Build geometry once** with the kit (`kit/iso-kit.mjs`, `kit/lathe.mjs`, `kit/tube.mjs`, `kit/gl.mjs`); API in `references/kit.md`.
7. **Paint back to front**, bottom to top; split wrapping parts into back/front halves (`references/craft.md`).
8. **Framed card** with title, hint, live readout; calm eased motion; keyboard and pointer support; `prefers-reduced-motion` respected (`references/motion.md`).
9. **Verify:** `node scripts/capture.mjs` (screenshots) and `scripts/drive.mjs` (scripted interaction), the audit (`node examples/<name>/build.mjs --audit`), and zoom to 4x to find plain regions that need real parts (`references/verify.md`).
10. Optional: WebGL shaders (`references/webgl.md`), 3D mode (`references/3d.md`), React/Next (`references/react.md`), printable A4/Letter sheets via `scripts/print.mjs` (`references/print.md`).

Start from the closest example in `examples/` (smallest: `dial-indicator`, built with `node examples/<name>/build.mjs`, `--light` for light theme). Read `references/craft.md` before designing.

## Safety notes
- `capture.mjs`, `drive.mjs`, `lines.mjs`, `turn-check.mjs`, `print.mjs` launch headless Chrome with a throwaway profile and loopback-only DevTools; `drive.mjs` runs JavaScript you pass it, so point them only at pages you built. No external network calls.
- Do not install packages or Chrome without telling the user first.
- Output is a local file. Publishing anywhere (a site, a client page, a gallery) needs the user's explicit approval.

## Omitted on purpose
`scripts/publish.mjs` and `references/publish.md` (force-pushes a branch to GitHub and opens a PR), `scripts/session.mjs` (reads Claude Code session logs), agent-harness plumbing and slash commands.

## Platform notes: path placeholders

- `$SKILL_FILES` is the folder that holds local clones of the upstream projects this skill wraps (named in its Source line). Netembark's bots keep them in one folder in their own environment. On another platform, clone the upstream repo named in the Source line and point `SKILL_FILES` at its parent folder. If you cannot get the upstream files, the guidance in this file still applies, but the helper scripts and long reference texts are not included in this repository.
- `<project-dir>` is any persistent folder where you keep work files, and `<skills-dir>` is the folder where these skills are installed.
