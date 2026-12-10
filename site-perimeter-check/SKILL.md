---
name: site-perimeter-check
description: >-
  Use before launching, or when hardening, a website we built or host, to check
  its public security posture passively (response headers, HTTPS, cookies,
  third-party scripts, disclosure files) and look for leaked deploy files in the
  hosting file listing, never by probing the live site.
---
Adapted from github.com/affaan-m/ecc (MIT)

# Site perimeter check (passive, our own sites only)

A short pre-launch and hardening check for sites Netembark builds or hosts. It complements `security-audit` (source code review) and the HTTPS/HSTS line in `new-account-seo-audit`. Passing it does not mean the site is secure; it only covers what a normal visitor's browser can see plus what is in our own deploy files.

## Scope and safety (read first)

- Only sites we own, build or host, where the owner has asked for the check. Never a competitor's, prospect's or other third-party site.
- Live traffic is limited to what an ordinary visitor sends: plain `GET` requests to public pages the site links to itself (home page, one inner page, `robots.txt`, `/.well-known/security.txt`, `llms.txt` if present), a handful in total, with a 5-second timeout.
- Not allowed against a live site: guessing hidden paths (`/.git/HEAD`, `/.env`, backups, lockfiles), spoofed headers (`X-Forwarded-Host`, fake `Origin`), cache-poisoning tests, forced error pages, login or form submissions, scanners, brute force, or third-party scanning services and `npx` CLIs.
- Exposed-file checks are done source-first: read the hosting file manager, FTP/SFTP listing, Git repo or the deploy/publish folder.
- Never print secret values. Report that a secret-bearing file exists (path plus yes/no), never its contents.
- Findings are drafts. Any fix to a client site follows `website-change-guard` and needs the owner's OK, unless it falls under a standing autonomy rule.

## 1. HTTPS and HSTS

- `http://` and `http://www.` redirect in one hop (301/308) to the single preferred `https://` host.
- HTTPS responses send `Strict-Transport-Security` with `max-age` of at least 31536000.
- `includeSubDomains`: recommend only after confirming every subdomain (mail, staging, old landing pages) serves valid HTTPS.
- `preload`: never by default. It is a separate owner decision because removal takes months (see hstspreload.org).

## 2. Browser security headers

Read them from one normal `curl -sSI --max-time 5 https://site/` and one inner page. CDNs and hosts often add or strip headers, so trust the real response, not the config file.

| Header | Want | Notes |
| --- | --- | --- |
| `X-Content-Type-Options` | `nosniff` | |
| Framing | `Content-Security-Policy: frame-ancestors 'self'` or `X-Frame-Options: SAMEORIGIN` | Use `DENY` only if nothing frames the site. |
| `Referrer-Policy` | `strict-origin-when-cross-origin` | Keeps UTM and click IDs working for analytics. |
| `Permissions-Policy` | e.g. `camera=(), microphone=(), geolocation=()` | Allow geolocation if a store locator needs it. |
| Server banners | no version numbers in `Server` / `X-Powered-By` | Low severity. |

Content-Security-Policy, if present:
- Should define `default-src`, `script-src`, `object-src 'none'`, `base-uri 'self'` and `frame-ancestors`.
- Flag `'unsafe-eval'` in `script-src` every time. Nonces and hashes don't neutralize it.
- Flag `'unsafe-inline'` in `script-src` unless nonces/hashes or `'strict-dynamic'` are used.
- Tracking comes first: a CSP must allow Google Tag Manager, GA4, Google Ads, call-tracking, chat and form vendors the site uses. Roll out a new CSP as `Content-Security-Policy-Report-Only` first, then confirm in GTM preview or Tag Assistant that conversions still fire before enforcing it.
- No CSP on a brochure WordPress site is a Medium "recommend" item, not an emergency.

## 3. Cookies

From the same normal responses (and the WordPress login page only if it is public and linked):
- Session or login cookies carry `Secure` and `HttpOnly`.
- `SameSite=Lax` or `Strict` by default; `SameSite=None; Secure` only where cross-site embedding is intended.
- Persistent cookies have a bounded `Max-Age`/`Expires`.
- Marketing and analytics cookies are not session cookies. Note them only so the Privacy Policy cookie section lists them.

## 4. Third-party scripts and source maps (read the page HTML)

- List every external `<script src>`. Unknown or abandoned vendors are a finding.
- Static library files loaded from public CDNs (jQuery, fonts, sliders) should carry `integrity="sha384-..."` and `crossorigin="anonymous"`. Don't require SRI on tag managers or vendor tags that change by design (GTM, gtag, call tracking, chat). Note those as accepted.
- If served JS ends with a `//# sourceMappingURL=` comment, check the build/deploy folder for `.map` files. Production builds normally shouldn't ship them.

## 5. Exposed deploy files (source-first, never by URL guessing)

In the hosting file manager, FTP listing, repo or publish folder, check that the public web root has none of:
- `.git/`, `.env`, `.env.*`, `docker-compose.yml`
- `package.json`, lockfiles, `.npmrc`, `.yarnrc.yml` (static/Netlify sites)
- WordPress: `wp-config.php.bak` / `.old` / `.save` / `~`, `debug.log` in `wp-content/`, `*.sql` or `*.zip` backups, `phpinfo.php`, installer leftovers
- Directory listing enabled (check `.htaccess` `Options -Indexes` or host settings)

If one exists, confirm in the server config (`.htaccess`, Netlify `_headers`/`_redirects`, Cloudflare rules) whether it is blocked. Recommend removing it from the web root instead of relying on a block.

## 6. Disclosure and crawler files

- `/.well-known/security.txt` (RFC 9116): a `Contact:` line and an `Expires:` date in the future. It's optional for small business sites, so recommend it, don't flag it as a failure.
- `robots.txt`: no private or admin paths listed as a "map" of secrets; AI-crawler rules (`GPTBot`, `ClaudeBot`, `PerplexityBot`, `Google-Extended`, `CCBot`) match the client's AEO goals (see `marketingskills-ai-seo`). Blocking AI crawlers hurts AI-answer visibility.
- User-Agent strings can be spoofed. If a firewall allowlists crawlers, it should verify them by reverse DNS or the vendor's published IP ranges, not by User-Agent alone.

## Not covered (always state this in the report)

Access control, login/session security, injection, plugin vulnerabilities and logging can't be judged from the outside. They need `security-audit` on our own code, WordPress core/plugin update status from the dashboard, or an authorized test on staging.

## Report format

```
[SEVERITY] Short title
Where: header / page / file path
Seen: what the normal response or file listing showed (no secret values)
Fix: plain-language step, plus where it goes (.htaccess, Netlify _headers, Cloudflare rule, host panel, plugin setting)
Risk of the fix: what could break (tracking, embeds, subdomains) and how we'll verify it
```

Severity: High = leaked secret or deploy file in the web root, a login cookie without `Secure`, broken HTTPS. Medium = missing HSTS, framing protection or CSP, `unsafe-eval`. Low = banners, missing security.txt, missing SRI on a static CDN library.

Write fixes in plain, non-technical steps for the owner. Prefer host or CDN header settings, `.htaccess`, Netlify `_headers` or a small standalone plugin over editing theme `functions.php`.
