# 07 Verify: Perplexity Search API, US, mixed, Lead gen

- Step: 07-verify · Agent: verifier · Run: runs/example-perplexity-search-api · Written: 2026-11-30T18:30+01:00 · Status: complete · Round 1
- Company: perplexity · Product: search-api · Mode: mixed · Goal: Lead gen (growth) · Language: US English
- Checked: 07-copy (ads A and B, landing guide, offer ungated and the gated variant, SEO, organic drafts), the 07-copy data.claims list, the front-page fields 06-strategy data.message and data.message_why, and 07-copy data.hook_why. Fetches used: 14 of 15.

## Summary

- **Verdict: rework.** 8 claims fail and 2 rules fail (FTC comparison fairness, no superlatives without proof). Each fail has a one-line fix in the table below.
- **Counts (42 claims):** 24 pass, 8 fail, 10 unknown. Of the 30 claims in 07-copy data.claims: 21 pass, 3 fail, 6 unknown.
- **Main fail, Gemini price:** the cited Gemini page gives $14 per 1,000 search requests for Gemini 3 and newer models, after 5,000 free per month shared across them. It does not say model tokens are billed on top. The copy says "plus tokens" and does not limit the price to Gemini 3 and newer. This sits in landing.problem, offer.outline[3], the Reddit reply and the front-page message (06-strategy data.message).
- **Front-page fails:** 06-strategy data.message and data.hook say "$5 per 1,000 requests"; the price is per successful request (P7). Two fields call price "the only current, quotable" product claim; the brand file says pricing, docs and tooling are all current (proof strength "mixed").
- **Organic fail:** the Hacker News comment says "we refresh the prices monthly" as a fact. The source is only the organic plan (06-strategy); no one owns the refresh yet (inputs §8).
- **Proof-point re-reads:** P7 (pricing) pass; P11 (Time Machine, 365 days) pass; P4 and P5 are not used in the copy, so not relied on; P10 is not used. The migration claim (support ended 27 Sep 2026) matches the docs verbatim, so it passes, though the docs say sync and streaming keep working and async is no longer supported.
- **Sonar:** appears only in the migration guide's title, meta, H1 and keywords, plus one retirement note in 07-copy.md. Pass.
- **A and B:** differ only in the hook. Pass.
- **Character limits (recounted):** X post A 199 and B 209 (limit 280); X card headline 58 (limit 70); Reddit headline 197 and 207 against the stated 300 (assumed, unconfirmed: unknown); TLDR AI spec unknown; meta descriptions within 155 (vs OpenAI recounted at 154, copy says 152).
- **Gated variant (data.offer.if_gated):** one form field (Work email), the minimum for a gate. Consent text and privacy URL are [NEED] items under RV3, not fails. The gated ads end "Get the comparison guide", a step before the API sign-up; "CTA matched to goal" is unknown for that variant.
- **Spot checks (5):** 4 pass, 1 unknown (02-content S20: the date 2026-11-20 is not on the page).

## Claim trace

Result values: pass, fail, unknown. Rows 1 to 30 are the claims in 07-copy data.claims (same text). Rows E1 to E12 are claims the copy or the front-page fields make that data.claims does not list.

