---
name: campaign-simulation
description: How Campaign Lab agents build the input for cl-simulate, run it and read its output - P10/P50/P90 per option, cost per MQL as the main growth metric, the 70% ceiling check, the plan balance, sensitivity, trigger points, and the day-by-day mode with A/B calls, fatigue and stop rules. Preloaded by the strategist; read by the media planner and by cl-simfiles' reader.
metadata:
  version: 1.3
  written: 2026-11-21
  script: cl-simulate v1.3
---

# Campaign simulation

`cl-simulate` does all the maths. You prepare its input, run it, and explain the result. Never compute outcomes yourself and never edit the numbers it returns.

## 1. Build the input file

`cl-plan <run>` drafts `<run>/raw/08-sim-input.json` from the strategy's balance (lean, the pick, stretch); the media planner edits it into the final input (every option it shows at checkpoint 3, V128). A budget move at checkpoint 3 is `cl-simulate <input> --out <output> --rebalance '{"option": "<id>", "fixed": {"<part>": <amount>}, "caps": {...}, "locks": [...], "rest": "cost_per_result|share"}'`: the input is rewritten with the new split and simulated again, no agent pass. After checkpoint 3 `cl-simfiles <run> --chosen <id>` runs it, with and without stop rules and day by day, and writes `08-simulation` and `09-monitor` by code (V88). From plugin 1.2.0-dev.4 it writes only their `.json` and `.evidence.json` (the page renders the report; full rows in `raw/08-simulation-detail.json` and `raw/09-monitor-detail.json`), leads a mixed option with its paid part (`combined` and `organic` are labelled forecasts, V99), and shows options that differ by less than their channel set, 20% of budget or 25% of days once, with a line in `data.flags` (V100).

**No invented defaults (V142).** A forecast input no finding, page or the inputs file gives is written `"source": "unknown: <what is missing>"`, with a range at least 3 times wide (high ≥ 3 × low), and the paid part that carries it gets `"probe": true`: it runs as a small test, not a forecast. Never type a typical or default value as if it were known. `cl-check-step` stops a file that does.

```json
{
  "goal": "growth",
  "currency": "EUR",
  "ceiling": {"cost_per_mql": 500, "cpl": 200},
  "assumptions": {
    "lead_to_mql": {"low": 0.30, "high": 0.50, "source": "S4 08-media-plan.json", "type": "assumption"}
  },
  "options": [
    {
      "id": "test", "label": "LinkedIn test budget", "channel": "linkedin",
      "buying": "cpc", "budget": 6000, "days": 30, "audience_size": 40000,
      "assumptions": {
        "cpc": {"low": 7, "high": 14, "source": "S2 benchmarks/channels.md", "us_based": true, "market_factor": 1.1},
        "ctr": {"low": 0.004, "high": 0.008, "source": "..."},
        "click_to_lead": {"low": 0.05, "high": 0.12, "source": "..."}
      },
      "saturation": {"daily_spend": 150, "elasticity": 0.6, "source": "..."},
      "fatigue": {"basis": "days", "half_life": 21, "floor": 0.5, "source": "..."},
      "ab": {"variable": "hook", "metric": "ctr", "split": 0.5, "mde": 0.2, "confidence": 0.95,
             "lift_b": {"low": 0.9, "high": 1.3, "source": "assumption"}},
      "stop_rules": [
        {"id": "cpl-cap", "metric": "cpl", "op": ">", "threshold": 400, "after_day": 10, "for_days": 5, "action": "pause"},
        {"id": "mql-cap", "metric": "cost_per_mql", "op": ">", "threshold": 1000, "after_day": 14, "for_days": 5, "action": "pause"}
      ]
    }
  ]
}
```

**Buying.** `"buying"` is `"cpc"` (needs `cpc`), `"cpm"` (needs `cpm`) or `"flat"` for sponsored articles and newsletter placements (needs `price_per_placement` and `impressions_per_placement`, each a sourced range; the budget buys whole placements, so impressions = budget ÷ price × impressions per placement). Reddit and X ads are ordinary `cpc` or `cpm` options.

**Break-even view (always).** Add a top-level `deal_breakeven` block from section 9 of `companies/<company>/inputs.md`:

