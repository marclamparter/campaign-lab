# 10 · Final recommendation

- **Step:** 10-recommendation · **Agent:** campaign-lab (coordinator) · **Run:** runs/example-perplexity-search-api
- **Company:** Perplexity · **Product:** Perplexity Search API · **Mode:** mixed · **Type:** Lead gen
- **Written:** 2026-11-30 · **Status:** complete
- Every number below is a simulated range (P10 / P50 / P90, 2,000 runs), not a forecast of fact. Lead = API sign-up with an API key; MQL = a sign-up that buys credits. Exchange rate: €1 = $1.0894 (ECB, 2026-11-30).

## Recommendation

1. **Option:** tldr-weighted, chosen at checkpoint 4 (10-D1).
2. **Channels:**
   - **Paid:** the TLDR AI newsletter (€14,000, booked one send at a time) and an EthicalAds probe (€4,000, AI/ML topic), plus a €2,000 reserve released on day 28.
   - **Organic, for 12 months:** the free-tier guide, 2 SEO articles a month, backlinks, and a developer-relations engineer replying on Reddit and Hacker News with the affiliation disclosed.
3. **Audience and role:** US AI engineers building agents and LLM apps. The campaign speaks to the engineer who picks the search API and creates the key.
4. **Offer:** the ungated guide "What web search for agents costs after the free tier" (to create), leading to **Get your API key**. Hook A ("Web search per 1,000: Anthropic $10 plus tokens; Gemini $14 after 5,000 free a month; Perplexity $5, or $1 with Fast Search.") alternates with hook B ("Free search tiers run out…").
5. **Budget and length:** €20,000 over 56 days, 2027-02-01 to 2027-03-28. Credit purchases are read until 2027-04-27.

**If the test passes:** a 3-month scale budget from 2027-04-28: €32,100 at the test's run rate, or up to €55,500 in steps of at most 30% (€13.9k, €18.1k, €23.5k). To release it, all of these must hold:
- cost per sign-up ≤ €67 on 100+ sign-ups;
- cost per MQL ≤ €1,333 on 15+ MQLs;
- 3% or more of sign-ups buy credits;
- Perplexity accepts the lead quality.

## What it is expected to deliver

| Metric | P10 | P50 | P90 |
|---|---|---|---|
| Sign-ups (leads) | 69 | 286 | 770 |
| Cost per sign-up | €24 | €65 | €174 |
| MQLs (credit purchases) | 3 | 15 | 47 |
| Cost per MQL | €400 | €1,195 | €3,979 |

- **Against the ceiling:** P50 €1,195 is under the €1,333 ceiling, but only 52% of runs land under it. Treat it as a coin flip. The ceiling is the Setup value, still an assumption until Perplexity confirms it. In 1.3% of runs there is no MQL at all (10-F1, 10-F2).
- **Judged on cost per sign-up first** (gate €67, outer limit €107). Cost per MQL is a low-confidence range, because the credit-purchase rate is a 3–8% proxy (10-D2).
- **Organic:** €38,700–42,600 over 12 months in team time and tools (€75/h, 9–10 h a week, €300 a month; all assumptions). Its sign-ups aren't forecast, because search volumes and reach are unknown. Until they can be measured, it is read through leading indicators at months 1, 3, 6, 9 and 12 (10-F5).
  - Combined with paid (media plus 3–5 h a week of campaign time), the total cost is €60,500–65,600. Matching €1,333 per MQL would take 45–49 MQLs; paid gives 15 at P50.
  - Downside: AI answers may cut search clicks by 38–58% (recorded, not simulated).
- **Key metrics:** leads 286, cost per lead €65, MQLs 15, cost per MQL €1,195 (all P50, simulated).
- **Break-even (assumption):** deal value and gross margin are not in the inputs file. Formula: deals to break even = campaign cost (P50 €17,929, P90 €20,000) ÷ (deal value × gross margin). The deal value at which one deal pays back = campaign cost ÷ gross margin. No pipeline view.

## Why this option

