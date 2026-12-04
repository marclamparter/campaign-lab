# Balancing a plan to reach 70%: design

Status: **approved by the owner as a design on 2026-12-04, with two conditions (below). Not built.** The build waits for a review of the whole run (see `docs/handover.md`). Follows `key-metric-targets.md` (the approved 70% bar). All numbers are from `scripts/simulate.py` on each shipped example's own simulation input (`raw/08-sim-input.json`), with budget, channel shares, duration and target varied in a research probe. No code, rule or run changed.

**The owner's conditions (2026-12-04):**

1. **Channel shares are capped by real search or inventory volume inside the balance itself**, not checked later at step 8. See method 2 and the KUKA numbers, which changed under the cap.
2. **Every balancing rule cites its source (research or benchmark).** See "Sources for every rule". A rule with no outside source says so ("design choice" or "owner's decision").

## The problem

Budget, target (cost per result), volume, duration and channel mix all trade off. Today a run fixes some of them early, never tests the target against them, and learns the chance at step 8. The 70% check from `key-metric-targets.md` would then mostly print "won't be hit" at the end. The run should instead **balance the levers before checkpoint 2** so the plan it shows reaches 70%, and ask the owner only when the owner's own fixed values make that impossible.

**Root cause, checked.** Two of the three examples ended at about a coin flip on targets the run set itself:

| Example | Target | Who set it | Chance as shipped |
|---|---|---|---|
| Claude Design | €450 per MQL | the run (strategist: "just below the non-brand low end") | 65% |
| KUKA | €12 per new visitor | the run (strategist 06-D6; visitors then = €30,000 ÷ €12) | 52% |
| Perplexity | €1,333 per MQL | the owner at Setup ("EU 1333", which equals €20,000 ÷ 15) | 52% |

So Perplexity's €1,333 was the owner's Setup answer, not derived by the run. The root cause still holds in general: the other two targets were derived without a reachability test.

## What the script shows (all three examples)

1. **More budget lowers the chance.** Every channel gets dearer per result as spend rises (the saturation input per channel). Doubling the budget took Claude Design from 65% to 53%, KUKA from 52% to 34%. Budget buys volume, not a lower cost per result.
2. **Channel mix is the strongest lever, up to the channel's real volume.** KUKA spent 13% on Google Search. Its own media plan puts Google's spend capacity at €2,000–8,000 for 56 days, typically €4,500. Uncapped, Google at 35% (€10,500) over 84 days reached 72% at €12, but that is more than Google search volume can absorb. **Capped at the typical capacity, scaled by duration:**

   | Days | Google (cap) | Chance at €12 | 70% level | New visitors (P50) |
   |---|---|---|---|---|
   | 56 | €4,500 | 56% | €13.59 | 2,640 |
   | 70 | €5,625 | 63% | €12.79 | 2,825 |
   | 84 | €6,750 | 69% | €12.12 | 2,999 |

   As shipped: 52%, 2,544 new visitors. So the cap keeps KUKA just under 70% at €12; the run sets the target from the plan instead (method 3).
3. **A longer run helps only by spreading spend** (less saturation per day). On its own, 84 days changed nothing for KUKA (51%). It works together with the mix.
4. **Wide unknown inputs can make 70% unreachable by any plan.** Perplexity's best plan within its budget is 55% (before any cap; a cap can only lower it). What decides it is TLDR AI's unpublished price per send:

   | TLDR AI quote per send | €2,000 | €2,500 | €3,000 | €4,000 | €6,500 |
   |---|---|---|---|---|---|
   | Chance at €1,333 | 76% | 69% | 61% | 47% | 28% |

   **A quote of about €2,400 or less makes the plan reach 70% at €1,333.** That is the cheap test, with a number on it.

## The method

### 1. Locks: what the owner fixes, what the run adjusts

| Lever | How it's locked | If not locked, the run may |
|---|---|---|
| **Budget** (total) | Setup screen 5, a number | spend less than the cap, never more |
| **Target** (max cost per result) | Setup screen 5, a number | set it, but only at a level the chosen plan reaches with 70% (method 3) |
| **Duration** | Setup screen 3, a number (launch date stays fixed) | lengthen or shorten within the research's limits (holidays, season) |
| **Channels** | `connections.md` exclude list; **new:** an optional "must use" answer on the budget screen | change the shares among the channels research kept, and add or drop one |
| **Channel volume** | never the owner's: set by research | nothing: each channel's spend stays at or under its researched capacity |
| Volume (minimum results) | not asked; the playbook's 30-result floor stays a note | — |

