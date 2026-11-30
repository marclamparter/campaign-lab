# 02 Content analysis (quick run, changes since baseline)

- Step: 02-content, agent: content-analyst
- Run: runs/example-perplexity-search-api (company perplexity, product search-api, mode mixed, region US)
- Written: 2026-11-30
- Status: partial (quick scope: 5 competitors plus Perplexity; shared channels not read, RV1)
- Product: Perplexity Search API (Sonar API retired 27 Sep 2026).
- Activity scores are a proxy for visible effort, not for reach or results.

## Summary

- Almost nothing changed since the baseline taken earlier today: no new owned post from Perplexity, Exa, Tavily, Brave or OpenAI after the baseline's latest dates [S1-S5]. Perplexity stays at 19.6.
- New entrant: Amazon Bedrock AgentCore Web Search (direct API GA 2026-11-10, $7 per 1,000 queries). Score 5.5, low confidence; launch spike. Seen: launch post and pickup; no named customer, no versus content [S6, S12].
- Exa stays the most active search-API publisher (12 posts in 90 days, score 10.1); newest post 2026-11-23 [S2].
- Brave moves from 3.2 to 4.0 only because the recount found 3 API-relevant posts in 90 days (2 in the last 30: spike, x402 agent payments); it is a recount, not new activity [S3]. Brave also ships agent-skills and CLI repos, which the baseline did not list [S10].
- Tavily's baseline spike is not confirmed: 2 dated posts in the last 30 days against a 2.33 monthly average; two undated posts could change this [S1].
- Content gap stays the same: no one publishes neutral price-side-by-side content including AWS at $7 against Perplexity's $5; Perplexity has no versus content in its 9 developer posts [S5].

## Reused (from the earlier full run (2026-11-30), 02-content, written 2026-11-30)

- Perplexity channel scores, quality sub-scores, 65 changelog entries and Hugging Face counts (31 models, 5 datasets): not rechecked.
- Quality sub-scores for Exa, Tavily, Brave, OpenAI; earned items (Exa Series C 2026-05-20, Tavily/Nebius 2026-02-10).
- Alternatives content (Parallel, Exa, You.com name Perplexity; Perplexity none).
- Not rechecked this run (outside top 5): Parallel 6.8, You.com 6.6, Anthropic 2.7, Google -0.1, xAI 0, Kagi 0 [baseline].

## Activity score table (by segment)

Channel score = log2(1 + V) x Q + T. Windows: owned 90 days, last 30 flagged; earned 12 months.

### Search and grounding APIs for agents

| Competitor | Channel | V per month (90 days) | Last 30 | Q | T | Spike | Score | Baseline |
|---|---|---|---|---|---|---|---|---|
| Exa | Owned: blog | 4.0 | 3 | 4.0 | 0 | no | 9.3 | 8.3 (T was -1) |
| Exa | Earned (12 months) | 0.17 | 0 | 3.4 | 0 | no | 0.8 | 0.8 |
| **Exa total** | | | | | | | **10.1** | 9.4 |
| Tavily | Owned: blog | 2.33 (lower bound; 5 dated + 2 undated) | 2 dated | 3.6 | 0 | uncertain | 6.3 | 7.3 (T was +1) |
| Tavily | Earned (12 months) | 0.08 | 0 | 3.4 | 0 | no | 0.4 | 0.4 |
| **Tavily total** | | | | | | | **6.6** | 7.7 |
| Amazon Bedrock AgentCore Web Search (new) | Owned: AWS blog and docs | 0.33 (1 verified post; 2 more posts undated) | 1 | 2.8 | +1 | yes (GA launch) | 3.8 | none |
| Amazon Bedrock AgentCore Web Search (new) | Earned (12 months) | 0.25 (3 pickups seen) | 3 | 2.2 | +1 | yes (GA coverage) | 1.7 | none |
| **AWS total** | | | | | | | **5.5** (low confidence) | none |

### Frontier-model APIs with built-in web search

| Competitor | Channel | V per month | Last 30 | Q | T | Spike | Score | Baseline |
|---|---|---|---|---|---|---|---|---|
| OpenAI | Owned: docs changelog (web search entries) | 0.33 | 1 | 2.4 | +1 | no (one entry) | 2.0 | 2.0 |

### AI search engines' developer APIs

| Competitor | Channel | V per month | Last 30 | Q | T | Spike | Score | Baseline |
|---|---|---|---|---|---|---|---|---|
| Brave | Owned: blog (Search API relevant only) | 1.0 | 2 | 3.0 | +1 | yes (x402 and scraping posts) | 4.0 | 3.2 |

