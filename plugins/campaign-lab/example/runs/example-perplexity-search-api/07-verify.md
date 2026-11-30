# 07 Verify: Perplexity Search API, "Free allowance first" (round 2, narrow)

- **Step:** 07-verify
- **Agent:** verifier
- **Run:** runs/example-perplexity-search-api
- **Written:** 2026-11-30T23:00:00+01:00
- **Status:** complete
- **Round:** 2 of 2 (narrow round, V40; scope `changed`). Round 1 kept in raw/07-verify-r1.* ; round 0 in raw/07-verify-r0.json.
- **Fetches this round:** 0 (no new research). Sources are round 0 and round 1 reads, marked as such, plus run files 02, 03, 04, 06, 07.

## Summary

- **Verdict: ready.** Claims: 47 (10 rechecked, 37 carried). Pass 38, fail 0, unknown 9 (the round's one fail, 06-F3, fixed in 06-strategy and confirmed by a coordinator check, 06-D16). Rules: 22 pass, 0 fail, 4 unknown (RV3 and platform rules).
- **Resolved from round 1:**
  - The HN reply and the 06-strategy message and offer now limit the allowance to options that have one (07v-F66, 07v-F67).
  - Native A is 97 characters, under the 100 set at checkpoint 3, with the same per-1,000 basis as hook A (FTC like-for-like passes).
  - Parallel's allowance ("Up to $80 at signup, plus $5 every month") is sourced from its page.
  - "Same response format" is cut from the copy. "Lower-latency search path" passes on the changelog.
  - The TLDR AI spot-check is fixed in 04-market (1.1M to 1.2M, body 1.2M, nav 1.1M), matching the round-0 read.
- **New fail (06-F3 and 06-strategy data.gap):** "their developer domains ran 0 Google ads in 90 days and publish docs only." 03-ads read platform.openai.com (0 ads) and aws.amazon.com (0 ads). No run file reads the Anthropic or Gemini domains, so that part has no source. Fixed after this round: 06-F3 and the gap now cite platform.openai.com only (06-D16), confirmed by a coordinator check; the verdict is ready.
- **06-F3, softened part:** 02's content scan supports "no page compares". 03 read ad counts, not ad text, so "or ad comparing" is unknown.
- **Pre-launch:** the 07-D5 hold stays. Five guide rows still lack a dated source (OpenAI price and allowance, Tavily credits per search, AWS allowance, other page-fetch prices, response fields). They are unknown, not fails.
- **RV3:** privacy URL, consent text and ad label are to_confirm, not rework.

## Fixes (one line each, for the strategist and the copywriter)

1. **06-strategy key_findings 06-F3 and data.gap (fail):** narrow "their developer domains ran 0 Google ads in 90 days and publish docs only" to OpenAI ("platform.openai.com ran 0 Google ads in 90 days, 03-F2"), or read the Anthropic and Gemini domains and cite the dated result.
2. **06-strategy 06-F3 second half (unknown):** say "found no page comparing ..." (02), unless the ad texts are read.
3. **Offer outline[2] (unknown):** source Tavily's credits per search and AWS's allowance with dates, or write "no free allowance listed" with the date.
4. **Offer outline[6] (unknown):** re-open the OpenAI guide before launch and cite the citation line.

## To create (not fails)

- Guide "What web search for agents costs after the free tier": ungated landing page, proposed URL [NEED], live by 2027-01-25.
- Comparison pages vs Tavily and vs Exa; built-in search cost page; migration page (06b-seo).

## Claim trace

Rechecked this round (rows marked R), then carried (C = unchanged from round 1 or round 0, with the last result shown).

| # | Claim | Location | Source | Result | Reason | Fix |
|---|---|---|---|---|---|---|
| R1 | Native A: Search/1K: Anthropic $10 plus tokens; Gemini $14 after 5K free/mo; Perplexity $5, Fast Search $1. (97) | A.native | S2; S3; S1; S18 | pass | Recounted 97, under the 100 set at checkpoint 3. Same basis as hook A; "plus tokens" kept; no Anthropic free tier implied; $5 beside $1 Fast. Abbreviations allowed at checkpoint 3 | |
| R2 | HN reply: "each option's allowance where it has one, and the price after it, in one table of eight options" | organic.hn | S2; S11 (P9); S18 | pass | Allowance limited to options that have one. Perplexity has no monthly allowance (P9); Anthropic lists none. The eight-row table is pre-launch (R9) | |
| R3 | 06-strategy message and offer: "the guide shows each option's free allowance where it has one, and its price per 1,000 after it, sourced and dated" | 06-strategy.data.message; data.offer | S14; S2; S11 (P9) | pass | Both fields now limit the allowance to options that have one. Coverage is R9 | |
| R4 | 06-F3: "their developer domains ran 0 Google ads in 90 days and publish docs only" | 06-strategy key_findings 06-F3; data.gap | 03-F2 (platform.openai.com; aws.amazon.com); 02 content_gaps (S4) | **fail** | Only platform.openai.com is sourced (0 ads). Anthropic and Gemini domains are not read in any run file. Docs-only is sourced to one scan row (OpenAI changelog) | Narrow to OpenAI ("platform.openai.com ran 0 Google ads in 90 days, 03-F2"), or read the Anthropic and Gemini domains and cite the dated result |
| R5 | 06-F3: "this run's content and ads research (02, 03) found no page or ad comparing built-in model search with a dedicated search API on cost per 1,000" | 06-strategy key_findings 06-F3; data.gap | 02 content_gaps (S4); 03 (counts only) | unknown | 02's gap supports "no page". 03 read ad counts, not ad text (Tavily 60, Exa 37: public data only), so "or ad" is not shown | Say "found no page comparing ..." (02) unless the ad texts are read |
| R6 | Fast Search uses a lower-latency search path (landing.outcome) | landing.outcome | S18 (changelog, round 1) | pass | "to use a lower-latency search path". "Same response format" is no longer claimed | |
| R7 | Parallel free allowance: up to $80 at signup, plus $5 every month (checked 2026-11-30) | offer.outline[2] | S6 (2026-11-22, vendor; accessed 2026-11-30) | pass | Vendor page: "Up to $80 at signup, plus $5 every month". Copy has no overstatement | |
| R8 | Built-in search answers with citations (OpenAI inline citations); a search API returns results your own model reads | offer.outline[6] | S2 (Anthropic, read round 1); OpenAI guide (round-1 read, not re-opened) | unknown | Anthropic citations confirmed. OpenAI's citations rest on the earlier read. The format clause is cut | Re-open the OpenAI guide before launch; cite the line |
| R9 | Guide covers eight options, each with its source and check date | A.body; B.body; B.headline; B.native; landing.subheadline; seo metas; organic | offer.outline (not built) | unknown | Pre-launch. Still [NEED]: OpenAI, Tavily credits per search, AWS allowance, other fetch prices, response fields. Parallel is now sourced | Hold every send and reply until all eight rows are dated (07-D5) |
| R10 | Tavily credits per search; AWS free allowance | offer.outline[2] | [NEED]; S4; S7 | unknown | Parallel is now filled. Tavily credits per search and AWS allowance are still [NEED] | Source both with dates, or write "no free allowance listed" with the date |
| C1 | Perplexity $5 per 1,000, or $1 with Fast Search, shown together | A.headline; 06 hook | S1; S18 | pass | Carried from round 1 | |
| C2 | Anthropic $10 per 1,000 searches plus tokens; no free allowance implied | A.headline; landing.problem; offer.outline[1] | S2 | pass | Carried (round 1 read today) | |
| C3 | Gemini API: 5,000 free grounded queries a month, then $14 per 1,000 | A.headline; landing.problem; offer.outline[1], [5]; organic.reddit | S3 | pass | Carried (round 0). Scope is Gemini 3 and newer; optional fix: name the scope | Optional: "Gemini 3 and newer models" |
| C4 | Perplexity Fast Search $1 per 1,000 requests | landing.outcome; offer.outline[3]; seo.guide_intro; organic.reddit | S18; S1 | pass | Carried | |
| C5 | Search API $5 per 1,000 successful requests | landing.outcome; offer.outline[3]; seo metas; seo.guide_intro; organic.reddit; organic.hn | S1 | pass | Carried (round 0) | |
| C6 | Context API $1 per 1,000 fetched URLs, failed URLs free, same key | landing.outcome; offer.outline[4]; seo.guide_intro; organic.reddit | S1 | pass | Carried (round 0) | |
| C7 | Free allowance where the option has one, then price per 1,000, for eight options | landing.subheadline; landing.offer; seo metas; seo.guide_intro | S2–S5; S1 | pass | Carried | |
| C8 | No monthly allowance; one-off sign-up credit, amount not published, some new accounts, 60-day expiry; $5 or $1 Fast; per successful request; prepaid | landing (Perplexity row); offer.outline[3]; seo.guide_intro | S18; S1; S11 (P9) | pass | Carried | |
| C9 | Sign-up credit amount not published | landing; offer.outline[3]; seo.guide_intro; organic.reddit | S18 | pass | Carried | |
| C10 | Anthropic free allowance: none listed (checked 2026-11-30) | offer.outline[1] | S2 | pass | Carried | |
| C11 | Many web search options for agents include a free monthly allowance, then bill by usage | A.body; B.body | S3–S6 | pass | Carried | |
| C12 | Guide intro prices: $5 per 1,000 requests, or $1 with Fast Search; page fetch $1 per 1,000 URLs on the same key | seo.guide_intro | S18; S1; S11 (P2) | pass | Carried | |
| C13 | Quickstart, Python SDK (pip install perplexityai), 46 cookbook examples | landing.proof | S11 (P13, P14) | pass | Carried | |
| C14 | API Console key, Stripe Projects $10 minimum, usage tiers from $50, Quickstart, Python SDK | offer.outline[7] | S11 (P16, P10) | pass | Carried | |
| C15 | OpenAI free allowance and price | offer.outline[1] | [NEED] | unknown | Carried unknown. No source; no claim made | Source with URL and access date, or leave open (07-D5) |
| C16 | Other options' page fetch prices | offer.outline[4] | [NEED] | unknown | Carried unknown | Source per option with a date |
| C17 | Parallel $1 (Fast) and $5 (Basic) per 1,000 | organic.hn; offer.outline[2] | S6 | pass | Carried | |
| C18 | Earlier chat completions API ended 2026-09-27 | seo.meta (migration) | S18; S11 (P18) | unknown | Carried unknown: no end date on the changelog; P18 not re-opened | Cite the migration line if used; else leave out |
| C19 | Strategy message and hook: Anthropic $10 plus tokens; Gemini $14 after 5,000 free a month; Perplexity $5 or $1 Fast | 06-strategy message; hook | S2; S3; S1 | pass | Carried | |
| C20 | One Hacker News commenter (2026-11-14) called $5 per 1K closer to average; another named rivals' free monthly searches | 07-copy hook_why; 06-strategy message_why | S16 | pass | Carried: two comments, no general claim | |
| C21 | 06-F6: about 837 to 1,524 euros per MQL; 1,133 at geometric-mean costs; 130 to 652 sign-ups | 06-strategy 06-F6; 06-D14 | S1; 04-F1; 04-F2 | pass | Carried (round 1 reproduction) | |
| C22 | No 'cheapest' claim, since Parallel matches $1 | 06-strategy message_why | S6 | pass | Carried | |
| C23 | Reddit reply: "Perplexity hasn't published a sign-up credit amount, so I won't promise one" | organic.reddit | S18 | pass | Carried | |
| C24 | Free monthly allowance first, then list price per 1,000; every figure linked with check date; refreshed monthly | offer.outline[0] | S14 (to_confirm) | unknown | Carried unknown: the monthly refresh has no owner | Name who refreshes, or drop "refreshed monthly" |
| C25 | Anthropic $10 per 1,000 searches plus tokens; Gemini 5,000 free a month then $14 per 1,000 | offer.outline[1]; landing.problem | S2; S3 | pass | Carried | |
| C26 | Response fields per option | offer.outline[6] | [NEED] | unknown | Carried unknown | Source per option, dated |
| C27 | Billed per successful search request | landing.outcome; offer.outline[3]; organic.hn | S1 (P24) | pass | Carried (round 0) | |
| C28 | Pay as you go, prepaid credits, no subscription | A/B body; landing.outcome; offer.outline[3]; seo.meta | S11 (P8, P16) | pass | Carried | |
| C29 | Search and page fetch on one API key | A/B body; landing.outcome; offer.outline[4] | S11 (P2); S1 | pass | Carried | |
| C30 | Get your API key opens the API Console; create key, buy credits, first call | landing.after; CTA buttons | S11 (P16; CTA "Start building") | pass | Carried | |
| C31 | Tavily 1,000 free credits a month, $0.008 per credit | offer.outline[2]; organic.reddit | S4 | pass | Carried (round 0) | |
| C32 | Exa $10 free credit a month; Lite $4 per 1,000 | offer.outline[2]; organic.reddit | S5 | pass | Carried (round 0) | |
| C33 | AWS AgentCore Web Search $7 per 1,000 queries, GA 2026-11-10 | offer.outline[2] | S7 | pass | Carried (round 0; AWS page not opened) | Optional: cite AWS's page |
| C34 | At 100,000 searches: Gemini $1,330; Perplexity $500 standard, $100 Fast Search | offer.outline[5] | S3; S1; S18 | pass | Carried: arithmetic checked | |
| C35 | Free search tiers run out (B headline and native) | B.headline; B.native | S3; S4; S5 | pass | Carried | |
| C36 | Free monthly search allowances run out once an agent is in real use | 06-strategy message | S3; S4; S5 | pass | Carried | |
| C37 | "Start building" pattern (cta_why) | 07-copy cta_why | S11 (CTA patterns) | pass | Carried | |

Count check: 47 rows. Rechecked 10 (R1–R10): 5 pass, 1 fail, 4 unknown. Carried 37 (C1–C37): 32 pass, 5 unknown. Total: 37 pass, 1 fail, 9 unknown; after the coordinator check of 06-F3: 38 pass, 0 fail, 9 unknown.

Removed from the copy this round: "Fast Search keeps the same response format" (round-1 row 7). It is no longer claimed, so it is not counted.

## Brand fit

- **Tone, address, vocabulary:** unchanged and pass: informal "you", short declarative sentences, no hype, no exclamation marks, no customer quotes.
- **Note, not a fail:** the strategy's CTA is "Get your API key"; the brand's console example is "Start building". The copy's cta_why ties it to the self-serve pattern.

## Rules check

| Rule | Result | Note |
|---|---|---|
| One CTA per asset | pass | Ads and landing end on "Get your API key" |
| A and B differ only in the test variable | pass | Hook and native text only |
| Character counts (recount) | pass | Hook A 124, hook B 113, native A 97, native B 97, guide meta 155, built-in meta 151 |
| Headline limit (140) | pass | Hook A 124, hook B 113 |
| Native unit under the 100 set at checkpoint 3 | pass | Native A 97, native B 97 |
| Network's own native and newsletter spec | unknown | Not in any run file; confirm before launch (to_confirm) |
| Consent line on the form | pass | No form on the guide |
| Privacy policy URL (RV3) | unknown | [NEED], to_confirm, not blocking |
| Ad label (RV3) | unknown | [NEED], to_confirm, not blocking |
| FTC like-for-like: hook A and native A | pass | Same basis; Anthropic "plus tokens"; Perplexity $5 beside $1 |
| Free-tier claims across all copy and front-page fields | pass | HN reply and strategy message and offer fixed |
| No 'cheapest' claim | pass | Keyword only |
| Superlatives need proof | pass | None in copy |
| CAN-SPAM (sponsor copy) | unknown | Sponsor and publisher side; ad label [NEED] |
| US state privacy laws | pass | No personal data collected |
| Affiliation disclosure (organic replies) | pass | Both replies disclose; nothing posted |
| Platform rules (Reddit, Hacker News) | unknown | Not read (RV1); manual check before posting |
| Brand fit | pass | As above |
| Earlier API not sold as current (P18) | pass | "Sonar" only in keywords and the migration meta |
| Dated benchmarks not used | pass | None |
| Copy language US English | pass | Matches inputs §5 |
| Content offer: gating and status | pass | Ungated; no form; to create |
| "Same response format" removed | pass | Cut from landing.outcome, offer.outline[6] and the HN reply |

## Research spot-check

| File | Claim | Source | Result | Note |
|---|---|---|---|---|
| 04-market | TLDR AI 1.1M to 1.2M subscribers (page body 1.2M, nav 1.1M), 47% open; price unpublished | S9 | pass | Fixed in 04-market. Matches the round-0 read; not re-fetched (fetch cap). Round-1 fail (1.15M) resolved |
| 04-market | Reddit Ads learning budget $50–$150 a day for 7 days; 50+ conversions a week (04-F3) | S8 | pass | Carried from round 0 |
| 04-market | EUR/USD 1.0894, ECB reference rate, 2026-11-30 (04-F1) | S10 | pass | Carried from round 0 |

## Gaps

- No fetches this round. Results rely on round-0 and round-1 reads, marked as such.
- Carry count: 37 = 26 unchanged round-1 rows (21 pass, 5 unknown) + 11 round-0 passes. The five unchanged unknowns are carried with their last result, as the brief says to carry everything else.
- 06-F3 is a strategy finding, not a copy claim. It was in scope because the brief asked for it to be softened and checked; its Google-ads line is the new fail.
- Pre-launch unknowns (the 07-D5 hold) stay until every guide row has a dated source.
- RV3 items are to_confirm and do not make the verdict rework on their own. The round's rework was for the 06-F3 fail only, since fixed (06-D16).
- Verifier changed no run file except its own three outputs.

## Sources

Read in round 2 (local run files, no fetches): 07-copy.json, 06-strategy.json, 04-market.json, 02-content.json, 03-ads.json, 01-competitors.json (search only), 07-verify (round 1).

Carried from round 1 (read 2026-11-30):

1. S18 Perplexity docs, Changelog, https://docs.perplexity.ai/docs/resources/changelog.md
2. S6 Parallel, Perplexity Search API vs Parallel Search API, https://parallel.ai/articles/perplexity-search-api-vs-parallel-search-api (2026-11-22, vendor)
3. S2 Anthropic docs, Web search tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool

Carried from round 0 (read 2026-11-30):

4. S1 Perplexity docs, Pricing, https://docs.perplexity.ai/docs/getting-started/pricing.md
5. S3 Google AI Studio docs, Grounding with Google Search, https://aistudio.google.com/docs/google-search
6. S4 Tavily pricing, https://www.tavily.com/pricing
7. S5 Exa pricing, https://exa.ai/pricing
8. S7 Let's Data Science, AgentCore Web Search GA, https://letsdatascience.com/news/amazon-bedrock-agentcore-web-search-api-reaches-general-avai-c9deadc2 (2026-11-10)
9. S8 Stackmatix, Reddit Ads minimum spend, https://www.stackmatix.com/blog/reddit-ads-minimum-spend (2026-03-09)
10. S9 TLDR advertise, AI engineers audience, https://advertise.tldr.tech/audiences/ai-engineers/
11. S10 ECB euro reference rate, US dollar, https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html (2026-11-30)
12. S16 Hacker News comments via Algolia, query tavily, https://hn.algolia.com/api/v1/search?query=tavily&tags=comment&hitsPerPage=15 (2026-11-14)

Internal:

13. S11 companies/perplexity/brand.md (P2, P7–P10, P13, P14, P16, P18, P23–P25; CTA patterns)
14. S13 This run, 07-copy.json (round 3)
15. S14 This run, 06-strategy.json
16. 02-content.json (content_gaps, S4 scan); 03-ads.json (03-F1 to 03-F6, counts only); 04-market.json (channels[0])
