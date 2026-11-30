# Monitor (simulated): 09 · perplexity / Perplexity Search API

- **Step:** 09-monitor (day-by-day play-out, 56 days from 2027-02-01)
- **Agent:** monitor
- **Run folder:** runs/example-perplexity-search-api
- **Date written:** 2026-11-30
- **Mode:** mixed (paid day by day; organic by month, cost and hours only)
- **Simulation runs:** 5,000 (seed 42), `cl-simulate --daily` for each option and for the chosen option's two parts
- **Status:** partial (the two non-chosen options are summary-level only; part-level A/B and stop-rule play-out not run for them)

## Summary

- **Chosen tldr-weighted, whole-mix paid play-out (raw/09-daily-tldr-weighted.json):** spend €15,000 at P50 (€15,000–€20,000), 368 sign-ups (129–874), 19 MQLs (5–51), €45.87 per sign-up, **€882 per MQL (€321–€2,500)**. Under the €1,333 ceiling at P50; under it in 67% of runs.
- **Reddit is the risk.** The stop rule (cost per sign-up above €150 for 3 days from day 14) pauses Reddit in 68% of runs, on day 16 at P50 (day 19 at P90). In those runs Reddit spends €2,000 of €7,000. Day 16 is 2027-02-16, inside the Washington's Birthday freeze.
- **A/B:** the simulator tests CTR only. TLDR AI calls a CTR winner on day 7 in 61% of runs; Reddit in 16% by day 7 and 46% by day 56. The agreed winner metric, cost per sign-up, is not simulated, so **no winner is called**.
- **Fatigue:** TLDR AI warns on day 30 in every run; Reddit warns on day 20 in every run and ends at 0.70 of its CTR (the refresh line).
- **Day-28 reserve gate (€67 per sign-up, €110 outer limit):** flagged above €67 in 22% of TLDR AI runs and 26% of Reddit runs. The simulator spends the reserve from day 1, which is a gap (below).
- **Organic (O-plan, 12 months):** €41,432 at P50 (€39,833–€43,187), 9.7 h a week against 10 h. **Organic sign-ups and MQLs are not simulated** (search volumes, reach per post and referral visits: public data only), so there is no organic cost per MQL.

## Per option

### tldr-weighted (chosen): TLDR AI €11,000, Reddit €7,000, X €0, reserve €2,000 on day 28

**Weekly view (whole mix, paid, P50; P10–P90 in brackets)**

| Day | Date | Spend | Impressions | Sign-ups | MQL | Cost per sign-up | Cost per MQL |
|---|---|---|---|---|---|---|---|
| 7 | 2027-02-07 | €2,500 | 445,920 (327,994–656,918) | 54 (20–125) | 3 (0–8) | €46.30 | €833 (€312–€2,500) |
| 14 | 2027-02-14 | €5,000 | 892,076 (–1,314,275) | 104 (41–246) | 5 (1–15) | €48.08 | €833 (€333–€2,500) |
| 21 | 2027-02-21 | €6,875 (€6,875–€7,500) | – | 153 (57–359) | 8 (2–21) | €46.88 | €859 (€327–€2,857) |
| 28 | 2027-02-28 | €8,500 (€8,500–€10,000) | 1,669,995 (1,174,394–2,512,547) | – | 10 (3–28) | €46.20 | €850 (€323–€2,833) |
| 36 | 2027-03-08 | €10,357 (€10,357–€12,857) | 2,097,486 (1,460,279–3,197,653) | 248 (89–587) | 13 (3–35) | €45.83 | – |
| 43 | 2027-03-15 | €11,982 (€11,982–€15,357) | 2,468,279 (1,703,932–3,787,859) | 290 (104–686) | 15 (4–41) | €45.66 | €856 (€321–€2,560) |
| 51 | 2027-03-23 | €13,839 (€13,839–€18,214) | – | – | 17 (5–48) | – | €867 (€320–€2,602) |
| 56 | 2027-03-28 | €15,000 (€15,000–€20,000) | 3,153,056 (2,159,407–4,888,112) | 368 (129–874) | 19 (5–51) | €45.87 | €882 (€321–€2,500) |

