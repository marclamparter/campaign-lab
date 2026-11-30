# 08 Simulation (simulator)

- Run: runs/example-perplexity-search-api · Company: perplexity · Product: search-api · Mode: mixed · Written: 2026-11-30 · Status: partial (see Gaps)
- Simulated with `cl-simulate` 1.5, 5,000 runs, seed 42. Every number below is **simulated** (P10 / P50 / P90), not a forecast. €1 = $1.0894 (ECB, 2026-11-30), the media plan's rate, used for every dollar benchmark.
- Files: raw/08-sim-input.json and raw/08-sim-output.json (paid, three options), raw/08-sim-input-organic.json and raw/08-sim-output-organic.json (organic cost and hours), raw/08-sim-input-nostop.json and raw/08-sim-output-nostop.json (chosen option without stop rules).

## Summary

- **Chosen option tldr-weighted (TLDR AI €11,000 + €2,000 reserve, Reddit €7,000, X ads €0; 56 days from 2027-02-01):** sign-ups 129 / 368 / 874 (P10 / P50 / P90), cost per sign-up €18.75 / €45.87 / €118, MQLs 5 / 19 / 51, cost per MQL €321 / €882 / €2,500 (low confidence: the sign-up to credit-purchase rate of 3-8% is a proxy). In 1.5% of runs there is no MQL at all.
- **Ceiling (€1,333 per MQL, assumption; decides pass or fail for the paid part only):** P50 €882 passes; the chance of being under €1,333 is 67%. P50 does not reach the low end of the range, €667. The media plan said the same option misses by 7% (€1,430): see the gap check below.
- **Why the plan and the simulation differ:** in 68% of runs the Reddit stop rule (cost per sign-up above €150 after day 14) pauses Reddit at about €2,000 spent, so the median run spends €15,000 of the €20,000, and Reddit gives about 10 sign-ups, not 30. Without stop rules the same option gives €1,053 per MQL at P50 and still passes.
- **Comparison:** approved-split €989 and reddit-read €1,012 per MQL at P50; both also pass at P50 in this model, tldr-weighted is lowest. The ordering matches the media plan; the levels do not.
- **Cost per sign-up gate (€67; €110 outer limit):** P50 €45.87, so the gate is met at the typical outcome; at day 28 TLDR AI is above €67 in 22% of runs (above €110 in 6.5%), Reddit above €67 in 26% (above €110 in 14%).
- **Organic (12 months, €75/h plus €300/month tools):** cost €41,432 (P10 €39,833, P90 €43,187) for O-plan, €25,838 (€24,279-€27,629) for O-lean. **Organic sign-ups and MQLs are not simulated**: search volumes, reach per Reddit, X and Hacker News post and referral visits per link: public data only, so there is no sourced input. Leading indicators are not reported for the same reason.
- **Break-even (assumption):** deal value and gross margin: connect HubSpot for your deal values; formula only.
- Biggest driver of cost per MQL: click-to-sign-up on TLDR AI, then its CTR, then the sign-up to credit-purchase rate.

## Options compared (P10 / P50 / P90, paid part, media basis)

| Metric | tldr-weighted (chosen) | approved-split | reddit-read |
|---|---|---|---|
| Cost per MQL (€, main) | 321 / **882** / 2,500 | 367 / **989** / 2,976 | 394 / **1,012** / 3,036 |
| Chance under €1,333 | 67% | 64% | 61% |
| MQLs | 5 / 19 / 51 | 4 / 15 / 39 | 3 / 14 / 37 |
| Cost per sign-up (€) | 18.75 / 45.87 / 118 | 21.54 / 51.31 / 132 | 22.42 / 53.06 / 135 |
| Sign-ups (leads) | 129 / 368 / 874 | 99 / 282 / 677 | 92 / 266 / 630 |
| Clicks | 11,626 / 25,558 / 44,962 | 9,104 / 19,526 / 34,893 | 8,368 / 18,590 / 33,820 |
| Spend (€) | 15,000 / 15,000 / 20,000 | 12,857 / 12,857 / 17,857 | 12,143 / 12,143 / 18,571 |
| No MQL in the run | 1.5% | 2.2% | 2.0% |

Budgets are €20,000 each (TLDR AI includes the €2,000 reserve; the day-28 gate is not simulated, see Gaps). Spend is below budget because stop rules pause channels.

## Funnel per option

**tldr-weighted (chosen).** Impressions 2.16M / 3.15M / 4.89M; CTR 0.43% / 0.77% / 1.28%; cost per click €0.37 / €0.65 / €1.22.

| Part | Spend | Sign-ups | MQLs | Cost per sign-up | Cost per MQL | Under €1,333 |
|---|---|---|---|---|---|---|
| TLDR AI (€13,000) | €13,000 fixed | 106 / 326 / 833 | 4 / 17 / 49 | €15.6 / 39.9 / 123 | €260 / 765 / 2,600 | 72% |
| Reddit (€7,000) | €2,000 / 2,000 / 7,000 | 2 / 10 / 103 | 0 / 1 / 6 | €67 / 200 / 667 | €778 / 2,000 / 3,500 (48% of runs: no MQL) | 16% |

