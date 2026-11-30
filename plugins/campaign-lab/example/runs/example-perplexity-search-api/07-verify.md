# 07 Verify: Perplexity Search API, US, mixed, Lead gen (checkpoint 3 re-check)

- Step: 07-verify · Agent: verifier · Run: runs/example-perplexity-search-api · Written: 2026-11-30T21:30+01:00 · Status: complete
- Company: perplexity · Product: search-api · Mode: mixed · Goal: Lead gen
- Scope: only the checkpoint 3 changes (8-section outline, hook B, A/B sync, ungated offer, 06-strategy sync). Everything else carried from round 2 (raw/07-verify-r2.*). Finding IDs kept; new ones are 07v-F18 to F25 and 07v-D8 to D12.

## Summary

- **Verdict: needs rework.** Claims: 49 pass, 2 fail, 27 unknown (78 rows). The two fails are one-line wording fixes: the guide's consent line says the Console sign-up "uses Perplexity's own terms" with no source (07v-F18), and offer.gated_why says "no gated content" where the brand file says only "No gated white paper found" (07v-F19).
- **Outline (8 sections).** Perplexity, Anthropic, Gemini, Time Machine, the Tavily and Exa quotes, OpenAI inline citations, Fast Search, billing and sign-up claims all pass. Every competitor price, latency, response field, first-call step and fit line is [NEED]: unknown, not fail.
- **Exa "$10 of free credit per month" passes.** I checked exa.ai/pricing this round: the free balance "resets to $10 on the first of every month" (07v-F20, undated page). The copy cites a 01-competitors gap line with no page; cite the pricing page with its access date instead.
- **Hook B.** Recounted: 68 characters, not 73; Reddit headline 184, not 189; X post 204, not 209. All within limits (X 280, card 70, Reddit 300 assumed). A and B share body, TLDR body, Reddit button, CTA and card headline; only the hook differs. 06-strategy ab_test.b, 06-D13 and data.hook are synced (pass).
- **The promise.** The guide as outlined can keep "prices side by side, sourced and dated" for Perplexity, Exa and OpenAI once each row carries its unit, source and access date (Exa: $4 per 1k lite or $7 per 1k auto and fast; OpenAI: $10 per 1k calls plus tokens). Tavily's pricing page gives $0.008 per credit and no per-1,000 figure, so its row needs the credits-per-search figure from Tavily's docs before a per-1,000 comparison is fair (07v-F21, F23).
- **B and the guide must not run until every competitor row is filled.** A's TLDR body carries the same sourced-price promise ("The guide lists each price with its source and the date it was checked"), so A's TLDR send waits too (07v-F25, 07v-D11). Reddit and X posts that cite the table also wait.
- **Fetches:** 3 of 4 (Exa, Tavily and OpenAI pricing). Research fails from round 2 are carried and not in the verdict.

## Claim trace table

Result: pass, fail or unknown. "Carried" = round 2 result unchanged (source unchanged). Rows 14 to 40 are the copy's `data.claims` with `where` `offer.outline[n]` (outline 0 to 7), traced against the rebuilt outline.

