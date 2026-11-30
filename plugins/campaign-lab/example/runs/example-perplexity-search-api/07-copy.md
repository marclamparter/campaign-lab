# 07 Copy: Perplexity Search API, US, mixed, Lead gen

- Step: 07-copy · Agent: copywriter · Run: runs/example-perplexity-search-api · Written: 2026-11-30T21:00+01:00 · Status: complete · Round 1 (rework after 07-verify), then checkpoint 3 edits, then checkpoint 4 edit (no paid X)
- Company: perplexity · Product: search-api (Perplexity Search API on the Perplexity API Platform) · Mode: mixed · Goal: Lead gen
- Language: US English, informal "you", no second language (inputs §5 default, 06-strategy to_confirm). Ad law: FTC Act (assumption).
- Note: Sonar was retired on 27 Sep 2026 (P18). In this copy the old name appears only in the migration guide's title, meta, H1 and keywords.

## Summary

- **Test:** hook only. A (price-led) "Give your agent web search at $5 per 1,000 successful requests." vs B (benefit-led comparison) "Tavily, Exa or OpenAI web search? Prices side by side, sourced and dated." Body, CTA and landing page are the same in TLDR AI and Reddit. Paid X was dropped at checkpoint 4: X is organic only.
- **Price wording:** every price line uses P7 as written: **$5 per 1,000 successful requests**. The copy makes no sign-up credit, benchmark or customer claim.
- **Offer:** the comparison guide (to create) is the landing page and ends on **Get your API key**. **Ungated, approved by the user at checkpoint 3.**
- **Guide outline:** 8 sections (price per 1,000 requests, what each response returns, speed, setup to first call, free credits, billing model, when to pick which, sources and dates), each covering the Perplexity Search API, Tavily, Exa and OpenAI web search. Where no run file has the fact, the section says [NEED].
- **Blocker for B:** no run file has a dated list price for Tavily, Exa or OpenAI web search. The guide's rows say [NEED], and variant B should not launch until they are filled.
- **SEO:** titles, metas (reworded to "successful requests"), H1s and intros for the guide, three comparison pages and the migration guide. The migration intro says when the Search API fits and when Perplexity's docs point to the Agent API.
- **Organic:** drafts for Reddit, Hacker News and X, written for a developer-relations engineer (role to confirm) who states the affiliation in the first line.

## Idea bank

`companies/perplexity/ideas.md` has no entries yet (first run). No banked hook was considered.

## Test variable and hypothesis

- **Variable:** hook (06-strategy `ab_test`). A leads with our price (63 characters). B leads with the benefit of the guide: the three alternatives named as the reader's own question, then prices side by side, sourced and dated (73 characters). Everything after the hook is identical.
- **Form note:** at checkpoint 3 the user chose B's wording (a question plus a short answer line) against A's statement. The hooks now differ in form as well as angle, so the result tells which hook as a whole sells better, not the angle alone.
- **Hypothesis (can lose):** on Reddit (two ads per ad set) and TLDR AI (alternate sends), price-led hook A gets a lower **cost per API sign-up** than benefit-led comparison hook B, and its sign-up-to-credit-purchase rate is no lower than B's (guardrail). The paid test runs on Reddit and TLDR AI only; X carries no paid ads (organic only, checkpoint 4). Volume will probably be too small to call a winner by day 56, so the result is directional.
- **Why these hooks (hook_why):** price is one of the clearest current, quotable product claims (P7), and developers type "cheapest web search api for llm" [S19]. B names the alternatives developers already compare ("tavily vs perplexity", 06b-F1) and promises what the guide delivers: prices side by side, each with a source and date.

## Variant A (price-led)

