# 08 Simulation: KUKA linear units, awareness, DACH

- Step: 08-simulation. Agent: simulator. Run: runs/example-kuka-linear-units. Written: 2026-11-29. Status: complete (with approximations listed under Gaps).
- Tool: cl-simulate v1.5, 5,000 runs, seed 42. Raw files: raw/08-sim-input.json, raw/08-sim-output.json. All numbers below are **simulated** and copied from the raw output, including cost per new visitor and the chance under the ceiling.

## Summary

- **Option C (chosen, €30,000, 56 days): P50 cost per new visitor €11.76 (simulated), P10–P90 €7.69–€17.83. It passes the €12 ceiling at P50, with a 52.4% chance of landing under €12 in a run.** About 2,552 new visitors at P50 (1,683–3,901); the pass is close to a coin flip, not a margin [08s-F1].
- B (€30,000, no article) fails at P50 (€12.39; 46.6% chance under €12). A on its €25,500 of modelled spend is €11.74 at P50 (52.8% under €12); its €4,500 article is not modelled and its visitors are not counted, so A's figure is not like for like [08s-F1].
- CPM (simulated, combined) P50 €48.96 for C, inside the €30–60 target; P90 €66.15 is under the €70 maximum. A and B P90 (€75.19, €73.97) are over €70 [08s-F3].
- LinkedIn reach is capped by the audience pool: P50 about 103,000 of an assumed 105,000 reachable members, frequency about 4.0 over 56 days for C's main LinkedIn part. The strategy's reach target 40,000–100,000 and frequency 6–12 cannot both hold for a pool this size [08s-F4].
- Biggest drivers: Google CPC, LinkedIn CPM, LinkedIn CTR. All three are unmeasured for DACH industrial [08s-F5].
- Break-even: deal value and gross margin MISSING; formula only [08s-F7].

## Options compared (simulated, P10 / P50 / P90)

| Metric | C (chosen) | A | B |
|---|---|---|---|
| Spend (modelled) | €30,000 | €25,500 (article €4,500 not modelled) | €30,000 |
| Impressions | 453,532 / 612,764 / 838,764 | 339,159 / 504,863 / 754,043 | 405,594 / 605,719 / 900,160 |
| CPM (combined) | €35.77 / €48.96 / €66.15 | €33.82 / €50.51 / €75.19 | €33.33 / €49.53 / €73.97 |
| Clicks | 2,248 / 3,220 / 4,823 | 1,795 / 2,796 / 4,347 | 2,014 / 3,064 / 4,733 |
| New visitors | 1,683 / 2,552 / 3,901 | 1,359 / 2,172 / 3,511 | 1,506 / 2,420 / 3,836 |
| **Cost per new visitor** | €7.69 / **€11.76** / €17.83 | €7.26 / **€11.74** / €18.76 (on €25,500 modelled spend) | €7.82 / **€12.39** / €19.92 |
| **Chance under €12 per new visitor** | 52.4% | 52.8% | 46.6% |
| LinkedIn reach (main part) | 97,031 / 102,891 / 104,736 | 99,239 / 103,751 / 104,884 | 101,937 / 104,528 / 104,970 |
| LinkedIn frequency (main part) | 2.79 / 3.99 / 6.00 | 3.07 / 4.49 / 6.81 | 3.64 / 5.43 / 8.17 |

**Cost per new visitor** is simulated per run by cl-simulate 1.5 (spend divided by new visitors in each run), and the table shows its P10 / P50 / P90 across runs. The chance under €12 is the share of runs with cost per new visitor under the ceiling.