| # | Claim | Location | Source | Result | Reason | Fix |
|---|---|---|---|---|---|---|
| 1 | $5 per 1,000 successful requests | A.headline (TLDR title, Reddit, X) | P7; V1 | pass | Pricing page (carried) | none |
| 2 | pay as you go, with no subscription | A.body, B.body | P8; V6 | pass | Quickstart (carried) | none |
| 3 | One API key covers search, page fetch and agents | A.body, B.body | P2; B1 | pass | Carried | none |
| 4 | Tavily, Exa or OpenAI web search? Prices side by side, sourced and dated. | B.headline (TLDR title, Reddit, X) | offer.outline[0], [7] | unknown | Promise about the guide; Tavily unit missing; competitor rows [NEED]; 07-D3 gate | No copy change; B does not run until rows are filled (07v-D11) |
| 5 | The guide lists each price with its source and the date it was checked | A.tldr_body, B.tldr_body, landing.subheadline, landing.offer | offer.outline[7] | unknown | Promise about the unbuilt guide; A's TLDR body carries it too | Hold A's TLDR send and B until every row is sourced |
| 6 | Anthropic web search $10 per 1,000 searches plus tokens (checked 2026-11-30) | landing.problem | S9; V2 | pass | Carried | none |
| 7 | Gemini 3 and newer models: $14 per 1,000 search requests after 5,000 free per month (checked 2026-11-30) | landing.problem | S10; V3 | pass | Carried | none |
| 8 | Fast Search $1.00 per 1,000 | landing.outcome | P7; V1 | pass | Carried | none |
| 9 | prepaid credits | landing.outcome | P16; V6 | pass | Carried | none |
| 10 | seven APIs that share one API key and one host | landing.outcome | P2 | pass | Carried | none |
| 11 | Python SDK, pip install perplexityai | landing.proof | P14 | pass | Carried | none |
| 12 | 46 cookbook examples | landing.proof | P13; V7 | pass | Carried | none |
| 13 | Get your API key opens the API Console | landing.after | B1; V6 | pass | Carried | none |
| 14 | Perplexity Search API $5 per 1,000 successful requests, Fast Search $1.00 per 1,000 | offer.outline[0] | P7; V1 | pass | Pricing page | none |
| 15 | Tavily, Exa and OpenAI web search list prices | offer.outline[0] | [NEED] | unknown | Placeholder. Units now visible: Exa $4 per 1k (lite), $7 per 1k (auto, fast); OpenAI $10 per 1k calls plus tokens; Tavily $0.008 per credit | Fill each row with unit, source, access date; Tavily via its docs; OpenAI "plus tokens"; Exa search type named (to_confirm) |
| 16 | Anthropic $10 per 1,000 searches, plus tokens; Gemini 3 and newer models $14 per 1,000 search requests after 5,000 free per month | offer.outline[0] | S9, S10; V2, V3 | pass | Both match; no Gemini token clause | none |
| 17 | Perplexity Search API response shape | offer.outline[1] | [NEED] | unknown | Placeholder | Confirm on the Search API docs (to_confirm) |
| 18 | Time Machine can add a date cutoff to Search API results, up to 365 days back | offer.outline[1] | P11; V4 | pass | Carried | none |
| 19 | Tavily: 'Connect your AI agents to the web' | offer.outline[1] | S11; V8 | pass | Carried | none |
| 20 | Exa: 'The world's data for AI agents' | offer.outline[1] | S12; V9 | pass | Carried; intro paraphrase supported | Match claim text to intro (not a fail) |
| 21 | OpenAI web search is a tool inside OpenAI's own API whose answers carry inline citations | offer.outline[1] | S13; V10; V17 | pass | Carried; pricing page lists web search as an API tool | none |
| 22 | response fields for Tavily, Exa and OpenAI web search | offer.outline[1] | [NEED] | unknown | Placeholder | From each vendor's docs, dated (to_confirm) |
| 23 | Perplexity has a Fast Search option at $1.00 per 1,000 | offer.outline[2] | P7 | pass | Price option; no latency claim made | none |
| 24 | latency of the Perplexity Search API, Tavily, Exa and OpenAI web search | offer.outline[2] | [NEED] | unknown | Placeholder; no dated test | Keep the no-speed line or run one dated test (to_confirm) |
| 25 | API key from the API Console, Quickstart, API Playground, pip install perplexityai, 46 cookbook examples | offer.outline[3] | P13, P14; S15; S3 | pass | Console, Quickstart, cookbook seen; Playground in brand offers (login not verified) | none |
| 26 | tavily-python 1.4k GitHub stars, tavily-mcp 2.5k stars, exa-mcp-server about 5.3k stars (checked 2026-11-30) | offer.outline[3] | S18 (01 community) | pass | Matches 01; GitHub not re-read | none |
| 27 | OpenAI web search is a tool inside OpenAI's API, next to its models | offer.outline[3] | S13; V17 | pass | Web search in OpenAI's API tools table | none |
| 28 | first-call steps for Tavily, Exa and OpenAI web search | offer.outline[3] | [NEED] | unknown | Placeholder | From vendor docs, dated (to_confirm) |
| 29 | Perplexity's pricing page lists no free credit | offer.outline[4] | S18 (01 gaps) | unknown | 01 says "not observed on that page"; copy states it as fact | "We found no free credit on the pricing page (checked 2026-11-30)", or re-read the page |
| 30 | sign-up credit for some new accounts, no amount stated, 60-day expiry | offer.outline[4] | P9 | pass | Brand P9 | none |
| 31 | Exa: $10 of free credit per month | offer.outline[4] | exa.ai/pricing (V15); S18 gap line | pass | Page: "free balance resets to $10 on the first of every month"; $10 on sign-up; no payment method | Cite exa.ai/pricing with access date, not the 01 line (not a fail) |
| 32 | Tavily and OpenAI web search free credit or free tier | offer.outline[4] | [NEED] | unknown | Tavily: Researcher plan 1,000 credits per month (V16); OpenAI not checked | Fill Tavily with access date; check OpenAI (to_confirm) |
| 33 | pay as you go on prepaid credits, with no subscription | offer.outline[5] | P8, P16; V6 | pass | Quickstart; P16 | none |
| 34 | usage tiers rise with total credits bought, Tier 1 from $50, and never go down | offer.outline[5] | P10 (brand, current) | pass | "Tiers never downgrade"; Tier 1 $50+; rate-limits page not re-read | none |
| 35 | competitor billing models | offer.outline[5] | [NEED] | unknown | Placeholder; Tavily bills per credit | Fill from vendor docs, dated (to_confirm) |
| 36 | same key as the rest of the Perplexity API Platform (seven APIs, one key); pay as you go | offer.outline[6] | P2, P8 | pass | Brand | none |
| 37 | Perplexity Search API fits when your own model or agent reads the search results | offer.outline[6] | S15 (inferred); [NEED] | unknown | Inferred; response shape not confirmed | Keep [NEED] until confirmed |
| 38 | OpenAI web search fits teams already on OpenAI models who want cited answers without a second vendor | offer.outline[6] | S13, S18 | pass | 01 why_same_buyer; inline citations | none |
| 39 | Tavily and Exa fit by use case | offer.outline[6] | [NEED] | unknown | Placeholder | Once rows are sourced (to_confirm) |
| 40 | every price and fact links to the vendor's own page with the date we checked it; Perplexity, Anthropic and Gemini rows checked 2026-11-30 | offer.outline[7] | 06-D10; S1, S9, S10 | unknown | Method promise for the unbuilt guide; the 2026-11-30 dates are right | Keep as method; check when built |
| 41 | Tavily: 'Connect your AI agents to the web' | seo.vs-tavily.intro | S11; V8 | pass | Carried | none |
| 42 | Exa: 'The world's data for AI agents' | seo.vs-exa.intro | S12; V9 | pass | Carried | none |
| 43 | OpenAI's web search tool answers with inline citations inside its own API | seo.vs-openai-web-search.intro | S13; V10 | pass | Carried | none |
| 44 | support for the earlier chat completions API ended on 27 Sep 2026; docs move those requests to the Agent API | seo.migration.intro | P18; V5 | pass | Carried | none |
| 45 | the Search API fits when your own model or agent reads the search results | seo.migration.intro | B1 (inferred); [NEED] | unknown | Carried | Confirm response shape |
| 46 | We plan to refresh the prices monthly (a plan, owner to confirm under inputs §8) | organic.hn_comment | 06-strategy | pass | Carried | none |
| 47 | built-in search lists at $10 per 1,000 searches plus tokens on Anthropic's API, and $14 per 1,000 search requests for Gemini 3 and newer models after 5,000 free per month (checked 2026-11-30) | organic.reddit_reply | S9, S10; V2, V3 | pass | Carried | none |
| 48 | the Perplexity Search API is $5 per 1,000 successful requests, on prepaid credits with no subscription | organic.reddit_reply | P7, P8, P16; V1, V6 | pass | Carried | none |
| 49 | Each price has its source and the date we checked it | landing.subheadline | offer.outline[7] | unknown | Promise about the unbuilt guide | As row 5 |
| 50 | every price linked to the vendor's own page with the date we checked it | landing.offer | offer.outline[7] | unknown | Promise about the unbuilt guide | As row 5 |
| 51 | with sourced prices | organic.hn_title | offer.outline[7] | unknown | Depends on [NEED] rows | Post only after every row is sourced |
| 52 | Every price in the table links to the vendor's own pricing page with the date we checked it | organic.hn_comment | offer.outline[7] | unknown | Table not built | As row 5 |
| 53 | with a source and check date for each price | organic.x_post | offer.outline[7] | unknown | As row 5 | As row 5 |
| 54 | each price linked to its source | organic.reddit_reply | offer.outline[7] | unknown | Table not built | As row 5 |
| 55 | I work on the Perplexity API team | organic.reddit_reply, organic.hn_comment, organic.x_post | inputs §8 | unknown | Poster not named | Confirm poster and role before any post |
| 56 | Give your agent web search at $5 per 1,000 successful requests. | 06-strategy data.hook | P7 | pass | Equals copy A | none |
| 57 | The Perplexity Search API is $5 per 1,000 successful requests, pay as you go with no subscription, on one API key for search, page fetch and agents | 06-strategy data.message | P7, P8, P2 | pass | Carried | none |
| 58 | Anthropic lists $10 per 1,000 searches plus tokens, Gemini 3 and newer $14 per 1,000 search requests after 5,000 free per month | 06-strategy data.message | S9, S10; V2, V3 | pass | Carried | none |
| 59 | the guide shows it next to Tavily, Exa and OpenAI web search | 06-strategy data.message | offer (to create) | unknown | Guide not built | Check when it exists |
| 60 | Pricing and pay-as-you-go are one of the clearest current, quotable product claims | 06-strategy data.message_why | B1 | pass | Carried | none |
| 61 | the price sits at a third to a half of Anthropic's and Gemini's listed built-in search prices | 06-strategy data.message_why | P7; S9, S10 | pass | Carried | none |
| 62 | the comparison guide answers the 'vs Perplexity' pages competitors already publish | 06-strategy data.message_why | 02-F2 | unknown | 02-F2 date not checked; "answers" promises an unbuilt guide | Say "is planned to answer" until built |
| 63 | Anthropic's and Gemini's built-in search costs (Anthropic $10 per 1,000 searches plus tokens; Gemini 3 and newer $14 per 1,000 search requests after 5,000 free per month) | 06-strategy data.gap | S9, S10; V2, V3 | pass | Carried | none |
| 64 | none of them advertises it or publishes comparisons; 0 Google ads in 90 days | 06-strategy data.gap; 06-F1 | 03-ads (not re-read) | unknown | Carried | Keep as inferred, or cut the ads part |
| 65 | Perplexity has no comparison or migration page while three competitors publish pages naming its API; Perplexity's ads do not sell the API | 06-strategy data.gap | 02-F2; 03-ads | unknown | Carried | Check 02-F2 and 03-ads before use |
| 66 | Anthropic's and Gemini's built-in web search lists at (...) | 06-F1 | S9, S10; V2, V3 | pass | Carried | none |
| 67 | their developer domains ran 0 Google ads in 90 days and publish docs only | 06-F1; 06-D2 | 03-ads; 02-F5 | unknown | Carried | As row 64 |
| 68 | Anthropic and Gemini list (...) against $5 per 1,000 successful requests (P7) | 06-D2 | P7; S9, S10 | pass | Carried | none |
| 69 | show 0 Google ads on developer domains and publish only docs on search | 06-D2 | 03-ads; 02-F5 | unknown | Carried | As row 64 |
| 70 | AI answers cut clicks by 58% at position one and 38.8% at position four (Ahrefs) | 06-strategy.md Risks | V13; S10 | pass | Carried; 04-F19 reference still wrong (research fail) | Fix 04-F19, not this line |
| 71 | Price is one of the clearest current, quotable product claims (P7) | 07-copy data.hook_why | B1; P7 | pass | Carried | none |
| 72 | developers search for the cheapest web search API | 07-copy data.hook_why | 04-market (proxy) | pass | Carried | none |
| 73 | $5 per 1,000 successful requests, pay as you go | seo-metas | P7, P8; V1; B6 | pass | Carried | none |
| 74 | The Perplexity Search API is $5 per 1,000 successful requests, pay as you go | seo-h1-intros | P7, P8; V1 | pass | Carried | none |
| 75 | If your app used the generated answers, start with the Agent API. | seo.migration.intro | P18; V5 | pass | Carried | none |
| 76 | the API Console sign-up uses Perplexity's own terms | landing.consent | none | **fail** | Factual statement with no source; Console terms not cited or read (07v-F18) | Cut the clause, or cite the Console terms page with access date |
| 77 | Perplexity's own offers are self-serve with no gated content. | offer.gated_why | B1 ("No gated white paper found") | **fail** | Says more than the brand file (07v-F19) | Replace "with no gated content" with "and no gated white paper was found (brand.md, CTA patterns)" |
| 78 | The API Console sign-up is the only form | copy.landing Form fields | B1 (Offers: sign-up, gated yes) | pass | Sign-up is the one gated form; no form on the guide | none |

