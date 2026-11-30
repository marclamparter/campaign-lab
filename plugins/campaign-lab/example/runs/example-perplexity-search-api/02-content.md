# Step 2: Content analyst

- Agent: content analyst (wave 2). Run: `runs/example-perplexity-search-api`. Written: 2026-11-30. Company: perplexity. Product: search-api (Perplexity Search API on the Perplexity API Platform; Sonar was retired on 27 Sep 2026). Mode: mixed. Status: **partial** (shared channels not read per RV1; Perplexity's own earned coverage not researched in depth; competitor docs/changelogs read only for the four frontier vendors).
- Windows: owned content 90 days (2026-09-01 to 2026-11-30), last 30 days (November) flagged; PR 12 months. No baseline run exists (first run). All scores are **proxies** of visible effort, not reach or results. Engagement ("response") could not be observed on any owned page and is scored 2 by default.

## Summary

- **Perplexity itself (baseline):** score 19.6. Developer blog 9 posts since 2026-08-13; 6 of them in November (Context API, Monitor API, Orchestrator, effort levels, Time Machine) = 2.25x its 90-day monthly average: **spike** [S1]. The docs changelog has 65 entries Aug to Nov, 25 in November [S2]. The strongest content engine of the field by volume, but all vendor-benchmark, no customer proof.
- **Search and grounding APIs** score 6.8 to 9.4: Exa 9.4, Tavily 7.7, Parallel 6.8. Exa publishes most (13 posts in 90 days); Tavily and Parallel lean on comparison content and benchmarks.
- **Who names Perplexity's API in "vs" or "alternatives" content:** Parallel (at least 4 pages, incl. a comparison page against the retired product and its replacement), Exa (2 pages), You.com (1 page, 2026-11-17), plus third parties Linkup, Valyu, Firecrawl, cloro, DigitalOcean. Tavily, Brave, Kagi and the four frontier vendors: none seen. **Perplexity itself publishes none** in the 9 developer posts read [S1].
- **Community:** Exa's MCP server has 5.3k stars, Tavily's 2.5k, Brave's 1.6k; Perplexity's Python SDK has 86 stars and its cookbook 203 (brand file, reused). Perplexity leads on **Hugging Face** (31 models, 5 datasets); no search-API competitor has public models (Tavily and Parallel: one benchmark dataset each; Exa, Brave, You.com: none found).
- **Spikes:** Perplexity developer blog (2.25x); You.com (8 posts in 8 days, 12 to 19 Nov, baseline unknown); Tavily (possible, 2.1x on a lower-bound baseline). No other channel met the 2x rule.
- **Frontier-model vendors (OpenAI, Anthropic, Google, xAI)** publish almost nothing on web search outside docs: 0 to 4 relevant release-note entries in 90 days each. Scores -0.1 to 2.7.

## Activity score table (by segment)

Score per channel = log2(1+V) x Q + T. V = original pieces per month over 90 days. "lb" = lower bound (page showed only a part of the archive). Shared channels (LinkedIn, X, YouTube, Reddit, Meta) not scored, see Gaps.

### Baseline: Perplexity (Perplexity API Platform: Search API / Agent API developer content)

| Channel | V/month (90d) | Last 30d | Q (d/p/f/r/resp) | T | Score | Spike |
|---|---|---|---|---|---|---|
| Owned: developer blog | 2.67 (8 posts) | 6 | 3.4 (4/3/3/5/2) | +1 | 7.4 | **yes, 2.25x** |
| Owned: docs changelog | 19.7 (59 entries) | 25 | 2.8 (3/2/2/5/2) | 0 | 12.2 | no (1.27x) |
| Earned (12 months) | none found 2026-11-30, not researched in depth | | | | not scored | |
| **Total** | | | | | **19.6** | |

### Segment 1: Search and grounding APIs for agents

| Competitor | Owned blog V/mo | Q (d/p/f/r/resp) | T | Owned | Earned (12 mo) | **Total** | Spike |
|---|---|---|---|---|---|---|---|
| Exa | 4.33 (13 posts) | 4.0 (4/4/4/5/3) | -1 | 8.6 | 0.8 (2 items) | **9.4** | no (Oct had 7 posts, 1.6x; Nov 3 = 0.69x) |
| Tavily | 2.33 lb (7 posts) | 3.6 (4/4/3/5/2) | +1 | 7.3 | 0.4 (1 item) | **7.7** | possible, 5 in Nov = 2.1x of lb baseline |
| Parallel | 2.0 lb (6 dated pieces) | 3.4 (4/3/3/5/2) | +1 | 6.4 | 0.4 (1 item) | **6.8** | no (1.5x) |

### Segment 2: Frontier-model APIs with built-in web search (docs and release notes only)

| Competitor | Relevant entries (90d) | V/mo | Q | T | **Total** | Spike |
|---|---|---|---|---|---|---|
| Anthropic | 4 (Oct 6, Oct 7, Oct 20, Nov 23) | 1.33 | 2.2 | 0 | **2.7** | no |
| OpenAI | 1 (Nov 24, healthcare web search index) | 0.33 | 2.4 | +1 | **2.0** | no (n=1) |
| Google (Gemini API) | 1 borderline (Sep 17) | 0.33 | 2.2 | -1 | **-0.1** | no |
| xAI | 0 of 10 entries | 0 | n/a | 0 | **0** | no |

No blog or "vs" content was found for these four; developer-forum and social channels not read.

### Segment 3: AI search engines' developer APIs

| Competitor | Owned blog V/mo | Q (d/p/f/r/resp) | T | Earned | **Total** | Spike |
|---|---|---|---|---|---|---|
| You.com | 2.67 lb (8 posts, all 12 to 19 Nov) | 3.0 (3/3/3/4/2) | +1 | 0 (Series C 2025-09-03, outside window) | **6.6** | **burst: 8 posts in 8 days, baseline unknown** |
| Brave | 0.67 (Sep 3, Nov 12 API-related) | 3.0 (3/3/3/4/2) | +1 | none found | **3.2** | no |
| Kagi | 0 (4 posts Sep to Nov, none on the API) | n/a | 0 | none found | **0** | no |

## Per-competitor PESO findings

Paid is step 3 (`03-ads.md`). Shared: "From public LinkedIn data. Connect LinkedIn Community Management API for more depth." Same for X (X API), YouTube (YouTube Data API v3), Reddit (Reddit Data API). Links not opened: linkedin.com/company/perplexity-ai, x.com/perplexity_ai, youtube.com channel pages, reddit.com/r/perplexity_ai.

**Perplexity (baseline).** Owned: 9 developer posts, topics Agent API (2026-08-13), reusable agents (09-28), SPACE sandbox routing (10-14), Decisions API web grounding (11-04), effort levels and `ultra` (11-05), Monitor API (11-16), Context API (11-17), Orchestrator (11-17), Time Machine (11-25) [S1]. Format: blog only on the page read. Changelog by month: 6 (Aug), 15 (Sep), 19 (Oct), 25 (Nov): model additions, Batch API, Audit API, Decisions API, Image Search, Fast Search [S2]. Observed: no customer case study among the 9 posts. Earned: none found for the API in the last 12 months (TechCrunch's launch story for the earlier API product is 2025-01-21, outside the window) [S37].

**Exa.** Owned (13 posts, Sep to Nov) [S6]: Exa Flights (Nov 23), Websets V2 (Nov 17), Search in the EU (Nov 13), Monitors v2 and Podcasts (Oct 29), Exa 3.0 and "Ranks #1 on the Artificial Analysis Search Index" (Oct 19), "Crosses $100M in Annualized Revenue" (Oct 13), ATLAS agent benchmark (Oct 8), Places, Agent Ultra, Snapshot. A new vertical product roughly every two weeks. Earned: $250M raise announced 2026-05-20 (PYMNTS coverage) and a Citi Ventures investment note 2026-10-01 [S31, S32]; company-reported 5,000+ customers is a claim. Versus pages name Perplexity (see Alternatives).

**Tavily.** Owned (7 posts visible, "load more" hidden) [S5]: vs Gemini grounding (Nov 18), small-model search training (Nov 17), Agentic Web Search Certification (Nov 16), EU web search (Nov 5), monthly "What Shipped" (Nov 2), customer story on vulnerability analysis (Oct 29), company-data benchmark (Oct 9). One of the few named customer stories in the field. Earned: Nebius acquisition 2026-02-10 [S33].

**Parallel.** Owned: the blog page showed one post (2026-11-22, Parallel in ChatGPT) [S7]; the articles hub is a large undated comparison library (coding agents, scrapers, decision APIs, "alternatives") [S8]. Dated pieces seen via search: Sep 4, Sep 22, Oct 11, Nov 5, Nov 20 [S20, S21]. Earned: Series B $100M, April 2026 [S34]. Most comparison-heavy competitor.

**You.com.** Owned (resources page) [S9]: Extract API launch (Nov 17), five MCP setup guides for coding agents (OpenCode, Kimi Code, OpenClaw, Nov 12 to 14), "Tavily vs Perplexity API for AI Agents" (Nov 17), RAG vs fine-tuning (Nov 14), inference router uptime (Nov 12), NVIDIA/CoreWeave RL post (Nov 19). Earlier: "best web search APIs for AI agents" (2026-04-13) and "Tavily vs Exa" (2026-07-14), found via search.

**Brave.** Owned (API-related) [S10]: x402 agent payments (Nov 12), pizza-ordering hackathon (Sep 3), Place Search API (Jul 8), Claude Cowork on Bedrock with Brave (Jun 29), 700,000 OpenClaw users (Apr 1). Low volume, practical proof. Earned: none found.

**Kagi.** Blog 2026-09 to 11 has four posts (Mail, Translate, Orion, an opinion piece); none on the API [S11]. FastGPT content: none found.

**Anthropic, OpenAI, Google, xAI.** Docs and release notes only [S12 to S15]. Anthropic: web search/fetch controls (Oct 6, 7, 20). OpenAI: healthcare web search index (Nov 24). Google: Antigravity `google_search` tool (Sep 17, borderline). xAI: none on search.

## Alternatives and "vs" content naming Perplexity's API

Page titles below are quoted verbatim and may use the retired product name.

| Publisher | Page (date as shown) | Names | Source |
|---|---|---|---|
| Parallel | "Perplexity Sonar vs. Parallel (and what replaces Sonar)" (search shows 2026-08-20, page dated 2026-11-20) | Retired Perplexity API product | [S20] |
| Parallel | "Perplexity Search API vs Parallel Search API" (2026-09-04, 2026-11-05) | Perplexity | [S21] |
| Parallel | "Perplexity Decisions API vs. Parallel Decisions API"; `/compare/perplexity-vs-parallel` (undated) | Perplexity | [S8] |
| Exa | `/versus/perplexity` and `/alternatives/perplexity-api` (undated) | Perplexity | [S16] |
| You.com | "Tavily vs Perplexity API for AI Agents: Results, Answers, and Credit Models" (2026-11-17) | Perplexity | [S9] |
| Linkup (not in the competitor list) | "Sonar vs Linkup" (2025-06-10) and a RAG alternative page (verbatim titles use the old name) | Retired Perplexity API product | [S19] |
| Valyu, Firecrawl, cloro, DigitalOcean (third parties) | Perplexity API alternatives roundups, 2026 (titles per sources) | Perplexity API | [S17, S18, S36] |

Not observed: Tavily, Brave, Kagi, OpenAI, Anthropic, Google, xAI pages naming Perplexity's API (Tavily's blog shows "vs Gemini" and "alternatives" pages for Exa and Parallel [S5]; "not observed on the pages checked" is not "absent"). Perplexity's own comparison content: none among the 9 developer posts read.

Observation: the "what replaces" the retired product query is already owned by competitors; Parallel's page reframes Perplexity Search API against its own. Their benchmark figures are vendor-published and unverified.

## Community and developer

| Org | GitHub (observed 2026-11-30) | Hugging Face |
|---|---|---|
| Perplexity | 63 public repos (brand file, reused); perplexity-py 86 stars, 37 forks, created 2025-09-25, last push 2026-11-25 [S3]; api-cookbook 203 stars, SPACE 2,166 (brand file) | 31 models, 5 datasets; pplx-decider models updated about 5 days before the check (up to 5.9k downloads, 183 likes); pplx-embed-v2 (Oct 22 and 30); dataset `draco` 118 likes [S4] |
| Exa | exa-mcp-server 5.3k stars, 415 forks, pushed 2026-11-21; company-researcher 1.5k; exa-py 240 [S22, S27] | none found (org page 404) |
| Tavily | tavily-mcp 2.5k stars, 316 forks, pushed 2026-11-18; skills 497; tavily-cookbook 99 [S23, S28] | 1 dataset (company-search benchmark, Oct 9); no models [S29] |
| Parallel | parallel-cookbook 139, search-evals 111, agent-skills 99; SDKs 27 to 33 stars [S24] | 1 dataset (decisions benchmark); no models [S30] |
| Brave | brave-search-mcp-server 1.6k, brave-search-skills 197, CLI 86 [S25] | none found (not fetched) |
| You.com | agent-skills 111, web-search-api-evals 39, mcp 29 [S26] | none found (not fetched) |
| Kagi, OpenAI, Anthropic, Google, xAI | not checked | not checked |

Star counts are a proxy for developer attention; star history needs a GitHub token. Observation: competitors' headline repos are MCP servers and agent "skills"; Perplexity's changelog lists remote and local MCP servers, but no standalone MCP repo with stars was seen [S2]. Perplexity leads on research artifacts (Hugging Face).

## Content gaps (observations, by segment)

Compared with what Perplexity publishes (brand file; reused, 2026-11-30).

- **Search and grounding APIs:** (1) Competitors publish named customer stories (Tavily/Astelia) and independent-style benchmarks (Exa on the Artificial Analysis index, Parallel evals); Perplexity's benchmarks compare Agent API with its own retired tiers, and it shows no case study. (2) Competitors target "Perplexity alternative" and "vs Perplexity" searches; Perplexity has no neutral comparison page of its own. (3) Developer hook: MCP and agent-skills repos with thousands of stars.
- **Frontier-model APIs with web search:** weakest content in the field (docs only). Nobody, including Perplexity, publishes a cost-per-1,000-queries comparison of a model's built-in search against a dedicated search API; Tavily's "vs Gemini grounding" post is the nearest. Label: observation, check demand before use.
- **AI search engines' APIs:** You.com publishes "add web search to <coding agent>" guides weekly in November; Brave publishes hackathon and payment-protocol posts. No equivalent Perplexity setup-guide series was seen among the 9 posts (the cookbook, 46 examples per brand file, may cover it).
- **Naming:** third-party content still ranks on the retired product name; the product is now Perplexity Search API and Agent API on the Perplexity API Platform. Content naming only the old name or only "Agent API" misses part of the audience. Inferred.

## Changes since baseline

None: first run, no earlier `02-content.json` in `runs/`. This run is the baseline for the weekly watch. Reused: nothing (public research only). Brand-file facts on Perplexity GitHub (63 repos, stars) are reused from `companies/perplexity/brand.md` (2026-11-30).

## Gaps

- From public LinkedIn data. Connect LinkedIn Community Management API for more depth.
- From public X data. Connect X API for more depth.
- From public YouTube data. Connect YouTube Data API v3 for more depth.
- From public Reddit data. Connect Reddit Data API for more depth.
- Paid: public data only here (step 3).
- Owned counts for Tavily, Parallel and You.com are lower bounds: the pages show only the newest posts or no dates. Spikes for Tavily and You.com are therefore uncertain.
- Engagement is not visible on any owned page; "response" scored 2 for all owned channels (proxy default), 3 to 4 for earned items with press pickup.
- Dates, titles and counts come from the fetch tool's reading of each page, not from verbatim page text; the verifier should re-open the key pages (S1, S2, S9, S20).
- Exa's claim that the retired product capped domain filtering at 20 domains comes from a search snippet and was not verified on the page [S16].
- Earned coverage for Perplexity's API, Brave, You.com, Kagi and the frontier vendors was not searched beyond two queries; "none found" is not "none".
- Kagi, OpenAI, Anthropic, Google, xAI GitHub and Hugging Face: not checked. Brave and You.com Hugging Face: not fetched.
- Hugging Face dataset download and like columns are ambiguous on the page (unlabelled).

## Sources

S1 Perplexity API platform resources, https://www.perplexity.ai/api-platform/resources (2026-11-25, accessed 2026-11-30)
S2 Perplexity API changelog, https://docs.perplexity.ai/docs/resources/changelog.md (Nov 2026, 2026-11-30)
S3 GitHub perplexityai/perplexity-py (adoption raw: `raw/02-adoption-pplx-py.json`), https://github.com/perplexityai/perplexity-py (2026-11-25 push, 2026-11-30)
S4 Hugging Face perplexity-ai, https://huggingface.co/perplexity-ai (undated, 2026-11-30)
S5 Tavily blog, https://www.tavily.com/blog (2026-11-18, 2026-11-30)
S6 Exa blog, https://exa.ai/blog (2026-11-23, 2026-11-30)
S7 Parallel blog, https://parallel.ai/blog (2026-11-22, 2026-11-30)
S8 Parallel articles, https://parallel.ai/articles (undated, 2026-11-30)
S9 You.com resources, https://you.com/resources (2026-11-19, 2026-11-30)
S10 Brave blog, https://brave.com/blog/ (2026-11-16, 2026-11-30)
S11 Kagi blog, https://blog.kagi.com/ (2026-11-23, 2026-11-30)
S12 Anthropic API release notes, https://platform.claude.com/docs/en/release-notes/overview (2026-11-23, 2026-11-30)
S13 OpenAI API changelog, https://developers.openai.com/api/docs/changelog (2026-11-24, 2026-11-30)
S14 Gemini API changelog, https://aistudio.google.com/docs/changelog (2026-09-17 entry, 2026-11-30)
S15 xAI release notes, https://docs.x.ai/docs/release-notes (Sep to Nov 2026, 2026-11-30)
S16 Exa versus and alternatives index, https://exa.ai/versus (undated, 2026-11-30)
S17 Valyu on dev.to, Perplexity Sonar alternatives for developers 2026, https://dev.to/valyuai/perplexity-sonar-alternatives-for-developers-2026-8j3 (2026, search result, 2026-11-30)
S18 Firecrawl, 5 Best Perplexity Alternatives, https://www.firecrawl.dev/blog/perplexity-alternatives (2026, search result, 2026-11-30)
S19 Linkup, Sonar vs Linkup, https://linkup.so/blog/perplexity-sonar-vs-linkup (2025-06-10, search result, 2026-11-30)
S20 Parallel, Perplexity Sonar vs Parallel, https://parallel.ai/articles/perplexity-sonar-vs-parallel (2026-11-20 as shown in search, 2026-11-30)
S21 Parallel, Perplexity Search API vs Parallel Search API, https://parallel.ai/articles/perplexity-search-api-vs-parallel-search-api (2026-11-05, search result, 2026-11-30)
S22 GitHub exa-labs repositories, https://github.com/orgs/exa-labs/repositories (2026-11-23, 2026-11-30)
S23 GitHub tavily-ai repositories, https://github.com/orgs/tavily-ai/repositories (2026-11-29, 2026-11-30)
S24 GitHub parallel-web repositories, https://github.com/orgs/parallel-web/repositories (2026-11-24, 2026-11-30)
S25 GitHub brave repositories, https://github.com/orgs/brave/repositories (2026-11-30, 2026-11-30)
S26 GitHub youdotcom-oss repositories, https://github.com/orgs/youdotcom-oss/repositories (2026-11-26, 2026-11-30)
S27 GitHub exa-labs/exa-mcp-server (adoption raw), https://github.com/exa-labs/exa-mcp-server (2026-11-21 push, 2026-11-30)
S28 GitHub tavily-ai/tavily-mcp (adoption raw), https://github.com/tavily-ai/tavily-mcp (2026-11-18 push, 2026-11-30)
S29 Hugging Face Tavily, https://huggingface.co/tavily (undated, 2026-11-30)
S30 Hugging Face parallel-web, https://huggingface.co/parallel-web (undated, 2026-11-30)
S31 PYMNTS, Exa raises $250 million, https://www.pymnts.com/artificial-intelligence-2/2026/exa-raises-250-million-for-ai-powered-search-infrastructure/ (2026, search result, 2026-11-30)
S32 Citi Ventures, Investing in Exa, https://www.citi.com/ventures/perspectives/pressrelease/investing-in-exa-to-power-ai-search (2026-10-01 per search result, 2026-11-30)
S33 Nebius newsroom, Tavily acquisition, https://nebius.com/newsroom/nebius-announces-agreement-to-acquire-tavily-to-add-agentic-search-to-its-ai-cloud-platform (2026-02-10, from 01-competitors S5)
S34 Parallel Series B, https://parallel.ai/ai/blog/series-b (2026-04, from 01-competitors S9)
S35 Exa, announcing Series C, https://exa.ai/blog/announcing-series-c (2026-05-20, from 01-competitors S7)
S36 cloro, Perplexity API alternatives (third party with products of its own), https://cloro.dev/comparisons/perplexity-api-alternatives/ (undated, 2026-11-30)
S37 TechCrunch, Perplexity launches Sonar, https://techcrunch.com/2025/01/21/perplexity-launches-sonar-an-api-for-ai-search (2025-01-21, search result, 2026-11-30)