**Combined reach and frequency** are not in the output (channels are added up per run; people overlap between channels and between C's LinkedIn parts). The table shows the main LinkedIn part. C's flex part (€7,000, days 29–56) reaches P50 80,405 on its own (frequency 1.90) but draws on the same pool, so C's LinkedIn reach is bounded by the 105,000 pool and is not the sum. Google Search (€4,000): reach 12,551 / 29,727 / 69,300, frequency about 1.03 (search users, audience size 500,000 is an assumption, so reach is indicative only).

## Funnel per option

**C by part (simulated P10 / P50 / P90):**

| Part | Spend | Impressions | Clicks | New visitors | CPM / CPC |
|---|---|---|---|---|---|
| LinkedIn main, €19,000, days 1–56 | €19,000 | 270,732 / 410,311 / 628,487 | 822 / 1,359 / 2,170 | 589 / 1,073 / 1,852 | CPM €30.23 / €46.31 / €70.18 |
| Google Search, €4,000, days 1–56 | €4,000 | 12,712 / 30,647 / 74,598 | 549 / 1,198 / 2,611 | 396 / 908 / 2,035 | CPC €1.53 / €3.34 / €7.29 |
| Flex (LinkedIn), €7,000, days 29–56 | €7,000 | 99,359 / 152,400 / 233,830 | 303 / 505 / 827 | 216 / 398 / 689 | CPM €29.94 / €45.93 / €70.45 |

Part percentiles do not add up to the combined percentiles (the script adds per run).

Awareness path: impressions, then clicks (combined CTR 0.39% / 0.52% / 0.74% includes Google), then new visitors. Path to MQLs, information only: no MQL target and the visitor-to-request rate has no source, so no MQL number is shown. A request for consultation counts as an MQL under inputs §1(a).

## Ceiling check (€12 per new visitor at P50, research-proposed, approved at checkpoint 2)

| Option | P50 cost per new visitor | Passes at P50? | Chance under €12 | Media plan expected | Gap |
|---|---|---|---|---|---|
| C | €11.76 | yes, by €0.24 | 52.4% | €12.3 | under 25%, no flag |
| B | €12.39 | no, by €0.39 | 46.6% | €12.8 | under 25% |
| A | €11.74 (on €25,500 modelled spend) | yes on modelled spend; the €4,500 article is not in it | 52.8% | €14.3 | A is simulated on €25,500, the media plan on €30,000, so the gap is not like for like |

- The media plan said no option passes at typical; the simulation puts C just under. The difference is the CPM and CTR distributions (skewed lognormal and beta around the stated P10 and P90) versus the media plan's point values. Do not read C as clearly passing: the script gives a 52.4% chance of staying under €12 (B 46.6%, A 52.8%), roughly even odds. At P90 of cost (€17.83) the ceiling is missed by about 49%.
- CPM check: C P50 €48.96 (in the €30–60 target), P90 €66.15 (under €70). Chosen option passes on CPM.
- The media plan's `gap_vs_media_plan` list is empty: new visitors (C 2,552 vs 2,431; B 2,420 vs 2,344; A 2,172 vs 2,097) and cost per new visitor are within 25%.

## Diminishing returns, saturation, fatigue, stop rules

- Audience pool: reach model uses an effective pool of 105,000 (150,000 typical audience x 0.7 reachable share) for LinkedIn, as one value, not the 80,000 / 150,000 / 300,000 range. The script takes one audience size, so the range was not run. At 105,000 the pool is nearly exhausted: P50 reach 98% of it in C's main part and 99.5% in B. A pool at 300,000 would lift reach and cut frequency; at 80,000 x 0.5 = 40,000 it would saturate and fatigue sooner. Not simulated.
- Saturation (spend where returns fall, LinkedIn €1,150/day, elasticity 0.6) is an assumption from the media plan's "pool saturates near €35,000 a month"; daily spend (€339 main, €250 flex) is below it, so spend-based saturation barely bites. The pool cap on reach does the limiting.
- Fatigue (frequency basis, half-life 4, floor 0.6, assumption): C's main LinkedIn part reaches the warn band (CTR x 0.85) in 57% of runs, P50 day 44; the refresh band (x 0.70) in 0.5% of runs. A: warn in 72% of runs (P50 day 42). B: warn in 87.5% (P50 day 37), refresh in 5.1% of runs (P50 day 51). More LinkedIn money (B) means more fatigue. Final CTR multiplier C: 0.77 / 0.84 / 0.90.
- Stop rules modelled as flags (action `flag`, not `pause`, so results show the full spend): low CTR (below 0.20% for 3 days from day 10) fires in 2.7% of C's LinkedIn runs; CPC above €9.60 (the €12 ceiling x 0.8 new-visitor share) for 14 days from day 14 fires in 82.7% of runs, day 27 (LinkedIn clicks alone cost more than the ceiling allows; Google at about €3.34 per click carries the blend). Rules not expressible as script metrics: CPM above €70 for 7 days, cost per new visitor above €12 rolling 14 days, frequency above 3 per 7 days (the script's frequency is cumulative). These stay as manual rules.