Counts: pass 49, fail 2, unknown 27.

Round 2 rows not in the rebuilt copy (dropped, not failed): the outline[0] segment sentence, the "list prices from each vendor's own pricing page" method row, the "seven APIs" outline row at [5], and the "create the key" row at [8]. Their substance is covered by rows 14 to 40.

## Brand fit

- **Address and tone:** informal "you", short declarative sentences, no exclamation marks. Hook B is a question plus a fragment; a creative choice, not a fail. Pass.
- **Vocabulary:** Perplexity Search API, API Console, Quickstart, Fast Search, pay as you go, successful requests, prepaid credits, one API key. All follow the brand file. Pass.
- **Proof:** no customer quotes, no superlatives, no benchmark claims in the public copy. The gated_why overstatement is the one brand-level wording issue (row 77). Pass otherwise.

## Rules check

| Rule | Result | Note |
|---|---|---|
| one CTA per asset | pass | Reddit: "Sign Up" button only. TLDR AI, X and the guide: "Get your API key" |
| CTA matched to goal | pass | The lead event is the API sign-up |
| A and B differ only in the test variable | pass | Only the hook differs in TLDR title, Reddit headline and X post |
| A and B share body and CTA | pass | Body, TLDR body, Reddit button, X card headline, CTA and landing page identical |
| 06-strategy ab_test.b, 06-D13, data.hook synced | pass | ab_test.b equals copy B; 06-D13 ungated; data.hook equals copy A |
| character limits | pass | A: hook 63, TLDR title 63, Reddit 179, X 199, card 58. B: hook 68, Reddit 184, X 204, card 58. The copy's B counts (73, 189, 209) are wrong: fix the count fields (07v-F24, not a fail) |
| X post 280, X card 70 | pass | 204 and 58 for B |
| Reddit headline limit | unknown | 179 and 184 against an assumed 300; to_confirm |
| TLDR AI ad spec | unknown | to_confirm |
| consent line on the form | pass | No form on the guide; the terms clause is a fail (row 76) |
| privacy URL, consent text, ad label | unknown | RV3, to confirm, not blocking |
| advertising law: fair, verifiable comparisons (FTC Act) | unknown | No ad carries a competitor price. The guide's price row must show each vendor's unit: Tavily per credit, OpenAI per 1k calls plus tokens, Exa per search type. B and A's TLDR send wait |
| price claims carry dates | pass | Copy carries "checked 2026-11-30". Exa, Tavily and OpenAI pages are undated; our access date must be shown |
| no superlatives without proof | pass | None |
| retired name only in migration title, meta, H1, keyword, plus one note | pass | Unchanged |
| organic affiliation stated first | pass | Carried |
| offer: gated form fields as few as the goal needs | pass | Ungated: none |
| offer status and location | pass | To create; lives_at [NEED] |
| AI tells and dashes in short copy | pass | No em dashes |

