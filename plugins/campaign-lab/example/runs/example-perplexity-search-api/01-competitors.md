# 01 Competitors: Perplexity, Perplexity Search API (US)

- **Step:** 01-competitors, competitor scout
- **Run:** runs/example-perplexity-search-api (mode: mixed, full run, lead gen)
- **Written:** 2026-11-30
- **Status:** complete (shared-channel activity and paid: public data only; see Gaps)
- **Depth:** quick scan. No baseline run or watch exists for Perplexity, so "Changes since baseline" is empty.

## Summary

- 10 competitors in 3 segments for Perplexity Search API buyers in the US: search/grounding APIs for agents (Tavily, Exa, Parallel), frontier-model APIs with built-in web search (OpenAI, Anthropic, Google Gemini, xAI), and AI search engines' developer APIs (Brave, You.com, Kagi).
- **Product naming:** the run's product is the Perplexity Search API on the Perplexity API Platform (slug `search-api`), next to the Agent API and related APIs [S2]. Note: Sonar was retired on 27 Sep 2026 [S26]; Perplexity's docs recommend the Agent API "for all new projects" [S3].
- The two search/grounding vendors with the most developer pull in public data are Tavily (3M+ developers claimed, 2.5k-star MCP server, acquired by Nebius in Feb 2026) and Exa ($250M Series C in May 2026, 5.3k-star MCP server).
- Frontier-model tools price web search at about $10 to $14 per 1,000 calls plus tokens (Anthropic $10, Google $14 after 5,000 free per month); the search-API segment lists about $1 to $5 per 1,000 [S14, S15, S2, S4-S11].
- Independent cross-check: AIMultiple's agentic-search benchmark (updated 2026-11-10) lists Brave, Exa, Firecrawl, Parallel, Perplexity and Tavily [S1]. Five are in the shortlist; Firecrawl is skipped (different primary job).
- Every search-API and search-engine competitor publishes "alternatives" or "versus" content that names Perplexity or Tavily; Perplexity's own comparison content was not checked (see Gaps and openings).

## Segments

| Product | Segment | What it is | Why a segment | Label | Competitors (rank order) |
|---|---|---|---|---|---|
| search-api | Search and grounding APIs for agents | Developer APIs that return ranked, cleaned web results or content for an LLM or agent to use | Inputs file column is empty; proposed from research. Same buyer (developer building an agent or RAG app), same job (give the model live web context) [S1, S4, S6, S8] | inferred | Tavily, Exa, Parallel |
| search-api | Frontier-model APIs with built-in web search | A web search tool inside the model provider's own API; the model decides when to search and returns cited answers | Same buyer picks "add the vendor's own search tool" instead of a second API; named as Perplexity API alternatives in third-party comparisons [S26, S13-S16] | inferred | OpenAI, Anthropic, Google Gemini, xAI |
| search-api | AI search engines' developer APIs | Search engines with their own index or AI answer product that also sell a search or answer API | Closest to the Perplexity API Platform's "answer with citations" job; Brave's Answers endpoint is OpenAI-SDK compatible [S10, S11, S23] | inferred | Brave, You.com, Kagi |

## Shortlist

Rank is within the segment. Ranking basis is stated per row; "market presence" is inferred from public developer-count claims, funding and GitHub stars (proxies, not usage).

