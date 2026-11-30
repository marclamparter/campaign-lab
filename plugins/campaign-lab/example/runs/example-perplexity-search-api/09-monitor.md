# 09 Monitor (simulated): Perplexity Search API, lead gen, mixed run

- **Step:** 09-monitor (monitor, simulated)
- **Run folder:** runs/example-perplexity-search-api
- **Date written:** 2026-11-30
- **Status:** complete (paid part simulated day by day; organic read by month, not simulated)
- **Runs:** 2,000 per option (seed 42, same as the simulator)

## Summary

- **Headline basis (mixed run):** the whole-mix paid play-out for tldr-weighted (`raw/09-daily-tldr-weighted.json`). At day 56 the P50 is 286 sign-ups, 15 MQLs, €17,929 spent and **€1,195 per MQL (P10 €400, P90 €3,979)**. 52% of runs are under the €1,333 ceiling, so the pass is close to a coin flip.
- **Weekly path:** by day 28 (2027-02-28) the P50 is 158 sign-ups and 8 MQLs at €1,241 per MQL; the cost per MQL moves between €1,164 and €1,250 from day 21 to day 49.
- **Stop rules:** the EthicalAds cost-per-sign-up rule fires in 74% of runs (P50 day 27). The TLDR AI rule fires in 26% of runs (day 34). Neither fires in the 2027-02-13 to 02-16 freeze.
- **A/B:** no winner called. The agreed winning metric is cost per sign-up, which cl-simulate does not model; the simulator's CTR call (B, P50 day 7, 81% of runs by day 56) is a leading read only.
- **Fatigue:** EthicalAds crosses the 0.85 warn band on day 16 and the 0.70 refresh band on day 44 in every run. TLDR AI crosses 0.85 on day 20 and does not reach 0.70 in the window.
- **Day-28 reserve (€2,000):** decided on 2027-02-28. The simulator folds the reserve into TLDR AI from day 1, so this decision is not simulated.
- **Comparison (tldr-only, one channel):** P50 €1,176 per MQL (P10 €357, P90 €4,048), 53% under the ceiling. On the total-cost basis (with 3-5 h/week paid time) the P50 is €1,292 per MQL (08-simulation).

## Per option

### tldr-weighted (chosen; whole-mix paid play-out)

Daily file: `raw/09-daily-tldr-weighted.json`. Parts: `raw/09-daily-tldr-weighted-tldr-ai.json` (A/B, TLDR AI stop rule, fatigue) and `raw/09-daily-tldr-weighted-ethicalads.json` (EthicalAds stop rule, fatigue). The mix file has no paths; the paths below are per part.

**Weekly view (P50; P10-P90 in brackets; per-metric percentiles, not one run)**

| Day | Date | Spend | Sign-ups | MQLs | Cost per sign-up | Cost per MQL |
|---|---|---|---|---|---|---|
| 7 | 2027-02-07 | €2,500 | 43 (15-118) | 2 (0-8) | €58 (€21-€167) | €833 (€313-€2,500) |
| 14 | 2027-02-14 | €5,000 | 83 (31-226) | 4 (1-14) | €60 (€22-€161) | €1,000 (€333-€5,000) |
| 21 | 2027-02-21 | €7,500 | 122 (45-331) | 6 (1-20) | €61 (€23-€167) | €1,250 (€357-€3,750) |
| 28 | 2027-02-28 | €9,929 (€9,929-€10,000) | 158 (57-427) | 8 (2-26) | €63 (€23-€174) | €1,241 (€382-€4,964) |
| 35 | 2027-03-07 | €11,929 (€11,643-€12,500) | 191 (67-518) | 10 (2-32) | €63 (€23-€174) | €1,193 (€385-€4,071) |
| 42 | 2027-03-14 | €13,929 (€11,643-€15,000) | 224 (68-607) | 11 (3-37) | €63 (€24-€174) | €1,164 (€387-€4,238) |
| 49 | 2027-03-21 | €15,929 (€11,643-€17,500) | 256 (69-690) | 13 (3-41) | €64 (€24-€174) | €1,225 (€398-€3,982) |
| 56 | 2027-03-28 | €17,929 (€11,643-€20,000) | 286 (69-770) | 15 (3-47) | €65 (€24-€174) | €1,195 (€400-€3,979) |

The P10 spend stays at €11,643 from about day 34: in 10% of runs the EthicalAds and TLDR AI spend has already stopped by then.