| Field | Text | Chars | Limit |
|---|---|---|---|
| Hook | Give your agent web search at $5 per 1,000 successful requests. | 63 | |
| Body (all channels) | The Perplexity Search API is pay as you go, with no subscription. One API key covers search, page fetch and agents. | 115 | |
| **TLDR AI** title | Give your agent web search at $5 per 1,000 successful requests. | 63 | [NEED: TLDR AI spec] |
| TLDR AI body | The Perplexity Search API is pay as you go, with no subscription. One API key covers search, page fetch and agents. The guide lists each price with its source and the date it was checked. Get your API key. | 205 | [NEED: TLDR AI spec] |
| TLDR AI label | [NEED: ad label] (TLDR usually adds its own sponsor marker) | | |
| **Reddit** headline | Give your agent web search at $5 per 1,000 successful requests. The Perplexity Search API is pay as you go, with no subscription. One API key covers search, page fetch and agents. | 179 | 300 (assumption, [NEED: confirm]) |
| Reddit button | Sign Up (Reddit fixed list; assumption). The only CTA in the Reddit post (07-D7) | 7 | fixed list |
| **X** post text | not used: X is organic only (checkpoint 4) | n/a | |
| X card headline | not used: X is organic only (checkpoint 4) | n/a | |
| CTA | Get your API key | 16 | |

## Variant B (benefit-led comparison)

| Field | Text | Chars | Limit |
|---|---|---|---|
| Hook | Tavily, Exa or OpenAI web search? Prices side by side, sourced and dated. | 73 | |
| Body (all channels) | same as A | 115 | |
| **TLDR AI** title | Tavily, Exa or OpenAI web search? Prices side by side, sourced and dated. | 73 | [NEED: TLDR AI spec] |
| TLDR AI body | same as A | 205 | |
| **Reddit** headline | Tavily, Exa or OpenAI web search? Prices side by side, sourced and dated. The Perplexity Search API is pay as you go, with no subscription. One API key covers search, page fetch and agents. | 189 | 300 (assumption) |
| Reddit button | Sign Up | 7 | |
| **X** post text | not used: X is organic only (checkpoint 4) | n/a | |
| X card headline | not used: X is organic only (checkpoint 4) | n/a | |
| CTA | Get your API key | 16 | |

Run notes: in TLDR AI, A goes on the first send (week of 2027-02-08) and B on the second (2027-03-08), and the third send repeats whichever hook has the lower cost per sign-up so far. B launches only once the guide's Tavily, Exa and OpenAI rows have sourced prices (07-D3), because its hook promises them. All clicks go to the guide with UTM per channel and variant. Counts are hand-counted; ⏎ = one line break (1 character).

## Landing page (the comparison guide, ungated)

- **Headline (H1):** Perplexity Search API vs Tavily, Exa and OpenAI web search (58)
- **Subheadline:** List prices, billing and setup for the Perplexity Search API, Tavily, Exa and OpenAI web search, with Anthropic and Gemini built-in search prices for reference. Each price has its source and the date we checked it. (214)
- **Problem:** To give an agent current web data, you add a search API or turn on your model vendor's built-in search. On Anthropic's API that search is listed at $10 per 1,000 searches, plus tokens. On the Gemini API, Gemini 3 and newer models cost $14 per 1,000 search requests after 5,000 free per month (checked 2026-11-30). [S9, S10]
- **Outcome:** The Perplexity Search API costs $5 per 1,000 successful requests, or $1.00 per 1,000 with Fast Search (P7). You buy prepaid credits and need no subscription (P16, P8). The same key works across the seven APIs on the Perplexity API Platform, which share one key and one host (P2).
- **Proof:** Start from the Quickstart, the Python SDK (`pip install perplexityai`, P14) or one of 46 cookbook examples (P13). No customer quote or benchmark is used (P15 unclear; P4, P5, P19 dated).
- **Offer:** The full comparison below: list prices, billing and first-call setup for each option, every price linked to the vendor's own page with the date we checked it.
- **Body:** the 8 sections in "Guide outline" below.
- **After the click:** Get your API key opens the API Console. Create your key, buy credits, then run your first search call from the Quickstart. (No sign-up credit is promised, P9.)
- **Form fields:** none on the guide. The API Console sign-up is the only form (existing).
- **Privacy and consent:** footer link "Privacy policy" [NEED: privacy policy URL]. There is no consent line because the guide has no form.
- **CTA (top, after the price section, at the end):** Get your API key
- **Differentiation:** the only price line written against competitors is aimed at the strategist's segment (frontier-model APIs with built-in search). Tavily and Exa appear only in the guide title, B's hook and as sourced rows.
- **Gating:** the user chose ungated at checkpoint 3. The gated alternative (work email form) is dropped.

