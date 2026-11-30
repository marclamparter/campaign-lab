# 07 Verify: Perplexity Search API, "Free allowance first"

- **Step:** 07-verify
- **Agent:** verifier
- **Run:** runs/example-perplexity-search-api
- **Written:** 2026-11-30T21:00:00+01:00
- **Status:** complete
- **Round:** 1 (full round, scope all)
- **Fetches used:** 10 (quick-run cap)

## Summary

- **Verdict: needs rework.** Claims traced: 37. Pass 24, fail 4, unknown 9. Rules: 13 pass, 2 fail, 4 unknown. Research spot-checks: 2 pass, 1 fail (a research figure, not a copy claim).
- **Hook A and native A are not a fair comparison as written (FTC Act).** They set Perplexity's $1 Fast Search against Anthropic's and Gemini's standard rates, leave out Perplexity's $5 standard, drop Anthropic's "plus tokens" and imply an Anthropic free tier that its docs do not show. Fix in row 28.
- **Free-tier claim for Perplexity (fail).** The landing subheadline, the guide meta and the guide intro say all eight options have a free monthly allowance. Perplexity has none: a one-off sign-up credit, amount not published, 60 days (P9).
- **Buyer claim overstated (fail).** "Buyers compare free allowances first and call $5 average" (hook_why, message_why) rests on one Hacker News comment for the $5 point and one for rivals' free searches.
- **Pre-launch rows.** The copy as written does claim the eight sourced rows (body A and B, B headline and native, landing subheadline, guide metas and intro, organic replies). Five rows have no dated source: OpenAI allowance and price; Anthropic, Parallel and AWS allowances; Tavily credits per search. Other page-fetch prices and response fields are also blank. They are unknown, not fail, and the copy's hold (07-D5) must stay until they are filled. Anthropic's docs list no free allowance, so its row must read "none listed" with a date, not stay blank.
- **Brief questions answered:**
  - Fair comparison (Fast Search vs competitors' standard): no as written. Fair once Perplexity's $5 standard sits beside its $1 Fast tier and the Anthropic "plus tokens" is stated.
  - "Cheapest" or free-tier claim: no "cheapest" in ads, guide or titles (keyword only). A free-tier claim for Perplexity is made in the subheadline and metas: fail.
  - Character limits: recounted by hand, the copywriter's counts match (headline A 118, B 113; native A 99, B 97; body 386; CTA 16). Newsletter and native limits are not sourced (unknown).
  - CAN-SPAM: unknown. Sponsor copy runs in a publisher's email; the ad label is [NEED].
  - US state privacy: pass for the copy (no form on the guide; UTM tracking is a strategy to_confirm).
- **[NEED] items** (privacy URL, consent text, ad label) are to_confirm per RV3. They do not make the verdict rework on their own.
- **Verified prices:** Perplexity Standard $5 and Fast $1 per 1K successful requests, Context API $1 per 1,000 URLs (failed free); Anthropic $10 per 1,000 searches plus tokens; Gemini $14 per 1,000 after 5,000 free a month (Gemini 3 and newer); Tavily 1,000 credits a month, $0.008 per credit; Exa $10 free a month, Lite $4 per 1,000; Parallel $1 and $5 (vendor claim, matches Perplexity); AWS AgentCore $7 per 1,000 queries, GA 2026-11-10.

## Fixes (one line each, for the copywriter)

1. **Hook A and native A (row 28):** drop "past the free tier" for Anthropic, write "Anthropic $10 per 1,000 plus tokens", and state Perplexity as "$5 per 1,000, or $1 with Fast Search" in both A fields. B unchanged.
2. **Subheadline, guide meta, guide intro, built-in meta (row 29):** "free allowance where the option has one, then price per 1,000"; drop "Free tier included" from the built-in meta.
3. **hook_why and message_why (row 31):** "One Hacker News commenter (2026-11-14) called $5 per 1K closer to average; another named rivals' free monthly searches."
4. **Strategy message and hook (row 32):** "Anthropic $10 per 1,000 searches plus tokens; Gemini $14 per 1,000 after 5,000 free a month."

## To create (not fails)

- Guide "What web search for agents costs after the free tier": ungated landing page, proposed URL [NEED], live by 2027-01-25.
- Comparison pages vs Tavily and vs Exa; built-in search cost page; migration page (06b-seo).

## Claim trace

Every item in 07-copy.json `claims` and every `offer.*` claim is listed with the same text. Strategy `message`, `message_why` and copy `hook_why` / `cta_why` are traced too.

| # | Claim | Location | Source | Result | Reason | Fix |
|---|---|---|---|---|---|---|
| 1 | Anthropic $10 per 1,000 searches plus tokens; Gemini 5,000 free a month then $14 per 1,000 | offer.outline[1]; landing.problem | S2, S3 | pass | Docs: $10 USD per 1,000 searches plus standard token costs; Gemini $14 per 1,000 search requests, 5,000 free a month (Gemini 3+) | Optional: name "Gemini 3 and newer" |
| 2 | Gemini API 5,000 free queries a month, then $14 per 1,000 | landing.problem; organic.reddit | S3 | pass | As row 1 | |
| 3 | Perplexity Fast Search $1 per 1,000 requests | A.headline, A.native, landing.outcome, offer.outline[3], seo.guide_intro, organic.reddit | S1; S11 (P23) | pass | Pricing page $1.00 (search_type fast). The comparison it sits in fails (row 28) | |
| 4 | Perplexity standard $5 per 1,000 successful requests | landing.outcome, offer.outline[3], seo.meta, organic | S1; S11 (P7) | pass | Pricing page $5.00 | |
| 5 | Billed per successful search request | landing.outcome, offer.outline[3], organic.hn | S1; S11 (P24) | pass | "Search API charges for each successful POST /search request" | |
| 6 | Context API $1 per 1,000 fetched URLs, failed URLs free, same key | offer.outline[4], landing.outcome, seo.guide_intro, organic.reddit | S1; S11 (P25, P2) | pass | Pricing page $1.00 per 1,000 fetched URLs; failed URLs free; no date on page | |
| 7 | Fast Search keeps the same response format at lower latency | landing.outcome, offer.outline[6], organic.hn | S11 (P23) | unknown | Price confirmed; format and latency wording not in fetched text (P23 quote covers price) | Cite changelog for format and latency, or cut "at lower latency" |
| 8 | Many web search options include a free monthly allowance, then bill by usage | A.body, B.body | S3, S4, S5 | pass | Gemini, Tavily, Exa verified; "many" rests on three rows, not a superlative | |
| 9 | Guide shows eight options, each with its source and check date | A.body, B.body, B.headline, B.native, landing.subheadline, seo.meta, seo.guide_intro, organic.reddit, organic.hn | offer.outline (07-D5) | unknown | Pre-launch. Claimed as written; five rows unsourced | Hold every send, the landing page and the replies until all eight rows are dated |
| 10 | Pay as you go, prepaid credits, no subscription | A.body, B.body, landing.outcome, seo.meta | S11 (P8, P16) | pass | "You do not need a subscription." | |
| 11 | Search and page fetch on one API key | A.body, B.body, landing.outcome, offer.outline[4] | S11 (P2); S1 | pass | Seven APIs, one key (P2) | |
| 12 | Sign-up credit amount not published, some new accounts, 60-day expiry; $5 or $1 Fast; per successful request; prepaid, no subscription | offer.outline[3], landing, seo.guide_intro, organic.reddit | S11 (P9, P7, P23, P24, P8, P16); S1 | pass | No amount on pricing page; 60-day expiry per P9 | |
| 13 | Quickstart, Python SDK (pip install perplexityai), 46 cookbook examples | landing.proof | S11 (P13, P14) | pass | Brand file, seen 2026-11-30; not re-opened this run | |
| 14 | Get your API key opens the API Console; create key, buy credits, first call | landing.after, offer.outline[7] | S11 (P16, CTA "Start building") | pass | Brand CTA links to console; prepaid per P16 | |
| 15 | Free monthly allowance first, then list price per 1,000; every figure linked with check date; refreshed monthly | offer.outline[0] | S14 (to_confirm) | unknown | Monthly refresh is a commitment; no owner named | Name who refreshes monthly, or drop "refreshed monthly" |
| 16 | Anthropic free allowance; OpenAI free allowance and price | offer.outline[1] | [NEED]; S2 | unknown | Pre-launch. Anthropic docs list none; OpenAI unsourced | Source OpenAI (URL, date); write Anthropic as "no free allowance listed", dated |
| 17 | Tavily 1,000 free credits a month, $0.008 per credit | offer.outline[2], organic.reddit | S4 | pass | Pricing page: 1,000 credits per month; $0.008 per credit | |
| 18 | Exa $10 free credit a month; Lite $4 per 1,000 | offer.outline[2], organic.reddit | S5 | pass | Free balance resets to $10 monthly; Lite $4 per 1,000 | |
| 19 | Parallel $1 (Fast) and $5 (Basic) per 1,000 | offer.outline[2], organic.hn | S6 | pass | Vendor page (2026-11-22): $1 Turbo or Fast, $5 Basic or Advanced; vendor claim | |
| 20 | AWS AgentCore Web Search $7 per 1,000 queries, GA 2026-11-10 | offer.outline[2] | S7 | pass | News report; AWS page not opened | Optional: cite AWS's own page |
| 21 | Tavily credits per search; Parallel and AWS free allowances | offer.outline[2] | [NEED]; S4; S7 | unknown | Pre-launch. Tavily: "Not on page"; AWS: "Not on page"; Parallel not checked | Source each, or write "no free allowance listed" |
| 22 | Other options' page fetch prices | offer.outline[4] | [NEED] | unknown | Pre-launch, no source | Source per option, dated |
| 23 | At 100,000 searches: Gemini $1,330; Perplexity $500 standard, $100 Fast Search | offer.outline[5] | S3; S1; S11 (P7, P23) | pass | (100,000 − 5,000) × $14 / 1,000 = $1,330; 100,000 × $5 / 1,000 = $500; × $1 / 1,000 = $100 | |
| 24 | Built-in search answers with citations (OpenAI inline citations); search API returns results; Fast Search same response format | offer.outline[6] | S17 (not re-opened); S11 (P23) | unknown | OpenAI citation from earlier read; Fast format per row 7 | Re-open OpenAI guide before launch; cite Fast format |
| 25 | Response fields per option | offer.outline[6] | [NEED] | unknown | Pre-launch, no source | Source per option, dated |
| 26 | API Console key, Stripe Projects $10 minimum first purchase, usage tiers from $50, Quickstart, Python SDK | offer.outline[7] | S11 (P16, P10, P13, P14) | pass | P16 ($10 minimum); P10 (Tier 1 from $50) | |
| 27 | Sonar Chat Completions support ended 27 Sep 2026 | seo.migration | S11 (P18) | pass | Brand P18 (constraint); meta does not state the date; docs wording differs on sync requests | |
| 28 | Hook A: "Past the free tier, Anthropic and Gemini web search list at $10-$14 per 1,000. Perplexity Fast Search is $1 per 1,000." Native A: "Past free tiers, Anthropic and Gemini search list at $10-$14 per 1,000. Perplexity Fast Search: $1." | A.headline, A.native | S2, S3, S1 | **fail** | (1) "Past the free tier" implies an Anthropic free allowance; none in its docs. (2) "Plus tokens" dropped. (3) $1 Fast tier against competitors' standard rates; $5 standard absent. Overstates the gap (FTC Act s.5) | Both A fields: drop "past the free tier" for Anthropic; "Anthropic $10 per 1,000 plus tokens"; Perplexity "$5 per 1,000, or $1 with Fast Search" |
| 29 | Subheadline and metas: "Free monthly allowance, then price per 1,000, for eight options" (incl. Perplexity); "Free tier included" (built-in meta); guide intro "free monthly allowance of eight web search options" | landing.subheadline, seo.meta (guide, built-in), seo.guide_intro | S11 (P9); S1; S2; S3 | **fail** | Perplexity has no monthly allowance; the line gives all eight one. "Free tier included" unsourced for Anthropic | "Free allowance where the option has one, then price per 1,000"; drop "Free tier included" |
| 30 | Free search tiers run out | B.headline, B.native | S3, S4, S5 | pass | Monthly caps verified | |
| 31 | Buyers compare free monthly allowances first and call $5 per 1,000 average | 07-copy.data.hook_why; 06-strategy.data.message_why; 07-F5 | S16 (HN, 2026-11-14) | **fail** | Overstated: one comment calls $5 "closer to average"; another names rivals' free searches. Neither shows buyers compare allowances first in general | "One Hacker News commenter (2026-11-14) called $5 per 1K closer to average; another named rivals' free monthly searches." |
| 32 | Built-in model search lists at $10-$14 per 1,000 plus tokens (Gemini after 5,000 free a month) | 06-strategy.data.message; 06-strategy.data.hook | S2, S3 | **fail** | Gemini priced per search request; no token charge stated; "plus tokens" is Anthropic's | "Anthropic $10 per 1,000 searches plus tokens; Gemini $14 per 1,000 after 5,000 free a month." |
| 33 | Perplexity Search API $1 per 1,000 with Fast Search ($5 standard); page fetch $1 per 1,000 URLs; one key; pay as you go | 06-strategy.data.message | S1; S11 | pass | Each price verified; $5 stated next to $1 | |
| 34 | The guide shows each option's free allowance and price, sourced and dated | 06-strategy.data.message | S14 | unknown | Pre-launch, as row 9 | As row 9 |
| 35 | Free monthly search allowances run out once an agent is in real use | 06-strategy.data.message | S3, S4, S5 | pass | Generic; monthly caps verified | |
| 36 | Start building pattern ("in line with Perplexity's self-serve Start building pattern") | 07-copy.data.cta_why | S11 (CTA patterns) | pass | Brand CTA list | |
| 37 | No "cheapest" claim, since Parallel matches $1 | 06-strategy.data.message_why | S6 | pass | Parallel: list prices match at $1 and $5 | |

Also traced (no separate row needed): "Perplexity has not published a sign-up credit amount" in the landing "Perplexity's free allowance" row: pass (row 12). Reddit and HN replies: their prices map to rows 4, 5, 6, 17, 18, 19; the "same response format" line maps to row 7; "Get your API key" and the sign-up credit line map to rows 12 and 14.

## Brand fit

- **Tone:** matches the brand file: confident, technical, short declarative sentences, no hype, no exclamation marks, no customer quotes, no benchmark claims (P4, P5 dated and not used).
- **Address:** informal "you" throughout, developer to developer, as the brand file requires.
- **Vocabulary:** "Perplexity Search API", "Fast Search", "pay as you go", "one API key" match the brand terms. The earlier API is named only on the migration page (P18).
- **Note, not a fail:** "Get your API key" is not in the brand's CTA examples (the console CTA is "Start building"). The strategy chose it; it is consistent with the self-serve pattern.

## Rules check

| Rule | Result | Note |
|---|---|---|
| One CTA per asset | pass | Ads and landing end on "Get your API key"; the Reddit reply also asks for expected searches (conversational, not an ad) |
| A and B differ only in the test variable | pass | Headline and native line only; body, CTA, landing identical |
| Character counts (recount) | pass | Headline A 118, B 113 (cl-check limit 140); native A 99, B 97; body 386; CTA 16; titles 52, 55, 49 (57, 54 from 06b); metas 138, 141. All match |
| Platform limits for newsletter and native | unknown | No spec in any run file; 100-character native limit is an assumption |
| Consent line on the form | pass | No form on the guide; the Console sign-up is Perplexity's own. Privacy URL and consent text are to_confirm (RV3) |
| Ad label | unknown | [NEED]; to_confirm (RV3), not a fail |
| No misleading claims or unfair comparisons (FTC Act) | **fail** | Hook A and native A (row 28) |
| No "cheapest" claim | pass | Keyword only (06b) |
| No free-tier claim for Perplexity | **fail** | Rows 29 (subheadline, metas, intro) |
| Superlatives need proof | pass | No "best" or "fastest" in copy; "best web search api" is a keyword only |
| CAN-SPAM (sponsor newsletter copy) | unknown | Sponsor copy sits in a publisher's email; ad identification, postal address and opt-out are the sponsor's and publisher's; ad label [NEED] |
| US state privacy laws | pass | Copy collects no personal data; UTM and conversion tracking are a strategy to_confirm |
| Endorsement and affiliation disclosure (organic replies) | pass | Both replies open "I work on the Perplexity API team" |
| Platform rules (Reddit, Hacker News) | unknown | Subreddit rules not read (RV1); nothing is posted; manual check first |
| Brand fit (tone, address, vocabulary) | pass | See Brand fit |
| Earlier API not sold as current (P18) | pass | "Sonar" only on the migration page and in keywords |
| Dated benchmarks not used | pass | None in copy |
| Copy language US English | pass | Matches inputs §5 |
| Content offer: gating and status | pass | Ungated, no form fields; status "to create"; lives_at marked proposed |

## Research spot-check (3 of 01–05)

| File | Claim | Source | Result | Note |
|---|---|---|---|---|
| 04-market | Reddit Ads learning budget $50–$150 a day for 7 days; 50+ conversions a week (04-F3) | S8 (Stackmatix, 2026-03-09) | pass | Page: "Ideal starting budget: $50-$150/day for 7 days"; "typically requires 50+ conversions per week". Third-party blog, not Reddit's own page |
| 04-market | TLDR AI 1.15M subscribers, 47% open; price unpublished (04-F8) | S9 | **fail** | 47% open and no published price confirmed. Page shows 1.2M (body) and 1.1M (menu); 1.15M is not on the page. Researcher to cite 1.1M–1.2M. Not a copy claim |
| 04-market | EUR/USD 1.0894, ECB reference rate, 2026-11-30 (04-F1) | S10 | pass | ECB page: 1.0894, 30 November 2026 |

## Gaps

- Fetch cap reached (10). Not re-opened: OpenAI web search guide (S17), Perplexity changelog wording for Fast Search format and latency, the Console sign-up (gated), Reddit subreddit rules.
- Pre-launch rows (unknown, not fail): OpenAI allowance and price; Anthropic, Parallel, AWS allowances; Tavily credits per search; other page-fetch prices; response fields per option. The copy claims them as written; sends hold until filled (07-D5).
- RV3 items ([NEED] privacy URL, consent text, ad label) are to_confirm, not rework. Newsletter and native specs are unknown.
- Outside the copy trace: 06-strategy 06-F6 gives "about €1,125 per MQL at mid values". The run's own inputs do not reproduce it (midpoints give roughly €840 to €1,500 depending on the sign-up midpoint). The strategist or coordinator should recheck the arithmetic before checkpoint 3.
- 07-copy.evidence.json and 06a-challenge were not read; the trace used 07-copy.json and 07-copy.md. learnings.md is not on the verifier's list and was not read.
- The TLDR AI subscriber mismatch is a research fix for the market researcher; it does not touch the copy.
- Verifier changed no run file other than its own three outputs.

## Sources

Fetched by the verifier (2026-11-30):

1. S1 Perplexity docs, Pricing, https://docs.perplexity.ai/docs/getting-started/pricing.md (no date on page)
2. S2 Anthropic docs, Web search tool, https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool
3. S3 Google AI Studio docs, Grounding with Google Search, https://aistudio.google.com/docs/google-search
4. S4 Tavily pricing, https://www.tavily.com/pricing
5. S5 Exa pricing, https://exa.ai/pricing
6. S6 Parallel, Perplexity Search API vs Parallel Search API, https://parallel.ai/articles/perplexity-search-api-vs-parallel-search-api (2026-11-22, vendor)
7. S7 Let's Data Science, AgentCore Web Search API general availability, https://letsdatascience.com/news/amazon-bedrock-agentcore-web-search-api-reaches-general-avai-c9deadc2 (2026-11-10, news)
8. S8 Stackmatix, Reddit Ads minimum spend, https://www.stackmatix.com/blog/reddit-ads-minimum-spend (2026-03-09, third party)
9. S9 TLDR advertise, AI engineers audience, https://advertise.tldr.tech/audiences/ai-engineers/ (undated)
10. S10 ECB euro reference rate, US dollar, https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/eurofxref-graph-usd.en.html (2026-11-30)

Internal:

11. S11 companies/perplexity/brand.md (P2, P7–P10, P13, P14, P16, P18, P23–P25; CTA patterns)
12. S12 companies/perplexity/inputs.md (§5 law and RV3 rows; §6 offers)
13. S13 This run, 07-copy.json and 07-copy.md
14. S14 This run, 06-strategy.json and 06b-seo.json
15. S15 This run, 01-competitors, 04-market, 05-brand JSON
16. S16 Hacker News comments via Algolia (quoted in 04-market buyer_language; not fetched by verifier), 2026-11-14
17. S17 OpenAI web search guide, https://developers.openai.com/api/docs/guides/tools-web-search (from 01-competitors; not re-opened)
