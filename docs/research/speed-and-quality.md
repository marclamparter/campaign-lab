# Speed and quality: the xAI full run (proposal)

The xAI / Grok Bot run (lead gen, mixed, full, 1.2.0-dev.3, 2026-12-04, rating 3) was meant to take 32 minutes. This note measures where the time went, ranks the causes by minutes, and plans the 24 fixes the owner asked for, plus the issues found on the way.

**Status (2026-12-05): approved and built on `plan-balancing` as 1.2.0-dev.4, rules V93–V120** (section 8). Not released; the final real test run measures the times.

Goal: **Quick under 30 minutes, Full under 60**, with better plans. A simulator: quick, open-minded, not over-strict.

## 0. In one minute

- **The run took about 105 minutes of machine time, not 139.** `state.json` says 139 (8,351 s) because the coordinator typed every pass's seconds by hand. The real clock (session transcripts, user waits taken out) says **105 min** of machine time and 42 min of waiting at Setup and the checkpoints, 148 min in all. Example: the strategist's "830 s no-op retry" took **70 s** by its own timestamps. Fix 24 (times stamped by code) is the first thing to build, because every other number depends on it.
- **Five causes explain about 70 of the 105 minutes:**
  1. **The agents write too much.** Most agent time is the model writing, not research: step JSONs of 20–40 KB where the format asks for about 6 KB, every step written again as markdown, and narrow passes that make 15–35 small edits to both files. Writing 04-market.json alone took 4.5 minutes. **About 20 min.**
  2. **The coordinator works alone on the critical path for about 29 minutes:** Setup, long briefs, ad hoc checks, extra simulations, the recommendation. **About 15 min avoidable.**
  3. **The content analyst ran eight Wayback teardowns one after another: 14 of its 17 minutes.** Not on your list. **About 6 min of the critical path.**
  4. **The media planner** read the raw simulation file 15 times, ran out of turns before writing its files, then needed a repair pass and a second repair pass after a coordinator briefing error. Then the coordinator ran its own X-only test. **About 14 min.**
  5. **Checkpoint changes cascaded into narrow passes** (three after checkpoint 3, three at checkpoint 2), mostly because LinkedIn's weak volume showed up only at step 8. **About 10 min.**
- **With the fixes below: Full about 50–55 min, Quick about 25–29 min** (section 5). Both are estimates until the final test run measures them with code-stamped times.

## 1. How this was measured

- **Sources:** the run folder (`state.json`, every step file, `raw/`), `learnings.md`, `companies/xai/`, and the Claude Code transcripts of the run: the coordinator (`bd033cc8…jsonl`, 900 events) and its 14 agent transcripts (`subagents/`). The "Content and Updates" session (`ee3bf85a…`) was read for the Setup question order.
- **Machine time:** from `/campaign-lab:run` (17:45:20) to the rating question (20:13:05) is 147.8 min. Taking out every wait for the user (each AskUserQuestion until its answer, each chat message from the user after the coordinator stopped), counted once where they overlap, leaves **105.4 min**.
- **Per agent:** first to last event of each transcript, split into active stretches (a gap over 150 s is a resume), and into model time (the model thinking and writing) and tool time (searches, fetches, scripts).
- **Turns:** distinct assistant messages per transcript. Models: from each message's `model` field.

### Where the 105 minutes went (critical path, real clock)

| Phase | Clock | Minutes | What ran |
|---|---|---|---|
| Setup (machine part) | 17:45–18:03 | 7.0 | Coordinator: read rules (2 min), company folder, holidays, product check, inputs, state.json. Plus 10.7 min of user time, not counted |
| Research waves 1+2 | 18:03–18:30 | 27.4 | Scout 7.8 → 2.2 min coordinator gap → content analyst 16.9 (the longest branch) |
| Checkpoint 1 prep | 18:30–18:32 | 1.6 | Coordinator |
| After checkpoint 1 | 18:40–18:43 | 3.1 | Inputs corrections, then a brand narrow pass **before** the strategist started |
| Strategist | 18:43–18:57 | 13.7 | 12.4 min, stopped at its 20-turn limit fixing `[S#]` citations; 1.3 min check and no-op retry |
| Challenger + balances + checkpoint 2 prep | 18:57–19:08 | 10.5 | Challenger 6.8; coordinator 3.7 (balances, the capacity range crash, overwrote two challenger files) |
| Inside checkpoint 2 | 19:15–19:31 | 7.9 | Your third funnel (strategist 4 min, asked by you), the gating question again, ring-fence balances |
| Copy ∥ media plan → checkpoint 3 | 19:31–19:54 | 23.1 | Media planner 11.3 (turn limit, no step files) → 1 → repair 6.2 → coordinator's X-only simulation 3.7 → checkpoint 3 prep. Copy 8.5 and verifier 3.4 ran beside it |
| After checkpoint 3 | 20:02–20:13 | 11.1 | Three narrow passes (media plan 6.2, with a 4-option error and a second fix), `cl-simfiles`, recommendation by the coordinator 3.5 |
| **Total** | | **105.4** | |

