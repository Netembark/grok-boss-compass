---
name: competitor-seo-teardown
description: Use when asked to reverse-engineer how a dominant competitor wins in Google organic, Maps or AI answers, or to find out why their visibility changed, using public business disclosures, sitemaps, page source, rendered pages, schema, map-grid scans, ad libraries and backlinks; produces an evidence-based teardown and a white-hat action list.
---

# Competitor SEO Teardown (reverse-engineer a market leader)

A market leader leaves a public trail: investor filings and earnings calls (if public), its sitemap, its page source, its structured data, its map-pack footprint, its ads and its backlinks. Read that trail, separate what actually works from what is broken or risky, and turn only the sound parts into actions for the site you are working on.

This method was inspired by public "reverse-engineered a big brand's SEO" teardowns. It works for home services, dental, legal, medical and other local or multi-location businesses, and most of it also works for national or ecommerce competitors.

## When to use this skill

- "Why does competitor X rank everywhere and we don't?" or "What is X doing for SEO?"
- A pitch, audit or strategy where you need evidence about the strongest competitor, not guesses.
- A competitor's visibility suddenly rose or fell and you want to know what changed.
- Planning multi-location or city-page strategy and checking how the leader handles scale.

For comparing pages and writing "X vs Y" pages, use a competitor-comparison skill. For content gaps on a keyword, use a content-gap skill. For the business's own local audit, use a local SEO skill.

## Ground rules

- **Public sources only.** Use pages anyone can view, public filings, public ad libraries and your own crawls. Never log in to a competitor's accounts, bypass access controls, or scrape personal data.
- **Evidence for every claim.** Keep the URL, file, screenshot or command output behind each finding, with the date checked. Never invent revenue, ad spend, review counts or rankings.
- **Correlation is not proof.** A tactic a leader uses may not be why they rank (brand strength, age, reviews and links matter a lot). Say "they do X", not "X caused their rankings", unless there is real evidence.
- **Do not copy spam or mistakes.** Note what is broken or against search engine guidelines as a warning, not a template.
- **Confidentiality.** Keep spend, budget and cost figures of the business you work for out of anything public. Competitor figures from public filings may be quoted with the source.

## Step 1: Scope the teardown

1. Name the competitor, the business you are helping, the main services and the target cities or markets.
2. Decide if the competitor is a public company (or owned by one). If yes, Step 2 applies. If not, skip to Step 3.
3. Pick 3 to 6 money keywords (for example "plumber", "drain cleaning", "emergency dentist near me") and the main city.

## Step 2: Read what the company tells investors (public companies only)

1. Find the parent company and its filings on SEC EDGAR (10-K annual report, 10-Q, 8-K). Read Item 1 (Business) and Item 1A (Risk Factors) for statements about marketing cost, search engine changes, AI search, lead sources and competition.
2. Read the last 4 to 6 earnings call transcripts (company investor relations page or transcript sites). Executives often state map visibility percentages, the share of paid vs organic leads, cost per lead trends, new vendors hired, and who they see as competitors.
3. Build a dated timeline: visibility changes, vendor changes, algorithm updates, paid mix shifts. This explains *why* the leader changed tactics.
4. Record exact quotes with the document, date and speaker. Quote figures only as published.

## Step 3: Inventory the site from its sitemap

1. Fetch robots.txt to find sitemaps, then download the sitemap index and child sitemaps.
2. Count URLs by type: city or location pages, service pages, blog/resources, reviews, jobs, other. Group by URL path pattern.
3. Note the scale (for example thousands of city pages) and whether blog posts are localized ("how clay soil damages sewer lines in Charlotte").

Example commands (adapt paths):

~~~bash
curl -s https://example.com/robots.txt | grep -i sitemap
curl -s https://example.com/sitemap_index.xml | grep -oE '<loc>[^<]+' | sed 's/<loc>//'
# count URLs in each downloaded sitemap
grep -o '<loc>' city-sitemap.xml | wc -l
~~~

## Step 4: Check uniqueness of location pages

1. Pick two city pages in different states or regions.
2. Extract visible text and measure overlap (shared word n-grams or a similarity ratio). Record the method and the result.
3. Judge quality: real local details (neighborhoods, housing stock, climate, codes, local jobs, photos, reviews, staff) vs a template with the city name swapped. Near-duplicate location pages with no local value risk being treated as doorway pages under Google's spam policies.

## Step 5: Compare raw source with the rendered page

Automated SEO tools can inject changes with JavaScript, so the HTML source and what Google renders can differ.

