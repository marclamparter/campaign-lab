# Step 3: Ads analysis

- Agent: ads-analyst. Run: `runs/example-perplexity-search-api` (Perplexity, Perplexity Search API on the Perplexity API Platform, US, mixed; Sonar was retired on 27 Sep 2026). Written 2026-11-30. Status: **partial** (LinkedIn unreadable; Google ad text and run length are manual checks).
- Windows: 90 days = 2026-09-01 to 2026-11-30; last 30 days = 2026-11-01 to 2026-11-30. Country: US. Checked 2026-11-30.
- Reach, spend, clicks and cost per lead of competitor ads are not public. Ad count, run length and format variety are **proxies**.

## Summary

- Perplexity's own Meta ads sell Perplexity Computer and the consumer app. No Perplexity Search API or Agent API ad was found [S12, S18] (observed).
- You.com is the only competitor with its own developer-API ads on Meta: 5 creative groups, started 2026-10-10 to 2026-11-18, built on accuracy claims, CTA "Learn More" [S16] (observed).
- Google (US, 90 days): Tavily 60, You.com 50, Parallel 47, Exa 37, Brave 18, Perplexity about 200, Kagi 0 [S1 to S7]. Counts are domain-level, not API-only.
- LinkedIn could not be read: the library ignored the advertiser filter [S20]. All LinkedIn cells are `unknown`.
- None of the ad copy read mentions free credits or an API key; no 2026 developer newsletter or podcast sponsorship was found.

## Ad activity

Library status: `found` = ads read; `none` = "no ads found in [library, filter, date]"; `unknown` = could not be read. Run length: Meta start date to 2026-11-30. Google detail pages show no text, format or dates, so formats and longest run are manual checks.

### Segment: Baseline (Perplexity)

| Competitor | Library | Active ads (90d) | New in last 30d | Longest run | Formats |
|---|---|---|---|---|---|
| Perplexity | Google (perplexity.ai) | about 200 (display cap likely) [S1] | about 200 (cap) | manual check | manual check |
| Perplexity | Meta | first 30 of ~2,000 keyword results read; own-page ads about 24 [S12] | 1 seen (started 2026-11-10); the rest of the ~2,000 results not read | 103 days (from 2026-08-19) | video, image, creator video |
| Perplexity | LinkedIn | unknown | unknown | unknown | unknown |

### Segment: Search and grounding APIs for agents

| Competitor | Library | Active ads (90d) | New in last 30d | Longest run | Formats |
|---|---|---|---|---|---|
| Tavily | Google (tavily.com) | 60 (any time ~200) [S2] | 50 | manual check | manual check |
| Tavily | Meta | none of its own [S13] | 0 | n/a (third-party ad 112 days) | n/a |
| Tavily | LinkedIn | unknown | unknown | unknown | unknown |
| Exa | Google (exa.ai) | 37 [S3] | 28 | manual check | manual check |
| Exa | Meta | none of its own [S14] | 0 | n/a | n/a |
| Exa | LinkedIn | unknown | unknown | unknown | unknown |
| Parallel | Google (parallel.ai) | 47 [S4] | 40 | manual check | manual check |
| Parallel | Meta | none found in loaded results [S15] | 0 | n/a | n/a |
| Parallel | LinkedIn | unknown | unknown | unknown | unknown |

### Segment: Frontier-model APIs with built-in web search

| Competitor | Library | Active ads (90d) | New in last 30d | Longest run | Formats |
|---|---|---|---|---|---|
| OpenAI | Google | openai.com about 300 (consumer-heavy); platform.openai.com 0 [S8] | not read | manual check | manual check |
| Anthropic | Google | anthropic.com 7; platform.claude.com 0 [S9] | not read | manual check | manual check |
| Google (Gemini API) | Google (ai.google.dev) | 0 (no ads found) [S10] | 0 | n/a | n/a |
| xAI | Google (x.ai) | about 400 (includes Grok app; cap likely) [S11] | not read | manual check | manual check |
| all four | Meta | unknown (not checked) | unknown | unknown | unknown |
| all four | LinkedIn | unknown | unknown | unknown | unknown |

### Segment: AI search engines' developer APIs

| Competitor | Library | Active ads (90d) | New in last 30d | Longest run | Formats |
|---|---|---|---|---|---|
| Brave | Google (brave.com) | 18 (browser-heavy); api-dashboard.search.brave.com 0 [S7] | not read | manual check | manual check |
| Brave | Meta / LinkedIn | unknown | unknown | unknown | unknown |
| You.com | Google (you.com) | 50 [S5] | 16 | manual check | manual check |
| You.com | Meta | 5 creative groups (about 72 copies) [S16] | 4 groups started since 2026-11-03 (all 5 within 90 days) | 51 days (from 2026-10-10) | image, one video |
| You.com | LinkedIn | unknown | unknown | unknown | unknown |
| Kagi | Google (kagi.com) | none [S6] | 0 | n/a | n/a |
| Kagi | Meta | none [S17] | 0 | n/a | n/a |
| Kagi | LinkedIn | unknown | unknown | unknown | unknown |