### Perplexity (own developer activity)

| Channel | V per month | Last 30 | Q | T | Spike | Score | Baseline |
|---|---|---|---|---|---|---|---|
| Owned: developer blog | 2.67 | 6 | 3.4 | +1 | yes (launch cluster) | 7.4 | 7.4 |
| Owned: docs changelog | 19.7 | 25 | 2.8 | 0 | no | 12.2 | 12.2 |
| **Total** | | | | | | **19.6** | 19.6 (unchanged) |

Quality sub-scores (depth, proof, format, relevance, response): Exa 4/4/4/5/3; Tavily 4/4/3/5/2; AWS owned 4/1/3/5/1 and earned 2/1/2/5/1; OpenAI 3/1/3/4/1; Brave 3/3/3/4/2; Perplexity blog 4/3/3/5/2. Response is 1 or 2 by default on owned pages (no engagement visible; proxy).

## Per-competitor PESO findings (changes only)

**Amazon Bedrock AgentCore Web Search (new, no baseline)**
- Owned (observed): direct InvokeWebSearch API went GA 2026-11-10, $7 per 1,000 queries, six regions; AWS says teams can "search the web with a single API call" [S6]. A search snippet lists three more AWS posts (launch post on the ML blog, a News Blog announcement, a domain and publish-date filter post); the ML blog page returned no body, so their dates are unverified (snippet, unverified) [S12].
- Owned (snippet, unverified): an earlier Gateway-based web search was announced in June 2026; the November item is the direct API [S12].
- Earned (observed, pickup): GA covered by an AI news site on 2026-11-10 [S6]; further pickups only in snippets [S12]. Press-release style pickup, not original reporting (inferred).
- Paid: ad libraries not read here (step 3). Shared: From public LinkedIn data. Connect LinkedIn Community Management API for more depth. Same for X, YouTube, Reddit with their tools (RV1).
- Proof: no named customer or benchmark seen (observed on the pages read; not observed is not absent).

**Exa**
- Owned: 12 posts since 1 Sep; newest "Exa Flights" 2026-11-23, then Websets V2 (11-17) and "Exa Search, now in the EU" (11-13) [S2]. No post after the baseline.
- Earned: nothing new found this run.

**Tavily**
- Owned: dated posts 2026-10-09 to 11-05, including "Europe's agents need web search that stays in the EU" (11-05) and a named customer story (10-29); two posts shown as "2 days ago" and "4 days ago" cannot be dated [S1].
- Earned: search found no November 2026 announcement from Nebius or Tavily; the acquisition dates 2026-02-10 [S13].

**OpenAI**
- Owned: no web search entry after 2026-11-24; that entry says "it searches a dedicated index of medical sources" [S4].