```json
"deal_breakeven": {"deal_value": {"value": 0, "type": "assumption|confirmed", "source": "companies/<company>/inputs.md §9"},
                   "gross_margin": {"low": 0, "high": 0, "type": "assumption|confirmed", "source": "companies/<company>/inputs.md §9"}}
```

Each is `{"value"}` or `{"low", "high"}` (margin as a share, 40% = 0.40), or the string `"MISSING"` when the inputs file says MISSING. **Never fill in a guessed deal value or margin**; a missing value is fine: the script then reports the formula and `MISSING`. Leaving the block out counts as both MISSING. It does not turn on the pipeline view.

**Optional pipeline view.** Only when `companies/<company>/inputs.md` records confirmed deal values, add all four of `mql_to_sql`, `sql_to_opp`, `win_rate` and `deal_value` (with `"type": "confirmed"` and its source) to `assumptions`. Give all four or none: a partial set is an input error. Without them the script stops at the MQL.

**Rules for the input**

- `goal`: `growth` or `awareness` (from `06-strategy.json`). 1–3 options: every option the media planner shows at checkpoint 3 (`raw/08-sim-input.json`, V88).
- Every assumption is a range `{low, high}`, read as **P10 and P90**, with a `source` (an `S#` from the media plan or strategy, or `assumption`). Missing sources are reported as warnings. A single `{"value": x}` is allowed only for something known (mark `"type": "observed"`), e.g. a hand-check.
- Keys: `cpc` or `cpm` (match `buying`), `ctr`, `click_to_lead`, `lead_to_mql`, for awareness `new_visitor_share`, and for the optional pipeline view `mql_to_sql`, `sql_to_opp`, `win_rate`, `deal_value`. Rates are 0–1 (4% = 0.04). Shared values go in the top-level `assumptions`; an option's own `assumptions` override them.
- Growth needs `ctr`, the cost key, `click_to_lead` and `lead_to_mql`. Awareness needs `ctr`, the cost key and `audience_size` (people in the target audience, for reach and frequency).
- **US benchmarks:** set `"us_based": true`. If research gives an adjustment for the company's market (inputs file §5), add `"market_factor"` (multiplies low and high; the older name `dach_factor` is still read). A US value without a factor is flagged in the output.
- **Diminishing returns:** `saturation.daily_spend` = daily spend where returns start to fall; `elasticity` 0–1 (lower = steeper fall). Leave it out only if the media plan shows no limit; the output then warns.
- **Fatigue:** CTR × `floor + (1 − floor) × 0.5^(x / half_life)`. `basis: "days"` (x = days live) or `"frequency"` (x = average frequency above 1; needs `audience_size`). Search fatigues slowly (long half-life, high floor); paid social faster. Optional `warn_at` (0.85) and `refresh_at` (0.7) set the bands reported.
- **A/B:** one variable (playbook §5). `metric` is the pre-defined winning metric: `ctr` (hook, format) or `click_to_lead` (CTA, form). `lift_b` is B's multiplier on that metric; `mde` the smallest relative lift worth detecting.
- **Stop rules:** from `06-strategy.json`. `metric` one of `spend, impressions, clicks, leads, mql, ctr, cpc, cpl, cost_per_mql, frequency` (cumulative values), `op` `>` or `<`, `after_day`, `for_days` (consecutive days), `action` `pause` (spend stops from the next day) or `flag` (counted only).
- **Ceiling:** `cost_per_mql` = the high end of the target cost per MQL from `08-media-plan.json` / `companies/<company>/inputs.md`. Optionally `cpl` (the implied max cost per lead) or any other result key.

### Organic and mixed options

Set `"mode"` at the top: `paid` (default), `organic` or `mixed`, from the brief. Each option has a `kind`: `paid` (as above), `organic`, or `mixed` (a `paid` block and an `organic` block, each as below). A paid run takes only paid options, an organic run only organic ones; a mixed run needs at least one mixed option. Playbook §6a sets the rules; the script enforces the hard ones.