### Per agent

| Agent | Model | Active min | Model / tools min | Turns (limit) | Searches / fetches | Notes |
|---|---|---|---|---|---|---|
| Competitor scout | Sonnet 5 | 7.8 | 6.7 / 2.1 | 20 (50) | 15 / 1 | 3 memory files written |
| Market researcher | Sonnet 5 | 11.7 (16.2 wall) | 9.8 / 4.1 | 34 (50) | 22 / 9 | 95k output tokens; 4.5 min writing 04-market.json in one go; 04-market.json written 4 times; 3 memory files |
| Brand auditor | Sonnet 5 | 9.1 (11.6 wall) | 7.5 / 2.2 | 38 (50) | 3 / 11 + Chrome 22 | ~4 min writing brand.md; + RV5 pass 1.3, + naming pass 1.3 |
| Content analyst | Sonnet 5 | **16.9** | 9.1 / **17.0** | 22 (50) | 7 / 6 | **Bash 15 min: `cl-teardown hero` ×6 and `sitemap-growth` ×2, each 30–170 s, one after another** |
| Ads analyst | Sonnet 5 | 10.4 | 8.8 / 2.9 | 37 (50) | 2 / Chrome 57 | LinkedIn library unreadable for all six |
| Strategist | Opus 5 | 13.8 + 10.9 | 12.7 / 0.2 | 22 (20) + 75 | – | Hit its limit; later passes made 66 edits (35 to the JSON, 31 to the md) |
| Challenger | Opus 5 | 8.6 | 7.5 / 0.1 | 13 (10) | – | Wrote capacity as a range; the balancer crashed on it |
| Copywriter | Opus 5 | 11.3 | 11.2 / 0.2 | 38 (20) | – | 3.4 min writing a 25 KB 07-copy.json; 21 edits after checkpoint 3; comparison pages skipped |
| Verifier | Haiku 4.5 | 3.9 | 3.6 / 0.6 | 13 (10) | – / 7 | Off the critical path; 4 pass, 0 fail |
| Media planner | Sonnet 5 | **21.8** | **19.3** / 1.2 | 79 (35) | 3 / 4 | 120k output tokens; **read 08-media-plan-sim.json 15 times in a row**; web lookups in its last turns; 08-sim-input.json written 11 times |
| Coordinator | Opus 5 | ~29 alone on the critical path | | 337 messages | 1 / 3 | 341k output tokens; 67 KB skill + 34k-token rules read at start; briefs of 4–6 KB each |

Retries and recovery passes: strategist 1 (no-op) + 3 checkpoint passes, challenger 1 (rewrite after the coordinator overwrote its files), media planner 1 repair + 2 checkpoint passes, copywriter 1 checkpoint pass + 1 after the dashboard build failed, brand auditor 2 narrow passes. Rework after a code check: strategist (citations), recommendation headline (151 characters), copy and verifier evidence after the dashboard build (07-F7 not in the evidence file).

## 2. Causes ranked by minutes lost

Minutes lost = critical-path minutes this run spent that a run with the fixes would not. Estimates, rounded.

