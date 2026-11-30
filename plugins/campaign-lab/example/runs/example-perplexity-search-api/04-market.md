# 04 Market research: Perplexity, Perplexity Search API (US, mixed mode)

- **Step:** 04-market · **Agent:** market-researcher · **Run:** runs/example-perplexity-search-api
- **Written:** 2026-11-30 · **Status:** complete (with gaps, see Gaps) · **Mode:** mixed · **Company/product:** perplexity / search-api (Perplexity Search API, on the Perplexity API Platform)
- **Connections:** none; public research only. No search-volume source connected, so RV4 applies: no searches spent on volumes. The keyword list for the Keyword Planner check stays in the Keywords section below (no CSV).
- **Baseline:** none (first run for this company). **Reused:** none.

## Summary

- Buyers type solution and comparison queries ("best web search api for llm", "tavily vs exa/brave/perplexity", "search api for ai agents") and many add "reddit". They also type own-brand queries ("perplexity api key", "pricing", "credits", "key free"). All of this is a typed-demand proxy; volumes are not found. [S2] (04-F1, 04-F2)
- The €20k test is judged on **cost per sign-up (cost per lead) first**; cost per MQL is a low-confidence range. Lead = API sign-up with an API key; MQL = sign-up that buys credits. Sources give **$18–$300 per sign-up on most channels** (per-channel ranges in the table below; crowded Google $300–$1,500, Reddit $150–$800, X $500–$2,500). Cost per MQL = cost per sign-up ÷ sign-up-to-credit-purchase rate; the rate is the same proxy as before (3–8%, developer median 5% free-to-paid, OpenView survey 2023), public data only for credit purchases. That gives **derived $225 (in-IDE) to $10,000 per MQL on the core channels** (the newsletter primary ad's $80–$400 is Toolradar's per-MQL figure, listed separately; its cost per sign-up could not be read), far higher on crowded Google, Reddit and X; central (5%) about $360–$6,000. Lowest cost: developer-native (in-IDE, native, newsletter lead-gen placements). All derived, US-weighted vendor data. [S3, S4, S5, S17] (04-F15, 04-F16)
- **Proposed ceiling for the strategist: €667–€1,333 per MQL** (floor-driven: €20,000 ÷ 30 MQLs and ÷ 15 MQLs, playbook §6). It is an assumption, not derived from deal value (: connect HubSpot for your deal values). Most channels' typical derived cost is above it. (04-F17, 04-D1)
- Organic: Ahrefs (observational, 2026-02-04) finds AI Overviews cut CTR by 58% at position one and 38.8% at position four [S6]. A separate randomized field study (1,065 US desktop users, working paper, unreviewed; reported by Search Engine Journal, snippet only) found organic clicks on triggered queries down 38% [S7]. The two measure different things; the range 0.38–0.58 combines them and is a downside scenario for informational queries, not one study's result. Comparison queries are dominated by competitor listicles. [S6, S7] (04-F18, 04-F19)
- Competitors invest in integrations and content: Tavily has an MCP server (2.5k stars), SDKs and about 5 posts visible in 7 weeks; Exa posts 1–7 per month. Perplexity's GitHub org page shows no Search API SDK or cookbook among the 10 repos listed (check manually). [S21–S24] (04-F20)
- Note: Sonar was retired on 27 Sep 2026; this file covers the Perplexity Search API only. [S29] (04-F5)

## Search demand

All rows are **proxy** (Google autocomplete, US, English, fetched 2026-11-30). Trend direction is `could not be read`: Google Trends pages are not readable by the research tools, so the index must be exported manually. Absolute volume: not found. [S2]