```json
{
  "goal": "growth", "mode": "organic", "currency": "EUR",
  "ceiling": {"cost_per_mql": 500},
  "hourly_rate": {"low": 60, "high": 90, "source": "companies/<company>/inputs.md §8", "type": "assumption"},
  "capacity_hours_per_week": 8,
  "assumptions": {"click_to_lead": {"low": 0.01, "high": 0.03, "source": "..."},
                  "lead_to_mql": {"low": 0.3, "high": 0.5, "source": "..."},
                  "returning_share": {"low": 0.15, "high": 0.3, "source": "..."}},
  "options": [{
    "id": "page-founder-seo", "kind": "organic", "label": "...", "channel": "seo+linkedin-organic", "months": 12,
    "costs": {"tools_per_month": {"low": 80, "high": 150, "source": "..."},
              "production_per_month": {"low": 100, "high": 300, "source": "..."}},
    "other_hours_per_week": {"low": 0.5, "high": 1.5, "source": "replies and engagement"},
    "accounts": [
      {"id": "company-page", "type": "company_page", "posts_per_week": 2,
       "hours_per_post": {...}, "impressions_per_post": {...}, "click_rate": {...}, "engagement_rate": {...}},
      {"id": "founder", "type": "personal", "role": "founder", "posts_per_week": 1, "...": "..."}],
    "seo": {"articles_per_month": 2, "hours_per_article": {...},
            "ramp": {"mid_month": {"low": 6, "high": 9, "source": "..."}, "steepness": 0.6},
            "ctr_by_position": {"4": {...}, "8": {...}},
            "keywords": [{"term": "industrieroboter kaufen", "intent": "product", "position_now": 8, "position_target": 4,
                          "volume": {"low": 300, "high": 900, "source": "...", "type": "proxy"},
                          "click_to_lead": {"low": 0.02, "high": 0.05, "source": "..."}}]},
    "downside": {"seo_click_loss": {"low": 0.15, "high": 0.4, "source": "..."},
                 "social_reach_loss": {"low": 0.1, "high": 0.3, "source": "..."}, "source": "..."}
  }]
}
```

Full example: `tests/fixtures/sample-organic.json`.

- **Cost is time:** `hourly_rate` (required; top level or per option) × hours, plus `costs.tools_per_month` and `costs.production_per_month`. Hours per month = (posts per week × hours per post, summed over accounts, + `other_hours_per_week`) × 52/12 + articles per month × hours per article. `capacity_hours_per_week` (inputs §8) is checked against the plan.
- **Accounts:** one per company page or personal profile (`type` `company_page` or `personal`, `role` for personal: founder, engineer). Each has its own cadence, hours per post, `impressions_per_post` (sourced reach range), `click_rate` (clicks to the site per impression) and optional `engagement_rate`.
- **Platforms:** an account's `platform` is `linkedin` (default), `x` or `reddit`; results list them under `accounts_by_platform`.
- **Backlinks:** `"backlinks": {"links_per_month": 2, "referral_visits_per_link": {...}, "hours_per_link": {...}, "cost_per_link": {...}}`. Every link placed so far sends its referral visits each month; outreach hours and/or a fee per link are the cost (at least one; links are never free). Results: `backlink_visits`, counted in `visits`.
- **SEO:** visits per keyword per month = volume × (CTR at `position_target` − CTR at `position_now`) × ramp(month). `position_now: null` = new page. Positions must be in `ctr_by_position`. CTR ranges are log-normal and move together within a run. The ramp is an S-curve (`mid_month` default 7, `steepness` 0.6); `shape` other than `s-curve` is refused. A keyword's own `click_to_lead` overrides the shared one (use it: product and price searches convert better than informational ones).
- **Downside:** `downside.seo_click_loss` is required with SEO; `social_reach_loss` is optional. The downside reuses the same random draws, so it differs only by the loss.
- **Horizon:** `months` 1–24; outside 6–12 is flagged, above 24 refused.
- **Flags:** moves of more than 4 positions, a new page into the top 4, mostly informational volume, a ramp midpoint under month 6, hours over capacity, no tools or production cost.
- **Paid on the same basis:** a paid option (or the `paid` part of a mixed option) can take `"team": {"hours_per_week": {...}}`; then `team_cost`, `total_cost` and `cost_per_mql_total` are reported. Outside paid mode, paid without team hours is flagged.
- **Mixed:** `{"id": "...", "kind": "mixed", "paid": {<paid option without id>}, "organic": {<organic option without id>}}`. Shared `assumptions` apply to both parts unless a part overrides them.
- **Single channel:** a plain paid block, or a `mix` with one part; both run (V97).
- **Channel mix** (paid budget split over channels, e.g. LinkedIn + sponsored articles, from `08-media-plan.json` → `channel_split`): `{"id": "...", "kind": "paid", "label": "...", "mix": [{"id": "linkedin", <paid option fields: channel, buying, budget, days, assumptions>}, {"id": "sponsored", ...}]}`. Each part runs with its own budget and assumptions; the option's results are the parts added up per run (spend, impressions, clicks, leads, MQLs; rates and costs per result worked out again), with each part's own results under `mix`. Daily mode takes a part's id as `<option>/<part>` (that part's A/B, stop rules and fatigue), or the mix's own id: the parts added up per run, day by day, matching the summary. **`cl-simfiles` always writes the whole-mix play-out** (`raw/09-daily-<mix option id>.json`) for the chosen option when it is a channel mix, because the dashboard's day-by-day chart reads it.

