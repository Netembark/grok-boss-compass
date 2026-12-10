---
name: google-ads-account-diagnostics
description: >-
  Use when troubleshooting a Google Ads account: sudden performance drops,
  conversion loss, low lead flow, or lost impression share from ad rank, bids or
  budget. Read-only diagnostics, from Google's official skills.
---
# Google Ads account diagnostics (Google)

Source: google/skills `google-ads-api-account-diagnostics`, v1.0.4 (Apache-2.0), refreshed Dec 9, 2026 from the repo's commit a132271. The full workflow text is the skill-assets file named in step 1.

1. Read `/home/box/agent-data/skill-assets/google-ads-account-diagnostics/SKILL.md` on the box with Read, and follow its workflows and GAQL queries.
2. There is no Google Ads MCP server here. Run the queries with the Python google-ads client instead:
   - venv: `/home/box/google-ads/venv/bin/python`
   - Load the client with `GoogleAdsClient.load_from_storage('/home/box/secrets/google-ads/google-ads.yaml')` and set `login_customer_id` to the manager account.
   - Use `GoogleAdsService.search` with `customer_id` and the query.
3. Keep it read-only. Any change to a client account needs the owner's explicit approval first, plus a backup and readback.
4. Never print the developer token or any other credentials.