Counts: 13 pass, 4 unknown, 0 fail (rule level). The two claim fails are listed under Claim trace.

## Research spot-check

Carried from round 2, unchanged (4 pass, 3 fail, 1 unknown). The fails are research files, not copy, and are not counted in the verdict.

| File | Claim | Source | Result | Note |
|---|---|---|---|---|
| 04-market | Newsletter lead-gen $25-$150 per lead; primary $80-$400 per MQL, sign-up cost could not be read | V12 | pass | Carried |
| 04-market | 04-F19: AI answers cut clicks on top results by 38-58% | V13 | fail | Carried. Ahrefs: 58% at position one; 38.8% at position four |
| 06b-seo | 06b-F7: 58% at position one and 38.8% at position four | V13 | pass | Carried |
| 06-strategy | 06-D12: TLDR AI 53-320 sign-ups (EUR divided by USD) | V12; B7 | fail | Carried. No FX conversion |
| 06b-seo | Summary: meta descriptions 126-146 characters | B6 | fail | Carried. The set runs 126 to 152 |
| 02-content | Parallel page naming Perplexity's API, 2026-11-20 (02-F2) | V11 | unknown | Carried |
| 01-competitors | Google $14 per 1,000 after 5,000 free per month | V3 | pass | Carried |
| 04-market | TLDR AI reaches AI engineers | V14 | pass | Carried; subscriber figure not checked |

