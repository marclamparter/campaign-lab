# 06 Strategy: Perplexity Search API, US, mixed, Lead gen

- Step: 06-strategy · Agent: strategist · Run: runs/example-perplexity-search-api · Written: 2026-11-30 (checkpoint 2 pass; verifier round 1 fixes and 04-market newsletter correction, 20:45; checkpoint 4 split, 22:15) · Status: complete
- Company: perplexity · Product: search-api (Perplexity Search API on the Perplexity API Platform) · Mode: mixed · Goal: Lead gen (demand capture)
- Note: Sonar, Perplexity's earlier developer API, was retired on 27 Sep 2026 (P18); this plan sells only the current Perplexity Search API.
- Checkpoint 2 (user): paid moved to Reddit Ads, X Ads and TLDR AI; organic is comparison pages, a migration guide, backlinks and developer community presence; offer is a comparison guide; goal shown as Lead gen.
- Checkpoint 3 (user): the guide is ungated (06-D13); hook B rewritten (07-D10); guide outline in 07-copy (07-D9).
- Checkpoint 4 (user, 2026-11-30 19:45): paid is TLDR AI €11,000 + Reddit Ads €7,000 + X Ads €0, plus the €2,000 reserve on day 28; X ads dropped, X stays organic only (developer presence); day-28 rule €67 per sign-up, €110 outer limit (06-D14). Sign-up and MQL estimates for this split come from 08-media-plan.json option tldr-weighted (08m-F10, 08m-F11).

## Summary

1. **Who:** US developers and AI engineers building agents and LLM apps; the buying role is the AI engineer who picks the search API and creates the API key.
2. **What we say:** adding current web data to an agent means another vendor or a model's built-in search (Anthropic $10 per 1,000 searches plus tokens; Gemini 3 and newer $14 per 1,000 search requests after 5,000 free per month); the Perplexity Search API is $5 per 1,000 successful requests, pay as you go, one key for search, page fetch and agents (P7, P8, P2). The offer puts that side by side: the guide "Perplexity Search API vs Tavily, Exa and OpenAI web search" (to create), leading to "Get your API key".
3. **Where (paid, 56 days from 2027-02-01):** TLDR AI €11,000 + Reddit Ads €7,000 (no X ads), plus a €2,000 reserve released on day 28 only to a channel under €67 per sign-up (€110 outer limit) (checkpoint 4, 06-D14).
4. **Where (organic, 12 months):** three comparison pages, a migration guide, backlinks to them, and developer participation on Reddit, Hacker News and X; about 10 h/week (defaults; inputs §8 is missing).
5. **How we judge it:** cost per sign-up first (target €50-€110); cost per MQL (a sign-up that buys credits) as a low-confidence range against a €667-€1,333 ceiling (assumption). Budget flag: small. On 08-media-plan's typical costs TLDR AI (€51 per sign-up) is the only channel well past the 30-sign-up floor; Reddit at €7,000 is borderline (about 30 sign-ups at typical cost). 08-media-plan option tldr-weighted: 104 / 285 / 616 sign-ups and 3 / 14 / 49 MQLs, €1,430 per MQL typical (low / typical / high; estimates).

## Idea bank

`companies/perplexity/ideas.md` has no entries yet (first run for this company). No idea reused or set aside from it. Ideas this run did not use (Google Search, in-IDE ads, an MCP server as developer hook, LinkedIn organic, a campaign sign-up credit) are named under Alternative and Gaps for the coordinator to append at wrap-up.

## 1. Goal

**Lead gen, demand capture.** Set by Setup. Lead = an API sign-up with an API key; MQL = a sign-up that buys credits (inputs §1, confirmed). The campaign reaches developers comparing search APIs and teams moving off the retired API; it builds little new demand. Paid carries the MQL target in the first months; organic builds comparison and migration search presence that pays off from month 6 (playbook §6a).

## 2. Audience

- **Segment:** US software and AI product teams adding web search to agents, RAG or in-app answers. Industry and company size are not targeted: Reddit targets by community and interest, TLDR AI by readership; assumption: startups to mid-size product teams (Perplexity states no sizes, 05-brand).
- **Buying role:** the **AI engineer / developer** who picks the search API, creates the key and runs the first calls. Not the CTO or procurement (they buy via "Talk to sales", which does not create the lead event).
- **Countries:** US (inputs §5).
- **Position:** the low-cost, pay-as-you-go search API on one key, compared openly with the alternatives the engineer is already weighing.

