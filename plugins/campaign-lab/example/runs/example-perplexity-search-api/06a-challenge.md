# 06a Challenge: Perplexity Search API

- Step: 06a-challenge
- Agent: challenger
- Run: runs/example-perplexity-search-api
- Written: 2026-11-30T19:45+01:00
- Status: complete

## Summary

**Verdict: contradicts.** The hook and the offer go against this run's research. The channels, budget and timing follow it.

- **What follows the evidence (06a-F3).** The split is newsletters €12,000, native developer networks €6,000 and a €2,000 reserve released on day 28. Rejecting Reddit, X, Google and LinkedIn ads, running for 56 days and raising the budget flag all match 04-F2, 04-F5, 04-F8, 04-F9 and 03-F1. They are inferred from the research [S1][S2].
- **Hook (06a-F1).** Hook A leads with "$5 per 1,000". Buyers call that price "closer to average" (04-F6) [S6], and Parallel matches it (01-F3). The plan itself says price does not set Perplexity apart from other search APIs (06-F4).
- **Offer (06a-F2).** The guide compares list prices only. Buyers compare free monthly allowances first (04-F6, 01-F4). Gemini API is in the plan's own chosen segment and gives 5,000 free queries a month before charging $14 per 1,000 [S7].
- **One bolder option, "Free allowance first."** It keeps the same channels and split. The guide and the hook are rebuilt around free allowances, then the price after them.
- **Cost of the option.** €23–€138 per sign-up. This is the research's reported newsletter range ($25–$150, 04-F2) and was not simulated.

## Where the plan contradicts its research

| Choice | Plan | Finding | ID |
|---|---|---|---|
| Hook | "Give your agent web search at $5 per 1,000 successful requests." (hook A, the main hook) | A Hacker News buyer: "The $5 per 1k is not expensive, I'd say it's closer to average" [S6]. Buyers rank "Exa and tavily #1". Parallel says its $1 and $5 tiers match Perplexity's prices. The plan's own finding says price does not set Perplexity apart from search APIs. $5 is only a real difference against frontier-model search, and hook A does not name that comparison. | 04-F6, 01-F3, 06-F4 |
| Offer | Ungated guide "Web search for agents: cost per 1,000 queries, eight options side by side", with list prices only | Buyers compare against "a few thousand searches free per month" [S6]: Exa gives $10 a month and Tavily 1,000 credits a month (01-F4). Gemini API gives 5,000 free queries a month [S7]. The 04 demand gaps name the free-credit message. Perplexity publishes no amount for its sign-up credit (05-F5). | 04-F6, 01-F4, 05-F5 |

Not contradictions:
- **In-IDE ads get €0 at launch.** They have the lowest cost range ($18–$29 per sign-up), but the research labels it "very low confidence vendor data". The idea bank says to run in-IDE only as a probe once TLDR AI has been read, which is what the plan does.
- **Hook B** already uses the $10–$14 frontier-model comparison. It is still silent on free tiers, so the offer row above applies to it too.

## Bolder options

| | Plan | bolder-1: Free allowance first |
|---|---|---|
| Changes | (none) | Offer, hook |
| Channels | AI newsletters €12,000; native developer networks €6,000; €2,000 reserve on day 28 | Same channels, same split, same reserve rule |
| Offer | Guide comparing list prices per 1,000 for eight options, leading to "Get your API key" | Ungated guide "What web search for agents costs after the free tier". For each of the eight options it shows the free monthly allowance, then the price per 1,000 after it, sourced and dated. It adds Perplexity's cost for search ($5, or $1 with Fast Search) plus page fetch ($1 per 1,000 URLs) on one key (P7, P23, P25, P2). Leads to "Get your API key". |
| Hook | "Give your agent web search at $5 per 1,000 successful requests." | "Past the free tier, built-in model search lists at $10–$14 per 1,000 plus tokens. Perplexity: $1 with Fast Search, search and page fetch on one key." |
| Cost per result | Newsletters €23–€138 per sign-up; native €46–€138 per lead (reported, 04-F2) | €23–€138 per sign-up, reported newsletter row ($25–$150 at 1.0894), not simulated (04-F2, 04-F1) [S8] |
| Why bolder | (none) | It takes on the buyer's first comparison, free allowances, directly instead of leading with a price buyers call average. It leads with the $1 Fast Search price, which is below Exa Lite at $4 and AWS at $7 (01-F4, 01-F2). Its point of difference is one key for search and page fetch. |
| Risk | (none) | Perplexity's sign-up credit has no published amount (05-F5, P9), so the guide shows Perplexity with no free allowance next to rivals that have one. Parallel matches the $1 price (01-F3), so the copy cannot say "cheapest". The cost range is a reported benchmark, not a simulation. TLDR AI's price is still unpublished (04-F8). Every competitor free-tier figure must be sourced and dated (FTC Act). |

Only one option is offered. The channel choices follow the research. A newsletters-plus-in-IDE option would repeat the strategist's own stated alternative, which rests on single-vendor data.

## Gaps

- Not found: the amount of Perplexity's sign-up credit (05-F5).
- Not found: [NEED: no effect size for a free-allowance hook against a price hook exists in this run. The plan's A/B test would measure it.]
- The native-network cost row is per lead (Idlen), not per sign-up. Following the checkpoint 1 note, the option's cost range uses only the per-sign-up newsletter row.

## Sources

1. S1: This run, 06-strategy.json (strategist). Internal, 2026-11-30, accessed 2026-11-30.
2. S2: This run, 04-market.json (market researcher). Internal, 2026-11-30, accessed 2026-11-30.
3. S3: This run, 01-competitors.json (competitor scout). Internal, 2026-11-30, accessed 2026-11-30.
4. S4: This run, 05-brand.json (brand auditor). Internal, 2026-11-30, accessed 2026-11-30.
5. S5: This run, 03-ads.json and 02-content.json. Internal, 2026-11-30, accessed 2026-11-30.
6. S6: Hacker News comments via Algolia search, query tavily. https://hn.algolia.com/api/v1/search?query=tavily&tags=comment&hitsPerPage=15. Published 2026-11-14, accessed 2026-11-30.
7. S7: Gemini grounding with Google Search. https://aistudio.google.com/docs/google-search. Undated, accessed 2026-11-30.
8. S8: Toolradar, Cost Per Lead Benchmarks for B2B SaaS 2026. https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas. Published 2026-04-23, accessed 2026-11-30.
