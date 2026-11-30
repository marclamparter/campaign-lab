# Monitor (simulated, step 9): anthropic, claude-design

- **Agent:** monitor · **Run:** runs/example-claude-design · **Written:** 2026-11-28 · **Status:** partial (whole-mix day-by-day file could not be produced; gaps listed)
- **Mode:** mixed · **Goal:** growth (lead gen) · **Simulation runs:** 5,000 per option, seed 42 · **Region:** US first, then UK
- **Chosen option (checkpoint 4):** C, `strategy-organic`: €22,500 paid over 70 days (Google US 59 days, LinkedIn UK 39 days after the day-30 gate) plus 12-month organic (company page and 2 SEO articles a month).
- **Calendar:** day 1 = 2027-01-15. Google US day n = 2027-01-14 + n (ends day 59, 2027-03-14). Gate = day 30 = 2027-02-13. LinkedIn UK day 1 = 2027-02-15 (calendar day 32), ends 2027-03-25 (its day 39). Holidays: US MLK 2027-01-18 (day 4), US Presidents' Day 2027-02-15 (day 32); UK 2027-03-26 and 2027-03-29 fall after the last LinkedIn day.

## Summary

- **Paid part of C, main run (strategy-organic, parts.paid, [S1]):** about **€341 per MQL typical (P10 €165 – P90 €804)**, 65 MQL (12–135) on €22,500. P50 is under the €450 ceiling; 65% of paid runs are under it ([S1]).
- **Day by day, C's paid part (blended model, [S2]):** cost per MQL is about €321 at day 7, €333 at day 30 (the gate) and €341 at day 70 (P50; P10–P90 €165–€804 at day 70). The P50 path ends with 65 MQL for €22,500.
- **Whole-mix day-by-day file not produced:** the script refuses a channel mix whose parts run different lengths (Google 59 days, LinkedIn 39 days). The day-by-day play-out is therefore run per channel ([S3], [S4]); the blended run [S2] is the approximation the combined model uses.
- **Day-30 gate (2027-02-13):** the gate needs at least 15 US MQL by day 29 (the per-channel count is in the channel section, labelled as a separate run). Pause above €600 per MQL fires in 24% of paid runs (P10 path: day 30).
- **Ad fatigue:** LinkedIn UK's CTR multiplier falls below 0.85 on its day 18 (2027-03-04), in every run (fixed fatigue curve). Google does not reach a band in 59 days (multiplier 0.96).
- **A/B hook test:** no winner can be called. It needs 10,298 clicks per variant; about 1,937 are expected (711–3,250) [S1]. The result is directional only.
- **Organic C, judged on leading indicators (not MQLs), as the user asked:** over 12 months about 32,000 company-page impressions (15,000–67,000), 104 SEO visits (33–325) and 286 visits in total (131–616). SEO is near zero until month 3 and reaches about 21 visits a month at month 12 [S8]. Organic MQL 2 (0–6), reported only.
- **Combined (reported, not used to judge C):** €770 per MQL (€376–€2,786) on total cost, 17% of runs under €450 [S1]. Break-even: connect HubSpot for your deal values (deal value and margin not in inputs §9).

## Per option

### C (chosen): strategy-organic

**Weekly view, paid part (blended model, P50 with P10–P90 in brackets) [S2]**

| Day (date) | Spend | Impressions | Clicks | Leads | MQL | Cost per lead | Cost per MQL |
|---|---|---|---|---|---|---|---|
| 7 (2027-01-21) | €2,250 | 20,584 (9,224–50,179) | 551 (340–886) | 16 (6–33) | 7 (2–15) | €141 (€68–€375) | €321 (€150–€1,125) |
| 14 (2027-01-28) | €4,500 | 41,000 (18,018–100,247) | 1,093 (665–1,759) | 31 (14–63) | 14 (5–29) | €145 (€71–€321) | €321 (€150–€900) |
| 21 (2027-02-04) | €6,750 | 61,452 (26,699–150,268) | 1,625 (988–2,604) | 47 (21–94) | 20 (8–44) | €144 (€72–€321) | €321 (€153–€750) |
| 28 (2027-02-11) | €9,000 | 81,826 (35,382–200,227) | 2,146 (1,304–3,441) | 62 (28–123) | 27 (11–57) | €145 (€73–€321) | €333 (€158–€750) |
| 30 (2027-02-13, gate) | €9,643 | 87,638 (37,875–214,503) | 2,294 (1,397–3,683) | 67 (30–131) | 29 (12–61) | €144 (€74–€321) | €333 (€158–€804) |
| 42 (2027-02-25) | €13,500 | 117,056 (46,162–294,872) | 3,068 (1,587–5,062) | 91 (31–180) | 40 (12–83) | €148 (€75–€321) | €329 (€161–€804) |
| 56 (2027-03-11) | €18,000 | 148,956 (51,272–389,386) | 3,964 (1,624–6,638) | 119 (31–235) | 53 (12–109) | €150 (€77–€321) | €333 (€164–€804) |
| 70 (2027-03-25) | €22,500 | 180,652 (53,364–482,260) | 4,860 (1,627–8,197) | 147 (31–290) | 65 (12–135) | €152 (€78–€321) | €341 (€165–€804) |

