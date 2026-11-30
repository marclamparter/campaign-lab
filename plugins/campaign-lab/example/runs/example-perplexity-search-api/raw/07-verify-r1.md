# 07 Verify: Perplexity Search API, US, mixed, Lead gen (round 1)

- Step: 07-verify · Agent: verifier · Run: runs/example-perplexity-search-api · Written: 2026-11-30T20:30+01:00 · Status: complete · Round 1 of 2 (re-check after rework)
- Company: perplexity · Product: search-api · Mode: mixed · Goal: Lead gen
- Scope: every claim in 07-copy data.claims (32), 23 more factual statements in the copy and the front-page fields of 06-strategy (data.message, data.message_why, data.hook, data.gap, ab_test, 06-F1, 06-D2), 07-copy data.hook_why, the rules, and 5 research spot checks.
- Fetches: 6 of 8 (pricing page, Gemini page, toolradar, Parallel, Ahrefs, TLDR AI audience). Turns: within the 15 limit.
- Finding IDs: round 0 IDs kept where they still apply (07v-F1 to F6, 07v-D1 to D3); new ones take 07v-F7 onward.

## Summary

- **Verdict: rework.** The copy itself has **0 fails**: its 32 `data.claims` score 26 pass, 0 fail, 6 unknown. The 4 fails are strategy text the front page shows, which the strategist must fix: 06-strategy `message_why`, `data.gap`, `06-F1` and `06-D2` call two vendors "model vendors" (only Anthropic and Gemini have a sourced price), and 06-D2 drops "successful requests".
- **Round 0 fails, status now:**
  - Gemini price: **fixed** and passes. The copy says "Gemini 3 and newer models: $14 per 1,000 search requests after 5,000 free per month" with no token clause; the cited page does not state tokens.
  - "Successful requests": **fixed** in every copy price line and in `data.message` and `data.hook`. Still open in 06-D2 (see above) and in the superseded 06b-seo metas.
  - "Only" superlative: **fixed**. "One of the clearest" in `hook_why` and `message_why` sits inside the brand file's current, quotable set (pass).
  - HN "We plan to refresh the prices monthly": **fixed**, now "We plan to refresh" (a plan).
  - Subheadline count: **fixed**; the subheadline names the four options and says Anthropic and Gemini are for reference.
  - Reddit single CTA (07-D7): **fixed**; the "Sign Up" button is the only CTA in the asset. Button list still unconfirmed.
- **Counts (all 55 claims traced):** pass 35, fail 4, unknown 16. Copy `data.claims` alone: pass 26, fail 0, unknown 6.
- **Research spot checks (5):** 1 pass (Gemini in 01-F5, scope to be added), 1 pass (TLDR AI audience), 2 fail (04-market per-MQL figure used as per sign-up; 06b-F7 "38-58% on top results"), 1 unknown (02-F2 date, its page not opened).
- **Character limits:** all known limits pass. The OpenAI meta is 152 characters, not the 154 the copy states (both within 155).
- **Gated vs ungated, for checkpoint 3:** the ungated guide passes (no form, no consent line needed). If gated, it asks one field (Work email); consent text and privacy URL stay [NEED] (to_confirm, not a fail).

## What changed since round 0

| Round 0 item | Round 1 result | Note |
|---|---|---|
| Gemini "$14 ... plus tokens" (landing.problem, offer.outline[3], Reddit reply, 06 message) | pass | Matches the page (Gemini 3 and newer; 5,000 free shared; no token clause). |
| "$5 per 1,000 requests" basis (06 message, hook) | pass in copy and `message`/`hook`; **still open** in 06-D2 | See 07v-F7. |
| hook_why "only current, quotable" | pass | Now "one of the clearest" (inside the brand set). |
| HN "we refresh the prices monthly" | pass | Now "We plan to refresh the prices monthly." |
| Subheadline "four ways" (gap) | pass | Names the four compared options. |
| Reddit double CTA (unknown) | pass | One CTA (07-D7). |
| Meta vs OpenAI (gap 152 vs 154) | pass | Recount: 152. |
| 06-strategy `ab_test.b` (old colon title) | pass | Now matches copy B (differs only in hook). |
| 06-strategy message_why, data.gap, data.hook | message and hook pass; message_why and data.gap **fail** | "model vendors" generalisation. |