| # | Claim (text) | Location | Source | Result | Reason | Fix |
|---|---|---|---|---|---|---|
| 1 | $5 per 1,000 successful requests | A.headline (TLDR title, Reddit headline, X post) | P7 (S1 pricing page, re-read) | pass | Page: Search API "$5.00", "Price per 1K requests"; charges for each successful request. | none |
| 2 | pay as you go, with no subscription | A.body, B.body | P8 (S2 quickstart, re-read) | pass | Quickstart: "The APIs use pay-as-you-go pricing." and "You do not need a subscription." | none |
| 3 | One API key covers search, page fetch and agents | A.body, B.body | P2 (S3); brand core message P1 to P3 | pass | P2 confirms one key across seven APIs. "Page fetch" rests on the brand core message, not re-read. | none |
| 4 | Compare the Perplexity Search API with Tavily, Exa and OpenAI web search | B.headline | offer.outline[2] | unknown | A comparison is only verifiable once the Tavily, Exa and OpenAI price rows are sourced and dated. They are [NEED]. | Keep B off until the rows are sourced (07-D3). No copy change. |
| 5 | The guide lists each price with its source and the date it was checked | A.tldr_body, B.tldr_body | offer.outline[1] (06-D10) | unknown | A promise about a guide that does not exist yet (to create); three competitor rows are empty. | Re-check when the guide is built; no copy change now. |
| 6 | Anthropic web search $10 per 1,000 searches plus tokens (checked 2026-11-30) | landing.problem | S9 (Anthropic web search docs, re-read) | pass | "$10 USD per 1,000 searches, plus standard token costs". | none |
| 7 | Gemini API $14 per 1,000 after 5,000 free per month plus tokens (checked 2026-11-30) | landing.problem | S10 (Gemini grounding page, re-read) | fail | Page: "$14 per 1,000 search requests", for Gemini 3 and newer, 5,000 free per month shared across them. Page does not say tokens are billed on top (it points to the Gemini API pricing page). | "Gemini 3 and newer models: $14 per 1,000 search requests after 5,000 free per month. Drop 'plus tokens' for Gemini unless the Gemini API pricing page is cited for it." |
| 8 | Fast Search $1.00 per 1,000 | landing.outcome | P7 (re-read) | pass | Page: "Fast Search" "$1.00". | none |
| 9 | prepaid credits | landing.outcome | P16 (S4, S13); quickstart "buy API credits" | pass | Brand P16 quote "usage is prepaid: you buy credits"; quickstart requires buying credits. | none |
| 10 | seven APIs that share one API key and one host | landing.outcome | P2 (S2) | pass | P2 quote as recorded in the brand file, current. | none |
| 11 | Python SDK, pip install perplexityai | landing.proof | P14 (S6) | pass | Listed as current in brand Offers (Python SDK). Repo not re-read in this step. | none |
| 12 | 46 cookbook examples | landing.proof | P13 (S10 cookbook index, re-read) | pass | Fetch counted 46 cookbook entries; the page states no total. | none |
| 13 | Get your API key opens the API Console | landing.after | brand Offers row: API Console sign-up and key (console.perplexity.ai) | pass | Brand offers row, console link; quickstart step "Create or select your project in the API Console." | none |
| 14 | a search API or a model vendor's built-in search tool | offer.outline[0] | S18 (01-competitors segments) | pass | Descriptive; matches the research segments. | none |
| 15 | list prices from each vendor's own pricing page with link and date | offer.outline[1] | 06-D10 (method commitment) | unknown | Method, not a fact. Vendor pricing pages for Tavily and Exa were not shown on their homepages; OpenAI's page shows no price. | Source each row from the vendor's pricing page with access date before launch. |
| 16 | Perplexity Search API $5 per 1,000 successful requests, Fast Search $1.00 per 1,000 | offer.outline[2] | P7 (re-read) | pass | Matches pricing page. | none |
| 17 | Tavily, Exa and OpenAI web search list prices | offer.outline[2] | [NEED] | unknown | No price is stated, only a placeholder. Tavily homepage and Exa homepage show no list price per 1,000; OpenAI guide shows none. | Fill from each vendor's pricing page with URL and access date (to_confirm). Not a fail. |
| 18 | Anthropic $10 per 1,000, Gemini API $14 per 1,000 after 5,000 free per month, plus tokens | offer.outline[3] | S9, S10 (re-read) | fail | Same as row 7: Gemini price applies to Gemini 3 and newer; tokens not stated on the cited page. | Same fix as row 7. |
| 19 | pay as you go with prepaid credits and no subscription | offer.outline[4] | P8, P16 (quickstart re-read) | pass | "The APIs use pay-as-you-go pricing"; "You do not need a subscription". | none |
| 20 | competitor billing models | offer.outline[4] | [NEED] | unknown | A placeholder, nothing stated. | Fill from vendor docs, dated (to_confirm). |
| 21 | seven APIs that share one API key and one host | offer.outline[5] | P2 | pass | As row 10. | none |
| 22 | Time Machine adds a date cutoff to the Search API, up to 365 days back | offer.outline[5] | P11 (re-read: Time Machine post, dated 2026-11-25) | pass | Post: cutoff "up to 365 days back". P11 quote says the cutoff applies to the Search API and Context API. | none |
| 23 | Quickstart, pip install perplexityai, 46 cookbook examples | offer.outline[6] | P13, P14 | pass | Quickstart and cookbook exist (re-read); SDK from brand file. | none |
| 24 | create the key in the API Console, buy credits, first call from the Quickstart | offer.outline[8] | P16; S15 (brand Offers) | pass | Quickstart steps for key creation and a first call exist. Quickstart says buy credits before Agent or Orchestrator calls; Search API credit need is not stated, so keep "buy credits" as it is. | none |
| 25 | Tavily: 'Connect your AI agents to the web' | seo.vs-tavily.intro | S11 (Tavily homepage, re-read) | pass | Headline reads "Connect your AI agents to the web". | none |
| 26 | Exa: 'The world's data for AI agents' | seo.vs-exa.intro | S12 (Exa homepage, re-read) | pass | Headline reads "The world's data for AI agents". | none |
| 27 | OpenAI's web search tool answers with inline citations inside its own API | seo.vs-openai-web-search.intro | S13 (OpenAI web search guide, re-read) | pass | "By default, the model's response will include inline citations for URLs found in the web search results." | none |
| 28 | support for the earlier chat completions API ended on 27 Sep 2026; docs move those requests to the Agent API | seo.migration.intro | P18 (S5 migration overview, re-read) | pass | Verbatim: "Sonar Chat Completions support ended on September 27, 2026."; sync and streaming reformulated as Agent API requests. The page also says async Sonar requests are no longer supported; the copy does not claim otherwise. | none |
| 29 | the Search API fits when your own model or agent reads the search results | seo.migration.intro | S15 (brand category, inferred) | unknown | Inferred; the copy itself flags [NEED]. The Search API response shape is not confirmed. | Confirm on the Search API docs what a response returns; keep the [NEED] until then. |
| 30 | we refresh the prices monthly | organic.hn_comment | 06-strategy organic plan | fail | States a current practice as fact; the source is a plan. No owner is named (inputs §8 "who can post" unknown). | "We plan to refresh the prices monthly." Or drop until someone owns the refresh. |
| E1 | the built-in search tools list at $10 per 1,000 on Anthropic's API and $14 per 1,000 on the Gemini API after 5,000 free per month, plus tokens | organic.reddit_reply | S9, S10 | fail | Same Gemini issue as row 7 in a public reply. | Same fix as row 7, in the reply text. |
| E2 | the Perplexity Search API is $5 per 1,000 successful requests, on prepaid credits with no subscription | organic.reddit_reply | P7, P8, P16 | pass | Matches the re-read sources. | none |
| E3 | the API Console sign-up uses Perplexity's own terms | landing.consent | none in brand file | unknown | Console terms were not read. | Replace with the privacy URL [NEED] when supplied (to_confirm). |
| E4 | with sourced prices (HN title) | organic.hn_title | 06-strategy, guide rows | unknown | Depends on the guide's rows, which are [NEED]. | Post the title only after every row is sourced. |
| E5 | Every price in the table links to the vendor's own pricing page with the date we checked it | organic.hn_comment | offer.outline[1] | unknown | Promise about a table not yet built. | As row 5. |
| E6 | each price with a source and check date (X post, organic) | organic.x_post | offer.outline[1] | unknown | As E5. The $5 figure in the same post passes (P7). | As row 5. |
| E7 | $10-$14 per 1,000 searches plus tokens | 06-strategy data.message (front page) | S9, S10 | fail | Same Gemini issue as row 7, on the front page. | "$10 per 1,000 searches for Anthropic, plus tokens; $14 per 1,000 search requests for Gemini 3 and newer." |
| E8 | $5 per 1,000 requests | 06-strategy data.message, data.hook (front page) | P7 | fail | P7 prices successful requests. "Requests" overstates the price basis. | Change to "$5 per 1,000 successful requests" in both fields. |
| E9 | Pricing and pay-as-you-go are Perplexity's only current, quotable product claims | 06-strategy data.message_why | brand proof strength | fail | "Only" is contradicted by the brand file: pricing, docs and tooling are current and quotable. Superlative without proof. | "Pricing and pay-as-you-go are Perplexity's clearest current, quotable product claims." |
| E10 | Price is the only current, quotable product claim (P7) | 07-copy data.hook_why | brand proof strength | fail | As E9. | "Price is one of the clearest current, quotable product claims (P7)." |
| E11 | developers search for the cheapest web search API | 07-copy data.hook_why | 04-market buyer language (S2 autocomplete) | pass | Buyer quote "cheapest web search api for llm" from autocomplete, a proxy. | none (label stays proxy) |
| E12 | the price sits at a third to a half of model vendors' listed built-in search | 06-strategy data.message_why | P7 vs S9, S10 | pass | Arithmetic: $5 is 36% to 50% of $10 to $14. Depends on the Gemini scope note in row 7, which does not change the range. | none |