## 2. Run it

The guard hook allows only `cl-simulate …` with no pipes or redirects, and `--out` must be one of your own files.

All options, side by side (the media planner, V37):

```
cl-simulate <run>/raw/08-media-plan-sim-input.json --out <run>/raw/08-media-plan-sim.json --runs <N>
```

After checkpoint 3 the coordinator writes the simulation and day-by-day files by code (V88):

```
cl-simfiles <run> --chosen <option-id>
```

`<N>` follows the effort level, from the brief: quick run 2,000, full run 5,000 (`${CLAUDE_PLUGIN_ROOT}/reference/effort-levels.md`). `cl-simfiles` uses the same `<N>` and the default seed 42 (same input → same result), so they match. Without `--runs` the script uses 2,000; below 1,000 it refuses. Record the count from the output file (`meta.runs`) as `runs` in `08-simulation.json`. An input error prints `simulate.py: input error: …` and exits 2: fix the input, don't work around it. Stdout shows a short summary (X5): per option the main metric P10/P50/P90, the chance under the target, `target_at_70`, results P10/P50/P90, spend P50, the top 3 sensitivities, and for a mix each channel's results and cost per result at P50 (a mixed option leads with its paid part, then the combined figure, labelled a forecast). Read it instead of paging the `--out` file; `cl-simulate --summary <out.json>` prints it again without re-running. `cl-simulate --limits` prints the input limits as plain text, to paste into a brief.

Balance (strategist at step 6, media planner at step 8; rules.md V79–V83):

```
cl-simulate <run>/raw/06-strategy-balance-input.json --balance --out <run>/raw/06-strategy-balance.json --runs <N>
```

The input is the plan as one option, its target as `ceiling.<metric>`, plus a `balance` block:

```json
"balance": {
  "option": "plan",
  "metric": "cost_per_mql",
  "locks": {"budget": true, "target": false, "days": false},
  "capacity": {"google": {"spend": 4500, "days": 56, "source": "04-F7 keyword volume x CTR x CPC"}},
  "must_use": ["linkedin"],
  "days": {"min": 42, "max": 84, "source": "setup.holidays, 04-F3 season"},
  "unknown": {"part": "tldr-ai", "assumption": "price_per_placement", "how": "ask for the rate card"}
}
```

`capacity.spend`, `capacity.days`, `days.min`, `days.max` and `floor.min_conversions` each take a number or `{"low", "high"}` (V97): the balance uses the cautious end (spend and `days.max` low; capacity `days`, `days.min` and the floor high) and reports a capacity range as `capacity_range`. `floor.min_conversions` (top level or in `balance`, default 15) is the results a channel needs to be judged (V98).

`locks`: `budget` true is a cap (spend less, never more), `"fixed"` an exact amount; `target` and `days` true when Setup gave a number. `capacity` per paid part id (the part's `id` in a mix, or the option's id): the most it can spend over `days`; a part without one stays at or under its planned share (V80). `must_use`: parts never dropped. `unknown`: one `{low, high}` assumption of a part, swept for the value that reaches 70%.

The script tries channel shares in 5-point steps, duration ×0.75–1.5 (within `days`), budget ×0.5–1.0, each within capacity, at `<N>` runs, and writes:

| Key | What it holds |
|---|---|
| `start` | the plan as given: `budget`, `days`, `parts` (part, share, budget, capacity, capacity_source, `capacity_range` when given as a range, `results_p50`, `results_metric`, `under_floor`), `chance`, `target_at_70`, `p50`, `volume` |
| `pick` | the balanced plan, same fields; the plan with the most results at P50 among those at 70% or more |
| `target_set` | the run's target when the target is not locked: the pick's 70% level rounded up (V81); `null` when locked |
| `reaches` | the pick reaches 70% at its target |
| `changes` | each lever moved: `{"lever": "share|days|budget|target", "part", "from", "to", "capacity", "source"}` |
| `blocked` | `null`, or when the locks rule out 70%: `best_chance` (and its budget and days), `loosen` per lock (`{"lock", "value", "chance"}` or `"value": null` with a `note`), `unknown` (`value` and `direction`: the quote or rate that reaches 70%) |
| `alternatives` | at most one: the plan at its planned duration (`kind: "keep_days"`), when the pick changed the duration |
| `choices` | at most three, the recommended first: `approve`, `keep_days`; or when blocked `test_unknown`, `target`, `budget`, `days`, and `keep` last |
| `floor`, `flags` | the floor used; one plain line per channel of the pick or an alternative under it, e.g. "LinkedIn: 30% (€8,100) buys about 6 MQLs; under the 15 needed to judge it. Drop it or keep it as a probe." Also on stdout (V98) |

## 3. Read the summary output

| Key | What it holds | Where it goes in `08-simulation.md` |
|---|---|---|
| `comparison` | Key metrics per option, each `{p10, p50, p90}`, ending with `cost_per_mql` for growth | Options compared |
| `options[].main_metric` | `cost_per_mql` for growth, `new_visitors` for awareness | Summary |
| `options[].results` | spend, impressions, clicks, ctr, cpc, leads, cpl, mql, `cost_per_mql`; awareness: reach, frequency, new_visitors | Funnel per option |
| `options[].pipeline_view` | `null`, or (only with all pipeline keys) sql, opportunities, deals_eventually, cost_per_sql, `pipeline_value`, `weighted_pipeline`, `roi_pipeline`; `pipeline_comparison` at the top level | Pipeline view (optional) |
| `options[].ceiling_check` | Per metric with a target: `prob_under_ceiling` (the chance; a plan passes at 0.70 or more, rules.md V78), `target_at_70` (the level the metric stays under in 70% of runs), P50 and `passes_p50` (kept for old readers, never the pass test) | Ceiling check |
| `options[].deal_breakeven` | `status` (`assumption`, `confirmed` or `missing`), `missing_inputs`, `formula`, `cost_basis` (`spend` or `total_cost`), `campaign_cost` P50/P90, `deal_value`, `gross_margin`, `gross_profit_per_deal`, `deals_exact`, `deals_to_break_even` and `deal_value_for_one_deal` as `{low, high}` (low = P50 cost with the high deal value and margin; high = P90 cost with the low ones), or `"MISSING"` | Break-even (assumption) |
| `options[].sensitivity.ranked` | Assumptions ranked by rank correlation with cost per MQL (awareness: new visitors); `swing_p50` = change between the low and high decile; `p50_at_low` / `p50_at_high` = P50 of the metric in the low and high decile | Sensitivity (top 3) |
| `options[].ab` | `needed_per_variant`, `trials_per_variant`, `share_sample_reached`, `callable` | A/B sample size |
| `options[].triggers` | Expected cumulative CTR, CPC, leads, CPL at day 7, 14, midpoint, end, with an if/then | Trigger points |
| `options[].stop_rules` | Share of runs where each rule fires and on which day | Stop rules |
| `options[].fatigue` | Day the CTR multiplier crosses the warn and refresh bands | Fatigue |
| `options[].assumptions` | Every input with range, distribution, source, US flag | Assumptions table |
| `options[].warnings` | Unsourced, single-value or unadjusted US inputs, missing saturation or fatigue | Gaps |

**Organic and mixed output.** `meta.channel_mode` and `meta.label` (`"simulated"`); top-level `ceiling`. In organic and mixed runs `comparison` ends with `cost_per_mql_total`.