## Claim trace table

Results: pass, fail, unknown. Fixes change only what breaks a fact, law or brand rule.

| # | Claim | Location | Source | Result | Reason | Fix |
|---|---|---|---|---|---|---|
| 1 | $5 per 1,000 successful requests | A.headline (TLDR title, Reddit headline, X post) | P7; V1 | pass | Pricing page: $5.00 per 1K, charged per successful request. | none |
| 2 | pay as you go, with no subscription | A.body, B.body | P8; V6 | pass | Quickstart (round 0 read). | none |
| 3 | One API key covers search, page fetch and agents | A.body, B.body | P2; B1 | pass | P2; page fetch from P1 to P3. | none |
| 4 | Compare the Perplexity Search API with Tavily, Exa and OpenAI web search | B.headline | offer.outline[2] | unknown | Checkable once competitor rows are sourced ([NEED]). | Keep B off launch until sourced (07-D3). |
| 5 | The guide lists each price with its source and the date it was checked | A.tldr_body, B.tldr_body | offer.outline[1] | unknown | Promise about an unbuilt guide. | Re-check when built. |
| 6 | Anthropic web search $10 per 1,000 searches plus tokens (checked 2026-11-30) | landing.problem | S9; V2 | pass | Round 0 read: "$10 USD per 1,000 searches, plus standard token costs". | none |
| 7 | Gemini 3 and newer models: $14 per 1,000 search requests after 5,000 free per month (checked 2026-11-30) | landing.problem | S10; V3 | pass | Re-read: "$14 per 1,000 search requests", Gemini 3 and newer, 5,000 free shared; no tokens stated. | none |
| 8 | Fast Search $1.00 per 1,000 | landing.outcome | P7; V1 | pass | Pricing page: $1.00 per 1K requests. | none |
| 9 | prepaid credits | landing.outcome | P16; V6 | pass | P16 (Stripe Projects doc). | none |
| 10 | seven APIs that share one API key and one host | landing.outcome | P2 | pass | Brand P2. | none |
| 11 | Python SDK, pip install perplexityai | landing.proof | P14 | pass | Brand P14; repo not re-read. | none |
| 12 | 46 cookbook examples | landing.proof | P13; V7 | pass | Cookbook index (round 0 count). | none |
| 13 | Get your API key opens the API Console | landing.after | B1 (Offers); V6 | pass | Brand Offers row. | none |
| 14 | a search API or a model vendor's built-in search tool | offer.outline[0] | 01-competitors | pass | Descriptive; matches segments. | none |
| 15 | list prices from each vendor's own pricing page with link and date | offer.outline[1] | 06-D10 | unknown | Method promise; no competitor page read. | Source each row from the vendor page with access date before launch. |
| 16 | Perplexity Search API $5 per 1,000 successful requests, Fast Search $1.00 per 1,000 | offer.outline[2] | P7; V1 | pass | Pricing page re-read. | none |
| 17 | Tavily, Exa and OpenAI web search list prices | offer.outline[2] | [NEED] | unknown | Placeholder. | Fill from vendor pages with URL and date (to_confirm). |
| 18 | Anthropic $10 per 1,000 searches, plus tokens; Gemini 3 and newer models: $14 per 1,000 search requests after 5,000 free per month | offer.outline[3] | S9, S10; V2, V3 | pass | Both match the pages. | none |
| 19 | pay as you go with prepaid credits and no subscription | offer.outline[4] | P8, P16; V6 | pass | As 2 and 9. | none |
| 20 | competitor billing models | offer.outline[4] | [NEED] | unknown | Placeholder. | Fill from vendor docs, dated (to_confirm). |
| 21 | seven APIs that share one API key and one host | offer.outline[5] | P2 | pass | As 10. | none |
| 22 | Time Machine adds a date cutoff to the Search API, up to 365 days back | offer.outline[5] | P11; V4 | pass | Time Machine post (round 0 read). | none |
| 23 | Quickstart, pip install perplexityai, 46 cookbook examples | offer.outline[6] | P13, P14; V6, V7 | pass | Exists (round 0). | none |
| 24 | create the key in the API Console, buy credits, first call from the Quickstart | offer.outline[8] | P16; V6 | pass | Quickstart steps (round 0). | none |
| 25 | Tavily: 'Connect your AI agents to the web' | seo.vs-tavily.intro | S11; V8 | pass | Homepage (round 0). | none |
| 26 | Exa: 'The world's data for AI agents' | seo.vs-exa.intro | S12; V9 | pass | Homepage line (round 0). Intro paraphrases it as "Exa sells search built for AI agents"; supported. | Make the claim text match the intro wording. |
| 27 | OpenAI's web search tool answers with inline citations inside its own API | seo.vs-openai-web-search.intro | S13; V10 | pass | OpenAI guide (round 0). | none |
| 28 | support for the earlier chat completions API ended on 27 Sep 2026; docs move those requests to the Agent API | seo.migration.intro | P18; V5 | pass | Verbatim docs overview. Other brand pages say sync requests still work; the copy uses the docs wording. | none |
| 29 | the Search API fits when your own model or agent reads the search results | seo.migration.intro | B1; [NEED] | unknown | Inferred; response shape not confirmed. | Confirm on the Search API docs what a response returns. |
| 30 | We plan to refresh the prices monthly (a plan, owner to confirm under inputs §8) | organic.hn_comment | 06-strategy organic plan | pass | Written as a plan now. | none |
| 31 | built-in search lists at $10 per 1,000 searches plus tokens on Anthropic's API, and $14 per 1,000 search requests for Gemini 3 and newer models after 5,000 free per month (checked 2026-11-30) | organic.reddit_reply | S9, S10; V2, V3 | pass | Both match; token clause only for Anthropic. | none |
| 32 | the Perplexity Search API is $5 per 1,000 successful requests, on prepaid credits with no subscription | organic.reddit_reply | P7, P8, P16 | pass | Matches sources. | none |
| 33 | $5 per 1,000 successful requests, pay as you go | seo-metas (guide and three vs pages) | P7, P8; V1 | pass | All four metas now say "successful requests". | none |
| 34 | The Perplexity Search API is $5 per 1,000 successful requests, pay as you go | seo-h1-intros | P7, P8; V1 | pass | Matches pricing page. | none |
| 35 | Each price has its source and the date we checked it | landing.subheadline | offer.outline[1] | unknown | Promise about the unbuilt guide. | As row 5. |
| 36 | every price linked to the vendor's own page with the date we checked it | landing.offer | offer.outline[1] | unknown | Promise. | As row 5. |
| 37 | with sourced prices | organic.hn_title | offer.outline[1] | unknown | Depends on [NEED] rows. | Post only once every row is sourced. |
| 38 | Every price in the table links to the vendor's own pricing page with the date we checked it | organic.hn_comment | offer.outline[1] | unknown | Promise. | As row 5. |
| 39 | with a source and check date for each price | organic.x_post | offer.outline[1] | unknown | Promise. | As row 5. |
| 40 | each price linked to its source | organic.reddit_reply | offer.outline[1] | unknown | Promise. | As row 5. |
| 41 | I work on the Perplexity API team | organic.reddit_reply, organic.hn_comment, organic.x_post | inputs §8 | unknown | Must match the person who posts; poster not named. | Confirm poster and role before posting. |
| 42 | If your app used the generated answers, start with the Agent API. | seo.migration.intro | P18; V5 | pass | Requests reformulated to the Agent API (docs). | none |
| 43 | The Perplexity Search API is $5 per 1,000 successful requests, pay as you go with no subscription, on one API key for search, page fetch and agents | 06-strategy data.message | P7, P8, P2 | pass | Matches sources. | none |
| 44 | Anthropic lists $10 per 1,000 searches plus tokens, Gemini 3 and newer $14 per 1,000 search requests after 5,000 free per month | 06-strategy data.message | S9, S10 | pass | Both match; no Gemini token clause. | none |
| 45 | the guide shows it next to Tavily, Exa and OpenAI web search | 06-strategy data.message | offer (to create) | unknown | Plan; guide not built. | Keep until built, then check. |
| 46 | Pricing and pay-as-you-go are one of the clearest current, quotable product claims | 06-strategy data.message_why | B1 (proof strength) | pass | Brand lists pricing, docs and tooling as current and quotable. | none |
| 47 | the price sits at a third to a half of model vendors' listed built-in search | 06-strategy data.message_why | P7; S9, S10 | **fail** | Holds for Anthropic (50%) and Gemini (36%) only; "model vendors" covers vendors with no sourced price. | "the price sits at a third to a half of Anthropic's and Gemini's listed built-in search prices" |
| 48 | the comparison guide answers the 'vs Perplexity' pages competitors already publish | 06-strategy data.message_why | 02-F2 (spot check) | unknown | Premise rests on 02-F2 (date not checked); "answers" is a promise. | Say "is planned to answer" until built. |
| 49 | Search API for your agent at $5 per 1,000 successful requests | 06-strategy data.hook | P7 | pass | Basis matches P7. Front-page hook is a third wording (Gaps). | none |
| 50 | Price is one of the clearest current, quotable product claims (P7) | 07-copy data.hook_why | B1; P7 | pass | Within the brand's current, quotable set. | none |
| 51 | developers search for the cheapest web search API | 07-copy data.hook_why | 04-market autocomplete (proxy) | pass | Buyer query from autocomplete; label stays proxy. | none |
| 52 | Model vendors' built-in web search lists at (Anthropic $10 ...; Gemini 3 and newer $14 ...) | 06-F1 | S9, S10 | **fail** | Two priced vendors; "model vendors" generalises. | "Anthropic's and Gemini's built-in web search lists at ..." |
| 53 | They list (Anthropic ...; Gemini ...) against $5 per 1,000 (P7) | 06-D2 | P7; S9, S10 | **fail** | "They" covers unpriced vendors; drops "successful requests". | "Anthropic and Gemini list (...) against $5 per 1,000 successful requests (P7)". |
| 54 | Model vendors' built-in search costs (Anthropic ...; Gemini 3 and newer ...) | 06-strategy data.gap | S9, S10 | **fail** | Same generalisation as row 52. | "Anthropic's and Gemini's built-in search costs (...)" |
| 55 | none of them advertises it or publishes comparisons; 0 Google ads in 90 days | 06-strategy data.gap; 06-F1 | 03-ads (not re-read) | unknown | Ad and page counts not re-read. | Keep as inferred, or cut until 03-ads is rechecked. |