## 3. Message

- **Problem:** to give an agent current, cited web data you either add another vendor or pay your model vendor's built-in search, listed at $10 per 1,000 searches plus tokens (Anthropic) and $14 per 1,000 search requests after 5,000 free per month (Gemini 3 and newer) [S1][S2] (01-F5, observed).
- **Outcome:** web search at $5 per 1,000 successful requests, Fast Search $1 per 1,000 (P7 [S3]); no subscription, prepaid credits (P8 [S4], P16); one key and one host for search, page fetch and agents (P2 [S5]); start from the Quickstart, 46 cookbook examples and the Python SDK (P13, P14).
- **Not used:** P4, P5 and P19 (dated: benchmarks against the retired API), P12, P15 and P20 (unclear). No accuracy claim, no customer logos, no free-credit promise.
- **Comparisons:** the guide and comparison pages name Tavily, Exa and OpenAI web search with each vendor's published list price and access date, never a performance claim we cannot source. Ads may carry the guide's title; they make no claim about a competitor beyond what the guide sources (FTC Act, truthful comparative advertising; assumption).

## 4. Channel and format

### Paid part (TLDR AI + Reddit Ads, the user's mix after checkpoint 4)

Split of the €18,000 (user, checkpoint 4; 06-D14). Costs per sign-up are 08-media-plan's euro figures (€1 = $1.0894, 08m-D1; estimates):

| Part | Budget | Cost per sign-up (08m-F3) | Format | Why this share |
|---|---|---|---|---|
| TLDR AI newsletter | €11,000 (3-4 slots at an assumed €2,000-€3,500 each, price unpublished, 08m-F6) | €23-€138, typical €51 (newsletter lead-gen placement basis; no per-sign-up figure exists for primary slots, 06-D12) | Primary or secondary sponsor slot linking to the comparison guide | Lowest cost per sign-up; the only channel that passes the ceiling at the typical outcome (08m-F4); 1.15M subscribers, 47% open (publisher claim) [S11]; no 2026 competitor sponsorship found (06-F5). |
| Reddit Ads | €7,000 (€125/day) | €138-€734, typical €233 | Promoted posts in developer and AI subreddits (conversation-style text, link to the guide) | Developers append "reddit" to search-API queries (04-F1), so they look for validation there. At €7,000 it is borderline for 30 sign-ups (about 30 at typical cost, 08-media-plan approved-split, same Reddit budget); it stays in learning (08m-F8). |
| X Ads | €0 | | | Dropped as paid at checkpoint 4 (€1,020 typical per sign-up, cannot reach the floor, 08m-F5). X stays organic only: developer presence by the developer-relations engineer. |
| Reserve | €2,000 | | released on day 28 | Only to a channel under €67 per sign-up (ceiling-matching, 08m-F7), never above €110 (outer limit); change at most 30% at a time (playbook §6). If none qualifies, the reserve stays unspent. |

**Sign-up and MQL estimates** for this split, from 08-media-plan.json option tldr-weighted (08m-F10, 08m-F11; low / typical / high): 104 / 285 / 616 sign-ups, 3 / 14 / 49 MQLs, €32 / €70 / €192 per sign-up, €406 / €1,430 / €6,410 per MQL. Earlier totals in this file (63-373 sign-ups, 2-30 MQLs) were for the €8k / €7k / €3k split and no longer apply.

Channel mix weighed:

| Mix | Verdict | Why |
|---|---|---|
| **TLDR AI €11k + Reddit €7k + X €0** | **picked (user, checkpoint 4)** | Most money where cost per sign-up is lowest (TLDR); Reddit keeps the €7,000 it needs for a borderline read; X's €2,000 bought about 2 sign-ups (08-media-plan). |
| TLDR-weighted (TLDR €11k, Reddit €5k, X €2k) | approved with one change | The media planner's pick (08m-D2); the user moved X's €2,000 to Reddit. |
| Approved split (TLDR €8k, Reddit €7k, X €3k) | replaced | About 34% above the €1,333 ceiling at the typical outcome (08-media-plan). |
| Reddit-read (TLDR €7k, Reddit €9k, X €2k) | rejected | About 41% above the ceiling at the typical outcome; cuts the one channel that passes. |
| Google Search + newsletters (first proposal) | dropped by the user | Kept as the alternative below. |

