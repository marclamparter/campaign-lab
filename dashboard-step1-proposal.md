# Build step 1: proposed output-format and state-file changes

Status: **approved and applied 2026-11-21** (all of C1–C10). Written 2026-11-21. Part of [dashboard-plan.md](dashboard-plan.md), section 4, step 1. Covers gaps G1–G13 and G16 from section 3 of the plan.

Nothing below has been changed in the files yet. Each change names the file, the text before and after, and why. Apply only after approval; changes can be approved one by one (C1–C10).

## What changes, in one table

| # | Change | Files | Gaps |
|---|---|---|---|
| C1 | Schema version, `headline`, `report`, `evidence`, `inputs`, date-time `written` | `output-format.md` | G1, G7, G12, G13 |
| C2 | Finding IDs: `key_findings` in the summary, full list in `NN-step.evidence.json` | `output-format.md`, `guard_write.py`, its test | G2, G3, G15 |
| C3 | Decisions as `{id, decision, why, sources}` | `output-format.md`, `SKILL.md` (step 10) | G4 |
| C4 | `simulated` label for `key_numbers` and findings | `output-format.md` | G11 |
| C5 | Simulation: option labels, ceiling in the file, sensitivity as numbers | `simulator.md`, `campaign-simulation/SKILL.md`, `simulate.py`, its test | G8, G9, G10 |
| C6 | One status source: `state.json` | `SKILL.md`, `output-format.md` | G5 |
| C7 | Checkpoints store what was proposed; each showing kept separately | `SKILL.md` | G6 |
| C8 | `waiting_at`, `dashboard`, `inbox` blocks in the state file | `SKILL.md` | G16 |
| C9 | Step 10 written in the new format by the coordinator | `SKILL.md` | G1–G4 for step 10 |
| C10 | Old runs: read as schema 1, never rewritten | `dashboard-plan.md` (build script note) | – |

Examples use text and numbers from the first run where they exist; IDs such as `04-F7` and zeros are placeholders.

Agent files change only where they spell out JSON fields that change (the simulator); everything else comes from `output-format.md`, which every agent already reads.

---

## C1. Header fields: schema, headline, report, evidence, inputs

**File:** `.claude/reference/output-format.md`, JSON example.

Before:

```json
{
  "step": "01-competitors",
  "agent": "competitor-scout",
  "run": "runs/example-claude-design",
  "written": "2026-11-20",
  "status": "complete",
  "summary": ["..."],
```

After:

```json
{
  "schema": "campaign-lab/step@2",
  "step": "01-competitors",
  "agent": "competitor-scout",
  "run": "runs/example-claude-design",
  "written": "2026-11-20T18:46:00+01:00",
  "status": "complete",
  "headline": "8 ranked competitors; Two competitors compete with both product lines.",
  "report": "runs/example-claude-design/01-competitors.md",
  "evidence": "runs/example-claude-design/01-competitors.evidence.json",
  "inputs": [],
  "summary": ["..."],
```

New bullets under the example:

- `headline`: one sentence, at most 140 characters: the step's main result for a manager. Not a status note, not a description of what you did ("Round 4 fixes…" belongs in `summary`).
- `report`: path of the readable file. The brand auditor gives `companies/<company>/brand.md` here as well as `05-brand.md` if it writes one.
- `inputs`: the step files this step built on (`["06-strategy", "08-media-plan"]`). Empty for wave-1 steps.
- `written`: date and time with offset (ISO 8601).

**Why:** cards need a main result (G1), the step view must open the full report (G7), the evidence chain must continue past step 5 (G12), and replies need ordering finer than a day (G13).

---

## C2. Finding IDs and a separate evidence file

**File:** `.claude/reference/output-format.md`.

**C2a. Summary JSON gets `key_findings`** (after `summary`):

```json
  "key_findings": [
    {"id": "01-F1", "text": "Two competitors compete with both product lines.", "label": "observed"},
    {"id": "01-F2", "text": "Only Universal Robots and Franka show a GitHub community.", "label": "observed"}
  ],
```

- 3–8 items, the findings a manager or the next step needs. Each `id` must exist in the evidence file.
- ID format `<NN>-F<n>` (`07v-F3` for the verifier, `08m-` media plan, `08s-` simulation), unique in the run, never reused or renumbered on a rework: a reworked step keeps old IDs for unchanged findings and adds new numbers.

**C2b. New file `NN-step.evidence.json`** (new section "Evidence file" after "JSON file"):

```json
{
  "schema": "campaign-lab/evidence@1",
  "step": "01-competitors",
  "run": "runs/example-claude-design",
  "written": "2026-11-20T18:46:00+01:00",
  "findings": [
    {"id": "01-F1",
     "text": "Two competitors compete with both product lines.",
     "label": "observed|inferred|proxy|simulated|assumption",
     "evidence": [
       {"source": "S4", "quote": "under 15 words, exactly as on the page", "quote_by": "vendor|buyer|editorial|analyst|none", "snippet_unverified": false}
     ],
     "upstream": [],
     "section": "Competitor list"}
  ],
  "decisions": ["06-D1"]
}
```

