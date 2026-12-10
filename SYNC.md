# How to sync

Repository: https://github.com/Netembark/grok-boss-compass (private, GitHub account "Netembark"; moved from gary0510-spec/grok-boss-compass on Dec 10, 2026).

1. Copy the bots' skill folder (`/home/box/agent-data/workflows/.` on the bot machine) into a fresh working folder. Never edit the source from here.
2. Drop junk: node_modules, .cache, __pycache__, .env*, .DS_Store, *.pem/*.key, files over 20 MB.
3. Re-apply the portability edits (see "Portability edits" below) or merge the changes into the repo copy rather than overwriting it.
4. Secret scan: `gitleaks dir <folder> --redact` (binary at `/workspace/gitleaks-bin` on the bot machine) plus the ripgrep patterns listed in SECRETS-EXCLUDED.md. Exclude any file with a real value and log path + reason only.
5. Validate: `python3 scripts/validate_skills.py` (all skills must pass). Regenerate the README skill table (skill name + first sentence of each `description`).
6. Push to `Netembark/grok-boss-compass`, branch `main`. Use a git credential helper or `Authorization` header that reads the token from the environment variable `GITHUB_NETEMBARK_TOKEN`. Never put the token in a remote URL, a file or the chat. Then confirm the repo is still private and the file count matches.

## Portability edits (repo copy only)

Skill-specific Netembark rules were removed in the repo copy on Dec 10, 2026, in 40 skills (owner-approval wording tied to one person, netembark.com and brand-spelling rules, pricing and fee policies, badge and benchmark wording, connector setup, approved-tool rules and client disguises). Rules that are good general practice were kept in generic words, and skills that need company context got a "Customize for your business" section. The live bot skills keep the Netembark rules, so never copy the live versions over these files; merge real method changes by hand.

The repo copy differs from the live bot skills in these ways, so a plain overwrite would undo them:

- Paths: `/home/box/skill-files/` is written `$SKILL_FILES/`, `/workspace/` is `<project-dir>/`, and the bots' skills folder is `<skills-dir>/`.
- The owner's first name is written "the owner".
- Connector and MCP namespace names are written generically.
- Nested `SKILL.md` files are renamed (`UPSTREAM-SKILL.md`, and `MODE.md` in `youtube-channel/modes/`), so skill scanners do not register them as extra skills.
- `taste-design/references/` and `google-ads-account-diagnostics/references/` hold copies of two small Apache-2.0 helper files that live outside the skill folders on the bot machine.
- `marketingskills-social` and `marketingskills-ai-seo` each had one section moved to `references/` to stay under 500 lines.