Other channels not used: X Ads (dropped at checkpoint 4; X stays organic), Google Search (user dropped it at checkpoint 2), LinkedIn Ads ($80-$200 per sign-up, competitor ads unreadable, 03-F8; user dropped LinkedIn), Meta (no developer benchmark; Perplexity's Meta ads sell consumer products, 03-F1, 03-F2), sponsored articles (only Smashing priced, weak fit), in-IDE ads (lowest derived cost, single-vendor source [S6]; kept for a later test).

**Channel caveat:** Reddit, X and LinkedIn pages were not read in research (RV1, 04-D3): no buyer quotes from Reddit or X, and no read of how competitors show up there. The Reddit range is a general B2B SaaS benchmark, not a developer-API figure (X carries no ads after checkpoint 4).

### Organic part (comparison pages, migration guide, backlinks, community)

Playbook §6a: cost is time. Inputs §8 is missing, so these defaults are assumptions (to confirm): €75/h, 10 h/week available, €300/month tools.

| Work | Cadence | Formats | Hours/week |
|---|---|---|---|
| Comparison guide (the offer) and comparison pages, company blog and docs | Guide by 2027-01-25; pages "Perplexity Search API vs Tavily", "vs Exa", "vs OpenAI web search" by 2027-02-28; then a monthly price refresh | Hub guide with a sourced list-price table; three spoke pages | 3.5 (about 10 h per page in months 1-2, then refresh) |
| Migration guide | Live by 2027-02-15; refreshed quarterly | "Migrating from Sonar to the Perplexity Search API": endpoint mapping, code before and after, pricing difference | inside the 3.5 h in month 1 |
| Backlinks | Ongoing | Ask authors of "best search API" listicles and comparisons (e.g. 04 S18, S20) to add the Perplexity Search API with a link to the guide; submit the guide's price table as a citable source | 2 |
| Developer presence on Reddit, Hacker News and X | 3-5 replies a week, one Hacker News submission of the guide | Answers in threads where developers ask which search API to use, with disclosed affiliation; link only where it answers the question | 3 |
| Review and tracking | weekly | | 1 |
| **Total** | | | **9.5-10, fits the 10 h default** |

The LinkedIn company page and the personal-profile posting are dropped (checkpoint 2).

Keywords by intent (full list stays in 04-market.md; volumes and today's positions missing, so targets are positions, small moves only):

| Term | Intent | Now | Target | Page |
|---|---|---|---|---|
| perplexity search api vs sonar | solution | not checked | 3 | migration guide; flagged optimistic ("sonar" collides with sonar vs radar, 04 demand) |
| tavily vs perplexity | solution | not checked | 5 | vs Tavily page; competitors' pages rank today (02-F2) |
| exa vs perplexity | solution | not checked | 5 | vs Exa page; Exa publishes /versus/perplexity [S13] (inferred term, not in 04 autocomplete) |
| perplexity vs openai web search | solution | not checked | 8 | vs OpenAI page (inferred term, not in 04 autocomplete) |
| best web search api for llm | solution | not checked | 10 | comparison guide; hard (04 inferred) |
| perplexity api pricing | price | not checked | 1 | docs pricing page, linked from every comparison page |

Information-gain gate: each page adds Perplexity's own list prices next to each vendor's published prices with access dates, which the competitors' "vs Perplexity" pages do not give from Perplexity's side; the migration guide adds working before-and-after code no one else can publish. Prioritisation (inferred, content-strategy scoring): guide first (it is the paid landing page), migration guide second (easy, high intent), spokes third. Link-earning: a maintained price table is the format the content-strategy skill says earns most links (Foundation Inc. study, vendor claim, marketingskills content-strategy v2.1.8), not a forecast input.

## How they support each other

| Link | How | Label |
|---|---|---|
| organic -> paid | The comparison guide is the landing page for both paid channels; without it the ads would point at docs. | inferred |
| paid -> organic | Reddit and TLDR traffic shows which comparison (Tavily, Exa or OpenAI) gets most clicks and sign-ups before the spoke pages are written in depth. | inferred |
| organic -> paid | Community answers on Reddit warm the same developers the Reddit ads reach; ad comments are answered by the same engineer. X carries no ads, so X replies are presence only. | inferred |
| organic -> paid | Backlinks and the Hacker News submission raise the guide in search, so comparison searchers who saw an ad find it again. | inferred |

No vendor claim that organic plus paid lowers cost per lead is used. Split: paid €20,000 media plus 3-5 paid-campaign hours/week (default, separate); organic 10 h/week plus €300/month (about €42,600 over 12 months at the defaults: 520 h × €75 + €3,600, estimate). Paid carries the MQL target until the pages rank (month 6 onward).

## 5. Hook and CTA

- **Hook:** "Give your agent web search at $5 per 1,000 successful requests." (P7; approved copy hook A, 07-copy)
- **CTA:** "Get your API key" (the lead event), on the guide and in each ad's last line; the ad click lands on the comparison guide, which then shows create key, buy credits (prepaid, P16), first search call.

## 6. Offer

**To create:** the comparison guide **"Perplexity Search API vs Tavily, Exa and OpenAI web search"**, leading to **"Get your API key"**. It fits the engineer who is already comparing (04-F1 "tavily vs" autocomplete shows exa and perplexity; 02-F2 competitors publish pages about Perplexity) and gives Perplexity's side with sourced list prices. Existing offers behind it (inputs §6): API Console sign-up and key, Quickstart, cookbook (46 examples). The lead is the sign-up, the MQL a credit purchase, so the guide ends on key, credits and first call.

**Ungated** (user, checkpoint 3; 06-D13, 07-D8): the API Console sign-up stays the only form and the lead event, and an open page can rank, earn backlinks and go on Hacker News. The guide follows the 8-section outline in 07-copy (07-D9), each section covering all four vendors. No sign-up credit is promised (amount unclear, P9).

## 7. Timing

- **Paid:** 2027-02-01 to 2027-03-28 (56 days). Re-checked for these channels: Reddit needs two 28-day reads to show a trend at €125/day; TLDR needs time between sends for 7-day reads. Day-28 review on 2027-02-28. Washington's Birthday (Mon 2027-02-15) falls in week 3: no budget changes 2027-02-13 to 2027-02-16 [S14].
- **TLDR AI sends:** 3-4 sends for €11,000: weeks of 2027-02-08 (so its 7-day read lands before the day-28 review), 2027-02-22 (fourth send, if the slot price allows, 08-media-plan), 2027-03-08 (HumanX, 03-08 to 03-10) and 2027-03-22 (after NVIDIA GTC, 03-15 to 03-18) [S15].
- **Credit-purchase read:** cohorts tracked to 2027-04-27 (30 days after the last click).
- **Organic:** 2027-02-01 to 2028-01-31 (12 months); comparison guide live 2027-01-25, migration guide 2027-02-15, spokes by 2027-02-28.
- Why not 28 days: one read, Reddit too few sign-ups to judge. Why not 90 days: Reddit drops to about €78/day, too thin to exit learning.

## 8. The gap

Positioned against **Frontier-model APIs with built-in web search** (OpenAI, Anthropic, Google Gemini API, xAI) from 01-competitors:

- **Weak or absent:** 0 Google ads on platform.openai.com, platform.claude.com and ai.google.dev in 90 days [S17] (03-F4); web-search content only in docs and release notes (02-F5); no cost-per-1,000 comparison of built-in search vs a search API beyond one Tavily post (02-content gaps).
- **Price:** Anthropic's and Gemini's built-in search list at (Anthropic $10 per 1,000 searches plus tokens; Gemini 3 and newer $14 per 1,000 search requests after 5,000 free per month), against $5 per 1,000 successful requests (01-F5, P7): a third to a half of Anthropic's and Gemini's listed built-in search prices. No price is sourced for OpenAI or xAI, so no claim is made about them.
- **Demand exists:** "web search api for llm" with "best, cheapest, free, reddit" autocomplete (04-F1, proxy, no volumes).
- The guide also covers Tavily and Exa (search and grounding APIs) because they already publish pages about Perplexity (02-F2): there the gap is Perplexity's missing answer, not a missing competitor.

## 9. Success criteria

| Metric | Target | Basis |
|---|---|---|
| Leads (API sign-ups with a key) | 180-400 | €20,000 ÷ €50-€110 (target, not a forecast) |
| Cost per lead | €50-€110 | ceiling × 5-8% proxy rate (decides first, user at checkpoint 1) |
| MQLs (sign-ups that buy credits, read to 2027-04-27) | 15-30 | ceiling floor (€20,000 ÷ €1,333 and ÷ €667) |
| Cost per MQL | €667-€1,333 | ceiling, assumption, low confidence |

Honest view: 08-media-plan option tldr-weighted (€11,000 / €7,000 / €0; 08m-F10, 08m-F11) gives 104 / 285 / 616 sign-ups and 3 / 14 / 49 MQLs (low / typical / high), at €32 / €70 / €192 per sign-up and €406 / €1,430 / €6,410 per MQL. At the typical outcome, 285 sign-ups fall within the 180-400 target and €70 per sign-up within the €50-€110 target; 14 MQLs fall just short of the 15-30 MQL target, and €1,430 per MQL is about 7% above the €1,333 ceiling (estimates). By channel (08m-F3, 08m-F4): TLDR AI at a typical €51 per sign-up and €1,040 per MQL is the only channel inside the ceiling, and only if its slots perform like newsletter lead-gen placements (no per-sign-up figure for primary slots, 06-D12); Reddit at a typical €233 per sign-up (€4,750 per MQL) is above both the €110 sign-up target and the ceiling even at its best case. Moving X's €2,000 to Reddit adds Reddit sign-ups at a higher cost per sign-up than TLDR, so the blended figure will not beat TLDR alone. The simulator decides; pipeline value and ROI are not shown (no deal values).

## 10. Stop rules

- TLDR AI: do not book the next slot if the previous send is above €150 per sign-up 7 days after it.
- Reddit: pause an ad set at €800 spent and 0 sign-ups; pause the channel above €150 per sign-up after €2,000 spent or 14 days.
- Reddit frequency: at most 3 impressions per user per week (default; the media planner sets it).
- Day 28 (user, checkpoint 4): release the €2,000 reserve only to a channel under €67 per sign-up; €110 per sign-up is the outer limit, never exceeded; budget changes at most 30% at a time; money from a paused channel moves to the cheapest live one by the same 30% steps.
- After the test: no scale if cost per MQL is above €1,333 or sign-up-to-credit-purchase is below 3% at the 2027-04-27 read.
- Implied max cost per sign-up = ceiling × lead-to-MQL rate: €33-€107; the €150 stop sits above it to allow for small samples. On research ranges Reddit will likely hit these stops; that is the rule working, not a reason to loosen it.
- Organic review points: month 3 (pages indexed, migration guide and vs pages in the top 10, backlinks earned), month 6 (sign-ups vs range; cut the lowest-yield activity, e.g. X replies), month 9 (ranking moves of up to four places; refresh prices), month 12 (organic cost per MQL on total cost).

## 11. A/B test plan

- **Variable:** hook. A "Give your agent web search at $5 per 1,000 successful requests." (price-led, approved copy, 07-D1) vs B "Tavily, Exa or OpenAI web search? Prices side by side, sourced and dated." (comparison-led, checkpoint 3, 07-D10). A is a statement and B a question, so they differ in form as well as angle: the test reads the hook as a whole, not price vs comparison alone. Same CTA, same guide; run in TLDR AI (alternate sends) and Reddit (two ads per ad set) only; no X ads (checkpoint 4).
- **Winning metric:** cost per sign-up, defined now; guardrail: sign-up-to-credit-purchase rate. Volume will likely be too small to call a winner by day 56; if so, report it as directional.

## 12. Budget flag

**Small.** €20,000 over 56 days is small for Perplexity (about 200 Google ads in 90 days on its domain, mostly consumer, 03-F3) and next to Tavily, You.com, Parallel and Exa (37-60 Google ads each; counts, not spend). Split €11,000 / €7,000 (checkpoint 4) it reaches the 30-sign-up floor clearly only in TLDR AI, and only if its slots perform like newsletter lead-gen placements (no per-sign-up figure exists for its primary slots, 06-D12); Reddit at €7,000 is borderline (about 30 at typical cost; a clean read needs about €9,000, 08-media-plan). X ads were dropped because they could not reach the floor at any share (08m-F5). No option reaches 30 MQLs (08-media-plan). The budget is not changed here.

## Risks and assumptions

- MQL definition confirmed; the sign-up-to-credit-purchase rate (3-8%) is a general free-to-paid proxy from 2023 [S9], public data only for this API.
- Ceiling €667-€1,333 is floor-derived, not value-derived; Tier 1 starts at $50 (P10), so it pays off only if buyers keep buying (deal value: connect HubSpot for your deal values).
- The Reddit range is a B2B SaaS benchmark from one vendor-content source [S7], not developer-API data; TLDR prices unpublished, and the TLDR estimate assumes its slots perform like newsletter lead-gen placements ($25-$150 per lead); the $80-$400 primary-ad figure is per Toolradar MQL and used only as a cross-check (06-D12).
- Community presence: Reddit and Hacker News moderate self-promotion; answers disclose affiliation and link only where they answer the question, or they will be removed and hurt the brand.
- Comparison content: list prices change; every price carries an access date and the monthly refresh; a stale price is a legal and trust risk.
- Organic downside: AI answers cut clicks by 58% at position one and 38.8% at position four (Ahrefs) (04-F19) [S10]; forecasts carry this as a downside scenario.
- Organic capacity, hourly rate and who can post are defaults.
- Proof strength mixed: no customer proof, so the message rests on price and simplicity only.

## Alternative considered

**Google Search €11,000 + developer newsletters €7,000 + €2,000 reserve (the first proposal).** Google catches own-brand pricing, key and migration searches that competitors' comparison pages now answer (04-F2, 02-F2), and newsletters have the lowest sourced cost per sign-up; each part could reach 30 sign-ups. Set aside by the user at checkpoint 2; it stays the fallback if Reddit hits its stop rules.

## Gaps

- **Research correction (04-market, 07v-F8).** The newsletter primary-ad $80-$400 is per MQL in its source (Toolradar's MQL = demo, trial or content sign-up, not our credit purchase); cost per sign-up for primary slots could not be read. The TLDR AI estimate now rests on the lead-gen placement $25-$150 per lead (53-320 sign-ups), a format TLDR may not sell. The paid estimate is weaker than before; the user's split is now TLDR €11k, Reddit €7k, X €0, €2k reserve (checkpoint 4, 06-D14). The first TLDR send (week of 2027-02-08) and its 7-day read are the real test of this assumption; the existing stop rule (no next slot above €150 per sign-up) covers it.
- **Two paid channels on €18,000 still break playbook §6 (one channel first).** Only TLDR AI clearly reaches the 30-sign-up floor, on the lead-gen basis only; Reddit at €7,000 is borderline (a clean read needs about €9,000, 08-media-plan). The read is therefore: TLDR AI decision-grade at best, Reddit a first signal. No channel will produce 30 MQLs. The user chose the mix, so it is kept.- Research did not read Reddit, X or Hacker News (RV1, 04-D3): no buyer quotes, no subreddit list, no read of competitor presence there; the subreddits and X audiences are the media planner's and copywriter's defaults.
- List prices for Tavily, Exa and OpenAI web search are needed for the guide; OpenAI's web search page is in 01-competitors (S13) but its price is not in this step's files. The copywriter sources each with an access date.
- "exa vs perplexity" and "perplexity vs openai web search" are inferred terms, not seen in 04 autocomplete.
- Organic capacity (inputs §8) missing: defaults set, listed under To confirm.
- From public LinkedIn data. Competitor LinkedIn ads could not be read (03-F8); LinkedIn is no longer used.
- Search volumes and current rankings missing: keyword targets are positions, not visit forecasts.
- Deal value and margin: connect HubSpot for your deal values: break-even shows the formula only.
- Idea bank empty (first run).
- 02-content, 03-ads and 05-brand are partial.
- Developer hook: competitors lead with MCP servers (Exa 5.3k, Tavily 2.5k stars, 02-F3); none seen for Perplexity. A product decision outside this campaign; noted as an idea.

## To confirm

| Item | Default | Why |
|---|---|---|
| Hourly rate | €75/h fully loaded | inputs §8 missing |
| Organic hours | 10 h/week, 12 months | inputs §8 missing; plan needs 9.5-10 h |
| Tools and production | €300/month | inputs §8 missing |
| Who can post | company blog and docs; one developer-relations engineer answering on Reddit, Hacker News and X with disclosed affiliation | inputs §8 says unknown |
| Paid campaign hours | 3-5 h/week by marketing, separate | paid total cost |
| Ceiling per MQL | €667-€1,333 | Setup left it to research |
| TLDR AI slots | 3-4 primary or secondary slots for €11,000 at €2,000-€3,500 each (assumption), weeks of 02-08, 02-22, 03-08, 03-22; get the rate card before booking | prices unpublished (08m-F6) |
| Reddit frequency | max 3 per user per week | media planner sets exact caps |
| X presence | organic replies only by the developer-relations engineer, no X ads and no X ad account set up | X ads dropped at checkpoint 4 |
| Tracking | UTM per channel + Console sign-up as the conversion; credit purchase joined by account ID, imported offline; 30-day window | MQL is a billing event |
| Sign-up credit in copy | not mentioned | amount unclear (P9) |
| Competitor names | in the guide, its title and ads that carry the title, with sourced, dated list prices only; no bidding on competitor brand terms | FTC Act, truthful comparison |
| Copy language and ad law | US English; FTC Act | inputs §5 missing |
| Privacy URL, consent text, ad label | Perplexity's standard ones, to be supplied | checkpoint 1: not blocking |
| Budget basis | €20,000 media only, net of tax | hours counted separately |
| Comparison guide | live by 2027-01-25 as the paid landing page | ads need it at launch |

## Sources

1. [S1] Anthropic web search tool docs, https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool (undated, accessed 2026-11-30)
2. [S2] Gemini grounding with Google Search, https://aistudio.google.com/docs/google-search (undated, 2026-11-30)
3. [S3] Perplexity docs, Pricing, https://docs.perplexity.ai/docs/getting-started/pricing.md (undated, 2026-11-30)
4. [S4] Perplexity docs, Quickstart, https://docs.perplexity.ai/docs/getting-started/quickstart (undated, 2026-11-30)
5. [S5] Perplexity docs home, https://docs.perplexity.ai/home (undated, 2026-11-30)
6. [S6] Idlen, Developer Advertising Benchmarks 2026, https://www.idlen.io/blog/developer-advertising-benchmarks-2026/ (2026-01-20, 2026-11-30)
7. [S7] Toolradar, Cost Per Lead Benchmarks for B2B SaaS 2026, https://toolradar.com/blog/cost-per-lead-benchmarks-b2b-saas (2026-04-23, 2026-11-30)
8. [S8] daily.dev, Developer Paid Media Benchmarks 2026, https://business.daily.dev/resources/developer-paid-media-benchmarks-2026-cpm-cpc-ctr-by-channel/ (2026-10-29, 2026-11-30)
9. [S9] Lenny's Newsletter with OpenView, free-to-paid conversion, https://www.lennysnewsletter.com/p/what-is-a-good-free-to-paid-conversion (2023-08-01, 2026-11-30)
10. [S10] Ahrefs, AI Overviews Reduce Clicks by 58%, https://ahrefs.com/blog/ai-overviews-reduce-clicks-update/ (2026-02-04, 2026-11-30)
11. [S11] TLDR advertise, AI engineers audience, https://advertise.tldr.tech/audiences/ai-engineers/ (undated, 2026-11-30)
12. [S12] Parallel, Perplexity Search API vs Parallel Search API, https://parallel.ai/articles/perplexity-search-api-vs-parallel-search-api (2026-11-05, 2026-11-30)
13. [S13] Exa versus and alternatives index, https://exa.ai/versus (undated, 2026-11-30)
14. [S14] Federal holidays 2027, https://fedratecalc.com/federal-holidays-2027/ (undated, 2026-11-30)
15. [S15] ctaio.dev, AI conferences guide, https://ctaio.dev/en/guides/ai-conferences/ (2026-10-23, 2026-11-30)
16. [S16] AuthoredUp LinkedIn company page benchmark (snippet), https://authoredup.com/tools/linkedin-company-page-benchmark (2026, 2026-11-30)
17. [S17] Google Ads Transparency Center, developer-platform domains, US, https://adstransparency.google.com/?region=US&domain=ai.google.dev&start-date=2026-09-01&end-date=2026-11-30 (2026-11-30)
