# 06 Strategy: Perplexity Search API, Lead gen (mixed)

- **Step:** 06-strategy · **Agent:** strategist · **Run:** runs/example-perplexity-search-api
- **Written:** 2026-11-30 · **Status:** complete
- **Company / product:** perplexity / search-api ("Perplexity Search API"; note: Sonar API retired 27 Sep 2026) · **Mode:** mixed · **FX:** EUR/USD 1.0894, 2026-11-30, ECB [S1]

## Summary

1. **Who:** US developers and AI engineers adding live web search to agents and LLM apps; the role is the engineer who picks the search API and creates the key.
2. **Message (free allowance first, taken at checkpoint 2):** Anthropic $10 per 1,000 searches plus tokens; Gemini $14 per 1,000 after 5,000 free a month (€9.18-€12.85); the Perplexity Search API is $5 per 1,000 (€4.59), or $1 with Fast Search (€0.92), page fetch $1 per 1,000 URLs, pay as you go, search and page fetch on one key (P23, P7, P8, P2).
3. **Paid, 56 days from 2027-02-01:** AI newsletters €12,000 + native developer networks €6,000 + €2,000 day-28 reserve, all to the ungated guide "What web search for agents costs after the free tier" (to create) and "Get your API key". Reddit ads dropped (above the ceiling, cannot fund learning).

## Checkpoint 2 change (06-D11)

The user took the challenger's option bolder-1 "Free allowance first" (06a-challenge.json, data.options[0]; note: "Take bolder 1"). Hook A led on $5 per 1,000, a price Hacker News buyers call "closer to average" and Parallel matches (06a-F1); the offer and both hooks ignored free monthly allowances (06a-F2). The offer, main hook, message, A/B hook B, message_why, risks and to-confirm items below are rewritten for it. Channels, split, timing and stop rules are unchanged; the cost per sign-up stays the reported €23-€138 newsletter range, not simulated (06a-F4).
4. **Organic, 12 months:** guide + 2 SEO articles a month, backlinks, disclosed Reddit and Hacker News replies; 10 h/week at €75/h (defaults).
5. **Judged on** cost per sign-up first (gate €67, outer limit €107), cost per MQL against €1,333 as a low-confidence range. Budget flag: small.

## Verifier round 1 fixes (06-D12 to 06-D14)

