# How to sync

1. Copy `/home/box/agent-data/workflows/.` into a fresh working folder (never edit the source).
2. Drop junk: node_modules, .cache, __pycache__, .env*, .DS_Store, *.pem/*.key, files over 20 MB.
3. Secret scan: `gitleaks dir <folder> --redact` plus the ripgrep patterns listed in SECRETS-EXCLUDED.md. Exclude any file with a real value and log path + reason only.
4. Regenerate README.md (skill name + first sentence of each SKILL.md `description`).
5. Push with the GitHub connector `push_files` to `gary0510-spec/grok-boss-compass`, branch `main`, then confirm the repo is still private and the file count matches.
