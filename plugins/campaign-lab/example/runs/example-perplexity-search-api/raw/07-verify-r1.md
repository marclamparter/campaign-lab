# 07 Verify: Perplexity Search API, "Free allowance first" (round 1, narrow)

- **Step:** 07-verify
- **Agent:** verifier
- **Run:** runs/example-perplexity-search-api
- **Written:** 2026-11-30T22:30:00+01:00
- **Status:** complete
- **Round:** 1 of 2 (narrow round, V40; scope `changed`). Round 0 kept for reference in raw/07-verify-r0.json.
- **Fetches this round:** 3 (changelog, Anthropic web search docs, Parallel article). Other sources carried from round 0 and marked.

## Summary

- **Verdict: needs rework.** Claims: 44 (33 rechecked, 11 carried unchanged). Pass 33, fail 2, unknown 9. Rules: 15 pass, 1 fail, 5 unknown. Research spot-checks carried from round 0 (no new check).
- **Fixed and now pass:** hook A and native A are a fair like-for-like comparison (Anthropic "plus tokens", no Anthropic free tier implied, Perplexity $5 shown beside $1 Fast). The landing subheadline, guide meta and built-in meta no longer say every option has a free allowance. The Gemini token wording and the buyer-claim wording are fixed in 06 and 07.
- **Two fails, one pattern.** The HN reply ("each of eight options' monthly allowance") and the strategy message and offer ("each of eight options' free allowance") say all eight options have one. Perplexity has none and Anthropic lists none. The round-0 fix was made in the copy's subheadline and metas but not carried to these two places.
- **New facts from the fetches:**
  - Fast Search $1 per 1,000 is confirmed on the changelog; its lower latency is sourced. "Same response format" is not on the page (unknown).
  - Sign-up credits expire 60 days after they are added; the amount is not published.
  - Parallel's page lists "Up to $80 at signup, plus $5 every month". Its [NEED] can be filled.
  - The changelog gives no end date for the earlier chat completions API (unknown).
- **06-F6 reproduces:** about €837 to €1,524 per MQL, with €1,133 at geometric-mean costs, from the cited ranges and the 5.5% rate. The round-0 gap (€1,125) is resolved.
- **Pre-launch:** the 07-D5 hold stays. Five guide rows still lack a dated source (OpenAI, Tavily credits per search, AWS allowance, other page-fetch prices, response fields). They are unknown, not fails.
- **RV3:** privacy URL, consent text and ad label are to_confirm, not rework.

## Fixes (one line each, for the copywriter and the strategist)

1. **HN reply (organic.hn):** replace "each of eight options' monthly allowance" with "each of eight options' allowance where it has one", then the price after it.
2. **Strategy message and offer (06-strategy data.message, data.offer):** "the guide shows each option's free allowance where it has one, and its price per 1,000 after it, sourced and dated."
3. **Fast Search format (landing.outcome, offer.outline[6], organic.hn):** cite a dated line that says the response format matches, or cut "same response format".

## To create (not fails)

- Guide "What web search for agents costs after the free tier": ungated landing page, proposed URL [NEED], live by 2027-01-25.
- Comparison pages vs Tavily and vs Exa; built-in search cost page; migration page (06b-seo).

## Claim trace

Every item in 07-copy.json `claims` with `where` starting "offer" is listed with the same text (rows 1, 2, 16, 17, 18, 19, 20, 21, 22, 23, 30 and the carried row 33 cover the offer lines). Carried rows show the round-0 pass and source.

