# 07 Verify: Perplexity Search API, US, mixed, Lead gen (round 2 of 2)

- Step: 07-verify · Agent: verifier · Run: runs/example-perplexity-search-api · Written: 2026-11-30T21:00+01:00 · Status: complete
- Company: perplexity · Product: search-api (Perplexity Search API on the Perplexity API Platform) · Mode: mixed · Goal: Lead gen
- Round 1 files are archived in raw/07-verify-r1.*. Finding IDs that still apply are kept.

## Summary

- **Verdict: ready for checkpoint.** Claims: 40 pass, 0 fail, 19 unknown (59 rows). The 32 copy data.claims: 26 pass, 0 fail, 6 unknown. The copy file is unchanged since round 1, so its results carry over.
- **Round 1 claim fails are fixed.** 06-strategy message_why, data.gap, 06-F1 and 06-D2 now name Anthropic and Gemini only and say "successful requests". Their price parts pass; the "0 Google ads" parts stay unknown because 03-ads was not re-read.
- **Spot checks.** 04-market newsletter rows match Toolradar: lead-gen placement $25 to $150 per lead; primary ad $80 to $400 per MQL, labelled as per MQL, sign-up cost could not be read (pass). 06b-F7 matches Ahrefs: 58% at position one, 38.8% at position four (pass). The 06-strategy hook equals copy A word for word (pass).
- **Open research fails (not copy; not counted in the verdict).** (a) 04-F19 still says "38-58% on top results" and cites Ahrefs; Ahrefs gives no 38% for top results. (b) 06-D12 divides EUR 8,000 by USD per-lead costs, giving 53-320 TLDR AI sign-ups (63-373 total) with no conversion. (c) The 06b-seo summary says metas are 126-146 characters; they run 126-152.
- **Metas recounted by hand:** 147, 141, 138, 152, 126 characters (limit 155). All five say "successful requests".
- **Fetches:** 2 this round (Toolradar, Ahrefs), budget 4. Unknowns carried as they were: competitor prices, guide URL, RV3 [NEED]s, Reddit and TLDR AI specs, 03-ads counts, 02-F2 date.

## Claim trace table

Result: pass, fail or unknown. "Carried" means the round 1 result stands because the cited source did not change.

