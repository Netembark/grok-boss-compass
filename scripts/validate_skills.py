#!/usr/bin/env python3
"""Validate every skill folder against the open Agent Skills format.

Usage:  python3 scripts/validate_skills.py [--root DIR] [--strict] [--portability]

Hard checks (a failure makes the exit code 1):
  - SKILL.md exists and starts with YAML frontmatter that parses
  - `name` is present, lowercase letters/digits/hyphens, <= 64 chars,
    no leading/trailing/double hyphen, and equals the folder name
  - `description` is present, a string, non-empty and <= 1024 chars
  - relative markdown links in SKILL.md resolve to real files
  - no nested SKILL.md files inside a skill folder (recursive skill scanners such
    as Cursor would register them as extra, wrongly named skills)
Warnings (shown, exit code 0 unless --strict):
  - SKILL.md longer than 500 lines in total
  - description does not say when to use the skill
With --portability, also lists platform-specific references (Grok Bot tool
names, box-only paths, connector namespaces, Claude-Code `!` auto-run lines).
Requires PyYAML (pip install pyyaml).
"""
import argparse, re, sys
from pathlib import Path
from urllib.parse import unquote

try:
    import yaml
except ImportError:
    sys.exit("PyYAML is required: pip install pyyaml")

NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"(?<!!)\[[^\]\n]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCE_RE = re.compile(r"^(```|~~~)")
MAX_DESC, MAX_NAME, MAX_LINES = 1024, 64, 500

PORTABILITY = {
    "grok-bot tool name": r"\b(SendToUser|SendToAgent|CallDynamicTool|GetDynamicTools|WriteCanvas|EditCanvas|ReadCanvas|UpdateRoutine|DraftExternalMessage|RecallMemory|CopyToBox|CopyFromBox|UploadFile|DownloadFile|GenerateImage|GenerateVideo|AwaitShell|ListMachines|SearchTranscripts|ReadTranscript|computerUse)\b",
    "box path": r"(/home/box|/workspace\b|/cursor/stores)",
    "connector namespace": r"\b(user-[A-Z][A-Za-z-]+|dashboard-team-\d+)\b",
    "vault id": r"\bvault\s*(#|id)?\s*\d{6,}\b",
    "claude-code auto-run": r"^\s*!`[^`]+`|^!\s*\S",
    "external upstream files (not in repo)": r"\$SKILL_FILES",
}


def split_frontmatter(text):
    if not text.startswith("---"):
        return None, text, "no YAML frontmatter at top of file"
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?(.*)$", text, re.S)
    if not m:
        return None, text, "frontmatter is not closed with ---"
    return m.group(1), m.group(2), None


def check_skill(d, portability):
    errs, warns, notes = [], [], []
    f = d / "SKILL.md"
    if not f.is_file():
        return ["missing SKILL.md"], warns, notes
    text = f.read_text(encoding="utf-8", errors="replace")
    fm_raw, body, err = split_frontmatter(text)
    if err:
        return [err], warns, notes
    try:
        fm = yaml.safe_load(fm_raw)
    except yaml.YAMLError as e:
        return ["frontmatter YAML does not parse: " + str(e).splitlines()[0]], warns, notes
    if not isinstance(fm, dict):
        return ["frontmatter is not a key/value map"], warns, notes
    name, desc = fm.get("name"), fm.get("description")
    if not isinstance(name, str) or not name:
        errs.append("missing `name`")
    else:
        if len(name) > MAX_NAME: errs.append(f"name longer than {MAX_NAME}")
        if not NAME_RE.match(name): errs.append(f"name '{name}' is not lowercase-hyphen")
        if name != d.name: errs.append(f"name '{name}' does not match folder '{d.name}'")
    if not isinstance(desc, str) or not desc.strip():
        errs.append("missing or empty `description`")
    else:
        if len(desc) > MAX_DESC: errs.append(f"description is {len(desc)} chars (max {MAX_DESC})")
        if not re.search(r"\b(use|when|if|for)\b", desc, re.I):
            warns.append("description does not say when to use the skill")
    n_lines = len(text.splitlines())
    if n_lines > MAX_LINES:
        warns.append(f"SKILL.md is {n_lines} lines (over {MAX_LINES}); consider splitting into reference files")
    for nested in sorted(d.rglob("SKILL.md")):
        if nested != f:
            errs.append(f"nested SKILL.md at {nested.relative_to(d)} (rename it, e.g. UPSTREAM-SKILL.md)")
    # links (ignore fenced code blocks)
    in_fence = False
    for i, line in enumerate(body.splitlines(), 1):
        if FENCE_RE.match(line.strip()):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        for target in LINK_RE.findall(line):
            if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I) or target.startswith(("#", "<", "{", "$")):
                continue
            path = unquote(target.split("#")[0].split("?")[0])
            if not path:
                continue
            if not (d / path).exists():
                errs.append(f"broken link '{target}' (body line {i})")
    if portability:
        for label, rx in PORTABILITY.items():
            hits = [m for m in re.finditer(rx, text, re.M)]
            if hits:
                notes.append(f"{label}: {len(hits)} hit(s), e.g. '{hits[0].group(0).strip()[:40]}'")
    return errs, warns, notes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--strict", action="store_true", help="treat warnings as failures")
    ap.add_argument("--portability", action="store_true", help="list platform-specific references")
    a = ap.parse_args()
    root = Path(a.root)
    skills = sorted(p for p in root.iterdir() if p.is_dir() and not p.name.startswith(".") and p.name not in ("scripts", "node_modules"))
    passed = failed = warned = 0
    for d in skills:
        errs, warns, notes = check_skill(d, a.portability)
        bad = bool(errs) or (a.strict and bool(warns))
        passed += not bad
        failed += bad
        warned += bool(warns)
        if errs or warns or notes:
            print(("FAIL " if bad else "ok   ") + d.name)
            for e in errs: print("   error:", e)
            for w in warns: print("   warn: ", w)
            for n in notes: print("   note: ", n)
    print(f"\n{len(skills)} skills checked: {passed} passed, {failed} failed, {warned} with warnings")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