## Brand fit

- Address and tone: informal "you", short imperative lines ("Give your agent web search at $5..."), no exclamation marks, no hype words. Matches the brand file's tone of voice. Pass.
- Vocabulary: "Perplexity Search API", "Perplexity API Platform", "Agent API", "pay as you go", "API key" are used as in the brand file. Pass.
- Superlatives: "only" in 06-strategy data.message_why and 07-copy data.hook_why (rows E9 and E10) contradicts the brand file. Fail, as above.
- Brand file P18 (retirement): the copy names the earlier API only in the migration guide and the one note. Pass.
- Brand file "Avoids: superlatives without a benchmark": the keyword "cheapest web search api for llm" is a search query, not a claim. Pass.
- Brand file says "no sign-up credit"; the copy makes no sign-up credit claim (P9 amount not stated). Pass.

## Rules check

- **One CTA per asset:** unknown. The Reddit promoted post has the platform button "Sign Up" and the text CTA "Get your API key". They point to the same action, but the button list is not confirmed (to_confirm). Watch item from recurring-fail-patterns.
- **CTA matched to goal:** pass for the ungated plan (the API sign-up is the lead). Unknown for the gated variant, whose ads end "Get the comparison guide" (a step before the lead).
- **A and B differ only in test variable:** pass. Only the first sentence (hook) differs in headline, TLDR title, Reddit headline and X post. Note: 06-strategy ab_test still holds the older B wording (colon title); 07-D1 changed it on purpose. The coordinator should update 06-strategy before checkpoint 3.
- **Character limits:** X post A 199, B 209 (limit 280): pass. X card headline 58 (limit 70): pass. Reddit headline 197 and 207 (300 assumed): unknown. TLDR AI spec: unknown. HN title 79 (limit assumed 80): unknown, not checked. Meta descriptions within 155: pass.
- **Consent on forms:** pass for the ungated plan (no form on the guide). Gated variant: consent text [NEED] (RV3, not a fail).
- **Privacy policy URL, consent text, ad label:** unknown (to_confirm, RV3). Not a fail.
- **Advertising law, fair and verifiable comparisons (FTC Act):** fail, because of the Gemini price (rows 7, 18, E1). The competitor price rows are placeholders, and no ad states a competitor price, so they are not a fail.
- **Price claims with dates:** pass. Competitor prices carry "checked 2026-11-30". Own price (P7) was checked 2026-11-30; re-check before the 2027-02-01 launch.
- **No superlatives without proof:** fail (rows E9, E10).
- **Sonar only in the migration guide's title, meta, H1 and keywords, plus one retirement note:** pass.
- **Offer, gated form fields as few as the goal needs:** pass. Ungated: no field. Gated: Work email only.
- **Offer status and location:** pass. Marked "to create", lives_at [NEED: final URL].
- **Organic disclosure:** pass. Reddit reply ("Disclosure: I work on the Perplexity API team"), Hacker News comment and X post state the affiliation in the first line. Subreddit rules not read (RV1), manual check before posting.
- **AI tells in short copy:** pass. No em dashes found in the copy files.