"Let research decide" at Setup means unlocked. A number means locked.

### 2. Where, who, and how it searches

- **Step 6, the strategist**, before checkpoint 2. The strategist already writes the plan's channels, shares and assumption ranges. It hands them to **one new script mode, `cl-simulate --balance`**, so the search is the script's, not an agent's guess.
- **Capacity per channel, in the input (condition 1).** Each channel in the balance input carries a `capacity`: the most it can spend over the base duration, with its source. It comes from research: search volume × CTR × CPC for search (keyword planner or the media plan's `spend_capacity`), audience size × frequency cap × CPM for social, sends × price per send for newsletters and other fixed inventory. The balance scales it by duration and never gives a channel more. A channel with no researched capacity can't rise above the strategist's share; the run says so, as an assumption to source.
- **The search.** On every unlocked lever, a small grid: channel shares in 5-point steps (channels research kept, each under its capacity), duration ×0.75 to ×1.5 within the research limits, budget from the cap down to 50%. Each plan is simulated at the run size (2,000 quick, 5,000 full). The probe for this doc ran up to 100 plans per example; all three examples together took a few minutes.
- **The pick.** Among plans with at least 70% at the target, the one with **the most results at P50**; on a tie, the one closest to the strategist's plan. If the target is unlocked and no plan reaches 70% at the research target, the plan with the most results is picked and its target set by method 3.
- **The challenger's bolder options** are balanced the same way, so each one comes with a plan that works.
- **Step 8, the media planner**, reruns the balance with its refined inputs (published prices, forecasts, firmer capacities). A plan that still reaches 70% goes on. One that no longer does is rebalanced within the same locks. Only if the locks no longer allow 70% does checkpoint 4 ask, in the same form as method 4.

### 3. A target the run sets must reach 70% first

When the target is unlocked, the run's target is **the 70% level of the chosen plan**, from the script, rounded up: to the next €1 under €100, the next €10 under €1,000, the next €50 above. The chance then stays at or above 70%. A research figure (benchmarks, "just under the non-brand low end") can inform the plan, never the target by itself. Example: Claude Design's run would set **€490 per MQL (70%)**, not €450 (65%).

### 4. When the owner's locks make 70% impossible

The script holds every lock but one, and reports for each lock the smallest change that reaches 70%:

- **Target:** the 70% level of the best plan within the other locks.
- **Budget:** the budget that reaches 70%, or "no budget does" (more budget usually lowers the chance).
- **Duration:** the shortest duration that reaches 70%, or "no duration does".
- **Channels:** the channel the lock keeps out, if adding it reaches 70%.
- **The biggest unknown:** the value it must come in at for the plan to reach 70% (Perplexity: a TLDR AI quote of about €2,400 per send or less), and how to find it out cheaply.

Checkpoint 2 then asks which one to loosen. It shows only options that reach 70%, plus "Keep my target as it is". Keeping it is the owner's choice and is recorded.

### 5. What the owner sees

- **Checkpoint 2:** the plan, then one line, "**Reaches the target:** 77% chance under €13 per new visitor, about 3,000 new visitors", with what the run changed and why (one line each, with its source). No warning when the plan works. See the mockup.
- **When locks block it:** one short block before the question: what can't be reached, the best the locks allow, and the smallest change to each lock.
- **Final dashboard:** the card's Confidence reads "**77% chance** to stay under €13 per new visitor", the plan's own number. It never needs a "won't be hit" label, because the plan was balanced to reach it. The one exception is a target the owner kept at checkpoint 2: then one line on the card says "Your target, €1,333: 52% chance (kept at checkpoint 2); 70% at €1,992". It appears once, on the card, not on every chart.

## Sources for every rule (condition 2)

Each rule, once built into an agent or skill file, carries its source in the same way.

| Rule | Source |
|---|---|
| At least a 70% chance at the target | Owner's decision, 2026-12-03, from the research in `key-metric-targets.md` (P50/P80 practice: Australian Dept of Finance, GAO-20-195G, AACE 118R-21, NASA JCL) |
| A target the run sets comes from the plan's simulated level, never a benchmark alone | Google Target CPA is set from the last 30 days' measured CPA ([Google](https://support.google.com/google-ads/answer/6268632?hl=en)); a target below the actual CPA raised CPA 64% in a test ([Seer Interactive](https://www.seerinteractive.com/insights/target-cpa-work)); a forecast is never bent to match a target ([Wolters Kluwer](https://www.wolterskluwer.com/en/expert-insights/enterprise-budgeting-planning-forecasting-ultimate-guide)). All cited in `key-metric-targets.md` |
| More spend per channel raises cost per result | The `saturation` input per channel in each run, sourced from the run's media plan (KUKA: LinkedIn "pool saturates near €35,000 per month"); the model is `simulate.py`'s diminishing returns. A general benchmark for the curve's shape is still to be sourced at build; until then the run cites its own research |
| No channel above its real search or inventory volume | The run's research per channel (KUKA 08-media-plan: Google `spend_capacity_56d` €2,000–8,000, typical €4,500). A channel without it is capped at the strategist's share |
| Duration limits | The run's research (holidays, season, launch date from Setup) |
| The biggest unknown gets a cheap test first | Value of information: measure the input with the most uncertainty first ([Hubbard, ch. 5](https://www.oreilly.com/library/view/how-to-measure/9781118836446/c05.xhtml), cited in `key-metric-targets.md`) |
| 30 results as the floor for reading a cost per result | Playbook §6; Google: judge on at least 30 conversions ([Google](https://support.google.com/google-ads/answer/6268632?hl=en)) |
| Pick: most results among plans at 70% or more | Owner's decision, 2026-12-04 (question 1 below) |
| Rounding of a derived target | Owner's decision, 2026-12-04 (question 5 below) |
| Grid steps (5-point shares, duration ×0.75–1.5, budget to 50%) | Design choice, to keep a balance within minutes; not a research finding |

## The three examples under the method

| | Claude Design | KUKA | Perplexity |
|---|---|---|---|
| Locks | none (budget, target, duration all "research") | budget €30,000 | budget €20,000, target €1,333 |
| As shipped | €450, 65%, 65 MQLs | €12, 52%, 2,544 new visitors | €1,333, 52%, about 15 MQLs |
| What the run changes | sets the target from the plan; shares unchanged, so no cap binds (own-brand search volume is MISSING in its research and would be asked for) | Google 13% → 22.5% (€6,750, its capacity for 84 days); 56 → 84 days; target from the plan: €13 | nothing reaches 70% inside the locks (best: 55%) |
| Plan at checkpoint 2 | **€490 per MQL, 70%**, €22,500, 70 days, 65 MQLs | **€13 per new visitor, 77%**, €30,000, 84 days, about 3,000 new visitors | asks which lock to loosen: target to **€1,992** (70%) with the same budget; or keep €1,333 and get TLDR AI's rate card first: **a quote of about €2,400 a send or less** reaches 70%. Budget and duration can't fix it |
| Final card | "70% chance to stay under €490 per MQL" | "77% chance to stay under €13 per new visitor" | after the owner's pick: "70% chance under €1,992", or, if €1,333 was kept, the single line above |

If KUKA's duration had been locked at 56 days, the run would put Google at its €4,500 capacity and set the target to **€14 (73%)**, with 2,640 new visitors.

## Decisions on the open questions (owner, 2026-12-04: yes to all suggested answers)

1. **Objective when several plans reach 70%:** most results at P50. The target is the bar, and volume is what the owner buys.
2. **Volume as a lock:** not now. The 30-result floor stays a note (Perplexity's 15 MQLs is below it, and its checkpoint 2 says so).
3. **Channel lock at Setup:** yes, one optional "must use" answer on the budget screen.
4. **Search limits:** each channel stays under the reach or search volume research found. Tightened by condition 1: inside the balance, not at step 8.
5. **Rounding a derived target:** up to the next €1 under €100, the next €10 under €1,000, the next €50 above. The chance stays at or above 70%.

## Method notes

Probe: `scripts/simulate.py` imported unchanged, with `ceiling_check` wrapped to also return the simulated values, read for the chance at any target and the 70th percentile. A mixed run is read from its paid part, as the dashboard does. Grid: budget ×0.5–1.0, the first part's share 10–90% with the rest split equally, duration ×1 and ×1.5. The KUKA plans were then re-simulated with Google's budget set directly, capped at its typical capacity (€4,500 per 56 days, scaled by days), and LinkedIn's two parts kept in the run's own ratio (19:7). Run sizes: 5,000 for Claude Design and KUKA (full runs), 2,000 for Perplexity (quick); seed 42. The probe scripts are not in the repository; the build replaces them with `cl-simulate --balance`.
