# Step 1: Competitors (quick run)

- Agent: competitor scout | Run: runs/example-perplexity-search-api | Written: 2026-11-30 | Status: complete
- Company: perplexity | Product: search-api ("Perplexity Search API"; Sonar API was retired on 27 Sep 2026) | Region: US | Mode: mixed
- Caps used: 2 searches, 7 fetches. Baseline: the earlier full run's 01-competitors.json (same day).

## Summary

- First list reused; only new entrants and price or launch changes checked.
- One new entrant added: Amazon Bedrock AgentCore Web Search API, GA 2026-11-10, $7 per 1,000 queries [S30] (01-F2).
- Perplexity Search API list prices unchanged: $5.00 per 1,000 requests, Fast Search $1.00 per 1,000 [S27] (01-F1).
- Parallel says its $1 and $5 tiers match Perplexity's list prices (page updated 2026-11-22) [S32]; Exa Lite $4 per 1,000 with $10 free monthly [S29].
- Watch only: DeepSeek Search and Fetch, Cloudflare Web Search API (beta).
- Paid and shared channels: public data only (RV1, step 3).

## Segments

All three are `inferred` (the inputs file's segment column is empty). Unchanged from the first list.

| Segment | What it is | Competitors (rank order) |
|---|---|---|
| Search and grounding APIs for agents | Developer APIs returning ranked, cleaned web results or content for an LLM or agent | Tavily, Exa, Parallel, Amazon Bedrock AgentCore Web Search (new) |
| Frontier-model APIs with built-in web search | Web search tool inside the model provider's API, returning cited answers | OpenAI, Anthropic, Google (Gemini API), xAI |
| AI search engines' developer APIs | Search engines with their own index or AI answers that sell a search or answer API | Brave, You.com, Kagi |

## Shortlist

| Segment | Rank | Competitor | Why it competes for the same buyer | HQ / markets | Main channels | Positioning | Sources |
|---|---|---|---|---|---|---|---|
| Search and grounding | 1 | Tavily | Developers wiring web context into agents; claims 3M+ developers; $0.008 per credit, 1,000 free credits per month | US | Owned, GitHub, Earned | "Connect your AI agents to the web" | S4, S5, S18, S28 |
| Search and grounding | 2 | Exa | Developers wanting agent search; Lite $4 per 1,000, $10 free monthly; versus-Perplexity page | US | Owned, GitHub, Earned | "The world's data for AI agents" | S6, S7, S19, S29 |
| Search and grounding | 3 | Parallel | Agent web search; prices $1 and $5 per 1,000 equal Perplexity's; comparison article updated 2026-11-22 | US | Owned, Earned | "Web search built for AI scale" | S8, S9, S32 |
| Search and grounding | 4 (new) | Amazon Bedrock AgentCore Web Search | Developers building custom agent loops; direct API, ranked results with text extracts; US East and West; $7 per 1,000 | US (AWS) | Owned, Earned | Direct API from an Amazon-operated web index | S30 |
| Frontier-model | 1 | OpenAI | Same job inside the OpenAI API | US | Owned | Web search tool with inline citations | S13 |
| Frontier-model | 2 | Anthropic | Same job inside the Claude API; $10 per 1,000 plus tokens | US | Owned | Real-time web content with cited sources | S14 |
| Frontier-model | 3 | Google (Gemini API) | 5,000 free queries per month then $14 per 1,000 | US | Owned | Grounding with Google Search | S15 |
| Frontier-model | 4 | xAI | Same job inside the xAI API | US | Owned | Web Search tool for Grok | S16 |
| AI search engines | 1 | Brave | Own-index Search, LLM Context, Answers with citations | US | Owned, Community | "Quality in. Quality out." | S10, S21 |
| AI search engines | 2 | You.com | Web Search API for agents and RAG; $100 free credits | US | Owned | "Ground your AI in the live web" | S11, S12 |
| AI search engines | 3 | Kagi | FastGPT answer API; lowest confidence | US | Owned | FastGPT answer API | S23 |

Ranks, HQ and positioning for the ten reused names are from the first list (2026-11-30), not rechecked.

## Brand-level note

None found within Perplexity Search API scope. AWS is a rival here and also a Perplexity purchase channel (AWS Marketplace credits from $1,000, inputs file §6) (01-F7, inferred).

## Method check

Source: AIMultiple, Agentic search benchmark, 2026-11-10 (https://aimultiple.com/agentic-search), reused from the first list and not re-fetched. Independent of the vendors.

| Name | Decision | Reason |
|---|---|---|
| Brave | keep | Own evidence on its API page |
| Exa | keep | Developer search API, Series C |
| Parallel | keep | Agent web search API, top accuracy in the test |
| Tavily | keep | Agent web API, acquired by Nebius |
| Firecrawl | skip | Primary job is scraping and extraction |

Amazon was added on its own evidence (S30), not from the overview, so `added` stays false.

## PESO per competitor

Reused names: unchanged from the first list. Paid: unknown for all (ad libraries are step 3). Shared: not read (RV1); the links are saved in the first list. New entry:

- Amazon Bedrock AgentCore Web Search. Paid: unknown. Earned: GA coverage 2026-11-10 [S30]. Shared: not checked. Owned: AWS announcement and AgentCore developer guide [S30]. Main channels (judged on visible effort): Owned, Earned.

## Community and developer presence

Reused from the first list (GitHub stars as of 2026-11-30): Exa MCP about 5.3k, Tavily MCP 2.5k, Brave goggles-quickstart 787, Parallel cookbook 139; Hugging Face none found. Amazon: not checked.

## Changes since baseline (the earlier full run (2026-11-30))

- New: Amazon Bedrock AgentCore Web Search API, GA 2026-11-10 [S30].
- Price check, observed today: Perplexity Search API $5.00 and Fast Search $1.00 per 1,000 [S27] (baseline had "about $5"; no change). Exa Lite $4, deep $12 per 1,000 [S29]. Tavily $0.008 per credit [S28]. Parallel $1 and $5 per 1,000 [S32].
- New comparison content: Parallel's Perplexity comparison, page updated 2026-11-22 [S32].
- Not observed on Perplexity's pricing page: free credits (as of 2026-11-30).

## Gaps and openings

- Price does not separate Perplexity: Parallel matches both tiers ($1, $5); Serper matches $1 (snippet). Frontier-model search is $10 to $14 per 1,000 plus tokens.
- Competitors offer free credits (Exa $10 monthly, Tavily 1,000 credits monthly, You.com $100); none seen on Perplexity's pricing page.
- Open-source MCP servers are the competitors' developer hook (Exa 5.3k, Tavily 2.5k); none Search API-specific seen for Perplexity (reused).
- Cloud platforms (AWS GA, Cloudflare beta) sell search inside existing billing and IAM; Perplexity already sells on AWS Marketplace.
- Versus content naming Perplexity comes from Exa, You.com, Parallel and others; Perplexity's own comparison content not checked.

## Also seen

- DeepSeek Search and Fetch API: launched 2026-10-17, $0.75 per 1,000 from 2026-11-01 [S31, third party]; US buyer fit not checked (watch).
- Cloudflare Web Search API: announced 2026-10-02, open beta via AI Gateway [S33, snippet unverified; fetch returned 403] (watch).
- Yep (Ahrefs, snippet only), Firecrawl (skip), Linkup, Valyu, Serper, SerpApi, Jina, OpenRouter (reseller).

## Reused (from the earlier full run (2026-11-30), 2026-11-30)

Segments and their ranking; ten shortlist entries with positioning, PESO, community and HQ; brand note; cross-check against AIMultiple and its keep/skip table; the Sonar retirement; sources S1, S4 to S16, S18 to S21, S23, S26.

## Gaps (missing data)

- From public LinkedIn data. Connect LinkedIn Community Management API for more depth.
- From public X data. Connect X API for more depth.
- From public YouTube data. Connect YouTube Data API v3 for more depth.
- From public Reddit data. Connect Reddit Data API for more depth.
- Paid: ad libraries are step 3.
- Cloudflare page returned HTTP 403; facts are from a search snippet.
- Quick scope: only pricing re-read for Perplexity, Tavily, Exa, Parallel; PESO and community for reused names not rechecked; no new independent overview fetched.
- Inputs file competitor segments and community channels are empty; segments inferred.

## Sources

IDs follow the first list; S27 to S33 are new.

1. S1 AIMultiple agentic search benchmark, https://aimultiple.com/agentic-search, 2026-11-10, accessed 2026-11-30 (reused)
2. S4 Tavily homepage, https://www.tavily.com, undated (reused)
3. S5 Nebius newsroom, Tavily acquisition, https://nebius.com/newsroom/nebius-announces-agreement-to-acquire-tavily-to-add-agentic-search-to-its-ai-cloud-platform, 2026-02-10 (reused)
4. S6 Exa homepage, https://exa.ai, undated (reused)
5. S7 Exa Series C, https://exa.ai/blog/announcing-series-c, 2026-05-20 (reused)
6. S8 Parallel homepage, https://parallel.ai, undated (reused)
7. S9 Parallel Series B, https://parallel.ai/ai/blog/series-b, 2026-04 (reused)
8. S10 Brave Search API, https://brave.com/search/api/, undated (reused)
9. S11 You.com APIs, https://you.com/apis, undated (reused)
10. S12 You.com Series C, https://you.com/resources/series-c, 2025-09-03 (reused)
11. S13 OpenAI web search guide, https://developers.openai.com/api/docs/guides/tools-web-search, undated (reused)
12. S14 Anthropic web search tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool, undated (reused)
13. S15 Gemini grounding, https://aistudio.google.com/docs/google-search, undated (reused)
14. S16 xAI search tools, https://docs.x.ai/docs/guides/tools/search-tools, undated (reused)
15. S18 to S21 GitHub orgs (Tavily, Exa, Parallel, Brave), https://github.com/tavily-ai, https://github.com/exa-labs, https://github.com/parallel-web, https://github.com/brave (reused)
16. S23 Kagi API pricing, https://kagi.com/api/pricing (reused)
17. S26 cloro, Perplexity API alternatives (third party with its own products), https://cloro.dev/comparisons/perplexity-api-alternatives/ (reused)
18. S27 Perplexity docs pricing, https://docs.perplexity.ai/docs/getting-started/pricing.md, undated, accessed 2026-11-30
19. S28 Tavily pricing, https://www.tavily.com/pricing, undated, accessed 2026-11-30
20. S29 Exa pricing, https://exa.ai/pricing, undated, accessed 2026-11-30
21. S30 Let's Data Science, Amazon Bedrock AgentCore Web Search API GA, https://letsdatascience.com/news/amazon-bedrock-agentcore-web-search-api-reaches-general-avai-c9deadc2, 2026-11-10, accessed 2026-11-30
22. S31 Startupik, DeepSeek search API cost (third party), https://startupik.com/deepseek-search-api-ai-agent-cost/, undated, accessed 2026-11-30
23. S32 Parallel, Perplexity Search API vs Parallel Search API, https://parallel.ai/articles/perplexity-search-api-vs-parallel-search-api, updated 2026-11-22, accessed 2026-11-30
24. S33 FourWeekMBA, Cloudflare Web Search API pricing (snippet only, 403), https://fourweekmba.com/ai-cloudflare-web-search-api-pricing-agents/, 2026-10-02, accessed 2026-11-30
