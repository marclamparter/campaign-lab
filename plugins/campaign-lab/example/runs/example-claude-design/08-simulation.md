# Simulation (step 8): anthropic, claude-design

- **Agent:** simulator · **Run:** runs/example-claude-design · **Written:** 2026-11-28 · **Status:** complete (with approximations listed under Gaps)
- **Mode:** mixed · **Goal:** growth (lead gen) · **Simulation runs:** 5,000 per option, seed 42 · **Region:** US first, then UK
- **Chosen option (checkpoint 4):** C, `strategy-organic`. Compared with B (`base`) and A (`test`).
- Raw files: `raw/08-sim-input.json`, `raw/08-sim-output.json` (A, B, C, paid and organic combined); `raw/08-sim-input-paid.json`, `raw/08-sim-output-paid.json` (paid only, Google US and LinkedIn UK per channel).

## Summary

- **Paid, judged on media cost (the user's rule at checkpoint 4):** option C's paid part (same plan as B) costs **€341 per MQL typical (P10 €165 – P90 €804)** in the main run. P50 is under the €450 ceiling and inside the €300–€450 band; 65% of runs are under €450 (simulated, S6). With paid team hours (3–5 h/week at €60) B's paid part is **€384 (€185–€953)**.
- **Paid volume (main run):** 65 MQLs (12–135) from 147 leads (31–290) on €22,500; CPC €4.34 (€2.72–€6.90), if the day-30 gate releases LinkedIn UK [S6]. The separate per-channel run is in the Funnel and Ceiling sections, labelled as not the page's figures.
- **Combined (total cost, reported, not used to fail C):** C is **€770 per MQL (€376–€2,786)** and 16.8% of runs are under €450. B is €457 (€221–€1,306), A €520 (€251–€1,550). The 12 months of organic cost €24,176–€31,042 of time and bring about 2 MQLs (0–6) [S6].
- **Organic C, judged on leading indicators (the user's rule):** 12 months: about 32,000 LinkedIn page impressions (15,000–67,000), 104 SEO visits (33–325), 286 visits in total (131–616), 62 returning visitors (26–145). SEO is near zero until month 5 and reaches about 21 visits a month at month 12 (P50). With the AI-answer click loss of 34.5%–84% SEO visits fall to 38 (9–137) and MQLs stay 1 (0–5).
- **Largest unknowns:** click-to-lead (a 2% demo-form median, public data only for Anthropic), CPC (US own-brand CPC: public data only), and keyword volumes (all: public data only; placeholder ranges used for the organic part).
- The A/B hook test cannot be called inside the campaign (needs 10,298 clicks per variant, about 1,900 expected).

## Options compared (P10 / P50 / P90)

Cost per MQL on the total-cost basis (media + paid team hours + organic hours at €60/h; organic tools not found, not counted) [S6]:

| Metric | A: Google US + page organic 6 mo | B: Google + LinkedIn UK + page organic 6 mo | C (chosen): B paid + 12-month SEO and page |
|---|---|---|---|
| Total cost | €13,480 / €20,072 / €21,361 | €16,820 / €29,474 / €30,834 | €39,001 / €51,111 / €55,452 |
| Leads | 20 / 82 / 163 | 33 / 148 / 293 | 37 / 154 / 298 |
| Cost per lead | €125 / €250 / €704 | €102 / €201 / €529 | €174 / €340 / €1,091 |
| MQL | 8 / 39 / 81 | 13 / 65 / 135 | 14 / 68 / 138 |
| **Cost per MQL, combined** | €251 / €520 / €1,550 | €221 / €457 / €1,306 | €376 / €770 / €2,786 |
| Share of runs with no MQL (undefined) | 2.4% | 0.7% | 0.4% |

Paid part only [S6, S7]:

| Metric | A paid (Google) | B paid (blended model) | C paid (blended model, day 70) | B/C per channel (mix run, adds up) |
|---|---|---|---|---|
| Media cost per MQL | €346 (165–763) | €346 (168–742) | €341 (165–804) | €313 (181–567) (separate per-channel run, not the page's figures) |
| Cost per MQL with paid hours | €394 (189–1,001) | €384 (185–953) | not read, same inputs as B | n/a (no hours in this run) |
| Leads | 80 (18–161) | 145 (30–292) | 147 (31–290) | 152 (70–258) |
| MQL | 38 (7–81) | 64 (12–134) | 65 (12–135) | 67 (29–119) |
| Cost per lead | €167 (83–381) | €153 (77–321) | €152 (78–321) | €136 (83–233) |
| Share of runs under €450 per MQL | 63% | 65% | n/a | n/a |

Conversion rate (click to lead) P50 about 1.9% for Google (assumption range 1%–3%); blended 2.9% (1.5%–4.7%).

## Funnel per option

**Option A (Google US, 59 days, €13,500).** Impressions 99,096 (33,569–221,828); clicks 3,883 (1,414–6,504); CPC €3.24 (€2.06–€5.10); leads 80 (18–161); MQL 38 (7–81). Organic page-only 6 months: 3.2 h/week (2.7–3.8), €4,951 of time (€4,143–€5,914), 73 visits (27–186), MQL 0 (0–2); cost per MQL €4,245 (€1,576–€5,607) when one exists, but no MQL in 56% of runs. Combined: 39 MQL, €520 per MQL.

**Option B (Google US + LinkedIn UK, 70 days, €22,500).** Per channel in the separate per-channel run (not the page's figures): Google US spend €13,500 (59 days), clicks 3,825 (1,411–6,483), leads 75 (17–152), MQL 36 (7–76); LinkedIn UK spend €9,000 (39 days), clicks 1,124 (580–1,911), CTR 0.49% (0.33%–0.67%), leads 69 (23–145), MQL 28 (8–60). Blended (both channels added up per run): clicks 5,022 (2,501–7,801), CPC €4.19 (€2.80–€6.23), leads 152 (70–258), MQL 67 (29–119), cost per lead €136 (€83–€233). Organic page-only as in A.

**Option C (chosen).** Paid as B (see above). Organic, 12 months, company page (2 posts a week) plus 2 SEO articles a month, 8.8 hours a week (7.8–10.0) against 10 available; 9.2% of runs go over capacity. Time cost €27,428 (€24,176–€31,042). Impressions 31,934 (15,203–67,461); social clicks 145 (52–377); SEO visits 104 (33–325); visits 286 (131–616); leads 5 (1–14); MQL 2 (0–6). Organic alone: €10,458 per MQL (€4,038–€28,252), no MQL in 17% of runs. Organic is 54% of total cost (P50) and about 3% of MQLs.

Monthly curve, organic C (P50 unless stated) [S6]:

| Month | SEO ramp (P50) | SEO visits that month | Cumulative cost | Cumulative MQL | Cumulative cost per MQL |
|---|---|---|---|---|---|
| 1 | 0.7% | 0 (0–1) | €2,286 | 0 | none (89% of runs have no MQL yet) |
| 2 | 1.9% | 0 (0–2) | €4,571 | 0 | none |
| 6 | 23% | 5 (1–18) | €13,714 | 1 (0–2) | €12,311 (€4,172–€15,073) |
| 9 | 65% | 15 (4–46) | €20,571 | 1 (0–4) | €10,534 (€4,351–€21,902) |
| 12 | 92% | 21 (6–64) | €27,428 | 2 (0–6) | €10,458 (€4,038–€28,252) |

(Months 3-5, 7-8, 10-11 are in `raw/08-sim-output.json` `per_month`.) Month under the €450 ceiling: never in 12 months at P50; 0% of runs are under €450 at month 12.

Keywords, C (volume placeholders; not found in research): Claude Design pricing (price, new page, target 3) 43 visits over 12 months (11–158); Claude Design usage limit (informational, target 3) 43 (12–157); Claude Design vs Figma (solution, target 10) 7 (1–23). "AI pitch deck generator" was left out: the SEO step gives no forecast for it.

**Downside, C (AI-answer click loss 34.5%–84%, sourced S10, S11):** organic SEO visits 38 (9–137), visits 207 (90–463), MQL 1 (0–5), cost per MQL €13,379 (€5,157–€29,040); combined C €777 per MQL (€378–€2,923), 16.4% of runs under €450. The base curve already spans CTR with and without an AI answer, so the downside partly double counts; read it as a floor. Option A and B have no SEO, so there is no sourced downside for them; the script reports it equal to the base.

## Ceiling check (cost per MQL vs €300–€450, assumption)

| Option | Paid part (media basis) | Combined (total cost) | Result |
|---|---|---|---|
| A | P50 €346; script check €355, passes; 63% of runs under €450 | P50 €520; script check €529, fails; 40% under €450 | Paid passes, combined fails |
| B | P50 €346 (blended) / €313 (per channel); script check €352, passes; 65% under €450 | P50 €457, €7 over €450 (fails by the strict test, inside the noise) | Paid passes, combined borderline |
| **C (chosen)** | P50 €341; passes (separate per-channel run €313, not the page's figures) | P50 €770; script check €772, fails; 16.8% under €450 | Paid passes; combined fails, **reported, not used to fail C** |

Paid P50 sits inside the €300–€450 band. Under €300 only in about one run in four (P10 is €165–€181, P50 €313–€346). The strategy's stop rules fire in the runs where the cost is high: the day-30 pause above €600 triggers in 23%–24% of paid runs (Google 23%, LinkedIn 19%).

## Break-even (assumption)

Deal value and gross margin: connect HubSpot for your deal values in `companies/anthropic/inputs.md` §9, so no number is given. Formulas, on total cost (gross profit, not revenue, not ROI; never changes the ceiling check) [S6]:

- Deals to break even = ceil(campaign cost ÷ (deal value × gross margin)): deal value: connect HubSpot for your deal values, gross margin not found.
- Deal value at which one deal pays back = campaign cost ÷ gross margin: gross margin: connect HubSpot for your deal values.
- Campaign cost to use (total cost, P50 / P90): A €20,072 / €21,361; B €29,474 / €30,834; C €51,111 / €55,452. Paid only, with hours: A €15,278 / €15,914; B €24,627 / €25,397.
- The media plan's list-price check (Team plan 2–5 seats about €442–€1,380 a year at an unsourced 0.92 rate) is an inference, not an input of this model: at 100% margin B's paid cost of about €24,900 needs 19–57 such deals [S1].

## Pipeline view

Not shown: no confirmed deal values.

## Sensitivity (top 3 per option, effect on combined cost per MQL) [S6]

| Option | Driver | P50 in low decile | P50 in high decile | Swing |
|---|---|---|---|---|
| C | Paid click-to-lead (1.5%–4.7% blended) | €2,538 | €413 | −€2,125 |
| C | Paid CPC (€2.53–€6.40 blended) | €409 | €2,256 | +€1,847 |
| C | Paid lead-to-MQL | €1,186 | €594 | −€592 |
| A | Paid click-to-lead | €1,383 | €287 | −€1,097 |
| A | Paid CPC | €282 | €1,103 | +€821 |
| A | Paid lead-to-MQL | €751 | €378 | −€373 |
| B | Paid click-to-lead (paid part only) | €742 | €179 | −€563 |

For B only the paid part's driver is cited here; its combined drivers are in the raw output. What would firm them up: a landing-page test for click-to-lead (the single biggest driver, a vendor median: public data only for Anthropic); the first week's Google Ads CPC (US own-brand CPC is not found and US non-brand is $8.50–$14.00, about €460–€894 per MQL bottom-up in the media plan); sales feedback on the lead-to-MQL share. In the organic part, impressions per post, CTR level and keyword volume dominate (swings of €6,300–€7,600 on organic cost per MQL), all unsourced or placeholders. Diminishing returns: saturation is set at the planned daily pace (€229 Google, €231 LinkedIn UK) so it does not bind in the test; it matters in the scale budget, where the media plan assumes a 15%–30% cost uplift at the cap (assumption).

## A/B sample size

Test: hook, winning metric click-to-lead (the script supports click-to-lead or CTR; the strategy's metric, cost per qualified demo request, cannot be called). Baseline about 1.9% (P50). At a 30% minimum detectable lift, 95% confidence and 80% power, each variant needs **10,298 clicks**; Google delivers about 1,937 per variant (P10 711 – P90 3,250), so the sample is reached in 0% of runs. At the 2% baseline the sample-size guide gives about 20,000 per variant for a 20% lift. **A winner cannot be called within the campaign**: treat the hook result as directional, per the strategy, and decide on CTR (needs far fewer trials) only if the team agrees it is the winning metric in advance.

## Trigger points

From the Google part of option A (same pace as B/C Google) [S6]:

- Day 7: cumulative CTR below 2.2% means a weaker hook: switch to the stronger variant. CPC above €5.07: narrow keywords. Leads below 4: check tracking and landing page before touching budget. MQL below 1: the stop rule pauses the part (fires in about 4% of Google runs). No other stop decision before day 7 (MLK Day, day 4).
- Day 14: leads below 8 or MQL below 3: check tracking, form and offer. Cost per lead above €270 for 5 days after day 14: review lead quality (flag; 20% of runs).
- Day 21: from day 21 cost per MQL above €450 for 14 days: cut the daily budget 30% (the script only flags it; the cut is manual); about 12% of runs.
- Day 30: cost per MQL above €600: pause the part (fires in 23% of Google runs); this is also the UK gate (US at least 15 MQLs at or under €450). Expected cumulative MQL at day 29 is 19 (7–41), so the 15-MQL gate is met in most but not all runs.
- LinkedIn UK: CTR multiplier falls under 0.85 around day 18 in every run (fatigue assumption), so plan a new creative then; frequency above 4 per member in 7 days also triggers it (not modelled, no audience size).
- Organic (C): month 3 visits below 15, check posting cadence; month 6 SEO visits below the P10 (about 1) means rankings are slower than planned, check indexing before adding pages; month 9 no demo request from any page: move article hours to page posts; month 12 compare organic total cost per MQL with €300–€450.

## Assumptions (every input; all stay assumptions until Anthropic confirms)

| Name | Range (P10–P90) | Source |
|---|---|---|
| Google CPC | €2.03–€5.01 | S1 (EU generic B2B rows applied to US own-brand terms; US own-brand CPC not found, US non-brand far higher) |
| Google CTR | 2%–6% | assumption, not found; sets impressions and fatigue only |
| Google click-to-lead | 1%–3% | S8 via S1; US-based, no market factor needed (US market) |
| Google lead-to-MQL | 36%–60% | S9 via S1 (36% low sourced), high assumption |
| LinkedIn UK CPC | €4–€11 | S1 (UK not found; EU low, US high); US-based, no UK factor |
| LinkedIn UK CTR | 0.38%–0.78% | S1 (US); flagged US-based |
| LinkedIn UK click-to-lead | 3%–10% | S1 (US Lead Gen Forms); flagged US-based |
| LinkedIn UK lead-to-MQL | 30%–50% | S9 via S1 (38%), range assumed |
| Blended paid (B, C in the combined model) | CPC €2.53–€6.40; click-to-lead 1.5%–4.7%; lead-to-MQL 33%–56% | derived from the two channels above; approximation |
| Fatigue | Google half-life 90 days, floor 0.9; LinkedIn 25 days, floor 0.6; blended 45 days, 0.8 | assumption |
| Saturation | €229, €231 and €321 per day, elasticity 0.7 | assumption (planned pace; search volume and UK audience: public data only) |
| Paid team hours | 3–5 h/week at €60 | S2 (assumption) |
| Hourly rate | €60 | S5 §8, given by the user |
| Organic hours per post / article / other | 1–1.5 h / 8–12 h / 0.5–1 h (A, B) and 1.5–2 h (C) | assumption, no source |
| Company-page impressions per post | 150–659 | high: S12 (median, region not stated); low assumption |
| Company-page click rate | 0.2%–0.8% | assumption, not found |
| SEO CTR by position (3, 10) | 0.8%–5.8%, 0.1%–0.5% | S4 via S10 (US-weighted; low with AI answer, high without) |
| SEO ramp midpoint | month 7–9 | S1 (assumption) |
| Keyword volume per month | 200–1,000 (pricing, usage limit), 300–1,500 (vs Figma) | placeholder assumption, could not be read in S3, S4 |
| Organic click-to-lead | 1%–3%; pricing 2%–5%; usage limit 0.2%–1% | S8 for the shared range; keyword values assumption |
| Organic lead-to-MQL | 30%–50% | S9 (SEO 41%), range assumed |
| AI-answer click loss (downside) | 34.5%–84% | S4, S10, S11 |
| Ceiling | €300–€450 (script ceiling €450, cost per lead €270) | S5 §2, assumption |
| Deal value, gross margin | not found | S5 §9 |

## Gaps

- Approximation: options B and C use one blended paid block in the combined model (€22,500 over 70 days, constant daily spend) because a mixed option takes one paid block; the LinkedIn start on day 31 and the day-30 gate are not modelled there. The per-channel mix run is the better read of the paid part (€313 versus €341–€346). The gate is not modelled: results are "if released".
- Approximation of the stop rules (script supports pause or flag only, on cumulative values): "0 MQL at €1,350" is "0 MQL after day 7" (pause); "trim 30% from day 21 with 10 MQL" is a flag on cost per MQL above €450 for 14 days; the trailing 14-day window is cumulative; "max CPC €6" and "CPL above €270 after 30 requests" are flags. Pause and flag are counted, never applied as a 30% cut. No run without stop rules was made, so their effect on the results is not isolated.
- The model has no seasonality, one draw per run for each assumption, no creative refresh after fatigue, and no synergy between paid and organic (the strategy's "organic plus paid lowers cost per lead" stays a labelled claim).
- Organic keyword volumes, click rates and impressions per post are placeholders or unsourced; the organic part's absolute numbers are low confidence. The SEO CTR table already spans AI-answer and no-AI cases, so the downside is partly double counted. Targets 3 and 3 for new pages are flagged by the script as ambitious (plan 5–10 first); the SEO step treats strategy targets as upper bounds.
- No tools or production cost (not found), no social reach loss, no sourced downside for page-only organic (A, B); the 3 option lines for A/B carry the base as downside.
- US-based benchmarks used for LinkedIn UK without a UK factor (none sourced); USD to EUR 0.92 is an unsourced assumption carried from the media plan; Google non-brand US CPC would put cost per MQL above the ceiling (€460–€894).
- Option B's combined sensitivity and ceiling probability, and option C's paid-part cost with hours, were not read out for this report; they are in the raw output.
- Connections: HubSpot and Google Ads / LinkedIn Campaign Manager not connected, public research used for all rates; Meta excluded as a channel.
- From public Google search data. Connect Google Ads Keyword Planner API for more depth.

## Sources

1. S1: `runs/example-claude-design/08-media-plan.json` (costs, options, ceiling), 2026-11-28
2. S2: `runs/example-claude-design/06-strategy.json` (stop rules, A/B, organic plan), 2026-11-28
3. S3: `runs/example-claude-design/06b-seo.json` (keywords, positions), 2026-11-28
4. S4: `runs/example-claude-design/04-market.json` (CTR by position, click loss, reach per post), 2026-11-28
5. S5: `companies/anthropic/inputs.md` (§2 ceiling, §8 hours and rate, §9 deal economics), 2026-11-28
6. S6: `runs/example-claude-design/raw/08-sim-output.json` (simulated), 2026-11-28
7. S7: `runs/example-claude-design/raw/08-sim-output-paid.json` (simulated), 2026-11-28
8. S8: SaaS Hero, B2B SaaS demo conversion benchmarks, https://www.saashero.net/uncategorized/b2b-saas-demo-conversion-benchmarks/, 2026-03-10, accessed 2026-11-28
9. S9: Prospeo, Lead to MQL conversion rate 2026, https://prospeo.io/s/lead-to-mql-conversion-rate, 2026 (no date), accessed 2026-11-28
10. S10: First Page Sage, Google CTR by ranking position, https://firstpagesage.com/seo-blog/reports/google-click-through-rates-ctrs-by-ranking-position/, 2026-09-22, accessed 2026-11-28
11. S11: Ahrefs, AI Overviews reduce clicks, https://ahrefs.com/blog/ai-overviews-reduce-clicks-update/, 2026-02-04, accessed 2026-11-28
12. S12: AuthoredUp, how to use LinkedIn for business, https://authoredup.com/blog/how-to-use-linkedin-for-business, 2026-09-08, accessed 2026-11-28