## What each competitor promotes

- **Perplexity (baseline), Meta, US** [S12] (observed): Computer ("Computer is a teammate you delegate to, not a chatbot you prompt"), the consumer app ("Unlimited cited answers"), a one-subscription multi-model pitch ("Stop paying for AI separately"), use-case ads (Shopify store, SEO, job search, grants) and creator ads tagged #PerplexityPartner. CTAs: Install now, Download, Learn More, Sign up. Offer: "Try Computer for free". Landing: perplexity.ai/computer and perplexity.ai. Audience: consumers, prosumers, small business. Nothing for developers. Perplexity's Google ads (about 200): public data only: manual check.
- **You.com, Meta, US** [S16] (observed): the Web Search API for agents. Messages: "Accuracy Your AI Can Trust" (citable sources), "Better Search = Better AI" (94.15% on SimpleQA, a vendor claim), "The API Built to Be Right", "Live Web. Smarter Answers" (built for agentic AI), and "Knowledge by You.com" (licensed feeds, 19.7 points more accurate, vendor claim). Proof-led, no price or credits in copy. CTA Learn More.
- **Tavily and Exa, Meta** [S13, S14] (observed): no ads of their own; each appears as a customer in a partner's ad (MongoDB from 2026-08-10; Cognition "up to $65K in Devin credits and grants" from 2026-11-24).
- **Tavily, Exa, Parallel, You.com, Google** (observed counts only): 37 to 60 ads each in 90 days, most still running in November. What they say is not readable in the library detail pages (manual check). Inferred: continuous Google buying, likely search intent; no text read.
- **OpenAI, Anthropic, Google, xAI** (observed): nothing on their developer-platform domains. Domain-wide counts (OpenAI about 300, xAI about 400) are consumer-app ads and not API-specific.
- **Kagi** (observed): no ads in Google or Meta for the period.

## Longest-running ads (proxy, Meta start date to 2026-11-30)

| Ad | Advertiser | Started | Run (days) | Source |
|---|---|---|---|---|
| Shopify use-case ad ("20+ AI models run your Shopify store") | Perplexity AI | 2026-08-19 | 103 | S12 |
| "Try Computer for free" (Sign up) | Perplexity AI | 2026-08-21 | 101 | S12 |
| "Unlimited cited answers" (Download) | Perplexity AI | 2026-08-24 | 98 | S12 |
| Creator video, #PerplexityPartner | Perplexity AI partner | 2026-08-27 | 95 | S12 |
| MongoDB case study naming Tavily | MongoDB (third party) | 2026-08-10 | 112 | S13 |
| "The API Built to Be Right" | You.com | 2026-10-10 | 51 | S16 |

Run length shows how long an ad was kept, a proxy for performance only. No developer-API ad of Perplexity exists to rank. Google run lengths: manual check.

## Sponsored trade media

- No 2026 sponsored article, banner or newsletter ad, and no developer podcast sponsorship, was found for Perplexity or the 10 competitors (2 searches, 1 fetch; not exhaustive) [S21].
- Dated example outside the 12-month window: Brave sponsored The Cognitive Revolution (episode 2024-06-15), offering "Try the Brave search API for free for up to 2000 queries per month" [S21] (observed).
- Search snippets mention Brave API use at an AlphaSignal newsletter hackathon (unverified, snippet only).

## Openings (observations; the strategist decides)

1. **Developer-API ads from Perplexity**: none found in Meta; its Meta spend goes to Computer. The developer audience is not bought there by Perplexity.
2. **Only one rival (You.com) buys developer-API ads on Meta**, on accuracy proof. Message not used in the copy read: a free API key or credits in minutes (inferred from [S16] copy and the step 1 credit offers).
3. **Google is where the search-API segment spends** (37 to 60 ads each). The copy is unmapped (manual check), so the message gap on Google is unknown.
4. **Frontier-model vendors run no Google ads on their developer domains.** Their search tool reaches developers through docs and product.
5. **Partner-funded customer-story ads** exist for Tavily and Exa; none seen for the Perplexity Search API.
6. **Sponsorship of developer media** (newsletters, podcasts) shows no 2026 activity among these 11; the one dated example is Brave in 2024.

## Changes since baseline

No earlier `03-ads.json` in `runs/`; this run is the baseline.

## Gaps

