# Why runs go past 60 minutes: the Perplexity run (proposal)

The Perplexity Search API run was a full run with a 60-minute target. It used **91 minutes** of machine time (`state.json` → `elapsed.machine_seconds` 5,510), not counting time waiting at checkpoints. This note looks at where that time went and proposes fixes. Nothing here is applied until it is approved (rules.md, Self-learning).

## Where the time went

`state.json` records each step's agent passes (`attempts`), but not how long each pass took. The file times can't be used, because copying the run reset them. So this analysis counts passes. A clean full run makes 13 agent passes (one per step); this run made **37**.

| Cause | Extra passes | Steps |
|---|---|---|
| Rename pass (the product had been retired, which research only found at checkpoint 1) | 5, plus the inputs and brand files | 01, 02, 03, 04, 05 |
| Verifier rounds: round 0, round 1, round 2, then a recheck after checkpoint 3 | 3 verifier and 3 copywriter passes | 07-verify, 07-copy |
| Research errors found by the verifier (a per-MQL figure used as per sign-up, € divided by $, a click-loss figure, an SEO meta range) | 2 market, 2 SEO, 2 strategy | 04, 06b, 06 |
| Checkpoint 2 replaced the channels (Google Search out; TLDR AI, Reddit and X in) and asked for gated vs ungated | 2 strategy, copy rework | 06, 07 |
| Checkpoint 3 changes (ungated, the guide's outline, hook B) | 1 copy pass, 1 verifier recheck | 07 |
| Checkpoint 4 moved X's €2,000 to Reddit, so the option was recomputed and simulated again | 1 media plan | 08 |
| The simulator hit its turn limit (no combined paid + organic run, several separate runs) | 1 narrow retry | 08-simulation |
| RV5 competitor-line pass (planned) | 1 | 05 |

**The rename pass counts.** At 5 to 7 extra passes, it was the largest single cause, and it happened before the first checkpoint, so every later step started late.

## What this change already removes

- **V32.** The product name is checked before research, so there is no rename pass.
- **V38 and V23.** Units on every cost benchmark, and one dated exchange rate checked in code, catch the research errors before the verifier does. Those errors were what sent 04, 06b and 06 back.
- **V33.** Channels come from the research, and a Google or LinkedIn pick must say why it beats the cheaper channels. That makes a channel swap at checkpoint 2 less likely.
- **V34.** Gated vs ungated is asked once, at checkpoint 3, instead of as a follow-up request.
- **V39.** One combined simulation replaces several separate runs, and the simulator has 35 turns, so there is no turn-limit retry.
- **V37.** The simulated ranges are known at checkpoint 4, so a change there needs a single simulation pass.

## Proposed (1 and 2 applied as V40 and V41; 3 and 4 not applied)

1. **A narrow second verifier round.** After round 1, the verifier rechecks only the claims that changed since its last pass, plus any fails it found, with at most 10 turns. Today every round rechecks all 70 to 80 claims. Research fails the verifier finds go to that research agent as a narrow pass that runs at the same time as the copywriter, so they no longer add a whole round.
2. **Time per pass in `state.json`.** Each pass would record `steps.<step>.passes: [{"started", "ended", "why": "first|rework|checkpoint|rename|retry"}]`. The next analysis can then measure minutes instead of counting passes, and every checkpoint's time line can name the step that ran long.
3. **A budget line at each checkpoint.** When the approved changes will start more than three agent passes, the checkpoint says how much time that is expected to add before the user answers. The user can then fold a change into the next step instead of reworking.
4. **Quick checks before the verifier.** `cl-check-step` already fails on units and currency (V23, V38). Extending it to headline and meta lengths and to "[NEED" placeholders in claims would catch errors in code, before a verifier round is spent on them.

Expected effect: the 24 extra passes come down to about 8. These are the checkpoint changes the user asks for, which no rule should prevent. With them, a run like this one would fit about 60 to 65 minutes.