Note: these rows are per-metric percentiles across runs, not one run. Day numbers follow the script (both channels start on day 1); the LinkedIn UK part starts on calendar day 32 in the plan, so its own days are shifted by 31.

**Separate per-channel runs (paid only, each part on its own run; not the headline) [S3, S4, S7]**

| Part | Days | Spend | MQL at end (P10–P90) | Cost per MQL at end (P10–P90) |
|---|---|---|---|---|
| Google US (Claude Design terms) | 59 (2027-01-15 to 03-14) | €13,500 | 36 (7–76) | €365 (€175–€763) in the simulator summary; €346 (€165–€763) on its own daily file |
| LinkedIn UK (if released by the gate) | 39 (2027-02-15 to 03-25) | €9,000 | 28 (8–60) | €321 (€150–€769) |
| Separate per-channel run (sum of the parts; not the headline) | 70 | €22,500 | 67 (29–119) | €313 (€181–€567) |

**Key days, P10 / P50 / P90 paths (blended paid model, [S2]; path = one real run ranked by total MQL)**

- **P10 path:** cumulative MQL 12 at day 30 (€9,643 spent), cost per MQL €804. The pause-600 rule fires on day 30 and spend stops from day 31; the path ends at €9,643 and 12 MQL. No cost-per-lead flag is logged on this path.
- **P50 path:** cost per MQL €750 at day 7 (3 MQL), €450 at day 14 (10 MQL), €355 at day 21 (19 MQL), €357 at day 30 (27 MQL), €346 at day 70 (65 MQL). No rule fires.
- **P90 path:** 56 MQL at day 30 (€172 per MQL) and 135 MQL at day 70 (€167). No rule fires.
- **Divergence:** P10 and P90 are far apart from day 7 on (cost per MQL €150 vs €1,125 at day 7 on the per-metric view). The gate decision is only sensitive in the P10 runs.

**A/B result:** no test block in C's input. The hook test is the Google hook test in option A on the same terms ([S1]). **Not enough data to call a winner by day 59 (Google) or day 70**: 10,298 clicks per variant needed, about 1,937 expected (711–3,250). The simulator's metric is click-to-lead; the strategy's is cost per demo request (approximation, not modelled exactly).

**Fatigue**

- LinkedIn UK (half-life 25, floor 0.6): CTR multiplier 0.8639 on day 16, **0.8497 on day 18 (2027-03-04)**, which is under the 0.85 warn band. Day 18 is the same in every run. Action: new LinkedIn creative before the next flight; the strategy's other rule (CTR down 30% vs week 1, or frequency above 4 per member in 7 days) is not modelled.
- Google (half-life 90, floor 0.9): multiplier 0.964 on day 59. No warn band.
- Blended C (half-life 45, floor 0.8): 0.869 on day 70. The blended model never reaches the 0.85 band, so use the LinkedIn figure above, not the blended one.

**Stop rules triggered** (labels in plain words; path shows where the rule fired)

- No MQL after day 7 (pause the part): fires in 2% of runs, always on day 7; no path logs it.
- Cost per MQL above €450 for 14 days from day 21 (cut the daily budget by 30%): flag only; the cut is manual. Fires in 13% of runs, trigger day P10 34 / P50 36 / P90 60. Not logged on the P10 path (paused on day 30) or on P50 or P90.
- Cost per MQL above €600 from day 30 (pause the part): fires in 24% of runs; trigger day P10 30 / P50 30 / P90 42. **P10 path: day 30.** Not on P50 or P90.
- Cost per lead above €270 for 5 days from day 14 (review lead quality): flag; fires in 16% of runs, trigger day P10 18 / P50 18 / P90 25. Not logged on any of the three paths.
- UK release gate, day 30 (US at least 15 MQL and at most €450 per MQL): **not in the simulator**; approximated by the day-30 pause above. Labelled as an approximation.
- LinkedIn frequency above 4 per member in 7 days (new creative): **not modelled** (no audience size in the input).

**Manager actions**