- From public LinkedIn data. Connect LinkedIn Community Management API for more depth. The Ad Library page returned 6,449,896 unfiltered ads (the advertiser filter was not applied by URL, and the browser tool cannot type into it) [S20]. Manual check: https://www.linkedin.com/ad-library/search, company filter, country US, for all 11.
- Real failure: WebFetch got HTTP 403 from the LinkedIn and Meta libraries; the browser read Meta and Google.
- Google detail pages show no ad text, format, first-seen date or run length [S22]: manual check for Tavily, Exa, Parallel, You.com, Perplexity.
- Google counts are domain-level; "~200" and "~400" look like display caps. Advertiser names shown for tavily.com (AlphaAI Technologies, Inc.) and you.com (SUSEA INC.) are not confirmed as those companies' own accounts.
- Meta keyword search is not advertiser search: Exa (~31 results) and Parallel (~400, noise) results were other advertisers; own-page ads outside the loaded results are possible. Meta not checked for Brave, OpenAI, Anthropic, Gemini API, xAI.
- Google 30-day counts read only for Perplexity, Tavily, Exa, Parallel, You.com.
- TikTok library not read (outside scope for a developer API).
- Budget used: 3 searches (cap 15), 5 fetches (cap 40), about 30 browser reads, 11 `cl-teardown ads` link builds.

## Sources

1. S1 Google Ads Transparency, perplexity.ai: https://adstransparency.google.com/?region=US&domain=perplexity.ai&start-date=2026-09-01&end-date=2026-11-30 (undated; accessed 2026-11-30)
2. S2 Google Ads Transparency, tavily.com: https://adstransparency.google.com/?region=US&domain=tavily.com&start-date=2026-09-01&end-date=2026-11-30 (accessed 2026-11-30)
3. S3 Google Ads Transparency, exa.ai: https://adstransparency.google.com/?region=US&domain=exa.ai&start-date=2026-09-01&end-date=2026-11-30 (accessed 2026-11-30)
4. S4 Google Ads Transparency, parallel.ai: https://adstransparency.google.com/?region=US&domain=parallel.ai&start-date=2026-09-01&end-date=2026-11-30 (accessed 2026-11-30)
5. S5 Google Ads Transparency, you.com: https://adstransparency.google.com/?region=US&domain=you.com&start-date=2026-09-01&end-date=2026-11-30 (accessed 2026-11-30)
6. S6 Google Ads Transparency, kagi.com: https://adstransparency.google.com/?region=US&domain=kagi.com&start-date=2026-09-01&end-date=2026-11-30 (accessed 2026-11-30)
7. S7 Google Ads Transparency, brave.com: https://adstransparency.google.com/?region=US&domain=brave.com&start-date=2026-09-01&end-date=2026-11-30 (accessed 2026-11-30)
8. S8 Google Ads Transparency, openai.com and platform.openai.com: https://adstransparency.google.com/?region=US&domain=openai.com&start-date=2026-09-01&end-date=2026-11-30 (accessed 2026-11-30)
9. S9 Google Ads Transparency, anthropic.com and platform.claude.com: https://adstransparency.google.com/?region=US&domain=anthropic.com&start-date=2026-09-01&end-date=2026-11-30 (accessed 2026-11-30)
10. S10 Google Ads Transparency, ai.google.dev: https://adstransparency.google.com/?region=US&domain=ai.google.dev&start-date=2026-09-01&end-date=2026-11-30 (accessed 2026-11-30)
11. S11 Google Ads Transparency, x.ai: https://adstransparency.google.com/?region=US&domain=x.ai&start-date=2026-09-01&end-date=2026-11-30 (accessed 2026-11-30)
12. S12 Meta Ad Library, Perplexity: https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&q=Perplexity&search_type=keyword_unordered (accessed 2026-11-30)
13. S13 Meta Ad Library, Tavily: https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&q=Tavily&search_type=keyword_unordered (accessed 2026-11-30)
14. S14 Meta Ad Library, exa.ai: https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&q=exa.ai&search_type=keyword_unordered (accessed 2026-11-30)
15. S15 Meta Ad Library, parallel.ai: https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&q=parallel.ai&search_type=keyword_unordered (accessed 2026-11-30)
16. S16 Meta Ad Library, you.com: https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&q=you.com&search_type=keyword_unordered (accessed 2026-11-30)
17. S17 Meta Ad Library, kagi.com: https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&q=kagi.com&search_type=keyword_unordered (accessed 2026-11-30)
18. S18 Meta Ad Library, exact phrase "Perplexity API" (no results): https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&q=Perplexity%20API&search_type=keyword_exact_phrase (accessed 2026-11-30)
19. S19 Meta Ad Library, "Sonar API" (noise only): https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&q=Sonar%20API&search_type=keyword_unordered (accessed 2026-11-30)
20. S20 LinkedIn Ad Library search (filter not applied): https://www.linkedin.com/ad-library/search?companyName=Perplexity&countries=US (accessed 2026-11-30)
21. S21 The Cognitive Revolution, Building Brave, sponsor note: https://www.cognitiverevolution.ai/building-brave-private-search-one-ai-layer-at-a-time-with-josep-m-pujol/ (published 2024-06-15; accessed 2026-11-30)
22. S22 Google Ads Transparency, example ad detail page: https://adstransparency.google.com/advertiser/AR11421841456373956609/creative/CR08034545576315977729?region=US (accessed 2026-11-30)
