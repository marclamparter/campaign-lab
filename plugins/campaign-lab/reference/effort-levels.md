# Effort levels: caps per agent

The `/campaign-lab:run` coordinator picks one level at the start of each run, tells the user which and why, and puts the matching caps into every agent's brief (boundaries part). Caps in the brief replace the budget line in the agent file. `maxTurns` in the agent's frontmatter is the hard ceiling and equals the full-run value.

## When to use which

- **Full run, always, for a company's first run:** Setup still asks the run size first (the company is not known yet); once the company turns out to be new, it says so ("First run for <company>: full run, about 60 minutes").
- **Full run:** also when the market has changed a lot (new competitor, launch, spikes flagged in recent watches), when the latest research is older than 30 days, or when the user asks.
- **Quick run:** only for a company already run once, when a run or weekly watch less than 30 days old exists and no major change is flagged since. Reuses that research and fills only what is new or missing. With nothing to reuse, research gets the full caps even in a quick run.

**Must read first.** Every brief names the files the agent must read (its inputs). Caps and the time target never cut these: an agent reads its inputs first, and if it cannot, it reports `partial` and names what it did not read. Quick caps only limit extra research.

## Caps

| Agent | Full: searches / fetches / turns | Quick: searches / fetches / turns | Quick scope |
|---|---|---|---|
| competitor scout | 20 / 30 / 50 | 6 / 10 / 12 | Reuse the last list; check for new entrants only |
| content analyst | 25 / 50 / 50 | 10 / 20 / 20 | Top 3–5 competitors, at least one per segment; changes since baseline |
| ads analyst | 15 / 40 / 50 | 6 / 15 / 15 | Top 3–5 competitors, at least one per segment; changes since baseline |
| market researcher | 25 / 40 / 50 | 10 / 15 / 18 | Focus terms for this campaign; benchmarks only if older than 6 months |
| brand auditor | 15 / 40 / 50 | 5 / 12 / 12 | Changes since the brand file's last update |
| strategist | – / – / 20 | – / – / 20 | Same job |
| challenger | – / – / 10 | – / – / 10 | Same job; this run's files only |
| copywriter | – / – / 20 | – / – / 20 | Same job |
| verifier | – / 15 / 20 | – / 10 / 20 | Claim trace in full; research spot-check 3 claims instead of 5 |
| media planner | 10 / 15 / 35 | 4 / 6 / 35 | Platform rules re-checked only if last check is over 30 days old |
| simulator | – / – / 35 | – / – / 35 | 2 options instead of 3 |
| monitor | – / – / 50 | – / – / 20 | Same job; writes its JSON first |

## Simulation runs

| Level | Runs per option (`cl-simulate --runs`) |
|---|---|
| Quick run | 2,000 |
| Full run | 5,000 |

The coordinator puts the number in the simulator's and the monitor's brief; both pass the same `--runs`, so the day-by-day play-out matches the summary. At Setup the user can type another number under Other on the run-size question (at least 1,000, the script's minimum); it is recorded as `setup.sim_runs`. **Check:** after the simulator and the monitor, the coordinator reads `meta.runs` in their raw output files; if it differs from the level's number (or `setup.sim_runs`), the step is run again with the right `--runs`.

Research caps are set to let research be done properly; cut them only in quick runs, never below what the job needs. Agents stop early when the question is answered.

## Time limits: machine time only

Machine time is agent and script run time, not time spent waiting for the user at a checkpoint. The coordinator adds each step's run time to `state.json` → `elapsed` when the step finishes and shows elapsed against the limit at every checkpoint.

| Level | Machine time limit | Verifier rework rounds (`verify_rounds`) |
|---|---|---|
| Quick run | target 35 minutes | one, always; anything still open after it goes to checkpoint 3 |
| Full run | target 60 minutes | two, always; anything still open after them goes to checkpoint 3 |

The target is measured from past runs (quick runs with reuse took 28–35 minutes; a new company's first run 59). It is a target, not a cut-off: past it, the coordinator says so at the next checkpoint, but no step is stopped before it has read its inputs, and verifier rework rounds always run.