| # | Cause | Min lost | Evidence | Fixes |
|---|---|---|---|---|
| C1 | **Output volume.** Step JSONs are 20–40 KB (format: about 6 KB); every step writes the same content again as markdown; narrow passes edit both files line by line. Model time is 85–98% of every non-research agent's time | ~20 | 04-market.json 34 KB, 06-strategy.json 40 KB, 08-media-plan.json 33 KB; strategist 66 edits; copywriter 21; media planner 36 | 5, X1, X2 |
| C2 | **Coordinator alone on the critical path** (~29 min): 7 min Setup, 1–2 min per hand-off writing long briefs, ad hoc Python checks, the X-only simulation, the recommendation written by hand, timings typed by hand | ~15 | Transcript gaps between agent ends and next launches (e.g. 2.2 min before wave 2) | 7, 18, 24, X3, X4 |
| C3 | **Media planner**: 15 reads of the raw simulation output, web lookups in its last turns, turn limit with no step files, repair pass, 4-option brief error, second fix | ~14 | 19:31–19:54 and 20:02–20:09 | 2, 3, 4, 7, 17, X5 |
| C4 | **Checkpoint cascades**: LinkedIn's 30% buys ~6 enquiries, found only at step 8, so checkpoint 3 dropped it and three agents rewrote their files; at checkpoint 2 a third funnel and gating were asked again | ~10 | Checkpoint 3 answer; narrow passes 20:02–20:09 | 11, 13, 15, 23, X1 |
| C5 | **Content analyst's serial teardowns**: 8 Wayback calls, 14 min, one after another, on the longest research branch | ~6 (14 agent-min) | `cl-teardown hero` 30–170 s each | 2, 6, X6 |
| C6 | **Strategist turn limit** on markdown citations, then a no-op retry | ~3 | Stopped at 20 turns; retry found nothing | 3, 5 |
| C7 | **Challenger range crash and overwritten files** | ~2 | `capacity.spend` {low, high}; `balance_input` read as content | 7, 17 |
| C8 | **Hidden extra work**: 9 memory files, the RV5 competitor-line pass, the brand naming pass run before the strategist instead of beside it | ~3 | scout, market, brand, challenger memory writes; 18:42–18:43 | 6 |
| C9 | **Setup friction**: screen 2 cancelled and re-asked, budget typed as 300,000, product typed free | (user time, ~4 min) | 17:49–17:56, 18:01 | 19, 21, 22 |
| C10 | **Preloaded skills on every start and resume**: the strategist gets ~100 KB of borrowed skills (ads, content strategy, social, simulation) on each of its four passes; the copywriter ~70 KB | ~2 | Transcripts, `<command-name>` blocks per resume | 6, X7 |
| | **Total** | **~75** | | |

What the owner's list assumed and the data shows otherwise:
- **"14 min wasted confirming a done file" (fix 3):** the pass took about 70 s. The 830 s was a bookkeeping error. Fix 3 is still right (cheap), but it saves ~1 min; fix 24 is what stops wrong numbers like this.
- **"Research on Sonnet" (fix 1):** all five research agents already ran on Sonnet 5. What remains of fix 1: the copywriter moves from Opus to Sonnet (off the critical path, ~3 min of its own time), and the coordinator's model, see X4.
- **"Media planner ran out of turns on lookups" (fix 4):** partly. It spent 15 turns paging the simulation output and 7 on lookups at the end. Fixes 4 and X5 together.

## 3. The 24 fixes: plan

Each fix is made permanent the usual way: a rule in `rules.md` (new IDs from V93), the agent or skill text, a code check (`cl-check-step` or the script), and a test. "Min" is the expected saving on a full run's critical path (overlaps between fixes are taken out in section 5).

### Speed

**1. Models: Opus only for strategist and challenger.** Copywriter → Sonnet; research and media planner stay Sonnet; verifier stays Haiku. *Permanent:* agent frontmatter; rules.md "Models and token use"; test: every agent's `model` matches a table in the test. *Min:* ~1 (copy is off the critical path; it frees ~3 min for post-checkpoint-3 passes).

**2. Time budget per agent; it hands in what it has.** Each brief gets "Budget: N minutes, M turns. Write your JSON by turn M−6." New command `cl-time <run> left <step>` prints minutes used and left, from the code-stamped start (fix 24); agents call it every ~8 turns and, at 80%, stop researching and write. Budgets (full / quick): scout 5/3, market 10/5, brand 8/4, content 10/5, ads 8/4, strategist 8/7, challenger 4/3, copywriter 6/5, media planner 9/7. Partial with a `gaps` line is a valid hand-in, never a retry. *Permanent:* effort-levels.md budgets table; `cl-time` with a test; `cl-check-step` warns (not fails) when a step is over budget. *Min:* ~5.

