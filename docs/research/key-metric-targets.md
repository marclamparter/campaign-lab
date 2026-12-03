# Key-metric targets and confidence: research and decision

Status: **approved by the owner on 2026-12-03, with one change: one threshold, no bands.** Not built yet. The build runs in the main campaign-lab session after 1.1.8 is released: a mockup of checkpoints 2 and 4 for Perplexity first, then rules and tests. Nothing is released until the owner says yes.

**The problem.** The shipped Perplexity example (`plugins/campaign-lab/example/runs/example-perplexity-search-api/`) ends with a 52% chance of staying under its €1,333-per-MQL target. The run calls that a pass because its P50 is under the target. A plan should reach its target with real confidence, or the run should say early that it can't and offer a better path.

## The decision (approved)

- **One threshold: at least a 70% chance of hitting the key-metric target.** No 50–69% zone and no separate level for scale budgets.
- **Applies to any key metric with a target:** cost per MQL, cost per lead, cost per new visitor, cost per click, and so on.
- **A quick simulation runs before checkpoint 2,** on the strategist's plan.
- **70% or more:** go ahead.
- **Below 70%:** checkpoint 2 says plainly **"Target won't be hit (X% chance)"** and suggests up to three options:
  1. a realistic target at 70%;
  2. a better channel mix;
  3. a cheap test to pin down the biggest unknown.
- **The simulator script calculates the 70% target, not a person.** For Perplexity that target is **€1,992 per MQL**, not the ~€1,900 estimated by hand earlier (part 2.2).

---

## Part 1. Industry standard

### 1.1 What the P-levels mean

For a cost metric (lower is better), **P*x*** is the value that *x*% of outcomes stay at or under. A target at P70 therefore has a 70% chance of being met. Campaign Lab's `prob_under_ceiling` is the same idea read the other way round.

The direction of P-numbers varies between organisations, and McKinsey describes a case where two business units' P10 and P90 meant opposite things ([McKinsey, Advanced FP&A practices](https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/advanced-fp-and-a-practices-for-a-volatile-macroeconomic-and-business-environment)). That is why the run says "X% chance", never a bare P-number.

### 1.2 Project cost estimating, the most formal practice

**Verified in the full documents on 2026-12-03:**

