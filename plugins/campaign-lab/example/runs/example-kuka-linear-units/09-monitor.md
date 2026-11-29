# 09 Monitor (simulated): KUKA linear units, awareness, DACH

Header: step 09-monitor · agent monitor · run runs/example-kuka-linear-units · written 2026-11-30 · status partial (A and B day-level values and the Google part not extracted; see Gaps)
Runs: 5,000 (seed 42), day-by-day mode of cl-simulate. All numbers are simulated, not forecasts; P10/P50/P90 are over runs.

## Summary
- C (chosen, €30,000, 56 days, LinkedIn €19,000 + Google €4,000 + flex €7,000 from day 29 as an approximation with no gate). Impressions by day 56: P50 612,764 (P10 453,532 / P90 838,764). Spend is fixed by design.
- Cost per new visitor (derived from fixed spend and simulated new visitors, end of run only): €7.69 / €11.76 / €17.83. P50 passes the €12 ceiling by €0.24; P90 fails.
- Hook A/B (CTR only): not enough data to call by day 28 (about 11% of runs have called). A winner is called in about 47% of runs by day 56. No call is made before the sample is reached.
- Modelled flags: LinkedIn CPC above €9.60 fires in 83% of runs at day 27. The cap sits below the typical LinkedIn CPC (about €13), so it is a flag that is almost always on. LinkedIn CTR below 0.2% fires in 2.7% of runs, median day 12.5.
- Fatigue: LinkedIn CTR multiplier crosses the warn band (0.85) at P50 day 44; the refresh band (0.70) is rare (0.5% of runs), P50 day 53.

## Per option

### C: weekly view (whole mix, P10 / P50 / P90)

| Day | Spend | Impressions | Clicks | LinkedIn CTR (cum., P50) | LinkedIn CPC (P50) | LinkedIn fatigue (P50) |
|---|---|---|---|---|---|---|
| 7 | €2,875 | 38,067 / 56,468 / 83,770 | 224 / 355 / 573 | 0.357% (0.257–0.479%) | €12.98 | 0.985 |
| 14 | €5,750 | 76,109 / 112,954 / 167,534 | 452 / 704 / 1,132 | 0.353% (0.255–0.472%) | €13.09 | 0.966 |
| 28 | €11,500 | 152,137 / 225,780 / 335,366 | 888 / 1,382 / 2,217 | 0.346% (0.251–0.460%) | €13.37 | 0.924 |
| 56 | €30,000 | 453,532 / 612,764 / 838,764 | 2,248 / 3,220 / 4,823 | 0.330% (0.241–0.441%) | €13.98 | 0.841 |

Notes: the daily file has spend, impressions and clicks for the whole mix; CTR, CPC and fatigue are the LinkedIn part. Leads and MQLs are zero throughout (awareness input has no click-to-lead). Reach, frequency, CPM and new visitors are not in the daily output by day; end-of-run values only:

| Metric (end of run, P10 / P50 / P90) | Value |
|---|---|
| New visitors | 1,683 / 2,552 / 3,901 |
| Cost per new visitor (derived) | €7.69 / €11.76 / €17.83 |
| CPM | €35.77 / €48.96 / €66.15 |
| LinkedIn reach (main pool) | 97,031 / 102,891 / 104,736 |
| LinkedIn frequency | 2.79 / 3.99 / 6.00 |

Derived cost per new visitor by day is not available: the simulator gives new visitors only at the end of the run. The per-day spend pacing is set by the model (light week 1), not even.

Key days (P50 path, from the LinkedIn part):
- Day 27: CPC flag fires (the cumulative CPC rule, as modelled).
- Day 41: A/B winner called B in the P50 path.
- Day 44: fatigue warn band (P50 crossing).
- Day 53: refresh band (P50 crossing).
- Day 56: P10 path calls B on the last look.

Where the paths diverge: P10 (ranked by clicks) calls B on day 56; P50 calls B on day 41; P90 makes no call.

### C: A/B result (hook, CTR only)
- Winning metric: CTR (the pre-defined metric). Sample: 124,558 impressions per variant (sample reached in 94% of runs).
- Share of runs with a winner called: day 7 0%, day 14 0.1%, day 28 11%, day 56 47%.
- Decision: not enough data to call by day 28. The call is held to the last look at day 56 and only if the sample is reached and significant.
- No cost-per-new-visitor call is simulated.

