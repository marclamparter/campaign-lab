# Handover: where the work stands (2026-12-04)

For a new session picking this up. Read `CLAUDE.md` and `plugins/campaign-lab/reference/rules.md` first.

## Released

- **v1.1.8** is on main and tagged `campaign-lab--v1.1.8`. The Claude artifact "Campaign Lab v7" holds the same build (`docs/artifact.json`).

## Approved, not built

1. **The 70% rule.** `docs/research/key-metric-targets.md`, approved 2026-12-03 with one threshold and no bands. The owner said yes to all ten suggested answers except question 9, which reads:
   - the shipped examples are not re-run;
   - they show the new label from their stored data, e.g. Perplexity "Won't be hit at €1,333 (52%). 70% target: €1,992";
   - no example shows a silent 52%.

   The simulator outputs the 70% level as a field, with no wrapper.
2. **Plan balancing.** `docs/research/plan-balancing.md`, approved as a design 2026-12-04 with two conditions: channel shares are capped by real volume inside the balance, and every balancing rule cites its source. The five open questions were answered with the suggested answers. Balancing replaces most of the "won't be hit" labels in item 1: a plan is balanced to reach 70% before checkpoint 2.

## Next, in this order

1. **Review the whole run first (slimming).**
   - Where the time goes.
   - Make the copy and verifier steps lighter.
   - Start from `docs/run-time-analysis.md`: the Perplexity run used 91 minutes and 37 agent passes, against 13 for a clean run.
   - A proposal only; changes are applied after the owner's yes (rules.md, Self-learning).
2. **Then build everything together**: the slimming, item 1 and item 2. What the build includes:
   - `cl-simulate --balance`: the grid search, with a capacity per channel and its source, and the 70% level as a field (`target_at_70`).
   - The strategist (step 6), the challenger and the media planner (step 8) call it. A derived target is the plan's 70% level, rounded up.
   - The checkpoint 2 wording and the final card's Confidence line, as in the mockup described in `plan-balancing.md`, method 5.
   - Setup gets an optional "must use" channel answer on the budget screen.
   - Labels for the shipped examples, from their stored data (question 9 above).
   - Rules in the agent and skill files, each with its source.
   - A fresh Quick run end to end with a target that's too tight, kept as a permanent test, like `tests/test_fresh_run.py`.
   - A short before/after for the owner.
3. **No release until the owner says yes.**

## Standing rules to keep in mind

- Don't touch `docs/linkedin`.
- Every push to GitHub republishes the artifact in the same step (`CLAUDE.md`). If the republish fails, don't push.
- No claude.ai artifact link in the repo (V71).
- Test before every commit: `python3 tools/test_affected.py`.

## Not in the repo

- The research probe scripts behind the numbers in `plan-balancing.md`: they wrapped `simulate.ceiling_check` and are described in its method notes.
- The checkpoint mockups (Perplexity checkpoints 2 and 4, and the balanced checkpoint 2 for all three examples): they were shown to the owner as images.

To reproduce any number, rerun `scripts/simulate.py` on the example's `raw/08-sim-input.json` with the changed levers.