**Australian Government, Department of Finance** ([Defining P50 and P80](https://finance.gov.au/government/managing-commonwealth-resources/commonwealth-property-management-framework-rmg-500/defining-p50-and-p80), web page):
- Entities "must use a P50 confidence level in the cost estimate at First Stage" and P80 "at Second Stage Approval".
- P80 is "a cost that will not be exceeded 80% of the time".
- The page also notes that estimates rise more often than they fall, "indicating probable optimism bias".

**Australian Department of Infrastructure, Guidance Note 3B** ([3B, v2.0, Nov 2023](https://investment.infrastructure.gov.au/sites/default/files/documents/guidance-note-3B-deterministic-contingency-v2.pdf), p. 2):
- The department "requires cost estimates for projects seeking Commonwealth funding to be presented as both a P50 and a P90 project estimate".
- P90 has "a 90% likelihood that the final project cost will not exceed this value".

**US GAO, Cost Estimating and Assessment Guide** ([GAO-20-195G](https://www.gao.gov/assets/gao-20-195g.pdf), pp. 159–160):
- "No specific confidence level is considered a best practice". Budgeting to the mean of the S-curve is common.
- "For a high risk program, adopting a higher confidence level estimate (70 or 80 percent)" raises confidence of success. It also lowers the chance of re-baselining.
- The worked example budgets "at the 70th percentile".

**AACE International, RP 118R-21** ([public sample](https://web.aacei.org/docs/default-source/toc/toc_118r-21.pdf), 6 pages):
- Gives **no percentile**. It is about method.
- Monte Carlo "estimate ranging" is "not recommended when the project scope is not well-defined".
- In those situations it "tends to underestimate contingency, often by significant amounts".
- I read the public sample only; the full RP is for AACE members.

**From secondary sources (not re-read in full):**

**NASA, NPR 7120.5 JCL policy** ([JCL FAQ](https://www.nasa.gov/pdf/394931main_JCL_FAQ_10_12_09.pdf), [NID 7120.122](https://nodis3.gsfc.nasa.gov/OPD_Docs/NID_7120_122_.pdf)):
- 70% joint cost-and-schedule confidence for the baseline.
- Projects funded at 50% or more.

**UK Green Book, optimism bias, and Flyvbjerg** ([Green Book guidance](https://www.gov.uk/government/publications/green-book-supplementary-guidance-optimism-bias), [Flyvbjerg](https://arxiv.org/pdf/1302.3642)):
- The cost uplift is chosen by the overrun risk the funder accepts.
- Roads: +15% if a 50% risk of overrun is accepted, +45% if only 10%.

**The pattern:**
- P50 is the expected figure, used early.
- Commitments sit at **P70–P80**: GAO for high-risk programmes, NASA, and Australia's second-stage approval.
- P90 is a funding ceiling.
- No body calls one percentile best practice (GAO says so outright), so 70% is a policy choice. It is a well-supported one.

### 1.3 Budget forecasting (FP&A)

- FP&A uses Monte Carlo ranges and probability-weighted scenarios to set realistic stretch goals ([McKinsey](https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/advanced-fp-and-a-practices-for-a-volatile-macroeconomic-and-business-environment)).
- It keeps three numbers apart: a **target** is the ambition, a **budget** is the commitment, and a **forecast** is the expectation. The forecast is never bent to match the budget ([Wolters Kluwer](https://www.wolterskluwer.com/en/expert-insights/enterprise-budgeting-planning-forecasting-ultimate-guide)).
- I found no FP&A standard percentile; each company sets its own.

### 1.4 Performance marketing

- **Platforms set targets from measured history.** Google recommends a Target CPA equal to the last 30 days' average CPA, judged on at least 30 conversions ([About Target CPA bidding](https://support.google.com/google-ads/answer/6268632?hl=en)). Advertisers change it in 10–20% steps ([Search Engine Land](https://searchengineland.com/target-cpa-bidding-451823)).
- **An aggressive target on little data backfires.** In one test with a target 20% below the actual CPA, a campaign with 11 conversions saw its CPA rise 64% ([Seer Interactive](https://www.seerinteractive.com/insights/target-cpa-work)).
- **Volume decides whether a target can be read at all.** Meta's learning phase needs about 50 events per ad set per week (secondary source: [Social Media Examiner](https://www.socialmediaexaminer.com/how-to-exit-the-facebook-ads-learning-phase-quicker/)). Campaign Lab's playbook §6 already has this floor.
- **Planning tools show ranges or points, but no confidence policy.** Google Performance Planner shows a point ([deck](https://services.google.com/fh/files/misc/performance_planner_product_deck_global_q1_2019_en.pdf)). Search Ads 360 shows a range ([help](https://support.google.com/sa360/answer/6058504)). Meridian plans to a target ROI or mROI with credible intervals ([Meridian](https://developers.google.com/meridian/docs/basics/about-the-project), [Scenario Planner](https://developers.google.com/meridian/docs/scenario-planning/meridian-scenario-planner)).
- **A/B tools use 95% "chance to beat" by convention** ([Optimizely](https://support.optimizely.com/hc/en-us/articles/42734792850061), [VWO](https://vwo.com/blog/bayesian-a-b-testing/), [Statsig](https://statsig.com/bayesiancalculator)). That answers "which variant is better", not "will we hit a cost target".
- **Uncalibrated ranges are too narrow.** People's "90%" ranges hold the truth only about half the time ([Hubbard, ch. 5](https://www.oreilly.com/library/view/how-to-measure/9781118836446/c05.xhtml)). A first test is worth most when it measures the input with the highest value of information.

**Where evidence is thin:** no published marketing standard says "plan cost per MQL to P70". The percentile comes from costing practice. The marketing evidence covers *how* targets are set: from measured data, with enough volume, in small steps.

### 1.5 Two facts that matter for Campaign Lab

1. **Small tests are capped by count noise.** Suppose every rate were known exactly, the plan expected 15 MQLs and needed 14 to stay under the target. The chance would still be only about 64% (Poisson; my calculation, used here only to explain the shape). With 30 expected MQLs it is about 73%. In practice, a 70% bar needs roughly the playbook's 30-conversion floor.
2. **Wide proxy inputs put the target near the median.** When P10–P90 spans about 10×, a target set at the median gives about 50%. That is the Perplexity case. AACE warns that Monte Carlo *understates* this spread when inputs are poorly defined.

---

## Part 2. Our current flow

### 2.1 Where the key metric and its target are set

| Step | What happens | File and excerpt |
|---|---|---|
| **Setup, screen 4** | Key metrics are pre-filled from the campaign type, simulated metrics only | `reference/playbook.md` §2a: "Set at Setup (checkpoint 0), before any research. The strategist plans within them and does not change them." |
| **Setup, screen 5** | **The target (ceiling) is set here, before any research.** The suggested caps are fixed | `reference/questions.json`: "Max cost per {result}?" with `{cap1}`, `{cap2}`, "Let research decide"; `skills/run/SKILL.md` lab map: `"Lead gen": {"result": "MQL", "caps": ["Under €300", "Under €500"]}` |
| Playbook §1 and §6 | The bar is P50 | §1: "If the numbers don't work at the typical (P50) outcome, say so." §6 Ceiling 2: "A channel whose expected cost per MQL (P50) is above the top of the target range is not recommended." |
| Step 4, market researcher | Typical cost per MQL by channel (inputs §7). No probability | `agents/market-researcher.md` item 6 |
| Checkpoint 1 | The target is translated into per-sign-up terms, with no chance given | Perplexity `state.json` CP1: "€1,333 ceiling = about €40–107 per sign-up at a 3–8% purchase rate (proxy)" |
| **Step 6, strategist** | Success criteria and stop rules come from the target. No simulation | `agents/strategist.md` item 9: "The metric that decides: **cost per MQL** against the target" |
| **Checkpoint 2** | The plan is approved on midpoints | Perplexity `06-strategy.md`: "under the €1,333 ceiling at two of three midpoints … The media planner and simulator replace this." CP2 summary: "14–36 MQLs at €500–1,333 (low confidence, not simulated)" |
| **Step 8, media planner** | **First probability** (V37) | `agents/media-planner.md` item 5: "Record each option's `simulated` (`{"p10", "p50", "p90", "prob_under_ceiling", …}`)" |
| Checkpoint 4 | Shows the chance. Fails only when P50 fails | `skills/run/SKILL.md`: "If no option passes the ceiling at P50, say so plainly before the question." |
| Simulator | Final chance and `passes_ceiling_p50` | `agents/simulator.md` item 4; `scripts/simulate.py` `ceiling_check` returns `passes_p50` and `prob_under_ceiling` |

**A run first learns its chance at step 8**, the media planner's `cl-simulate` run just before checkpoint 4. By then audience, channel, offer and copy are approved. No rule asks for a minimum chance: the only test is `passes_p50`.

### 2.2 Where the 52% comes from (Perplexity example)

- **The target.** €1,333 per MQL, typed at Setup (`state.json` → `setup.budget.max_cost`). It equals the budget divided by a hoped-for count (`06-strategy.md`: "14 = €18,000 ÷ €1,333"), not research.
- **The inputs** (`raw/08-sim-input.json`). All four are wide ranges, mostly proxies:

  | Input | Range |
  |---|---|
  | TLDR AI price per send | €2,000–6,500 ("unpublished") |
  | CTR | 0.4–1.5% |
  | Click-to-sign-up | 0.5–3% |
  | Lead-to-MQL | 3–8% ("OpenView free-to-paid proxy") |

- **Checkpoint 2.** Midpoints only (€837–€1,524), "not simulated". The owner took bolder option 1.
- **Step 8.** The media planner simulated the options for the first time: **51%** chance at €1,281 P50. It wrote "It is a coin flip, not a pass." Checkpoint 4 was approved.
- **The simulator.** `ceiling_check`: P50 €1,250, `prob_under_ceiling` **0.5245**, `passes_p50: true`. The summary table says €1,195 because it is computed differently (decision 08s-D2).
- **The 70% target, calculated by the script.** I re-ran `scripts/simulate.py` on the run's own input with its own settings (2,000 runs, seed 42). It reproduces 0.5245 exactly. Reading the 70% and 80% levels from the same simulated cost-per-MQL values gives:

  | Option | P50 | 70% level | 80% level | Chance under €1,333 |
  |---|---|---|---|---|
  | tldr-weighted (chosen) | €1,250 | **€1,992** | €2,857 | 52.45% |
  | tldr-only | €1,176 | €2,024 | €3,036 | 53.05% |

  The earlier hand estimate (~€1,900, log-normal fit) was 5% low. The script has no field for this yet, so I added a wrapper at run time and changed no code. The build adds the field (part 3.4).

  ```bash
  # from plugins/campaign-lab/: wrap ceiling_check to also report np.quantile(a, [.5, .7, .8]) and call
  # simulate.run("example/runs/example-perplexity-search-api/raw/08-sim-input.json", runs=2000, seed=42)
  ```

**Diagnosis.** Nothing between Setup and step 8 tests the target against evidence. The only pass rule is P50. The test is small (about 15 MQLs). The run did say "coin flip", but only at checkpoint 4, after channel, offer and target were fixed.

---

## Part 3. What gets built (approved, with the owner's change)

### 3.1 Who checks, and when

| Step | Check |
|---|---|
| **Step 6, strategist: the target check** | Runs `cl-simulate` on the plan's channel mix with the assumption ranges it already writes, using the run size (2,000 quick, 5,000 full). Records `data.target_check` |
| Step 6a, challenger | When the plan is under 70%, each bolder option carries its own simulated chance. The strategist's script call runs them; the challenger keeps its 10 turns and no tools |
| **Checkpoint 2** | Shows the check first (3.3) |
| Step 8, media planner | Same 70% test on each option (V37 already simulates). An option under 70% is shown as "won't be hit" |
| Simulator | Reports the 70% target per option, so checkpoint 4 and the recommendation say the same |

This moves the run's first knowledge of its chance from step 8 to **step 6, before checkpoint 2**, while channel, offer and target can still change.

### 3.2 The rule

**At least a 70% chance of hitting the key-metric target.** One bar for every run, every campaign type and every key metric with a target. P50 under the target is no longer enough on its own.

### 3.3 What the owner sees

**At checkpoint 2, at or above 70%,** one line before the plan:

> **Target check:** €1,333 per MQL: 74% chance. On track.

**At checkpoint 2, below 70%** (the Perplexity case):

> **Target won't be hit (52% chance)** of €1,333 per MQL with this plan.
> Options:
> 1. **Realistic target:** €1,992 per MQL has a 70% chance.
> 2. **Better channel mix:** <challenger's option>, X% chance at €1,333.
> 3. **Cheap test first:** the biggest unknown is TLDR AI's price (unpublished). A rate-card quote pins it down before any spend.

The checkpoint 2 question offers these next to Approve, Bolder 1 and Bolder 2.

**At checkpoint 4,** every option row shows "X% chance", and below 70% "won't be hit", with that option's 70% target. The dashboard part of this waits for the session that owns the dashboard.

### 3.4 What the check outputs

`06-strategy.json` → `data.target_check` (the same shape on each challenger option and media-plan option):

```json
"target_check": {
  "metric": "cost_per_mql", "target": 1333, "bar": 0.70,
  "chance": 0.5245, "hit": false,
  "p50": 1250, "target_at_70": 1992,
  "top_driver": {"name": "TLDR AI price per send", "source": "assumption (unpublished)"},
  "options": [
    {"kind": "target", "value": 1992, "chance": 0.70},
    {"kind": "mix", "option": "bolder-1", "chance": 0.0},
    {"kind": "test", "driver": "TLDR AI price", "how": "rate-card quote"}
  ],
  "runs": 2000, "source": "raw/06-target-check.json"
}
```

`scripts/simulate.py` → `ceiling_check.<metric>` gains `target_at_70`, the 70th percentile of the simulated values, alongside `prob_under_ceiling`.

### 3.5 Files the build will touch

| File | Change |
|---|---|
| `plugins/campaign-lab/reference/playbook.md` | §1 and §6: the 70% rule replaces "P50 under the target" as the pass test |
| `plugins/campaign-lab/reference/rules.md` | New V-rules (3.6); flow text at steps 6, 6a, checkpoint 2 and 4 |
| `plugins/campaign-lab/agents/strategist.md` | The target check and `data.target_check` |
| `plugins/campaign-lab/agents/challenger.md` | A chance on each bolder option when under 70% |
| `plugins/campaign-lab/agents/media-planner.md`, `agents/simulator.md` | The 70% test per option; `target_at_70` |
| `plugins/campaign-lab/scripts/simulate.py` | `target_at_70` in `ceiling_check` (for every metric with a ceiling) |
| `plugins/campaign-lab/skills/campaign-simulation/SKILL.md` | Document the field |
| `plugins/campaign-lab/skills/run/SKILL.md`, `reference/questions.json` | The checkpoint 2 line and options; the checkpoint 4 wording |
| `plugins/campaign-lab/scripts/check_step.py` | Fail a new run's `06-strategy` without `target_check` |
| `tests/` | `test_simulate.py` (`target_at_70` matches the quantile; Perplexity input gives 0.5245 and €1,992), `check_step` (target check required, "won't be hit" below 70%), checkpoint 2 wording |
| Mockup | `docs/` checkpoint 2 and 4 for Perplexity, **before** any rule changes |

### 3.6 Rules (draft wording; IDs assigned in the build)

- **Vxx. Hit the target with at least a 70% chance.** A plan passes when `cl-simulate` gives at least a 70% chance that the key metric meets its target. P50 under the target is not enough. One bar for every run and every key metric with a target. *Why:* the Perplexity example passed at 52% because its P50 was under the target; costing practice commits at 70–80% (GAO, NASA, Australian Finance).
- **Vxx. The target is checked before checkpoint 2.** The strategist simulates its plan and records `data.target_check`; `cl-check-step` fails a strategy without it. *Why:* the Perplexity run first learned its chance at step 8, after channel, offer and copy were approved.
- **Vxx. Below 70%, say so and offer options.** Checkpoint 2 says "Target won't be hit (X% chance)" and offers a realistic target at 70% (from the script), a better channel mix with its chance, and a cheap test that pins down the biggest unknown. *Why:* a coin-flip plan was approved because no alternative was shown.
- **Vxx. The 70% target comes from the script.** `cl-simulate` reports `target_at_70`. No agent estimates it by hand. *Why:* the hand estimate (€1,900) was 5% off the script's €1,992.

### 3.7 Open questions, with suggested answers

1. **Which metric is checked when a run has several key metrics?**
   *Suggested:* the main result, i.e. the one with the Setup max cost (per MQL, new visitor, click). Any other key metric that has a target gets the same check and line. Metrics without a target are reported, not checked.
2. **What if the owner keeps the original target below 70%?**
   *Suggested:* allowed, as the owner's choice. It is recorded at checkpoint 2, and checkpoint 4 and the recommendation keep saying "won't be hit (X% chance)". The run never quietly turns it into a pass.
3. **Does the 70% bar also apply at checkpoint 4 and to the final pick?**
   *Suggested:* yes, the same check on each option. An option under 70% may still be picked, labelled "won't be hit".
4. **What about a metric `cl-simulate` cannot model** (e.g. cost per demo, a "not simulated yet" metric)?
   *Suggested:* the check says "can't be checked: not simulated yet" and checks the nearest simulated metric (cost per MQL for conversion runs), as playbook §2a already requires.
5. **What if the test is too small to ever reach 70%** (count noise, part 1.5)?
   *Suggested:* the "cheap test" or "realistic target" option says so: "about N MQLs are needed for 70%; this budget gives M at P50". No extra rule.
6. **Should Setup keep its fixed cap suggestions** (€300 / €500 for lead gen)?
   *Suggested:* keep them for now. The check before checkpoint 2 corrects a wrong guess early. Revisit after a few runs with the check.
7. **Add a warning at checkpoint 1** when the target is below every researched channel's range?
   *Suggested:* no. Keep the change small; checkpoint 2 is the check.
8. **Rounding of the realistic target?**
   *Suggested:* show the script's number rounded to whole euros (€1,992). Rounding up would make the chance read above 70%.
9. **Old runs and the shipped examples?**
   *Suggested:* leave existing runs as they are. `cl-check-step` requires `target_check` only for runs from the new version on. The mockup shows Perplexity as if the check had run.
10. **Simulation size for the check?**
    *Suggested:* the run size (2,000 quick, 5,000 full), so checkpoint 2 and checkpoint 4 numbers agree. It is one script call of a few seconds.

---

### Sources

Project costing and budgeting:
- [Australian Dept of Finance, Defining P50 and P80](https://finance.gov.au/government/managing-commonwealth-resources/commonwealth-property-management-framework-rmg-500/defining-p50-and-p80) (read in full)
- [Australian Guidance Note 3B](https://investment.infrastructure.gov.au/sites/default/files/documents/guidance-note-3B-deterministic-contingency-v2.pdf) (read in full)
- [GAO-20-195G](https://www.gao.gov/assets/gao-20-195g.pdf) (read in full)
- [AACE 118R-21, public sample](https://web.aacei.org/docs/default-source/toc/toc_118r-21.pdf) (sample read)
- [NASA JCL FAQ](https://www.nasa.gov/pdf/394931main_JCL_FAQ_10_12_09.pdf)
- [NASA NID 7120.122](https://nodis3.gsfc.nasa.gov/OPD_Docs/NID_7120_122_.pdf)
- [UK Green Book, optimism bias](https://www.gov.uk/government/publications/green-book-supplementary-guidance-optimism-bias)
- [Flyvbjerg](https://arxiv.org/pdf/1302.3642)
- [McKinsey, FP&A](https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/advanced-fp-and-a-practices-for-a-volatile-macroeconomic-and-business-environment)
- [Wolters Kluwer](https://www.wolterskluwer.com/en/expert-insights/enterprise-budgeting-planning-forecasting-ultimate-guide)

Marketing platforms and models:
- [Google Target CPA](https://support.google.com/google-ads/answer/6268632?hl=en)
- [Search Engine Land](https://searchengineland.com/target-cpa-bidding-451823)
- [Seer Interactive](https://www.seerinteractive.com/insights/target-cpa-work)
- [Performance Planner deck](https://services.google.com/fh/files/misc/performance_planner_product_deck_global_q1_2019_en.pdf)
- [SA360 help](https://support.google.com/sa360/answer/6058504)
- [Meridian](https://developers.google.com/meridian/docs/basics/about-the-project)
- [Meridian Scenario Planner](https://developers.google.com/meridian/docs/scenario-planning/meridian-scenario-planner)
- [Social Media Examiner](https://www.socialmediaexaminer.com/how-to-exit-the-facebook-ads-learning-phase-quicker/)

Experimentation and measurement:
- [Optimizely](https://support.optimizely.com/hc/en-us/articles/42734792850061)
- [VWO](https://vwo.com/blog/bayesian-a-b-testing/)
- [Statsig](https://statsig.com/bayesiancalculator)
- [Hubbard, ch. 5](https://www.oreilly.com/library/view/how-to-measure/9781118836446/c05.xhtml)