## Research spot-check

| File | Claim | Source | Result | Note |
|---|---|---|---|---|
| 02-content | Perplexity published 6 developer posts in November (02-F1) | S1 (api-platform resources) | pass | Six posts dated November 2026 counted, the newest 2026-11-25. |
| 02-content | 65 changelog entries Aug to Nov (key_numbers) | S2 (changelog) | pass | 65 titled items; 62 when the four September items sharing one date heading are counted as one. The 65 figure holds as an item count. |
| 02-content | You.com page names Perplexity's API: "Tavily vs Perplexity API for AI Agents", 2026-11-17 (02-F2) | S9 (you.com resources) | pass | Title and date match. |
| 02-content | Parallel publishes a page naming Perplexity's API: "Perplexity Sonar vs. Parallel (and what replaces Sonar)", 2026-11-20 | S20 (Parallel article) | unknown | Title and naming confirmed; the page shows no publication date, so 2026-11-20 is unverified. |
| 01-competitors | Anthropic $10 per 1,000 searches; Google $14 after 5,000 free per month (01-F5) | S14, S15 (01-competitors) | pass | Anthropic exact. Google price exact, but it applies to Gemini 3 and newer models; the research line says "Google" without the scope. |

## To create

- Comparison guide "Perplexity Search API vs Tavily, Exa and OpenAI web search" (landing page for all paid channels; live by 2027-01-25). Status to create. Legal and within the budget plan; no fail.
- Comparison pages vs Tavily, vs Exa, vs OpenAI web search, and a migration guide. To create; no fail.