## Brand fit

- Address and tone: informal "you", imperatives, short declaratives, no exclamation marks, no customer quotes or case studies. Matches the brand file's tone.
- Vocabulary: "pay as you go", "API key", "credits", product names as in the brand file. No hype words in public copy.
- The internal "one of the clearest" (hook_why, message_why) is not a public claim and sits within the brand's current, quotable set. No change.
- The "Sign Up" Reddit button is a weaker verb than "Get your API key" (the copy skill's CTA guidance). This is a creative choice and is not a fail.

## Rules check

| Rule | Result | Note |
|---|---|---|
| One CTA per asset | pass | Reddit: "Sign Up" button only. TLDR AI, X and guide: "Get your API key". Platform card and button labels are set by the ad platform. |
| CTA matched to goal | pass | Lead event is the API sign-up. |
| A and B differ only in the test variable | pass | Only the hook differs in every field. ab_test.b matches copy B. |
| Character limits | pass | X 199 / 209 (280); X card 58 (70); titles 49 to 58 (60); metas 147, 141, 138, 152, 126 (155); TLDR body 205; HN title 79 (80 assumed). |
| Reddit headline limit | unknown | 179 / 189 against an assumed 300; to_confirm. |
| TLDR AI ad spec | unknown | To_confirm. |
| Consent line on the form | pass | Ungated: no form. Gated: Work email only, consent [NEED] (RV3). |
| Privacy URL, consent text, ad label | unknown | [NEED] under RV3 (inputs §5). Not a fail. |
| Advertising law (FTC Act): fair comparison | unknown | No ad carries a competitor price; the guide's rows are [NEED]; B depends on them. The front-page "model vendors" wording must be fixed (rows 47, 52 to 54). |
| Price claims carry dates | pass | "checked 2026-11-30"; recheck our price before the 2027-02-01 launch. |
| No superlatives without proof | pass | None in public copy. |
| Retired name: migration title, meta, H1, keywords, plus one note | pass | Only there. 06b-seo.json metas still say "requests" (superseded). |
| Brand fit | pass | See above. |
| Organic affiliation stated first | pass | All three posts state it first; who posts is unknown (row 41). |
| Offer: gated fields as few as needed | pass | Ungated: none. Gated: one field. |
| Offer status and location | pass | "to create"; lives_at [NEED: final URL]. |
| AI tells and dashes in short copy | pass | No em dashes in the copy files. |

## Research spot check

| File | Claim | Source | Result | Note |
|---|---|---|---|---|
| 04-market | Newsletter primary ad $80-$400 per lead, used as TLDR AI sign-up range | toolradar (2026-04-23) | **fail** | Source reads "$80-$400 per MQL". Lead-gen placement $25-$150 per lead matches. Fix the unit in 04-market and the 06-strategy assumption. |
| 02-content | Parallel names Perplexity's API, 2026-11-20 (02-F2) | Parallel (06-strategy page) | unknown | Naming confirmed on the 06-strategy source ("Parallel vs. Perplexity", last updated 2026-11-22). The 02 page was not opened, so its date is not checked. |
| 06b-seo | AI answers cut clicks on top results by 38-58% (06b-F7) | Ahrefs (2026-02-04) | **fail** | 58% is position one; 38.8% is position four. Fix: "by 58% for position one (38.8% at position four)". |
| 01-competitors | Google $14 per 1,000 after 5,000 free per month (01-F5) | Gemini page | pass | Figure and shared allowance match. Scope (Gemini 3 and newer) is missing from 01-F5; the copy has it. |
| 04-market | TLDR AI reaches AI engineers | TLDR AI audience page | pass | "AI & ML Engineers" listed. No date shown. The page shows 1.2M and 1.1M subscribers in two places; not used in copy. |

## Gaps

- **Strategist fixes (4 fails):** 06-strategy `data.message_why`, `data.gap`, key finding 06-F1 and decision 06-D2. The copy cannot fix these.
- **Stale SEO file:** 06b-seo.json still has "$5 per 1,000 requests" in the metas and "features" in the guide meta, and the 38-58% line (06b-F7). The copy's metas supersede them (07-D6); the seo and research files need the same changes.
- **Budget basis:** 04-market and the 06-strategy TLDR AI assumption use a per-MQL newsletter figure as cost per sign-up. The TLDR range and the budget split depend on it; the strategist should re-derive it.
- **Front-page hook:** 06-strategy `data.hook` is a third wording, neither A nor B. The ab_test matches the copy. Creative choice, not a fail.
- **Not re-read this round** (round 0 result stands; wording unchanged): Anthropic docs, Time Machine post, Tavily and Exa homepages, OpenAI guide, quickstart, cookbook, SDK repo.
- **Not re-read:** 03-ads counts ("0 Google ads", "Perplexity's ads sell Computer") and the 02 Parallel page date.
- **[NEED] items (to_confirm, not fails under RV3):** privacy policy URL, consent text (gated only), ad label, TLDR AI sponsor spec, Reddit headline limit (300 assumed) and button list, final guide URL, competitor list prices with URL and access date, competitor billing models and first-call steps, Search API response shape, who posts the organic drafts.
- **Retirement wording:** the brand file records that sync requests still work while the docs overview says support ended. The copy uses the docs-overview wording, which passes; watch the migration guide wording at checkpoint 3.
- **Character counts:** recounted this round. The OpenAI meta is 152; the copy's "154" was a miscount.
- **To create (listed, not fails):** the comparison guide (landing page, live by 2027-01-25) and the comparison pages and migration guide. Legal once the rows are sourced; fits budget.

## Sources

- V1 Perplexity docs, Pricing (re-read): https://docs.perplexity.ai/docs/getting-started/pricing.md (undated, 2026-11-30)
- V2 Anthropic, Web search tool (round 0): https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool (undated, 2026-11-30)
- V3 Google AI Studio, Grounding with Google Search (re-read): https://aistudio.google.com/docs/google-search (undated, 2026-11-30)
- V4 Perplexity blog, Time Machine (round 0): https://www.perplexity.ai/hub/blog/freeze-the-web-with-perplexity-time-machine (2026-11-25, 2026-11-30)
- V5 Perplexity docs, Migrate from Sonar overview (round 0): https://docs.perplexity.ai/docs/agent-api/migrate-from-sonar/overview.md (undated, 2026-11-30)
- V6 Perplexity docs, Quickstart (round 0): https://docs.perplexity.ai/docs/getting-started/quickstart (undated, 2026-11-30)
- V7 Perplexity docs, Cookbook index (round 0): https://docs.perplexity.ai/docs/cookbook/index.md (undated, 2026-11-30)
- V8 Tavily homepage (round 0): https://www.tavily.com (undated, 2026-11-30)
- V9 Exa homepage (round 0): https://exa.ai (undated, 2026-11-30)
- V10 OpenAI, Web search guide (round 0): https://developers.openai.com/api/docs/guides/tools-web-search (undated, 2026-11-30)
- V11 Parallel, Parallel vs. Perplexity (06-strategy source, fetched): https://parallel.ai/articles/perplexity-search-api-vs-parallel-search-api (last updated 2026-11-22, 2026-11-30)
- V12 Toolradar, Cost Per Lead Benchmarks for B2B SaaS (fetched): https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas (2026-04-23, 2026-11-30)
- V13 Ahrefs, AI Overviews Reduce Clicks by 58% (fetched): https://ahrefs.com/blog/ai-overviews-reduce-clicks-update/ (2026-02-04, 2026-11-30)
- V14 TLDR advertise, AI engineers audience (fetched): https://advertise.tldr.tech/audiences/ai-engineers/ (undated, 2026-11-30)
- B1 companies/perplexity/brand.md (P1 to P22, offers, proof strength) (internal, 2026-11-30)
- B2 companies/perplexity/inputs.md (§5 law, §8 who can post) (internal, 2026-11-30)
- B3 runs/example-perplexity-search-api/07-copy.json and 07-copy.md, round 1 (internal, 2026-11-30)
- B4 Earlier internal runs: 06-strategy.json, 06b-seo.json, 04-market.json, 01-competitors.json, 02-content.json (internal, 2026-11-30)
- B5 runs/example-perplexity-search-api/raw/07-verify-r0.json, round 0 verifier (internal, 2026-11-30)