| # | Claim | Location | Source | Result | Reason | Fix |
|---|---|---|---|---|---|---|
| 1 | $5 per 1,000 successful requests | A.headline (TLDR title, Reddit headline, X post) | P7; V1 | pass | Pricing page: $5.00 per 1K successful requests (carried) | none |
| 2 | pay as you go, with no subscription | A.body, B.body | P8; V6 | pass | Quickstart (carried) | none |
| 3 | One API key covers search, page fetch and agents | A.body, B.body | P2; B1 | pass | P2 covers one key; the rest from P1 to P3 (carried) | none |
| 4 | Compare the Perplexity Search API with Tavily, Exa and OpenAI web search | B.headline | offer.outline[2] | unknown | Competitor rows all [NEED] | Keep B off launch until rows are sourced; no copy change |
| 5 | The guide lists each price with its source and the date it was checked | A.tldr_body, B.tldr_body | offer.outline[1] | unknown | Promise about an unbuilt guide | Re-check when built |
| 6 | Anthropic web search $10 per 1,000 searches plus tokens (checked 2026-11-30) | landing.problem | S9; V2 | pass | Anthropic docs: $10 per 1,000 searches, plus standard token costs (carried) | none |
| 7 | Gemini 3 and newer models: $14 per 1,000 search requests after 5,000 free per month (checked 2026-11-30) | landing.problem | S10; V3 | pass | Gemini page: $14 per 1,000 search requests; no token clause (carried) | none |
| 8 | Fast Search $1.00 per 1,000 | landing.outcome | P7; V1 | pass | Pricing page (carried) | none |
| 9 | prepaid credits | landing.outcome | P16; V6 | pass | P16 (carried) | none |
| 10 | seven APIs that share one API key and one host | landing.outcome | P2 | pass | Brand P2 (carried) | none |
| 11 | Python SDK, pip install perplexityai | landing.proof | P14 | pass | Brand P14 (carried) | none |
| 12 | 46 cookbook examples | landing.proof | P13; V7 | pass | Cookbook index (carried) | none |
| 13 | Get your API key opens the API Console | landing.after | B1 (Offers); V6 | pass | Brand Offers row (carried) | none |
| 14 | a search API or a model vendor's built-in search tool | offer.outline[0] | B4 | pass | Matches research segments (carried) | none |
| 15 | list prices from each vendor's own pricing page with link and date | offer.outline[1] | 06-D10 | unknown | Method promise; no competitor page read | Source each row with access date before launch |
| 16 | Perplexity Search API $5 per 1,000 successful requests, Fast Search $1.00 per 1,000 | offer.outline[2] | P7; V1 | pass | Pricing page (carried) | none |
| 17 | Tavily, Exa and OpenAI web search list prices | offer.outline[2] | [NEED] | unknown | Placeholder | Fill from vendor pages with URL and date (to_confirm) |
| 18 | Anthropic $10 per 1,000 searches, plus tokens; Gemini 3 and newer models: $14 per 1,000 search requests after 5,000 free per month | offer.outline[3] | S9, S10; V2, V3 | pass | Both match (carried) | none |
| 19 | pay as you go with prepaid credits and no subscription | offer.outline[4] | P8, P16; V6 | pass | Quickstart; P16 (carried) | none |
| 20 | competitor billing models | offer.outline[4] | [NEED] | unknown | Placeholder | Fill from vendor docs, dated (to_confirm) |
| 21 | seven APIs that share one API key and one host | offer.outline[5] | P2 | pass | As row 10 | none |
| 22 | Time Machine adds a date cutoff to the Search API, up to 365 days back | offer.outline[5] | P11; V4 | pass | Time Machine post, 2026-11-25 (carried) | none |
| 23 | Quickstart, pip install perplexityai, 46 cookbook examples | offer.outline[6] | P13, P14; V6, V7 | pass | Quickstart and cookbook exist (carried) | none |
| 24 | create the key in the API Console, buy credits, first call from the Quickstart | offer.outline[8] | P16; V6 | pass | Steps exist (carried) | none |
| 25 | Tavily: 'Connect your AI agents to the web' | seo.vs-tavily.intro | S11; V8 | pass | Tavily homepage (carried) | none |
| 26 | Exa: 'The world's data for AI agents' | seo.vs-exa.intro | S12; V9 | pass | Exa homepage; the intro paraphrase is supported | Make claim text match the intro (not a fail) |
| 27 | OpenAI's web search tool answers with inline citations inside its own API | seo.vs-openai-web-search.intro | S13; V10 | pass | OpenAI guide (carried) | none |
| 28 | support for the earlier chat completions API ended on 27 Sep 2026; docs move those requests to the Agent API | seo.migration.intro | P18; V5 | pass | Docs wording (carried) | none |
| 29 | the Search API fits when your own model or agent reads the search results | seo.migration.intro | B1 (inferred); [NEED] | unknown | Response shape not confirmed | Confirm on Search API docs |
| 30 | We plan to refresh the prices monthly (a plan, owner to confirm under inputs §8) | organic.hn_comment | 06-strategy organic plan | pass | Written as a plan (carried) | none |
| 31 | built-in search lists at $10 per 1,000 searches plus tokens on Anthropic's API, and $14 per 1,000 search requests for Gemini 3 and newer models after 5,000 free per month (checked 2026-11-30) | organic.reddit_reply | S9, S10; V2, V3 | pass | Both match (carried) | none |
| 32 | the Perplexity Search API is $5 per 1,000 successful requests, on prepaid credits with no subscription | organic.reddit_reply | P7, P8, P16; V1, V6 | pass | Matches sources (carried) | none |
| 33 | $5 per 1,000 successful requests, pay as you go | seo-metas (guide and three vs pages) | P7, P8; V1; B6 | pass | Four metas say "successful requests"; 147, 141, 138, 152 characters | none |
| 34 | The Perplexity Search API is $5 per 1,000 successful requests, pay as you go | seo-h1-intros | P7, P8; V1 | pass | Matches pricing page | none |
| 35 | If your app used the generated answers, start with the Agent API. | seo.migration.intro | P18; V5 | pass | Docs overview (carried) | none |
| 36 | Each price has its source and the date we checked it | landing.subheadline | offer.outline[1] | unknown | Promise about unbuilt guide | As row 5 |
| 37 | every price linked to the vendor's own page with the date we checked it | landing.offer | offer.outline[1] | unknown | Promise about unbuilt guide | As row 5 |
| 38 | with sourced prices | organic.hn_title | offer.outline[1] | unknown | Depends on [NEED] rows | Post only after every row is sourced |
| 39 | Every price in the table links to the vendor's own pricing page with the date we checked it | organic.hn_comment | offer.outline[1] | unknown | Table not built | As row 5 |
| 40 | with a source and check date for each price | organic.x_post | offer.outline[1] | unknown | As row 5 | As row 5 |
| 41 | each price linked to its source | organic.reddit_reply | offer.outline[1] | unknown | Table not built | As row 5 |
| 42 | I work on the Perplexity API team | organic.reddit_reply, organic.hn_comment, organic.x_post | inputs §8 | unknown | Poster not named | Confirm poster and role before any post |
| 43 | The Perplexity Search API is $5 per 1,000 successful requests, pay as you go with no subscription, on one API key for search, page fetch and agents | 06-strategy data.message | P7, P8, P2 | pass | Price basis, no subscription, one key match | none |
| 44 | Anthropic lists $10 per 1,000 searches plus tokens, Gemini 3 and newer $14 per 1,000 search requests after 5,000 free per month | 06-strategy data.message | S9, S10; V2, V3 | pass | Both match | none |
| 45 | the guide shows it next to Tavily, Exa and OpenAI web search | 06-strategy data.message | offer (to create) | unknown | Guide not built; rows [NEED] | Check when the guide exists |
| 46 | Pricing and pay-as-you-go are one of the clearest current, quotable product claims | 06-strategy data.message_why | B1 (proof strength) | pass | Within the brand file's current set | none |
| 47 | the price sits at a third to a half of Anthropic's and Gemini's listed built-in search prices | 06-strategy data.message_why | P7; S9, S10 | pass | Round 1 fail fixed: 50% of $10 and 36% of $14; both named | none |
| 48 | the comparison guide answers the 'vs Perplexity' pages competitors already publish | 06-strategy data.message_why | 02-F2 | unknown | 02-F2 date not checked; "answers" promises an unbuilt guide | Say "is planned to answer" until the guide exists |
| 49 | Give your agent web search at $5 per 1,000 successful requests. | 06-strategy data.hook | P7 | pass | Equals copy A | none |
| 50 | Anthropic's and Gemini's built-in search costs (Anthropic $10 per 1,000 searches plus tokens; Gemini 3 and newer $14 per 1,000 search requests after 5,000 free per month) | 06-strategy data.gap | S9, S10; V2, V3 | pass | Round 1 fail fixed | none |
| 51 | none of them advertises it or publishes comparisons; 0 Google ads in 90 days | 06-strategy data.gap; 06-F1 | 03-ads (not re-read) | unknown | Ad counts not re-read | Keep as inferred, or cut until 03-ads is rechecked |
| 52 | Perplexity has no comparison or migration page while three competitors publish pages naming its API; Perplexity's ads do not sell the API | 06-strategy data.gap | 02-F2; 03-ads | unknown | Only Parallel's naming read; date not checked; ads part rests on 03-ads | Check 02-F2 pages and dates and 03-ads before use |
| 53 | Anthropic's and Gemini's built-in web search lists at (Anthropic $10 per 1,000 searches plus tokens; Gemini 3 and newer $14 per 1,000 search requests after 5,000 free per month) | 06-F1 (key_findings) | S9, S10; V2, V3 | pass | Round 1 fail fixed | none |
| 54 | their developer domains ran 0 Google ads in 90 days and publish docs only | 06-F1; 06-D2 | 03-ads; 02-F5 | unknown | Ad counts not re-read | As row 51 |
| 55 | Anthropic and Gemini list (Anthropic $10 per 1,000 searches plus tokens; Gemini 3 and newer $14 per 1,000 search requests after 5,000 free per month) against $5 per 1,000 successful requests (P7) | 06-D2 (decisions) | P7; S9, S10 | pass | Round 1 fail fixed | none |
| 56 | show 0 Google ads on developer domains and publish only docs on search | 06-D2 | 03-ads; 02-F5 | unknown | Ad counts not re-read | As row 51 |
| 57 | AI answers cut clicks by 58% at position one and 38.8% at position four (Ahrefs) | 06-strategy.md Risks | V13; S10 | pass | Ahrefs, 2026-02-04: 58% and -38.8% by position. The 04-F19 reference it cites is wrong (spot check) | Fix 04-F19, not this line |
| 58 | Price is one of the clearest current, quotable product claims (P7) | 07-copy data.hook_why | B1; P7 | pass | Within the brand file's set | none |
| 59 | developers search for the cheapest web search API | 07-copy data.hook_why | 04-market (autocomplete, proxy) | pass | Buyer query from autocomplete; label stays proxy | none |