1. Save the raw HTML of a few key pages (curl).
2. Render the same pages in a headless browser and save the rendered DOM.
3. Diff them. Look for changed titles, meta descriptions, headings, image alt text, links between pages and schema.
4. Search both for third-party SEO scripts (optimization or "AI SEO" loaders from vendors). Note the vendor and what it changes.
5. **Fact-check anything injected:** city names, addresses, service areas, credentials, awards. Automated rewrites can put the wrong city or state on a page, which hurts relevance and trust. List every mismatch with the page URL.

## Step 6: Inspect structured data and brand entity signals

1. Extract JSON-LD from local and city pages (application/ld+json).
2. Check the type (for example Plumber, Dentist, LocalBusiness), NAP consistency with the Google Business Profile, areaServed, and sameAs / knowsAbout links to official profiles, Wikipedia and Wikidata.
3. Note oddities (irrelevant text in fields, wrong locations, markup that does not match visible content).
4. Takeaways to consider: use the most specific business type, keep NAP consistent, and use sameAs only for profiles that truly belong to the business. Entity links help search engines and AI answers connect pages to a known brand, but they do not replace good content, reviews and links. Only link Wikipedia/Wikidata entries that exist for the brand; do not create them just for SEO.

## Step 7: Measure the map footprint

1. Run a geogrid (map-grid) scan, for example a 7x7 (49-point) grid, around the main city for each money keyword, using a grid-rank tool or manual checks from several points.
2. Record how many grid points each business is top 3 in, and the average rank.
3. Count the competitor's Google Business Profiles in the area and their review totals. Note if several profiles of one brand compete, and compare against smaller local businesses with few reviews that still rank.
4. Check the Google Ads Transparency Center for the competitor's ads, including sponsored map placements, to see how much they rely on paid visibility.
5. If past scans exist, compare dates to see rises and falls; tie them to the Step 2 timeline.

## Step 8: Review backlinks and authority sources

1. Pull the referring domains from a backlink tool.
2. Group the top links: sponsorships (sports teams, events), press and expert quotes, directories, partnerships, editorial articles, low-quality links.
3. Identify repeatable, white-hat sources: sponsorships that include a real link, data or statistics that journalists cite, expert commentary, local partnerships and community involvement.
4. Never recommend buying links, link exchanges, private blog networks or automated link schemes.

## Step 9: Write the teardown

Use this structure:

~~~markdown
# Competitor SEO teardown: <competitor> vs <business>
Checked: <date> | Market: <city> | Keywords: <list>

## Summary (3-5 bullets)
## What the company says publicly (filings, earnings calls) with quotes and dates
## Site structure (sitemap counts by page type)
## Location pages (count, uniqueness method and result, local value)
## Source vs rendered page (injected scripts, changes, factual errors)
## Structured data and entity signals
## Map footprint (grid results, profiles, reviews, paid map ads)
## Backlinks and authority sources
## What works (keep / adapt)
## What is broken or risky (do not copy)
## Recommended actions for <business>, ranked by impact and effort
## Evidence appendix (URLs, screenshots, command outputs, dates)
~~~

## Step 10: Turn findings into safe actions

Typical white-hat actions that come out of these teardowns:

- **Unique local pages:** build or improve city and service-area pages with real local detail instead of swapped city names.
- **Localized helpful content:** answer local problems (soil, weather, building age, codes, seasonal issues) for the areas served.
- **Accurate on-page basics:** descriptive, truthful image alt text and titles that name the right location; review any automated SEO tool's output before and after it goes live.
- **Clean local schema:** specific business type, matching NAP, real sameAs profiles.
- **Google Business Profile strength:** categories, services, photos, reviews and regular posts; do not create extra profiles for places where the business has no real staffed location.
- **Authority through real activity:** sponsorships, local partnerships, original data and expert quotes that earn editorial links.
- **Paid and organic balance:** if map visibility drops across the market, report it and discuss the paid mix with the owner; do not change budgets on your own.

## Warnings

- **Automated SEO scripts:** useful only with review. Check injected alt text, schema and location mentions for wrong cities and invented claims.
- **Mass city pages:** scale only works with unique local value; thin duplicates risk doorway-page treatment.
- **Multiple profiles:** several listings for one business in one area can be legitimate branches, but duplicate or virtual-office listings violate Google Business Profile rules.
- **Sponsorship links:** links from paid sponsorships should be qualified (for example rel="sponsored"); their value is mostly brand and referral.
- **Big-brand lessons do not transfer directly:** a national brand's results are driven heavily by brand searches, reviews and history.

## Done when

- Every finding has evidence and a checked date.
- Public-company claims quote the source document.
- Recommendations are white-hat, ranked, and specific to the business being helped.
- Broken or risky competitor tactics are listed as warnings, not actions.