| Segment | Rank | Competitor | Product line competed | Why it competes for the same buyer | HQ / markets | Main channels | Positioning line | Sources |
|---|---|---|---|---|---|---|---|---|
| Search and grounding APIs for agents | 1 | Tavily | Search API, Agent API | Developers wiring live web context into agents; listed first in Perplexity API alternatives roundups; claims 3M+ developers | Israel-founded, now part of Nebius (US listed); sells in US | Owned (blog, comparison pages), Community (GitHub MCP, forum), Earned (acquisition) | "Connect your AI agents to the web" | S4, S5, S18, S26 |
| Search and grounding APIs for agents | 2 | Exa | Search API | Developers wanting search for agents; has a dedicated "versus Perplexity" page; claims 900,000+ developers | San Francisco; US | Owned (blog, versus pages), Community (GitHub MCP), Earned (Series C) | "The world's data for AI agents" | S6, S7, S19 |
| Search and grounding APIs for agents | 3 | Parallel | Search API, Task API | Developers and enterprises buying agent web search; top answer accuracy in the independent AIMultiple test | Palo Alto or San Francisco (sources conflict); US | Owned (articles, benchmarks), Earned (Series B) | "Web search built for AI scale" | S8, S9, S1, S20 |
| Frontier-model APIs with built-in web search | 1 | OpenAI | Responses API web_search tool | Developers already on OpenAI models can add cited web answers without a second vendor; named as a Perplexity API alternative | US | Owned (docs), Community (developer forum) | Web search tool that answers "with sourced citations" | S13, S26 |
| Frontier-model APIs with built-in web search | 2 | Anthropic | Claude API web search tool | Same job inside the Claude API; $10 per 1,000 searches plus tokens; named as a Perplexity API alternative | US | Owned (docs) | Gives Claude "direct access to real-time web content" | S14, S26 |
| Frontier-model APIs with built-in web search | 3 | Google (Gemini API) | Grounding with Google Search | Same job inside the Gemini API; 5,000 free queries per month, then $14 per 1,000 | US | Owned (docs) | Grounding connects Gemini to "real-time web content" | S15, S26 |
| Frontier-model APIs with built-in web search | 4 | xAI | Grok web search tool | Same job inside the xAI API, also callable through the OpenAI Responses API format | US | Owned (docs) | "search the web in real-time and browse web pages" | S16 |
| AI search engines' developer APIs | 1 | Brave | Search API, LLM Context, Answers | Own-index search plus an Answers endpoint with citations, the closest like-for-like to Perplexity's answer-with-citations offer; customers named include Together.ai, Snowflake, Mistral AI | US (HQ not confirmed on a fetched page) | Owned (API page, guides), Community (forum, GitHub) | "Quality in. Quality out." | S10, S21 |
| AI search engines' developer APIs | 2 | You.com | Web Search API | Developers building agents and RAG; $100 free credits; frequent comparison content | San Francisco (per search result); US | Owned (resources), Earned (Series C, Sep 2025, outside 12 months) | "Ground your AI in the live web" | S11, S12 |
| AI search engines' developer APIs | 3 | Kagi | FastGPT, Search API | Answer-with-sources API (FastGPT) for developers; prepaid credits. Lowest confidence: only pricing and docs seen | US presence not confirmed | Owned (API docs) | FastGPT: answer API with web search (docs) | S23 |

Rank reasons. Segment 1: Tavily and Exa are the two names with the largest public developer counts and open-source tooling; Parallel ranks third on a smaller community but the best independent accuracy score. Segment 2: ranked on inferred developer reach; no usage figures are public here, so the order is a judgment, not a measurement. Segment 3: Brave first for its own index and customer list; You.com second; Kagi third on thin evidence.

## Brand-level note

No rival was found that competes with Perplexity as a whole across product lines in this run's scope (only one product in the run). Observation: OpenAI, Google and Anthropic also compete with Perplexity's consumer search product, not only its API, but this run did not research the consumer side [none sourced]. Brand-level rivals: none found within Perplexity Search API scope.

## Method check

Independent overview: AIMultiple, "Agentic search" benchmark, six vendors, updated 2026-11-10 (download note 2026-11-18) [S1]. Not a vendor page. It ranks configurations, not vendors; it tests Perplexity's Search API.

| Name | Decision | Reason |
|---|---|---|
| Brave | keep | Own evidence: Search API, LLM Context and Answers for AI developers [S10]. In shortlist. |
| Exa | keep | Own evidence: "900,000+ developers" claim, Series C [S6, S7]. In shortlist. |
| Parallel | keep | Own evidence: Search API for agents, Series B [S8, S9]. In shortlist. |
| Tavily | keep | Own evidence: homepage, Nebius acquisition [S4, S5]. In shortlist. |
| Firecrawl | skip | Primary job is scraping and extraction; its Search endpoint is secondary [S24]; also past the cap for the segment. Listed under Also seen. |
| Perplexity | n/a | The company itself (tested via its Search API). |

Names in the shortlist that the overview lacks (OpenAI, Anthropic, Google, xAI, You.com, Kagi) came from the segment-2 and segment-3 search and are supported by their own pages [S11, S13-S16, S23].

## PESO per competitor

Lookback: social and ads 90 days (last 30 flagged), PR 12 months. Paid is "unknown" for all: ad libraries are read in step 3. Shared channels (LinkedIn, X, YouTube, Reddit) were not fetched (RV1). For each: From public LinkedIn data. Connect LinkedIn Community Management API for more depth. From public X data. Connect X API for more depth. From public YouTube data. Connect YouTube Data API v3 for more depth. From public Reddit data. Connect Reddit Data API for more depth.

"Main channels" is inferred from what was visible on owned pages, press and GitHub; it is not a measure of spend.