| # | Claim | Location | Source | Result | Reason | Fix |
|---|---|---|---|---|---|---|
| 1 | Anthropic $10 per 1,000 searches plus tokens; no free allowance implied | A.headline; A.native; landing.problem | S2 | pass | Re-read today: $10 USD per 1,000 searches plus standard token costs; no free-usage line | |
| 2 | Gemini API: 5,000 free grounded queries a month, then $14 per 1,000 (no token charge stated) | A.headline; A.native; landing.problem; offer.outline[5]; organic.reddit | S3 (round 0) | pass | $14 per 1,000 search requests; 5,000 free a month shared across Gemini 3 and newer. Round 0 passed the broader "Gemini API" wording | Optional: name "Gemini 3 and newer models" |
| 3 | Perplexity $5 per 1,000, or $1 with Fast Search, shown together | A.headline; A.native; 06 message; 06 hook | S1; S18 | pass | Standard $5.00 (pricing, round 0); Fast $1.00 (changelog, today) | |
| 4 | Perplexity Fast Search $1 per 1,000 requests | landing.outcome; offer.outline[3]; seo.guide_intro; organic.reddit | S18 | pass | "Fast Search costs $1.00 per 1,000 Search API requests or web_search invocations" | |
| 5 | Search API $5 per 1,000 successful requests | landing.outcome; offer.outline[3]; seo metas; seo.guide_intro; organic | S1 (round 0) | pass | Standard $5.00 per 1K successful requests; billed per successful POST /search | |
| 6 | Context API $1 per 1,000 fetched URLs, failed URLs free | offer.outline[4]; landing.outcome; seo.guide_intro; organic.reddit | S1 (round 0) | pass | $1.00 per 1,000 fetched URLs; failed URLs free | |
| 7 | Fast Search keeps the same response format at lower latency | landing.outcome; offer.outline[6]; organic.hn | S18 | unknown | Lower latency sourced; response format not on the changelog or pricing text | Cite a dated line for the format, or cut "same response format" |
| 8 | Free allowance where the option has one, then price per 1,000, for eight options | landing.subheadline; landing.offer; seo meta (guide, built-in); seo.guide_intro | S2–S5; S1 | pass | Wording now says "where the option has one"; "Free tier included" is gone | |
| 9 | No monthly allowance; one-off sign-up credit, amount not published, some new accounts, 60-day expiry; $5 or $1 Fast; per successful request; prepaid, no subscription | offer.outline[3]; landing (Perplexity row); seo.guide_intro | S18; S1; S11 (P9) | pass | Changelog: credits "expire 60 days after it is added"; no amount on the page; no monthly allowance found | |
| 10 | Sign-up credit amount not published | landing; offer.outline[3]; seo.guide_intro; organic.reddit | S18 | pass | No amount on the changelog or pricing page | |
| 11 | Anthropic free allowance: none listed (checked 2026-11-30) | offer.outline[1] | S2 | pass | Re-read today: no free-usage line | |
| 12 | Many web search options for agents include a free monthly allowance, then bill by usage | A.body; B.body | S3; S4; S5; S6 | pass | Gemini, Tavily, Exa (round 0) and Parallel $5 every month (today) | |
| 13 | Guide covers eight options, each with its source and check date | A.body; B.body; B.headline; B.native; landing.subheadline; seo metas; organic | offer.outline (not built) | unknown | Pre-launch; OpenAI, Tavily credits per search and AWS allowance still [NEED]; Parallel now sourced | Hold every send and the replies until all eight rows are dated (07-D5) |
| 14 | Guide intro prices: $5 per 1,000 requests or $1 with Fast Search; page fetch $1 per 1,000 URLs on the same key | seo.guide_intro | S18; S1; S11 (P2) | pass | Each price matches the changelog or pricing text | |
| 15 | Quickstart, Python SDK (pip install perplexityai), 46 cookbook examples | landing.proof | S11 (P13, P14) | pass | Brand file proof points; not re-opened (fetch cap) | |
| 16 | API Console key, Stripe Projects $10 minimum first purchase, usage tiers from $50, Quickstart, Python SDK | offer.outline[7] | S11 (P16, P10, P13, P14) | pass | P16 $10 minimum; P10 Tier 1 from $50; P13, P14 | |
| 17 | OpenAI free allowance and price | offer.outline[1] | [NEED] | unknown | No source in the run files; no claim made in the copy | Source with URL and access date, or leave open (07-D5) |
| 18 | Tavily credits per search; Parallel and AWS free allowances | offer.outline[2] | [NEED]; S4; S6; S7 | unknown | Parallel's allowance now on its page (S6). Tavily credits per search and AWS allowance not on the pages read | Fill Parallel from S6 with its date; source the other two or write "no free allowance listed" |
| 19 | Other options' page fetch prices | offer.outline[4] | [NEED] | unknown | No source in the run files | Source per option with a date |
| 20 | Built-in search answers with citations (OpenAI inline citations); search API returns results; Fast Search same response format | offer.outline[6] | S2 (Anthropic, today); S16 (OpenAI, not re-opened) | unknown | Anthropic citations confirmed today; OpenAI rests on the earlier read; format per row 7 | Re-open the OpenAI guide before launch and cite it |
| 21 | Parallel $1 (Fast) and $5 (Basic) per 1,000 | organic.hn; offer.outline[2] | S6 | pass | "$1 (Turbo or Fast), $5 (Basic or Advanced)"; "Search list prices match at $1 and $5 per 1,000 requests" (vendor claim) | |
| 22 | Earlier chat completions API ended 2026-09-27 | seo.meta (migration) | S18; S11 (P18) | unknown | Changelog has no end date; date rests on P18, migration overview not re-opened; the meta does not state the date | Cite the migration overview line if the date is used; else leave it out |
| 23 | Strategy message and offer: "the guide shows each of eight options' free allowance and its price after it, sourced and dated" | 06-strategy data.message; data.offer | S14; S11 (P9) | **fail** | Free-tier implication (same as the copy's subheadline). Perplexity and Anthropic have no allowance to show | "the guide shows each option's free allowance where it has one, and its price per 1,000 after it, sourced and dated" |
| 24 | HN reply: "On free tiers, we put each of eight options' monthly allowance and the price after it in one table" | organic.hn | S13; S11 (P9) | **fail** | Free-tier rule across all copy; implies all eight have a monthly allowance | "each of eight options' allowance where it has one, and the price after it" |
| 25 | Hook A and native A: Anthropic $10 per 1,000 plus tokens; Gemini $14 after 5,000 free a month; Perplexity $5, or $1 with Fast Search | A.headline; A.native | S2; S3; S1; S18 | pass | Same basis; "plus tokens" kept; no Anthropic free tier implied; $5 beside $1. Round-0 fail fixed | |
| 26 | Strategy message and hook: Anthropic $10 per 1,000 searches plus tokens; Gemini $14 per 1,000 after 5,000 free a month; Perplexity $5 or $1 Fast | 06-strategy data.message; data.hook | S2; S3; S1 | pass | Round-0 fix in place: "plus tokens" only for Anthropic | |
| 27 | One Hacker News commenter (2026-11-14) called $5 per 1K closer to average; another named rivals' free monthly searches | 07-copy data.hook_why; 06-strategy data.message_why | S16 | pass | Two comments, no general claim. Quotes as read in round 0; not re-fetched | |
| 28 | 06-F6: about €837 to €1,524 per MQL at 5.5% and EUR/USD 1.0894; €1,133 at geometric-mean costs; 130 to 652 sign-ups, 4 to 52 MQLs | 06-strategy key_findings 06-F6; 06-D14 | S1 (ECB, round 0); 04-F1; 04-F2 | pass | Reproduced: 130 = €18,000 / €138; 652 = €12,000 / €23 + €6,000 / €46; midpoints 391 × 5.5% = 21.5 MQLs = €837; arithmetic-mean €1,524; geometric-mean €1,133 | |
| 29 | No "cheapest" claim, since Parallel matches $1 | 06-strategy data.message_why | S6 | pass | Parallel's list prices match at $1 and $5 | |
| 30 | Reddit reply: "Perplexity hasn't published a sign-up credit amount, so I won't promise one" | organic.reddit | S18 | pass | No amount published; the reply promises none | |
| 31 | Free monthly allowance first, then list price per 1,000; every figure linked with check date; refreshed monthly | offer.outline[0] | S14 (to_confirm) | unknown | Unchanged from round 0. The monthly refresh has no owner named | Name who refreshes the table monthly, or drop "refreshed monthly" |
| 32 | Anthropic $10 per 1,000 searches plus tokens; Gemini 5,000 free a month then $14 per 1,000 | offer.outline[1]; landing.problem | S2; S3 | pass | Offer line as in the copy: Anthropic per row 1; Gemini per row 2 | |
| 33 | Response fields per option | offer.outline[6] | [NEED] | unknown | No source in the run files | Source per option from the vendor docs, dated |
| C1 | Billed per successful search request (carried) | landing.outcome; offer.outline[3]; organic.hn | S1 (round 0) | pass | "Search API charges for each successful POST /search request" | |
| C2 | Pay as you go, prepaid credits, no subscription (carried) | A.body; B.body; landing.outcome; offer.outline[3] | S11 (P8, P16) | pass | "You do not need a subscription." | |
| C3 | Search and page fetch on one API key (carried) | A.body; B.body; landing.outcome; offer.outline[4] | S11 (P2); S1 | pass | Seven APIs share one key and one host | |
| C4 | Get your API key opens the API Console; create key, buy credits, first call (carried) | landing.after; CTA buttons | S11 (P16; CTA "Start building") | pass | Brand CTA pattern; prepaid per P16 | |
| C5 | Tavily 1,000 free credits a month, $0.008 per credit (carried) | offer.outline[2]; organic.reddit | S4 (round 0) | pass | 1,000 API credits a month; $0.008 per credit | |
| C6 | Exa $10 free credit a month; Lite $4 per 1,000 (carried) | offer.outline[2]; organic.reddit | S5 (round 0) | pass | Free balance resets to $10 monthly; Lite $4 per 1,000 | |
| C7 | AWS AgentCore Web Search $7 per 1,000 queries, GA 2026-11-10 (carried) | offer.outline[2] | S7 (round 0) | pass | News report; AWS's own page not opened | Optional: cite AWS's page |
| C8 | At 100,000 searches: Gemini $1,330; Perplexity $500 standard, $100 Fast Search (carried) | offer.outline[5] | S3; S1; S18 | pass | (100,000 − 5,000) × $14 / 1,000 = $1,330; $500; $100 | |
| C9 | Free search tiers run out (carried) | B.headline; B.native | S3; S4; S5 | pass | Monthly caps verified (round 0) | |
| C10 | Free monthly search allowances run out once an agent is in real use (carried) | 06-strategy data.message | S3; S4; S5 | pass | Generic; monthly caps verified | |
| C11 | "Start building" pattern (cta_why) (carried) | 07-copy data.cta_why | S11 (CTA patterns) | pass | Brand CTA list includes "Start building" to the console | |

Count check: rechecked 33 rows rows 1–33 = 22 pass (rows 1–6, 8–12, 14–16, 21, 25–30, 32), 2 fail (rows 23, 24), 9 unknown (rows 7, 13, 17–20, 22, 31, 33). Carried 11 rows C1–C11, all pass. Total 44: pass 33, fail 2, unknown 9.

## Brand fit

- **Tone, address, vocabulary:** unchanged from round 0 and still pass: informal "you", short declarative sentences, no hype, no exclamation marks, no customer quotes, no dated benchmarks. "Perplexity Search API", "Fast Search", "pay as you go", "one API key" match the brand file.
- **Note, not a fail:** the strategy chose "Get your API key" for the CTA; the brand's console example is "Start building". The copy's cta_why ties it to the self-serve pattern.

## Rules check

| Rule | Result | Note |
|---|---|---|
| One CTA per asset | pass | Ads and landing end on "Get your API key"; the replies ask a conversational question and are not ads |
| A and B differ only in the test variable | pass | Hook changes the newsletter title and native unit text only; body, CTA and landing identical |
| Character counts (recount) | pass | Hook A 124, hook B 113, native A 120, native B 97, guide meta 155, built-in meta 151. All match the copy |
| Headline limit (140, cl-check-step) | pass | Hook A 124 and hook B 113 are under 140 |
| Native and newsletter unit limits | unknown | No spec in any run file. Native A (120) is over the assumed 100; native B (97) is under it. Needs the spec before launch |
| Consent line on the form | pass | No form on the guide; the Console sign-up is Perplexity's own. Consent text is to_confirm (RV3) |
| Privacy policy URL | unknown | [NEED], inputs §5, to_confirm, not blocking (RV3) |
| Ad label | unknown | [NEED], inputs §5, to_confirm, not blocking (RV3) |
| No misleading claims or unfair comparisons (FTC Act): hook A, native A | pass | Like-for-like per 1,000; Perplexity's $5 shown beside $1 Fast; Anthropic's "plus tokens" kept. Round-0 fail fixed |
| Free-tier claims across all copy and front-page fields | **fail** | HN reply (row 24) and strategy message and offer (row 23) say all eight have a monthly allowance |
| No "cheapest" claim | pass | Keyword only; never in ads, guide or titles |
| Superlatives need proof | pass | No "best" or "fastest" in the copy |
| CAN-SPAM (sponsor copy) | unknown | Runs in a publisher's email; identification, postal address and opt-out sit with the sponsor and publisher; ad label [NEED] |
| US state privacy laws | pass | No personal data collected; the guide has no form; UTM is a strategy to_confirm item |
| Affiliation disclosure (organic replies) | pass | Both replies open "I work on the Perplexity API team". Nothing is posted |
| Platform rules (Reddit, Hacker News) | unknown | Subreddit rules not read (RV1); manual check before any post |
| Earlier API not sold as current (P18) | pass | "Sonar" appears only in keywords and the migration meta |
| Dated benchmarks not used | pass | None in the copy |
| Copy language US English | pass | Matches inputs §5 |
| Content offer: gating and status | pass | Ungated; no form fields; lives_at proposed; status "to create" |

## Research spot-check

Not run this round (narrow round). Round-0 results carried:

| File | Claim | Source | Result | Note |
|---|---|---|---|---|
| 04-market | Reddit Ads learning budget $50–$150 a day for 7 days; 50+ conversions a week (04-F3) | S8 | pass | Carried from round 0 |
| 04-market | TLDR AI 1.15M subscribers, 47% open; price unpublished (04-F8) | S9 | fail | Carried from round 0. The page shows 1.1M to 1.2M, not 1.15M. Not a copy claim; to the market researcher's next pass, not an extra verifier round |
| 04-market | EUR/USD 1.0894, ECB reference rate, 2026-11-30 (04-F1) | S10 | pass | Carried from round 0 |

## Gaps

- Carry count: the brief names 12 carried passes. I can match 11 unchanged round-0 passes outside the recheck list; the twelfth is rechecked here (passes). Coordinator to confirm against verify-scope.
- Round-0 counts in raw/07-verify-r0.json do not match its own rows: the summary says 24 pass, 4 fail, 9 unknown (37); the claims array holds 38 rows (25 pass, 4 fail, 9 unknown). This round's counts come from its own rows.
- Not re-fetched this round (fetch budget): pricing page, Gemini docs, Tavily, Exa, AWS news, HN comments, ECB rate. Their round-0 reads (2026-11-30) are used and marked as such.
- Unknown, not fail: Fast Search response format; the earlier API's end date; the pre-launch guide rows (OpenAI; Tavily credits per search; AWS allowance; other page-fetch prices; response fields). The 07-D5 hold stays until every row has a dated source.
- Native unit limit (100) is an assumption; native A is 120 characters. A spec is needed before the native unit runs.
- The round-0 gap on 06-F6 (€1,125) is resolved: the strategy states €837 to €1,524 and the arithmetic reproduces.
- Outside this round's change, not traced: 06-F3 says "nobody compares built-in model search with a dedicated search API on cost per 1,000". An absolute claim about rivals; name the channels checked or soften it at the next strategy pass.
- RV3 items (privacy URL, consent text, ad label) are to_confirm and do not make the verdict rework on their own.
- Verifier changed no run file except its own three outputs.

## Sources

Fetched this round (2026-11-30):

1. S18 Perplexity docs, Changelog, https://docs.perplexity.ai/docs/resources/changelog.md (Nov 2026 entries; fetch-tool summary)
2. S2 Anthropic docs, Web search tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool (re-read)
3. S6 Parallel, Perplexity Search API vs Parallel Search API, https://parallel.ai/articles/perplexity-search-api-vs-parallel-search-api (2026-11-22, vendor; re-read; allowance found)

Carried from round 0 (read 2026-11-30):

4. S1 Perplexity docs, Pricing, https://docs.perplexity.ai/docs/getting-started/pricing.md
5. S3 Google AI Studio docs, Grounding with Google Search, https://aistudio.google.com/docs/google-search
6. S4 Tavily pricing, https://www.tavily.com/pricing
7. S5 Exa pricing, https://exa.ai/pricing
8. S7 Let's Data Science, AgentCore Web Search GA, https://letsdatascience.com/news/amazon-bedrock-agentcore-web-search-api-reaches-general-avai-c9deadc2 (2026-11-10)
9. S8 Stackmatix, Reddit Ads minimum spend, https://www.stackmatix.com/blog/reddit-ads-minimum-spend (2026-03-09)
10. S9 TLDR advertise, AI engineers audience, https://advertise.tldr.tech/audiences/ai-engineers/
11. S10 ECB euro reference rate, US dollar, https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html (2026-11-30)
12. S16 Hacker News comments via Algolia, query tavily, https://hn.algolia.com/api/v1/search?query=tavily&tags=comment&hitsPerPage=15 (2026-11-14; quoted in 04-market buyer_language)
13. S17 OpenAI web search guide, https://developers.openai.com/api/docs/guides/tools-web-search (from 01-competitors; not re-opened)

Internal:

14. S11 companies/perplexity/brand.md (P2, P7–P10, P13, P14, P16, P18, P23–P25; CTA patterns)
15. S12 companies/perplexity/inputs.md (§5 law and RV3 rows; §6 offers)
16. S13 This run, 07-copy.json and 07-copy.md (round 2 copy)
17. S14 This run, 06-strategy.json (message, message_why, hook, offer, to_confirm, 06-F6, 06-D14)
18. S15 This run, 01-competitors, 04-market, 05-brand JSON (research spot-check and reused quotes)