**Key days**
- **Day 1 (2027-02-01):** launch. Day 1 cost per MQL is undefined in 66% of runs (no MQL yet).
- **Day 8 (2027-02-08):** TLDR AI send 1.
- **Day 15 (2027-02-15):** first 7-day read of send 1 (inside the freeze; read only).
- **Day 16 (2027-02-16):** EthicalAds warn band (0.85) in every run.
- **Day 20 (2027-02-20):** TLDR AI warn band in every run.
- **Day 22 (2027-02-22):** TLDR AI send 2, if send 1 was under €107.
- **Day 27 (2027-02-27):** EthicalAds stop rule fires in the median run; the channel is paused from day 28.
- **Day 28 (2027-02-28):** day-28 review, reserve decision.
- **Day 34 (2027-03-06):** TLDR AI stop rule fires in the median run (26% of runs).
- **Day 44 (2027-03-16):** EthicalAds 0.70 refresh band in every run.
- **Day 56 (2027-03-28):** window ends; credit-purchase read continues to 2027-04-27.

**Paths per part (3 runs ranked by total MQL)**
- *TLDR AI, P50 path:* A/B called B on day 7; fatigue warn on day 20.
- *TLDR AI, P10 path:* A/B called B on day 56 (the last look); the path has few MQLs.
- *EthicalAds, P50 path:* 43 sign-ups, 1 MQL, €4,000 cost per MQL (the path runs out of spend at its stop day 27); fatigue refresh on day 44.
- *Whole-mix paths:* not produced by the simulator for a mix. The single-channel comparison paths (tldr-only) are P10 136 sign-ups / 2 MQL (€7,500 per MQL), P50 191 / 16 (€1,250), P90 1,170 / 55 (€364). They diverge from the per-metric percentiles above; the P10 path is much worse than the per-metric P10.

### tldr-only (comparison)

Daily file: `raw/09-daily-tldr-only.json`.

- **Day 56 (P50):** €1,176 per MQL (P10 €357, P90 €4,048), 309 sign-ups, €20,000 spent; cost per sign-up about €65. Total-cost basis (with paid hours) €1,292 per MQL at P50 (08-simulation). Weekly values for this option are in the daily file, not repeated here.
- **A/B:** CTR call B on day 7 (P50) in 84% of runs by day 56; the cost-per-sign-up winner is not simulated.
- **Fatigue:** TLDR AI warn band on day 20 in every run; refresh band (0.70) not reached in the window.
- **Stop rule:** TLDR AI cost-per-sign-up rule fires in 29% of runs, day 34 at P10, P50 and P90.

## A/B result

| Option | Part tested | Variable / winning metric (agreed) | Simulated call | Result |
|---|---|---|---|---|
| tldr-weighted | TLDR AI hook | Hook, cost per sign-up (guardrail: sign-up-to-credit-purchase) | CTR only: B on day 7 (P50 and P10), day 56 (P90); called in 81% of runs; needed 48,271 impressions per variant (P50 reached 1,046,644) | **No winner on the agreed metric.** Not enough data to call on cost per sign-up by day 56 in this simulator; the CTR call is a leading read. The credit-purchase guardrail is not simulated. |
| tldr-only | TLDR AI hook | Same | CTR only: B on day 7 (P50), called in 84% of runs | Same |

The CTR result is a leading read: B shows a higher click-through rate in most runs, but a higher CTR does not establish a lower cost per sign-up. The real read should use the sign-up count per variant after the 7-day read of each send.

## Ad fatigue

| Option part | Warn 0.85 | Refresh 0.70 | Action |
|---|---|---|---|
| EthicalAds | Day 16 (all runs) | Day 44 (all runs) | Prepare new creative on day 16; refresh by day 44 or cut spend |
| TLDR AI | Day 20 (all runs) | Not reached (ends at 0.70 on day 56) | Prepare a new hook for send 3 on day 20; no refresh inside the window |

Each fatigue band is a model input (half-life 21 days EthicalAds, 28 days TLDR AI). The simulator does not model a creative refresh after the band, so the ends above assume none.

## Stop rules triggered

| Rule (plain words) | P10 | P50 | P90 | Share of runs |
|---|---|---|---|---|
| EthicalAds: cost per sign-up above €107 for 7 days, from day 21 | day 27 | day 27 | day 32 | 74% |
| TLDR AI: cost per sign-up above €107 for 7 days, from day 28 | day 34 | day 34 | day 36 | 26% |
| TLDR AI only (comparison): cost per sign-up above €107 for 7 days, from day 28 | day 34 | day 34 | day 34 | 29% |

Rules from 06 that the simulator does not model as written:
- **Do not book the next newsletter send** after one above €107 (per send, first read on day 15). The simulator only gates from day 28, so the real rule acts about two weeks earlier than the simulated stop.
- **Native network pause:** €107 per sign-up after €1,500 spent, or €500 with no sign-ups. The simulator uses a cumulative rule from day 21.
- **No scale:** cost per MQL above €1,333 or credit purchase below 3% at the 2027-04-27 read (after the window).

## Manager actions

Weekly review, with the freeze window 2027-02-13 to 02-16 (no changes; reads only). Budget changes are at most 30% at a time.

