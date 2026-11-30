# 03 Ads: Perplexity Search API, run 2 (quick, changes since baseline)

- Step: 03-ads | Agent: ads-analyst | Run: runs/example-perplexity-search-api | Written: 2026-11-30 | Status: partial
- Scope: US, last 90 days (2026-09-01 to 2026-11-30), last 30 flagged. Counts only (RV1). Product name: Perplexity Search API (Sonar API retired 27 Sep 2026).
- Reused: Perplexity's own Meta ads and You.com's developer-API Meta ads from the baseline run (2026-11-30), not re-read [S13].

## Summary

- Nothing changed since the baseline: this is a same-day re-read (2026-11-30), and every Google count equals it [S1, S2, S5, S6, S7, S8]. Changes need a later date to show.
- Tavily (60 ads in 90 days, 50 in the last 30) and Exa (37, 28) are the only two of the five that buy Google traffic at scale [S1, S2, S7, S8]. Counts are a proxy, domain-level.
- New entrant AWS (Bedrock AgentCore Web Search, GA 2026-11-10 [S14]): 0 Google ads on aws.amazon.com [S3] and no AgentCore Web Search ad identified in Meta (about 910 noisy results, copy not read) [S9]. Its launch looks docs- and news-led (inferred).
- OpenAI shows 0 Google ads on platform.openai.com [S4] and none on Meta under "OpenAI API" [S12]. Brave shows 18 Google ads domain-wide (mostly browser) [S5] and none on Meta under "Brave Search API" [S10].
- Perplexity: no Search API ad on Meta [S11]; its visible ads sell Computer and the consumer app (baseline).
- LinkedIn not read: manual check.

## Ad activity (US, checked 2026-11-30)

| Segment | Competitor | Google 90d | Google last 30d | Meta | LinkedIn | Longest run / formats |
|---|---|---|---|---|---|---|
| Search and grounding APIs | Tavily | 60 | 50 | none own (baseline) | unknown | unknown (manual) |
| Search and grounding APIs | Exa | 37 | 28 | none own (baseline) | unknown | unknown (manual) |
| Search and grounding APIs | Amazon Bedrock AgentCore Web Search (new) | 0 (aws.amazon.com) | 0 | none identified, about 910 noisy keyword results | unknown | n/a |
| Frontier-model APIs | OpenAI | 0 (platform.openai.com) | 0 | none (about 6 results, other advertisers) | unknown | n/a |
| AI search engines' APIs | Brave | 18 (brave.com, domain-wide) | not read | none ("Brave Search API": no ads) | unknown | n/a |
| Baseline | Perplexity | about 200 (display cap, mostly consumer) | not read | no Search API ads; Computer and app ads (baseline) | unknown | up to 103 days, video (baseline) |

Longest run, format and ad text for Google ads are manual checks (detail pages show none of them).

## What each competitor promotes

- Tavily, Exa: Google paid traffic, message unmapped (text not readable) [S1, S2]. In the baseline both appear on Meta only inside other firms' customer-story ads.
- AWS: no paid ad found; the offer (GA, $7 per 1,000 queries) is in the announcement [S14].
- OpenAI, Brave: no API-specific ad found.
- Perplexity: Computer and the consumer app, not the API (baseline, observed).

## Longest-running ads

Not measurable here (no first-seen date in the libraries read). Baseline: Perplexity Computer ads up to 103 days (proxy).

## Sponsored trade media

Not searched this run. Baseline: none found in 2026 for any of the 11; Brave sponsored a developer podcast in 2024 (free 2,000-query tier).

## Openings (observations; the strategist decides)

1. Paid search for web search API terms is bought by two vendors (Tavily, Exa) in this window, not by AWS, OpenAI or Brave [S1-S5].
2. No competitor runs a Meta ad under its exact API phrase; You.com's baseline campaign is the only developer-API creative seen.
3. AWS has no visible paid push in its first three weeks of GA (inferred from 0 Google and no identified Meta ads).
4. No paid message about migrating from the retired API was found from anyone.

## Changes since baseline (the earlier full run (2026-11-30), 2026-11-30)

- No count changed (same day). Added: AWS AgentCore Web Search (no baseline): 0 Google ads, no confirmed Meta ads. OpenAI Meta cell moved from unknown to "none surfaced". Brave and Perplexity Meta exact-phrase cells moved from unknown/none to "no ads match".

## Gaps

- From public LinkedIn data. Connect LinkedIn Community Management API for more depth. LinkedIn Ad Library not read (RV1; filter ignored in baseline).
- Google detail pages show no text, format, first-seen or run length: manual check with the links below.
- aws.amazon.com and brave.com counts are domain-wide; "0" for AWS means no AWS ads at all in the window.
- Meta keyword search is not advertiser search; "none" means none surfaced.
- Sponsored trade media not re-searched. Reach, spend and cost per lead are not public; counts and run length are proxies.

Manual checks: LinkedIn Ad Library https://www.linkedin.com/ad-library/search ; Google detail pages for Tavily and Exa; Meta advertiser view for AWS.

## Sources

S1 Google Ads Transparency, tavily.com 90d https://adstransparency.google.com/?region=US&domain=tavily.com&start-date=2026-09-01&end-date=2026-11-30 (accessed 2026-11-30)
S2 same, exa.ai https://adstransparency.google.com/?region=US&domain=exa.ai&start-date=2026-09-01&end-date=2026-11-30
S3 same, aws.amazon.com https://adstransparency.google.com/?region=US&domain=aws.amazon.com&start-date=2026-09-01&end-date=2026-11-30
S4 same, platform.openai.com https://adstransparency.google.com/?region=US&domain=platform.openai.com&start-date=2026-09-01&end-date=2026-11-30
S5 same, brave.com https://adstransparency.google.com/?region=US&domain=brave.com&start-date=2026-09-01&end-date=2026-11-30
S6 same, perplexity.ai https://adstransparency.google.com/?region=US&domain=perplexity.ai&start-date=2026-09-01&end-date=2026-11-30
S7 tavily.com last 30d https://adstransparency.google.com/?region=US&domain=tavily.com&start-date=2026-11-01&end-date=2026-11-30
S8 exa.ai last 30d https://adstransparency.google.com/?region=US&domain=exa.ai&start-date=2026-11-01&end-date=2026-11-30
S9 Meta Ad Library, AgentCore https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&q=AgentCore&search_type=keyword_unordered
S10 Meta, "Brave Search API" https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&q=Brave%20Search%20API&search_type=keyword_exact_phrase
S11 Meta, "Perplexity Search API" https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&q=Perplexity%20Search%20API&search_type=keyword_exact_phrase
S12 Meta, "OpenAI API" https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&q=OpenAI%20API&search_type=keyword_exact_phrase
S13 earlier internal run (03-ads.json, 2026-11-30), baseline
S14 AgentCore Web Search GA, 2026-11-10 https://letsdatascience.com/news/amazon-bedrock-agentcore-web-search-api-reaches-general-avai-c9deadc2
