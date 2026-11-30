# 10 · Final recommendation

- **Step:** 10-recommendation · **Agent:** campaign-lab (coordinator) · **Run:** runs/example-perplexity-search-api
- **Company:** Perplexity · **Product:** Perplexity Search API (Perplexity API Platform) · **Mode:** mixed · **Type:** Lead gen
- **Written:** 2026-11-30 · **Status:** complete
- Every number below is a simulated range (P10 / P50 / P90, 5,000 runs), not a forecast of fact. Lead = API sign-up with an API key; MQL = a sign-up that buys credits.

## Recommendation

1. **Option:** tldr-weighted, chosen at checkpoint 4 (10-D1).
2. **Channels:**
   - **Paid:** the TLDR AI newsletter (€11,000) and Reddit Ads (€7,000), plus a €2,000 reserve released on day 28.
   - **Organic, for 12 months:** comparison pages and a migration guide, backlinks, and developer presence on Reddit, Hacker News and X. X is organic only.
3. **Audience and role:** US AI engineers and developers building agents and LLM apps. The campaign speaks to the engineer who picks the search API and creates the key.
4. **Offer:** the ungated guide "Perplexity Search API vs Tavily, Exa and OpenAI web search" (to create), leading to **Get your API key**. Hook A leads: "Give your agent web search at $5 per 1,000 successful requests."
5. **Budget and length:** €20,000 over 56 days, 2027-02-01 to 2027-03-28. Credit purchases are read until 2027-04-27.

**If the test passes:** a 3-month scale budget from 2027-04-28. It is €32,100 at the test's run rate, or up to €55,500 in steps of at most 30%. To release it, all of these must hold:
- cost per sign-up ≤ €67 on 100+ sign-ups;
- cost per MQL ≤ €1,333 on 15+ MQLs;
- at least 3% of sign-ups buy credits;
- Perplexity accepts the lead quality.

## What it is expected to deliver

| Paid part, chosen option | P10 | P50 | P90 |
|---|---|---|---|
| Sign-ups (leads) | 129 | 368 | 874 |
| Cost per sign-up (judged first) | €19 | €46 | €118 |
| MQLs (sign-ups that buy credits) | 5 | 19 | 51 |
| Cost per MQL (low confidence) | €321 | €882 | €2,500 |
| Media spend | €15,000 | €15,000 | €20,000 |

- **Ceiling:** €667–€1,333 per MQL. This is an assumption, derived from the budget floor, because no deal value is known. Cost per MQL comes in under €1,333 in **67% of runs**. In about 1.5% of runs there is no MQL at all. [10-F1, 10-F2]
- **Media plan vs simulation:** the media plan's point estimate was €1,430 per MQL. The simulation is lower for two reasons:
  - It draws from ranges instead of single values.
  - Reddit's stop rule usually ends Reddit early, so median spend is €15,000.

  Without the stop rules, the P50 is €1,053 per MQL, and 59% of runs come in under the ceiling.
- **Organic, 12 months:** €39,800 / €41,400 / €43,200 in team time (€75/h, about 10 h/week) plus tools.
  - Organic sign-ups and MQLs are **not forecast**, because search volumes, reach per post and referral visits are unknown.
  - Leading indicators only: rankings for the comparison and migration pages, backlinks earned, and referral visits.
  - Downside: AI answers cut clicks by 58% at position one and 38.8% at position four (Ahrefs). [10-F5]
- **Paid, organic and combined:** paid is in the table above and organic is cost only. A combined cost per MQL could not be simulated, because the simulation script takes only one paid channel next to organic.
- **Cost with team hours:** paid team time adds about €2,100 at P50, roughly €900 per MQL including team time (arithmetic on the simulated figures, not a simulated output).

**Key metrics from Setup:**

| Metric | P10 / P50 / P90 |
|---|---|
| Leads | 129 / 368 / 874 |
| Cost per lead | €19 / €46 / €118 |
| MQLs | 5 / 19 / 51 |
| Cost per MQL | €321 / €882 / €2,500 |

All four are simulated.

**Break-even (assumption):** deal value and gross margin: connect HubSpot for your deal values, so there is no figure.
- Deals to break even = campaign cost (€15,000 at P50, €20,000 at P90) ÷ (deal value × gross margin).
- Deal value at which one deal pays back = campaign cost ÷ gross margin.

## Why this option

- **Lowest simulated cost per MQL** (P50 €882) and the most sign-ups of the three. approved-split comes in at €989 and reddit-read at €1,012.
- **Highest chance under the ceiling:** 67%, against 64% and 61%.
- **The cheapest channel gets the most money.** TLDR AI is the only channel whose cost per sign-up can be read cleanly. Reddit at €7,000 sits at the 30-sign-up floor, so it gives a first signal. Dropping paid X removes the channel whose cost per MQL was furthest above the ceiling (€20,800 typical).
- **Chosen by the user at checkpoint 4,** with X's €2,000 moved to Reddit.
- **No cheaper option:** none has a lower P50 cost per MQL than the pick.