**3. Turn limit hit: code checks the files first.** New `cl-check-step <run> <step> done`: files present, check passing, required fields filled → exit 0 "done, no retry", else the exact missing fields. The coordinator retries only with that list. *Permanent:* run skill Ground rules; test: a complete step after a cut-off reports done. *Min:* ~1 here, more on runs where the limit lands earlier.

**4. Write-up passes never search the web.** A narrow, repair or checkpoint pass has no web budget ("Budget: 0 searches, 0 fetches"), and the last 6 turns of any pass are for writing. The guard (`guard_write.py`) blocks WebSearch and WebFetch for an agent whose state step is in a `narrow`/`retry`/`checkpoint` pass. *Permanent:* guard rule + test. *Min:* ~2.

**5. Length and format up front, so nothing is written twice.** The brief's Output part gives the size budget per file (JSON about 6 KB, `data` only what the next step reads; evidence file no cap). `cl-check-step` warns over 10 KB and fails over 20 KB. Together with X1 (markdown rendered by code), each agent writes once. *Permanent:* output-format.md; check + test. *Min:* ~8 (part of C1).

**6. Cut hidden extra work.** Agent memory writes only at wrap-up and only when the coordinator names a lesson (frontmatter `memory: project` stays for reading). The RV5 competitor line moves into the brand auditor's own wave-2 pass when step 1 is ready (no separate agent start). Brand narrow passes after checkpoint 1 run beside the strategist, not before it. Teardowns: see X6. Preloaded skills trimmed to the ones each agent uses (X7). *Permanent:* agent files, run skill, guard blocks memory writes outside wrap-up; tests. *Min:* ~4.

**7. Coordinator briefs: no over-specifying of files it doesn't own.** Briefs name the goal, inputs and decisions, never another agent's file contents or structure. Any brief that asks for a `cl-simulate` input states the script's limits (from `cl-simulate --limits`, printed by code). The guard blocks the main session from writing an agent's step files (it may write `state.json`, `inputs.md`, `learnings.md`, `ideas.md`, `10-recommendation.*` and `raw/coord-*`). *Permanent:* run skill; guard for the coordinator + test. *Min:* ~3.

### Guardrails (one sorted list)

