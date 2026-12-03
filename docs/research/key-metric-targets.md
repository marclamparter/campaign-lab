# Key-metric targets and confidence: research and proposal

Status: **research and proposal only.** Nothing here is applied. Changes to rules, playbook, agents or skills are made only after the owner approves them (rules.md, Self-learning).
Written 2026-12-03 on branch `claude/kpi-target-research-484981`.

**The problem.** The shipped Perplexity example (`plugins/campaign-lab/example/runs/example-perplexity-search-api/`) ends with a 52% chance of staying under its €1,333-per-MQL ceiling. The run calls that a pass, because its P50 (€1,195) is under the ceiling. A plan should reach its target with real confidence, or the run should say early that it can't and find a better path.

**Short answer.**
1. Professionals don't plan to a coin flip. Cost estimators commit budgets at P70–P80 and keep P90 for the worst case. Performance marketers set a target CPA from measured data, then change it in small steps. No single marketing standard exists, and practice varies (part 1).
2. Campaign Lab first computes the chance at **step 8 (the media planner, just before checkpoint 4)**. By then the channel, offer and copy are approved. The ceiling is set at Setup with no evidence, and at checkpoint 2 the strategist only compares midpoints (part 2).
3. Proposal: the strategist runs a quick reach check before checkpoint 2. A test plan aims for **≥ 70%**, and scale needs **≥ 80% on measured inputs**. Below 70%, checkpoint 2 shows three ways forward: a reachable target, a better mix, or a cheap way to cut the uncertainty first. Below 50%, the plan is not recommended (part 3).

---

## Part 1. Industry standard

### 1.1 What the P-levels mean

For a cost metric (lower is better), **P*x*** is the value that *x*% of simulated outcomes stay at or under. A target set at P80 therefore has an 80% chance of being met. Campaign Lab's `prob_under_ceiling` is the same idea read the other way round: it is the share of runs at or under the target.

Be careful with the convention. McKinsey cites a case where one business unit's "P10" and another's "P90" meant opposite things when they were combined ([McKinsey, Advanced FP&A practices](https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/advanced-fp-and-a-practices-for-a-volatile-macroeconomic-and-business-environment)). Campaign Lab should always say "chance of staying under", never a bare P-number.

### 1.2 Project cost estimating, the most formal practice

