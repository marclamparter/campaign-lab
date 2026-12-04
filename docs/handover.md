# Handover: where the work stands (2026-12-04)

For a new session picking this up. Read `CLAUDE.md` and `plugins/campaign-lab/reference/rules.md` first.

## Released

- **v1.1.8** is on main and tagged `campaign-lab--v1.1.8`. The Claude artifact "Campaign Lab v7" holds the same build (`docs/artifact.json`).

## Built on branch `plan-balancing` (1.2.0-dev.1), not released

The 70% rule (`docs/research/key-metric-targets.md`) and plan balancing (`docs/research/plan-balancing.md`, with the owner's two conditions: volume caps inside the balance, a source per rule) are built together. Not merged to main, not pushed, not released: **no release until the owner says yes.**

- `scripts/simulate.py`: `target_at_70` in every `ceiling_check`; `cl-simulate <input> --balance` (locks, capacity per channel, must-use, duration limits, the biggest unknown; picks the plan with the most results at 70% or more; derived targets rounded up; when locks rule 70% out, the smallest change per lock and at most three choices).
- Rules V78–V83 in `reference/rules.md`, each with its source; playbook §1 and §6; the strategist (runs the balance; hook allows `cl-simulate`), challenger (a balance input per bolder option, balanced by the coordinator), media planner (rebalance at step 8), simulator, market researcher (`capacity` per channel), the run skill (Setup "must use" question and locks, checkpoint 2 and 4 wording, `target_kept`), `questions.json`, the campaign-simulation skill.
- `cl-check-step` fails a new run's strategy (1.2.0-dev.1 on) without `data.balance`, or under 70% without `blocked`.
- Dashboard: the card's Confidence says "Won't be hit … 70% target: …" only for the owner's target (Setup or kept); a run-set target under 70% (old runs) shows its chance and 70% target, no label; the lab tables lost their "Passes at P50" columns.
- The shipped examples are not re-run: their stored `raw/08-sim-output.json` gained `target_at_70` only (stored inputs re-run with their own runs and seed; every stored chance reproduced exactly).
- Tests: `tests/test_balance.py` (the script on all three examples) and `tests/test_fresh_balance.py` (a fresh Quick run with a €900 target: balance, checkpoint 2 choices, keep vs take, the page).

## Next

1. The owner reviews the build (the final-card mockup for all three examples) and says yes or not.
2. **The leaner flow is approved (2026-12-04), not built.** `docs/research/run-review.md` (committed on this branch; the privacy test passes, and only the three shipped examples are named). Approved with option C for the verifier (section 3) and four conditions (top of the doc). The changes:
   - **L1:** the challenger checks the strategy's reasoning (message, hook, `*_why`) against its cited findings before checkpoint 2.
   - **L2:** working copy. Fact parts are quoted and tagged from a proof point or a research quote.
   - **L3:** a code check plus one independent Haiku pass, with no rounds. A fix is applied word for word.
   - **L3b:** the research spot-check moves to step 8, on the 3 most sensitive inputs.
   - **L4:** SEO is folded into the market researcher and the copywriter.
   - **L5:** copy runs beside step 8, gating moves to checkpoint 2, and checkpoints 3 and 4 merge.
   - **L6:** the simulator and monitor are folded into the media planner's `cl-simulate` call. `--daily` gains stop-rule days, the fatigue day and the day an A/B result can be called.
   - **L7:** research hands the balance a capacity per channel (already built here).
   - **L9:** coordinator time is recorded.

   Estimates: Quick 51 → about 25 minutes; Full about 60 → about 32.
3. **Build order (owner, 2026-12-04):**
   - The leaner flow is built **on this branch, in the session that built balancing**, and only after the owner's yes on the balancing build (item 1). Both change step 8 and `cl-simulate`.
   - Before release, its conditions:
     - minutes per step for every run, coordinator included, permanent, with a test;
     - one real Quick run, measured against the 25-minute estimate;
     - a Perplexity before/after with plan quality at least as good (same or higher chance at the target, same number of options, every number sourced).
4. **One release together: 1.2.0**, after the owner's yes on both. Release per `CLAUDE.md` (version, demo, screenshots, full suite, validate, artifact republish and read-back, tag, push).

## Standing rules to keep in mind

- Don't touch `docs/linkedin`.
- Every push to GitHub republishes the artifact in the same step (`CLAUDE.md`). If the republish fails, don't push.
- No claude.ai artifact link in the repo (V71).
- Test before every commit: `python3 tools/test_affected.py`.

## Not in the repo

- The research probe scripts behind the numbers in `plan-balancing.md`: they wrapped `simulate.ceiling_check` and are described in its method notes.
- The mockups (checkpoints, the balanced checkpoint 2, the final card for all three examples): shown to the owner as images.

To reproduce any number, rerun `scripts/simulate.py` on the example's `raw/08-sim-input.json` with the changed levers.