| Key | What it holds | Where it goes |
|---|---|---|
| `options[].kind` | `paid`, `organic` or `mixed` | Options compared |
| organic `results` | hours, hours_per_week, time_cost, tools_production_cost, `total_cost`, impressions, social_clicks, seo_visits, visits, leads, cpl, mql, `cost_per_mql` (= `cost_per_mql_total`, total-cost basis) | Funnel per option |
| organic `per_month` | Per month: visits, SEO visits, ramp P50, MQL, cumulative cost, MQL and cost per MQL | Monthly curve |
| organic `hours` | Hours per week vs `capacity_per_week`, `share_over_capacity` | Hours |
| organic `downside` | Same metrics with the click loss, and its ceiling check | Variants (downside) |
| organic `month_under_ceiling` | First month cumulative cost per MQL is under the ceiling, `share_ever_under` | Ceiling check |
| organic `leading_indicators` | Impressions, engagements, visits, returning visitors, with the "not MQLs" note | Leading indicators |
| organic `keywords` | Per keyword: intent, positions, visits per month at full ramp, total, share | Keywords |
| organic `triggers` | Expected cumulative visits, SEO visits, MQL, cost per MQL at months 3, 6, 9, 12 with if/then | Trigger points |
| mixed `parts.paid`, `parts.organic` | Each part's full summary, as for a paid or organic option | Each part separately |
| mixed `results`, `shares`, `horizon`, `downside` | Combined result (total-cost basis), organic share of MQL and cost, paid days and organic months, combined downside | Combined |

`undefined_share` next to a percentile = share of runs where the metric has no value (e.g. no MQL, so no cost per MQL). Report it: "in 20% of runs the test produces no MQL at all".

## 4. Read the daily output (`--daily`)

A channel mix's daily file also has `part_events`: per part, its stop rules with their trigger days (P10/P50/P90), its fatigue bands with their days, and its A/B test with the day a result can be called (L6).

- `option.per_day[]`: day-by-day P10/P50/P90 of cumulative spend, impressions, clicks, leads, MQL, CTR, CPC, CPL, cost per MQL and the fatigue multiplier. Use it for the weekly table.
- `option.paths.p10 / p50 / p90`: three real simulated runs ranked by total MQL (clicks for awareness), each with a daily log and `events` (stop rule fired, fatigue warn/refresh, A/B winner called). Tell the story of the P50 path; note where P10 and P90 diverge.
- `option.ab`: `share_called_by_day[]` and `day_called`. A winner is called only when each variant reaches `needed_per_variant` (α 0.05, power 0.8, at the stated MDE), has 30+ successes and 7+ days. There are two looks at most: the day the sample is reached and the last day, each at α/2, so peeking can't inflate false winners. If `callable` is false, write "not enough data to call by day N".
- `option.stop_rules`, `option.fatigue`: as in the summary.

## 5. How to report

- Ranges, never one number: "34 leads (P10 18 – P90 61)". Say P50 is the typical outcome, not a forecast.
- Lead with **cost per MQL** against the target cost per MQL. That is the result management acts on.
- If P50 fails the ceiling, say so plainly (playbook §1).
- Break-even, always, labelled with its status: "Break-even (assumption): 1–2 closed deals pay back the campaign; one deal pays it back from a deal value of €13,000–15,000." When `status` is `missing`, write the formula and `MISSING` for each missing input, never a number the script didn't give. It is gross profit, not revenue and not ROI.
- Pipeline view, only if the output has one: **pipeline value is not revenue**, ROI is on pipeline, `deals_eventually` is a modelled count, not a promise. If there is none, write "not shown: no confirmed deal values".
- Name the top 3 sensitivity drivers and what would firm them up (e.g. "confirm the lead-to-MQL rate with Sales").
- List every assumption with its source, and flag US-based numbers and the market factor used.
- Organic and mixed: lead with cost per MQL on the total-cost basis and say what it includes. Show the downside next to the base. Say how many months the plan needs before results show, and that leading indicators are not MQLs. Never present a vendor claim of synergy as a modelled effect.
- The model is simple on purpose: one draw per run for each assumption, Poisson impressions, Binomial clicks and funnel steps, no seasonality, no creative refresh after fatigue. Mention this under Gaps when it matters.