### Competitor sourcing read this round (not copy claims; for the copywriter's [NEED] rows)

| Vendor | Page | What it shows | Use in the guide's row |
|---|---|---|---|
| Exa | exa.ai/pricing (V15, undated) | Search from $4 per 1k requests (lite, up to 10 results); $7 per 1k (auto, fast); free balance $10 per month, reset on the 1st | Name the search type; access date; the $10 free-credit row now has a page |
| Tavily | tavily.com/pricing (V16, undated) | Pay as you go $0.008 per credit; no per-1,000 price; Researcher plan 1,000 credits per month free | Per credit only; the credits-per-search figure comes from Tavily's docs (not read) before a per-1,000 row |
| OpenAI | developers.openai.com/api/docs/pricing (V17, no effective date) | Web search $10.00 per 1k calls plus search content tokens (non-preview); $25.00 per 1k calls for the preview tool on other models | Say "plus tokens" and which tool variant |

These facts are for the copywriter to put into the [NEED] rows with unit, source and access date. The verifier has not filled any row.

## Gaps

- **Scope.** Only the checkpoint 3 changes were re-checked; round 2 results carried.
- **Not read:** Tavily's docs (credits per search), OpenAI free tier, Exa search-type details, the Perplexity pricing page for credits (01 says "not observed"), the Console terms page, GitHub star pages, 03-ads, the 02-F2 date, the TLDR AI subscriber figure.
- **Per-vendor units.** Tavily is per credit; OpenAI is per 1k calls plus tokens; Exa depends on the search type. The outline's heading "Price per 1,000 requests" needs the unit per vendor, or the side-by-side is not like-for-like (advertising law, unknown).
- **B and the guide.** B and A's TLDR send do not run until every competitor row carries unit, source and access date (07-D3, 07v-D11). The Reddit and X posts and the Hacker News submission that point to the table wait too.
- **To confirm (not fails):** competitor rows and their units; billing models, response fields and first-call steps; OpenAI free tier; privacy URL, consent text, ad label (RV3); TLDR AI ad spec; Reddit headline limit and buttons; guide final URL; Search API response shape; who posts (inputs §8); FX basis for the sign-up estimates.
- **Carried research fails (not in verdict):** 04-F19 click-loss wording; 06-D12 EUR divided by USD; 06b-seo meta range in the summary.

