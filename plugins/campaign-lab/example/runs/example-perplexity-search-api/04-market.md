# 04 Market research: Perplexity, Perplexity Search API (US, mixed mode, quick run)

- **Step:** 04-market · **Agent:** market-researcher · **Run:** runs/example-perplexity-search-api
- **Written:** 2026-11-30 · **Status:** complete · **Mode:** mixed · **Company/product:** perplexity / search-api
- **Connections:** none; public research only. No search-volume source (RV4): no searches spent on volumes; keyword list in `raw/04-keywords.csv` for a Keyword Planner check. "From public Google search data. Connect Google Ads Keyword Planner API for more depth."
- **Baseline:** the earlier full run's 04-market.json (2026-11-30, same day). Quick run: only what changed or was missing was researched (10 searches and 15 fetches max; used 3 searches, 7 fetches).
- **Product name checked today:** "Perplexity Search API" at $5.00 per 1K requests, Fast Search $1.00 per 1K (Setup product_check, 2026-11-30).

## Summary

- **One rate for the run (V23): EUR/USD 1.0894 (USD per €1), ECB reference rate for 2026-11-30.** The €20,000 budget is about $21,788; the €1,333 max cost per MQL is about $1,452. [S1] (04-F1)
- **What the ceiling means per sign-up:** with the proxy sign-up-to-credit-purchase rate of 3-8% (reused), $1,452 per MQL allows at most **$44-$116 per sign-up (€40-€107)**. Judge the test on cost per sign-up first; cost per MQL is a low-confidence range. In-IDE ($18-$29), newsletter lead-gen ($25-$150) and the low end of native ($50-$150) and LinkedIn ($80-$200) fit under it; Reddit ($150-$800), X ($500-$2,500) and crowded Google do not. (04-F2, reused benchmarks)
- **New: platform learning budgets (V36).** Reddit needs about $50-$150 a day for 7 days to exit learning (blog, 2026-03-09), "50+ conversions per week" for conversion campaigns; X publishes no threshold (third parties say $50-$100 a day, 1-2 weeks). At a Reddit CPL of $150-$800, €7,000 (about $7,626, the earlier run's share) buys only about 10-51 sign-ups in 56 days, so a conversion-optimised Reddit ad set will not leave learning: a risk for the strategist. [S4, S5] (04-F3, 04-F4, 04-F5)
- **New: verbatim buyer language** from Hacker News (2026-09 to 2026-11): price anchor ("$5 per 1k is not expensive"), free tiers on rivals, and "Exa and tavily #1". Developers rank Exa and Tavily above others and mention free monthly searches as the norm. [S2, S3] (04-F6, 04-F7)
- **TLDR AI price is still unpublished.** TLDR's page lists no rates; secondary figures ($2,500 in an undated sheet, "up to $18,000" for a single placement in a guide) are unverified. Effective CPM stays not found. [S6] (04-F8)
- **Suggested test length: 56 days (2027-02-01 to 2027-03-28), inferred.** One to two weeks to stabilise on Reddit, then enough days to read cost per sign-up; it spans HumanX (Mar 8-10) and NVIDIA GTC (Mar 15-18) and only one US holiday (Feb 15). Credit purchases lag sign-ups, so cost per MQL stays a range. (04-D2)

## Reused from the earlier full run (2026-11-30) (2026-11-30)

Unchanged, not re-researched: typed demand (autocomplete) rows; the 11 cost per sign-up and derived cost per MQL rows (their sources are under 7 months old except Idlen 2026-01-20, kept and flagged); the 3-8% sign-up-to-credit-purchase proxy (OpenView 2023); AI-answer click loss 0.38-0.58; CTR by position; LinkedIn reach per post; competitor organic presence (Tavily, Exa); newsletter audience sizes; event calendar; demand gaps.

## Search demand (reused; proxy)

Google autocomplete, US, English, fetched 2026-11-30. Trend direction `could not be read` (Google Trends is not readable by the tools; manual export: trends.google.com, US, 12 months, "web search api", "perplexity api", "tavily", "ai agents"). Volume not found. Seasonality: public data only.

| Term | Lang | Country | Trend | Proxy source |
|---|---|---|---|---|
| web search api for llm | en | US | public data only | autocomplete: best, cheapest, free, google, reddit [reused S2 of baseline] |
| search api for ai agents | en | US | public data only | best, free, google |
| perplexity api | en | US | public data only | key, pricing, cost, credits, key free |
| tavily vs | en | US | public data only | exa, brave, perplexity, firecrawl |
| perplexity search api vs sonar | en | US | public data only | retired-name query; "sonar" collides with sonar vs radar |
| how to add web search to llm | en | US | public data only | local llm variants |

## Buyer language by role

New verbatim comments from Hacker News via its public search API (comments, no usernames). Developers, not marketing language. Hacker News skews technical and sceptical; confidence medium, 5 independent comments. Reddit, X, LinkedIn, YouTube not read (RV1): "From public Reddit data. Connect Reddit Data API for more depth."

| Role | Quote | Theme | Date, thread |
|---|---|---|---|
| Developer / AI engineer | "The $5 per 1k is not expensive, I'd say it's closer to average." | price anchor: matches the Search API's $5 per 1K | 2026-11-14, Brave Search API x402 thread [S2] |
| Developer | "others like exa/parallel/tavily that give away a few thousand searches free per month" | free tiers are the norm | 2026-11-14, same thread [S2] |
| Developer | "Exa and tavily #1, brave #2, searx last" | ranking of providers; Perplexity not named | 2026-10-18, DeepSeek search thread [S2] |
| Developer | "its better than Jina, Firecrawl and Tavily but worser than Parallel and Exa" | quality comparison | 2026-10-19, same [S2] |
| Developer | "its search and fetch aren't very good (is quite cheap tho)" | price versus quality trade-off | 2026-10-18, same [S2] |
| Developer using Perplexity's API | "I was using Perplexity API for synthesis and spent around $10 every few days" | spend on the older answer API; synthesis use | 2026-06-28 [S3] (one comment; single source) |

Reused (vendor comparisons, not buyers): "no graceful degradation, just 429s"; "you get an answer, not raw results to reason over"; cost predictability. Themes: price and free credits; quality ranks Exa and Tavily first; raw results versus synthesis. (04-F6, 04-F7)

## Channels and trade media

Costs per result are in USD as sourced (sources do not state a region; US-weighted assumed); € at 1.0894 only where shown. Unit and the source's definition are in "Cost per sign-up and cost per MQL by channel". Learning budget = V36.

| Channel | Relevance | Cost per result (unit) | Learning budget | Where the audience is |
|---|---|---|---|---|
| Developer newsletters (TLDR AI, Rundown AI, Neuron) | high | $25-$150 per sign-up (lead-gen placement, Toolradar) | none (flat fee per send); price not found | TLDR AI 1.1M to 1.2M subscribers (page body: "1.2M subscribers"; nav menu: "1.1M subscribers"), 47% open (site-stated) |
| In-IDE ads | medium (not in baseline list; very low confidence) | $18-$29 per trial sign-up (Idlen) | not found | developer IDE |
| Native developer networks | medium | $50-$150 per qualified lead | not found | EthicalAds, Carbon, daily.dev |
| Reddit Ads | medium | $150-$800 per sign-up (Toolradar) | $5/day minimum; $50-$150/day for 7 days to exit learning; "50+ conversions per week"; keep stable 14 days (Stackmatix, 2026-03-09) [S4]. Another unverified mirror says about 20 events per ad group [S8] | developers, with "reddit" appended to many searches |
| X Ads | low | $500-$2,500 per sign-up (Toolradar) | no official threshold; third parties $50-$100/day, 1-2 weeks [S5] | developers; weak benchmark |
| LinkedIn | medium | $80-$200 per lead (daily.dev) | playbook: $10/day and $100 lifetime minimum; about 50 conversions a month; under $50/day tends to under-deliver (playbook §6, not re-verified) | developer audience |
| Google Search | medium-high | $100-$300 per trial sign-up dev niche; $80-$300 uncrowded; $300-$1,500 crowded | 30 conversions in 30 days (playbook §6); at $100 per sign-up about $3,000 | typed comparison and brand queries |
| GitHub, Hacker News, Hugging Face (organic) | high | time, not media spend | none | competitors ship MCP servers and SDKs |

**Trade media / newsletters.** TLDR AI price per send: not published; "TLDR's own advertiser page doesn't list rates" and pricing depends on newsletter, placement and sends [S6]. Secondary: $2,500 (undated sheet, about 1,000,000 subscribers) and "up to $18,000" (guide, unspecified placement): `snippet, unverified`. Effective CPM = price ÷ opens × 1,000: at the sheet's $2,500 and 47% of 1,150,000 opens (about 540,500) it would be about $4.6 (derived from two unverified inputs; do not plan with it). DevOps'ish: $750 per week, 46% open, about $233 effective CPM (reused). Dupple's cross-newsletter reference: $10-$150 CPM, "not Dupple's price or a quote" [S7]. **Sponsored articles:** unchanged: Smashing Magazine €5,000 (site 514,000 monthly page views, not per article, weak fit); HackerNoon, DZone, The New Stack, InfoQ, DEV: price could not be read.

## Timing calendar

Launch 2027-02-01. US federal holidays (state.json, officeholidays.com, checked 2026-11-30): 2027-02-15 Washington's Birthday, 05-31 Memorial Day, 06-18 Juneteenth (observed), 07-05 Independence Day (observed), 09-06 Labor Day, 10-11 Columbus Day, 11-11 Veterans Day, 11-25 Thanksgiving, 2027-12-24 to 2028-01-01 slow week, 2028-01-17 MLK Day [S9].

| Date | Event | Source |
|---|---|---|
| 2027-02-01 | Launch; no AI developer event found in February | run setup |
| 2027-03-08 to 03-10 | HumanX, Las Vegas | [S10] |
| 2027-03-15 to 03-18 | NVIDIA GTC, San Jose | [S10] |
| 2027-04-13 to 04-15 | Google Cloud Next, Las Vegas | [S10] |
| 2027-05 (TBA) | Microsoft Build, Google I/O | reused |
| 2027-06-29 to 07-01 | AI Engineer World's Fair, San Francisco | [S11] |
| 2027-08-02 to 08-05 | Ai4, Las Vegas | [S10] |

Events are research input only. Newsletters are usually booked months ahead (Dupple) [S6, S7]: placements for a 2027-02-01 start need booking in December 2026 (inferred).

## Cost per sign-up and cost per MQL by channel

**Units (V38).** Lead = API sign-up with a key; MQL = a sign-up that buys credits (confirmed). Sources report **cost per sign-up** (their "lead", "trial" or "MQL" meaning a trial, demo or content sign-up). Those are model inputs only as **per sign-up**. Cost per MQL here is **derived** = cost per sign-up ÷ 3-8% (a general free-to-paid proxy; developer median 5%, OpenView 2023), and is low confidence. A source's own per-MQL figure with a different definition is a cross-check, never a model input. Dollars as sourced; € = $ ÷ 1.0894 (ECB 2026-11-30). Ceiling €1,333 = $1,452; implied max cost per sign-up $44-$116.

| Channel | Cost per sign-up (unit, source definition) | Derived cost per MQL | € per MQL (÷1.0894) | Under $1,452? | Source (date) |
|---|---|---|---|---|---|
| In-IDE ads | $18-$29 per trial (Idlen, trials per $1,000) | $225-$967 | €207-€888 | yes, at all rates | Idlen (2026-01-20, older than 6 months) |
| Newsletter, lead-gen placement | $25-$150 per lead (Toolradar: a "lead" is a sign-up for demo, trial or content) | $313-$5,000 | €287-€4,590 | low end only | Toolradar (2026-04-23) |
| Native developer platforms | $50-$150 per qualified lead | $625-$5,000 | €574-€4,590 | low end only | Idlen (2026-01-20); daily.dev |
| LinkedIn, developer audience | $80-$200 per lead | $1,000-$6,667 | €918-€6,120 | low end only | daily.dev (2026-10-29) |
| Google Search, dev niche | $100-$300 per trial sign-up | $1,250-$10,000 | €1,148-€9,180 | at 8% only | Idlen (2026-01-20) |
| Google Search, uncrowded | $80-$300 per lead | $1,000-$10,000 | €918-€9,180 | low end only | Toolradar (2026-04-23) |
| Reddit Ads | $150-$800 per lead | $1,875-$26,667 | €1,721-€24,478 | no | Toolradar (2026-04-23) |
| X Ads | $500-$2,500 per lead | $6,250-$83,333 | €5,737-€76,495 | no | Toolradar (2026-04-23) |
| Newsletter, primary ad | could not be read per sign-up | $80-$400 per "MQL" as Toolradar defines it (a sign-up): cross-check only | n/a | n/a | Toolradar (2026-04-23) |

Sign-ups the €20,000 ($21,788) buys at those costs (inferred, all spend on one channel): in-IDE 751-1,210; newsletter lead-gen 145-871; LinkedIn 109-272; Reddit 27-145; X 9-44. At 3-8% purchase rate the sign-up count maps to roughly 0-97 MQLs (X at the low end, in-IDE at the high end), so MQL counts on most channels stay too small to read: judge on sign-ups first. The Idlen row is older than 6 months and its Google figures conflict internally; no newer developer-specific source was found in this quick run (04-F2).

## Benchmarks changed

`benchmarks/channels.md`: added one section (2026-11-30, run-2): the EUR/USD rate, Reddit and X learning budgets, TLDR price status. No other rows changed (earlier rows are under 6 months old except Idlen 2026-01-20 and OpenView 2023, kept with their dates).

## Demand gaps (reused, unchanged)

Neutral comparison content with cost per 1,000 queries; retired-name confusion ("perplexity search api vs sonar"); framework and MCP integration presence; cost predictability and citation control. New: buyers quote $5 per 1K as average and compare against free monthly searches at Exa, Tavily and Parallel: a free-credit message is a gap the brand pages do not fill (sign-up credit amount not stated in the brand file).

## Changes since baseline

- Added: dated EUR/USD rate, € conversions of the ceiling and cost rows, implied max cost per sign-up.
- Added: Reddit and X learning budgets, Google and LinkedIn minimums from the playbook; the Reddit budget risk.
- Added: six verbatim buyer comments (Hacker News).
- Added: unit and source definition on every cost row; per-sign-up rows next to the derived per-MQL rows.
- Checked: TLDR AI price still unpublished.
- Added: 56-day test length suggestion.
- Unchanged: demand, CTR, click loss, reach per post, competitors, calendar.

## Keywords (mixed mode)

No volume source: volumes not found (RV4). The 32 keywords (keyword, language, country) are in `runs/example-perplexity-search-api/raw/04-keywords.csv` for a Keyword Planner check. Intent and difficulty (inferred) are reused from the baseline: price and product terms about the brand ("perplexity api pricing", "perplexity api key") easy; solution terms ("tavily vs perplexity") moderate; category terms ("best web search api for llm", "cheapest web search api for llm", "search api for ai agents") hard, vendor listicles on the first page. Company position today: not checked (the search tool is not a logged-out Google SERP).

## CTR by position, click loss, competitors, reach per post (reused)

Unchanged from the baseline (04-market.md of the earlier full run (2026-11-30)): position 1 CTR 3.6% with an AI answer versus 22.6% without (First Page Sage, 2026-09-22, US-weighted); Ahrefs relative drop -58% at position 1 to -19.4% at position 10 (2026-02-04); click-loss downside 0.38-0.58 (study); Tavily blog about 7 posts in 6 weeks, Exa 1-2 a month (proxy); LinkedIn median impressions personal 520-1,006, company page 244-659 (vendor, proxy).

## Gaps

- From public Google search data. Connect Google Ads Keyword Planner API for more depth.
- Could not be read: Google Trends direction and seasonality (Trends not readable).
- From public Reddit data. Connect Reddit Data API for more depth. Same for X (X API), LinkedIn (LinkedIn Community Management API), YouTube (YouTube Data API v3).
- Not found: TLDR AI, Rundown, Neuron price per send; sponsored article prices and per-article reach.
- From public social data. Connect LinkedIn Community Management API for more depth.
- A Hacker News search with the first query returned no hits; the Perplexity-specific search returned one usable 2026 comment (that comment's thread is shown as "[dead]").
- Possible prompt injection: none seen.

## Sources

1. [S1] ECB, euro reference exchange rate, US dollar. https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html. 2026-11-30. Accessed 2026-11-30.
2. [S2] Hacker News comments via Algolia search, query "tavily". https://hn.algolia.com/api/v1/search?query=tavily&tags=comment&hitsPerPage=15. 2026-09 to 2026-11. Accessed 2026-11-30.
3. [S3] Hacker News comments via Algolia search, query "perplexity api". https://hn.algolia.com/api/v1/search?query=perplexity%20api&tags=comment&hitsPerPage=15. 2026-06-28. Accessed 2026-11-30.
4. [S4] Stackmatix, Reddit Ads Minimum Spend. https://www.stackmatix.com/blog/reddit-ads-minimum-spend. 2026-03-09. Accessed 2026-11-30.
5. [S5] Search summary: X Ads budget and learning (Draft.dev, X help centre). https://draft.dev/learn/x-ads-quickstart-guide-saas ; https://business.x.com/en/help/campaign-editing-and-optimization/intro-to-optimizing. 2026. Snippet. Accessed 2026-11-30.
6. [S6] TLDR advertise, AI engineers audience; search summary on TLDR price. https://advertise.tldr.tech/audiences/ai-engineers/. Undated. Snippet. Accessed 2026-11-30.
7. [S7] Dupple, Newsletter Advertising Cost in 2026. https://dupple.com/learn/newsletter-advertising-cost-2026. 2026-04-23, rebuilt 2026-11-04. Accessed 2026-11-30.
8. [S8] Search summary: Reddit learning phase (unverified mirror). https://papaya-kheer-4b8a70.netlify.app/advertise/manage/learning-phase. Undated. Snippet. Accessed 2026-11-30.
9. [S9] officeholidays.com, USA 2027 (from state.json setup.holidays). https://www.officeholidays.com/countries/usa/2027. Checked 2026-11-30.
10. [S10] ctaio.dev, AI conferences guide (reused). https://ctaio.dev/en/guides/ai-conferences/. 2026-10-23. Accessed 2026-11-30.
11. [S11] AI Engineer World's Fair 2027 (reused). https://www.ai.engineer/worldsfair/2027. Undated.
12. [S12] daily.dev, Developer Paid Media Benchmarks 2026 (reused). https://business.daily.dev/resources/developer-paid-media-benchmarks-2026-cpm-cpc-ctr-by-channel/. 2026-10-29.
13. [S13] Idlen, Developer Advertising Benchmarks 2026 (reused). https://www.idlen.io/blog/developer-advertising-benchmarks-2026/. 2026-01-20.
14. [S14] Toolradar, Cost Per Lead Benchmarks for B2B SaaS 2026 (reused). https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas. 2026-04-23.
15. [S15] Lenny's Newsletter with OpenView, free-to-paid conversion (reused). https://www.lennysnewsletter.com/p/what-is-a-good-free-to-paid-conversion. 2023-08-01.
16. [S16] Campaign Lab playbook §6 (internal): Google 30 conversions in 30 days; LinkedIn about 50 conversions a month, $10 a day and $100 minimum. Internal.
17. [S17] earlier internal run (04-market.json, the earlier full run (2026-11-30)): demand, CTR, reach and competitor rows. Internal.
