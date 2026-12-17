# Campaign Lab — rules: Phase 3 — Simulation, recommendation and wrap-up

The coordinator reads it before the simulation files, the recommendation and the wrap-up. Rule IDs are the same as before the split (`rules.md`, Rule files).

## v1 fixes (2026-11-29)

From the first KUKA run. Each fix has a test in `tests/test_v1_fixes.py` (or the test named) that fails if it comes back.

- **B9. Cost per new visitor is simulated.** `cl-simulate` 1.5 gives P10/P50/P90 per run and, with a `cost_per_new_visitor` ceiling, the chance under it. Why: it was the awareness run's main target and could only be derived. Test: `tests/test_simulate.py` (`test_awareness_cost_per_new_visitor_is_simulated`).
- **B10. Files match what was approved.** The monitor writes `09-monitor.json` first; after an approve-with-changes that changes a step file's content, that agent updates its file in a narrow pass before the next step. Why: the monitor ran out of turns with no file, and the strategy file stayed out of date until the verifier flagged it.
- **F3. The monitor gets research-sized turns on full runs** (50, as the research agents). Why: three options and two channel parts did not fit in 20 turns.

## Perplexity run fixes (1.1)

From the Perplexity Search API run (2026-11-30, 91 min, rating 4). The builder, agents and scripts are fixed, never the run's own files (the run ships rebuilt, not rerun, as the third example). Tests: `tests/test_perplexity_fixes.py`, names starting with the ID.

- **V35. The rating comes first at wrap-up,** before any entry is written. Why: the wrap-up entry said "skipped" and the 4 came after it.

## A leaner run (1.2)

From the whole-run review (`docs/research/run-review.md`, approved with option C for the verifier): the quick Perplexity run took 51 minutes, 43% of it copy and verification, and every verifier round 0 failed. Each rule names its source; "design choice" where none was found.

- **V88. One simulation step, by code.** The media planner writes the final simulation input (`raw/08-sim-input.json`, every option it shows). After checkpoint 3 the coordinator runs `cl-simfiles <run> --chosen <id>`: `cl-simulate` with and without stop rules and day by day, then `08-simulation` and `09-monitor` (.json, .md, .evidence.json) in the shape the dashboard reads. A channel mix's day-by-day file carries each part's stop-rule days, fatigue days and A/B call day. *Source:* design choice; the simulator and monitor agents only ever read `cl-simulate` output (V37 already simulated at step 8). Why: step 8 simulated three times.

## The focused run (1.2): speed and quality

From the xAI full run (2026-12-04, 1.2.0-dev.3): 105 minutes of machine time against a 32-minute estimate (`docs/research/speed-and-quality.md`, measured from the session transcripts). The purpose above judges each rule; runs from 1.2.0-dev.4 on follow them. Tests: `tests/test_focus.py`, `tests/test_sim_focus.py`, `tests/test_render.py`.

- **V99. The paid result is the result.** In a mixed run the headline, checkpoint, card and recommendation show the paid part; organic and combined figures sit in their own labelled line. *Source:* "100% chance under €180" came from a figure three-quarters organic.

## The leaner run (1.2): from the Cohere run

From the Cohere full run (2026-12-05, 1.2.0-dev.6): 93.7 minutes of machine time without the Mac's sleep, against 60 for Full (`docs/handover.md`, measured from the session transcripts). The owner said yes to these fixes on 2026-12-06: efficiency, not more features. Numbers live in files written by code; judgement lives in agent files. Full keeps every check. Runs from 1.2.0-dev.7 on follow them. Tests: `tests/test_speed3.py`.

- **V145. The wrap-up starts by itself.** After the recommendation the coordinator goes straight on to the wrap-up's rating question; a Stop hook sends it back once if it ends its turn with the recommendation done and the wrap-up not. *Source:* the Harvey run waited 3 minutes for the owner to prompt the wrap-up. Owner's decision, 2026-12-06.
- **V163. The wrap-up opens the dashboard.** `cl-dashboard --open` (wrap-up step 7) opens `dashboard/preview.html` in the default browser (`open` on macOS, `xdg-open` on Linux, `start` on Windows) and prints a clickable `file://` link and "Your dashboard is open in your browser."; when opening fails, only the link. *Source:* owner's decision, 2026-12-07.

## Polarise run fixes (1.2.6)

From the Polarise run (2026-12-14). Tests: `tests/test_polarise_fixes.py`.

- **V174. A chosen key metric is estimated whenever it can be.** Awareness run with MQLs or cost per MQL chosen: Setup asks the lead question; the media planner records `data.visitor_to_mql` (sourced ranges) when research has them, else code uses the playbook default (§6); code estimates MQLs = new visitors × both rates and cost per MQL = budget ÷ MQLs, labelled "estimate" (V175, V176). Never fails a check; such a run may carry MQL fields. *Source:* the owner, 2026-12-14.

## The LangChain run fixes (1.2.9)

From the LangChain run (2026-12-17). Tests: `tests/test_results_file.py`, `tests/test_langchain_fixes.py`.

- **V182. One results file.** The final step's `cl-simfiles <run> --recommendation` writes `10-results.json` by code (every chosen metric with its range or labelled estimate, unit, currency and a confidence sentence, about a second); the dashboard's key metrics read only it, and builds it from the saved files for an older run. Never a stop. *Source:* the owner, 2026-12-17.