**8. Sort every rule: HARD or SOFT.** HARD stops the run only for: illegal (ad law, GDPR, a secret in a file), an invented fact (a number or claim with no source), plain nonsense (broken JSON, wrong company, € mixed with $ without a rate, a simulation input it can't run). Everything else is SOFT: a flag with one plain line for the human, and the run keeps going. One table, `reference/checks.md`, lists every `cl-check-step` condition (46 today) with HARD/SOFT and its line for people; `check_step.py` reads its level from that table, so they can't drift. SOFT flags print as `flag:` lines, collect in `state.json` → `flags`, show at the next checkpoint and on the dashboard. *Permanent:* the table, the code reading it, a test that every check has a level and a plain line, and that a SOFT flag never exits 1. *Quality:* fewer stops and rewrites. *Min:* ~3.

First sort (the full table comes with the build):

| Stays HARD | Becomes SOFT |
|---|---|
| Invalid JSON, wrong company/product/mode/step | Headline over 140 characters (shortened by code) |
| A tagged fact whose words are not in its source (V85) | An untagged number, superlative or competitor name in copy (→ flag "check before it runs") |
| A copy claim with no source at all; "guaranteed"/"free" when untrue | Story fields without `based_on` (V84) |
| € and $ mixed without a dated rate (V23) | Media plan without `input_checks` (V89) |
| Awareness step with MQL fields (B8) | Missing `plan_implications`, `seo`, learning budget |
| A simulation input the script can't run | Plan under 70% without `blocked` (V79): shown, not stopped |
| A secret or personal data in a run file | Missing `evidence.json` entries; source IDs in the md |
| | `vs_cheaper` missing on a Google/LinkedIn pick (V33) |

**9. The company's own published claims are usable as is.** A proof point read on the company's own page (brand auditor, `observed`, with URL and date) is quoted and tagged without a checkpoint question. Only a claim about a competitor, or a figure with no page, goes to "to confirm". *Permanent:* rule; the copy check accepts `{P#}` with `source_kind: company_page`; checkpoint 2/3 wording never lists them; test. *Quality:* the "94% of tickets solved" line goes through without a question.

**10. Copy is creative; the copywriter always drafts.** Copy is an example with an angle, keywords and one CTA. Every piece the strategy names gets a draft (ads, landing page, comparison pages, titles and metas); a missing fact is written as `[NEED: …]` in place, never a skipped piece. The copywriter may look up basic public facts (a competitor's published price or feature list, one fetch each, at most 5), tagged like research. *Permanent:* copywriter file (gets WebFetch), rule; check: every piece in `06-strategy.json` → copy pieces has a draft in `07-copy.json` (HARD only if missing entirely); test with a comparison page. *Quality:* comparison pages get drafted.

### Quality

**11. Channel list from the chosen audience, scored fairly.** The market researcher scores every candidate for the audience: search, LinkedIn, X, Meta, YouTube, Reddit, newsletters, communities (Slack/Discord groups, forums), review sites (G2, Capterra), niche publishers and podcasts. One table per channel: audience fit, cost per result with unit, capacity (V80), and confidence; a channel with thin data gets a low confidence, not a low score. The strategist's balance input carries every channel scoring above a bar, and the balance shows each channel's expected results at its share; a channel buying under the floor (e.g. 15–20 results, playbook §6) is flagged "buys too few results" at checkpoint 2, before approval. *Permanent:* market researcher + strategist files, playbook §6, `cl-simulate --balance` reports results per channel and flags under-floor channels; check: ≥8 channel types scored; test. *Quality:* LinkedIn's ~6 enquiries for €8,100 shows at checkpoint 2. *Min:* ~6 (C4).

**12. Research covers the audience the strategy targets.** Setup's region and product go to research as now; the strategist names the audience's role, and `cl-check-step` checks that role (or a close match) is in `04-market.json` → `buyer_language` and that competitors include ones selling to that audience. If not, the coordinator starts one narrow market-researcher pass (budget 4 min, buyer language and 2–3 competitors for that role) beside the challenger, before checkpoint 2. *Permanent:* rule, check (SOFT flag + the narrow pass), test. *Quality:* this run's support-leader audience had no buyer voice and no support-bot competitors (Intercom Fin, Zendesk AI, Ada, Sierra, Decagon were never looked at). *Min:* −3 (adds a pass, beside the challenger).

**13. Offer: test funnel shapes by default.** The strategist's balance input has three funnels by default: gated demo, open page then trial/demo request, self-serve trial (where the product has one). Assets that don't exist are allowed, marked "to create". New offer formats `demo` and `trial` (C1 list, the simulator's funnel). Checkpoint 2 shows the funnels with their chance and volume instead of a separate gating question. *Permanent:* strategist file, `questions.json` (gating question replaced by the funnel choice), `cl-simulate` funnel presets, check + test. *Quality:* your third funnel request becomes the default. *Min:* ~4 (no extra funnel pass inside checkpoint 2).

**14. A failed source check re-sources and re-simulates.** When the media planner's input check (V89) finds a source that doesn't say what the input uses, it replaces the input with a sourced value (or a wider range labelled assumption) and re-runs the simulation in the same pass. *Permanent:* media planner file; check: an `input_checks` row marked `failed` needs a `resourced` value and a newer simulation file; test.

**15. Budget options must differ in what matters.** Two options count as different only if they differ in channel set, budget (≥20%) or duration (≥25%). If they don't, show one option. *Permanent:* `cl-simfiles` / media planner check (SOFT flag + drop the duplicate), test. *Quality:* checkpoint 3 shows a real choice.

**16. The paid result is THE result.** In a mixed run, the headline, card, checkpoint and recommendation show the paid result; the organic and combined figures sit in their own clearly labelled line ("Organic forecast, 12 months, unconfirmed"). *Permanent:* `sim_files.py`, `build_dashboard.py`, recommendation template; test: a mixed run's headline cites the paid chance. *Quality:* no more "100% chance under €180" from a figure three-quarters organic.

**17. The balancer accepts ranges.** `capacity.spend` (and any lever) may be a number or `{low, high}`; the balance uses the low end as the cap and reports the range. One-channel options may be a plain block or a one-item mix. *Permanent:* `simulate.py` + test (the crash input from this run). *Min:* ~1.

**18. The coordinator runs cl-check-step after every copy pass.** Including narrow and checkpoint passes; the dashboard build's copy checks (key finding in evidence) move into `cl-check-step` so they fail at the step, not at wrap-up. *Permanent:* run skill, check, test.

### Setup and UX

**19. Order: run size + company, then product (+ region), then campaign type etc.** Screen 2 becomes product and region; the product options are the real product lines read from the company's site (one fetch by code or by the coordinator: the product check V32 moves here), plus "All product lines". *Permanent:* `questions.json` order, run skill, test (screen order and product options from the site).

**20. Lead gen: ask right away what counts as a lead / MQL.** For lead gen and conversion, the campaign-type screen adds "What counts as a lead, and as an MQL?" with two suggestions from the product (e.g. demo request; trial sign-up) and Other. Checkpoint 1 fails (HARD, plain nonsense) if inputs §1 still holds template text. *Permanent:* `questions.json`, check + test.

**21. Currency on the budget screen.** "Currency: $ (default for the US and dollar markets) / € (default elsewhere) / Other". The run converts with one dated rate (V23) and shows money in the chosen currency. *Permanent:* `questions.json`, state `setup.currency`, builder, test.

**22. "Change an earlier answer" everywhere; Esc and questions anytime.** Every Setup screen and checkpoint question gets the option "Change an earlier answer" (it lists the earlier answers and re-asks the one picked). README and every checkpoint say once: "You can press Esc or ask a question at any time." *Permanent:* `questions.json`, `test_questions.py`, README test.

**23. Every warning gets one plain line.** Each flag and warning at a checkpoint: what it means, and what to answer ("LinkedIn buys about 6 enquiries for €8,100. Answer 'drop LinkedIn' or 'keep it as a probe'."). The line comes from the check table (fix 8). *Permanent:* check table field `plain`, `cl-check-step <run> checkpoint` fails a warning without one, test.

### Timing

**24. Times stamped by code; waits never count; total on the dashboard.** New `cl-time <run> start|end <step> [--why …]` writes `passes` from the system clock; `cl-time <run> ask|answer <checkpoint>` marks waits; `elapsed` is computed by the script, never written by hand. `cl-check-step` fails a pass whose seconds differ from its timestamps, and any `elapsed` not from `cl-time`. The dashboard shows "Machine time 52 min (target 60)". *Permanent:* script + guard (the main session may not write `elapsed` or `passes` in state.json), test (a hand-written pass fails), builder test. *Min:* ~2 (no hand bookkeeping), and correct numbers.

## 4. Issues not on the list

| # | Issue | Evidence | Proposed fix | Min |
|---|---|---|---|---|
| X1 | **Markdown written by agents duplicates the JSON.** Every edit is made twice; narrow passes edit 20–35 lines | Strategist 31 md edits, media planner 9 md writes | Agents write JSON + evidence only; `cl-render <run> <step>` writes the `.md` from them (the dashboard already reads the JSON). Keeps the readable file, halves writing | ~8 |
| X2 | **The 1–2k-token JSON rule is not checked** | Step JSONs 20–40 KB | Fix 5's size check | (in 5) |
| X3 | **The recommendation is written by hand by the coordinator** (3.5 min, then a headline fix) | 20:09–20:13 | `cl-recommend <run>` fills `10-recommendation.*` from steps 6–9 and the checkpoint answers; the coordinator writes only "why this option" and the to-confirm order | ~2 |
| X4 | **The coordinator runs on the session's model (Opus) and reads 67 KB of skill + 34k tokens of rules first** | 341k output tokens, ~29 min alone | Split `skills/run/SKILL.md`: a short core (order, checkpoints, briefs) and reference parts read only when needed; rules.md read in parts. To check: whether a skill can set its own model; if so, try Sonnet for the coordinator in the test run | ~5 |
| X5 | **The media planner pages the raw simulation output** (15 reads) | 19:39–19:41 | `cl-simulate` prints a compact summary (per option: P10/P50/P90, chance, 70% level, top 3 sensitivities, results per channel); agents read only that | ~3 |
| X6 | **Content analyst teardowns run one by one, 14 min** | 8 `cl-teardown` calls, 30–170 s | `cl-teardown` takes several domains and runs them in parallel with a 60 s timeout each; full runs: top 3 competitors only; quick runs: none (reuse) | ~6 |
| X7 | **Borrowed skills re-injected on every pass** (~100 KB for the strategist) | Resume messages | Preload only what the agent uses (strategist: campaign-simulation; copywriter: copywriting; media planner: none, it uses the simulation skill text in its file) | ~2 |
| X8 | **The challenger's turn limit is 10 but it used 13; the media planner has no Edit tool in its list but made 36 edits** | Transcripts vs frontmatter | Check how Claude Code applies `tools` and `maxTurns` to plugin agents; align the files and the rules with what is enforced | – |
| X9 | **Checkpoints showed "73 of 32 min", "121 of 32 min"** from the wrong sum | Checkpoint 2 and 3 text | Fix 24; checkpoints show the code's number | – |
| X10 | **The 25/32 estimates left out the coordinator** and assumed 9–13 min of research | `run-review.md` §4 | Re-base on this run's measured numbers; keep "estimated" until the test run | – |
| X11 | **The content analyst's Bash calls were blocked** (pipes, `--help`) and one call was refused by the auto-mode classifier | 3 blocked calls | Agent file shows the exact `cl-teardown` forms; `cl-teardown --help` allowed by the guard | <1 |
| X12 | **Brand auditor and market researcher wrote memory** that later runs don't read in a structured way | 9 memory files | Covered by fix 6 | (in 6) |

## 5. Expected run time after the fixes

Estimates from the measured times above, with the fixes' savings taken out once (not added twice).

| Phase | This run | Full, after | Quick, after | Main fixes |
|---|---|---|---|---|
| Setup (machine) | 7.0 | 3 | 2 | 19, X4, product read by code |
| Research | 27.4 | 14 (scout 4 → content 9; market 10 beside) | 5 (reuse) | 2, 5, 6, X1, X6 |
| Checkpoint 1 prep and after | 4.7 | 2 | 1.5 | 6, 24 |
| Strategist | 13.7 | 8 | 7 | 2, 5, 13, X1 |
| Challenger + audience pass + checkpoint 2 prep | 10.5 | 6 | 5 | 7, 12, 17 |
| Inside checkpoint 2 | 7.9 | 1 (funnels already balanced) | 1 | 13 |
| Copy ∥ media plan → checkpoint 3 | 23.1 | 11 | 8 | 1, 2, 4, 11, 15, X5 |
| After checkpoint 3 | 11.1 | 5 (passes edit JSON only; recommendation by code) | 4 | 3, 7, 16, X1, X3 |
| **Total** | **105.4** | **about 50 (45–58)** | **about 28 (25–32)** | |

Quick is the tighter one: it reaches under 30 only if research reuse works (a recent run or watch exists) and the coordinator's own time drops as planned. If the test run shows Quick above 30, the next lever is the coordinator's model (X4).

The test that measures it: one real run with the code-stamped times (fix 24), then `cl-time <run> report`. A full run is the right test for this company (xAI now has a run, so a quick run would also be possible and measures the Quick target).

## 6. Build order

1. **Fix 24 first** (timing by code), so the test run's numbers are real.
2. **Output and coordinator:** 5, X1, X3, X5, 7, 3, 4, 2, 6, X6, X7, 1.
3. **Guardrails:** 8 (the check table), then 9, 10, 18, 23.
4. **Quality:** 11, 12, 13, 14, 15, 16, 17.
5. **Setup:** 19, 20, 21, 22.
6. Full suite, validate, re-run the shipped examples' checks, update estimates in effort-levels.md, Setup, README and rules.md.
7. **One real test run**, measured. Then release 1.2.0 on the owner's yes.

Parked, not built: the Architecture grouped by phase (Research, Strategy and channel mix, Media planning, Creative, Results).

## 7. Open questions, with suggested answers

1. **Coordinator model (X4).** Try Sonnet for the coordinator in the test run if the skill can set its model? *Suggested:* yes, only if the platform supports it; otherwise keep Opus and rely on the shorter skill.
2. **Markdown by code (X1).** The `.md` files become rendered from the JSON and evidence, so they read more like reports than essays. *Suggested:* yes; the dashboard never read the markdown for numbers.
3. **Teardowns (X6).** Keep the homepage and sitemap history at all in full runs? *Suggested:* top 3 competitors, in parallel, 60 s each; it fed one finding in this run.
4. **Hard vs soft (fix 8).** Is "a plan under 70%" soft (shown, run continues)? *Suggested:* yes; the 70% bar stays the target, the checkpoint shows the gap and the choices.
5. **Comparison pages (fix 10).** The copywriter may fetch a competitor's own pricing or docs page (at most 5 fetches). *Suggested:* yes, tagged like research, competitor claims go to "to confirm" as a soft flag.

## 8. As built (1.2.0-dev.4)

Owner's yes on 2026-12-04, with the purpose now at the top of `CLAUDE.md`, the run skill and `rules.md`, and six conditions. Built as rules V93–V120 (`rules.md`, "The focused run (1.2)"); tests `tests/test_focus.py`, `tests/test_sim_focus.py`, `tests/test_render.py`.

| Fix | Built as |
|---|---|
| 24 Times by code | `cl-time` (`scripts/timing.py`) and hooks (UserPromptSubmit, Stop, AskUserQuestion) write `<run>/timing.json`; the guard blocks typed times; checkpoints and the dashboard show machine time (V93) |
| 1 Models | Opus for strategist and challenger only; copywriter Sonnet; verifier Haiku; the run skill sets `model: sonnet` for the turn it starts (a skill's model holds only for that turn, so the test run starts Claude Code with `--model sonnet`) (V118) |
| 2 Time budgets | Minutes per agent and level in `effort-levels.md` and `timing.py`; `cl-time <run> left <step>`; at 80% the guard closes web lookups and teardowns (V94) |
| 3 Done check | `cl-check-step <run> <step> done` before any retry (V95) |
| 4 No web in write-up passes | The guard closes web tools in narrow, retry and checkpoint passes (V95) |
| 5, X1, X2 Write once | JSON and evidence only, about 6 KB (flag over 8 KB, sent back over 16 KB); the report is rendered by `scripts/render.py` and the dashboard (V96) |
| 6, X6, X7 Hidden work | No memory writes; competitor line in the brand auditor's own pass; preloads trimmed; at most 2 homepage histories, never sitemap growth (V103) |
| 7 Briefs | About 1,500 characters, script limits from `cl-simulate --limits`; the guard blocks the coordinator's writes to agent files (V102) |
| 8 Hard and soft | `reference/checks.json`: every check's level and plain line; soft flags never retry (V104, V113) |
| 9, 10 Claims and copy | Company's own claims usable (V109); every listed piece drafted, `[NEED: …]` in place, up to 5 public fact lookups (V110) |
| 11 Channels | Every channel type scored for fit and confidence; fit 3+ goes into the balance; per-channel results and under-floor flags (V106, V98) |
| 12 Audience | Segments by buyer and job; buyer language for every buying role; a 4-minute audience pass beside the challenger (V107) |
| 13 Funnels | At least two funnel shapes balanced and shown side by side; `demo` and `trial` formats (V108) |
| 14 Re-source | A failed input check re-sources and re-simulates (V114) |
| 15, 16, 17 Options, paid result, ranges | `cl-simfiles` drops look-alike options and leads with the paid result; the balancer takes ranges (V100, V99, V97) |
| 18 Copy checks | After every copy pass; key findings checked at the step (V105) |
| 19–23 Setup and warnings | Company, then product from the site and region, then type; lead/MQL right away; currency; "Change an earlier answer"; plain lines (V112, V115–V117, V113) |
| Condition 6, fewer files | Run allow-list (`cl-check-step <run> files`, V111); unused skills `ads`, `ab-testing`, `content-strategy` and three `.gitkeep` files removed |
| X4 | Step 10, wrap-up, connections and resume moved to `skills/run/reference.md`, read when needed (V120) |

Not built: **X3** (a script that drafts the recommendation). `cl-simfiles` already writes every number; the coordinator copies them. Build it if the test run shows the recommendation still takes over 2 minutes.

Known limits: "Change an earlier answer" is on every question except the first (nothing comes before it) and the end-of-run rating; with four options per question, Conversion, "Main product(s)", 2-week duration and "Let research decide" for the mode moved under Other or a skip. The coordinator runs on Sonnet only when the session starts on Sonnet.