| Term | Language | Country | Trend direction | Proxy source / suggestions seen |
|---|---|---|---|---|
| web search api for llm | en | US | public data only | autocomplete: "free", "best", "cheapest", "google", "best ... reddit", "free ... reddit" [S2] |
| search api for ai agents | en | US | public data only | autocomplete: "web search api for ai agents", "best", "free", "google" [S2] |
| perplexity api | en | US | public data only | "key", "pricing", "cost", "login", "platform", "console", "credits", "models", "key free" [S2] |
| tavily vs | en | US | public data only | "firecrawl", "exa", "brave", "perplexity", "serp api", "parallel", "apify" [S2] |
| perplexity sonar api vs (query people still type for the retired name) | en | US | public data only | "perplexity search api vs sonar", also "difference between sonar and radar" (name collision) [S2] |
| how to add web search to llm | en | US | public data only | "... to local llm" [S2] |
| rag web search api / llm with real-time web access api | en | US | public data only | single suggestion each, thin typed demand [S2] |
| llm hallucination citations api | en | US | public data only | no suggestions (not a typed phrase) [S2] |

## Buyer language by role

Reddit, X, LinkedIn and YouTube were not read (RV1): "From public Reddit data. Connect Reddit Data API for more depth." (same for X API, LinkedIn Community Management API, YouTube Data API v3). Manual check links: reddit.com/search?q=web+search+api+llm, news.ycombinator.com search for "search API agents". The Hacker News search returned only vendor and editorial posts, so **no verbatim buyer quotes were obtained**. What follows is typed queries (buyer words) and editorial or vendor paraphrase of buyer pain, labelled as such. Confidence: low to medium.

| Role | Words | Theme | Type |
|---|---|---|---|
| Developer / AI engineer | "best web search api for llm reddit", "cheapest web search api for llm", "free web search api for llm" | price sensitivity, wants community validation | buyer typed query [S2] |
| Developer / AI engineer | "perplexity api key free", "perplexity api credits" | free access, credits | buyer typed query [S2] |
| AI engineer (agents) | "the differences compound when your agent runs search loops overnight" | unattended reliability | vendor comparison (Rhumb) [S18] |
| AI engineer | "no graceful degradation, just 429s" | rate-limit behaviour | vendor comparison on Exa [S18] |
| AI engineer | "you get an answer, not raw results to reason over" | the older Perplexity answer API returned synthesis, not raw results (Search API returns ranked results) | vendor comparison on Perplexity [S18] |
| AI engineer | "the answer looks authoritative but may contain errors" | hallucination risk in synthesized answers | vendor comparison [S18] |
| Product team / engineering lead | "making total cost harder to estimate in production" | cost predictability | competitor (Linkup) benchmark, snippet [S19] |
| Product team | "dependency on Google is a business risk" | vendor/index independence | vendor comparison on Serper [S18] |

Themes: (1) price and free tier; (2) raw results versus synthesized answers and who controls citations; (3) reliability and rate-limit behaviour for unattended agents; (4) cost predictability (a review notes every call to the older Perplexity answer API carried a request fee on top of tokens [S19, snippet]); (5) comparison shopping among Tavily, Exa, Brave, Firecrawl, Perplexity.

## Channels and trade media

Relevance for Perplexity Search API developer sign-ups (US):

| Channel | Relevance | Why / data |
|---|---|---|
| Google Search | high | Typed comparison and brand queries above. Dev-niche CPC $12–$30 (vendor claims) against $5.42 all-industry average (WordStream 2026) [S3, S30]. SERPs for "best search API" are dominated by vendor listicles (Firecrawl, Brave, You.com, Tavily, Composio) [S20]. |
| Developer newsletters | high | TLDR AI 1.15–1.2M subscribers, 47% open (site-stated); The Rundown AI 2.1M, 54.8%; The Neuron 700k, 45%; Ben's Bites 120–150k, 31–37%; Techpresso 820k, 37% (publisher claims, unaudited) [S14, S15]. |
| Developer-native networks (daily.dev, EthicalAds, Carbon) | medium | EthicalAds CPM $3.10–$8.00, $1,000 minimum, CTR about 0.12%; Carbon CTR 0.8–2.1% (seller claim) [S16]. 67% of developers use ad blockers (daily.dev claim) [S3]. |
| GitHub / Hugging Face | high (organic) | Competitors ship SDKs, MCP servers, cookbooks, LangChain/Dify plugins [S23]. Hugging Face not checked: manual check. |
| Reddit, X, LinkedIn, YouTube | medium | Not read (RV1). Paid benchmarks only (below). |
| Sponsored articles | medium | See below. |
| Developer events | medium | See Timing. |