- Paid and organic side by side: paid cost per MQL €882 (media). Team hours: 24-32 h over 8 weeks, €1,793 / €2,083 / €2,405 (script, carried on the TLDR AI part). Indicative total with hours at P50: about €17,100 ÷ 19 MQL, roughly €900 per MQL (arithmetic on the script's percentiles, not a simulated percentile; the script does not add team cost to a channel mix at option level). Organic part: €41,432 for 12 months at about 10 h a week, no MQLs simulated. **Combined cost per MQL is not computed**: organic MQLs are unknown, so any combined figure would be the paid MQLs against all the cost; the plan's combined total cost is €62,450-€65,000 (information only, never the pass or fail).
- X is organic only: no X ads.

**approved-split.** Impressions 1.71M / 2.55M / 4.31M; ceiling check P50 €989, passes; X (€3,000) gives about 1 sign-up (P50 cost per sign-up €429).

**reddit-read.** Same shape; P50 €1,012; organic O-lean (€25,838 for 12 months, 5.5-6.5 h a week).

**Variant, chosen option without stop rules:** spend €20,000; sign-ups 141 / 367 / 858; cost per sign-up €23.3 / €54.5 / €142; MQLs 6 / 19 / 49; cost per MQL €408 / €1,053 / €3,333; chance under €1,333 is 59%.

## Ceiling check

Ceiling €1,333 per MQL (top of €667-€1,333, assumption, companies/perplexity/inputs.md, "research decides"). Tests the paid part on the media basis.

| Option | P50 cost per MQL | Passes €1,333 at P50 |
|---|---|---|
| tldr-weighted | €882 (67% of runs under) | yes |
| approved-split | €989 (64% of runs under) | yes |
| reddit-read | €1,012 (61% of runs under) | yes |

Per channel for the chosen option: TLDR AI passes (P50 €765, 72% under), Reddit fails (P50 €2,000 on the few runs that produce MQLs, 16% under). The pass depends on TLDR AI converting at the assumed rates; the slot price is an assumption (not published).

## Gap check against the media plan (more than 25%)

| Option | Metric | Media plan | Simulated P50 | Why |
|---|---|---|---|---|
| tldr-weighted | cost per MQL | €1,430 | €882 (-38%) | Plan used typical point values and 4.9% credit purchase; the simulation uses distributions (mean 5.5%) and pauses Reddit in 68% of runs. Without stop rules €1,053 (-26%). |
| tldr-weighted | MQLs | 14 | 19 (+36%) | Same reasons |
| tldr-weighted | sign-ups | 285 | 368 (+29%) | Distribution skew; Reddit paused |
| tldr-weighted | Reddit sign-ups | 30 | 10 (-67%) | Stop rule at €150 per sign-up |
| approved-split | cost per MQL | €1,780 | €989 (-44%) | As above |
| reddit-read | cost per MQL | €1,880 | €1,012 (-46%) | As above |

I kept the media plan's assumptions unchanged. Treat the simulated levels as the optimistic side until the TLDR AI rate card and click-to-sign-up are measured.

## Break-even (assumption)

Status: missing. Deal value: connect HubSpot for your deal values, gross margin not found (inputs §9). Deals to break even = campaign cost ÷ (deal value × gross margin), rounded up. Deal value for one deal to pay back = campaign cost ÷ gross margin. Campaign cost basis here is spend: tldr-weighted P50 €15,000, P90 €20,000; approved-split €12,857 / €17,857; reddit-read €12,143 / €18,571. Gross profit, not revenue and not ROI; it never changes the ceiling check.

## Pipeline view

Not shown: no confirmed deal values.

## Sensitivity (chosen option, cost per MQL)

1. TLDR AI click-to-sign-up (0.5-3%, assumption): Spearman -0.60; P50 €1,979 at the low decile, €370 at the high (swing -€1,609). Firm it up by measuring click-to-sign-up on the first send.
2. TLDR AI CTR (0.4-1.5%): -0.47; €1,667 vs €468. The TLDR AI click rate is not published.
3. Sign-up to credit-purchase rate (3-8%, free-to-paid proxy): -0.37; €1,500 vs €536. Confirm with Perplexity's own data on credit purchases.
4. TLDR AI price per slot (€2,000-€3,500, unpublished): +0.21; €645 vs €1,250. Get the rate card. Reddit assumptions barely move the total because Reddit is paused early and small.

## Diminishing returns, fatigue, stop rules

- Reddit: saturation above €150 a day (elasticity 0.7); the plan spends €125, so it has no effect on the chosen option. Fatigue (half-life 28 days, floor 0.6): CTR multiplier 0.70 at day 56; warn band reached on day 20.
- TLDR AI: no saturation input (the plan gives no send cap): not modelled. Fatigue is my assumption (half-life 28 days, floor 0.7, repeat sends to the same readers): multiplier 0.78 at day 56, warn band on day 30.
- Stop rules modelled as pause: TLDR AI cost per sign-up above €150 from day 14 for 3 days (fires in 7% of runs, day 16); Reddit the same (fires in 68% of runs, day 16). The "€800 spent with 0 sign-ups" rule is not modelled (the script cannot combine two conditions).
- Day-28 gate (€67, outer limit €110): modelled as a flag only (no release logic).

## A/B sample size (hook A vs B; script metric: CTR; planned winner metric: cost per sign-up)

- TLDR AI: 47,741 impressions per variant needed (20% minimum lift, 95%, power 80%); expected 1.33M, reached in 100% of runs, winner called in 84% (P50 on day 7). Callable.
- Reddit: 61,353 impressions per variant needed; expected 134,679 (P10 33,168, P90 939,106); sample reached in 74% of runs, winner called in 46%. Callable only in about half of runs, because the stop rule shrinks Reddit's volume.
- The script tests CTR; a test on cost per sign-up needs far more sign-ups per variant than the 30-ish a variant gets here, so a call on cost per sign-up is not possible inside the campaign.

## Trigger points (chosen option, whole mix; from the script's TLDR AI part and my reading)

- Day 7: TLDR AI cumulative CTR below 0.46% -> change the hook (below P10); sign-ups below 14 (P50 46) -> check tracking and the landing page first.
- Day 14: sign-ups below 29 (P50 90) -> check tracking; cost per sign-up above €112 -> apply the stop rule.
- Day 28 gate: release the €2,000 reserve only to a channel at or under €67 per sign-up (P50 TLDR AI €37.6); €110 is the outer limit. If both are above €110, do not release.
- Reddit above €150 per sign-up after day 14 (68% of runs): pause it, as the plan says, and do not refill from TLDR AI before the day-28 gate.
- Cost per MQL above €1,333 for 5 days once at least 5 MQLs exist: pause and review quality with Sales. MQLs read to 2027-04-27.
- Organic: month 3 indexed pages and organic sign-ups by UTM; month 6 cut the weakest activity; month 12 total-cost cost per MQL against the ceiling.

## Assumptions (all assumptions until confirmed; US vendor data, market is US, `market_factor` 1.0)

| Name | Range | Source |
|---|---|---|
| EUR/USD | 1.0894 | S1 ECB 2026-11-30 |
| TLDR AI price per slot | €2,000-€3,500 | assumption implied by 06-D4; unpublished (S2) |
| TLDR AI opens per slot | 540,000-564,000 | S2, S11, unaudited claim |
| TLDR AI CTR | 0.4%-1.5% | S6, low end assumption (US) |
| TLDR AI click-to-sign-up | 0.5%-3% | assumption |
| Reddit CPC | €0.55-€3.70 | S7, S8 (US) |
| Reddit CTR | 0.3%-1.2% | S7, S9 (US) |
| Reddit click-to-sign-up | 0.25%-1.5% | assumption, checked against S5 |
| X CPC / CTR / click-to-sign-up | €1.90-€8.20 / 0.5%-1.2% / 0.15%-1% | S6, S7, assumption (approved-split, reddit-read) |
| Sign-up to credit purchase | 3%-8% | S10 proxy (OpenView 2023), public data only |
| TLDR AI fatigue | half-life 28 days, floor 0.7 | assumption by the simulator |
| Reddit and X fatigue, saturation | per media plan | assumption |
| A/B lift B | 0.9-1.3 | assumption |
| Hourly rate | €75 | assumption (06-D8), inputs §8 not found |
| Paid team hours | 3-4 h a week (3-5, 4-5 for the others) | 08-media-plan.json |
| Organic hours | 9.5-10.5 h a week (lean 5.5-6.5), tools €300 a month | 08-media-plan.json, 06-D8 |
| Deal value, gross margin | not found | inputs §9 |

## Gaps

- **No two-channel paid part inside a mixed option:** `cl-simulate` takes one paid block in a mixed option, not a channel mix. Paid (TLDR AI + Reddit [+ X]) and organic therefore ran as separate files; the script's own combined result does not exist. Say so wherever combined appears.
- **Organic outputs not simulated:** organic accounts need a reach per post, so I used a near-zero placeholder (1-2 impressions per post); the organic leads, MQLs and cost per MQL in raw/08-sim-output-organic.json are therefore meaningless and are not reported. Only cost and hours come from it. No SEO block (volumes could not be read), so no organic downside scenario (click loss 38-58%, S12) could be run.
- Team hours sit on the TLDR AI part only, so option-level total cost and `cost_per_mql_total` are not given by the script.
- Reserve (€2,000) is added to the TLDR AI budget from day 1 (as in the media plan), not released at day 28; TLDR AI is spread evenly over 56 days, not as 4 sends; the whole-slot rounding is not modelled.
- Model is simple on purpose: one draw per assumption per run, no seasonality, no creative refresh after fatigue, no synergy between channels.

## Sources

S1 ECB reference rates 2026-11-30; S2 TLDR advertise page; S5 Toolradar 2026-04-23; S6 Idlen 2026-01-20; S7 daily.dev 2026-10-29; S8, S9 benchmarks/channels.md; S10 Lenny's Newsletter / OpenView 2023-08-01; S11 Dupple 2026-04-24; S12 Ahrefs 2026-02-04. All copied from 08-media-plan.json.
