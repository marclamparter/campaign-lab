# Effort levels: caps per agent

The `/campaign-lab:run` coordinator picks one level at the start of each run, tells the user which and why, and puts the matching caps into every agent's brief (boundaries part). Caps in the brief replace the budget line in the agent file. `maxTurns` in the agent's frontmatter is the hard ceiling and equals the full-run value.

## When to use which

- **Full run, always, for a company's first run:** Setup still asks the run size first (the company is not known yet); once the company turns out to be new, it says so ("First run for <company>: full run, about 50 minutes (estimated)").
- **Full run:** also when the market has changed a lot (new competitor, launch, spikes flagged in recent watches), when the latest research is older than 30 days, or when the user asks.
- **Quick run:** only for a company already run once, when a run or weekly watch less than 30 days old exists and no major change is flagged since. Reuses that research and fills only what is new or missing. With nothing to reuse, research gets the full caps even in a quick run.

**Must read first.** Every brief names the files the agent must read (its inputs). Caps and the time target never cut these: an agent reads its inputs first, and if it cannot, it reports `partial` and names what it did not read. Quick caps only limit extra research.

## Caps and time budgets

The time budget (minutes) is what each agent plans for (V94): `cl-time <run> left <step>` shows what is left, and at 80% the guard closes web lookups so the agent writes what it has. Searches, fetches and turns are ceilings, not targets. The minutes are also in `scripts/timing.py` (`BUDGETS`); a test keeps the two the same.

| Agent | Full: minutes / searches / fetches / turns | Quick: minutes / searches / fetches / turns | Quick scope |
|---|---|---|---|
| competitor scout | 5 / 20 / 30 / 50 | 3 / 6 / 10 / 12 | Reuse the last list; check for new entrants only |
| content analyst | 9 / 25 / 50 / 50 | 4 / 10 / 20 / 20 | Top 3–5 competitors, at least one per segment; changes since baseline; no teardowns |
| ads analyst | 8 / 15 / 40 / 50 | 4 / 6 / 15 / 15 | Top 3–5 competitors, at least one per segment; changes since baseline |
| market researcher | 10 / 25 / 40 / 50 | 5 / 10 / 15 / 18 | Focus terms for this campaign; benchmarks only if older than 6 months |
| brand auditor | 8 / 15 / 40 / 50 | 4 / 5 / 12 / 12 | Changes since the brand file's last update |
| strategist | 8 / – / – / 20 | 6 / – / – / 20 | Same job |
| challenger | 4 / – / – / 10 | none (V119) | Quick runs have no challenger |
| copywriter | 6 / – / 5 / 20 | 5 / – / 5 / 20 | Same job |
| verifier | 3 / – / 8 / 10 | 2 / – / 8 / 10 | One pass after the code check (V87) |
| media planner | 9 / 10 / 15 / 35 | 7 / 4 / 6 / 35 | Platform rules re-checked only if over 30 days old; sources of the top 3 inputs always (V89) |
| any narrow, retry or checkpoint pass | 3 / 0 / 0 | 3 / 0 / 0 | Writes only (V95) |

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
| Quick run | target 25 minutes, limit 30 (1,800 s), estimated | one pass after the code check, beside the media planner |
| Full run | target 50 minutes, limit 60 (3,600 s), estimated | the same |

The planned times come from the measured xAI full run (105 minutes, `docs/research/speed-and-quality.md`) with the fixes' savings taken out once. **Both are estimates** until the final test run measures them with `cl-time <run> report`; then the times here, in Setup (`questions.json`), the README and `rules.md` are updated and lose "estimated". Quick reaches 25 only with research reuse (a run or watch under 30 days old) and without the challenger (V119). A limit is a target, not a cut-off: past it, the coordinator says so at the next checkpoint.
