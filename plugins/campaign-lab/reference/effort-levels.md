# Effort levels: caps per agent

The `/campaign-lab:run` coordinator picks one level at the start of each run, tells the user which and why, and puts the matching caps into every agent's brief (boundaries part). Caps in the brief replace the budget line in the agent file. `maxTurns` in the agent's frontmatter is the hard ceiling and equals the full-run value.

## When to use which

- **Full run, always, for a company's first run:** Setup still asks the run size first (the company is not known yet); once the company turns out to be new, it says so ("First run for <company>: full run, about 40 minutes (estimated)").
- **Full run:** also when the market has changed a lot (new competitor, launch, spikes flagged in recent watches), when the latest research is older than 30 days, or when the user asks.
- **Quick run:** only for a company already run once, when a run or weekly watch less than 30 days old exists and no major change is flagged since. Reuses that research and fills only what is new or missing. With nothing to reuse, research gets the full caps even in a quick run.

**Must read first.** Every brief names the files the agent must read (its inputs). Caps and the time target never cut these: an agent reads its inputs first, and if it cannot, it reports `partial` and names what it did not read. Quick caps only limit extra research.

## Caps and time budgets

The time budget (minutes) is what each agent plans for (V94): `cl-time <run> left <step>` shows what is left, and at 80% the guard closes web lookups so the agent writes what it has. Searches, fetches and turns are ceilings, not targets. The minutes are also in `scripts/timing.py` (`BUDGETS`); a test keeps the two the same.

| Agent | Full: minutes / searches / fetches / turns | Quick: minutes / searches / fetches / turns | Quick scope | Effort |
|---|---|---|---|---|
| competitor scout | 4 / 20 / 30 / 50 | 2 / 6 / 10 / 12 | Reuse the last list; check for new entrants only | default |
| content analyst | 6 / 25 / 50 / 50 | 3 / 10 / 20 / 20 | Top 3–5 competitors, at least one per segment; changes since baseline | default |
| ads analyst | 5 / 15 / 40 / 50 | 3 / 6 / 15 / 15 | Top 3–5 competitors, at least one per segment; changes since baseline | default |
| market researcher | 6 / 25 / 40 / 50 | 4 / 10 / 15 / 18 | One brief: focus terms for this campaign; benchmarks only if older than 6 months | default |
| market researcher, channels brief | 6 / 25 / 40 / 50 | none: one brief | Full runs only, beside the market brief (V125) | default |
| brand auditor | 6 / 15 / 40 / 50 | 3 / 5 / 12 / 12 | Changes since the brand file's last update | default |
| strategist | 9 / – / – / 30 | 5 / – / – / 30 | Same job (V139, V140) | medium |
| challenger | 3 / – / – / 15 | none (V119) | Quick runs have no challenger | medium |
| copywriter | 6 / – / 5 / 20 | 4 / – / 5 / 20 | Main language only; the second language is added at the final step (V133) | low |
| verifier | 2 / – / 8 / 10 | 2 / – / 8 / 10 | One pass after the code check (V87); skipped when the code check finds no untagged fact (V133) | default |
| media planner | 6 / 10 / 15 / 45 | 4 / 4 / 6 / 45 | Platform rules re-checked only if over 30 days old; sources of the top 3 inputs always (V89) | medium |
| any narrow, retry or checkpoint pass | 3 / 0 / 0 | 3 / 0 / 0 | Writes only (V95) | |

**Effort** is the agent file's `effort:` field (V124; "default" means none, the model's own). Research agents keep their room (efficiency rule 4); only the writing steps think less. **Turns** are `maxTurns` in the agent file, enforced by Claude Code (probe, 2026-12-06): the measured need plus 50% where a step ran out (strategist 27 calls in 20 turns, media planner 41 in 35, challenger 13 in 10).

**Stages** (the owner's targets, 2026-12-06, V122): research wave at most 12 minutes (the scout, then content beside ads; the market researcher as two briefs in a full run), strategy and challenge 12 (strategist 9, V140), copy 6, media plan 6, verifier 2, the coordinator's own time 5.

## Simulation runs

| Level | Runs per option (`cl-simulate --runs`) |
|---|---|
| Quick run | 2,000 |
| Full run | 5,000 |

The coordinator puts the number in the simulator's and the monitor's brief; both pass the same `--runs`, so the day-by-day play-out matches the summary. At Setup the user can type another number under Other on the run-size question (at least 1,000, the script's minimum); it is recorded as `setup.sim_runs`. **Check:** after the simulator and the monitor, the coordinator reads `meta.runs` in their raw output files; if it differs from the level's number (or `setup.sim_runs`), the step is run again with the right `--runs`.

Research caps are set to let research be done properly; cut them only in quick runs, never below what the job needs. Agents stop early when the question is answered.

## Time limits: machine time only

Machine time is agent, script and coordinator time, stamped by code (`cl-time`, V93); waiting for the user at Setup or a checkpoint never counts.

| Level | Machine time | Verifier |
|---|---|---|
| Quick run | about 20 minutes, limit 30 (1,800 s), estimated | skipped when the code check finds no untagged fact (V133) |
| Full run | about 70 minutes, aim 60 (3,600 s), measured on the Harvey run (70.6, 2026-12-06) | one pass after the code check, beside the media planner |

Full runs measured: xAI 105 minutes, Cohere 93.7 (without the Mac's sleep), Harvey 70.6 (1.2.0-dev.10, 2026-12-06; the owner accepts about 70 for 1.2.0, and 1.2.1 aims under 60 by moving the coordinator's busywork, 16.4 minutes, into code). A quick run plans for about 17 minutes and stays **estimated** until a real quick run measures it with `cl-time <run> report`; then the times here, in Setup (`questions.json`), the README and `rules.md` lose "estimated". Quick reaches 20 only with research reuse (a run or watch under 30 days old), without the challenger (V119) and with the quick cuts of V133. A limit is a target, not a cut-off: past it, the coordinator says so at the next checkpoint.