- Every claim in the markdown that carries `[Sn]` gets one finding here. Steps 6–10 cite earlier steps: their findings use `upstream: ["04-F7", "08s-F2"]` and may have no `evidence`.
- `quote` is required where the claim is a fact about a company (same rule as today, now also in JSON). Snippet-only figures keep `snippet_unverified: true`.
- `section`: the markdown heading the finding sits under, so the dashboard can link into the report.
- Sources stay in the summary JSON's `sources` list only (no duplicates); the evidence file refers to them by ID.
- No size cap for this file; the 1,000–2,000 token rule stays for the summary JSON only, and is now realistic because evidence moves out.

**C2c. `scripts/guard_write.py`**, `ALLOWED_PATHS`: add the evidence file to each agent.

Before (one line as example; same for all 11):

```python
    "competitor-scout": ["runs/*/01-competitors.md", "runs/*/01-competitors.json"],
```

After:

```python
    "competitor-scout": ["runs/*/01-competitors.md", "runs/*/01-competitors.json",
                         "runs/*/01-competitors.evidence.json"],
```

Plus a test per agent in `tests/test_guard_write.py`: its own evidence file allowed, another step's evidence file and `runs/*/messages.json` blocked.

**Why:** the Evidence view needs claim → source → quote rows (G2), messages need a finding to point at (G3), and adding this inline would push the summaries further over their size budget (G15).

---

## C3. Decisions with a "why"

**File:** `.claude/reference/output-format.md`, JSON example and bullets.

Before: `"decisions": [],` (plain strings in practice).

After:

```json
  "decisions": [
    {"id": "06-D1",
     "decision": "One channel: trade-media pay-per-lead.",
     "why": "Only channel whose derived cost per MQL (EUR 192-700) can reach the EUR 200-500 target.",
     "based_on": ["04-F7", "S3"],
     "alternatives": ["LinkedIn lead-gen (at or above ceiling, US data)"]}
  ],
```

- `why` is required: one or two sentences. `based_on` lists finding IDs or source IDs. `alternatives` is optional.
- Decision IDs `<NN>-D<n>`, same rules as finding IDs. Steps without real decisions keep an empty list; method choices ("ranked by presence in the run's markets…") are decisions too.

**Why:** the step view must show the decision and why (G4); messages of type `disagree` usually point at a decision.

---

## C4. A `simulated` label

**File:** `.claude/reference/output-format.md`.

Before:

```text
- `key_numbers`: only numbers you found or computed, each as `{"value": ..., "unit": "...", "source": "S1", "type": "observed|inferred|proxy|assumption"}`.
```

After:

```text
- `key_numbers`: only numbers you found or computed, each as `{"value": ..., "unit": "...", "source": "S1", "type": "observed|inferred|proxy|assumption|simulated"}`. `simulated` is for outputs of `scripts/simulate.py` (P10/P50/P90, shares of runs, break-even rates); `source` then names the raw output file. Inputs to the simulation stay `assumption` or their research label.
```

The same list applies to `label` in findings. In the "Every claim carries…" paragraph, add **simulated** next to observed / inferred / proxy.

**Why:** the simulator's results are labelled `assumption` today because nothing else fits (G11), so the dashboard cannot tell an input guess from a model output.

---

## C5. Simulation: labels, ceiling, numeric sensitivity

`simulate.py` already writes `label` per option, a `ceiling_check`, and a ranked sensitivity with `spearman` and `swing_p50`. The simulator agent flattened these into text. So most of this is a spec change.

**C5a. `.claude/agents/simulator.md`**, Outputs, the `data` example.

Before:

```json
{"runs": 1000, "input": "raw/08-sim-input.json", "output": "raw/08-sim-output.json",
 "options": [{"id": "test", "budget": 0, "days": 0,
   "results": {"leads": {"p10": 0, "p50": 0, "p90": 0}, "cpl": {}, "mql": {}, "cost_per_mql": {}, "reach": {}},
   "passes_ceiling_p50": true,
   "pipeline_view": null}],
 "sensitivity": [{"assumption": "...", "effect": "..."}],
```

After:

```json
{"runs": 1000, "input": "raw/08-sim-input.json", "output": "raw/08-sim-output.json",
 "ceiling": {"metric": "cost_per_mql", "value": 500, "currency": "EUR",
             "status": "assumption|confirmed", "source": "companies/<company>/inputs.md"},
 "options": [{"id": "test", "label": "Trade-media package", "channel": "trade media pay-per-lead",
   "chosen": true, "budget": 0, "days": 0, "can_stop": false,
   "results": {"leads": {"p10": 0, "p50": 0, "p90": 0}, "cpl": {}, "mql": {}, "cost_per_mql": {}, "reach": {}, "spend": {}},
   "prob_under_ceiling": 0.0,
   "passes_ceiling_p50": true,
   "variants": [],
   "pipeline_view": null}],
 "sensitivity": [{"option": "test", "assumption": "lead_to_mql", "metric": "cost_per_mql",
   "spearman": -0.707, "swing_p50": -766, "p50_at_low": 0, "p50_at_high": 0, "unit": "EUR"}],
 "breakeven": [{"option": "test", "assumption": "lead_to_mql", "value": 0.135, "planned": 0.15}],
```

New rules in the agent file:

- `label` copies the media plan's option name; `chosen` marks the checkpoint-4 choice.
- `ceiling` is the target the check used; status from the inputs file.
- `variants`: alternative runs of the same option (e.g. LinkedIn without stop rules), same shape as `results` plus `prob_under_ceiling`, each with a `label`.
- `sensitivity`: top 3 per option, numbers from the script's `sensitivity.ranked`; no free-text `effect` field (the markdown explains it).
- `breakeven`: from the sweep, if one was run.

**C5b. `scripts/simulate.py`**, `sensitivity()`: also report the P50 at each decile, so the dashboard can draw the bar from low to high instead of only its length.

Before:

```python
        swing = float(np.median(y[x >= hi]) - np.median(y[x <= lo]))
        out.append({"assumption": k, "spearman": round(rho, 3),
                    "swing_p50": rnd(swing),
```

After:

```python
        p50_lo, p50_hi = float(np.median(y[x <= lo])), float(np.median(y[x >= hi]))
        swing = p50_hi - p50_lo
        out.append({"assumption": k, "spearman": round(rho, 3),
                    "swing_p50": rnd(swing),
                    "p50_at_low": rnd(p50_lo), "p50_at_high": rnd(p50_hi),
```

Same numbers as before for `swing_p50` (same formula). Plus one test in `tests/test_simulate.py`: `p50_at_high - p50_at_low == swing_p50` within rounding. The script's `version` goes from 1.1 to 1.2.

**C5c. `.claude/skills/campaign-simulation/SKILL.md`**, output table, row `options[].sensitivity.ranked`: add "`p50_at_low` / `p50_at_high` = P50 of the metric in the low and high decile". This is our own adapted skill, not an external one.

**Why:** G8 (options named only by ID), G9 (ceiling only in another file), G10 (sensitivity not chartable).

---

## C6. One status source: `state.json`

Today a step has two statuses: the agent's own (`complete|partial|blocked` in its JSON) and the coordinator's (`pending|running|done|…` in `state.json`). In the first run they disagreed for 07-verify.

**Rule:** `state.json` is the only status any reader trusts: the coordinator, resume, the dashboard and the inbox page. The step JSON's `status` stays (the agent's report of its own output; `merge_inputs.py` reads it), and the coordinator copies it into the state file.

**File:** `.claude/skills/campaign-lab/SKILL.md`, state file.

Before:

```json
   "01-competitors": {"status": "pending|running|done|blocked|failed|skipped", "attempts": 0, "finished": null, "note": ""},
```

After:

```json
   "01-competitors": {"status": "pending|running|done|blocked|failed|skipped", "attempts": 0,
                      "finished": null, "note": "",
                      "output": "complete|partial|blocked|null",
                      "verdict": null,
                      "stale": null},
```

New text under the state file section:

- `status` is where the step is in the workflow; `output` is the agent's own status, copied from its JSON when the step finishes; `verdict` is set for `07-verify` only (`ready|rework`).
- If the coordinator changes or checks a step's output after the agent finished (a fix confirmed by grep, an inbox change), it updates `output` / `verdict` here and sets `stale: {"since": "<date-time>", "reason": "..."}` on the step whose file no longer matches. It does not edit the agent's file.
- Readers show `status` + `output`, and a warning when `stale` is set.

**File:** `.claude/reference/output-format.md`, under JSON file, one line: "`status` is your own report on your output. The run's status lives in `state.json`, which the coordinator keeps; never write it."

**Why:** G5. The verifier lesson from the first run is kept (re-check or record), but the record now has one place.

---

## C7. Checkpoints: what was proposed, each showing kept

**File:** `.claude/skills/campaign-lab/SKILL.md`, state file and "Checkpoints (all four work the same way)".

Before:

```json
 "checkpoints": {"1": {"decision": null, "rating": null, "notes": "", "date": null, "logged": false}},
```

After:

```json
 "checkpoints": {"1": {
   "status": "pending|waiting|done",
   "showings": [{
     "n": 1,
     "shown": "2026-11-20T19:10:00+01:00",
     "summary": ["the bullets shown to the user"],
     "files": ["01-competitors.md", "04-market.md"],
     "proposed": [{"id": "approve", "label": "Approve research", "recommended": true},
                  {"id": "approve_with_corrections", "label": "Approve with corrections"},
                  {"id": "redo", "label": "Redo a step"},
                  {"id": "stop", "label": "Stop the run"}],
     "answer": {"option": "approve_with_corrections", "decision": "Approve with corrections",
                "rating": 3, "notes": "...", "at": "2026-11-20T19:25:00+01:00",
                "via": "chat|inbox", "message_id": null},
     "outcome": "accepted|rework|redo|stop",
     "logged": true}]}},
```

Changes to the checkpoint steps:

- Step 2: before asking, append a new item to `showings` with `n`, `shown`, `summary`, `files`, `proposed` (the options in the order asked).
- Step 4: write the answer into that showing's `answer`; set `outcome`; `logged` is per showing.
- Step 5: "shows the same checkpoint again" adds a new showing (`n` + 1). Earlier showings are never changed.
- Checkpoint 4: `proposed` also holds each budget option's id, total and days; `budget_choice` stays as it is.
- The learnings entry gets "(showing <n>)" in its heading when `n` > 1.

**Why:** G6. In the first run checkpoint 3's two showings ended up in one notes string, and nothing recorded what options the user was given.

---

## C8. State file: `waiting_at`, `dashboard`, `inbox`

**File:** `.claude/skills/campaign-lab/SKILL.md`, state file. New top-level keys:

```json
 "schema": "campaign-lab/state@2",
 "waiting_at": null,
 "dashboard": {"url": null, "published": null, "manifest_hash": null},
 "inbox": {"last_read": null, "open": 0, "in_progress": 0, "answered": 0, "applied": 0}
```

- `waiting_at`: the checkpoint key (`"checkpoint-2"`) while the run status is `waiting_for_user`, else `null`. Set in checkpoint step 1, cleared after step 4.
- `dashboard` and `inbox` are filled by the later build steps; the coordinator writes them as empty now so the shape is stable.

**How the approve rule uses it** (your answer to the open question; the rule itself goes into the inbox mode later):

- An `approve` message on `checkpoint-N` counts as the checkpoint answer only if the run is paused there: `status == "waiting_for_user"` and `waiting_at == "checkpoint-N"`, both when the message was written (the helper stores that in the message, see the plan) and when the coordinator reads it.
- Otherwise it is recorded as a comment (answered, nothing changed). The rating from the page goes into the showing's `answer` with `via: "inbox"` and the message ID.

**Why:** G16, and the approve rule needs a precise test of "paused at that checkpoint".

---

## C9. Step 10 in the new format

**File:** `.claude/skills/campaign-lab/SKILL.md`, "Step 10: final recommendation".

- The coordinator writes `10-recommendation.json` with `schema`, `headline` (the five-line recommendation in one sentence), `report`, `evidence`, `inputs: ["06-strategy", "07-copy", "08-media-plan", "08-simulation", "09-monitor"]`, `key_findings` and `decisions` with `why` as in C2 and C3, and `10-recommendation.evidence.json` with `upstream` IDs.
- In its `data`, `checkpoints` becomes `{"1": {"decision": "...", "rating": 0, "showings": 1}}`, read from the last showing.

The coordinator is not an agent, so `guard_write.py` needs no entry for it.

---

## C10. Old runs

- The first run's files stay as they are (no rewrite; they are the record).
- `build_dashboard.py` (build step 2) reads both: no `schema` key = schema 1. For schema 1 it fills what it can: `headline` from `summary[0]`, `report` from the file name, option labels joined from `08-media-plan.json`, the ceiling from `08-media-plan.json`, sensitivity numbers from `raw/08-sim-output.json`, checkpoints as one showing each. Findings and quotes for old runs stay empty in the Evidence view, with a note "schema 1 run: quotes only in the reports".

---

## Not in this step

- The `/campaign-lab inbox` and `/campaign-lab dashboard` modes in `SKILL.md` (build steps 4 and 6).
- The `messages.json` writer and page (build step 5).
- CLAUDE.md: no change now. Stage 2 (Agent SDK server) still needs the CLAUDE.md rule "All agents are built as Claude Code subagents, not with the Agent SDK" changed first; that is noted in the plan and will be proposed separately.
- An output format checker. It comes with `build_dashboard.py`, which validates every file it reads.

## After approval: how it is applied

1. Edit the files above, one commit per change group (C1–C4 format, C5 simulation, C6–C9 coordinator).
2. Run `python3 -m pytest tests/` (guard, simulate, merge tests).
3. Append a "Rule changes applied" entry to `learnings.md` listing what changed and that it was approved in this session.
4. The next run is the first in schema 2.
