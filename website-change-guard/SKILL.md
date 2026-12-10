---
name: website-change-guard
description: >-
  Use before ANY live edit to a client website (WordPress/Elementor pages, CSS,
  schema, menus), and before resuming or retrying interrupted site work: stops
  lost work and repeated work by checking a per-site ledger of approved, done
  changes and verifying none are lost before saving.
---
# Website change guard

Purpose: never delete approved work, and never redo work that's already done. The owner's rule: never fix a site by restoring an older backup or revision.

## Files (one set per site, in the site's work folder, e.g. <project-dir>/<site>/guard/)
- `LEDGER.md` lists every approved change that is LIVE: the page id(s), what was added or changed, an exact text marker or CSS class to detect it, the approval date and words, and the date it went live. Newest first.
- `DONE.tsv` is the task log: task_id, page_id, step, status (done/verified), and timestamp. Every batch run appends here.
- `protect.json` is the machine-readable list of markers per page id (strings, classes or widget ids that must still exist after any edit), plus the global markers that every page in a group must keep.

## Before starting a task
1. Read LEDGER.md and DONE.tsv. If the task, or any page in it, is already `verified` in DONE.tsv, skip it. Don't redo it unless the owner explicitly asks for a redo.
2. If resuming after an interruption, rebuild the queue as `queue minus DONE.tsv verified`. Re-check only the last in-flight page live. Never restart from the top.
3. Read the CURRENT live content of each page (via connector or editor). Never use a backup, revision or old crawl as the starting point of an edit.

## Making the edit
4. Take a fresh backup of the current live state (label it with the date and time). Backups are for emergencies only, and restoring one needs the owner's explicit OK.
5. Apply the change as a targeted edit on top of the current content (replace only the specific widget or text). Don't regenerate or overwrite whole pages or sections that contain other approved work.

## Before saving (hard gate)
6. Diff the new content against the current live content. Every marker in protect.json for this page, plus the global markers, must still be present. If any marker is missing, STOP: don't save, and log `blocked-protect` with the missing marker.
7. Check the standing rules: titles unchanged unless approved, one H1, coupons unchanged, and the site's never-touch pages untouched.

## After saving
8. Re-read live and confirm both the new change and every protected marker are present.
9. Append `verified` to DONE.tsv. Add the change to LEDGER.md and its marker to protect.json, so the next edit protects it.
10. Report to the owner once per finished batch, not per page, and only when something changed.

## Rollback
- Roll back only the single page that failed its own verification, to the backup taken at step 4 of THIS edit, then re-check that all protected markers are present. Never roll back to an older backup.

## Platform notes: path placeholders

- `<project-dir>` is any persistent folder where you keep work files (replace it with a real path in your environment). `<skills-dir>` is the folder where these skills are installed.
