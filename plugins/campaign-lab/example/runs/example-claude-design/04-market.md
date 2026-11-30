# 04 Market research (Claude Design, US first then UK)

Agent: market-researcher | Run: runs/example-claude-design | Written: 2026-11-28 | Mode: mixed | Status: partial

## Summary

- Bottom-up US cost per MQL is about $500-$972 (Google non-brand) and $508-$911 (LinkedIn), derived from CPL divided by lead-to-MQL 36-38% [S9, S10, S11] (04-F5). That is several times the €100-200 target (no FX rate sourced, not converted). The earlier top-down vendor range of $80-$300 (Google) [S8] is kept only as a cross-check.
- Demo-form conversion is low: visitor-to-demo median 1-3% [S13]; click-to-lead on LinkedIn about 5.9% [S10]. Neither is Anthropic's own rate.
- Priced placements are few: UX Design Weekly $500 for 35,000+ subscribers [S14], Smashing EUR 5,000 per article (reused) [S4]. Per-article reach and opens are not published.
- Organic: AI answers cut position-1 CTR from 22.6% to 3.6% [S18]; vendors own the "vs Figma" and "alternatives" comparison pages [S24]. All search volumes: public data only.
- Buyers split: non-designers see a cheap designer substitute; designers call the output boring [S16]. Usage limits are the loudest objection [S17].

## Reused (from earlier internal run (04-market.json), same day)

Sources S1, S2, S3, S4, S5, S6, S7, S8 (was S12), S23 (was S9); Smashing prices; the US reported cost per MQL rows; Ahrefs AI Overviews figure. New this run: everything else below.

## Search demand (all proxies; no volumes)

| Term | Lang | Country | Trend | Proxy source |
|---|---|---|---|---|
| Claude Design | en | US | could not be read (Trends not readable) | launch 2026-04-17 [S1]; comparison pages cluster Apr-May 2026 [S24] |
| Claude Design vs Figma | en | US | not found | 5+ vendor pages dated Apr 2026 [S24] |
| Claude Design alternatives | en | US | not found | vendor lists Apr 23, May 19 2026 [S24] |
| Claude Design usage limits | en | US | not found | recurring review theme [S6, S17] |
| AI pitch deck generator | en | US | not found | use case named by Anthropic [S1] |

