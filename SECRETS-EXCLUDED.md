# Secrets excluded

Scan date: 2026-12-10, 2:12 PM and rescanned 2:17 PM ET after web-motion-gsap, motion-polish, react-ui-components, taste-design and antislop-ui changes. Tools: gitleaks v8.21.2 (`gitleaks dir`, no leaks found) plus ripgrep patterns for sk-, ghp_/github_pat_, AKIA, EAA (Meta), AIza, xox*, private key blocks, password/token/secret/api_key assignments, OAuth tokens, FTP passwords, bearer headers and 16-digit card numbers.

Result: no file held a real secret value; all pattern hits were false positives (code variable names, template placeholders, example copy, numeric validation limits). No files were excluded for secrets.

Junk filter (node_modules, caches, __pycache__, .env, .DS_Store, files over 20 MB): none present.
