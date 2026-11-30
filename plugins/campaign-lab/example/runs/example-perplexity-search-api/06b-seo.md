# 06b SEO: Perplexity, Perplexity Search API (US, mixed mode)

- **Step:** 06b-seo · **Agent:** seo · **Run:** runs/example-perplexity-search-api
- **Written:** 2026-11-30 · **Status:** complete (with gaps, see Gaps) · **Mode:** mixed · **Company/product:** perplexity / search-api
- **Connections:** none; public research only. From public Google search data. Connect Google Ads Keyword Planner API (volumes) or Ahrefs (rankings, backlinks) for more depth.

## Summary

- 14 target keywords for 5 pages: the comparison guide (also the paid landing page), vs Tavily, vs Exa, vs OpenAI web search, and the migration guide. 11 come from the 04-market keyword list; 3 are added and labelled inferred. [S1, S3] (06b-F1)
- No search-volume source is connected: every volume is not found; difficulty is the 04-market inference, left not found where 04 gave none. (06b-F2)
- Titles are 49-58 characters and meta descriptions 126-152 characters. Only the migration guide uses the retired name, in its title, meta and keywords. Claims are limited to P2, P7 and P8. Note: Sonar was retired on 27 Sep 2026 [S16, P18].
- 7 backlink targets: 3 guest posts, 3 PR (data pitches) and 1 listing. Reddit and Hacker News are link targets; X is not.
- Rankings are conservative (playbook 6a): no forecast for hard head terms, top 10 as the year-one ceiling, and the strategy's top-3 targets flagged as a jump. AI answers cut clicks by 58% at position one and 38.8% at position four (Ahrefs; downside). [S8] (06b-F7)

## Target keywords

Demand = search volume. All not found (no volume source; RV4). Difficulty is `inferred` from 04-market. Intent: commercial = comparing or pricing products; informational = learning how. Source S1 = 04-market.md Keywords, S3 = 06-strategy, S4 = Perplexity docs.

| # | Keyword | Intent | Page | Demand | Difficulty | Source |
|---|---|---|---|---|---|---|
| 1 | best web search api for llm | commercial | guide | not found | hard | S1 |
| 2 | search api for ai agents | commercial | guide | not found | hard | S1 |
| 3 | cheapest web search api for llm | commercial | guide | not found | hard | S1 |
| 4 | search api pricing per 1000 requests | commercial | guide | not found | not found | S1 |
| 5 | how to add web search to llm | informational | guide | not found | moderate | S1 |
| 6 | tavily vs perplexity | commercial | vs-tavily | not found | moderate | S1 |
| 7 | perplexity api vs tavily | commercial | vs-tavily | not found | moderate | S1 |
| 8 | exa vs perplexity api | commercial | vs-exa | not found | not found | S1 |
| 9 | perplexity vs openai web search | commercial | vs-openai-web-search | not found | not found | S3 (inferred) |
| 10 | openai web search api alternative | commercial | vs-openai-web-search | not found | not found | inferred, not in 04 |
| 11 | perplexity search api vs sonar | commercial | migration | not found | easy | S1 |
| 12 | perplexity sonar api | commercial | migration | not found | moderate (name collision) | S1 |
| 13 | migrate from sonar | informational | migration | not found | not found | S4 (inferred) |
| 14 | perplexity api pricing | commercial | guide (supporting) | not found | easy | S1 |

Notes:
- Typed demand is a proxy only: "tavily vs" completes to exa, brave and perplexity; "perplexity api" to key, pricing, cost, credits [S2] (06b-F1). Queries for the retired name are still typed (06b-F3). "exa vs perplexity api" and "perplexity vs openai web search" were not seen in autocomplete.
- Term 14: Perplexity's own docs pricing page already answers it; the guide supports it with an internal link and should not be expected to outrank the docs.
- Competitors publish pages naming Perplexity's API (Parallel, Exa, You.com); Perplexity has none [S7] (06b-F4). Head-term SERPs are vendor listicles [S6] (06b-F5).
- Perplexity's own migration docs map the retired chat API to the Agent API [S4]. The migration guide has to say which product fits which job, or it contradicts the docs (06b-F6). The old API returned synthesized answers; the Search API returns ranked results (04-market, buyer language, vendor comparison).