| Competitor | Paid | Earned (12 months) | Shared | Owned | Main channels and how judged |
|---|---|---|---|---|---|
| Tavily | unknown | Nebius acquisition announced 2026-02-10, covered by several outlets [S5]; $25M Series A listed on its press page, undated [S4] | links not fetched | Blog, press room, events, community forum, comparison pages vs Exa and Parallel [S4] | Owned content, GitHub, earned: most visible items on homepage and search [inferred] |
| Exa | unknown | Series C $250M, 2026-05-20, several outlets [S7] | links not fetched | Blog, /versus pages (Perplexity, Tavily) seen in search results [S6] | Owned comparison content and GitHub MCP (5.3k stars) [inferred] |
| Parallel | unknown | Series B $100M, April 2026 [S9] | links not fetched | Many dated articles in Oct and Nov 2026 (alternatives, benchmarks) seen in search results [S8] | Owned benchmark and comparison content [inferred] |
| Brave | unknown | none checked | X account @bravesearchapi linked [S10]; activity not read | API page, "best search API 2026" guide, community forum [S10] | Owned guides, forum [inferred] |
| You.com | unknown | Series C 2025-09-03, outside 12 months [S12] | X and LinkedIn linked [S11]; activity not read | Resources pages dated 2026-04-13, 2026-07-14, 2026-09-04 seen in search results [S11] | Owned comparison content, GitHub eval harness [inferred] |
| OpenAI | unknown | none checked | not read | Docs; developer forum threads on web search billing seen [S13] | Owned docs [inferred] |
| Anthropic | unknown | none checked | not read | Docs [S14] | Owned docs [inferred] |
| Google (Gemini) | unknown | none checked | not read | Docs [S15] | Owned docs [inferred] |
| xAI | unknown | none checked | not read | Docs [S16] | Owned docs [inferred] |
| Kagi | unknown | none checked | not read | API docs and pricing page [S23] | Owned docs [inferred] |

## Community and developer presence

Observed 2026-11-30 from GitHub organisation pages. Stars are a proxy for developer interest, not usage. Hugging Face: a search found no organisation page for Tavily, Exa, Parallel or Brave; the pages were not fetched, so "none found" is a search result, not a confirmed absence.

| Company | GitHub | Hugging Face | Developer forum |
|---|---|---|---|
| Perplexity (baseline) | 10 of 63 repos visible: search_evals 282 stars, antigravity-plugin (updated 2026-11-25); no Search API SDK or cookbook among the visible repos [S17] | none found | community.perplexity.ai has threads on the retired API, including one on its move to the Agents API [S25] |
| Tavily | tavily-mcp 2.5k, tavily-python 1.4k, tavily-cookbook updated 2026-11-29 [S18] | none found | community.tavily.com linked [S4] |
| Exa | exa-mcp-server about 5.3k (updated 2026-11-21), exa-py 240, exa-js 134 [S19] | none found | none listed on homepage [S6] |
| Parallel | parallel-cookbook 139, SDKs under 40 stars, updated 2026-11-24 [S20] | none found | none listed [S8] |
| Brave | goggles-quickstart 787 stars; no Search API SDK or MCP repo visible in 10 of 261 [S21] | none found | community.brave.app [S10] |
| You.com | web-search-api-evals repo (github.com/youdotcom-oss) [S11] | none found | none listed |
| OpenAI, Anthropic, Google, xAI, Kagi | not checked (platform vendors; docs are the developer channel) | not checked | OpenAI community forum has web search billing threads [S13 area, search result] |

## Gaps and openings

First read only; the strategist decides.

Segment: search and grounding APIs
- Competitors give free credits at sign-up: Exa $10 per month plus a $10 bonus [S6]; You.com $100 [S11]; Brave $5 to $20 per month [S10]. Perplexity's pricing page does not mention free credits (not observed on that page, 2026-11-30) [S2]. Check the sign-up flow before any claim.
- Open-source MCP servers are their visible developer hook (Exa 5.3k stars, Tavily 2.5k) [S18, S19]. No Search API-specific SDK or MCP repo was seen on Perplexity's GitHub page [S17], out of 10 of 63 repos shown.
- Benchmark and "alternatives" content is the main owned tactic: Parallel, Tavily, Exa, You.com, Brave, Linkup all publish it, and Perplexity's API is a named target [S22, S26]. Perplexity's own comparison pages were not checked.

Segment: frontier-model web search
- Price per 1,000 searches is $10 to $14 plus tokens [S14, S15]; Perplexity Search API is about $5 per 1,000 and Fast Search about $1 [S2]. Comparing like-for-like needs the answer-vs-results distinction (not observed in detail).
- These vendors sell through docs and the model platform; no sign-up-focused paid or content effort was checked.

Segment: AI search engines' APIs
- Brave pushes independence ("every result comes from Brave's own index", from the page summary) and enterprise compliance; Perplexity's equivalent claims were not checked [S10].
- Perplexity developer reliability complaints about the earlier API appear in third-party and forum content (outages, hallucinated results); these are buyer-voice items from one article and one review, public data only [S25, S26 area].

## Also seen