**Newsletters, effective CPM** (price ÷ real opens × 1,000):

| Outlet | Audience, open rate | Price | Effective CPM |
|---|---|---|---|
| DevOps'ish | "7000+", 46% open, 10% click (seller, no method) [S16] | $750 per week (effective 2026-01-18) | $750 ÷ (7,000 × 0.46) × 1,000 = about $233 (derived; list is "7000+", so a ceiling on CPM) |
| TLDR (AI, Tech, Data) | 1.15M / 1.6M / 630k, 47% / 48% / 30% [S14] | not published; a May page capture said "$2,700 - $18,000" for opportunities (snippet, stale) | not found |
| The Rundown AI, The Neuron, Ben's Bites, Techpresso, Superhuman AI | see above [S15] | each quotes its own rate; none printed | not found |

**Sponsored articles** (`data.sponsored_articles`): Smashing Magazine EUR 5,000 per article, site reach 514k monthly page views (site, not per article) [S28, earlier run]. HackerNoon, DZone, The New Stack, InfoQ, DEV, Hashnode: price and reach: public data only (no public media kit found; a search summary quoted a Hashnode price that the cited page does not contain, so it was dropped). Smashing's audience is web design/dev, not AI engineering: weak fit. No per-article reach is published anywhere found.

## Timing calendar (Feb–Nov 2027)

Launch 2027-02-01. US federal holidays and the Christmas to New Year period are in `state.json` (setup.holidays); notably 2027-02-15 Washington's Birthday, 2027-05-31 Memorial Day, 2027-06-18 Juneteenth (observed), 2027-07-05 Independence Day (observed), 2027-09-06 Labor Day, 2027-11-11 Veterans Day, 2027-11-25 Thanksgiving.

| Date | Event | Source |
|---|---|---|
| 2027-03-08 to 03-10 | HumanX, Las Vegas | [S12] |
| 2027-03-15 to 03-18 | NVIDIA GTC, San Jose (organiser FAQ also lists 14–18) | [S12] |
| 2027-04-05 to 04-08 | RSAC, San Francisco (security, low fit) | [S12] |
| 2027-04-13 to 04-15 | Google Cloud Next, Las Vegas | [S12] |
| May 2027, dates TBA | Microsoft Build; Google I/O (usually May, announced in Q1) | [S12, S13] |
| 2027-06-21 to 06-24 | Databricks Data + AI Summit, San Francisco (single ranking site; confirm) | [S13] |
| 2027-06-29 to 07-01 | AI Engineer World's Fair, Moscone West, San Francisco; target 10,000 (7,500 in 2026) | [S11] |
| 2027-08-02 to 08-05 | Ai4, Las Vegas | [S12] |
| 2027-09-21 to 09-23 | Dreamforce, San Francisco | [S12] |
| late Nov to early Dec 2027 (projected) | AWS re:Invent, outside or at the edge of the window; no official dates | [S13] |

No February 2027 event found. PyCon US 2027 and OpenAI DevDay: dates not found. Seasonality of demand: could not be read (Trends not readable). Events are research input only (physical events are out of scope).

## Benchmarks changed

Appended to `benchmarks/channels.md` (region and segment on every row): developer-audience paid benchmarks, developer newsletters and networks, sign-up-to-credit-purchase proxy rates, derived developer-API cost per MQL, AI-answer click loss and CTR, LinkedIn reach per post. Existing rows untouched.

## Cost per sign-up and cost per MQL by channel (dev-API sign-ups)