### Conservative ranking targets (playbook 6a)

Position now: not checked (new pages, no rank assumed). Assumed ceiling by month 9, no visits counted for hard terms:

| Group | Keywords (#) | Target by month 9 | Why |
|---|---|---|---|
| Hard head terms | 1, 2, 3 | top 20, leading indicator only, no forecast | vendor listicles dominate [S6] |
| Moderate | 4-10, 12, 13 | top 10 | competitors' versus pages exist [S7] |
| Easy | 11, 14 | top 5 for 11; 14 stays with the docs page | thin competition seen; 11 has a Parallel page naming Perplexity [S7] |

Flag: 06-strategy targets position 3 for "perplexity search api vs sonar" and 5 for the vs Tavily and vs Exa terms. A new page going straight to the top 3 is not realistic; the forecast must also be shown without it. Downside scenario: click loss 58% at position one and 38.8% at position four on informational queries (Ahrefs) [S8]; comparison and price terms likely lose less (inferred, untested).

## Page titles and meta descriptions

Main language US English; no second market. Titles up to 60 characters, metas up to 155. Claims only from the brand file: P2 (one key), P7 ($5 per 1,000 successful requests), P8 (pay as you go).

| Page | Title | Chars | Meta description | Chars |
|---|---|---|---|---|
| guide | Perplexity Search API vs Tavily, Exa and OpenAI Web Search | 58 | Compare list prices and setup of the Perplexity Search API with Tavily, Exa and OpenAI web search. $5 per 1,000 successful requests, pay as you go. | 147 |
| vs-tavily | Perplexity Search API vs Tavily: Price and Setup Compared | 57 | Perplexity Search API vs Tavily: list prices, setup and API differences, with dated sources. $5 per 1,000 successful requests, pay as you go. | 141 |
| vs-exa | Perplexity Search API vs Exa: Price and Setup Compared | 54 | Perplexity Search API vs Exa: list prices, setup and API differences, with dated sources. $5 per 1,000 successful requests, pay as you go. | 138 |
| vs-openai-web-search | Perplexity Search API vs OpenAI Web Search: Compared | 52 | Perplexity Search API vs OpenAI web search: list prices, setup and API differences, with dated sources. $5 per 1,000 successful requests, pay as you go. | 152 |
| migration | Migrating from Sonar to the Perplexity Search API | 49 | Moving off Sonar? See how requests change, what replaces it on the Perplexity API Platform and what to test before you switch. | 126 |

## Backlink targets

Authority: public data only (no Ahrefs); follow or nofollow, and each site's acceptance policy, are manual checks. No prices or contacts are given. Roles only, no personal data.

| Site | Why (audience, relevance, source) | How | Page linked | Source |
|---|---|---|---|---|
| geekflare.com | Independent developer-guide publisher with "8 Best Web Search APIs for AI Agents and LLMs (2026 Guide)": same buyer, same head term. Whether it lists the Perplexity Search API: not checked. | PR: pitch the guide's dated price table as a data source and ask for a correction of the Perplexity entry | guide | S12 |
| dev.to (DEV Community) | Where developers read the comparison posts ("Exa vs Tavily vs Serper vs Brave", 2026-03-30; "Perplexity Sonar alternatives for developers 2026"). | Guest post: the migration walk-through under the company's organisation account, linking the full guide | migration | S13, S15 |
| dzone.com | Developer publication with an open contributor route: free account, English, 800+ words, not promotional; review time stated as 30 business days, possibly outdated. | Guest post: a vendor-neutral tutorial on adding web search to an agent, linking the guide only where it fits | guide | S9 |
| infoq.com | Agents topic page with a "Write for InfoQ" link; terms not read, low confidence. | Guest post (verify terms first) | guide | S14 |
| github.com/deeefox/awesome-agent-search | Curated list on adding web search to coding agents; indexed by awesome.ecosyste.ms. Acceptance policy not checked. | Listing: pull request adding the guide | guide | S11 |
| news.ycombinator.com | Developers' comparison threads (strategy: one submission). Show HN excludes landing pages, so the guide goes in as a normal submission, with disclosed affiliation. | PR: submission of the guide and its dated price table | guide | S10 |
| reddit.com, developer and AI subreddits | Buyers type "best web search api for llm reddit" [S2]. Subreddit names, rules and link policy not read (RV1): manual check from reddit.com/search?q=web+search+api+llm. | PR: answer questions with the dated price table, disclosed affiliation, link only where it answers | guide | S2 |

Not a target: X. It was not read (RV1) and no link or listing policy was checked; developer presence there is a referral activity in the organic plan, not a backlink. Also not listed: internal links from docs.perplexity.ai, the API Platform page and the Community Showcase to the guide, which are owned and should be placed at launch.

## Gaps

- From public Google search data. Connect Google Ads Keyword Planner API for volumes; connect Ahrefs for rankings, competitor top-10 keywords and backlink data.
- From public Google search data. Connect Google Ads Keyword Planner API for more depth.
- From public social data. Connect LinkedIn Community Management API for more depth.
- Keywords 9, 10 and 13 are inferred, not seen in autocomplete or in the 04-market list.
- Show HN and DZone rules come from search snippets, not full pages.

## Sources

1. [S1] earlier step 04-market.md, Keywords section (internal), 2026-11-30.
2. [S2] Google autocomplete queries (US, en). https://suggestqueries.google.com/complete/search?client=firefox&hl=en&gl=us&q=web+search+api+for+llm. Live. Accessed 2026-11-30.
3. [S3] earlier step 06-strategy.json (internal), 2026-11-30.
4. [S4] Perplexity docs, Migrate from Sonar overview (search snippet). https://docs.perplexity.ai/docs/agent-api/migrate-from-sonar/overview.md. Undated. Accessed 2026-11-30.
5. [S5] Perplexity docs, Pricing. https://docs.perplexity.ai/docs/getting-started/pricing.md. Undated. Accessed 2026-11-30.
6. [S6] Firecrawl, Best Search Tools for AI Agents in 2026 (vendor listicle). https://www.firecrawl.dev/blog/best-search-tools-for-agents.md. 2026. Accessed 2026-11-30.
7. [S7] earlier step 02-content.json, alternatives_content (internal), 2026-11-30.
8. [S8] Ahrefs, AI Overviews Reduce Clicks by 58%. https://ahrefs.com/blog/ai-overviews-reduce-clicks-update/. 2026-02-04. Accessed 2026-11-30.
9. [S9] DZone, submission guidelines (search snippet). https://dzone.com/pages/submission-guidelines. Undated. Accessed 2026-11-30.
10. [S10] Hacker News, Show HN guidelines (search snippet). https://news.ycombinator.com/showhn.html. Undated. Accessed 2026-11-30.
11. [S11] awesome-agent-search (search snippet). https://awesome.ecosyste.ms/projects/github.com%2Fdeeefox%2Fawesome-agent-search. Undated. Accessed 2026-11-30.
12. [S12] Geekflare, 8 Best Web Search APIs for AI Agents and LLMs (search result). https://geekflare.com/guides/best-search-apis-ai-agents-llms/. 2026. Accessed 2026-11-30.
13. [S13] DEV Community, Exa vs Tavily vs Serper vs Brave Search for AI agents. https://dev.to/supertrained/exa-vs-tavily-vs-serper-vs-brave-search-for-ai-agents-an-score-comparison-2l1g. 2026-03-30. Accessed 2026-11-30.
14. [S14] InfoQ, Agents topic (search result). https://www.infoq.com/Agents/minibooks. Undated. Accessed 2026-11-30.
15. [S15] Valyu on dev.to, Perplexity Sonar alternatives for developers 2026. https://dev.to/valyuai/perplexity-sonar-alternatives-for-developers-2026-8j3. 2026. Accessed 2026-11-30.
16. [S16] earlier file companies/perplexity/brand.md, proof points P2, P7, P8, P9, P18 (internal), 2026-11-30.