- **2027-01-18 (day 4), MLK Day:** no decision. No stop rule applies before day 7.
- **2027-01-21 (day 7):** check the Google day-7 triggers. CTR below 2.2% means a weaker hook: switch to the stronger variant. CPC above €5.07, narrow keywords. Leads below 4, check tracking and the landing page before touching budget. Expected at P50: 16 leads, 7 MQL.
- **2027-01-28 (day 14):** leads below 8 or MQL below 3 means check tracking, form and offer. Expected at P50: 31 leads, 14 MQL.
- **2027-02-04 (day 21):** from here, if cost per MQL stays above €450 for 14 days, cut the daily budget 30% (manual). Expected at P50: 20 MQL.
- **2027-02-13 (day 30, gate):** release LinkedIn UK only if US has at least 15 MQL and at most €450 per MQL. Pause the part above €600 per MQL. Expected at P50: 29 MQL (12–61) and €333 per MQL.
- **2027-02-15 (day 32):** LinkedIn UK starts (only if released). US Presidents' Day, no change planned.
- **2027-03-04 (LinkedIn day 18):** fatigue warn: new LinkedIn creative. Also the cost-per-lead flag can fire here on the P10 run.
- **2027-03-14 (Google day 59):** Google ends. Read its cost per MQL against €450: P50 €346 (€165–€763), about 63% of runs under €450.
- **2027-03-25 (day 70):** LinkedIn ends. Paid total: about 65 MQL (P50) at €341 per MQL, or €313 on the separate per-channel run (not the headline). Decide on scale only with Sales' view of lead quality (no scale in this run).

**Organic part, C (12 months, leading indicators; cost is time at €60/h, tools not found) [S1, S8]**

| Month (end) | SEO ramp (P50) | SEO visits in month, P50 (P10–P90) | Cumulative organic cost, P50 | Cumulative organic MQL, P50 (P10–P90) | Cumulative cost per MQL |
|---|---|---|---|---|---|
| 1 (2027-02-14) | 0.7% | 0 (0–1) | €2,286 | 0 | none (89% of runs have no MQL) |
| 2 (2027-03-14) | 1.9% | 0 (0–2) | €4,571 | 0 | none |
| 6 (2027-07-14) | 23% | 5 (1–18) | €13,714 | 1 (0–2) | €12,311 (€4,172–€15,073) |
| 9 (2027-10-14) | 65% | 15 (4–46) | €20,571 | 1 (0–4) | €10,534 (€4,351–€21,902) |
| 12 (2028-01-14) | 92% | 21 (6–64) | €27,428 | 2 (0–6) | €10,458 (€4,038–€28,252) |

Months 3, 4, 5, 7, 8, 10 and 11 are in `raw/08-sim-output.json` per_month. Month 3 and 9 triggers in the simulator output's organic block were not read in full in this pass; the checks below follow the simulator summary and the strategy's review points.

- **Leading indicators (12 months, P50 with P10–P90):** company-page impressions 31,934 (15,203–67,461); social clicks 145 (52–377); SEO visits 104 (33–325); total visits 286 (131–616); returning visitors 62 (26–145). These are not MQLs.
- **Month 3 (2027-04-14):** visits below 14 (P10) means check posting cadence and which accounts carry reach before adding hours. Also check that pricing and usage-limit pages are indexed and in the top 10 (strategy review point).
- **Month 6 (2027-07-14):** SEO visits below about 1 (P10) means rankings are slower than planned: check indexing and titles before adding pages.
- **Month 9 (2027-10-14):** no demo request from any page means move article hours to company-page posts.
- **Month 12 (2028-01-14):** compare organic cost per MQL with €300–€450. At P50 it is about €10,458, so keep, cut or re-plan.
- **Downside (AI-answer click loss 34.5%–84%):** SEO visits 38 (9–137) over 12 months; MQL 1 (0–5); combined C €777 per MQL (€378–€2,923). Organic is not judged on this figure.

**Ceiling check, C**

- Paid part, main run (strategy-organic parts.paid, [S1]): €341 P50, passes; 65% of runs under €450. Separate per-channel run (not the headline): €313, passes.
- Combined total cost: €770 P50, fails; 17% of runs under €450. Reported, not used to fail C, as the user asked at checkpoint 4.

### A: test (Google US only, 59 days, €13,500, plus 6-month page organic)

- Paid per-run P10 / P50 / P90 (end of 59 days) [S5]: CPL €83 / €167 / €381; MQL 7 / 38 / 81; cost per MQL €165 / €346 / €763, passes at P50 (63% of runs under €450).
- Path ends (single runs, [S5]): P10 path 7 MQL at €981; P50 path 38 MQL at €355; P90 path 81 MQL at €167.
- **A/B:** not enough data by day 59 (needs 10,298 clicks per variant; about 1,937 at P50 over the Google run). No winner.
- **Fatigue:** Google multiplier 0.964 on day 59; no warn band.
- **Stop rules (share of runs; trigger days from the simulator summary [S1]):** no MQL after day 7 (4%, day 7); cost per MQL above €450 for 14 days from day 21 (flag, 12%, trigger day 34–51); above €600 from day 30 (pause, 23%, day 30 at P10); cost per lead above €270 for 5 days from day 14 (flag, 20%, day 18); max CPC €6 (flag, 4%, day 11). Path logs for A were not read in this pass, so the path columns are not filled.
- **Manager actions:** same day-7, day-14 and day-21 checks as C's Google part; no LinkedIn gate. Pause on day 30 if above €600 per MQL.