**Judged first on cost per sign-up (cost per lead, CPL), stated per channel in the second column; cost per MQL is a low-confidence range.** **Method.** Lead = API sign-up with an API key; MQL = sign-up that buys credits. Most sources report cost per sign-up, trial or "MQL" defined as a trial sign-up (Toolradar: "someone who signed up for a demo, trial, or high-value content asset" [S17]), which equals our lead. Cost per MQL = cost per sign-up ÷ sign-up-to-credit-purchase rate, `derived`. The rate is the same proxy as before (general free-to-paid conversion, public data only for credit purchases): **3–8%**. Anchors: developer-focused median free-to-paid 5% (OpenView/Lenny survey, 1,000+ products, 2023-08-01; paying within six months) [S5]; "3%-5% good, 6%-8% great" for freemium self-serve [S5]; ChartMogul median 8% across 200 B2B products (search summary) [S32]. The rate is for general free-to-paid, not a credit purchase: **assumption**, likely different for an API with prepaid credits. Low = low CPL ÷ 8%; high = high CPL ÷ 3%. Region: the sources do not state one; US-weighted assumed. $ not converted.

| Channel | Cost per sign-up (CPL), primary | Cost per MQL, derived (CPL ÷ 3–8% sign-up-to-credit-purchase), low confidence | At 5% | Source (date) | Confidence |
|---|---|---|---|---|---|
| Google Search, dev niche | $100–$300 per trial sign-up (Idlen text; its own per-$1,000 table implies $40–$67) | $1,250–$10,000 | $2,000–$6,000 | Idlen (2026-01-20) [S4] | low, vendor |
| Google Search, non-branded uncrowded, B2B SaaS | $80–$300 | $1,000–$10,000 | $1,600–$6,000 | Toolradar (2026-04-23) [S17] | low |
| Google Search, non-branded crowded | $300–$1,500 | $3,750–$50,000 | $6,000–$30,000 | Toolradar [S17] | low |
| LinkedIn Ads, developer audience | $80–$200 per lead | $1,000–$6,667 | $1,600–$4,000 | daily.dev citing adpredictor.ai (updated 2026-10-29) [S3] | low |
| Native developer platforms / newsletters | $50–$150 per qualified lead | $625–$5,000 | $1,000–$3,000 | Idlen; daily.dev [S3, S4] | low |
| Newsletter, lead-gen placement | $25–$150 per lead | $313–$5,000 | $500–$3,000 | Toolradar [S17] | low, seller |
| Newsletter, primary ad (mid-tier) | could not be read (the source gives no per-sign-up figure) | $80–$400 per MQL, reported by Toolradar (its MQL = demo, trial or content sign-up, not our credit-buying MQL); not derived | n/a | Toolradar [S17] | low, seller |
| In-IDE ads (developer-native, not in the baseline channel list) | about $18–$29 per trial (derived by Idlen from trials per $1,000) | $225–$967 | $360–$580 | Idlen [S4] | very low, vendor |
| Reddit Ads | $150–$800 | $1,875–$26,667 | $3,000–$16,000 | Toolradar [S17] | low |
| X Ads | $500–$2,500 | $6,250–$83,333 | $10,000–$50,000 | Toolradar [S17] | low |
| Content / SEO (organic, amortized) | $500–$3,000 | $6,250–$100,000 | $10,000–$60,000 | Toolradar [S17] | very low; organic intent is likely higher-converting, untested |

Comparison with the target: Setup left it to research (inputs §2 "research decides"). Only in-IDE and the low ends of native/newsletter lead-gen reach the proposed ceiling below at 5%; Google, LinkedIn, Reddit and X do not unless the real sign-up-to-credit-purchase rate is above 8%. A GA4 or Stripe-side measurement of credit purchases would settle this; no connection exists.