| Who | Level used | What for |
|---|---|---|
| Australian Government (Dept of Finance) | P50 at first approval, **P80 at second approval** | The step from P50 to P80 comes from "refinement, retirement and realisation" of identified risks. P80 is a cost not exceeded 80% of the time ([Defining P50 and P80](https://finance.gov.au/government/managing-commonwealth-resources/commonwealth-property-management-framework-rmg-500/defining-p50-and-p80)) |
| Australian infrastructure cost guidance | P50 and **P90** | P90 is the cost with "a 90 per cent likelihood" of not being exceeded. Some states require the P90 as the funding amount ([Guidance Note 3A, probabilistic](https://investment.infrastructure.gov.au/sites/default/files/documents/supplementary-guidance-note-3A-probabilistic-cost-estimation-v2.pdf), [3B, deterministic](https://investment.infrastructure.gov.au/sites/default/files/documents/guidance-note-3B-deterministic-contingency-v2.pdf)) |
| NASA (NPR 7120.5, JCL policy) | **70%** joint cost-and-schedule confidence for the baseline; projects funded at **at least 50%** | Budgeting below 70% has to be justified. NASA also admits that 70% "is generally not determinable" early, before the design is mature ([JCL FAQ](https://www.nasa.gov/pdf/394931main_JCL_FAQ_10_12_09.pdf), [SPD-19](https://explorers.larc.nasa.gov/APMIDEX2016/MO/pdf_files/5_SPD-19_PI-ledmissions_70JCL.pdf), [NID 7120.122](https://nodis3.gsfc.nasa.gov/OPD_Docs/NID_7120_122_.pdf)) |
| US GAO Cost Estimating Guide | Show the full S-curve and state the confidence level of the point estimate | Budget to a realistic point on the curve ([GAO-20-195G](https://www.gao.gov/pdf/product/705312)). I could not check the exact percentage the guide recommends, so none is claimed here |
| AACE International (RP 41R-08, 118R-21) | Monte Carlo "range estimating" | It warns that the method **underestimates** contingency, often by a lot, when scope is poorly defined. It also warns that risk analysis does not measure how accurate the estimate is ([118R-21 contents](https://web.aacei.org/docs/default-source/toc/toc_118r-21.pdf)) |
| UK Green Book, optimism bias (Flyvbjerg / reference-class forecasting) | An uplift chosen by the overrun risk you accept | For UK roads, accepting a 50% risk of overrun means a +15% uplift, and accepting only a 10% risk means +45%. The lower the risk you accept, the bigger the uplift ([Green Book supplementary guidance](https://www.gov.uk/government/publications/green-book-supplementary-guidance-optimism-bias), [Flyvbjerg, From Nobel Prize to project management](https://arxiv.org/pdf/1302.3642)) |

**Pattern:** P50 is the *expected* figure, and it is never the commitment. Commitments sit at **P70–P80**. **P90** is used for a funding ceiling or a worst case. Confidence is allowed to rise as the work matures: P50 early, P80 once the risks are worked down.

### 1.3 Budget forecasting (FP&A) in general

- FP&A uses probability-weighted scenarios and Monte Carlo ranges (P10/P50/P90) to set "high but realistic" stretch goals ([McKinsey](https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/advanced-fp-and-a-practices-for-a-volatile-macroeconomic-and-business-environment)).
- It keeps three numbers apart. A **target** is the ambition, a **budget** is the commitment, and a **forecast** is the expectation. A forecast should not be bent to match the budget ([Wolters Kluwer](https://www.wolterskluwer.com/en/expert-insights/enterprise-budgeting-planning-forecasting-ultimate-guide)).
- **Evidence is thin here.** I found no authoritative FP&A standard for which percentile a commitment should sit at. It is company policy. The common practice is to commit around P50–P70 and set stretch goals above that.

### 1.4 Performance marketing (CPL, cost per MQL, CTR, cost per visitor)

- **The platforms set targets from measured history, not from a chosen confidence level.** Google recommends a Target CPA equal to the last 30 days' average CPA, adjusted for conversion delay. It wants at least 30 conversions in that window before you judge a target ([About Target CPA bidding](https://support.google.com/google-ads/answer/6268632?hl=en)). Practitioners move the target in 10–20% steps ([Search Engine Land](https://searchengineland.com/target-cpa-bidding-451823)). One test set the target 20% below the current CPA: in a campaign with 90 conversions, CPA fell 30%, but in a campaign with 11 conversions it rose 64% ([Seer Interactive](https://www.seerinteractive.com/insights/target-cpa-work)). An aggressive target on little data backfires.
- **Volume is what makes a target reachable at all.** Meta's delivery settles at about 50 optimisation events per ad set per week. Below that, an ad set stays "learning limited" ([Social Media Examiner](https://www.socialmediaexaminer.com/how-to-exit-the-facebook-ads-learning-phase-quicker/), secondary source). Campaign Lab's playbook §6 already encodes this floor (30 conversions; 50 for LinkedIn and Meta).
- **Platform forecasts mostly show a point estimate.** Performance Planner shows one number, e.g. "1.5K conversions at $26.66 CPA" ([launch deck](https://services.google.com/fh/files/misc/performance_planner_product_deck_global_q1_2019_en.pdf)). Search Ads 360 shows a likely range ([SA360 help](https://support.google.com/sa360/answer/6058504)).
- **Mix models measure uncertainty but don't set a confidence policy.** Google Meridian reports credible intervals for ROI and plans budgets to a *target ROI or mROI*. Meta Robyn's allocator takes a target CPA or ROAS ([Meridian](https://developers.google.com/meridian/docs/basics/about-the-project), [Meridian Scenario Planner](https://developers.google.com/meridian/docs/scenario-planning/meridian-scenario-planner)). Neither says which percentile to plan to.
- **Experiments use a clear threshold.** A/B tools call a winner at a **95%** "chance to beat" by convention. Optimizely lets you lower it, but not below 70% ([Optimizely](https://support.optimizely.com/hc/en-us/articles/42734792850061), [VWO](https://vwo.com/blog/bayesian-a-b-testing/), [Statsig](https://statsig.com/bayesiancalculator)). That threshold is about *which variant is better*, not about *hitting a cost target*, so it does not carry over directly.
- **Test budgets vs scale budgets.** The consistent practice is this:
  - A **test** is bought to *learn* the inputs. It is judged on getting enough volume to read a result, with a capped loss.
  - **Scale** money is committed only once measured results hold under the target (Google: 30 conversions in 30 days; Campaign Lab's own §6: "Scale only when cost per MQL stays under the target").
  - Hubbard's *How to Measure Anything* frames the test as buying information: measure the input with the highest value of information first. It also notes that uncalibrated 90% ranges hold the true value only about half the time ([O'Reilly, ch. 5](https://www.oreilly.com/library/view/how-to-measure/9781118836446/c05.xhtml)).

**Where evidence is thin.** I found no published marketing standard that says "plan cost per MQL to P70" or "to P80". The percentile figures come from project costing (Australia, NASA, AACE) and FP&A. The marketing evidence covers *how* targets are set (from measured data, with enough volume, in small steps), not *which percentile*. The thresholds in part 3 borrow from costing and are a policy choice for the owner.

### 1.5 Two facts that matter for Campaign Lab

1. **Small tests cannot reach high confidence, because of count noise alone.** Suppose every rate were known exactly and the plan expects 15 MQLs while 14 are needed to stay under the ceiling. The chance is still only **64%** (Poisson). At 30 expected MQLs it is **73%**, and at 60 it is **80%** (each with P50 about 10% under the ceiling; my calculation). So a 70% bar on a test is only reachable near the playbook's 30-conversion floor, and an 80% bar only with about 60 MQLs. The confidence bar and the floor are the same rule seen twice.
2. **Wide input ranges make a P50-only target close to a coin flip.** When the inputs are proxies, the P10–P90 spread is about 10×, and a ceiling near P50 then gives roughly 50%. That is the Perplexity case (part 2.3). AACE's warning applies as well: with poorly defined inputs, Monte Carlo *understates* the spread.

---

## Part 2. Our current flow

### 2.1 Where the key metric and its target are set

| Step | What happens to the key metric or target | File and excerpt |
|---|---|---|
| **Setup, screen 4** | Key metrics are pre-filled from the campaign type, and only simulated metrics are offered | `reference/playbook.md` §2a: "Set at Setup (checkpoint 0), before any research. The strategist plans within them and does not change them." |
| **Setup, screen 5** | **The ceiling (target) is set here**, before any research. The suggested caps are fixed per type, not taken from data | `reference/questions.json`: "Max cost per {result}?" with options `{cap1}`, `{cap2}`, "Let research decide"; `skills/run/SKILL.md` lab map: `"Lead gen": {"result": "MQL", "caps": ["Under €300", "Under €500"]}` |
| | The Setup answer replaces the inputs file's target | `skills/run/SKILL.md`: "Budget questions 1 and 2 replace the inputs file's test budget (§3) and the target or ceiling … as the run's budget and ceiling (playbook §6)." |
| Playbook §1 | The bar is **P50** | "Always compare the expected cost per MQL with the target before recommending a budget. If the numbers don't work at the typical (P50) outcome, say so." |
| Playbook §6, Ceiling 2 | A pass is based on P50 | "A channel whose expected cost per MQL (P50) is above the top of the target range is not recommended." |
| **Step 4, market researcher** | Typical cost per MQL by channel, merged into inputs §7. Its only link to the target is a comparison | `agents/market-researcher.md` item 6; playbook §6 Ceiling 4: "Compare with the typical cost per MQL by channel … to see whether the target is realistic". No probability is given. |
| **Checkpoint 1** | Research summary. The ceiling is translated into a per-sign-up figure, with no chance attached | Perplexity `state.json` CP1: "€1,333 ceiling = about €40–107 per sign-up at a 3–8% purchase rate (proxy)" |
| **Step 6, strategist** | Success criteria and stop rules come from the target. There is no simulation | `agents/strategist.md` item 9: "the key metrics from Setup, with target ranges. The metric that decides: **cost per MQL** against the target"; item 10 stop rules |
| Step 6a, challenger | Bolder options with "cost per result from the research". No chance is given | `reference/rules.md` V45 |
| **Checkpoint 2** | The plan is approved on point midpoints | Perplexity `06-strategy.md`: "about €837–€1,524 per MQL: under the €1,333 ceiling at two of three midpoints … The media planner and simulator replace this." The CP2 summary says: "14–36 MQLs at €500–1,333 (low confidence, not simulated)" |
| **Step 8, media planner** | **The first probability.** It runs `cl-simulate` on its options (V37) | `agents/media-planner.md` item 5: "Record each option's `simulated` (`{"p10", "p50", "p90", "prob_under_ceiling", …}`). Pass or fail comes from these, never from your point estimate alone." |
| **Checkpoint 4** | Shows P10–P90 and the chance per option. **It fails only when P50 fails** | `skills/run/SKILL.md`: "pass or fail is said from the simulated chance … If no option passes the ceiling at P50, say so plainly before the question." |
| Simulator (after CP4) | Final chance and `passes_ceiling_p50` | `agents/simulator.md` item 4: "compare P50 cost per MQL with the target … If P50 fails, say so." The script: `scripts/simulate.py` `ceiling_check` → `passes_p50`, `prob_under_ceiling` |
| Dashboard | Shows the chance in the key metrics and Confidence field | `reference/rules.md` D2, D9 |

**A run first knows its chance of hitting the target at step 8, the media planner's `cl-simulate` run just before checkpoint 4.** By then the audience, channel mix, offer and copy are approved (checkpoints 1–3). The only levers left are the budget split and the stop rules. Nowhere does any rule set a minimum chance: the only test is `passes_p50`.

### 2.2 Where the 52% comes from (Perplexity example)

- **Setup:** lead gen, €20,000 test, ceiling **€1,333 per MQL** typed by the user (`state.json` → `setup.budget.max_cost`). It equals €20,000 ÷ 15 MQLs (`06-strategy.md`: "14 = €18,000 ÷ €1,333"). So the target is a budget divided by a hoped-for count, not something derived from research.
- **Inputs to the simulation** (`raw/08-sim-input.json`). All four drivers are wide ranges, and most are proxies:

  | Driver | Range | Ratio (high ÷ low) | Source |
  |---|---|---|---|
  | TLDR AI price per send | €2,000–6,500 | 3.3× | "unpublished" |
  | CTR | 0.4–1.5% | 3.75× | |
  | Click-to-sign-up | 0.5–3% | 6× | assumption |
  | Lead-to-MQL | 3–8% | 2.7× | "OpenView free-to-paid proxy" |

- **Checkpoint 2:** midpoint arithmetic gives €837–€1,524, labelled "low confidence, not simulated". The owner approved bolder option 1, with no chance shown.
- **Step 8, media planner:** 2,000 runs, with stop rules. The recommended option comes out at €427 / €1,281 / €3,881 and **51%** under €1,333. The approved mix comes out at €1,408 and 48% (`08-media-plan.json`). The planner itself wrote: "It is a coin flip, not a pass." Checkpoint 4 showed this, and the owner approved.
- **Simulator after CP4:** `08-simulation.json` gives €400 / €1,195 / €3,979, `prob_under_ceiling` **0.5245**, `passes_ceiling_p50: true`. Its summary says: "P50 passes, but it is close to a coin flip."
- **Why the chance is so low:** P10–P90 spans about 10×, a log-normal σ of about 0.9. With P50 at €1,195 and the ceiling at €1,333, the ceiling sits almost on the median, which can only give about 50%.

  For this plan, read off that fitted curve (my approximation, not script output):

  | Chance of staying under | Cost per MQL at that level |
  |---|---|
  | 70% | ~€1,900 |
  | 80% | ~€2,550 |

  The other way round: to keep the €1,333 target at 70%, the plan's P50 would have to be about **€830**, and at 80% about **€625**, i.e. about half the cost per MQL. At P50 only 15 MQLs are expected, so count noise alone (part 1.5) would hold the chance below about 64% even if every input were known.
- **A small inconsistency:** the script's `ceiling_check.p50` is €1,250, while its comparison table says €1,195 (`08-simulation.json` decision 08s-D2). The 52.45% comes from `ceiling_check`.

**Diagnosis.** The plan reached 52% for three reasons. Nothing between Setup and step 8 tests the target against the evidence. The only pass rule is P50. And the test is too small (15 MQLs) to reach a confident result. The run *did* say "coin flip", but only at checkpoint 4, when the levers that could change it (channel, offer, target) were already decided.

---

## Part 3. Proposal

Keep it small. Most of the machinery already exists: `cl-simulate` returns `prob_under_ceiling`, V37 already simulates before checkpoint 4, and the challenger already proposes alternatives. The change moves the first simulation forward, adds a threshold, and adds a fixed set of answers for when the target is out of reach.

### 3.1 Who checks, and when

| Step | New check | Cost |
|---|---|---|
| **Step 6, strategist** (new: the **reach check**) | Run `cl-simulate --runs 1000` on the plan's channel mix, using the assumption ranges the strategist already writes (the same `data.assumptions` format the media planner uses). Record `reach`: the chance under the ceiling, P50, the cost per result at the 70% and 80% levels, and the top driver | One extra script call. The ranges already exist in `06-strategy` |
| **Step 6a, challenger** | When `reach.chance` is below the test bar, each bolder option must carry its own simulated chance. It still runs at most 10 turns, so the strategist's script runs the options | Small |
| Checkpoint 1 (optional, words only) | If inputs §7 shows *no* channel whose typical cost per MQL range reaches under the ceiling, CP1 says: "the €X target is below every researched channel's range". No simulation | One line |
| Step 8, media planner | Unchanged (V37). Its pick must meet the bar or be labelled | None |
| Simulator | Adds the cost per result at the 70% and 80% levels to its ceiling check | A script field |

The strategist owns the plan, so it owns the check. The planner and simulator keep re-checking with finer budgets. This moves the run's first knowledge of its chance from step 8 to **step 6, before checkpoint 2**, while channel, offer and target can still change.

### 3.2 Thresholds

| Budget | Bar (chance of staying under the ceiling) | Why |
|---|---|---|
| **Test** (first run, proxy inputs) | **≥ 70%: on target.** 50–69%: **at risk**, allowed only as a labelled *learning test* that the owner picks at CP2. **< 50%: not recommended** | NASA's 70% baseline, the P70–P80 commitment norm, and P50 only for early phases (part 1.2). Count noise makes 70% about the most a 30-MQL test can reach (part 1.5) |
| **Scale** (after a test, on measured inputs) | **≥ 80%**, computed from the test's *measured* rates, not proxies | Australia's P80 at second approval, once risks are retired. Google's "30 conversions in 30 days" before judging a target |
| Awareness and traffic | Same bars, on cost per new visitor or click (`prob_under_ceiling` exists since B9) | One rule for every type |

The P50 pass rule in playbook §1 and §6 stays as the *minimum*. The new bar sits above it.

### 3.3 What the run does when the target is out of reach (chance < 70%)

The strategist (with the challenger) puts **up to three ways forward** on the table, each with its simulated chance:

1. **A reachable target.** The cost per result at the 70% level, e.g. "€1,900 per MQL has a 70% chance; €1,333 has 52%." The owner can accept the higher target, which is then written into inputs §2 as an assumption.
2. **A better path.** A different channel mix, offer or budget that reaches ≥ 70% at the original target (the challenger's bolder option). More budget only helps if it raises the MQL count; it never fixes a high P50.
3. **Cut the uncertainty first.** Name the top driver (from the sensitivity ranking) and the cheapest way to pin it down before spending, e.g. "TLDR AI's price is unpublished: a rate-card quote narrows the range; with the quote at €3,000 the chance becomes N%". Or run a smaller learning test labelled "at risk", whose stated goal is to measure that driver.

If no way reaches 50%, the run says so plainly at CP2: "No researched plan reaches the €X target. The closest is …". The run continues only if the owner picks one of the ways forward.

### 3.4 What the check outputs

In `06-strategy.json` → `data.reach` (and the same shape on each challenger option):

```json
"reach": {
  "metric": "cost_per_mql", "target": 1333, "bar": 0.70, "budget_kind": "test",
  "chance": 0.52, "status": "at_risk",
  "p50": 1195, "at_70": 1900, "at_80": 2550,
  "mql_p50": 15, "count_noise_cap": 0.64,
  "top_driver": {"name": "TLDR AI price per send", "source": "assumption (unpublished)"},
  "ways": [
    {"kind": "target", "value": 1900, "chance": 0.70},
    {"kind": "plan", "option": "bolder-1", "chance": 0.0},
    {"kind": "measure", "driver": "TLDR AI price", "how": "rate-card quote", "chance_if_known": 0.0}
  ],
  "runs": 1000, "source": "raw/06-reach-sim.json"
}
```

`status` takes one of four values: `on_target` (≥ bar), `at_risk` (50% to bar), `out_of_reach` (< 50%), or `not_simulated` (the metric is marked `*`).

### 3.5 What the owner sees

**At checkpoint 2,** one line first, before the plan:

> **Target check:** €1,333 per MQL has a **52% chance** (at risk; a test aims for 70%). €1,900 would be 70%. Biggest unknown: TLDR AI's price.
> Ways forward: (1) target €1,900, (2) bolder 1 at N%, (3) get the TLDR AI quote first.

The CP2 question gains the ways forward as options next to Approve, Bolder 1 and Bolder 2.

**At checkpoint 4,** each option row shows its chance with a word label instead of a bare number:

| Chance | Label |
|---|---|
| ≥ 80% | likely |
| 70–79% | on target |
| 50–69% | at risk: coin flip |
| < 50% | unlikely |

This is later dashboard work (the Confidence field, D2). It is not part of this change, and the dashboard is not touched now.

### 3.6 Files a later change would touch

| File | Change |
|---|---|
| `plugins/campaign-lab/reference/playbook.md` | §1 and §6 Ceiling: add the reach bar (test 70%, scale 80% on measured inputs) above the P50 minimum, and the three ways forward |
| `plugins/campaign-lab/reference/rules.md` | New V-rules below; flow text at steps 6, 6a and checkpoint 2 |
| `plugins/campaign-lab/agents/strategist.md` | Reach check step and the `data.reach` schema |
| `plugins/campaign-lab/agents/challenger.md` | A chance on each bolder option when the plan is at risk |
| `plugins/campaign-lab/agents/media-planner.md` | Label a pick that is under the bar; the scale gate at 80% on measured inputs |
| `plugins/campaign-lab/agents/simulator.md` | Report `at_70` and `at_80` |
| `plugins/campaign-lab/scripts/simulate.py` | `ceiling_check` adds the cost per result at the 70% and 80% levels; optionally `count_noise_cap` |
| `plugins/campaign-lab/skills/campaign-simulation/SKILL.md` | Document the new output fields |
| `plugins/campaign-lab/skills/run/SKILL.md` | CP2 target-check line and options; CP4 labels; lab map |
| `plugins/campaign-lab/reference/questions.json` | CP2 options for the ways forward |
| `plugins/campaign-lab/scripts/check_step.py` | Fail a growth or awareness `06-strategy` without `data.reach` (runs from the new version on) |
| `tests/` | `test_simulate.py` (new fields), `test_check_step` (reach required), a CP2 wording test |
| Dashboard builder and Confidence field | Later, separately: another session owns the dashboard now |

### 3.7 Rules the change would need (draft wording, IDs to be assigned)

- **Vxx. The target is checked before checkpoint 2.** The strategist runs `cl-simulate` (1,000 runs) on its plan and records `data.reach`: the chance under the ceiling, P50, the cost per result at 70% and 80%, and the top driver. `cl-check-step` fails a strategy without it. *Why:* the Perplexity run first learned its 52% at step 8, after channel, offer and copy were approved.
- **Vxx. A test aims for a 70% chance, scale for 80% on measured inputs.** P50 under the ceiling stays the minimum. 50–69% is "at risk" and runs only as a learning test the owner picks at CP2. Under 50% is not recommended. A scale step is released only when the test's measured rates give ≥ 80%. *Why:* commitments in cost estimating sit at P70–P80, never at P50 (NASA 70% JCL, Australian P80).
- **Vxx. An at-risk plan shows its ways forward.** Up to three, each with its chance: the target at 70%, a plan that reaches 70%, and the measurement that cuts the top driver. *Why:* a coin-flip plan was approved because no alternative was shown.
- **Vxx. Chances are shown with a word label** (likely, on target, at risk, unlikely), never as a bare percentage or a P-number. *Why:* "P50 passes" read as a pass at 52%.
- **Vxx. Tests too small to reach the bar say so.** When count noise alone caps the chance under the bar (expected MQLs too few), the reach check says how many MQLs, and what budget, the bar needs. *Why:* 15 expected MQLs cap the chance at about 64% even with every rate known.

### 3.8 Open questions for the owner

1. Is 70% right for tests, or would you accept 60% for a labelled learning test? 80% for scale follows the costing norm.
2. Should Setup still suggest fixed caps (€300 / €500 for lead gen), or default to "Let research decide" with the reach check proposing a target at 70%?
3. Is the CP1 one-liner (target below every researched channel) worth adding, or is checkpoint 2 early enough?

---

### Sources

Project costing and budgeting:
- [Australian Dept of Finance, Defining P50 and P80](https://finance.gov.au/government/managing-commonwealth-resources/commonwealth-property-management-framework-rmg-500/defining-p50-and-p80)
- [Australian cost estimation guidance, note 3A](https://investment.infrastructure.gov.au/sites/default/files/documents/supplementary-guidance-note-3A-probabilistic-cost-estimation-v2.pdf)
- [Australian cost estimation guidance, note 3B](https://investment.infrastructure.gov.au/sites/default/files/documents/guidance-note-3B-deterministic-contingency-v2.pdf)
- [NASA JCL FAQ](https://www.nasa.gov/pdf/394931main_JCL_FAQ_10_12_09.pdf)
- [NASA SPD-19](https://explorers.larc.nasa.gov/APMIDEX2016/MO/pdf_files/5_SPD-19_PI-ledmissions_70JCL.pdf)
- [NASA NID 7120.122](https://nodis3.gsfc.nasa.gov/OPD_Docs/NID_7120_122_.pdf)
- [GAO-20-195G](https://www.gao.gov/pdf/product/705312)
- [AACE 118R-21 (contents)](https://web.aacei.org/docs/default-source/toc/toc_118r-21.pdf)
- [UK Green Book, optimism bias](https://www.gov.uk/government/publications/green-book-supplementary-guidance-optimism-bias)
- [Flyvbjerg 2006](https://arxiv.org/pdf/1302.3642)
- [McKinsey, FP&A](https://www.mckinsey.com/capabilities/strategy-and-corporate-finance/our-insights/advanced-fp-and-a-practices-for-a-volatile-macroeconomic-and-business-environment)
- [Wolters Kluwer, budgeting guide](https://www.wolterskluwer.com/en/expert-insights/enterprise-budgeting-planning-forecasting-ultimate-guide)

Marketing platforms and models:
- [Google, Target CPA](https://support.google.com/google-ads/answer/6268632?hl=en)
- [Search Engine Land, Target CPA](https://searchengineland.com/target-cpa-bidding-451823)
- [Seer Interactive](https://www.seerinteractive.com/insights/target-cpa-work)
- [Performance Planner deck](https://services.google.com/fh/files/misc/performance_planner_product_deck_global_q1_2019_en.pdf)
- [SA360 help](https://support.google.com/sa360/answer/6058504)
- [Meridian](https://developers.google.com/meridian/docs/basics/about-the-project)
- [Meridian Scenario Planner](https://developers.google.com/meridian/docs/scenario-planning/meridian-scenario-planner)
- [Social Media Examiner, Meta learning phase](https://www.socialmediaexaminer.com/how-to-exit-the-facebook-ads-learning-phase-quicker/)

Experimentation and measurement:
- [Optimizely, Bayesian tests](https://support.optimizely.com/hc/en-us/articles/42734792850061)
- [VWO, Bayesian](https://vwo.com/blog/bayesian-a-b-testing/)
- [Statsig calculator](https://statsig.com/bayesiancalculator)
- [Hubbard, How to Measure Anything, ch. 5](https://www.oreilly.com/library/view/how-to-measure/9781118836446/c05.xhtml)

Sources checked through search excerpts, not read in full:
- GAO, AACE and the Australian notes. Their exact recommended percentages should be confirmed in the full documents before anyone quotes them in rules.md.
- The Meta 50-event threshold, which comes from a secondary source.