## To confirm (RV3, not fails)

- Privacy policy URL (footer and form link): [NEED].
- Consent text (gated variant only): [NEED].
- Ad label for TLDR AI, Reddit and X: [NEED].
- TLDR AI sponsor ad spec (title and body limits): [NEED].
- Reddit Ads headline limit (300 assumed) and button list: [NEED].
- Final URL of the comparison guide: [NEED].
- Tavily, Exa and OpenAI web search list prices, each with URL and access date: [NEED] (blocks variant B and the guide rows, not a fail).
- Billing model and first-call steps of Tavily, Exa and OpenAI web search: [NEED].
- Search API response shape (for the migration line, row 29): [NEED].
- Who can post (inputs §8): unknown.

## Gaps

- Not re-read in this step: P4, P5, P10 (not used in the copy); P14 repo; P2 homepage; OpenAI price (none on the guide page); Console sign-up terms; subreddit and HN rules (RV1).
- The landing subheadline says "four ways to add web search", while the outline also covers Anthropic and Gemini built-in search. Not a fact fail; the copywriter should align the count.
- 06-strategy ab_test.b still holds the earlier colon-title wording; the copy's B is the approved change (07-D1). Update before checkpoint 3.
- 06-strategy data.message and data.hook also carry the front-page fails (E7, E8).
- Character counts recounted by the verifier for X and meta; the copy's counts for the meta descriptions were 2 characters off (154 vs 152), still within the limit.

## Sources

Re-reads (verifier, accessed 2026-11-30):
- V1. Perplexity docs, Pricing, https://docs.perplexity.ai/docs/getting-started/pricing.md (undated)
- V2. Anthropic, Web search tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool (undated)
- V3. Google AI Studio, Grounding with Google Search, https://aistudio.google.com/docs/google-search (undated)
- V4. Perplexity blog, Time Machine, https://www.perplexity.ai/hub/blog/freeze-the-web-with-perplexity-time-machine (2026-11-25)
- V5. Perplexity docs, Migrate from Sonar overview, https://docs.perplexity.ai/docs/agent-api/migrate-from-sonar/overview.md (undated)
- V6. Perplexity docs, Quickstart, https://docs.perplexity.ai/docs/getting-started/quickstart (undated)
- V7. Perplexity docs, Cookbook index, https://docs.perplexity.ai/docs/cookbook/index.md (undated)
- V8. Tavily homepage, https://www.tavily.com (undated)
- V9. Exa homepage, https://exa.ai (undated)
- V10. Perplexity API platform resources, https://www.perplexity.ai/api-platform/resources (dated items to 2026-11-25)
- V11. Perplexity docs, Changelog, https://docs.perplexity.ai/docs/resources/changelog.md (undated)
- V12. You.com resources, https://you.com/resources (listing dated 2026-11-17)
- V13. Parallel article, Perplexity Sonar vs. Parallel, https://parallel.ai/articles/perplexity-sonar-vs-parallel (date not shown)
- V14. OpenAI, Web search guide, https://developers.openai.com/api/docs/guides/tools-web-search (undated)

Internal (url null):
- B1. companies/perplexity/brand.md (P1 to P22, offers, proof strength), 2026-11-30.
- B2. companies/perplexity/inputs.md (§5 law, §8 who can post), 2026-11-30.
- B3. runs/example-perplexity-search-api/06-strategy.json and 06b-seo.json, 2026-11-30.
- B4. runs/example-perplexity-search-api/04-market.json (buyer language, S2 autocomplete), 2026-11-30.