## Content offer (C1)

- **Title:** Perplexity Search API vs Tavily, Exa and OpenAI web search
- **Format:** guide
- **Outline:** 8 sections, in "Guide outline" below (`data.offer.outline[0]` to `[7]`).
- **Gated:** no, approved by the user at checkpoint 3. **Why:** the lead is the API sign-up, which is already a form. A gate would add a second form before it and collect emails that are not leads under inputs §1. It would also block what the organic plan relies on: ranking, backlinks to the price table and a normal Hacker News submission (Show HN excludes landing pages, 06b-F8). Perplexity's own offers are self-serve and no gated white paper was found (brand.md, CTA patterns).
- **Form fields:** none.
- **Lives at:** a new landing page on perplexity.ai, proposed path /api-platform/search-api-comparison [NEED: final URL]. It goes live by 2027-01-25, as the paid landing page.
- **Status:** to create (listed in `data.needs`).

## Guide outline

Each section covers the four options in the same order. Facts carry their source; where no run file has the fact, the section says [NEED] and states no figure. A row without a dated source is not published.

**0. Price per 1,000 requests**
- Perplexity Search API: $5 per 1,000 successful requests; Fast Search $1.00 per 1,000 (P7, checked 2026-11-30).
- Tavily: [NEED: list price, source URL and access date].
- Exa: [NEED: list price, source URL and access date].
- OpenAI web search: [NEED: list price, source URL and access date].
- For reference, built-in search on other model APIs: Anthropic $10 per 1,000 searches, plus tokens; Gemini 3 and newer models $14 per 1,000 search requests after 5,000 free per month (S9, S10, checked 2026-11-30).