## Sources

1. [V1] Perplexity docs, Pricing, https://docs.perplexity.ai/docs/getting-started/pricing.md (undated, accessed 2026-11-30)
2. [V2] Anthropic, Web search tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool (undated, accessed 2026-11-30)
3. [V3] Google AI Studio, Grounding with Google Search, https://aistudio.google.com/docs/google-search (undated, accessed 2026-11-30)
4. [V4] Perplexity blog, Time Machine, https://www.perplexity.ai/hub/blog/freeze-the-web-with-perplexity-time-machine (2026-11-25, accessed 2026-11-30)
5. [V5] Perplexity docs, Migrate from Sonar overview (undated, accessed 2026-11-30)
6. [V6] Perplexity docs, Quickstart, https://docs.perplexity.ai/docs/getting-started/quickstart (undated, accessed 2026-11-30)
7. [V7] Perplexity docs, Cookbook index (undated, accessed 2026-11-30)
8. [V8] Tavily homepage, https://www.tavily.com (undated, accessed 2026-11-30)
9. [V9] Exa homepage, https://exa.ai (undated, accessed 2026-11-30)
10. [V10] OpenAI, Web search guide, https://developers.openai.com/api/docs/guides/tools-web-search (undated, accessed 2026-11-30)
11. [V11] Parallel, Parallel vs. Perplexity, https://parallel.ai/articles/perplexity-search-api-vs-parallel-search-api (2026-11-22, accessed 2026-11-30)
12. [V12] Toolradar, Cost Per Lead Benchmarks for B2B SaaS, https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas (2026-04-23, accessed 2026-11-30)
13. [V13] Ahrefs, AI Overviews Reduce Clicks by 58%, https://ahrefs.com/blog/ai-overviews-reduce-clicks-update/ (2026-02-04, accessed 2026-11-30)
14. [V14] TLDR advertise, AI engineers audience, https://advertise.tldr.tech/audiences/ai-engineers/ (undated, accessed 2026-11-30)
15. [V15] Exa, pricing page, https://exa.ai/pricing (undated, fetched 2026-11-30; summary, not verbatim)
16. [V16] Tavily, pricing page, https://www.tavily.com/pricing (undated, fetched 2026-11-30; summary, not verbatim)
17. [V17] OpenAI, API pricing (web search tool), https://developers.openai.com/api/docs/pricing (undated, fetched 2026-11-30; summary, not verbatim)
18. [B1] companies/perplexity/brand.md (internal)
19. [B3] runs/example-perplexity-search-api/07-copy.json and .md (internal)
20. [B6] runs/example-perplexity-search-api/06b-seo.json and .md (internal)
21. [B7] runs/example-perplexity-search-api/06-strategy.json and .md (internal)
22. [B9] runs/example-perplexity-search-api/raw/07-verify-r2.json (internal, round 2 archive)