### B: base (Google US + LinkedIn UK, blended paid, plus 6-month page organic)

- Same paid inputs as C, so the same stop-rule shares (no MQL after day 7 about 2%; cost per MQL above €450 for 14 days from day 21 about 13%; above €600 from day 30 about 24%; cost per lead above €270 about 16%) [S2]. Path logs for B were not read in this pass.
- Path ends [S6]: P10 path 12 MQL at €804; P50 path 64 MQL at €352; P90 path 134 MQL at €168.
- Combined (reported only): €457 P50 per MQL (€221–€1,306) on total cost; organic 6 months €4,951 of time (€4,143–€5,914), 0 MQL in most runs.
- **A/B:** no A/B block in B's input; the hook test sits in option A.

## Gaps

- **could not be read: whole-mix day-by-day file.** `scripts/simulate.py` refused `--daily base-paid` because the two parts have different lengths (59 and 39 days). Per-channel daily files were written instead: `raw/09-daily-base-paid-google-us.json` and `raw/09-daily-base-paid-linkedin-uk.json`. The headline uses the main run's paid part (strategy-organic parts.paid, €341 per MQL, [S1]), the same model as the daily file [S2].
- **Calendar not in the script:** each part starts on day 1, so LinkedIn UK's own day numbers are shifted by 31 days against the calendar. The day-30 gate is not modelled; it is approximated by the blended day-30 pause. Holidays (US 01-18, 02-15; UK 03-26, 03-29) are not modelled; the simulator has no seasonality. The UK holidays fall after the LinkedIn end date.
- **Not read in full:** A and B path event logs (their P10/P50/P90 stop-rule days are not filled); C's own organic block for months 3, 9 and 12 triggers (figures above come from the simulator summary and strategy review points).
- **A/B metric approximation:** the simulator tests click-to-lead; the strategy's metric is cost per demo request. Not called, so the difference does not change a result.
- **Keyword volumes** (placeholders, public data only in research), organic tools cost (public data only), company-page click rate (assumption) and the US own-brand CPC (public data only) drive the organic and paid ranges; treat the organic absolute numbers as low confidence.
- **Break-even:**: connect HubSpot for your deal values (deal value and gross margin, companies/anthropic/inputs.md §9). Not computed.
- **Not modelled:** LinkedIn frequency rule; no creative refresh after fatigue; no synergy between paid and organic (the strategy's "organic plus paid lowers cost per lead" stays a claim).
- **US benchmarks** used for LinkedIn UK without a UK factor; USD to EUR at 0.92 is an unsourced assumption.

## Proposed lessons (for learnings.md, not written by this step)

1. A channel mix whose parts run different lengths cannot be played out day by day. Proposed: `simulate.py` takes a start day per part so the monitor can play the calendar as planned, and writes the whole-mix file the dashboard chart reads.
2. The gate of a staged launch (LinkedIn UK released on day 30 only if the US part passes) needs a rule in the simulator, or the monitor reports the gate as an approximation every time.
3. Fatigue must be read per channel: the blended block never reaches the 0.85 warn band, while LinkedIn alone warns on day 18.

## Sources

1. S1: `runs/example-claude-design/raw/08-sim-output.json` (simulated: options A, B, C; organic C; A/B callable false; sensitivity), 2026-11-28
2. S2: `runs/example-claude-design/raw/09-daily-strategy-organic.json` (simulated, daily, blended paid part of C; per-day percentiles, paths, stop-rule and fatigue tables), 2026-11-28
3. S3: `runs/example-claude-design/raw/09-daily-base-paid-google-us.json` (simulated, daily, Google US part), 2026-11-28
4. S4: `runs/example-claude-design/raw/09-daily-base-paid-linkedin-uk.json` (simulated, daily, LinkedIn UK part; fatigue day 18), 2026-11-28
5. S5: `runs/example-claude-design/raw/09-daily-test.json` (simulated, daily, option A paid part; path ends), 2026-11-28
6. S6: `runs/example-claude-design/raw/09-daily-base.json` (simulated, daily, option B paid part; path ends), 2026-11-28
7. S7: `runs/example-claude-design/raw/08-sim-output-paid.json` (simulated, paid-only channel mix; whole-mix paid summary), 2026-11-28
8. S8: `runs/example-claude-design/08-simulation.md` (simulator report: monthly organic table, Google day-29 MQL expectation, A/B sample size), 2026-11-28