**1. What each response returns**
- Perplexity Search API: [NEED: confirm on the Search API docs what a response returns]. Time Machine can add a date cutoff to Search API results, up to 365 days back (P11).
- Tavily: sold as web search for AI agents ("Connect your AI agents to the web", S11). [NEED: response fields from Tavily's API docs, dated].
- Exa: sold as search for AI agents ("The world's data for AI agents", S12). [NEED: response fields from Exa's API docs, dated].
- OpenAI web search: a tool inside OpenAI's own API whose answers carry inline citations (S13). [NEED: response fields from OpenAI's docs, dated].

**2. Speed**
- Perplexity Search API: has a Fast Search option at $1.00 per 1,000 (P7). [NEED: latency for Standard and Fast Search, from a dated, named test].
- Tavily, Exa, OpenAI web search: [NEED: latency for each, from the same dated, named test].
- The guide states no speed figure until one dated test covers all four.

**3. Setup to first call**
- Perplexity Search API: one API key from the API Console, the Quickstart, an API Playground, the Python SDK (`pip install perplexityai`) and 46 cookbook examples (P13, P14, brand.md offers).
- Tavily: a Python SDK (tavily-python, 1.4k GitHub stars) and an MCP server (tavily-mcp, 2.5k stars), checked 2026-11-30 (S18).
- Exa: an MCP server (exa-mcp-server, about 5.3k stars), checked 2026-11-30 (S18).
- OpenAI web search: a tool inside OpenAI's API, next to its models (S13).
- Not found: [NEED: first-call steps for Tavily, Exa and OpenAI web search, from their docs, dated].

**4. Free credits**
- Perplexity Search API: the pricing page lists no free credit (S18). The docs mention a sign-up credit for some new accounts, with no amount stated and a 60-day expiry (P9). The guide promises none.
- Exa: $10 of free credit per month; the free balance resets to $10 on the first of every month (exa.ai/pricing [S23], accessed 2026-11-30; re-check before launch).
- Tavily: [NEED: free credit or free tier, source URL and access date].
- OpenAI web search: [NEED: free credit or free tier, source URL and access date].

**5. Billing model**
- Perplexity Search API: pay as you go on prepaid credits, with no subscription (P8, P16). Usage tiers rise with total credits bought, Tier 1 from $50, and never go down (P10).
- Tavily, Exa, OpenAI web search: [NEED: billing model of each, from their own pricing pages, dated].

**6. When to pick which**
- Perplexity Search API: when your own model or agent reads the search results and you want pay-as-you-go search on the same key as the rest of the Perplexity API Platform (seven APIs, one key) (P2, P8). [NEED: confirm the response shape, as in section 1].
- OpenAI web search: when you already build on OpenAI models and want cited answers without adding a second vendor (S13, S18).
- Tavily, Exa: [NEED: fit by use case, once their price, response and setup rows are sourced].
- Three questions decide it: queries per month, whether you need search results or generated answers, and which model API you already pay for.

**7. Sources and dates**
- Every price and fact links to the vendor's own page with the date we checked it (06-D10). Perplexity, Anthropic and Gemini rows checked 2026-11-30. Tavily, Exa and OpenAI rows: [NEED: source URL and access date for each row].

The guide ends on the CTA **Get your API key**: create the key in the API Console, buy credits and run your first search call from the Quickstart.

## CTA buttons

| Use | Text |
|---|---|
| Main (ads, guide, all three placements on the page) | Get your API key |
| Option 1 | Create your API key |
| Option 2 | Get your Perplexity API key |

Why (cta_why): the lead is an API sign-up with a key, so the button names that action. This follows Perplexity's self-serve "Start building" pattern, and the guide sits between the click and the key.

## SEO copy (organic pages, from 06b-seo)

### Keywords

| Page | Keywords |
|---|---|
| Guide | best web search api for llm; search api for ai agents; cheapest web search api for llm; search api pricing per 1000 requests; how to add web search to llm; perplexity api pricing (supporting) |
| vs Tavily | tavily vs perplexity; perplexity api vs tavily |
| vs Exa | exa vs perplexity api |
| vs OpenAI web search | perplexity vs openai web search; openai web search api alternative |
| Migration guide | perplexity search api vs sonar; perplexity sonar api; migrate from sonar |

### Titles and meta descriptions (final wording)

| Page | Title (chars) | Meta description (chars) |
|---|---|---|
| Guide | Perplexity Search API vs Tavily, Exa and OpenAI Web Search (58) | Compare list prices and setup of the Perplexity Search API with Tavily, Exa and OpenAI web search. $5 per 1,000 successful requests, pay as you go. (147) |
| vs Tavily | Perplexity Search API vs Tavily: Price and Setup Compared (57) | Perplexity Search API vs Tavily: list prices, setup and API differences, with dated sources. $5 per 1,000 successful requests, pay as you go. (141) |
| vs Exa | Perplexity Search API vs Exa: Price and Setup Compared (54) | Perplexity Search API vs Exa: list prices, setup and API differences, with dated sources. $5 per 1,000 successful requests, pay as you go. (138) |
| vs OpenAI web search | Perplexity Search API vs OpenAI Web Search: Compared (52) | Perplexity Search API vs OpenAI web search: list prices, setup and API differences, with dated sources. $5 per 1,000 successful requests, pay as you go. (154, verifier recount) |
| Migration guide | Migrating from Sonar to the Perplexity Search API (49) | Moving off Sonar? See how requests change, what replaces it on the Perplexity API Platform and what to test before you switch. (126) |

Change from 06b-seo: "requests" became "successful requests" (P7). To stay within 155 characters, the guide meta dropped "features".

### H1s and intros

- **Guide.** H1: Perplexity Search API vs Tavily, Exa and OpenAI web search. Intro: List prices, billing and setup for the Perplexity Search API, Tavily, Exa and OpenAI web search, with Anthropic and Gemini built-in search prices for reference. Each price has its source and the date we checked it. The Perplexity Search API is $5 per 1,000 successful requests, pay as you go.
- **vs Tavily.** H1: Perplexity Search API vs Tavily. Intro: Tavily sells web search for developers who want to connect AI agents to the web [S11]. This page puts its published price, [NEED: Tavily list price, source URL and access date], next to the Perplexity Search API at $5 per 1,000 successful requests, then compares billing and the steps to a first call.
- **vs Exa.** H1: Perplexity Search API vs Exa. Intro: Exa sells search built for AI agents [S12]. This page puts its published price, [NEED: Exa list price, source URL and access date], next to the Perplexity Search API at $5 per 1,000 successful requests, then compares billing and the steps to a first call.
- **vs OpenAI web search.** H1: Perplexity Search API vs OpenAI web search. Intro: OpenAI's web search is a tool inside its own API that answers with inline citations [S13]. This page puts its published price, [NEED: OpenAI web search list price, source URL and access date], next to the Perplexity Search API at $5 per 1,000 successful requests, and shows what changes when search and model come from different vendors.
- **Migration guide.** H1: Migrating from Sonar to the Perplexity Search API. Intro: Support for Perplexity's earlier chat completions API ended on 27 Sep 2026, and Perplexity's docs move those requests to the Agent API (P18). If your app used the generated answers, start with the Agent API. If your own model or agent reads the search results and writes the answer, the Perplexity Search API fits, at $5 per 1,000 successful requests. This guide shows how to tell which case you are in, how requests change and what to test before you switch. (The "when the Search API fits" line is inferred from the brand file's product category: [NEED: confirm on the Search API docs what a response returns].)

## Organic drafts (Reddit, Hacker News, X)

These are drafts for a developer-relations engineer to adapt; this role is the 06-D8 default, and inputs §8 still has "who can post" as unknown. Nothing is posted. The affiliation is stated first, and a link goes in only where it answers the question.

- **Reddit reply** (in a "which search API for my agent" thread): Disclosure: I work on the Perplexity API team. If your agent only needs search results for its own model to read, the Perplexity Search API is $5 per 1,000 successful requests, on prepaid credits with no subscription. For comparison, built-in search lists at $10 per 1,000 searches plus tokens on Anthropic's API, and at $14 per 1,000 search requests for Gemini 3 and newer models on the Gemini API, after 5,000 free per month (checked 2026-11-30). We are putting Tavily, Exa and OpenAI web search in the same table, each price linked to its source: [link to guide]. If you share your expected queries per month, I can work out the cost on each.
- **Hacker News title** (normal submission, not Show HN; 79 of 80 characters, limit assumed): Perplexity Search API vs Tavily, Exa and OpenAI web search, with sourced prices
- **Hacker News first comment:** I work on Perplexity's API team and helped write this. Every price in the table links to the vendor's own pricing page with the date we checked it. We plan to refresh the prices monthly. If a vendor's page reads differently to you, say where and we will fix the row.
- **X post** (developer-relations engineer, 227 of 280 with the link counted as 23): I work on the Perplexity API team. We put the Perplexity Search API's list price, $5 per 1,000 successful requests, next to Tavily, Exa and OpenAI web search, with a source and check date for each price. [link]

Timing: the Reddit and X posts and the Hacker News submission go out only after the guide's [NEED] price rows are filled, because the posts point people to that table.

## Visual placeholders

- Not used (X is organic only, checkpoint 4): [VISUAL: X website card image showing the guide's price table header with the Perplexity Search API row ($5 per 1,000 successful requests) and empty rows for the other vendors until filled, 1200x628 px, 1.91:1]
- [VISUAL: Reddit promoted post image, the same price-table crop, 1200x628 px (assumption, confirm Reddit spec)]
- [VISUAL: TLDR AI: none, text-only sponsor slot (assumption, [NEED: TLDR AI spec])]
- [VISUAL: guide hero, a code block with `pip install perplexityai` and a first search call, 1440x600 px]
- [VISUAL: guide price table, rendered as an HTML table (not an image) so it can be cited and indexed, full width]
- [VISUAL: migration guide, before and after code panels, 2 columns, 1440 px wide]

## Claim map

| # | Claim | Location | Source |
|---|---|---|---|
| 1 | $5 per 1,000 successful requests | A hook (TLDR title, Reddit headline, X post), guide, offer.outline[0], SEO metas and intros, organic | P7 [S1] |
| 2 | Pay as you go, no subscription | A/B body, guide outcome, offer.outline[5], offer.outline[6] | P8 [S2] |
| 3 | One API key covers search, page fetch and agents | A/B body | P2 [S3] |
| 4 | Tavily, Exa or OpenAI web search? Prices side by side, sourced and dated | B hook | offer.outline[0] and [7]; depends on [NEED] competitor prices (07-D3) |
| 5 | The guide lists each price with its source and date | TLDR body, landing subheadline and offer | offer.outline[7] (method, 06-D10) |
| 6 | Anthropic web search $10 per 1,000 searches plus tokens, checked 2026-11-30 | landing.problem, offer.outline[0], Reddit reply | S9 (via 01-F5) |
| 7 | Gemini 3 and newer models: $14 per 1,000 search requests after 5,000 free per month, checked 2026-11-30 | landing.problem, offer.outline[0], Reddit reply | S10 (via 01-F5) |
| 8 | Fast Search $1.00 per 1,000 | landing.outcome, offer.outline[0], offer.outline[2] | P7 [S1] |
| 9 | Prepaid credits | landing.outcome, offer.outline[5] | P16 [S4] |
| 10 | Seven APIs share one key and one host | landing.outcome, offer.outline[6] | P2 [S3] |
| 11 | Python SDK, pip install perplexityai | landing.proof, offer.outline[3] | P14 [S6] |
| 12 | 46 cookbook examples | landing.proof, offer.outline[3] | P13 [S5] |
| 13 | Time Machine date cutoff on the Search API, up to 365 days | offer.outline[1] | P11 [S7] |
| 14 | Get your API key opens the API Console; API Playground exists | landing.after, offer.outline[3] | brand.md offers [S15, S8] |
| 15 | Perplexity Search API response shape | offer.outline[1], offer.outline[6] | [NEED] |
| 16 | Tavily "Connect your AI agents to the web"; Exa "The world's data for AI agents" | offer.outline[1], vs-page intros | S11, S12 |
| 17 | OpenAI web search is a tool inside its API that answers with inline citations | offer.outline[1], offer.outline[3], vs-OpenAI intro | S13 |
| 18 | Tavily, Exa, OpenAI web search list prices, response fields, latency, first-call steps, billing models | offer.outline[0] to [5], vs-page intros | [NEED] |
| 19 | Perplexity latency figures | offer.outline[2] | [NEED] |
| 20 | tavily-python 1.4k stars, tavily-mcp 2.5k stars, exa-mcp-server about 5.3k stars (checked 2026-11-30) | offer.outline[3] | S18 (01-competitors community) |
| 21 | Perplexity's pricing page lists no free credit | offer.outline[4] | S18 (01-competitors gaps_openings) |
| 22 | Sign-up credit for some new accounts, no amount stated, 60-day expiry | offer.outline[4] | P9 [S15] |
| 23 | Exa $10 of free credit per month | offer.outline[4] | S23 (exa.ai/pricing, accessed 2026-11-30: "resets to $10 on the first of every month") |
| 24 | Tavily and OpenAI free credit or free tier | offer.outline[4] | [NEED] |
| 25 | Usage tiers by credits bought, Tier 1 from $50, never go down | offer.outline[5] | P10 [S15] |
| 26 | OpenAI web search fits teams already on OpenAI models, without a second vendor | offer.outline[6] | S13, S18 (01-competitors why_same_buyer) |
| 27 | Earlier chat completions API support ended 27 Sep 2026; docs move requests to the Agent API | migration intro | P18 [S15] |
| 28 | Search API fits when your own model reads the results | migration intro, offer.outline[6] | inferred from brand.md category [S15]; [NEED: confirm] |
| 29 | We plan to refresh the prices monthly (a plan, not a current practice; owner to confirm, inputs §8) | HN first comment | 06-strategy organic plan [S16] |

The offer title makes no factual claim. It names three competitors because the user approved this title at checkpoint 2, and the guide compares only sourced facts (FTC Act, fair comparison).

## Changes after checkpoint 4

| User note | Change |
|---|---|
| Move X's €2k to Reddit; X stays organic only | X post text and X card headline in variants A and B marked "not used: X is organic only (checkpoint 4)" (md, `data.variants`, `data.copy.pieces`); their char counts removed from `char_counts`. Hypothesis and `data.copy.format` now name Reddit and TLDR AI as the only paid placements. X card visual marked not used; ad-label need narrowed to TLDR AI and Reddit. The organic X draft is unchanged. No other wording changed. New decision 07-D11. |

## Changes after checkpoint 3

| User note | Change |
|---|---|
| 1. Offer approved ungated | `data.offer.gated` false; `gated_why` says the user chose ungated; `if_gated` and the "If the user chooses gated" section removed; consent-text need and the gating to_confirm item removed. New decision 07-D8. |
| 2. Guide outline, 6 to 8 sections | Outline replaced by 8 sections (the six the user named, plus billing model and sources and dates), each covering the Perplexity Search API, Tavily, Exa and OpenAI web search, shown in its own "Guide outline" section. Claims re-mapped to `offer.outline[0]` to `[7]`. No competitor speed, response shape or price is stated; those are [NEED]. No Perplexity sign-up credit is promised (P9). Exa's $10 per month credit is taken from 01-competitors (to re-check). New decision 07-D9, finding 07-F7. |
| 3. Hook B leads with the benefit | B is now "Tavily, Exa or OpenAI web search? Prices side by side, sourced and dated." (73) in the TLDR AI title, Reddit headline (189) and X post (209 of 280). X card headline unchanged at 58 of 70. Body and CTA identical to A. Hypothesis and hook_why reworded. New decision 07-D10. |

## Changes after verifier

Round 1 rework against `07-verify.json`. Only the failing lines and two unknowns were changed; A and B still differ only in the hook.

| Verifier item | Result | Change |
|---|---|---|
| Gemini "$14 per 1,000 ... plus tokens" (landing.problem, offer outline, Reddit reply) | fail | Now "Gemini 3 and newer models: $14 per 1,000 search requests after 5,000 free per month". The token clause is dropped for Gemini because S10 does not state one; Anthropic keeps "plus tokens" (S9 states it). |
| hook_why "only current, quotable product claim" | fail | Now "one of the clearest current, quotable product claims (P7)". |
| HN comment "we refresh the prices monthly" | fail | Now "We plan to refresh the prices monthly." Owner still unknown (inputs §8). |
| Guide subheadline "four ways" (gap) | note | Subheadline and guide intro name the four compared options; Anthropic and Gemini prices are there for reference. |
| One CTA per asset, Reddit (unknown) | unknown | Reddit headline drops "Get your API key."; the "Sign Up" button is the only CTA (07-D7). |
| Meta vs OpenAI web search 152 (gap) | note | Count corrected to 154 (limit 155). |
| Front-page fails in 06-strategy | not mine | Strategist's file; not edited here. |
| [NEED]s (privacy URL, ad label, competitor prices, TLDR and Reddit specs) | to confirm | Left as they are, for the company. |

Checkpoint 3 re-check (07-verify, 07v-D8 to D10):

| Verifier item | Result | Change |
|---|---|---|
| landing.consent "the API Console sign-up uses Perplexity's own terms" (07v-F18) | fail | Clause cut. JSON consent now reads "No form on the guide. Footer privacy link: [NEED: privacy policy URL]". |
| offer.gated_why "with no gated content" (07v-F19) | fail | Now "self-serve and no gated white paper was found (brand.md, CTA patterns)", in JSON and in Content offer above. |
| Exa "$10 of free credit per month" (07v-D9) | pass, cite fix | Cited to exa.ai/pricing [S23], accessed 2026-11-30 ("resets to $10 on the first of every month"), in outline[4], data.claims, claim map row 23 and Gaps. S23 added to Sources. |
| Hook B counts 73 / 189 / 209 vs verifier 68 / 184 / 204 (07v-F24) | count note | Not changed: a letter-by-letter recount of "Tavily, Exa or OpenAI web search? Prices side by side, sourced and dated." gives 73, and the verifier's own A figures (hook 63, Reddit 179 = 63 + 1 + 115) give B Reddit 73 + 1 + 115 = 189 and X post 73 + 2 + 115 + 2 + 17 = 209. Verifier to recount with a script; all within limits either way. |

## Gaps

- Not found: [NEED: Tavily, Exa and OpenAI web search list prices, each with source URL and access date]. No run file has them. The guide's price rows, the vs-page intros and variant B depend on them.
- Not found: [NEED: response fields, latency, first-call steps, billing model and free credits for Tavily, Exa and OpenAI web search, from their docs, dated]. Exa's $10 per month credit is now cited to exa.ai/pricing [S23] (accessed 2026-11-30); re-check before launch.
- Not found: [NEED: latency figures for the Perplexity Search API, Standard and Fast Search]; the guide states no speed figure until one dated test covers all four.
- Not found: [NEED: confirm on the Search API docs what a response returns], so the "when to pick which" and migration lines can be sourced and not inferred.
- B's hook is a question plus an answer line, A's is a statement. The user chose this at checkpoint 3; the test reads as hook vs hook, not angle alone.
- Could not be read: [NEED: privacy policy URL] and [NEED: ad label]. These are inputs §5 items to confirm, not blocking (RV3).
- Not found: [NEED: TLDR AI sponsor ad spec]. [NEED: confirm the Reddit Ads headline limit (300 assumed) and button list].
- Not found: [NEED: final URL of the comparison guide].
- Character counts were done by hand (this agent has no script tool), so the verifier should recount.
- "Who can post" (inputs §8) is unknown. The organic drafts assume a developer-relations engineer (06-D8 default).
- From public Reddit and X data (RV1): subreddit names and community rules are not read, so these are a manual check before any post.
- The idea bank is empty.

## Sources

1. [S1] Perplexity docs, Pricing (P7), https://docs.perplexity.ai/docs/getting-started/pricing.md (undated, accessed 2026-11-30)
2. [S2] Perplexity docs, Quickstart (P8), https://docs.perplexity.ai/docs/getting-started/quickstart (undated, 2026-11-30)
3. [S3] Perplexity docs home (P2), https://docs.perplexity.ai/home (undated, 2026-11-30)
4. [S4] Perplexity docs, Stripe Projects (P16), https://docs.perplexity.ai/docs/getting-started/integrations/stripe-projects.md (undated, 2026-11-30)
5. [S5] Perplexity docs, Cookbook (P13), https://docs.perplexity.ai/docs/cookbook/index.md (undated, 2026-11-30)
6. [S6] perplexity-py repository (P14), https://github.com/perplexityai/perplexity-py (undated, 2026-11-30)
7. [S7] Perplexity blog index (P11), https://www.perplexity.ai/hub/blog (2026-11-25, 2026-11-30)
8. [S8] Perplexity API Platform page, https://www.perplexity.ai/api-platform (undated, 2026-11-30)
9. [S9] Anthropic web search tool docs, https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool (undated, 2026-11-30)
10. [S10] Gemini grounding with Google Search, https://aistudio.google.com/docs/google-search (undated, 2026-11-30)
11. [S11] Tavily homepage, https://www.tavily.com (undated, 2026-11-30)
12. [S12] Exa homepage, https://exa.ai (undated, 2026-11-30)
13. [S13] OpenAI web search guide, https://developers.openai.com/api/docs/guides/tools-web-search (undated, 2026-11-30)
14. [S14] Perplexity docs, Overview (P1), https://docs.perplexity.ai/docs/getting-started/overview.md (undated, 2026-11-30)
15. [S15] companies/perplexity/brand.md (proof points, offers, P9, P10, P18) (internal, 2026-11-30)
16. [S16] earlier step 06-strategy.json (internal, 2026-11-30)
17. [S17] earlier step 06b-seo.json (internal, 2026-11-30)
18. [S18] earlier step 01-competitors.json (segments, community stars, free credits, Anthropic and Gemini prices) (internal, 2026-11-30)
19. [S19] earlier step 04-market.json, buyer_language (internal, 2026-11-30)
20. [S20] marketingskills ad-creative v2.13.5, platform specs (X), https://github.com/coreyhaines31/marketingskills/tree/5b2b400eec1e7e1cec76245a715d0b0d4fd2a9c1/skills/ad-creative (2026-11-20, 2026-11-30)
21. [S21] Reddit Ads headline limit, assumption not checked this run (internal)
22. [S22] Hacker News, Show HN guidelines (via 06b-seo), https://news.ycombinator.com/showhn.html (undated, 2026-11-30)
23. [S23] Exa, pricing page (free balance resets to $10 on the first of every month; via 07-verify V15), https://exa.ai/pricing (undated, 2026-11-30)