A dash means that row was not read from the daily file; the full per-day rows are in raw/09-daily-tldr-weighted.json. Spend stays flat at €232 a day for TLDR AI (€13,000 in total, reserve included) and at €125 a day for Reddit until it pauses.

**Key days (paths, P10 / P50 / P90 by total MQL)**

- **P10 path (186 sign-ups, 4 MQL, €3,250 per MQL):** Reddit pauses on day 16 after €2,000. The TLDR AI cost-per-sign-up flag at €67 fires on day 48 (cumulative). No TLDR AI pause; cost per sign-up ends at €70.
- **P50 path (301 TLDR AI sign-ups, 17 MQL, €765 per MQL):** Reddit does not pause (cumulative cost per sign-up €86–€96 from day 16 to day 30). Reddit fatigue warns on day 20. The Reddit flag at €67 fires on day 28 (cumulative €94.59). The A/B winner is called on day 9 for Reddit (B).
- **P90 path (1,216 TLDR AI sign-ups, 49 MQL, €265 per MQL):** no pause, no flag; the hook winner is B.
- P10 and P90 diverge mainly on Reddit (P10 pauses, P90 spends to €7,000) and on sign-up volume (TLDR AI 186 to 1,216).

**A/B (CTR, simulator's metric; not the agreed winner)**

| Part | Impressions needed per variant | Sample reached | Winner called | Day called |
|---|---|---|---|---|
| TLDR AI | 47,741 (20% lift on a 0.90% CTR) | 100% of runs | 84% of runs (correct 99.9%) | Day 7 in 61% of runs; day 56 for the rest |
| Reddit | 61,353 (20% lift on a 0.70% CTR) | 74% of runs | 46% of runs | Day 7 in 16%; day 28 in 32%; day 56 in 46% |

- **Winner: none.** The agreed metric is cost per sign-up, with credit-purchase rate as the guardrail. The simulator does not run that test, so **not enough data to call on cost per sign-up by day 28** (and Reddit reaches only about 10 sign-ups by day 56 in the median run). Its CTR call (B on TLDR AI, day 7) is information only.
- The first TLDR AI send is in the week of 2027-02-08, so the day-7 CTR call reads the first send alone. Judge the hook on the send-level reads.

**Fatigue**

| Part | Band | Day | Action |
|---|---|---|---|
| Reddit | warn (CTR multiplier below 0.85) | 20 (2027-02-20), all runs | Brief a new Reddit post or hook, live before the day-28 gate. Keep the cap of 3 impressions per user per week. |
| Reddit | refresh (below 0.70) | not crossed in the band rule; ends at 0.70 | Refresh before any scale |
| TLDR AI | warn | 30 (2027-03-02), all runs | Refresh the creative for the next send; keep the winning hook |
| TLDR AI | refresh | not reached (ends at 0.78) | None |

**Stop rules (share of runs and the day they fire; path days in brackets)**

| Rule (plain words) | Share of runs | Day P50 (P90) | Triggered in paths (P10 / P50 / P90) |
|---|---|---|---|
| Reddit: cost per sign-up above €150 for 3 days from day 14, pause Reddit | 68% | 16 (19) | P10: day 16, pause after €2,000. P50: no. P90: no. |
| TLDR AI: cost per sign-up above €150 for 3 days from day 14, do not book the next slot | 7% | 16 (28) | None |
| Day 28 reserve gate: cost per sign-up above €67 (flag) | TLDR AI 22%, Reddit 26% | 28 | TLDR AI path P10: day 48. Reddit path P50: day 28. |
| Day 28 outer limit: cost per sign-up above €110 (flag) | TLDR AI 6.5%, Reddit 14% | 28 (40 / 41) | Not in paths |
| Reddit: €800 spent with no sign-up, pause | not modelled | – | – |
| Cost per MQL above €1,333 for 5 days with at least 5 MQLs, pause and review lead quality | not simulated as a stop rule | – | P50 stays at €833–€893 from day 7 to day 56; P90 is €2,500 at day 56 |

**Manager actions (chosen option)**

| Day | Date | Action |
|---|---|---|
| 1 | 2027-02-01 | Launch TLDR AI (first send week of 2027-02-08) and Reddit at about €125 a day to the comparison guide. Hold the €2,000 reserve. UTM per channel and the Console sign-up event live. |
| 7 | 2027-02-07 | Read TLDR AI CTR and sign-ups. Below 0.46% CTR: change the hook (triggers 1). Under 14 sign-ups: check tracking and the landing page before touching budget. |
| 13 to 16 | 2027-02-13 to 02-16 | Freeze: no budget changes. Stop rules still run. |
| 16 | 2027-02-16 | Reddit pauses under the stop rule in 68% of runs. This is a safety action; confirm with the user that it is exempt from the freeze. Do not book the next TLDR AI slot if the last send cost more than €150 per sign-up (7% of runs). |
| 20 | 2027-02-20 | Reddit fatigue warning: brief a new Reddit hook, live by day 28. |
| 28 | 2027-02-28 | **Reserve gate (user rule):** release the €2,000 only to a channel under €67 per sign-up. TLDR AI is flagged above €67 in 22% of runs, so the gate passes in about 78%. Reddit is flagged in 26% of runs that are still live; in the 68% that paused on day 16 there is no Reddit spend to add to. Above €110 on both: keep the reserve. Change at most 30% at a time. |
| 30 | 2027-03-02 | TLDR AI fatigue warning: refresh the creative for the next send. |
| 56 | 2027-03-28 | Paid ends. Read cost per MQL and the credit-purchase rate to 2027-04-27. No scale unless cost per MQL is under the ceiling and sign-up-to-credit-purchase is at least 3%. |

**Trigger points (from the simulator, tldr-weighted):** sign-ups below 14 by day 7 or below 29 by day 14 (check tracking and the landing page); TLDR AI cumulative CTR below 0.46% by day 7 (change the hook); Reddit or TLDR AI cost per sign-up above €150 after day 14 (pause or skip the slot); day 28 gate as above.

### approved-split (not chosen): TLDR AI €8,000, Reddit €7,000, X €3,000, reserve €2,000

- Whole-mix summary only (raw/09-daily-approved-split.json): cost per MQL **€367 / €989 / €2,976**; 15 MQL at P50 (4–39); 282 sign-ups at P50; spend €12,857 at P50 (€17,857 at P90).
- A/B and stop-rule shares: not read. Part-level daily files were not run for this option in this step.
- Organic and cost are as in the summary below.

### reddit-read (not chosen): TLDR AI €7,000, Reddit €9,000, X €2,000, reserve €2,000

- Whole-mix summary only (raw/09-daily-reddit-read.json): cost per MQL **€394 / €1,012 / €3,036**; 14 MQL at P50 (3–37); 266 sign-ups at P50; spend €12,143 at P50.
- A/B and stop-rule shares: not read.

## Organic by month (O-plan, cost and hours only)

Organic is simulated as cost and hours only. Sign-ups, MQLs and the downside are not simulated: search volumes, reach per post and referral visits: public data only, so the model's visits are zero.

| Month | Cumulative cost, P50 (P10–P90) | What the team sees and does |
|---|---|---|
| 1 | €3,453 (€3,319–€3,599) | Pages and posts start. Hours about 42 a month (9.7 h a week). No visits in the model. |
| 2 | €6,905 (€6,639–€7,198) | Keep cadence. Check the Reddit and Hacker News replies are disclosed and on topic. |
| 3 | €10,358 (€9,958–€10,797) | **Review point (06-strategy):** guide, migration guide and three comparison pages indexed and in the top 10 for their terms; backlinks earned. Fix indexing or titles before writing new pages. Model shows no visits, so this check is the only signal. |
| 4 | €13,811 (€13,278–€14,396) | Keep cadence. |
| 5 | €17,263 (€16,597–€17,995) | Keep cadence. |
| 6 | €20,716 (€19,916–€21,594) | **Review point:** sign-ups per hour by activity (pages, backlinks, Reddit, Hacker News, X). Cut the lowest; move its hours to the best. |
| 7 | €24,168 (€23,236–€25,192) | Keep cadence. |
| 8 | €27,621 (€26,555–€28,791) | Keep cadence. |
| 9 | €31,074 (€29,875–€32,390) | **Review point:** rankings up to four places on comparison terms; AI-answer click loss checked. Refresh comparison pages with new list prices. |
| 10 | €34,526 (€33,194–€35,989) | Keep cadence. |
| 11 | €37,979 (€36,514–€39,588) | Keep cadence. |
| 12 | €41,432 (€39,833–€43,187) | **Review point:** organic cost per MQL on total cost against the ceiling (not computable in this run: no MQL). Keep, cut, or hand over to paid. |

Hours: 9.7 a week at P50 (9.3–10.2), against 10 a week capacity; over capacity in 20% of runs. O-lean (12 months, cost only): €25,838 (€24,279–€27,629). Per-month O-lean values were not read.

## Lessons for learnings.md (proposed, not written)

- A 3-day streak on cumulative cost per sign-up fires in 68% of Reddit runs, on a channel with about one sign-up a day. Consider a 7-day rolling rule before it pauses a channel.
- The simulator's winner metric (CTR) differs from the agreed one (cost per sign-up). Add a sign-up-level A/B to cl-simulate, or name the winner metric at Setup.
- A reserve held for a day-28 gate is spent from day 1 in the simulator. Add a start day or a hold per part.
- Organic triggers cannot fire when volumes and reach are missing (visits are zero). Put missing volumes on the checkpoint list before the run.

## Gaps

- **Winner metric:** cost per sign-up (guardrail: credit-purchase rate) is not simulated; the A/B calls are on CTR.
- **Reserve:** the input spends the €2,000 in TLDR AI from day 1 (TLDR budget €13,000). The media plan (08m-D4) says it is modelled as released at day 28; that is not what was run. The gate itself is only flagged, not played out.
- **Mix:** the TLDR AI spend is a flat daily pace, not slots (sends of €2,000 to €3,500 not modelled). Slot prices are unpublished.
- **Reddit learning:** the media plan notes Reddit's daily budget guidance (about 3× cost per sign-up, about €700 a day) is far above the €125 a day planned, so Reddit stays in learning. The simulator does not model learning.
- **Strategy rules not simulated:** the Reddit €800-with-no-sign-up pause, and the frequency cap.
- **Stop rules and freeze:** the Reddit pause on 2027-02-16 falls inside the freeze; to confirm with the user.
- **Market factors:** the US benchmark warnings stand (no market factor on TLDR AI price, impressions or CTR, or Reddit CPC and CTR).
- **Other two options:** part-level A/B, fatigue and stop-rule shares not read.
- **Organic:** sign-ups, MQLs, downside and leading indicators not simulated (volumes, reach, referral visits not found). Hourly rate €75 and capacity 10 h are defaults (inputs §8 not found).
- **Break-even:** deal value and gross margin: connect HubSpot for your deal values (inputs §9); no break-even figure is shown.
- **Model simplifications:** one draw per assumption per run, no seasonality, no creative refresh after fatigue, no slot-level sends.

## Sources

1. Simulator output, this run (internal, no URL): raw/09-daily-tldr-weighted.json (whole mix), raw/09-daily-tldr-weighted-tldr-ai.json and raw/09-daily-tldr-weighted-reddit.json (parts), raw/09-daily-approved-split.json, raw/09-daily-reddit-read.json, raw/08-sim-output-organic.json. Date: 2026-11-30.
2. Upstream steps: 08-simulation.json (summary, ceiling, options), 08-media-plan.json (costs, reserve and gate rules), 06-strategy.json (stop rules, A/B metric, freeze, organic review points), raw/08-sim-input.json (inputs, unchanged), state.json (launch date, holidays).
3. Playbook §5 and §6 (testing and paid budget rules) and §6a (organic rules). Date: current version in the plugin.