UK: same English terms; UK-specific demand not found. Google Trends was not readable (manual check: https://trends.google.com/trends/explore?date=today%2012-m&geo=US&q=claude%20design,figma%20ai,ai%20pitch%20deck and the same with geo=GB). A keyword tool lists the broad term "claude" at 37.2M monthly searches (snippet): not usable for the product (04-F14).

## Buyer language by role

Confidence: low to medium (small sample, HN and review text skew technical and sceptical).

| Role | Quote | Speaker | Theme |
|---|---|---|---|
| Practitioner | "Kinda impressive, but also design output is pretty boring." [S16] | buyer (HN) | output quality |
| Practitioner | "It's simply useless for designers, their workflow is very different from software devs." [S16] | buyer (HN) | designer fit |
| PM / founder framing | "Me and my product manager using Claude Design vs. A designer using Figma." [S16] | buyer (HN) | substitute for a designer |
| Designer | "container soup" [S17] | buyer, second-hand via review | same-looking output |
| Customer team | "what used to take a week of back-and-forth now happens in a single conversation" [S17] | vendor-published customer | speed |

Questions buyers ask (FAQ headings of a review site, editorial) [S17]: Does Claude Design replace Figma? How do I stop outputs all looking the same? How does token usage work? Usage: a $100 plan subscriber "burns their weekly limit in two hours" (editorial) [S17]. Dated conflict: that review (May 2026) says no free tier; Anthropic's pricing page (Nov 2026) lists Design on Free (brand P4), so use the later page.

Reddit: could not be read (blocked for agents). Manual read: https://www.reddit.com/r/FigmaDesign/, /r/UXDesign/, /r/ClaudeAI/, /r/ProductManagement/ with search "Claude Design".

## Channels and trade media

| Channel | Relevance | Why |
|---|---|---|
| Google Search | high | Comparison, alternatives and own-brand terms; US non-brand CPC $8.50-14.00 [S9] |
| LinkedIn | high | PMs, founders, marketers; US median CPC $11.04 [S10] |
| Design newsletters / trade media | medium | UX Design Weekly, Hack Design, Smashing |
| HN, dev.to (earned) | medium | Where comparisons and objections were written [S16, S24] |
| Reddit, X, YouTube | could not be read | blocked or not checked |
| Meta | excluded | by brief |

| Outlet | Format | Price | Reach | Effective CPM |
|---|---|---|---|---|
| Smashing Magazine | sponsored article; newsletter | EUR 5,000; EUR 1,500 [S4] | 514K page views/month site-wide; 175,000 subscribers | could not be read (no opens) |
| UX Design Weekly | sponsored link + image, one email | $500 per issue [S14] | 35,000+ subscribers | list $14.29 per 1,000 subscribers (derived); effective could not be read (no opens) |
| Hack Design | featured newsletter placement | could not be read (contact) [S15] | 400,000+ subscribers, 20% open rate (site-stated; about 80,000 opens, derived) | could not be read |
| Creative Bloq | advertising | could not be read (page returned 404) | could not be read | could not be read |

Sponsored articles priced: Smashing only. UX Design Weekly sells a link, not an article. Never estimate a price.

## Timing calendar

| Date | Event |
|---|---|
| 2026-12-14 | Standalone claude.ai/design ends (brand P8), before launch |
| 2027-01-15 | Campaign start |
| 2027-01-18 | US MLK Day [S23] |
| 2027-02-15 | US Presidents' Day |
| 2027-03-15 to 21 | SXSW Austin (snippet) [S22] |
| 2027-03-26, 03-29 | UK Good Friday, Easter Monday |
| 2027-05-25 to 27 | Figma Config, San Francisco (snippet) [S21]: competitor news window |

Seasonality: demo-to-booked conversion peaks in Q2 and dips in August (one vendor) [S12]. Adobe and Google events not checked.

## Benchmarks changed

Added to benchmarks/channels.md: Google and LinkedIn B2B SaaS (US), funnel rates, demo-form conversion, design newsletters, organic CTR by position, LinkedIn reach per post.

## Cost per MQL by channel (US, USD; derived unless noted)

| Channel | Cost per MQL | CPL used | Lead-to-MQL | Basis | Source (date) |
|---|---|---|---|---|---|
| Google Ads non-brand | $500-972 | $180-350 | 36% | derived | S9 (2026-04-01), S11 |
| LinkedIn Ads | $508-911 | $193-346 | 38% | derived | S10 (2026-11-13), S11 |
| Google Ads | $80-300 | not found | not found | reported, top-down | S8 (undated) |
| LinkedIn Ads | $250-1,500 | could not be read | could not be read | reported, top-down | S8 (undated) |

Cross-check on Google: CPC $8.50-14.00 divided by 2.5-4.0% landing-page conversion gives CPL $212-560 [S9], consistent with the reported $180-350. Against the target €100-200: both derived ranges fail by several times; only own-brand terms (cheaper clicks, higher conversion [S13]) could come near, and no brand CPC figure was read on a page. A demo request from the target profile may already count as an MQL, so lead-to-MQL could be higher than 36-38% for this definition (assumption, unverified); at 100% the Google range is still $180-350. UK: not found for B2B SaaS; one non-SaaS source gives UK average Google CPC about £0.95 and B2B services £3.00-6.00 (2024 data) [S20]. EU row from run 1 (Google €80-150, LinkedIn €120-180) is out of scope.

Bottom-up is the main figure; vendor ranges are top-down cross-checks (learnings 2026-11-28).

## Demand gaps

- Vendors (UXPin, Magic Patterns, Anima, uxpilot) own "vs" and "alternatives" pages; no Anthropic-owned comparison found [S24].
- Usage-limit and "output looks the same" questions are answered by review sites, not by the vendor.
- The non-designer team use case (PM, founder, sales on-brand decks) is thinly covered in neutral sources.

## Keywords (organic)

| Term | Intent | Volume | Difficulty (inferred) | Position today | Source |
|---|---|---|---|---|---|
| Claude Design | product | not found | easy | not checked | S1 |
| Claude Design pricing | price | not found | easy | not checked | S17 |
| Claude Design vs Figma | solution | not found | hard (vendor pages hold results) | not checked | S24 |
| Claude Design alternatives | solution | not found | hard | not checked | S24 |
| Claude Design usage limit | informational | not found | moderate | not checked | S6, S17 |
| AI pitch deck generator | solution | not found | hard | not checked | S1 |

What would fill volumes: a keyword-tool export (Ahrefs, Semrush) for US and GB.

## CTR by position (US-weighted, desktop+mobile, Mar-Aug 2026, vendor panel) [S18]

| Pos | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| AI answer present | 3.6% | 1.4% | 0.8% | 0.5% | 0.3% | 0.3% | 0.2% | 0.2% | 0.1% | 0.1% |
| No AI answer | 22.6% | 10.2% | 5.8% | 3.7% | 2.5% | 1.8% | 1.3% | 0.9% | 0.7% | 0.5% |

Other studies disagree (one gives 27.6% at position 1; Ahrefs desktop 1.6% with an AI Overview vs 3.9% without for informational keywords [S5]). UK-specific CTR not found.

## Click loss (downside)

34.5% (Ahrefs, Apr 2025) to 58% (Ahrefs, Dec 2025 data) [S5]; 84% in First Page Sage's own panel (claim, vendor) [S18]. Range used: 34.5%-84%.

## Competitors' organic presence

UXPin, Magic Patterns, Anima, uxpilot and MindStudio each publish "vs Figma" or "alternatives" pages dated Apr-May 2026 [S24] (proxy, snippet-level). Figma and Canva: could not be read (tools paywalled). Blog cadence and founder posting: not found.

## Reach per post by account type [S19]

Median impressions per LinkedIn post, Jul 2025-Jun 2026: personal 1,006, company page 659 (vendor, no sample size, region not stated). Replaces the earlier 751/431 snippet figures.

## Changes since baseline

Filled: bottom-up CPC, CPL and lead-to-MQL; demo-form rates; CTR 1-10; second newsletter price; buyer quotes with speakers; calendar. Corrected: reach per post. Still open: volumes, Trends, UK B2B SaaS rates.

## Gaps

- Could not be read: search volumes (no export or connected tool); Google Trends (not readable); Reddit (blocked).
- From public benchmark data. Connect LinkedIn Marketing API for more depth.
- From public publisher data. Connect Publisher media kits and written terms for more depth.
- Not found: current rankings; Figma and Canva organic presence.
- Snippet-only (unverified): Config and SXSW dates.
- Possible conflict: the Whitehat search snippet claimed UK LinkedIn CPL £185-350; the page did not contain it, so it is not used.

## Sources

S1 Introducing Claude Design, https://www.anthropic.com/news/claude-design-anthropic-labs, 2026-04-17
S2 TechCrunch, https://techcrunch.com/2026/04/17/anthropic-launches-claude-design-a-new-product-for-creating-quick-visuals/, 2026-04-17
S3 Searchlab, https://searchlab.nl/en/compare/google-ads-vs-linkedin-ads, 2026-03-17
S4 Smashing advertise, https://smashingmagazine.com/advertise, 2026-10
S5 Ahrefs AI Overviews, https://ahrefs.com/blog/ai-overviews-reduce-clicks-update/, 2026-02-04
S6 PCWorld, https://www.pcworld.com/article/3117811/i-tried-claude-design-for-half-an-hour-im-already-locked-out-for-a-week.html, undated
S7 DesignRush, https://www.designrush.com/agency/design-agencies/trends/what-claude-design-actually-does-and-where-it-stops, 2026
S8 Toolradar, https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas, undated
S9 GrowthSpree Google Ads, https://www.growthspreeofficial.com/blogs/saas-google-ads-benchmarks-2026-cpc-cpl-ctr-conversion-rate-by-vertical, 2026-04-01
S10 SaaS Hero LinkedIn, https://www.saashero.net/strategy/2026-linkedin-ads-cpa-benchmarks/, 2026-11-13
S11 Prospeo lead-to-MQL, https://prospeo.io/s/lead-to-mql-conversion-rate, 2026 (no date)
S12 RevenueHero, https://www.revenuehero.io/blog/demo-form-conversion-benchmarks-for-b2b-saas, 2026-04-08
S13 SaaS Hero demo conversion, https://www.saashero.net/uncategorized/b2b-saas-demo-conversion-benchmarks/, 2026-03-10 (dates inconsistent)
S14 UX Design Weekly, https://uxdesignweekly.com/?p=270, undated
S15 Hack Design, https://www.hackdesign.org/sponsorship/, undated
S16 HN thread mirror, https://hn.nuxt.dev/item/47832366, about April 2026
S17 eesel review, https://www.eesel.ai/blog/claude-design-review-2026, 2026-05-08
S18 First Page Sage CTR, https://firstpagesage.com/seo-blog/reports/google-click-through-rates-ctrs-by-ranking-position/, 2026-09-22
S19 AuthoredUp, https://authoredup.com/blog/how-to-use-linkedin-for-business, 2026-09-08
S20 Whitehat SEO UK PPC, https://whitehat-seo.co.uk/blog/what-is-pay-per-click-advertising, 2026-05-21
S21 Figma Config FAQ (snippet), https://config.figma.com/faq
S22 SXSW 2027 (snippet), https://sxsw.com/tag/sxsw-2027/
S23 Public holidays Jan 2027, https://www.officeholidays.com/calendars/2027/01
S24 UXPin comparison and other vendor pages (titles/dates only), https://www.uxpin.com/studio/ai/claude-design-vs-figma-vs-uxpin/, 2026-04-28

All accessed 2026-11-28.
