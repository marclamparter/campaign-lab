# Campaign Lab — rules: Phase 3 — Media plan and checkpoint 3

The coordinator reads it before the media plan and checkpoint 3. Rule IDs are the same as before the split (`rules.md`, Rule files).

## Perplexity run fixes (1.1)

From the Perplexity Search API run (2026-11-30, 91 min, rating 4). The builder, agents and scripts are fixed, never the run's own files (the run ships rebuilt, not rerun, as the third example). Tests: `tests/test_perplexity_fixes.py`, names starting with the ID.

- **V34. Gated or ungated is always asked at checkpoint 3,** with the copywriter's pick first as the recommendation (`questions.json` → `offer_gating`). Why: the user had to ask for it at checkpoint 2.
- **V37. Simulated ranges at checkpoint 4.** The media planner runs `cl-simulate` on its options (with and without stop rules) and checkpoint 4 shows P10–P90 and the chance under the ceiling; pass or fail never comes from a point estimate alone (checked). Why: the plan said fail (€1,430), the simulation said pass (€882, 67%).
- **V38. Every cost benchmark carries its unit** (per MQL, per lead, per sign-up, per click) and the source's definition; a row whose unit differs from the run's is a cross-check, never a model input (checked). Why: a per-MQL newsletter figure was used as cost per sign-up.
- **V39. Two or more paid channels plus organic in one result.** `cl-simulate` takes a mixed option whose `paid` block is a channel mix and reports each part and the combined result; the media planner has 45 turns (V124; was 35). Why: the run had no combined paid + organic figure and the simulator hit its turn limit.

## A leaner run (1.2)

From the whole-run review (`docs/research/run-review.md`, approved with option C for the verifier): the quick Perplexity run took 51 minutes, 43% of it copy and verification, and every verifier round 0 failed. Each rule names its source; "design choice" where none was found.

- **V89. The research check goes to the inputs the result depends on most.** The media planner opens the sources of the 3 assumptions its simulation ranks most sensitive and records the quote and date (`data.input_checks`); `cl-check-step` fails a plan without them. The verifier no longer spot-checks research at random. *Source:* value of information, measure the most uncertain input first ([Hubbard, ch. 5](https://www.oreilly.com/library/view/how-to-measure/9781118836446/c05.xhtml)). Why: the spot-check came after checkpoint 2 and on random claims.

## The focused run (1.2): speed and quality

From the xAI full run (2026-12-04, 1.2.0-dev.3): 105 minutes of machine time against a 32-minute estimate (`docs/research/speed-and-quality.md`, measured from the session transcripts). The purpose above judges each rule; runs from 1.2.0-dev.4 on follow them. Tests: `tests/test_focus.py`, `tests/test_sim_focus.py`, `tests/test_render.py`.

- **V114. A failed source check re-sources and re-simulates.** The media planner replaces the input with what the page supports (or a wider labelled range) and runs the simulation again in the same pass.

## The leaner run (1.2): from the Cohere run

From the Cohere full run (2026-12-05, 1.2.0-dev.6): 93.7 minutes of machine time without the Mac's sleep, against 60 for Full (`docs/handover.md`, measured from the session transcripts). The owner said yes to these fixes on 2026-12-06: efficiency, not more features. Numbers live in files written by code; judgement lives in agent files. Full keeps every check. Runs from 1.2.0-dev.7 on follow them. Tests: `tests/test_speed3.py`.

- **V128. The media planner starts from code's draft and writes only judgement.** `cl-plan <run>` drafts `raw/08-sim-input.json` (lean, the pick, stretch) from the strategy's balance; the planner edits it and writes stop rules, learning budgets, scale steps and the sources of the top 3 inputs (V89). Results, costs and assumptions live in the simulation input and the code-owned `08-simulation.json`. A budget move at checkpoint 3 runs as `cl-simulate --rebalance`; there is no agent pass. *Source:* the Cohere media plan, 26.6 minutes with a retry and a checkpoint pass that retyped the numbers.
- **V132. Checkpoint 3 shows the paid result that is simulated.** Its paid MQL P50 for the window (`cl-checkpoint`'s "Paid result" line) equals the chosen option's paid P50 in `08-simulation.json`; organic sits on its own line, "12-month forecast, not confirmed" (V99). `cl-check-step <run> 08-simulation` stops on a difference; after a `--rebalance` the new line is shown again. *Source:* the Cohere run showed about 90 MQLs at checkpoint 3 (paid plus organic) and 83 in the final simulation.
- **V136. The media planner looks up first; an unsourced change keeps the sourced value.** The planner records the sources of the top 3 inputs (V89) before it edits the `cl-plan` draft, so the 80% web cut-off can't skip them. An assumption changed from the balance input with no source (an empty or `assumption`-only source and no passed or re-sourced input check) is not a stop (V104): `cl-plan <run> --keep-sourced`, the planner's last command before its final simulation and run again by `cl-simfiles` before the final simulation, puts back the balance input's value (which carries the strategy's source) and records it in `raw/08-sim-input.json` → `kept_sourced`; `cl-check-step` flags each (soft). *Source:* Cohere replay 2026-12-06, Q2: every input check said "time budget closed web lookups" and inputs changed without sources.
- **V137. A channel's cost per result that moves more than 50% needs a checked source.** When a channel's cost per result in the media plan simulation (`raw/08-media-plan-sim.json`, the recommended option) and in the strategy balance's pick differ by more than 50% (the larger over the smaller) and no input check for that channel passed or re-sourced, `cl-check-step <run> 08-media-plan` flags it (soft). *Source:* Cohere replay 2026-12-06, Q3: Google $1,083 per MQL in the strategy, $612 in the media plan, no reason given; 50% is a design choice.
- **V143. Numbers that move between checkpoints 2 and 3 say why.** When the chosen plan's budget, result or cost per result moves more than 10% (design choice) from the balance picked at checkpoint 2, the media plan writes `data.changed_why` in one line and `cl-checkpoint <run> 3` prints "Changed since checkpoint 2: … Why: …". The check stops the media plan without it. *Source:* Harvey's checkpoint 2 showed about 75 MQLs at $333; checkpoint 3 showed 58 at $351 with no reason given. Owner's decision, 2026-12-06.

## The LangChain run fixes (1.2.9)

From the LangChain run (2026-12-17). Tests: `tests/test_results_file.py`, `tests/test_langchain_fixes.py`.

- **V183. An unverified swap never moves the plan.** A top-3 input re-sourced from a page not opened (a snippet) keeps the plan on its earlier, sourced range; the unverified result goes in `08-media-plan.json` → `data.upside`, and checkpoint 3 prints it beside the plan ("Upside, unverified (not planned on)"). Narrow unknown ranges in the challenger's balance inputs are widened by code too (V177). Never a stop. *Source:* the LangChain run, 69% to 91% on a search snippet; the owner, 2026-12-17.

## Planning defaults (1.2.10)

Tests: `tests/test_benchmarks.py`.

- **V191. Weak, disagreeing and mixed figures.** A tier-D or W default is labelled weak in the run, never stated as fact, and keeps a wide range: a single value or a range under 3x is widened on its cautious side (a cost higher, a rate lower), never narrower than its source. Where sources disagree (MQL-to-SQL: ICONIQ 30% vs Visionary 5–28%) both are carried and the range reaches the cautious end. Never mix bases: platform vs CRM leads, a wage vs a billing rate, open rates counted two ways; one option mixing lead bases is a soft flag. *Source:* the owner, 2026-12-17.