**Brave**
- Owned: Search API posts on 2026-11-11 (Google's anti-scraping move) and 2026-11-12 (x402 agentic payments: "The Brave Search API now accepts agentic payments via the x402 protocol") [S3]. The 2026-11-16 Mini Games post is consumer content and not counted. Counts cover page 1 of 23 (lower bound).

**Perplexity**
- Owned: latest developer post 2026-11-25 "Freeze the web with Perplexity Time Machine"; none after; no versus or comparison post [S5].

## Community and developer

| Vendor | GitHub (pulled 2026-11-30) | Hugging Face |
|---|---|---|
| Exa | exa-mcp-server 5,284 stars, 415 forks, last push 2026-11-21 [S7] | none found (reused) |
| Tavily | tavily-mcp 2,508 stars (was 2,507), 317 forks, last push 2026-11-18 [S8] | 1 dataset (reused) |
| Brave | brave-search-mcp-server 1.6k, brave-search-skills 197, brave-search-cli 86 (pushed 2026-11-30), bx402 12 [S10] | none found (reused) |
| Amazon AgentCore | amazon-bedrock-agentcore-samples 3.6k stars, 1.4k forks; lists a "Web Search Tool" in its README, no dedicated search sample confirmed [S11] | not checked |
| OpenAI | not checked (reused) | not checked |
| Perplexity | perplexity-py 86 stars, 37 forks, last push 2026-11-25 (unchanged) [S9] | 31 models, 5 datasets (reused) |

Star history needs a GitHub token; only point counts are available, so growth since baseline is flat (Tavily +1). New against baseline: Brave's skills and CLI repos ("Official skills for using Brave Search API with AI coding agents") [S10].

## Content gaps (observations, by segment)

- **Search and grounding APIs for agents:** AWS lists $7 per 1,000 and Perplexity lists $5 per 1,000; no source read puts the two side by side with Exa and Tavily, and Perplexity has no versus content of its own in its 9 developer posts [S5, S6]. AWS shows no named customer or cross-vendor benchmark in what was read (not observed, not absent).
- **Frontier-model APIs with built-in web search:** content is docs only; the one OpenAI entry this month is vertical (medical index) [S4]. Unchanged gap: no cost-per-1,000 comparison of built-in search versus a dedicated API.
- **AI search engines' developer APIs:** Brave publishes agent-payment (x402) and agent-skills content; no Perplexity equivalent seen among its 9 developer posts [S3, S5, S10] (inferred from titles).

## Changes since baseline

- Perplexity 19.6 to 19.6; no new post, repo push or star change.
- Exa 9.4 to 10.1 (trend re-read from -1 to 0 on a 30-day window; 12 posts, not 13 in 90 days).
- Tavily 7.7 to 6.6 (spike not confirmed on dated posts).
- Brave 3.2 to 4.0 (recount: 3 API posts in 90 days, 2 in the last 30).
- OpenAI 2.0 unchanged.
- AWS new at 5.5, launch spike, low confidence.
- Differences are mostly method re-reads, not new market activity.

## Gaps

- From public LinkedIn data. Connect LinkedIn Community Management API for more depth.
- From public X data. Connect X API for more depth.
- From public YouTube data. Connect YouTube Data API v3 for more depth.
- From public Reddit data. Connect Reddit Data API for more depth.
- Real failure: the AWS ML blog page returned no article body on fetch, so the post date and details are from search snippets (unverified).
- Tavily blog shows 7 of 84 posts and two undated; Brave blog shows page 1 of 23; counts are lower bounds.
- Engagement is not visible on owned pages; response scores are defaults (proxy).
- Hugging Face not checked for AWS, OpenAI; GitHub for OpenAI not checked.
- Parallel, You.com, Anthropic, Google, xAI, Kagi not rechecked (quick scope).
- Star history unavailable without a GitHub token.

## Sources

1. S1: Tavily blog, https://www.tavily.com/blog, accessed 2026-11-30 (latest dated post 2026-11-05)
2. S2: Exa blog, https://exa.ai/blog, accessed 2026-11-30 (latest post 2026-11-23)
3. S3: Brave blog, https://brave.com/blog/, accessed 2026-11-30 (latest 2026-11-16)
4. S4: OpenAI API changelog, https://developers.openai.com/api/docs/changelog, accessed 2026-11-30 (entry 2026-11-24)
5. S5: Perplexity API platform resources, https://www.perplexity.ai/api-platform/resources, accessed 2026-11-30 (latest 2026-11-25)
6. S6: Let's Data Science, AgentCore Web Search API GA, https://letsdatascience.com/news/amazon-bedrock-agentcore-web-search-api-reaches-general-avai-c9deadc2, published 2026-11-10, accessed 2026-11-30
7. S7: GitHub exa-labs/exa-mcp-server (cl-teardown adoption), https://github.com/exa-labs/exa-mcp-server, pulled 2026-11-30
8. S8: GitHub tavily-ai/tavily-mcp (cl-teardown adoption), https://github.com/tavily-ai/tavily-mcp, pulled 2026-11-30
9. S9: GitHub perplexityai/perplexity-py (cl-teardown adoption), https://github.com/perplexityai/perplexity-py, pulled 2026-11-30
10. S10: GitHub brave repositories, https://github.com/orgs/brave/repositories?q=search, accessed 2026-11-30
11. S11: GitHub awslabs/amazon-bedrock-agentcore-samples, https://github.com/awslabs/amazon-bedrock-agentcore-samples, accessed 2026-11-30
12. S12: AWS ML blog, "Introducing the Web Search API on Amazon Bedrock AgentCore" (search snippets; page returned no body), https://aws.amazon.com/blogs/machine-learning/introducing-the-web-search-api-on-amazon-bedrock-agentcore/, undated, accessed 2026-11-30
13. S13: Nebius and Tavily search results (no November announcement), https://tavily.com/blog/tavily-is-joining-nebius, 2026-02, accessed 2026-11-30
14. S14: earlier internal run (02-content baseline, the earlier full run (2026-11-30)), 2026-11-30