- **06-D12 (07v-F32, 07v-F28):** message and hook now say "Anthropic $10 per 1,000 searches plus tokens; Gemini $14 per 1,000 after 5,000 free a month" (Gemini's docs state no token charge) and show Perplexity as "$5 per 1,000, or $1 with Fast Search"; "past the free tier" is dropped for built-in search (Anthropic lists none). Same wording in the summary, 06-F3, 06-D2, the gap and A/B hook A.
- **06-D13 (07v-F31):** message_why now reads "One Hacker News commenter (2026-11-14) called $5 per 1K closer to average; another named rivals' free monthly searches." The "buyers compare allowances first" generalisation is also removed from the offer, 06-D7 and the A/B rationale.
- **06-D14 (07-verify gaps):** 06-F6 recomputed; "€1,125 per MQL at mid values" did not reproduce and is replaced by €837-€1,524 with the arithmetic in section 9.
- **06-D15 (verifier round 2, checkpoint 3):** message and offer now say "the guide shows each option's free allowance where it has one, and its price per 1,000 after it, sourced and dated" (the old "each of eight options' free allowance" implied all eight have one; Perplexity, P9, and Anthropic list none). 06-F3 and the gap now name what was checked: "this run's content and ads research (02, 03) found no page or ad comparing built-in model search with a dedicated search API on cost" instead of "nobody compares". Checkpoint 3: approved; the offer stays ungated.
- **06-D16 (verifier round 2, 07v-F79):** 06-F3 and the gap now say "platform.openai.com ran 0 Google ads in 90 days (03-F2)"; the unsourced claim that the Anthropic and Gemini developer domains ran 0 ads and publish docs only is dropped (no run file reads those domains). "Found no page or ad comparing" is now "found no page comparing", since 03 read ad counts, not ad text.

## Idea bank checked (companies/perplexity/ideas.md)

| Line | Idea | Used? | Why |
|---|---|---|---|
| 8 | Google Search on niche and migration terms | Set aside | Blocker stands: $100-$300 (€92-€275) per sign-up, no Keyword Planner export (04 gaps) |
| 9 | LinkedIn page and personal posting | Set aside | Who can post is still unknown (inputs §8) |
| 10 | Paid X ads probe | Set aside | No measured X cost under €150 |
| 11 | Newsletters + in-IDE, no Google | Partly: it is the shape of the pick, but in-IDE moved to the reserve | No independent in-IDE benchmark yet |
| 12 | In-IDE probe after TLDR AI is read | **Used** as the day-28 reserve option (06-D9) | Day 28 is when the first TLDR AI send can be read |
| 13 | MCP server hook | Set aside | Not shipped; product work |
| 14 | Campaign sign-up credit | Set aside | Amount still not stated (P9) |
| 15 | Gated guide | Set aside | User chose ungated (the earlier full run (2026-11-30), checkpoint 3); the sign-up is the form |
| 16 | Hook "$5 per 1,000, pay as you go" | Set aside at checkpoint 2 | Buyers call $5 "average" and Parallel matches it (06a-F1); hook now leads on Fast Search $1 after the free tier |
| 17 | Budget splits with Reddit | Set aside | Reddit now fails the ceiling test (04-F2) |

## 1. Goal

Lead gen (growth, demand capture), fixed at Setup. Lead = API sign-up with a key; MQL = a sign-up that buys credits (inputs §1, confirmed).

## 2. Audience

- **Segment:** software and AI product teams building agents or LLM apps, US (inputs §5). Industry and size not targeted (newsletter and contextual reach); assumption: startups to mid-size teams.
- **Role:** the AI engineer who chooses the search API and holds the key (05-brand audiences).
- **Position:** a search-first API not tied to one model, cheaper than built-in model search.

## 3. Message

- **Problem:** free monthly search allowances run out once an agent is in real use (e.g. Exa $10 a month, Tavily 1,000 credits; one Hacker News commenter named rivals' free monthly searches, 06a-F2); past them, a model vendor's built-in search costs Anthropic $10 per 1,000 searches plus tokens, Gemini $14 per 1,000 after 5,000 free a month (01-competitors S14, S15) [S3][S4].
- **Outcome:** after the free tier, current web results at $1 per 1,000 with Fast Search ($5 standard), page fetch $1 per 1,000 URLs, billed per successful request, pay as you go with no subscription, search and page fetch on one key (P23, P7, P24, P8, P2) [S2].
- **Never:** "cheapest" (Parallel matches $1, 01-F3), or a Perplexity free-allowance figure (none published, P9).
- **Proof:** P7, P23, P24, P8, P2, P16 (prepaid credits, $10 minimum on Stripe Projects), P13 and P14 (cookbook, SDK). No benchmarks: P4, P5, P19 dated; P12, P15, P20 unclear (05-D2).
- **Why (06-F3, 06-F4):** against Tavily, Exa, Parallel and AWS price does not separate Perplexity (Parallel matches $1 and $5, Exa Lite $4, AWS $7); a buyer on Hacker News calls $5 per 1K "closer to average" [S9]. Against built-in model search it is a third to a half of the list price.

## 4. Channel and format

The ceiling allows at most $44-$116 (€40-€107) per sign-up at a 3-8% sign-up-to-purchase proxy (04-F2).

| Channel (research) | Cost per sign-up | In € | Learning budget (04) | Decision |
|---|---|---|---|---|
| In-IDE ads | $18-$29 | €17-€27 | not found | Reserve probe day 28 (single vendor) |
| AI newsletters (TLDR AI, Rundown AI, Neuron) | $25-$150 | €23-€138 | none, flat fee | **Picked, €12,000** |
| Native developer networks | $50-$150 per lead | €46-€138 | not found (CPM buy) | **Picked, €6,000** |
| LinkedIn | $80-$200 per lead | €73-€184 | ~$4,000 (€3,672)/30 days, 50 conversions | Rejected |
| Google Search | $100-$300 | €92-€275 | ~$3,000 (€2,754)/30 days, 30 conversions | Rejected |
| Reddit Ads | $150-$800 | €138-€734 | $350 (€321)/7 days, 50+ a week | Rejected |
| X Ads | $500-$2,500 | €459-€2,295 | $350 (€321)/7 days (proxy) | Rejected |

- **Newsletters, €12,000:** 2-4 sends; TLDR AI first (1.15M subscribers, 47% open, site-stated) [S10], then The Rundown AI or The Neuron. Price unpublished and "up to $18,000" appears in one guide (04-F8), so each send is booked against a rate card; if one send is above €6,000, buy secondary slots or move to the other newsletter (to_confirm). Floor: 30 sign-ups at €23-€138 = €690-€4,140.
- **Native developer networks, €6,000:** daily.dev, EthicalAds or Carbon (media planner picks), US, continuous. Floor: 30 at €46-€138 = €1,380-€4,140.
- **Reserve, €2,000 (10%, the test ring-fence):** day 28 to an in-IDE probe if the first TLDR AI send is read, else to the channel under €67 per sign-up.
- **Mixes weighed:** newsletters only (one unknown rate card carries the test); newsletters + Reddit (Reddit fails ceiling and learning); newsletters + in-IDE from day 1 (single-vendor data); newsletters + LinkedIn (learning takes most of the budget). Sponsored articles: no per-article price or reach, no effective CPM. Meta: no developer benchmark. Learning budgets: neither picked channel has a platform learning phase recorded; both are bought flat or by CPM (assumption).
- No Google or LinkedIn pick, so no vs_cheaper case is needed.

## 5. Hook and CTA

- **Hook A (challenger's, checkpoint 2):** "Anthropic $10 per 1,000 searches plus tokens; Gemini $14 per 1,000 after 5,000 free a month. Perplexity: $5 per 1,000, or $1 with Fast Search, one key."
- **CTA:** "Get your API key" (Console sign-up, the lead event).

## 6. Offer

Ungated guide, **to create**: "What web search for agents costs after the free tier" (Perplexity, OpenAI, Anthropic, Gemini API, Tavily, Exa, Parallel, AWS AgentCore): each option's free allowance where it has one, and its price per 1,000 after it, sourced and dated, plus Perplexity's one-key total (search $5 per 1,000 or $1 with Fast Search; page fetch $1 per 1,000 URLs), ending in "Get your API key". It covers free allowances, which one Hacker News commenter raised (06a-F2), and the gap no one fills: a neutral price comparison (02 content gaps), while Exa, Parallel and others publish pages naming Perplexity (01 gaps). Perplexity's row shows "sign-up credit: amount not published" (P9) and no "cheapest" wording. Existing offers behind it: Console sign-up, Quickstart, cookbook (46 examples), Python SDK (inputs §6). No sign-up credit promised (P9). Leads meet the MQL definition only by buying credits: the guide's last section shows the path (buy credits, $10 minimum via Stripe Projects, P16; tiers from $50, P10).

## 7. Timing

- **56 days, 2027-02-01 to 2027-03-28** (the market researcher's suggestion, re-argued for this mix): four newsletter sends two weeks apart (weeks of 02-08, 02-22, 03-08, 03-22), each read after 7 days, the first before the day-28 review (2027-02-28); native needs about four weeks per read; HumanX (03-08/10) and NVIDIA GTC (03-15/18) fall inside [S13]. No send and no budget change 2027-02-13 to 2027-02-16 (Washington's Birthday, 02-15) [S12].
- Credit purchases read to 2027-04-27 (30-day window). Guide live 2027-01-25.
- Organic runs 12 months, 2027-02-01 to 2028-01-31.

## 8. The gap

Segment: **Frontier-model APIs with built-in web search** (OpenAI, Anthropic, Google (Gemini API), xAI). platform.openai.com shows 0 Google ads in 90 days (03-F2) [S14]; Meta shows no "OpenAI API" ads from OpenAI (03-F3); this run's content and ads research (02, 03) found no page comparing built-in model search with a dedicated search API on cost per 1,000 (02 content gap); OpenAI's only web search entry in the window is a medical index (02-F6). Demand exists: "web search api for llm" and "how to add web search to llm" are typed (04 demand). Perplexity's own ads sell consumer products, not the API (03-F5).

## 9. Success criteria

| Metric | Target | Basis |
|---|---|---|
| Sign-ups (leads) | 170-450 | €18,000 ÷ €107-€40 |
| Cost per sign-up | €40-€107 (gate €67) | 04-F2 |
| MQLs (credit purchase, read to 2027-04-27) | 14-36 | 14 = €18,000 ÷ €1,333 |
| Cost per MQL (decides, low confidence) | €500-€1,333 | Setup ceiling |

Rough estimate, not simulated (06-F6, recomputed at verifier round 1, 06-D14): €12,000 / €23-€138 = 87-522 newsletter sign-ups and €6,000 / €46-€138 = 43-130 native ($25-$150 and $50-$150 at EUR/USD 1.0894), so 130-652 sign-ups and 4-52 MQLs at 3-8%. Cost per MQL at 5.5% depends on the midpoint:

| Midpoint used | Sign-ups | MQLs (5.5%) | Cost per MQL (€18,000 ÷ MQLs) |
|---|---|---|---|
| Sign-up range midpoints (304.5 + 86.5) | 391 | 21.5 | €837 |
| Geometric-mean costs (√(25×150) = $61.24 = €56.21; √(50×150) = $86.60 = €79.50) | 213.5 + 75.5 = 289.0 | 15.9 | €1,133 |
| Arithmetic-mean costs ($87.50 = €80.32; $100 = €91.79) | 149.4 + 65.4 = 214.8 | 11.8 | €1,524 |

So about €837-€1,524 per MQL: under the €1,333 ceiling at two of three midpoints, above it at the third. The earlier "€1,125" used the geometric means and rounded MQLs to 16. The media planner and simulator replace this.

## 10. Stop rules

- Do not book the next newsletter send if the last one is above €107 per sign-up 7 days after send.
- Pause a native network or placement at a 7-day rolling cost per sign-up above €107 after €1,500, or €500 spent and 0 sign-ups (rolling window: thin channels, learnings 2026-11-30).
- Native frequency cap 3 per user per week (default).
- Day-28 review: reserve released only under €67 per sign-up, never above €107; budget moves at most 30%.
- No scale if cost per MQL is above €1,333 or purchase rate below 3% at the 2027-04-27 read.

## 11. A/B test

Variable: **hook** (offer, CTA and format held the same). A "Anthropic $10 per 1,000 searches plus tokens; Gemini $14 per 1,000 after 5,000 free a month. Perplexity: $5 per 1,000, or $1 with Fast Search, one key." vs B "Free search tiers run out. See what web search for agents costs after them: eight options, sourced and dated." Why B: A leads on Perplexity's price against built-in model search; B leads on free allowances, which one Hacker News commenter raised (06a-F2), and the neutral guide, with no Perplexity price. The read shows whether a price claim or the comparison itself drives cheaper sign-ups and tells organic which angle to write more of. The old $5 hooks are dropped (06a-F1). Winning metric: cost per sign-up; guardrail: sign-up-to-credit-purchase rate. Alternate newsletter sends, paired native units. Likely too little volume for a clean winner per channel; read pooled.

## 12. Budget flag

**Small.** Perplexity is a large company; Tavily runs 60 and Exa 37 Google ads in 90 days (03-F1); Exa raised a $250M Series C, Parallel $100M (01-competitors). €20,000 reaches a 30-sign-up floor in two channels but no 30-MQL floor and no visibility next to them. Budget not changed.

## Organic part

- **12 months, 9-10 h/week** of 10 available (default). Company blog: guide, 2 SEO articles a month, monthly price refresh (~4 h/week); backlinks to the guide (2 h); one developer-relations engineer replying on Reddit and Hacker News with disclosed affiliation, one HN submission of the guide (3 h); measurement (1 h).
- **Keywords** (04 organic; positions today unknown, no volume source): perplexity api pricing (price, target 1), perplexity api key (product, 1), the retired-API migration term (solution, 3), tavily vs perplexity (solution, 8), cheapest web search api for llm (price, 10), best web search api for llm (solution, 10), how to add web search to llm (informational, 10). Own-brand targets are not big jumps; new comparison pages into the top 10 are flagged as uncertain.
- **Review points:** month 3 indexing and own-brand top 3; month 6 sign-ups per hour by activity, cut the lowest; month 9 up to four places on comparison terms, AI-answer click loss; month 12 organic cost per MQL on total cost against €1,333.
- **Leading indicators:** pages indexed, rankings, referring domains, UTM sign-ups, replies with upvotes, returning visitors.
- **Downside:** AI answers cut clicks 38-58% at the same position (04 click_loss); the 12-month review uses the low case.

## How they support each other

| Link | How | Label |
|---|---|---|
| organic → paid | The guide is the landing page for every paid placement | inferred |
| paid → organic | The hook A/B shows whether the price-after-free-tier claim or the neutral free-tier comparison converts before more articles take that angle | inferred |
| organic → paid | HN and Reddit replies reach developers already comparing providers there (04-F6) | inferred |

Split: €20,000 paid media (plus 3-5 h/week paid team time) and 10 h/week organic. Paid carries the MQL target in the first months while SEO ramps; per playbook §6a the ceiling judges the paid part only.

## Alternative considered

Newsletters €14,000 + in-IDE ads €4,000 from day 1 + €2,000 reserve: in-IDE has the lowest published cost per sign-up (€17-€27) but rests on one vendor that sells the format; worth it if an independent in-IDE benchmark appears before launch.

## Risks and assumptions

- MQL definition confirmed; €1,333 ceiling given at Setup, an assumption until the company confirms it.
- Sign-up-to-credit-purchase 3-8% is a general free-to-paid proxy [S11]; the deciding driver of cost per MQL.
- Newsletter and native costs are vendor benchmarks, US-weighted, not priced per placement.
- Perplexity's sign-up credit has no published amount (05-F5, P9): the free-tier guide shows Perplexity without a free allowance next to rivals that have one, and conversion may be lower than the proxy.
- Parallel matches $1 Fast Search and $5 (01-F3): no "cheapest" claim anywhere; the price separation holds only against built-in model search.
- No effect size for a free-allowance hook versus a price hook exists in the run; the hook A/B measures it. Cost per sign-up is the reported €23-€138 newsletter range, not simulated (06a-F4).
- Organic: AI answers and algorithm changes can cut clicks (downside above).

## Gaps

- Sign-up-to-purchase rate: public data only; cost per MQL low confidence.
- Newsletter, native and in-IDE prices per placement not found; learning budgets for native and in-IDE not found (treated as not binding).
- Search volumes and positions: public data only (no volume source).
- From public Reddit, X and LinkedIn data. Connect Reddit Data API, X API and LinkedIn Community Management API for more depth.
- 02-content and 03-ads partial (quick run); inputs §8 not found (defaults below); deal value: connect HubSpot for your deal values.
- benchmarks/channels.md not opened: 04-market carries this run's rows.

## To confirm

| Item | Default | Why |
|---|---|---|
| Hourly rate | €75/h | inputs §8 not found |
| Organic hours | 10 h/week, 12 months | inputs §8 not found |
| Tools and production | €300/month | inputs §8 not found |
| Who can post | Blog and docs; one devrel engineer on Reddit and HN, disclosed | inputs §8 unknown |
| Paid team hours | 3-5 h/week, apart from organic | paid total cost |
| Newsletter rate cards | TLDR AI first send only after the rate card; above €6,000 a send, secondary slots or another newsletter | prices unpublished |
| Native network | Media planner picks daily.dev, EthicalAds or Carbon | no per-network price |
| Tracking | UTM per placement; Console sign-up as conversion; credit purchase joined by account ID; 30-day window | MQL is a billing event |
| Competitor prices and free allowances | Sourced, dated list prices and published allowances (Gemini API 5,000 a month, Tavily 1,000 credits, Exa $10), refreshed monthly; no competitor brand bidding | FTC Act; allowances change often |
| Perplexity's row in the guide | "Sign-up credit: amount not published"; pay as you go from a $10 credit purchase (P16) | No published amount (05-F5, P9) |
| "Cheapest" wording | Never used | Parallel matches $1 and $5 (01-F3) |
| Page fetch price | $1 per 1,000 URLs as on the pricing page 2026-11-30, re-checked before launch | Part of hook A and the guide |
| Privacy URL, consent, ad label | Perplexity's standard ones | checkpoint 1: not blocking |
| Budget basis | Media only, net of tax | hours counted apart |
| Guide live | 2027-01-25 | landing page |

## Sources

- S1 ECB euro reference rate, USD, https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html (2026-11-30, accessed 2026-11-30)
- S2 Perplexity docs, Pricing, https://docs.perplexity.ai/docs/getting-started/pricing.md (undated, 2026-11-30)
- S3 Anthropic web search tool docs, https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool (undated, 2026-11-30)
- S4 Gemini grounding with Google Search, https://aistudio.google.com/docs/google-search (undated, 2026-11-30)
- S5 Toolradar, Cost Per Lead Benchmarks for B2B SaaS 2026, https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas (2026-04-23, 2026-11-30)
- S6 Idlen, Developer Advertising Benchmarks 2026, https://www.idlen.io/blog/developer-advertising-benchmarks-2026/ (2026-01-20, 2026-11-30)
- S7 daily.dev, Developer Paid Media Benchmarks 2026, https://business.daily.dev/resources/developer-paid-media-benchmarks-2026-cpm-cpc-ctr-by-channel/ (2026-10-29, 2026-11-30)
- S8 Stackmatix, Reddit Ads Minimum Spend, https://www.stackmatix.com/blog/reddit-ads-minimum-spend (2026-03-09, 2026-11-30)
- S9 Hacker News comments via Algolia, query tavily, https://hn.algolia.com/api/v1/search?query=tavily&tags=comment&hitsPerPage=15 (2026-11-14, 2026-11-30)
- S10 TLDR advertise, AI engineers audience, https://advertise.tldr.tech/audiences/ai-engineers/ (undated, 2026-11-30)
- S11 Lenny's Newsletter with OpenView, free-to-paid conversion, https://www.lennysnewsletter.com/p/what-is-a-good-free-to-paid-conversion (2023-08-01, 2026-11-30)
- S12 officeholidays.com, USA 2027, https://www.officeholidays.com/countries/usa/2027 (undated, 2026-11-30)
- S13 ctaio.dev, AI conferences guide, https://ctaio.dev/en/guides/ai-conferences/ (2026-10-23, 2026-11-30)
- S14 Google Ads Transparency Center, platform.openai.com, US, 90 days, https://adstransparency.google.com/?region=US&domain=platform.openai.com&start-date=2026-09-01&end-date=2026-11-30 (undated, 2026-11-30)