- **tldr-weighted** passes the ceiling at P50 (€1,195, 52% of runs) and reads a second channel at low risk. The EthicalAds probe stops itself in 74% of runs, around day 27 (10-F3).
- **tldr-only is €19 cheaper at P50** (€1,176, 53% of runs). It still loses, because it puts all €20,000 on TLDR AI's unpublished rate card and reads nothing else. You chose tldr-weighted at checkpoint 4.
- **approved-mix** (with The Neuron) fails the ceiling at P50 (€1,408, 48%). The Neuron has no published price.

## Risks and assumptions

**The three assumptions that move the result most (10-F4):**
1. TLDR AI's click-to-sign-up rate (Spearman −0.55: €3,429 per MQL at the low end, €558 at the high end).
2. TLDR AI's price per send, which is unpublished (+0.43). The plan assumes €2,000–6,500; above about €6,500 every option fails.
3. TLDR AI's click rate (−0.42).

**Other assumptions:**
- the 3–8% credit-purchase rate;
- the €1,333 ceiling;
- organic hours, rate and tools;
- 3–5 h a week of paid campaign time;
- EthicalAds' US tier also covers CA, UK, AU, NZ and IE;
- the benchmarks are US-weighted.

**Simulator approximations:**
- The €2,000 reserve is modelled as spent from day 1, which overstates spend before day 28.
- Stop rules use a cumulative 7-day figure.
- The A/B test is read on click rate, not cost per sign-up. B wins the click-rate read at P50 by day 7 (a leading read only).

## Stop rules and trigger points

- **TLDR AI:** don't book the next send if the last one cost over €107 per sign-up, read 7 days after the send. The simulated rule fires in 26% of runs, around day 34.
- **EthicalAds:** pause at a 7-day rolling cost over €107 per sign-up after €1,500 spent, or at €500 spent with no sign-ups. It fires in 74% of runs, around day 27.
- **Day 28 (2027-02-28):** release the €2,000 reserve to an in-IDE probe if the first TLDR AI send was read and is under €107, otherwise to the channel under €67 per sign-up, otherwise keep it. No changes from 2027-02-13 to 02-16 (Presidents' Day). Budget changes of at most 30% at a time.
- **Fatigue:** refresh EthicalAds creative by day 44. TLDR AI's click rate dips from day 20.
- **No scale-up** above €1,333 per MQL or under 3% credit purchases at the 2027-04-27 read.

## Before launch

- **TLDR AI rate card** before booking. If a send costs over about €6,500, switch to secondary slots or another newsletter (10-D3).
- **Source and date every guide row:** OpenAI's allowance and price, Tavily's credits per search, AWS's allowance, other options' page-fetch prices and response fields. Until then no send goes live, because both variants promise eight sourced rows (10-D4, 10-F6).
- **The guide itself:** the final URL, live by 2027-01-25, and an owner for the monthly price refresh.
- **Tracking:** UTMs per placement, the Console sign-up as the conversion, credit purchases joined by account ID, a 30-day window.
- **From Perplexity:** confirm the €1,333 ceiling; supply the privacy URL, consent text and ad label; give deal value and margin for the break-even view; confirm the organic hours and who can post.

## Sources

Run files:
- [01-competitors](01-competitors.md), [02-content](02-content.md), [03-ads](03-ads.md), [04-market](04-market.md), [05-brand](05-brand.md)
- [06-strategy](06-strategy.md), [06a-challenge](06a-challenge.md), [06b-seo](06b-seo.md)
- [07-copy](07-copy.md), [07-verify](07-verify.md)
- [08-media-plan](08-media-plan.md), [08-simulation](08-simulation.md), [09-monitor](09-monitor.md)

Key numbers:
- Simulation (raw/08-sim-output.json, 2,000 runs) and day-by-day play-out (raw/09-daily-tldr-weighted.json).
- EthicalAds CPM from its published rate page (08m-F2).
- TLDR AI's price is unpublished (08m-F3).
- Exchange rate: ECB reference rate (04-market, data.fx).

The final verify verdict is **ready** by a coordinator check: the verifier's last fail (06-F3) was fixed in 06-strategy (06-D16) after its round-2 pass.