## Option C: staged release (approximation)

The €7,000 held to day 28 is modelled as a third part, LinkedIn, €7,000 over 28 days (€250 a day) with `start_day` 29, added to the LinkedIn main part and Google. **This is an approximation**, per the learnings lesson on staged plans:
- cl-simulate takes a start day per part but has no gate. The release rule (to Google while cost per new visitor is at or under €12 and Google is budget-limited, else LinkedIn) is not modelled; the flex always goes to LinkedIn, the media plan's default.
- The flex part runs its own random draws and shares the audience pool only by reach bounds, not jointly with the main part, so LinkedIn reach and frequency for C are approximate.
- A scenario with flex released to Google (capacity range €2,000–8,000, typical €4,500) was not run: Google CPC is the largest driver and the capacity of linear-unit terms is MISSING.

## Break-even (assumption)

Deal value and gross margin are MISSING in inputs §9; nothing is filled in. Formula (gross profit, not revenue and not ROI):

- deals to break even = campaign cost / (deal value x gross margin), rounded up
- deal value at which one deal pays it back = campaign cost / gross margin
- Campaign cost (spend basis, from the script): C €30,000 (P50 and P90), B €30,000, A €25,500 modelled (the article is not in the model).
- Deals: MISSING. Deal value for one deal: MISSING. Status: missing. It never changes the ceiling check.

## Pipeline view

Not shown: no confirmed deal values (the cost per MQL and MQL funnel are also out of scope for this awareness run).

## Sensitivity (top 3 per option, new visitors, simulated)

| Option | Driver 1 | Driver 2 | Driver 3 |
|---|---|---|---|
| C | Google CPC: P50 4,100 at low decile, 1,826 at high (swing -2,274, rho -0.69) | LinkedIn CPM: 3,360 vs 2,058 (-1,302, -0.39) | LinkedIn CTR: 2,110 vs 2,986 (+876, 0.29) |
| A | Google CPC: 3,740 vs 1,483 (-2,257, -0.69) | LinkedIn CPM: 2,972 vs 1,655 (-1,317, -0.43) | LinkedIn CTR: 1,734 vs 2,672 (+938, 0.32) |
| B | Google CPC: 4,138 vs 1,754 (-2,384, -0.65) | LinkedIn CPM: 3,333 vs 1,770 (-1,562, -0.46) | LinkedIn CTR: 1,892 vs 3,016 (+1,124, 0.35) |

LinkedIn new-visitor share is the next driver (swing +758 to +986). What firms them up: a LinkedIn Campaign Manager forecast and week-1 actuals for CPM and CTR; Google keyword planner for linear-unit CPC and capacity; the new-visitor share from UTM plus platform counts.

## A/B sample size (hook, C's LinkedIn part, winning metric CTR)

Strategy sets cost per new visitor as the winning metric with CTR as tie-break; the script tests on CTR only. For a 20% relative CTR lift at 95% confidence and 80% power, each variant needs 124,558 impressions. The expected volume per variant is 135,295 / 205,162 / 313,994 impressions (P10 / P50 / P90): the sample is reached in 93.6% of runs, a winner is called in 46.6% of runs (P50 on day 37 among those), correct in 99.7% of the calls. **Yes, the hook can be called within the campaign on CTR, in about half of runs; a call on cost per new visitor is not simulated.** A test on a smaller lift (below 20%) cannot be called.