**Proposed cost-per-MQL ceiling (for the strategist, assumption): €667–€1,333.** Derivation (playbook §6, floor): test budget = cost per conversion × 30 conversions, and 15–20 conversions give a first signal; €20,000 ÷ 30 = €667; €20,000 ÷ 15 = €1,333. If the strategist reserves budget for organic time or production, the ceiling falls in proportion. It is not derived from deal value (inputs §9: connect HubSpot for your deal values). EUR and USD are not converted here. At research-typical cost per MQL the €20,000 test would buy roughly 3–55 MQLs depending on channel (inferred from the table: $20,000 ÷ $360 to ÷ $6,000 at 5%, ignoring FX), so a gated measurement run is the realistic reading.

## Demand gaps

1. **Neutral comparison and integration content.** "tavily vs ..." and "best ... reddit" queries show shopping behaviour; SERP results seen are vendor listicles [S20]. Gap: an engineering-grade comparison with real cost per 1,000 queries and citation behaviour, honest about the Perplexity Search API's raw ranked results versus synthesized answers. (inferred)
2. **Retired-name confusion.** "perplexity search api vs sonar" is still typed (a query for the retired name), and "sonar" collides with unrelated meanings ("difference between sonar and radar") [S2]. Pricing page lists Search API $5 per 1,000 requests, Fast Search $1 per 1,000, Agent API web search $0.0025 per call [S1]. Gap: one page that says which Perplexity API Platform product to use when.
3. **Framework and MCP presence.** Tavily has MCP, Python and JS SDKs, cookbook, LangChain and Dify forks [S23]; Perplexity's org page lists none of these among 10 of 63 repos [S24]. Gap if confirmed manually.
4. **Cost predictability** and **citation control** are recurring pain themes [S18, S19]: little first-party content addresses them (inferred).

## Changes since baseline

No baseline: first run for this company.

## Keywords (mixed mode)

No volume source: volumes: public data only for every keyword (RV4). To fill: export the list below into Google Ads Keyword Planner (US, English), or connect the Google Ads Keyword Planner API. "From public Google search data. Connect Google Ads Keyword Planner API for more depth." Difficulty is `inferred` from the results seen (vendor domains dominating comparison queries); "position now" was not checked (no Google logged-out check was run; the search tool is not a Google SERP). Ranked by intent first (product, price, solution, informational).

| Term | Intent | Volume | Difficulty (inferred) | Company position today | Source |
|---|---|---|---|---|---|
| perplexity api pricing | price | not found | easy (own docs rank for it in the results seen) | not checked | [S2] |
| perplexity api cost | price | not found | easy | not checked | [S2] |
| perplexity api key | product | not found | easy | not checked | [S2] |
| perplexity api credits | product | not found | easy | not checked | [S2] |
| perplexity sonar api (typed for the retired name) | product | not found | moderate (name collision) | not checked | [S2] |
| perplexity search api vs sonar (typed for the retired name) | solution | not found | easy | not checked | [S2] |
| cheapest web search api for llm | price | not found | hard | not checked | [S2] |
| free web search api for llm | price | not found | hard | not checked | [S2] |
| tavily vs perplexity | solution | not found | moderate | not checked | [S2] |
| best web search api for llm | solution | not found | hard (vendor listicles) | not checked | [S2, S20] |
| search api for ai agents | solution | not found | hard | not checked | [S2] |
| rag web search api | solution | not found | moderate | not checked | [S2] |
| how to add web search to llm | informational | not found | moderate | not checked | [S2] |
| what is llm grounding | informational | not found | hard | not checked | inferred |

Full list for Keyword Planner (keyword, language, country; all en, US): perplexity api; perplexity api key; perplexity api pricing; perplexity api cost; perplexity api credits; perplexity search api; perplexity api vs tavily; tavily vs perplexity; exa vs perplexity api; web search api for llm; best web search api for llm; cheapest web search api for llm; free web search api for llm; search api for ai agents; best search api for ai agents; web search api for ai agents; rag web search api; llm api with web search and citations; grounded llm api; real-time web search api for llm; brave search api alternative; tavily alternative; serpapi alternative for llm; how to add web search to llm; how to give llm internet access; how to reduce llm hallucinations with web search; what is llm grounding; search api pricing per 1000 requests; mcp web search server; perplexity api python example.

