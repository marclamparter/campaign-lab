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

## Built on top: the focused run (1.2.0-dev.4), not released

From the xAI full run (105 min of machine time against a 32-minute estimate): `docs/research/speed-and-quality.md` (analysis, plan and section 8, as built), rules V93–V120. The purpose now heads `CLAUDE.md`, the run skill and `rules.md`. Next: one final real Full run measured with `cl-time <run> report` (and a Quick run if time allows), then the owner's yes for 1.2.0.

## Next

1. The owner reviews the build (the final-card mockup for all three examples) and says yes or not.
2. **The leaner flow is built on this branch (1.2.0-dev.2), not released.** From `docs/research/run-review.md` (option C), rules V84–V92: the challenger checks the strategy's reasoning; working copy with facts quoted and tagged `{P7}` / `{04-F3}` and checked in code; one Haiku verifier pass, fixes applied word for word; copy beside the media plan, gating at checkpoint 2, checkpoints 3 and 4 merged; the media planner checks the sources of the top 3 inputs and writes the final simulation input; `cl-simfiles` writes `08-simulation` and `09-monitor` by code (the SEO, simulator and monitor agents are gone: 10 agents); SEO research in the market researcher; plan implications from the content and ads analysts; coordinator time recorded (`cl-check-step <run> timing`). Tests: `tests/test_lean.py`.
3. **Before release, the owner's conditions:**
   - minutes per step, coordinator included, with a test: done (V92, `tests/test_lean.py`);
   - a Perplexity before/after with plan quality at least as good: done (same 52.45% on the same plan, all 3 options simulated, every simulation number sourced in code);
   - **one real Quick run measured against the 25-minute estimate: not done yet.** It needs the owner at the checkpoints: start Claude Code with `--plugin-dir <repo>/plugins/campaign-lab` in a Campaign Lab project where the company already has a run, run a quick run, then `cl-check-step <run> timing`. The 25- and 50-minute times are marked "estimated" (Setup's run-size question, the README, `effort-levels.md`, `rules.md`, the Architecture's time line) until then; after the run, replace them with the measured time and drop "estimated" (the Architecture reads it from the `effort-levels.md` rows).
4. **One release together: 1.2.0**, after the owner's yes. Release per `CLAUDE.md` (version, demo, screenshots, full suite, validate, artifact republish and read-back, tag, push).

## Standing rules to keep in mind

- Don't touch `docs/linkedin`.
- Every push to GitHub republishes the artifact in the same step (`CLAUDE.md`). If the republish fails, don't push.
- No claude.ai artifact link in the repo (V71).
- Test before every commit: `python3 tools/test_affected.py`.

## Not in the repo

- The research probe scripts behind the numbers in `plan-balancing.md`: they wrapped `simulate.ceiling_check` and are described in its method notes.
- The mockups (checkpoints, the balanced checkpoint 2, the final card for all three examples): shown to the owner as images.

To reproduce any number, rerun `scripts/simulate.py` on the example's `raw/08-sim-input.json` with the changed levers.