- **Firecrawl** (skip): scraping and extraction first; Search endpoint at 2 credits per 10 results; $75M funding reported 2026-09 [S24].
- **Linkup**: search API that calls itself "an API-first company"; blog post written against Perplexity's API [S22]. HQ and US presence not confirmed.
- **Valyu, Serper, SerpApi, Jina, Composio-style tool hubs**: appear in roundups only; not researched.
- **OpenRouter** (reseller of Perplexity models and web search tools): adjacent, not a competitor for the same sign-up.

## Changes since baseline

No earlier run or watch for Perplexity. Baseline created today (2026-11-30).

## Gaps (missing data)

- From public LinkedIn data. Connect LinkedIn Community Management API for more depth. (Not fetched, RV1.)
- From public X data. Connect X API for more depth.
- From public YouTube data. Connect YouTube Data API v3 for more depth.
- From public Reddit data. Connect Reddit Data API for more depth. (A DEV article cites Reddit threads about earlier API outages; not read.)
- Paid: ad libraries not read here; step 3 covers it.
- HQ not confirmed on a fetched page for Brave, Kagi, Linkup and Tavily's US footprint; Parallel's HQ sources conflict (Palo Alto vs San Francisco).
- Developer counts (Tavily 3M+, Exa 900k+) are vendor claims, not verified.
- Perplexity inputs file: industry, community channels, competitor segments were empty; segments here are `inferred`. Suggest adding GitHub to "Community and developer channels to scan".
- Hugging Face not fetched for any competitor.
- Several dated items (You.com and Parallel articles, Exa "versus" pages) come from search-result titles, not fetched pages.
- Possible prompt injection: none seen.

## Sources

| ID | Title | URL | Published | Accessed |
|---|---|---|---|---|
| S1 | AIMultiple, agentic search benchmark | https://aimultiple.com/agentic-search | updated 2026-11-10 | 2026-11-30 |
| S2 | Perplexity API pricing | https://docs.perplexity.ai/pricing | undated | 2026-11-30 |
| S3 | Perplexity docs, Sonar quickstart | https://docs.perplexity.ai/docs/sonar/quickstart | undated | 2026-11-30 |
| S4 | Tavily homepage | https://www.tavily.com | undated | 2026-11-30 |
| S5 | Nebius newsroom, agreement to acquire Tavily | https://nebius.com/newsroom/nebius-announces-agreement-to-acquire-tavily-to-add-agentic-search-to-its-ai-cloud-platform | 2026-02-10 | 2026-11-30 (search result only) |
| S6 | Exa homepage | https://exa.ai | undated | 2026-11-30 |
| S7 | Exa, announcing Series C | https://exa.ai/blog/announcing-series-c | 2026-05-20 | 2026-11-30 (search result only) |
| S8 | Parallel homepage | https://parallel.ai | undated | 2026-11-30 |
| S9 | Parallel, Series B | https://parallel.ai/ai/blog/series-b | 2026-04 | 2026-11-30 (search result only) |
| S10 | Brave Search API | https://brave.com/search/api/ | undated | 2026-11-30 |
| S11 | You.com Web Search API | https://you.com/apis | undated | 2026-11-30 |
| S12 | You.com Series C | https://you.com/resources/series-c | 2025-09-03 | 2026-11-30 (search result only) |
| S13 | OpenAI web search guide | https://developers.openai.com/api/docs/guides/tools-web-search | undated | 2026-11-30 |
| S14 | Anthropic web search tool docs | https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool | undated | 2026-11-30 |
| S15 | Gemini grounding with Google Search | https://aistudio.google.com/docs/google-search | undated | 2026-11-30 |
| S16 | xAI search tools | https://docs.x.ai/docs/guides/tools/search-tools | undated | 2026-11-30 |
| S17 | Perplexity on GitHub | https://github.com/perplexityai | live | 2026-11-30 |
| S18 | Tavily on GitHub | https://github.com/tavily-ai | live | 2026-11-30 |
| S19 | Exa on GitHub | https://github.com/exa-labs | live | 2026-11-30 |
| S20 | Parallel on GitHub | https://github.com/parallel-web | live | 2026-11-30 |
| S21 | Brave on GitHub | https://github.com/brave | live | 2026-11-30 |
| S22 | Linkup, Sonar vs Linkup | https://www.linkup.so/blog/perplexity-sonar-vs-linkup | 2025-06-10, updated 2026-08 | 2026-11-30 |
| S23 | Kagi API pricing | https://kagi.com/api/pricing | undated | 2026-11-30 (search result only) |
| S24 | Firecrawl Web Search API | https://firecrawl.dev/search | undated | 2026-11-30 (search result only) |
| S25 | Perplexity community, Sonar tag | https://community.perplexity.ai/tag/sonar | undated | 2026-11-30 (search result only) |
| S26 | cloro, Perplexity API alternatives | https://cloro.dev/comparisons/perplexity-api-alternatives/ | undated | 2026-11-30 (search result only; third party with products of its own) |