## CTR by position (US)

A complete sourced table for positions 1–10 was not found; AWR's page shows charts, not text. What is sourced:

| Position | With AI answer | Without | Source |
|---|---|---|---|
| 1 | 3.6% | 22.6% | First Page Sage (2026-09-22), vendor panel, US-weighted [S10] |
| 3 | 0.8% | 5.8% | same [S10] |
| 10 | 0.1% | 0.5% | same [S10] |
| 1 and 2 combined, desktop | 10.04% | 29.05% | AWR Q2 2026 via secondary summary, US (snippet) [S8] |
| 1, mobile | 8.51% | 35.95% | same [S8] |

Relative CTR change when an AI Overview is present (Ahrefs, 300,000 keywords, informational, Dec 2023 vs Dec 2025): position 1 −58.0%, 2 −50.8%, 3 −46.4%, 4 −38.8%, 5 −32.6%, 6 −30.5%, 7 −29.7%, 8 −28.8%, 9 −29.7%, 10 −19.4% [S6]. Positions 2, 4–9 absolute CTR: not found. The sources disagree on magnitudes (different methods and query mixes); all are from 2026, so they reflect AI answers.

## Click loss (downside)

Range **0.38–0.58** of clicks on affected (informational) queries, basis `study`: Ahrefs −58% at position 1 (observational, 2026-02-04) [S6]; randomized field study of 1,065 US desktop users, −38% (reported as 39.8% by another summary; working paper, not peer reviewed) [S7, S31]. Other claims: Pew 8% versus 15% click rate with and without an AI summary (about −47%, derived) and Seer −61% (snippets, `claim`) [S31]. How much of the Search API keyword set triggers AI Overviews: public data only; price and brand queries likely trigger fewer (inferred, untested).

## Competitors' organic presence

`01-competitors.json` did not exist yet (wave 1 runs in parallel); competitors below are those found in research. Top-10 keywords per competitor: public data only (no SEO tool). Reach and traffic are not public; all figures are proxies. Personal posting: public data only (LinkedIn and X not read, RV1).

| Competitor | Blog cadence (proxy) | GitHub / developer presence (proxy) | Notes |
|---|---|---|---|
| Tavily | 7 posts visible Oct 9 to Nov 18 2026 (85 total on listing); product, benchmark, comparison, customer story | org about 1k followers; tavily-mcp 2.5k stars, tavily-python 1.4k, cookbook; LangChain, Dify and watsonx integration repos [S21, S23] | publishes a "Tavily vs Gemini grounding" comparison and an EU residency post |
| Exa | Nov 3, Oct 7, other months 1–2 posts (listing may be incomplete) | not fetched | claims $100M annualized revenue (company post 2026-10-13); ranks #1 on a third-party index (own claim) [S22] |
| Brave, Firecrawl, You.com, Linkup, Composio, SerpApi | each publishes a "best search API 2026" listicle seen in results [S20] | not fetched | vendor listicles occupy comparison SERPs; self-ranking, treat as claims |
| Perplexity (own) | public data only | org 2.8k followers, 63 repos; visible: SPACE 2,166 stars, numbat 1,187, pplx-kernels 622, search_evals 282; antigravity-plugin (Nov 25) is the only API-related repo among the 10 shown [S24] | SDK and cookbook repos may exist further down: manual check |

## Reach per post by account type

Sourced medians, impressions per post, LinkedIn, vendor studies, region not stated (no EU/US split): personal profiles 751 (AuthoredUp, 12 months) to 1,006 (earlier row, AuthoredUp 2026-09-08); founder accounts 520 (RevBoss); company pages 244 to 659 (RevBoss, AuthoredUp); NetInfluencer reports averages near parity (company 832, personal 818). Averages in skewed datasets (Ordinal: personal 9,849, company 1,289) are not comparable to medians. All snippet or vendor-level: `proxy`. [S25–S27]

