# 08 Simulation

Step: 08-simulation | Agent: simulator | Run: runs/example-perplexity-search-api | Written: 2026-11-30 | Status: partial (paid part simulated; organic costed, not simulated)

## Summary

- Chosen option tldr-weighted (TLDR AI €16,000 including the €2,000 reserve, EthicalAds €4,000), 2,000 runs: cost per MQL P50 **€1,195** (P10 €400, P90 €3,979) against the €1,333 ceiling (assumption). P50 passes; 52% of runs are under the ceiling, so it is close to a coin flip [S3, simulated, 08s-F1].
- Sign-ups P50 286 (P10 69, P90 770) at €65 each (P10 €24, P90 €174); MQLs P50 15 (P10 3, P90 47). In 1.3% of runs there is no MQL at all.
- tldr-only: €1,176 per MQL at P50 (P10 €357, P90 €4,048), 53% under the ceiling; with paid hours €1,292 [08s-F3]. One unpublished price carries all spend.
- Stop rules end EthicalAds in 74% of runs (P50 day 27) and TLDR AI in 26% (day 34) [08s-F4].
- Organic (12 months) €38,700-€42,600 is costed, not simulated; its volumes are not found. Break-even is not found.
- P50 is the typical outcome, not a forecast.

## Options compared (paid part, media-cost basis)

| Metric | tldr-weighted P10 / P50 / P90 | tldr-only P10 / P50 / P90 |
|---|---|---|
| **Cost per MQL** | €400 / **€1,195** / €3,979 | €357 / **€1,176** / €4,048 |
| MQLs | 3 / 15 / 47 | 2 / 16 / 55 |
| Sign-ups (leads) | 69 / 286 / 770 | 61 / 309 / 921 |
| Cost per sign-up | €24 / €65 / €174 | €22 / €65 / €199 |
| Spend (with stop rules) | €11,643 / €17,929 / €20,000 | €12,143 / €20,000 / €20,000 |
| Clicks | 5,705 / 16,922 / 39,474 | 5,962 / 18,731 / 45,987 |
| Under €1,333 | 52% | 53% |
| Cost per MQL, total basis (media + 3-5 h/week at €75/h) | not given by script for the mix | €397 / €1,292 / €4,940 |

## Funnel per option

- **tldr-weighted:** 2.6M impressions (P50) to 16,922 clicks to 286 sign-ups to 15 MQLs. TLDR AI part: 264 sign-ups, €61 each, 13 MQLs, average frequency 2.2. EthicalAds part: 12 sign-ups (P10 4, P90 57), €161 each, 1 MQL; cost per MQL on that part is undefined in 47% of runs.
- **tldr-only:** 2.5M impressions, 18,731 clicks, 309 sign-ups, 16 MQLs; reach P50 about 1.02M of 1.15M subscribers, frequency 2.5 (P90 4.3).
- Paid team time 3-5 h/week at €75/h (assumption): P50 €2,305 on tldr-only (€2,334 on the TLDR AI part of tldr-weighted).

## Organic part (12 months, mixed mode): costed, not simulated

- Cost: 9-10 h/week × €75/h + €300/month tools = €38,700-€42,600 (assumption; inputs §8 not found) [S1].
- **not found:** search volumes, reach per Reddit and Hacker News post, referral visits per link. Sign-ups and MQLs are not forecast. Leading indicators only (guide visits, indexed articles, position moves, backlinks placed, replies) - they are not MQLs.
- **Downside:** AI answers cut clicks 38-58% [S2]. With no organic click forecast there is no downside number; read it as a 38-58% haircut on whatever the month-3 and month-6 reviews show.
- **Combined (paid + organic):** not computed. Cost basis: media €20,000 + paid hours €1,800-€3,000 + organic €38,700-€42,600 = €60,500-€65,600 [S1]; at €1,333 per MQL that needs 45-49 MQLs, against paid P50 15 (P90 47). The paid part alone does not carry this; organic would need to deliver most of it. No synergy is modelled.

## Ceiling check

€1,333 per MQL is an assumption until confirmed. tldr-weighted P50 €1,195 passes (10% under); 52% of runs pass (script ceiling check €1,250 at option level, table €1,195 used). tldr-only P50 €1,176 passes, 53%. Cost per sign-up: 74% (tldr-weighted) and 71% (tldr-only) of runs under €107. P90 is about three times the ceiling in both. Media plan check: media plan P50 €1,281 / 14 MQLs vs €1,195 / 15 here (7% and 7%); tldr-only €1,250 vs €1,176 (6%). No gap over 25%. The ceiling covers the paid part only.

## Break-even (assumption)

