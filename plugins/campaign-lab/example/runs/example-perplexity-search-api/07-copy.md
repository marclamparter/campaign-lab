# 07 Copy: Perplexity Search API, "Free allowance first"

- **Step:** 07-copy
- **Agent:** copywriter
- **Run:** runs/example-perplexity-search-api
- **Written:** 2026-11-30T22:45:00+01:00
- **Status:** complete
- **Round:** 3 (checkpoint 3 note and the verifier's remaining fails only)
- **Language:** US English (inputs §5, confirmed at checkpoint 1); no second market language

## Summary

- Round 3: native A is now 97 characters: "Search/1K: Anthropic $10 plus tokens; Gemini $14 after 5K free/mo; Perplexity $5, Fast Search $1." The Hacker News reply says "each option's allowance where it has one". "Same response format" is cut everywhere. Parallel's free allowance is filled. The guide stays ungated (user's choice at checkpoint 3).
- The A/B test changes only the hook. Both hooks are statements of about the same length. A (124 characters) leads on price per 1,000, like for like: "Web search per 1,000: Anthropic $10 plus tokens; Gemini $14 after 5,000 free a month; Perplexity $5, or $1 with Fast Search." B (113 characters) leads on the comparison and gives no Perplexity price: "Free search tiers run out. See what web search for agents costs after them, for eight options with dated sources." The body, CTA and landing page are the same in both.
- Hook A names Anthropic and Gemini where the strategy said "built-in model search". Only those two prices are sourced ($10 per 1,000 searches plus tokens; $14 per 1,000 after 5,000 free a month). OpenAI and xAI have no sourced price, so the unnamed line would claim more than the sources show (FTC Act) [S10][S11].
- The landing page is the ungated guide "What web search for agents costs after the free tier" (to create). It has 8 sections and covers 8 options: the free allowance where the option has one, then the price per 1,000. Perplexity's row shows a one-off sign-up credit (amount not published) and no monthly allowance. Anthropic's allowance reads "none listed (checked 2026-11-30)". Its CTA is "Get your API key".
- Several guide rows have no dated source in any run file: OpenAI's price and allowance, AWS's free allowance (Parallel's is filled in round 3), and Tavily's credits per search. They are `[NEED]`. Both paid variants promise all eight rows, so no send or native unit goes live until every row has a dated source.
- The SEO copy (keywords, five titles, five metas, guide H1 and intro) comes from 06b-seo. "Sonar" appears only on the migration page. "Cheapest" is a target keyword and never appears in the copy.
- The organic drafts are a Reddit reply and a Hacker News reply, written for a developer-relations engineer. Each states the affiliation in its first sentence and promises no sign-up credit.

## Test variable and hypothesis

- **Variable:** hook (06-strategy `ab_test.variable`). It changes in the newsletter title and the native unit text. Everything else stays the same: the newsletter body, CTA, image placeholder and landing page.
- **Hypothesis:** among US AI engineers on TLDR AI (alternate sends) and a native developer network (paired units), hook A gets a lower cost per API sign-up than hook B. A's sign-up-to-credit-purchase rate is no lower than B's. The read is 7 days after each send and on the native network's 7-day rolling figure. If volume is too small to call by day 56, the result is directional only (playbook §5).
- **Why these two (hook_why):** one Hacker News commenter (2026-11-14) called $5 per 1K closer to average; another named rivals' free monthly searches [S17]. A therefore sets each vendor's price per 1,000 side by side, Perplexity's $5 standard next to its $1 Fast Search (P7, P23). B tests whether the neutral free-tier comparison alone gets cheaper sign-ups (06-D11, 06a-F2).
- **Form:** both hooks are statements of similar length (124 vs 113) and differ in angle only, a preference on record from earlier checkpoints.

## Variant A (price per 1,000, like for like)

| Field | Text | Characters |
|---|---|---|
| Newsletter title (TLDR AI; The Rundown AI or The Neuron) | Web search per 1,000: Anthropic $10 plus tokens; Gemini $14 after 5,000 free a month; Perplexity $5, or $1 with Fast Search. | 124 |
| Newsletter body (shared) | Many web search options for agents include a free monthly allowance, then bill by usage. Our guide shows the allowance and the price per 1,000 after it for eight options, from model vendors' built-in search to dedicated search APIs, each with its source and the date we checked it. The Perplexity Search API is pay as you go, with search and page fetch on one API key. Get your API key. | 386 |
| Native unit text (daily.dev, EthicalAds or Carbon) | Search/1K: Anthropic $10 plus tokens; Gemini $14 after 5K free/mo; Perplexity $5, Fast Search $1. | 97 |
| CTA | Get your API key | 16 |
| Ad label | [NEED: ad label] (inputs §5, to confirm) | |

## Variant B (free-tier comparison)

| Field | Text | Characters |
|---|---|---|
| Newsletter title | Free search tiers run out. See what web search for agents costs after them, for eight options with dated sources. | 113 |
| Newsletter body (shared) | same as A | 386 |
| Native unit text | Free search tiers run out. See what eight web search options cost after them, with dated sources. | 97 |
| CTA | Get your API key | 16 |
| Ad label | [NEED: ad label] | |

Limits: no newsletter or native network publishes a spec in any run file. `[NEED: TLDR AI, The Rundown AI / The Neuron sponsor spec]` and `[NEED: native network text limit]`. Both native units are under the 100 characters the user set at checkpoint 3 (A 97, B 97). Native A keeps the fair comparison: Anthropic's "plus tokens", Gemini's price after its free 5,000 a month, Perplexity's $5 next to its $1 Fast Search. Counts are by hand, so the verifier should recount.

## Landing page (the guide, ungated)

- **Headline:** What web search for agents costs after the free tier
- **Subheadline:** Free allowance where the option has one, then price per 1,000, for eight options: OpenAI, Anthropic and Gemini built-in search, Tavily, Exa, Parallel, Amazon Bedrock AgentCore Web Search and the Perplexity Search API. Each figure links to its source with the date we checked it.
- **Problem:** A free monthly allowance covers your first searches. After it, the price per 1,000 sets the bill. On the Gemini API, grounding with Google Search gives 5,000 free queries a month, then costs $14 per 1,000. On Anthropic's API, web search is $10 per 1,000 searches, plus tokens (checked 2026-11-30). [S11][S10]
- **Outcome:** The Perplexity Search API is $5 per 1,000 requests, or $1 per 1,000 with Fast Search, which uses a lower-latency search path. You are billed for each successful search request. Page fetch through the Context API is $1 per 1,000 fetched URLs, and failed URLs are free. Search and page fetch run on one API key, on prepaid credits, with no subscription. (P7, P23, P24, P25, P2, P16, P8)
- **Perplexity's free allowance, stated plainly:** Perplexity has no monthly allowance. Its row shows a one-off sign-up credit for some new accounts, amount not published, expiring after 60 days. (P9, S1)
- **Proof:** Start from the Quickstart, the Python SDK (`pip install perplexityai`) or one of 46 cookbook examples. (P13, P14)
- **Offer:** the full guide below, eight sections, free to read with no form. Each price links to the vendor's own page.
- **After the click:** Get your API key opens the API Console. Create your key, buy credits, then run your first search from the Quickstart.
- **Form fields:** none on the guide. The API Console sign-up is the only form.
- **Privacy and consent:** footer link "Privacy policy" [NEED: privacy policy URL] (inputs §5, to confirm, not blocking).
- **CTA:** Get your API key

"Free to read" refers to Perplexity's own guide page, which has no form. "failed URLs are free" is P25's own wording.

## Content offer (C1)

- **Title:** What web search for agents costs after the free tier
- **Format:** guide
- **Outline (8 sections):**
  1. How to read this guide: the free monthly allowance first, then the list price per 1,000 after it. Every figure links to the vendor's page with the date we checked it (first check 2026-11-30, refreshed monthly).
  2. Built-in search in model APIs. Anthropic: $10 per 1,000 searches, plus tokens; free allowance: none listed (checked 2026-11-30). Gemini API: 5,000 free grounded queries a month, then $14 per 1,000. OpenAI: [NEED: free allowance and price per 1,000, source URL and access date].
  3. Search APIs for agents. Tavily: 1,000 free credits a month, then $0.008 per credit [NEED: credits per search request]. Exa: $10 of free credit a month; Lite search $4 per 1,000. Parallel: up to $80 at signup, plus $5 every month (checked 2026-11-30), then $1 per 1,000 (Fast) and $5 per 1,000 (Basic). Amazon Bedrock AgentCore Web Search: $7 per 1,000 queries, generally available since 2026-11-10; free allowance [NEED].
  4. Perplexity Search API. No monthly allowance. Sign-up credit: one-off, amount not published (some new accounts; expires after 60 days). After that: $5 per 1,000 requests, or $1 with Fast Search, billed per successful request, pay as you go on prepaid credits with no subscription.
  5. Page fetch. Perplexity Context API: $1 per 1,000 fetched URLs, failed URLs free, on the same key as search. Other options: [NEED: page fetch or extract price per option, dated].
  6. What a month costs at 10,000, 100,000 and 1 million searches, past each free allowance. Each figure is worked from the list prices above, with the formula shown. Example at 100,000: Gemini API (100,000 − 5,000) × $14 / 1,000 = $1,330; Perplexity Search API $500 standard, $100 with Fast Search. Rows with a [NEED] stay blank until sourced.
  7. What each request returns. Built-in search answers with citations inside the model vendor's API (OpenAI: inline citations). A search API returns results for your own model to read. [NEED: response fields per option from their docs, dated]
  8. Get your API key. Create a key in the API Console, buy credits (the Stripe Projects route needs a $10 minimum first purchase; usage tiers start at $50 purchased), then make your first search call from the Quickstart or the Python SDK.
- **Gated:** no (ungated).
- **Why ungated (recommendation for checkpoint 3):** the lead is the API sign-up, which is already a form. A gate would put a second form in front of the one that counts. An open page can rank for its 14 keywords, earn backlinks to the price table and be submitted to Hacker News (06b-seo). It also matches Perplexity's self-serve pattern, since no gated asset was found (brand.md, CTA patterns). The user chose ungated for the earlier guide (ideas.md). **If gated instead** (work email): the run would get an email list for later nurture, which needs consent text and CAN-SPAM-compliant follow-up. Paid clicks would hit a form before "Get your API key", and the page could not rank or go on Hacker News. The sign-up count this test is judged on would likely drop.
- **Form fields:** none.
- **Lives at:** new landing page on perplexity.ai, proposed `/api-platform/web-search-cost-after-free-tier` [NEED: final URL]. Live by 2027-01-25.
- **Status:** to create (listed in needs).

## CTA buttons

- **Main:** Get your API key (lead = API sign-up with a key; Perplexity's own pattern is "Start building" to the console)
- **Option 1:** Create your API key
- **Option 2:** Get a Perplexity API key

## SEO copy (from 06b-seo)

**Keywords by page:**
- Guide: free web search api for llm; search api pricing per 1000 requests; cheapest web search api for llm (keyword only, never in copy); best web search api for llm; search api for ai agents; how to add web search to llm; perplexity api pricing (supporting)
- vs Tavily: tavily vs perplexity; perplexity api vs tavily
- vs Exa: exa vs perplexity api
- Built-in search: llm api with web search and citations; openai web search api alternative
- Migration: perplexity search api vs sonar; migrate from sonar

**Page titles:**

| Page | Title | Characters |
|---|---|---|
| Guide | What Web Search for Agents Costs After the Free Tier | 52 |
| vs Tavily | Perplexity Search API vs Tavily: Price and Setup Compared | 57 |
| vs Exa | Perplexity Search API vs Exa: Price and Setup Compared | 54 |
| Built-in search | Built-in LLM Web Search vs a Search API: Cost per 1,000 | 55 |
| Migration | Migrating from Sonar to the Perplexity Search API | 49 |

**Meta descriptions:**

| Page | Meta | Characters |
|---|---|---|
| Guide | Free allowance where the option has one, then price per 1,000, for 8 web search options: Perplexity, OpenAI, Anthropic, Gemini, Tavily, Exa, Parallel, AWS. | 155 |
| vs Tavily | Perplexity Search API vs Tavily: list prices, setup and API differences, with dated sources. $5 per 1,000 successful requests, pay as you go. | 141 |
| vs Exa | Perplexity Search API vs Exa: list prices, setup and API differences, with dated sources. $5 per 1,000 successful requests, pay as you go. | 138 |
| Built-in search | Free allowance where the option has one, then price per 1,000 web searches: OpenAI, Anthropic and Gemini against a dedicated search API. Sources dated. | 151 |
| Migration | Moving off Sonar? See how requests change, what replaces it on the Perplexity API Platform and what to test before you switch. | 126 |

Counts are 06b-seo's, except the guide and built-in metas (round 2, hand count; both under 160). The built-in-search page goes live only once OpenAI's row is sourced.

**Guide H1:** What web search for agents costs after the free tier

**Guide intro:** This guide covers eight web search options for agents: OpenAI, Anthropic and Gemini built-in search, Tavily, Exa, Parallel, Amazon Bedrock AgentCore Web Search and the Perplexity Search API. For each it lists the free allowance where the option has one, then the price per 1,000 requests. Every figure links to the vendor's own page with the date we checked it. Perplexity has no monthly allowance; its row shows a one-off sign-up credit for some new accounts, amount not published. Its prices are $5 per 1,000 requests, or $1 with Fast Search, and page fetch costs $1 per 1,000 URLs on the same key.

## Organic drafts (nothing is posted)

Written for one developer-relations engineer (06-D8 default; who can post is to confirm, inputs §8). The affiliation comes first. Prices are as checked on 2026-11-30.

**Reddit reply** (in a "which search API for my agent" thread):
> Disclosure: I work on the Perplexity API team. If free tiers are your first filter, these are the published ones I know of. The Gemini API gives 5,000 free grounded queries a month, then charges $14 per 1,000. Tavily gives 1,000 free credits a month, and Exa gives $10 of credit a month (all checked 2026-11-30). Perplexity hasn't published a sign-up credit amount, so I won't promise one. Our Search API is $5 per 1,000 requests, or $1 with Fast Search, and page fetch is $1 per 1,000 URLs on the same key. We put eight options in one table, each price linked to its source with the check date: [link to guide]. If you share your expected searches per month, I can work out the cost on each.

**Hacker News reply** (in a thread comparing search APIs on price):
> I work on Perplexity's API team. $5 per 1K is our standard rate, and Parallel lists the same $1 and $5 tiers, so price alone won't settle it. Fast Search is $1 per 1K, and you're billed per successful request. On free tiers, we put each option's allowance where it has one, and the price after it, in one table of eight options, linked to each vendor's page with the date checked: [link to guide]. If a row reads differently on the vendor's page, say which and we'll fix it.

## Visual placeholders

- [VISUAL: native unit image, a cropped row of the guide's price table (free allowance | price per 1,000 after it), no competitor logos, size per network spec [NEED: daily.dev / EthicalAds / Carbon image size]]. Same image for A and B.
- [VISUAL: newsletter, text-only if the slot allows; otherwise the Perplexity API Platform logo, size per sponsor spec [NEED]]
- [VISUAL: guide hero, the eight-row table preview with "checked 2026-11-30" visible, 1200×630 for the page and the social card]
- [VISUAL: section 6, a bar chart of the monthly cost at 100,000 searches per option, drawn from the table only, blank bars for [NEED] rows]

## Claim map

| Claim | Location | Source |
|---|---|---|
| Anthropic web search $10 per 1,000 plus tokens (no free allowance implied) | A.title, A.native, landing.problem, offer.outline[1] | S10 (01-competitors S14) |
| Anthropic free allowance: none listed (checked 2026-11-30) | offer.outline[1] | S10 (verifier fetch, 07v-D3) |
| Gemini $14 per 1,000 after 5,000 free a month (no token charge stated) | A.title, A.native, landing.problem, offer.outline[1], offer.outline[5], organic.reddit | S11 (01-competitors S15) |
| Perplexity $5 per 1,000, or $1 with Fast Search (shown together) | A.title, A.native | P7, P23, S1 |
| Perplexity Fast Search $1 per 1,000 | landing.outcome, offer.outline[3], seo.guide_intro, organic | P23 |
| Search API $5 per 1,000 (successful) requests | landing.outcome, offer.outline[3], offer.outline[5], seo metas, seo.guide_intro, organic | P7 |
| Free allowance where the option has one, then price per 1,000, for eight options | landing.subheadline, landing.offer, seo meta (guide, built-in), seo.guide_intro, organic.hn | S11, S12, S13, S14 (allowances); S10 (Anthropic none listed); P9 |
| Perplexity: no monthly allowance; one-off sign-up credit, amount not published | landing (Perplexity's free allowance), offer.outline[3], seo.guide_intro | P9, S1 |
| Billed per successful request | landing.outcome, offer.outline[3], organic.hn | P24 |
| Fast Search uses a lower-latency search path ("same response format" cut, unsourced) | landing.outcome | S2 (changelog, 07v-F60), P23 |
| Parallel free allowance: up to $80 at signup, plus $5 every month (checked 2026-11-30) | offer.outline[2] | S14 (vendor page; 07-verify S6, 07v-F65) |
| Page fetch (Context API) $1 per 1,000 fetched URLs, failed URLs free | landing.outcome, offer.outline[4], seo.guide_intro, organic.reddit | P25 |
| Search and page fetch on one API key | body (A, B), landing.outcome, offer.outline[4] | P2, P25 |
| Pay as you go, no subscription, prepaid credits | body (A, B), landing.outcome, offer.outline[3], seo metas | P8, P16 |
| Many options include a free monthly allowance | body (A, B) | S11, S12, S13 (Gemini, Tavily, Exa); S17 buyer quote |
| Guide covers eight options, each with source and check date | body (A, B), B.title, B.native, landing.subheadline, seo meta, seo.guide_intro | offer.outline (own page; launches only when every row is sourced) |
| Sign-up credit: amount not published; some new accounts; 60-day expiry | landing, offer.outline[3], seo.guide_intro, organic.reddit | P9 |
| Tavily 1,000 free credits a month, $0.008 per credit | offer.outline[2], organic.reddit | S12 (01-competitors S28) |
| Exa $10 free credit a month, Lite $4 per 1,000 | offer.outline[2], organic.reddit | S13 (01-competitors S29) |
| Parallel $1 (Fast) and $5 (Basic) per 1,000, matching Perplexity's | offer.outline[2], organic.hn | S14 (01-competitors S32, vendor claim) |
| AWS AgentCore Web Search $7 per 1,000 queries, GA 2026-11-10 | offer.outline[2] | S15 (01-competitors S30) |
| OpenAI built-in search answers with inline citations | offer.outline[6] | S16 (01-competitors S13) |
| Cost at 100,000 searches: Gemini $1,330, Perplexity $500 / $100 | offer.outline[5] | arithmetic from S11, P7, P23 |
| Quickstart, Python SDK `pip install perplexityai`, 46 cookbook examples | landing.proof | P13, P14 |
| Get your API key opens the API Console; create key, buy credits, first call | landing.after, offer.outline[7] | S23 (API Platform page "Start building", brand.md offers) |
| Stripe Projects $10 minimum first purchase; usage tiers from $50 | offer.outline[7] | P16, P10 |
| Prices refreshed monthly | offer.outline[0] | S19 (06-strategy to_confirm: a plan, to confirm) |
| OpenAI price and allowance; AWS allowance; Tavily credits per search; other page-fetch prices; response fields | offer.outline[1], [2], [4], [6] | [NEED] |

## Changes after checkpoint 3 and verifier (round 3)

Only the checkpoint 3 note and the verifier's remaining fails and unknowns were changed. Everything else is as in round 2. The guide stays ungated (user's choice).

| Source of change | Was | Now | Fix |
|---|---|---|---|
| Checkpoint 3 note: native A under 100 | Search per 1,000: Anthropic $10 plus tokens; Gemini $14 after 5,000 free a month; Perplexity $5, or $1 with Fast Search. (120) | Search/1K: Anthropic $10 plus tokens; Gemini $14 after 5K free/mo; Perplexity $5, Fast Search $1. (97) | Same facts, like for like: "plus tokens" kept, $5 next to $1. Abbreviations "/1K", "5K", "/mo" as the user allowed. |
| 07v-D4 / R24, HN reply | each of eight options' monthly allowance and the price after it | each option's allowance where it has one, and the price after it, in one table of eight options | No allowance implied for Perplexity or Anthropic. |
| 07v-D5 / R7, Fast Search format | "same response format" in landing.outcome, offer.outline[6], HN reply | Cut in all three. landing.outcome keeps "uses a lower-latency search path" (changelog, 07v-F60) | The format line is unsourced. |
| 07v-F65, Parallel row | free allowance [NEED] | up to $80 at signup, plus $5 every month (checked 2026-11-30) | Parallel's page (07-verify S6 = S14 here). |

Not touched: 07v-F67 (06-strategy message and offer) is the strategist's file.

## Changes after verifier (round 2)

Only the verifier's round-1 fails were changed (07-verify fixes 1-3). Body, CTA, variant B, landing headline, offer and organic drafts are unchanged.

| Verifier row | Was | Now | Fix |
|---|---|---|---|
| 07v-F28 hook A (118) | Past the free tier, Anthropic and Gemini web search list at $10-$14 per 1,000. Perplexity Fast Search is $1 per 1,000. | Web search per 1,000: Anthropic $10 plus tokens; Gemini $14 after 5,000 free a month; Perplexity $5, or $1 with Fast Search. (124) | No Anthropic free tier implied; "plus tokens" for Anthropic only; Perplexity's $5 standard next to $1 Fast (FTC Act, like for like). "Per 1,000" is said once up front to keep the length; the facts match the verifier's wording. |
| 07v-F28 native A (99) | Past free tiers, Anthropic and Gemini search list at $10-$14 per 1,000. Perplexity Fast Search: $1. | Search per 1,000: Anthropic $10 plus tokens; Gemini $14 after 5,000 free a month; Perplexity $5, or $1 with Fast Search. (120) | Same as hook A. Now over the assumed 100 (no network spec). |
| 07v-F29 landing subheadline, guide meta, guide intro, built-in meta | "Free monthly allowance, then price per 1,000" for all eight; "Free tier included" | "Free allowance where the option has one, then price per 1,000"; "Free tier included" dropped. Guide meta 155, built-in meta 151 | Perplexity has no monthly allowance; Anthropic lists none. The landing offer line got the same wording. |
| 07v-F29 Perplexity's row | "has not published a sign-up credit amount, so its row shows none" | No monthly allowance; one-off sign-up credit for some new accounts, amount not published, 60-day expiry | P9, S1 |
| 07v-D3 Anthropic allowance row | free allowance [NEED] | free allowance: none listed (checked 2026-11-30) | S10, verifier fetch |
| 07v-F31 hook_why | Buyers call $5 "closer to average" and compare free monthly searches first | One Hacker News commenter (2026-11-14) called $5 per 1K closer to average; another named rivals' free monthly searches. | Two comments, no general claim (07-F5 reworded too). |

Kept: the pre-launch hold (07-D5) for the rows still without a dated source. Not touched: 07v-F32 (Gemini "plus tokens" in 06-strategy) is the strategist's file; the copy never put "plus tokens" on Gemini.

## Gaps

- 06-strategy message and offer still say "each of eight options' free allowance" (07v-F67). That is the strategist's file, not changed here.
- `[NEED: OpenAI web search free allowance and price per 1,000, source URL and access date]`. The run files have only its citation behaviour (S16).
- `[NEED: free allowance of Amazon Bedrock AgentCore Web Search]` (Parallel filled in round 3) and `[NEED: Tavily credits per basic search request]`. The guide promises eight rows in both variants, so no send goes out before they are filled. Re-check every price before launch, since allowances change often (06-strategy to_confirm).
- `[NEED: page fetch or extract price per option]` and `[NEED: response fields per option from their docs]` for sections 5 and 7.
- `[NEED: TLDR AI and second-newsletter sponsor spec]` and `[NEED: native network text and image spec]`. The counts above are by hand.
- `[NEED: privacy policy URL]` and `[NEED: ad label]`. Both are in inputs §5 as "to confirm, not blocking" and go to to_confirm (RV3). The guide has no form, so no consent text is needed.
- Hook A now shows Perplexity's $5 standard next to the $1 Fast Search, on the same per-1,000 basis as Anthropic and Gemini (round 2). Built-in search returns a model answer while a search API returns results, and section 7 of the guide says so.
- Idea bank, banked hooks considered: "Web search for your agent: $5 per 1,000 requests, pay as you go" was not used, because buyers call $5 average (06a-F1) and the strategy does not name it. "Campaign sign-up credit" was not used, because the amount is not published (P9). The MCP-server hook was not used, because that is product work.
- Who can post (inputs §8) is unknown, so the organic drafts assume the developer-relations engineer default (06-D8).
- 06-strategy.md and 05-brand.json were not re-read. The strategy JSON and brand.md hold the same content.

## Sources

1. S1 Perplexity docs, Pricing (P7, P23, P24), https://docs.perplexity.ai/docs/getting-started/pricing.md, undated, accessed 2026-11-30
2. S2 Perplexity docs, Changelog (P9, P23, P25), https://docs.perplexity.ai/docs/resources/changelog.md, Nov 2026, accessed 2026-11-30
3. S3 Perplexity docs home (P2), https://docs.perplexity.ai/home, undated, accessed 2026-11-30
4. S4 Perplexity docs, Quickstart (P8), https://docs.perplexity.ai/docs/getting-started/quickstart, undated, accessed 2026-11-30
5. S5 Perplexity docs, Stripe Projects (P16), https://docs.perplexity.ai/docs/getting-started/integrations/stripe-projects.md, undated, accessed 2026-11-30
6. S6 Perplexity docs, Rate limits and usage tiers (P10), https://docs.perplexity.ai/docs/admin/rate-limits-usage-tiers.md, undated, accessed 2026-11-30
7. S7 Perplexity docs, Cookbook (P13), https://docs.perplexity.ai/docs/cookbook/index.md, undated, accessed 2026-11-30
8. S8 perplexity-py repository (P14), https://github.com/perplexityai/perplexity-py, undated, accessed 2026-11-30
9. S9 Perplexity docs, Migrate from Sonar overview (P18), https://docs.perplexity.ai/docs/agent-api/migrate-from-sonar/overview.md, undated, accessed 2026-11-30
10. S10 Anthropic web search tool docs, https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool, undated, accessed 2026-11-30
11. S11 Gemini grounding with Google Search, https://aistudio.google.com/docs/google-search, undated, accessed 2026-11-30
12. S12 Tavily pricing, https://www.tavily.com/pricing, undated, accessed 2026-11-30
13. S13 Exa pricing, https://exa.ai/pricing, undated, accessed 2026-11-30
14. S14 Parallel, Perplexity Search API vs Parallel Search API, https://parallel.ai/articles/perplexity-search-api-vs-parallel-search-api, 2026-11-22, accessed 2026-11-30
15. S15 Let's Data Science, Amazon Bedrock AgentCore Web Search API reaches general availability, https://letsdatascience.com/news/amazon-bedrock-agentcore-web-search-api-reaches-general-avai-c9deadc2, 2026-11-10, accessed 2026-11-30
16. S16 OpenAI web search guide, https://developers.openai.com/api/docs/guides/tools-web-search, undated, accessed 2026-11-30
17. S17 Hacker News comments via Algolia, query tavily, https://hn.algolia.com/api/v1/search?query=tavily&tags=comment&hitsPerPage=15, 2026-11-14, accessed 2026-11-30
18. S18 companies/perplexity/brand.md (proof points P1–P25, offers, CTA patterns), internal, 2026-11-30
19. S19 This run, 06-strategy.json (ab_test, offer, to_confirm, organic), internal, 2026-11-30
20. S20 This run, 06b-seo.json (keywords, titles, metas), internal, 2026-11-30
21. S21 This run, 06a-challenge.json (bolder-1), internal, 2026-11-30
22. S22 earlier internal run (07-copy.json, format and verified wording reference), internal, 2026-11-30
23. S23 Perplexity API Platform page ("Start building", API Console), https://www.perplexity.ai/api-platform, undated, accessed 2026-11-30
24. S24 Hacker News, Show HN guidelines (via 06b-seo), https://news.ycombinator.com/showhn.html, undated, accessed 2026-11-30