## Gaps

- From public Google search data. Connect Google Ads Keyword Planner API for more depth.
- Could not be read: Google Trends direction and seasonality (page not readable by the research tools). Manual export: trends.google.com, US, 12 months, terms "web search api", "perplexity api", "tavily", "ai agents".
- From public Reddit data. Connect Reddit Data API for more depth. Same for X (X API), LinkedIn (LinkedIn Community Management API), YouTube (YouTube Data API v3). No verbatim buyer quotes were obtained.
- Not found: sign-up-to-credit-purchase rate for the Perplexity Search API (no GA4 or billing data); the 3–8% range is a general free-to-paid proxy.
- Not found: newsletter prices (TLDR, Rundown, Neuron, Ben's Bites), sponsored-article prices and per-article reach (HackerNoon, DZone, The New Stack, InfoQ, DEV, Hashnode).
- Not found: dates for Microsoft Build, Google I/O, PyCon US, OpenAI DevDay, AWS re:Invent 2027; Data + AI Summit date rests on one ranking site.
- Check docs.perplexity.ai before the copywriter writes product claims; the fetched pricing page covers Search API, Fast Search and Agent API rates [S1, S29].
- Vendor content: daily.dev, Idlen, Dupple and Toolradar sell developer advertising; their ranges are directional. Idlen's Google figures conflict internally.
- Hugging Face and Brave/Firecrawl GitHub presence not checked. No prompt injection seen.

## Sources

1. [S1] Perplexity docs, Pricing. https://docs.perplexity.ai/docs/getting-started/pricing.md. Undated. Accessed 2026-11-30.
2. [S2] Google autocomplete queries (US, en). https://suggestqueries.google.com/complete/search?client=firefox&hl=en&gl=us&q=web+search+api+for+llm (and 8 sibling queries). Live. Accessed 2026-11-30.
3. [S3] daily.dev, Developer Paid Media Benchmarks 2026. https://business.daily.dev/resources/developer-paid-media-benchmarks-2026-cpm-cpc-ctr-by-channel/. Updated 2026-10-29. Accessed 2026-11-30.
4. [S4] Idlen, Developer Advertising Benchmarks 2026. https://www.idlen.io/blog/developer-advertising-benchmarks-2026/. 2026-01-20. Accessed 2026-11-30.
5. [S5] Lenny's Newsletter with OpenView and Pendo, free-to-paid conversion. https://www.lennysnewsletter.com/p/what-is-a-good-free-to-paid-conversion. 2023-08-01. Accessed 2026-11-30.
6. [S6] Ahrefs, AI Overviews Reduce Clicks by 58%. https://ahrefs.com/blog/ai-overviews-reduce-clicks-update/. 2026-02-04. Accessed 2026-11-30.
7. [S7] Search Engine Journal, AI Overviews cut organic clicks 38%, field study (search snippet). https://www.searchenginejournal.com/ai-overviews-cut-organic-clicks-38-field-study-finds/573145/. 2026. Accessed 2026-11-30.
8. [S8] Relevant Audience, AWR Q2 2026 desktop and mobile CTR (search snippet). https://www.relevantaudience.com/seo/google-desktop-ctr-fell-mobile-rose-q2-2026-awr/. 2026. Accessed 2026-11-30.
9. [S9] Advanced Web Ranking CTR study page (no figures in text). https://www.advancedwebranking.com/ctrstudy. Accessed 2026-11-30.
10. [S10] benchmarks/channels.md row, First Page Sage organic CTR (2026-09-22); earlier internal run. Internal.
11. [S11] AI Engineer World's Fair 2027. https://www.ai.engineer/worldsfair/2027. Undated. Accessed 2026-11-30.
12. [S12] ctaio.dev, AI conferences guide. https://ctaio.dev/en/guides/ai-conferences/. 2026-10-23, updated 2026-11-19. Accessed 2026-11-30.
13. [S13] Search summaries for Microsoft Build, Google I/O, Data + AI Summit, PyCon US, re:Invent 2027 (snippet). https://uvik.net/blog/data-conferences/ ; https://www.python.org/events/python-events/2175/. 2026. Accessed 2026-11-30.
14. [S14] TLDR advertise, AI engineers audience. https://advertise.tldr.tech/audiences/ai-engineers/. Undated. Accessed 2026-11-30.
15. [S15] Dupple, Best Tech Newsletters to Advertise In. https://dupple.com/learn/best-tech-newsletters-to-advertise-in.md. 2026-04-24, updated 2026-11. Accessed 2026-11-30.
16. [S16] Dupple, Developer Advertising Channels Compared. https://dupple.com/learn/developer-advertising-channels-compared. 2026-11-11. Accessed 2026-11-30.
17. [S17] Toolradar, Cost Per Lead Benchmarks for B2B SaaS 2026. https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas. 2026-04-23, updated 2026-11-05. Accessed 2026-11-30.
18. [S18] Rhumb on DEV Community, Exa vs Tavily vs Serper vs Brave. https://dev.to/supertrained/exa-vs-tavily-vs-serper-vs-brave-search-for-ai-agents-an-score-comparison-2l1g. 2026-03-30. Accessed 2026-11-30.
19. [S19] Linkup, Cheapest AI Search API benchmark (search snippet, competitor). https://www.linkup.so/blog/cheapest-ai-search-api-benchmark. 2026. Accessed 2026-11-30.
20. [S20] Search results: Firecrawl, Brave, You.com, Composio "best search APIs 2026". https://www.firecrawl.dev/blog/best-search-tools-for-agents.md ; https://brave.com/learn/best-search-api-2026 ; https://you.com/resources/best-web-search-apis-for-ai-agents. 2026. Accessed 2026-11-30.
21. [S21] Tavily blog. https://www.tavily.com/blog. Live. Accessed 2026-11-30.
22. [S22] Exa blog. https://exa.ai/blog. Live. Accessed 2026-11-30.
23. [S23] GitHub, tavily-ai organization. https://github.com/tavily-ai. Live. Accessed 2026-11-30.
24. [S24] GitHub, perplexityai organization. https://github.com/perplexityai. Live. Accessed 2026-11-30.
25. [S25] AuthoredUp LinkedIn company page benchmark (search snippet). https://authoredup.com/tools/linkedin-company-page-benchmark. 2026. Accessed 2026-11-30.
26. [S26] NetInfluencer, LinkedIn engagement study (search snippet). https://www.netinfluencer.com/linkedin-engagement-shifts-toward-clicks-as-visible-metrics-decline-study-finds/. 2026. Accessed 2026-11-30.
27. [S27] RevBoss, founder-led marketing benchmarks (search snippet). https://www.revboss.com/founder-led-marketing-benchmarks.md. 2026. Accessed 2026-11-30.
28. [S28] Smashing Magazine, Advertise. https://smashingmagazine.com/advertise. Oct 2026 (earlier run); appeared in this run's results. Accessed 2026-11-30.
29. [S29] Search summary on Perplexity API pricing and the retirement of the older answer API (snippet, unverified). https://docs.perplexity.ai/getting-started/pricing. 2026. Accessed 2026-11-30.
30. [S30] WordStream, 2026 Google Ads benchmarks (search snippet). https://wordstream.com/blog/2026-google-ads-benchmarks. 2026. Accessed 2026-11-30.
31. [S31] DEV Community summary of randomized AI Overviews study, with Pew and Seer figures (snippet). https://dev.to/mr_manushukla/ai-overviews-cut-clicks-398-the-first-randomized-study-and-what-it-changes-for-2026-content-2el1. 2026. Accessed 2026-11-30.
32. [S32] ChartMogul, SaaS Conversion Report (search snippet, 8% median). https://chartmogul.com/reports/saas-conversion-report-2/. 2026. Accessed 2026-11-30.