## Risks and assumptions

**The three assumptions that move the result most** [10-F4]:

| Assumption | Effect on P50 cost per MQL |
|---|---|
| TLDR AI click-to-sign-up rate (rho −0.60) | €1,979 at its low end, €370 at its high end |
| TLDR AI click rate (rho −0.47) | €1,667 to €468 |
| Share of sign-ups that buy credits, 3–8% (rho −0.37) | a 2023 developer free-to-paid proxy, public data only for this API |

**Business inputs that are still assumptions:**
- **Ceiling:** €667–€1,333 per MQL.
- **TLDR AI slot price:** €2,000–€3,500. TLDR AI doesn't publish prices, and the plan implies a CPM about 9× below vendor data.
- **Exchange rate:** €1 = $1.0894 (ECB, 2026-11-30; confirm on the ECB site).
- **Team:** hourly rate €75; about 10 h/week organic and 3–4 h/week paid; tools €300 a month; who can post.
- **Deal value and gross margin:**: connect HubSpot for your deal values.

**Other risks:**
- **Modelling and copy gaps:**
  - The simulation spends the reserve from day 1; the day-28 release isn't modelled.
  - The A/B test is simulated on click rate, not on cost per sign-up.
  - Hook A is a statement and B is a question, so the test reads the hook as a whole.
- **Competitors' activity on LinkedIn and X couldn't be read,** so the channel choice rests on cost research, not on what competitors run there.
- **The proof is mixed:** there are no customer quotes, and Perplexity's own benchmarks compare against the retired API.

## Stop rules and trigger points

- **TLDR AI:** don't book the next slot if the previous send cost more than €150 per sign-up (measured 7 days after the send).
- **Reddit:**
  - Pause an ad set at €800 spent with 0 sign-ups.
  - Pause Reddit above €150 per sign-up after €2,000 or 14 days. This fires in 68% of runs, on day 16 at P50 (2027-02-16). [10-F3]
- **Day 28:** release the €2,000 reserve only to a channel under €67 per sign-up (outer limit €110). Otherwise keep it.
  - In 22% of runs TLDR AI is above €67 at that point; for Reddit it is 26%.
- **Budget changes:** at most 30% at a time, and none between 2027-02-13 and 2027-02-16 (Washington's Birthday). Confirm that a safety pause is exempt.
- **No scale** if cost per MQL is above €1,333, or fewer than 3% of sign-ups buy credits, at the 2027-04-27 read.
- **Ad fatigue:** click rate falls below 85% of its start on day 30 for TLDR AI and day 20 for Reddit. Refresh the creative before then.

## Before launch

- **Competitor prices** [10-F6, 10-D3]: list prices for Tavily, Exa and OpenAI web search, with access dates. Exa is $4–$7 per 1,000 and OpenAI $10 per 1,000 plus tokens on their pages (2026-11-30); Tavily needs its credits per search. Until every row is filled, these must not run:
  - variant B;
  - A's TLDR AI send;
  - the guide;
  - the Reddit, X and Hacker News posts that point to it.
- **TLDR AI rate card:** slot prices, formats and click rate.
- **Tracking:** the API sign-up as the conversion; credit purchases joined by account ID.
- **MQL owner:** who accepts an MQL, marketing or sales.
- **The guide page:** final URL; live by 2027-01-25; what a Search API response returns.
- **Form and ad text:** privacy policy URL, consent text and ad label (not blocking). The Reddit headline limit and button list; the TLDR AI ad spec.
- **Visuals:** placeholders only.

The full to-confirm list is in `10-recommendation.json` → `data.to_confirm`.

## Sources

- **Step files:** [01-competitors](01-competitors.md), [02-content](02-content.md), [03-ads](03-ads.md), [04-market](04-market.md), [05-brand](05-brand.md), [06-strategy](06-strategy.md), [06b-seo](06b-seo.md), [07-copy](07-copy.md), [07-verify](07-verify.md), [08-media-plan](08-media-plan.md), [08-simulation](08-simulation.md), [09-monitor](09-monitor.md).
- **Key numbers:**
  - Simulation: raw/08-sim-output.json, raw/08-sim-output-nostop.json and raw/08-sim-output-organic.json (5,000 runs). The day-by-day play-out is in raw/09-daily-*.json.
  - Cost-per-sign-up benchmarks: 04-market (sources S1–S32, vendor data, mostly US).
  - Exchange rate: ECB euro reference rate, 2026-11-30 (08-media-plan S1).
  - Perplexity's price: docs.perplexity.ai pricing, "$5.00 per 1K successful requests" (brand.md P7).