## Trigger points (LinkedIn main part, cumulative, simulated)

- CTR below 0.257% by day 7 (P10): hook weaker than planned; switch to the stronger variant or a new hook (day 14: 0.255%; day 28: 0.251%).
- CPC above €22.2 by day 7 (P90; day 14 €22.3, day 28 €22.5): narrow audience, check relevance.
- Google CPC above €7.14 by day 7 (P90): tighten keywords, apply the €6 max CPC; Google CTR below 2.56% by day 7: rewrite ads.
- CPM above €70 for 7 days after day 7: broaden the audience before changing the bid (strategy rule).
- Cost per new visitor above €12 rolling 14 days from day 14: pause the weaker hook, move up to 30%; both above by day 28: shift to reach and report as missed. At the day-28 gate release the flex to Google only while Google is budget-limited and at or under €12.
- LinkedIn CTR multiplier below 0.85 (about day 44 at P50, day 32 at P10): prepare new creative; below 0.70: refresh now.
- Reach near 100,000 members with frequency above 3 per 7 days: widen the audience before spending more.

## Assumptions (all unconfirmed; none are US-based; no market factor applied)

| Name | Range (P10-P90) | Source | Type |
|---|---|---|---|
| LinkedIn CPM | €30-70 | S4, S5 of 08-media-plan (EMEA proxy, not DACH) | proxy |
| LinkedIn CTR | 0.25%-0.45% | S4, S6 (EMEA proxy) | proxy |
| LinkedIn new-visitor share | 0.6-1.0 | assumption (UTM + platform data) | assumption |
| Google CPC | €1.5-7.0 | S7, S8 (DACH proxy, not industrial) | proxy |
| Google CTR | 2.5%-6% | assumption | assumption |
| Google new-visitor share | 0.6-0.95 | assumption | assumption |
| LinkedIn effective pool | 105,000 (single value: 150,000 x 0.7) | 08-media-plan reach_model | assumption |
| Google audience size | 500,000 (single value) | assumption (no source) | assumption |
| LinkedIn saturation | €1,150/day, elasticity 0.6 | assumption from scale_budget note | assumption |
| Google saturation | €80/day, elasticity 0.5 | assumption from capacity range | assumption |
| Fatigue LinkedIn | frequency, half-life 4, floor 0.6 | assumption | assumption |
| Fatigue Google | days, half-life 40, floor 0.9 | assumption | assumption |
| A/B lift of variant B | 0.9-1.3 | assumption | assumption |
| Deal value, gross margin | MISSING | inputs §9 | missing |

## Gaps

- MISSING: LinkedIn audience size for the segment and its range (80,000 / 150,000 / 300,000 not run as scenarios; one effective pool of 105,000 used); DACH industrial CPM, CTR and CPC; Google volume and capacity for linear-unit terms; deal value and gross margin; visitor-to-request rate.
- Flex gate approximated (see above); the script gives no combined reach or frequency (channels are added up per run, people overlap). Cost per new visitor, its ceiling check and the chance under €12 are simulated by cl-simulate 1.5.
- Option A's €4,500 article is not modelled (visitors not counted, views MISSING); A is shown on its €25,500 of modelled spend only, so its cost per new visitor is not like for like with B and C.
- Google reach is indicative only (audience size is a placeholder).
- Model limits: one draw per assumption per run, Poisson impressions, Binomial clicks, no seasonality (Easter weeks, fairs), no creative refresh after fatigue, CPM-based new visitors from the clicks of that part only, no overlap between LinkedIn parts and Google.
- Ranges are P10-P90 of simulated runs, not forecasts; P50 is the typical outcome.

## Sources

Inputs only; no new web sources. 1. runs/example-kuka-linear-units/08-media-plan.json (S4-S8, S11 of that file, accessed 2026-11-29). 2. runs/example-kuka-linear-units/06-strategy.json. 3. companies/kuka/inputs.md. 4. raw/08-sim-output.json (simulated). Source IDs S4-S8 in this report refer to the media plan's own list.