Deal value and gross margin are not in inputs §9: **: connect HubSpot for your deal values**. Formula: deals to break even = campaign cost / (deal value × gross margin), rounded up; deal value for one deal = campaign cost / gross margin. Campaign cost basis: spend P50 €17,929 (P90 €20,000) for tldr-weighted; total cost P50 €22,097 (P90 €22,879) for tldr-only. Gross profit, not revenue and not ROI; it never changes the ceiling check.

## Pipeline view

Not shown: no confirmed deal values.

## Sensitivity (top 3, cost per MQL, tldr-weighted)

1. TLDR AI click-to-sign-up (0.5-3%): P50 €3,429 at the low decile, €558 at the high (rank correlation -0.55). Firm up with the first send's landing-page data.
2. TLDR AI price per slot (€2,000-€6,500, unpublished): €571 at low, €2,232 at high (+0.43). Get the rate card.
3. TLDR AI CTR (0.4-1.5%): €2,325 at low, €780 at high (-0.42).
Next: sign-up to credit purchase 3-8% (€2,384 to €765). tldr-only order: click-to-sign-up, CTR, price.

## Diminishing returns and ad fatigue

- Saturation: TLDR AI returns fall above €400 a day, EthicalAds above €200 (assumptions). Daily budgets are about €286 and €71, so saturation costs little here.
- Fatigue (CTR multiplier = 0.6 + 0.4 × 0.5^(days/half-life)): TLDR AI half-life 28 days, below 0.85 on day 20, 0.70 at day 56. EthicalAds half-life 21 days, below 0.85 on day 16, below 0.70 on day 44 (0.67 at the end). Refresh EthicalAds creative before day 44.

## Stop rules

- Cost per sign-up above €107 for 7 days after day 28 (TLDR AI) or day 21 (EthicalAds): pause. Fires on TLDR AI in 26% of runs (tldr-only 29%), on EthicalAds in 74% (P50 day 27). Cumulative figure used as an approximation of the 7-day rolling figure.
- Day-28 reserve is folded into TLDR AI from day 1; the gate is not simulated.

## A/B sample size

Hook test on CTR (variable: hook; MDE 20%, 95% confidence, 80% power): 48,271 impressions per variant needed; expected P50 about 1.05M per variant on TLDR AI, so the sample is reached in all runs. A winner is called in 81% of runs (tldr-only 84%), at P50 by day 7; a true 20% lift is called correctly. Callable within the campaign. Clicks-to-sign-up is the weaker lever and is not tested here.

## Trigger points

- CTR below 0.46% cumulative by day 7 (P10): change the hook.
- Sign-ups below 11 by day 7 or 23 by day 14 on TLDR AI: check tracking and the landing page before budget.
- 7-day cost per sign-up above €107 on a thin channel after day 28 (day 21 EthicalAds): pause it; do not book the next send.
- Cost per MQL above €1,333 for 5 days once purchases are read: pause and review the lead-to-MQL rate with Sales.
- Leads above P90 (217 by day 14 on TLDR AI): if Sales confirms quality, scale by at most 30%.

## Assumptions

| Name | Range | Source |
|---|---|---|
| TLDR AI price per slot | €2,000-€6,500 | assumption, unpublished; US-based, no market factor |
| TLDR AI opens per send | 440,000-564,000 | S1 (publisher claim) |
| TLDR AI CTR | 0.4-1.5% | S1 (Idlen 0.8-1.5%, low end assumption); US-based |
| TLDR AI click-to-sign-up | 0.5-3% | assumption |
| EthicalAds CPM | €4.3-€6.6 | S1 ($5.25-$8.00 less 10%, ÷1.0894); US-based |
| EthicalAds CTR | 0.08-0.3% | S1 (network 0.12%); US-based |
| EthicalAds click-to-sign-up | 1-4% | assumption |
| Sign-up to MQL (credit purchase) | 3-8% | S1 (free-to-paid proxy) |
| A/B lift B | 0.9-1.3 | assumption |
| Paid team hours | 3-5 h/week at €75/h | assumption (inputs §8 not found) |
| Organic | 9-10 h/week at €75/h, €300/month | assumption |
| Ceiling | €1,333 per MQL | assumption until confirmed |
| FX | €1 = $1.0894 | S1 (ECB 2026-11-30) |

## Gaps

- From public Google search data. Connect Google Ads Keyword Planner API for more depth.
- Connect HubSpot for your deal values.
- Run in paid mode with organic costed from the media plan, because mixed mode needs organic volumes.
- No ad account or CRM connected: from public data; connect an ad account and CRM for observed CPC, CTR and lead-to-MQL.
- Model is simple: one draw per run per assumption, no seasonality, no creative refresh after fatigue, no synergy.

## Sources

1. S1: 08-media-plan.json (earlier step, this run), 2026-11-30.
2. S2: 04-market.json (earlier step, this run), AI-answer click loss 38-58%.
3. S3: raw/08-sim-output.json, cl-simulate v1.5, 2,000 runs, seed 42.