Counts: pass 40, fail 0, unknown 19.

## Brand fit

- **Address and tone:** informal "you", imperatives, short declarative sentences, no exclamation marks. Matches the brand file's developer-to-developer voice. Pass.
- **Vocabulary:** Perplexity Search API, API Console, Quickstart, Fast Search, pay as you go, successful requests, prepaid credits, one API key. All follow the brand file (P2, P7, P8, P16). Pass.
- **Proof:** no customer quotes, no superlatives, no benchmark claims in copy (the brand file's avoid list). Pass.
- **Internal wording:** the front-page fields use "one of the clearest" and "the clearest"; they are not published copy and stay within the brand file's current, quotable set.

## Rules check

| Rule | Result | Note |
|---|---|---|
| one CTA per asset | pass | Reddit: one CTA, the Sign Up button. TLDR AI, X and the guide: Get your API key |
| CTA matched to goal | pass | The lead event is the API sign-up |
| A and B differ only in the test variable | pass | Only the hook differs; data.hook equals copy A; ab_test.b matches copy B |
| character limits | pass | X post 199 / 209 (280); X card 58 (70); titles 49 to 58 (60); metas 147, 141, 138, 152, 126 (155); HN title 79 (80 assumed); TLDR body 205 (spec unknown) |
| Reddit headline limit | unknown | 179 and 189 against an assumed 300; to_confirm |
| TLDR AI ad spec | unknown | to_confirm |
| consent line on the form | pass | No form on the guide; gated alternative: Work email, consent [NEED] (RV3) |
| privacy URL, consent text, ad label | unknown | [NEED] under RV3 (inputs §5), to confirm, not blocking; not a fail |
| advertising law: fair, verifiable comparisons (FTC Act) | unknown | No ad carries a competitor price; variant B depends on the guide's sourced rows; "model vendors" wording fixed |
| price claims carry dates | pass | Copy prices carry "checked 2026-11-30"; front-page strategy fields are not published |
| no superlatives without proof | pass | None in public copy |
| retired name only in the migration page's title, meta, H1 and keywords, plus one note | pass | Copy and 06b: Sonar only there and in one note |
| brand fit | pass | See Brand fit |
| organic affiliation stated first | pass | Reddit, HN comment and X post state it in the first sentence; poster unconfirmed |
| offer: gated form fields as few as the goal needs | pass | Ungated: none; gated alternative: Work email only |
| offer status and location | pass | To create; lives_at [NEED: final URL] |
| AI tells and dashes in short copy | pass | No em dashes in the copy file |

Counts: 13 pass, 4 unknown, 0 fail.

## Research spot-check

| File | Claim | Source | Result | Note |
|---|---|---|---|---|
| 04-market | Newsletter lead-gen placement $25-$150 per lead; primary ad $80-$400 per MQL; sign-up cost could not be read | V12 | pass | Toolradar: "$25-$150 per lead (pay-per-outcome)" and "$80-$400 per MQL". The source's lead is a demo, trial or content sign-up: label the lead-gen row as a proxy for an API sign-up |
| 04-market | 04-F19: AI answers cut clicks on top results by 38-58% (cited to Ahrefs S6); summary and ai_answer_click_loss say the same | V13 | **fail** | Ahrefs: 58% at position one; -38.8% at position four; no 38% for top results. Fix: "AI answers cut clicks by 58% at position one and 38.8% at position four (Ahrefs, 2026-02-04)". The 38% in S7 is another study and must be cited as such |
| 06b-seo | 06b-F7: AI answers cut clicks by 58% at position one and 38.8% at position four | V13 | pass | Both match the Ahrefs page |
| 06-strategy | 06-D12 and signups_estimate: TLDR AI 53-320 sign-ups (EUR 8,000 divided by $25-$150), total 63-373 | V12; B7 | **fail** | EUR budget divided by USD costs, no conversion. Fix: convert at a dated EUR/USD rate or state the budget in USD, then restate 53-320, 63-373 and 2-30 MQLs. Reddit and X counts have the same basis issue |
| 06b-seo | Summary: meta descriptions (126-146 characters) | B6 | **fail** | Metas run 126 to 152 (OpenAI 152, limit 155). Fix: "126-152 characters". Minor |
| 02-content | Parallel page naming Perplexity's API, dated 2026-11-20 (02-F2) | V11 | unknown | Naming on the 06-strategy source (last updated 2026-11-22); the 02 page and its date not checked |
| 01-competitors | Google $14 per 1,000 after 5,000 free per month (01-F5) | V3 | pass | Carried; scope is Gemini 3 and newer, now stated in the copy |
| 04-market | TLDR AI reaches AI engineers (audience) | V14 | pass | Carried: "AI & ML Engineers". Subscriber figure not checked: the page reads 1.2M and 1.1M; 04-market and 06-strategy use 1.15M and 47% open. Use the page figure or drop it |

Counts: 4 pass, 3 fail, 1 unknown. The fails are research, not copy. They go to the market researcher (04-F19 and the TLDR subscriber figure), the strategist (06-D12 and the stop-rule line in the Gaps) and the SEO specialist (06b summary). Under the verdict rule they do not make the verdict rework.

## Gaps

- **Scope of round 2.** The copy file (07-copy.json, written 19:10) predates round 1 (20:30) and is unchanged. 06-strategy, 04-market and 06b-seo changed after round 1 and were re-traced.
- **Not re-read this round:** Anthropic and Gemini pricing pages, Perplexity pages, Tavily, Exa and OpenAI pages, 03-ads counts, the 02-F2 page date, the TLDR AI subscriber figure. Round 1 results stand for these.
- **Outside round 2 scope, found on the way.** The 06-strategy stop rule gives "implied max cost per sign-up = ceiling × lead-to-MQL rate: €33-€107". That uses 5% and 8%; the assumption is 3% to 8%, which gives €20 at the low end. Owner to check (07v-F16).
- **Brief reference.** The round 2 brief names "06-F8"; 06-strategy.json has no such ID. The same Ahrefs line is in the Risks section of 06-strategy.md and is checked there (row 57).
- **Click-loss range.** 0.388 to 0.58 in 06b-seo data.position_targets and 04-market key_numbers has no position label. No copy claim uses it; the per-position wording is the fix.
- **Lead definition.** Toolradar's lead is a demo, trial or content sign-up, not an API sign-up. The newsletter lead-gen cost is a proxy; label it as one.
- **Verdict.** Ready on claims and rules. The three research fails above are open before checkpoint 4 (budget). They do not touch the copy.
- **To confirm (not fails):** privacy policy URL, consent text, ad label (RV3); TLDR AI ad spec; Reddit headline limit and button list; guide final URL; competitor list prices with access dates (Tavily, Exa, OpenAI web search); their billing models and first-call steps; the Search API response shape; who posts (inputs §8); FX basis for the sign-up estimates.
- **To create:** comparison guide "Perplexity Search API vs Tavily, Exa and OpenAI web search" (landing page, live by 2027-01-25) and the comparison pages and migration guide. Legal once the rows are sourced; fits the organic defaults.
- **Fetch budget:** 2 of 4 used this round (Toolradar, Ahrefs). Round 2 of 2; no further verifier round is allowed.

## Sources

1. [V1] Perplexity docs, Pricing, https://docs.perplexity.ai/docs/getting-started/pricing.md (undated, accessed 2026-11-30)
2. [V2] Anthropic, Web search tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool (undated, accessed 2026-11-30)
3. [V3] Google AI Studio, Grounding with Google Search, https://aistudio.google.com/docs/google-search (undated, accessed 2026-11-30)
4. [V4] Perplexity blog, Time Machine, https://www.perplexity.ai/hub/blog/freeze-the-web-with-perplexity-time-machine (2026-11-25, accessed 2026-11-30)
5. [V5] Perplexity docs, Migrate from Sonar overview, https://docs.perplexity.ai/docs/agent-api/migrate-from-sonar/overview.md (undated, accessed 2026-11-30)
6. [V6] Perplexity docs, Quickstart, https://docs.perplexity.ai/docs/getting-started/quickstart (undated, accessed 2026-11-30)
7. [V7] Perplexity docs, Cookbook index, https://docs.perplexity.ai/docs/cookbook/index.md (undated, accessed 2026-11-30)
8. [V8] Tavily homepage, https://www.tavily.com (undated, accessed 2026-11-30)
9. [V9] Exa homepage, https://exa.ai (undated, accessed 2026-11-30)
10. [V10] OpenAI, Web search guide, https://developers.openai.com/api/docs/guides/tools-web-search (undated, accessed 2026-11-30)
11. [V11] Parallel, Parallel vs. Perplexity, https://parallel.ai/articles/perplexity-search-api-vs-parallel-search-api (2026-11-22, accessed 2026-11-30)
12. [V12] Toolradar, Cost Per Lead Benchmarks for B2B SaaS, https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas (2026-04-23, re-read 2026-11-30)
13. [V13] Ahrefs, AI Overviews Reduce Clicks by 58%, https://ahrefs.com/blog/ai-overviews-reduce-clicks-update/ (2026-02-04, re-read 2026-11-30)
14. [V14] TLDR advertise, AI engineers audience, https://advertise.tldr.tech/audiences/ai-engineers/ (undated, accessed 2026-11-30)
15. [B1] companies/perplexity/brand.md (internal)
16. [B2] companies/perplexity/inputs.md §5 and §8 (internal)
17. [B3] runs/example-perplexity-search-api/07-copy.json (internal)
18. [B4] earlier internal runs 01 to 05 (internal)
19. [B5] raw/07-verify-r0.json (internal)
20. [B6] runs/example-perplexity-search-api/06b-seo.json and .md (internal, changed after round 1)
21. [B7] runs/example-perplexity-search-api/06-strategy.json and .md (internal, changed after round 1)
22. [B8] runs/example-perplexity-search-api/04-market.json and .md (internal, changed after round 1)
23. [B9] raw/07-verify-r1.json (internal, round 1 archive)