| Day | Date | What the manager sees | What they do |
|---|---|---|---|
| 7 | 2027-02-07 | Send 1 not yet read; hook CTR and sign-up counts from the first days | Check tracking (UTM, Console sign-up); if the CTR is under the P10 path (0.46%), change the hook before send 2 |
| 15 | 2027-02-15 | 7-day read of send 1 | Cost per sign-up above €107: do not book send 2 (2027-02-22). Read only in the freeze |
| 16 | 2027-02-16 | EthicalAds warn band in every run | Prepare new EthicalAds creative |
| 20 | 2027-02-20 | TLDR AI warn band in every run | Prepare the new TLDR AI hook for send 3 |
| 21-27 | 2027-02-21 to 02-27 | EthicalAds 7-day cost per sign-up | Pause EthicalAds when above €107 for 7 days (median run: day 27) |
| 28 | 2027-02-28 | Day-28 review | Release €2,000 reserve: in-IDE probe if send 1 was read; else the channel under €67 per sign-up; never above €107; else keep |
| 34 | 2027-03-06 | TLDR AI 7-day cost per sign-up | Pause send 3 (2027-03-08) if send 2 read above €107 (median run) |
| 44 | 2027-03-16 | EthicalAds 0.70 refresh band | Refresh the creative, or cut EthicalAds spend |
| 56 | 2027-03-28 | Window ends; cost per MQL P50 about €1,195 | Continue reads to 2027-04-27; no scale before the credit-purchase read; if cost per MQL is above €1,333 for 5 days after the first 30 credit-purchase reads, pause and review the lead-to-MQL rate with Sales |

Trigger points in the 08 summary (for reference):
- TLDR AI CTR below 0.46% by day 7 (P10): change the hook.
- Under 11 TLDR AI sign-ups by day 7, or under 23 by day 14 (P10): check tracking and the landing page before touching budget.
- Cost per MQL above €1,333 for 5 days after the first 30 credit-purchase reads: pause.

## Organic, by month (costed, not simulated)

Organic has no daily mode. Leading indicators only: no organic MQL forecast. Cost €38,700-€42,600 over 12 months (9-10 h/week at €75/h plus €300/month tools; defaults, inputs §8 not found). The downside (AI answers cut clicks 38-58%) is a parameter, not a forecast.

| Month | What the team sees | What the team does |
|---|---|---|
| 1 | Guide live 2027-01-25; first articles not yet indexed | Check indexing of the guide and the first two articles |
| 3 | Guide and first 6 articles indexed; own-brand price and key terms; organic sign-ups by UTM | Fix indexing or titles before writing new pages |
| 6 | Sign-ups per hour by activity (articles, backlinks, Reddit, Hacker News) | Cut the lowest-yield activity; move hours to the best |
| 9 | Comparison terms up to four places; AI-answer click loss checked | Refresh prices; drop terms with no movement |
| 12 | Organic cost per MQL on total cost against €1,333 | Keep, cut or hand over to paid |

Leading indicators at any month: pages indexed, rankings on the 7 keywords, referring domains to the guide, organic and community sign-ups (UTM), Hacker News and Reddit replies with upvotes, returning visitors to the guide and pricing. These are not MQLs.

## Lessons (proposed for learnings.md; the coordinator writes them)

1. The simulator cannot call an A/B winner on cost per sign-up. For sign-up campaigns, either name CTR as the simulated test metric or model the sign-up step.
2. A stop rule gated after day 28 acts too late for newsletter sends bought one at a time. Gate per send where the buying unit is one send.

## Gaps

- From public Google search data. Connect Google Ads Keyword Planner API for more depth.
- Connect HubSpot for your deal values.
- The cost-per-sign-up A/B winner and the sign-up-to-credit-purchase guardrail are not simulated.
- The reserve is folded into TLDR AI from day 1, so spend before day 28 is overstated; the day-28 decision is not simulated.
- Per-metric percentiles are not one run; the paths are per part.
- US-based benchmarks used with no market adjustment; TLDR AI slot price (€2,000-€6,500) is an unpublished assumption; lead-to-MQL 3-8% is a proxy, so cost per MQL is low confidence.
- The model is simple on purpose: one draw per assumption per run, no seasonality, no creative refresh after a fatigue band.

## Sources

1. `raw/09-daily-tldr-weighted.json` (cl-simulate v1.5, daily, 2,000 runs, seed 42): whole-mix per-day percentiles; internal (this run), 2026-11-30.
2. `raw/09-daily-tldr-weighted-tldr-ai.json` and `raw/09-daily-tldr-weighted-ethicalads.json`: part play-outs, paths, A/B, stop rules, fatigue; internal, 2026-11-30.
3. `raw/09-daily-tldr-only.json`: comparison play-out; internal, 2026-11-30.
4. `raw/08-sim-output.json` and `08-simulation.json`: summary, sensitivity, organic costing; internal, 2026-11-30.
5. `06-strategy.json`: stop rules, A/B metric, timing, reserve rule; internal, 2026-11-30.