### C: Fatigue
- Frequency-based basis (half-life 4, floor 0.6). Warn (0.85) at P50 day 44 (P10 32, P90 54), reached in 57% of runs. Refresh (0.70) at P50 day 53 (P10 44, P90 56), reached in 0.5% of runs. Final multiplier 0.77 / 0.84 / 0.90.
- Action: prepare new hook creative at day 44; refresh or widen the audience if the multiplier is below 0.70.

### C: Stop rules

| Rule | Type | Triggered day (P10 / P50 / P90) | Share of runs | Note |
|---|---|---|---|---|
| LinkedIn CTR below 0.2% for 3 days from day 10 | modelled flag | 12 / 12.5 / 49 | 2.7% | Rare |
| LinkedIn cost per click above €9.60 for 14 days from day 14 | modelled flag | 27 / 27 / 27 | 83% | Cap sits below the typical CPC (about €13) |
| LinkedIn CPM above €70 for 7 days after day 7 | manual check | not simulated | n/a | P90 end CPM €66.15 |
| Cost per new visitor above €12, rolling 14 days from day 14 | manual check | not simulated | n/a | P50 passes (€11.76); P90 fails (€17.83) |
| Frequency above 3 per member per 7 days | manual check | not simulated | n/a | P50 end frequency 3.99 |

### C: Trigger points and manager actions
- Day 7: check LinkedIn CTR against 0.2% and CPC against €22 (P90). If within band, no change.
- Day 14: check cumulative cost per new visitor and frequency (manual). Hold budget.
- Day 27: the CPC flag fires in most runs. Decide whether to keep €9.60 as a flag or reset to the typical €13. Do not cut budget on this flag alone.
- Day 28: release the €7,000 flex only if cost per new visitor is at or under €12 (manual check). The model releases it from day 29 with no gate, so this decision is an approximation.
- Day 44: fatigue warn (P50). Prepare new hook creative. Any budget change is at most 30%.
- Day 53: refresh creative or widen the audience if the multiplier is below 0.70.
- Day 56: last look at the hook A/B (CTR only).

### A (approved mix, article gated)
- Whole-mix file written. Day 7/14/28 values not extracted in this pass.
- End of run: spend €25,500; new visitors 1,359 / 2,172 / 3,511; CPM €33.82 / €50.51 / €75.19; derived cost per new visitor €8.54 / €13.81 / €22.08. Fails the €12 ceiling at P50. P90 CPM exceeds €70.
- No A/B or stop rules in A (the hook test is on C only).

### B (no article)
- Whole-mix file written. Day 7/14/28 values not extracted in this pass.
- End of run: spend €30,000; new visitors 1,506 / 2,420 / 3,836; CPM €33.33 / €49.53 / €73.97; derived cost per new visitor €7.82 / €12.40 / €19.92. Fails the €12 ceiling at P50 by €0.40. P90 CPM exceeds €70.
- No A/B or stop rules in B.

## Flex approximation
C's €7,000 flex is modelled as a LinkedIn part starting on day 29 for 28 days, with no gate. The release gate (cost per new visitor at or under €12) is a manual check, not a modelled condition. The daily file shows spend rising from day 28 (€11,500) to day 56 (€30,000).

## Context (not modelled)
Week 1 school holidays (AT, CH), Easter 26–29 March, LogiMAT 16–18 March and Hannover Messe 5–8 April are context only. The model has no calendar weighting.

## Gaps
- Reach, frequency and new visitors are end-of-run only; no daily values.
- Cost per new visitor by day is not simulated; only the end-of-run derived figure.
- A and B day-level values at days 7, 14 and 28 were not extracted in this repair pass.
- The Google part (C/google) was not read in this pass; no Google stop rule is set.
- Flex is an approximation (no gate).
- CPM, cost-per-new-visitor and frequency stop rules are manual checks.
- MISSING: deal value and gross margin (break-even not shown).

## Sources
1. runs/example-kuka-linear-units/raw/09-daily-C.json (cl-simulate daily, 5,000 runs, seed 42), simulated.
2. runs/example-kuka-linear-units/raw/09-daily-C-linkedin.json, simulated.
3. runs/example-kuka-linear-units/raw/08-sim-output.json, simulated (end-of-run summary).
4. runs/example-kuka-linear-units/06-strategy.json, stop rules and A/B definition.
