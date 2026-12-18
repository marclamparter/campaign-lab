# Handover: where the work stands (2026-12-09)

For a new session picking this up with nothing else. Read `CLAUDE.md` and `plugins/campaign-lab/reference/rules.md` first. This file says where things stand, what is open and what to do next. The sections under "History" keep the details behind it.

## Start here

**Version and branch.** **1.2.11 is in progress** (2026-12-18, not released: one pop-up system, V196: a Recommendation "more" opens the big card, the pills under it (Only if, Fallback, Break-even, Confirm, Notes) open the small "+N more" box, always on top and in view, never moving the page; values stop at 3 lines; Notes became a pill; the options rows line up with "What would change the answer"; pop-up text for people (no file names, proof IDs, "[NEED"); "No fallback in this run"; "Ungated because the …"; a tag never wraps; a quieter install panel; after the owner's check: no internal piece name on copy cards, no "research decides" Objective tag, each pill only its own content, the install bar frosted and calmer, in its normal place under the Recommendation (a floating bar was tried and dropped), its main button pale green, the two header buttons a matching white pair, no gap above the Recommendation in a tall window. Waiting: the owner's third live check, then record and push). **Parked for 1.2.12 (mockup first):** the "Run in Claude Code" panel as polished as the Architecture view. **1.2.10 is released** (2026-12-17: planning defaults in the plugin, read first by the market researcher and media planner and filled by code into a run's unknown inputs, labelled and wide where weak, V190, V191; the owner learning loop, off by default, on in the work project, V192; the defaults page and the verified review table on GitHub Pages with CSV downloads, V193; the tagline "Simulate your campaign before you spend."; Inputs as tags, V194, V195; soft notes registered so they never stop a step). **1.2.9 is released** (2026-12-17: one results file the key metrics read, written by the final step and built for old runs, V182; dashboard fixes from LangChain: share of voice estimated (up front on PR-led runs), "69% chance of staying under $870", the run's currency in step lines, a plain-English Notes line on the card (three items, the rest behind more), option labels in the plan's channel names; an unverified swap shows beside the plan, never planned on, V183; several offers weighed, V184; copy a placeholder and a facts-and-claims-only verifier, V185; code joins the market briefs, agents may run their checks, a dashboard build never writes to a run, V186; the record step confirms unchanged pages, V187; the decisions rules split, V188; Setup asks channels right after the mode and the currency follows the region, V189; three benchmark rows fixed; LangChain LangSmith Platform added as the sixth example, frozen on 1.2.8). **1.2.8** (2026-12-14: the simulation-phase rules moved, unchanged, into `rules-copy.md`, `rules-plan.md` and `rules-simulation.md`, so the copy, plan and simulation steps each keep 5 KB of room under the 90 KB limit (V181); every run, Quick included, writes the English master copy first and each market version in the same copy pass, Quick copy budget 5 minutes, V180). **1.2.7** (2026-12-14, a small safe patch: a run's own dashboard folder is never deleted and run numbers never shift, a missing run is never shown with another run's data (V178); a narrow unknown range is widened by code, never a stop (V177); share of voice and MQLs are said "estimated"; English is the master copy, each market language an adapted version, V179). **1.2.6** (2026-12-14: the Polarise run fixes V165-V172: every chosen key metric on the page and loud dashboard failures, one user-requested research pass per agent at a checkpoint, no channel dropped for missing data with big outlets always weighed and a bigger option shown, proof notes beside the copy with local-language quotes from the brand auditor, share of voice offered for awareness and PR runs, the rules split per phase with `must-read.json`, passes closed when agents stop). **1.2.5** (2026-12-09: a test that every image a README links to is in the repository; releases push only main and the tag, `tools/push_release.py`). **1.2.4** (2026-12-09: the Architecture as one flow with categories on hover, Setup as checkpoint 0, V164; the regroup of commit 0478e8c reverted; any regroup now needs a mockup and the owner's yes). **1.2.3** (2026-12-07; patches: install by pasting one line into Claude Code, then a new session, V162; the wrap-up opens the dashboard, V163). **1.2.0** (same day): `plan-balancing` merged into main, tag `campaign-lab--v1.2.0`, the Claude artifact "Campaign Lab v7" republished and recorded in `docs/artifact.json` (V63, V74). Five shipped examples: Claude Design, KUKA, Perplexity, Harvey (frozen on 1.2.0-dev.10) and Supabase (frozen on 1.2.0-dev.18). Cohere was not shipped.

**Commits on `plan-balancing` since main (oldest first):**

| Commit | What |
|---|---|
| 363f0bb, 8bd70f9 | Plan balancing and the 70% bar (V78–V83), 1.2.0-dev.1 |
| 10422c1, 4e8455a, 90015c6, 0478e8c | The leaner flow (V84–V92), 1.2.0-dev.2 |
| 33e1d3d | Run times marked "estimated" |
| fc37692 | The focused, lean run from the xAI analysis (V93–V120), 1.2.0-dev.4 |
| df8915b | Checkpoint 1 is a short research and key-metrics review, 1.2.0-dev.5 |
| f5df0c5 | The funnel defined as how attention turns into the key metric; the artifact digest check skips dev versions, 1.2.0-dev.6 |
| 7123702, 2db74e2 | The Cohere run's analysis, the probes and the per-step budgets (this file) |
| b0db8b9 | **1.2.0-dev.7**: per-step budgets, numbers by code, one repair per step, the pre-write check, sleep left out of the timer, every Setup question asked, the new purpose (V121–V134) |
| 58b18f2 | The handover for a fresh session |
| 6890baa | **1.2.0-dev.8**: the four quality drops fixed (V135–V139), page tests stable |
| 1a66063 | **1.2.0-dev.9**: fixes from the replays (cl-plan path, unsourced numbers labelled, checkpoint currency, `gated_why` in words) |
| (this commit) | **1.2.0-dev.10**: the strategist on Opus with 9 minutes; soft flags for an uncited research step and single-proof copy (V140); this handover |

**Purpose** (owner's shortened wording with three additions, approved 2026-12-06; the same text heads `CLAUDE.md`, `skills/run/SKILL.md` and `rules.md`):
> Campaign Lab is a lean campaign simulator for planning before budget is committed. It informs five decisions: channel mix, budget, KPI targets, funnel (how attention turns into the key metric), and offer and messaging (from how competitors advertise and where the audience can be reached), with the likely cost and outcome of each path. Checkpoint 1 reviews the research and key metrics. At checkpoints 2 and 3 the user compares a few options side by side, each with its channel mix, funnel, budget and forecast range, and chooses. The run ends with one recommendation. The forecast is directional, not a guarantee. Copy is a mock-up: angle, keywords, one call to action. Cut or keep light any step that doesn't change one of the five decisions. Quick under 30 minutes, Full under 60. This purpose judges every rule and step.

**The owner's working rules for this round:** efficiency, not more features (add something only if it replaces something slower or keeps the run safe and working). Full keeps every check. Commit on `plan-balancing` only; no push and no release without a yes.

### 1.2.0 release round (2026-12-06, 1.2.0-dev.11 to dev.13)

**Full run times: 105 (xAI) → 93.7 (Cohere) → 70.6 (Harvey).** The speed fixes work; the owner accepts about 70 for 1.2.0. **Goal for 1.2.1: Full under 60, mainly by moving the coordinator's busywork into code** (Harvey: coordinator alone 16.4 minutes against a 5-minute budget).

Built for 1.2.0 (V141–V148, `tests/test_release_120.py`):
- V141 wide channel scan in the one market pass (8 kinds, denied before the write); replaces the "look wider" pass (Harvey: 9.3 min).
- V142 no invented defaults: `unknown: …`, a range at least 3× wide, the channel a probe; `cl-plan` does it by code.
- V143 `data.changed_why` when numbers move more than 10% between checkpoints 2 and 3; checkpoint 3 prints it.
- V144 campaign type in two levels (Awareness, Traffic, Engagement, Lead gen, Conversion; optional focus), asked in chat; Inputs shows "Lead gen · Demand gen". Connections hint: Google Ads, LinkedIn Ads, HubSpot, Clay.
- V145 the wrap-up starts by itself (a Stop hook sends the coordinator back once).
- V146 minutes per pass in `cl-time report`; `cl-time <run> sleep` records a sleep the heartbeat missed; the coordinator at `effort: medium` (probe: a skill's own effort wins over the session's).
- V147 the strategist gets learnings.md and the playbook by a SubagentStart hook (probe: it reaches plugin agents).
- V148 shipped examples are frozen with the version they were made on: a release never rebuilds or re-runs past examples; the page is to show each run's version (1.2.1).
- Fixed on the way: a cl-plan option's empty `channel` in `08-simulation.json`; the Inputs "Campaign type" showed the goal's first type, not Setup's; nested brackets in the market "found" line.
- Speed guard: no step budget went up (`SpeedGuard` test fails if one does). Estimated effect: about −8 to −11 minutes against Harvey's 70.6 (wide scan −7, coordinator medium −2 to −4, the rest under +1 together); estimated until a run measures it.

**Examples.** Harvey (`example-harvey-command-center`, made on 1.2.0-dev.10) ships in 1.2.0, copied as run, its code files regenerated (numbers identical), headlines trimmed to 140, worded by `wording.py`. **Cohere moves to 1.2.1**: its `06-strategy.json` is 16 KB (a hard stop) and it lacks `raw/08-sim-output-nostop.json`. Its wrap-up is finished (rating 4/5). Its `state.json` says dev.10 because the wrap-up resumed on dev.10 restamped it; the plan was made on 1.2.0-dev.6, so ship it as dev.6 (rebuilding it as dev.10 re-applied V136 and cut its MQLs from 83 to 16). Its timing: 93.7 min for the run plus 9.7 for the resumed wrap-up, with the 373.5-minute sleep recorded by `cl-time sleep` from `pmset -g log`.

**For 1.2.1 (not built):** move the coordinator's remaining busywork into code (16.4 → 5 min); ship Cohere (trim its strategy file under 16 KB, add the no-stop output, freeze it on dev.6); show each run's plugin version on the page (V148).

### For 1.2.1 (not built)

1. **Coordinator busywork into code:** Full under 60 by moving what the coordinator still does by hand into code (Harvey: coordinator alone 16.4 min against a 5-minute budget; Supabase 11.9).
2. **Show each run's plugin version on the page** (V148).
3. **Ship Cohere** as an example, frozen on 1.2.0-dev.6: trim its `06-strategy.json` under 16 KB, add `raw/08-sim-output-nostop.json`.
4. **A real Quick run** to measure Quick (labels stay "under 30 min", V158).
5. **Format pairing:** V160 pairs formats with the plan's parts by order when the counts match (a marked shortcut in `build_dashboard.py`); give each strategy format its channel explicitly.
6. **The Supabase example's two recorded faults** (V148 exception in `tests/test_v1_fixes.py`): its checkpoint 3 paid line was reworded (V156) and its media plan has no `changed_why` (V143). Both are fixed for new runs.

### Release prep after the Supabase run (2026-12-06, dev.21 to dev.22)

**Supabase Full run on 1.2.0-dev.18: 33.5 min machine time (`cl-time report`); goal met.** Measured Full runs: xAI 105, Cohere 93.7, Harvey 70.6, Supabase 33.5 min. Labels users see are the purpose's limits only, Quick "under 30 min" and Full "under 60 min" (V158); measured times are kept here. Supabase ships as the 5th example (`example-supabase-database`, frozen on dev.18, V148; rating 4/5). Also built: V156 (code-built lines pasted as printed), V157 (the copywriter gets learnings.md, the playbook and 04-market.json by hook). The shell blocks in that run were chained `cd/ls/cat` reads (blocked by design; the block message now says to use Read) and `SubagentHandback` for 9 of 10 agents (V155).

### Measured timings

| Run | Machine time | Note |
|---|---|---|
| xAI Full (1.2.0-dev.1/2), 2026-12-04 | 105 min | `docs/research/speed-and-quality.md` (state.json said 139: hand-typed) |
| Cohere Full (1.2.0-dev.6), 2026-12-05 | **93.7 min** without a 373.5 min lid-closed sleep (`cl-time` said 467.2) | Strategy 24.7 (3 passes), media plan 25.2 (3 passes), coordinator alone 20.0, copy 13.9, market 13.0 |
| Replay of three Cohere passes on 1.2.0-dev.7, same briefs, 2026-12-06 | strategist **9.0** (was 10.4 + 7.1 retry), copywriter **6.7** (was 13.5), media planner **7.8** (was 12.7 + 5.1) | Output tokens about halved; no retry needed; no hard FIX lines |

### Budgets (1.2.0-dev.10, all estimated until a real run measures them)

Stage targets (V122, V139): research wave 12 min at most, strategy plus challenge 12 (strategist 9 on Opus, medium effort; Quick strategist 5; V140), copy 6, media plan 6, verifier 2, coordinator alone 5, simulation and recommendation by code. **Full: target 40, limit 60. Quick: target 20, limit 30.** Per-agent minutes, caps, turns and effort are in `reference/effort-levels.md` (kept equal to `BUDGETS` in `scripts/timing.py` by a test). Quick cuts (a) main-language copy only and (b) no verifier when the code check finds no untagged fact are approved and built (V133).

### Quality check: replays on the Cohere inputs (2026-12-06)

The strategist, copywriter and media planner were re-run with the Cohere run's briefs, in scratch copies of the project. Briefs had no typed numbers (V138), and the second replay had the run's own decisions removed from `learnings.md`. Models matched: the strategist on Opus, the others on Sonnet.

**Replay 1 (dev.7)** found four drops: Q1, only the chosen funnel simulated; Q2, the top-3 inputs not re-sourced; Q3, per-channel costs that disagreed between steps; Q4, few proof points, and the offer's `gated_why` mixing numbers from two balances. Fixed in dev.8 (V135–V139) as the owner decided. An unsourced changed input keeps its last sourced value with a soft flag; it never stops the run.

**Replays 2 and 3 (dev.8/dev.9) against the old run:**

| # | Decision | Old (Cohere, dev.6) | Now | Back at old quality? |
|---|---|---|---|---|
| Q1 | Funnel | gated 71% / 51 MQL vs open page 48% / 33 | every funnel balanced in one call. Opus medium: gated 71% / 43, open page 56% / 38, instant demo 71% / 43 | **Yes**. The numbers depend on the strategist's own conversion inputs, which vary by pass |
| Q2 | KPI, budget | top-3 inputs all "unknown", no URL | LinkedIn and Google CPC re-sourced (pass, with URLs); the two click-to-lead rates "unknown" (no page publishes one) | **Yes, better** |
| Q3 | KPI, channel mix | costs disagreed between steps (Google $1,083 strategy vs $612 media plan in dev.7) | strategy balance and media simulation match per channel (LinkedIn $599, Google $574, AI Weekly $604) | **Yes** |
| Q4 | Offer, messaging | P4, P1, 01-F3/F4/F9 cited; `gated_why` with mixed numbers | every piece tagged (mostly P4, the certifications); `gated_why` in words, no numbers | **Partly**: proof is cited everywhere, but narrower than before (P1 and the competitor findings are rarely used). Glean is named without a tagged comparison fact (soft flag, as in the old run) |

**Fixed along the way (dev.9):**
- `cl-plan --from runs/<run>/raw/...` no longer doubles the path.
- Numbers the balance input carried without a source are labelled "assumption (carried without a source from …)" instead of causing a hard stop at the media plan.
- `cl-checkpoint` uses the run's currency from Setup ($, not €).
- `gated_why` with numbers is a soft flag.

**Time per pass against budget:**

| Pass | Old | Now | Budget |
|---|---|---|---|
| Copywriter | 13.5 min | **3.6** (dev.9), 6.8 (dev.8) | 6 |
| Media planner | 12.7 + 5.1 | **3.1** with web lookups (dev.9), 2.8 without | 6 |
| Strategist (Opus, medium) | 10.4 + 7.1 | **9.9** | 5: **not met** |
| Strategist (Opus, low) | – | 8.8, and it picked gated although its own numbers favoured the open page | – |
| Strategist (Sonnet, medium) | – | 12.0, with 2 funnels and an 8 KB file | – |

**The strategist's 5-minute budget can't be met without losing quality.** Low effort saves only one minute and weakens the reasoning; Sonnet is slower. The balance call with every funnel (30–90 s) and the reading of five research files are a fixed cost. **Decided 2026-12-06 (V140):** Opus at medium effort with a 9-minute budget. Strategy plus challenge is about 12 minutes, and Full lands at about 35–44 minutes, still under 50.

### Open fixes and known limits

1. **The strategist's budget:** decided, 9 minutes on Opus medium (V140).
2. **Copy proof breadth:** a soft flag now names copy that uses only one proof point when the strategy lists several (V140). The copywriter is not forced to spread them.
3. **Must-read files:** in one replay the strategist didn't open `02-content.json` and `05-brand.json`. A soft flag now names any research step the strategy cites no finding from (V140; brand's `P#` proof points count). On those replay files it named exactly the two unread steps.
4. **Parallel market briefs:** the market researcher's two briefs need the coordinator to stamp both ends (`cl-time end`), because the SubagentStop hook can't tell them apart.
5. **Checkpoint stamps** assume the question waits after Setup map one to one onto checkpoint showings (`scripts/run_state.py`).
6. **The plugin-edit guard** (E6) recognises common Bash write forms only.
7. **Briefs** in the replays were 1.8–2.3K characters, against the ~1,500 aim (V102). This is not enforced.
8. **Page tests are stable:** the cause was test copies left in the shared test project, which broke the dashboard build. Fixed by `_lab.clean()` (dev.8); the full suite passed three times in a row.

### The next test: one real Full run on a new company

1. Lid open, power plugged in. Optionally run `caffeinate -dims` in a Terminal tab for the run's length. The timer now leaves out sleep gaps over 10 minutes (E5), but an awake machine gives the cleanest number.
2. `cd ~/Desktop/campaign-lab-work`
3. `claude --plugin-dir ~/Desktop/campaign-lab/plugins/campaign-lab --model sonnet`
4. Type `/campaign-lab:run`. Setup has 7 screens for lead gen and conversion (6 otherwise), and every question is asked. Pick **Full run** and **New company** (name and website).
5. Answer the three checkpoints as you would for real.
6. At the end: `cl-time runs/<run-folder> report` (machine time per step, coordinator, "sleep left out") and `cl-check-step runs/<run-folder> timing`.
7. Tell the session the run folder. It compares each stage against the targets above, then replaces "estimated" with measured times in `reference/effort-levels.md`, `reference/questions.json` (the run-size question), the README and `rules.md`.

### Release steps (only after the owner's yes)

Per `CLAUDE.md`:
1. Set the version to `1.2.0` in `plugins/campaign-lab/.claude-plugin/plugin.json`.
2. Run `python3 tools/build_demo.py` (rebuilds `docs/demo/index.html`) and `python3 tools/screenshots.py` (the README screenshots), then check the README text against the build.
3. Run the full suite with `python3 -m pytest`. The artifact digest test runs at release (V63). Then run `claude plugin validate plugins/campaign-lab`.
4. Republish the artifact "Campaign Lab v7": run `python3 tools/publish_artifact.py prepare <dir>`, upload, read it back, then `record campaign-lab--v1.2.0 <dir> <live-dir>`, and commit `docs/artifact.json`. If this fails, stop: never push.
5. Commit, tag `campaign-lab--v1.2.0`, and push main and the tag. Merge `plan-balancing` into main first.

## Parked

- **Chosen metrics still shown as "—" that could be estimated.** KUKA's CPM and Impressions, Claude Design's CPC and conversion rate: each has what an estimate needs in the run's files (budget, reach, clicks), but no estimate is built yet. Parked 2026-12-17 at the owner's request.
- **Wire in the cost benchmarks draft (next patch).** Runs read `benchmarks/channels.md` first and search only for gaps, once `docs/benchmarks-draft.md` is approved. Parked 2026-12-17.
- **Done in 1.2.9 (V187): record step confirms unchanged pages by code.** When no page file changed since the last recorded release (same files and versions in the artifact), `tools/publish_artifact.py record` confirms that itself, with no hand check. Parked 2026-12-14 at the owner's request.
- **Done in 1.2.9 (V188): split the decisions-phase rules.** Strategy, challenge and checkpoint 2 load 87.6 KB of the 90 KB limit; move rules, unchanged, as 1.2.8 did for the simulation phase (V181), and extend the 5 KB room test to it. Parked 2026-12-14.
- **Architecture dialog fit at 1440×900.** Since 1.2.4 the picture fits a 1440×900 window, but the dialog ends just below the bottom edge, so the small "Details" fold needs a short scroll. Parked 2026-12-09 at the owner's request; a fix changes the layout, so it needs a mockup and the owner's yes first.
- **README Architecture image: the diagram alone.** `docs/architecture.png` should show only the Architecture picture (no dashboard behind the dialog), at 2× so it reads sharply on GitHub. `tools/screenshots.py` takes it today as the open dialog over the page at 1×. Parked 2026-12-09 at the owner's request.

## Approved architecture layouts

How the Architecture view is grouped: its column titles (none since V164) and its hover categories (lab map, `architecture.categories`). A change to how the architecture is structured or grouped needs a mockup and the owner's yes first (CLAUDE.md); add the approved layout here, newest last. `tests/test_architecture_approved.py` fails when the view differs from the newest entry.

- 2026-12-09: 1 Research | 2 Decisions | 3 Simulation. Restored from v1.1.8 at the owner's request. Commit 0478e8c (1.2.0-dev.2) had renamed column 3 to "Copy" and moved the copywriter and verifier into it without approval.
- 2026-12-09: no column titles; hover categories 1 Setup | 2 Research | 3 Strategy | 4 Content and media planning | 5 Simulation and recommendation. The owner picked mockup C (V164).

## History

### Released

- **v1.1.8** is on main and tagged `campaign-lab--v1.1.8`. The Claude artifact "Campaign Lab v7" holds the same build (`docs/artifact.json`).

### Built on branch `plan-balancing` (1.2.0-dev.1), not released

The 70% rule (`docs/research/key-metric-targets.md`) and plan balancing (`docs/research/plan-balancing.md`, with the owner's two conditions: volume caps inside the balance, a source per rule) are built together. Not merged to main, not pushed, not released: **no release until the owner says yes.**

- `scripts/simulate.py`: `target_at_70` in every `ceiling_check`; `cl-simulate <input> --balance` (locks, capacity per channel, must-use, duration limits, the biggest unknown; picks the plan with the most results at 70% or more; derived targets rounded up; when locks rule 70% out, the smallest change per lock and at most three choices).
- Rules V78–V83 in `reference/rules.md`, each with its source; playbook §1 and §6; the strategist (runs the balance; hook allows `cl-simulate`), challenger (a balance input per bolder option, balanced by the coordinator), media planner (rebalance at step 8), simulator, market researcher (`capacity` per channel), the run skill (Setup "must use" question and locks, checkpoint 2 and 4 wording, `target_kept`), `questions.json`, the campaign-simulation skill.
- `cl-check-step` fails a new run's strategy (1.2.0-dev.1 on) without `data.balance`, or under 70% without `blocked`.
- Dashboard: the card's Confidence says "Won't be hit … 70% target: …" only for the owner's target (Setup or kept); a run-set target under 70% (old runs) shows its chance and 70% target, no label; the lab tables lost their "Passes at P50" columns.
- The shipped examples are not re-run: their stored `raw/08-sim-output.json` gained `target_at_70` only (stored inputs re-run with their own runs and seed; every stored chance reproduced exactly).
- Tests: `tests/test_balance.py` (the script on all three examples) and `tests/test_fresh_balance.py` (a fresh Quick run with a €900 target: balance, checkpoint 2 choices, keep vs take, the page).

### Built on top: the focused run (1.2.0-dev.4), not released

From the xAI full run (105 min of machine time against a 32-minute estimate): `docs/research/speed-and-quality.md` (analysis, plan and section 8, as built), rules V93–V120. The purpose now heads `CLAUDE.md`, the run skill and `rules.md`. Next: one final real Full run measured with `cl-time <run> report` (and a Quick run if time allows), then the owner's yes for 1.2.0.

### The Cohere Full run (1.2.0-dev.6, 2026-12-05) and the plan for the next round

**Status: built in 1.2.0-dev.7 (b0db8b9).** Checked against every earlier lesson (rules.md, docs/research, learnings.md, run notes); the first draft broke several and was changed. The run lives in the Campaign Lab project (`~/Desktop/campaign-lab-work/runs/2026-12-05-cohere-run`), not in this repo.

### What was measured

`cl-time report` said 467.2 min of machine time. The Mac slept with the lid closed from 11:23:15 to 17:36:46 (373.5 min, from `pmset -g log`), all inside 02-content. **Without the sleep: 93.7 min against 60 for Full.** Agents ran for 73.7 of those minutes and the coordinator alone for 20.0. The user waited 157 min, which is not counted.

The transcripts (`~/.claude/projects/<project>/<session>/subagents/*.jsonl`) show where the minutes go:

- **About 90% of every agent pass is the model writing**, not tools or the web. Tool time was 0–1.3 min per pass. Output came at about 100 tokens a second, so **one minute ≈ 6,000 output tokens**.
- **About 60–85% of those output tokens never reach a file.** They are the model thinking. Agent passes produced about 640k output tokens, but only about 240k went into Write/Edit content. The worst case is the copywriter: 81k tokens for a 14 KB file.
- **Files are written about 3.3 times over.** Agents sent about 840k characters of Write/Edit content for about 250 KB of final files. The causes are trimming to size after the first write, and hook "FIX" feedback after the file has already landed (PostToolUse can't undo a write).
- **Three steps ran out of turns.** The first strategist pass (27 tool calls, limit 20) and the first media-planner pass (41 tool calls, limit 35) hit their turn limit before writing the evidence file. Each needed a fresh retry that read every input again.
- **The coordinator made 224 tool calls**: 35 `cl-time` stamps, 49 edits to `state.json` (44k characters), 36 ad-hoc `python3 -c` reads, 18 edits to `inputs.md`, and 207k output tokens. Every call is a model turn of a few seconds or more.

### Causes ranked by minutes

| # | Cause | Minutes | Where |
|---|---|---|---|
| C1 | Extra passes: retries after the turn limit and agent passes for checkpoint changes | 28.0 | strategy retry 7.3, strategy checkpoint 6.6, challenger retry 2.1, media retry 5.3, media checkpoint 6.7 |
| C2 | Coordinator alone | 20.0 | 224 tool calls: clock stamps, state.json edits, ad-hoc reads, checkpoint summaries typed by hand |
| C3 | Thinking tokens on first passes (on the critical path) | ~18 | copywriter ~11, media planner ~9, market ~7 (parallel branches overlap) |
| C4 | Files rewritten (size trims, FIX after the write) | ~8 | every agent; 16 KB files trimmed toward the 6 KB aim |
| C5 | Research wave waits on its slowest agent | 13.0 → 4 avoidable | market researcher 12.1 min against a 10 min budget |

### The fixes, checked against earlier lessons

Every fix was checked against `rules.md` (Self-learning and V1–V120), the playbook, `effort-levels.md`, `docs/research/`, the project's `learnings.md` and the run notes. The first draft broke several earlier lessons, so it was changed. The "Earlier lesson" column says what each fix keeps. Every new number is a design choice, marked as such in its rule (rules.md: every rule names a source or "design choice").

| # | Fix | Saves (min) | Earlier lesson it keeps | Made permanent by |
|---|---|---|---|---|
| S1 | **At most one repair per step.** After the first pass, a step gets at most one repair for a turn limit or a FIX, sent by SendMessage so the agent keeps its context; it is not started fresh (today only FIX repairs resume, SKILL.md:43). The passes the rules require don't count toward the limit and stay narrow: the strategist's reasoning fix (V84), the verifier's fixes (V87), checkpoint updates (KUKA lesson) and narrow research passes (V90/V107). **Each agent writes its step file as soon as it has a usable result, then refines it and writes the evidence** (KUKA lesson: whatever is written last is what the turn limit cuts). Turn limits change only after a probe shows how Claude Code enforces `maxTurns` (X8: the challenger used 13 turns against 10). V39 and `effort-levels.md` are updated together with them. | ~12 (strategy retry 7.3, media 5.3, challenger 2.1, minus the occasional repair) | V84, V87, V95, learnings 2026-11-29 (write early) | `timing.py` refuses a second `retry` pass of a step (checkpoint and narrow passes are separate); test |
| S2 | **Checkpoint changes: numbers by code, files by their own agent.** At checkpoint 3 a budget move ("cut Google to a $2,000 probe, move the rest by cost per MQL") runs as `cl-simulate --rebalance` with the user's locks. The media planner is then resumed for a short narrow pass that writes those numbers into its own file (V102: the coordinator never writes an agent's file). At checkpoint 2 the strategist is still resumed whenever the pick changes the channel mix, split or hook (KUKA lesson), but as a resumed, Edit-only pass with lower effort. Quick runs (no challenger, V119) take the same path with the strategy's own options. Running the challenger's balance input by code is already built (V92). | ~9 (strategy checkpoint 6.6 → ~2, media checkpoint 6.7 → ~2.5) | learnings 2026-11-29 (a checkpoint change updates the step file), V102, V119 | `--rebalance` test; V99 enforced at checkpoint 3 (see E7) |
| S3 | **The media planner starts from a draft simulation input.** `cl-plan <run>` drafts `raw/08-sim-input.json` (lean / chosen / stretch) from the strategy's balance. The media planner still owns the file and writes the final version (V88, V114, V80 unchanged): it edits costs, capacity, stop rules and learning budgets, and re-sources the top 3 inputs. It no longer types the whole input by hand. | ~4 (media first pass 13.3 → ~9) | V88, V114, V80 | Test built the way `tests/test_balance.py` builds its balance (from each example's `08-sim-input.json`); the examples have no `balance` in their strategy files |
| S4 | **Effort per agent, only where it doesn't cut research.** Research agents keep their room (Efficiency 4, `effort-levels.md:40`). Copywriter `low`. Strategist, challenger and media planner `medium`. Verifier unchanged (Haiku). First, a probe that the `effort:` field is honoured in plugin agent frontmatter (the docs list it; not yet seen working). | ~5 (thinking was 60–85% of these passes' output) | Efficiency 4, V118 | A test reads each agent's frontmatter against the table in `effort-levels.md`; before/after plan quality on the Cohere inputs (run-review.md's condition) |
| S5 | **Check before the write, without being stricter.** A PreToolUse check on Write and Edit (an Edit checked as the file it produces) denies only what is hard today (V104: illegal, invented or nonsense). Soft flags pass and go to the next checkpoint. Size stays as V96 has it (8 KB a flag, 16 KB a send-back). The agent is told its file's skeleton and size at the start. The JSON is still parsed after every pass (learnings: parse every JSON). Before relying on it, confirm whether a failing hook blocks (`onFailure`). | ~4 (fewer full rewrites) | V96, V104, learnings (parse after every pass) | hooks test; the existing check tests go through the PreToolUse path |
| S6 | **The coordinator does less by hand; briefs stay as they are.** A SubagentStop hook stamps `cl-time end` (17 calls gone). The coordinator keeps `start`, because it carries `--why`, which sets the budget. A new `cl-state <run> step <step>` writes the step's state entry, `plugin_version` and stamps from the step file and the clock (49 edits become about 12; SKILL.md:52 changes). A new `cl-checkpoint <run> <n>` builds the summary lines, machine time and stamps from the step files and `timing.json`, replacing most of the 36 ad-hoc reads. Briefs keep their four parts (goal, output, inputs with must-read files, boundaries and caps) at about 1,500 characters (V102, Efficiency 3). | ~9 (coordinator 20 → ~11) | Efficiency 3, V102, learnings (briefs name must-read files) | Tests for `cl-state` and `cl-checkpoint`; the guard blocks a coordinator edit of a field `cl-state` writes |
| S7 | **Copy lighter per piece, with every piece kept.** Every `copy_piece` is still drafted (V110), with the second language, form fields and the content offer (V85). Each piece gets one headline, one alternate, a body of at most 2 lines and one call to action; the landing page gets 5 lines. Copywriter `effort: low` (S4). The verifier's scope stays as V87 has it (untagged implied facts, language, law, brand); the Cohere copy had exactly those problems. | ~6 (copy 13.9 → ~7, verify 3.0 → ~2) | V110, V85, V87, run-review.md (UWG/FTC) | `cl-check-step` checks the per-piece shape and size; before/after copy quality on the Cohere inputs |
| S8 | **Research critical path: split the work, don't cut it.** The market researcher's job keeps growing (V80, V90, V106, V107, now E2) and it set the wave's length (12.1 min). In Full runs it runs as two parallel briefs of the same agent: (a) market, buyer voice and the MQL proposal; (b) channel costs, capacity and scoring. Each keeps the full caps. Caps are cut only in Quick (`effort-levels.md:40`). | ~5 (research wave 13 → ~8) | `effort-levels.md:40`, Efficiency 4, V94 | `check_step` accepts the two-part output; test |

**Expected Full run:** research 8 + strategy 8 + challenger 4 + strategy checkpoint 2 + copy/media branch 9 + media checkpoint 2.5 + simulation and recommendation 0.5 + coordinator 11 ≈ **45 min, estimated**. That leaves 5 min of margin to 50 and 15 to the 60 limit. If a repair pass is needed, about 2 min more.

**Quick run:** research 5 (reuse), strategy 5, no challenger (V119), strategy checkpoint 1.5, copy beside media 6, media checkpoint 2, coordinator 5, simulation 0.5 ≈ **25 min**, which is not below 25 with margin. Two extra Quick cuts, with their quality cost stated:
- (a) In Quick, the copywriter drafts each piece in the main language only and adds the second language in the final step. Cost: the second language is not verified at checkpoint 3.
- (b) In Quick, the verifier is skipped when the code check finds no untagged fact. Cost: brand and language drift are checked only by code.
With both cuts Quick is **about 22 min, estimated**. Both cuts need the owner's yes.

All new times stay labelled "estimated" in `questions.json`, the README, `effort-levels.md` and `rules.md` until a real run measures them (memory: run times estimated).

### Also fix (each permanent)

| # | Problem in the Cohere run | Fix | Earlier lesson | Made permanent by |
|---|---|---|---|---|
| E1 | Connections was not on a question screen: it came after screen 5 as a chat line, and only once per company. | Connections becomes Setup screen 6 of 6, asked every run, with the current choice as the recommended option. "Setup <n>/6". Update rules.md:83 and :186 ("once"), the `questions.json` hint and the README Setup count (V72). | – | A test fails if any screen has more than 4 questions; checkpoint 1 fails when a Setup topic is missing from `setup_answers` (unless an argument settled it) |
| E2 | "Let research decide" for the MQL showed "still open" at checkpoint 1. | The market researcher (brief a, S8) writes `data.mql_proposal` (a definition and why) whenever Setup said research. Checkpoint 1 shows it to approve. | V112 | Hard check on lead gen and conversion runs; test |
| E3 | Google was far over the target cost and was flagged only at checkpoint 3. | A channel whose balance P50 cost per result is over 1.5 times the target is flagged in `06-strategy.json` and shown at checkpoint 2 with V98's wording ("drop it" / "keep it as a probe"). 1.5 is a design choice. | V98 (the under-floor flag already exists; over-target is new) | Soft check `channel-over-target`; test with the Cohere numbers |
| E4 | Typed times: `plugin_version` 1.2.0-dev.4 on a dev.6 run, checkpoint 1 "shown 11:50" (it was 17:38), budget choice "22:10" (about 21:03). | `cl-state` (S6) writes `plugin_version` from `plugin.json` and every stamp from the clock or `timing.json`. There is no separate overwrite hook. | V93 (extends it from passes to every stamp) | `cl-check-step <run> timing` fails when a stamp differs from its wait by more than 2 min (design choice) or `plugin_version` differs; test |
| E5 | The timer counted the 373 min sleep. | Every hook call adds a heartbeat line to an append-only file beside `timing.json` (appends, so parallel agents don't race). Pass accounting stays as designed (`timing.py:237`). A gap of more than 10 min (design choice; the longest tool call seen was about 3 min) is reported as sleep and left out. | V93 | Test with a fake 6-hour gap and two parallel writers |
| E6 | The run edited a plugin file (`sim_files.py`, the € fix). | While a run's clock is open, the guard blocks writes under the plugin's folder and cache, and tells the coordinator to report the bug instead. Developer sessions with no run open are not blocked. The € fix is committed here with a test. | rules.md:5 | Guard test; a $ run's sensitivity unit test |
| E7 | Checkpoint 3 showed about 90 MQL, the final simulation about 83. | Both are right: 83 is the paid part in 42 days; 90 adds organic over 12 months. V99 (paid result first) is not enforced at checkpoint 3. Enforce it: the paid number for the window, organic on its own line "12-month forecast, not confirmed". The stale split in the final summary came from a typed option label: labels are built by code from the mix. | V99 | Hard check: checkpoint 3's MQL P50 equals the chosen paid P50 in `08-simulation`; test |
| E8 | All ad libraries were blocked for all 8 competitors. | Chrome was already the rule (rules.md:132) and was tried: in xAI, 57 Chrome calls left LinkedIn unreadable and got only domain counts from Google. Claude Design ran out of turns on browser reads. RV1 keeps ad libraries to counts only. So: (1) stop after the first block per library, not per competitor (new, saves time); (2) use Chrome only for the Google Ads Transparency Center domain counts, which worked; (3) an optional paid connection for a search API with a Transparency Center endpoint (e.g. SerpApi, to be verified). The Meta Ad Library API is dropped: outside the EU it covers political and issue ads only, little use for B2B. | rules.md:132, RV1, learnings (browser turns) | Ads-analyst order in its agent file; test that a block is recorded once per library |

### Probe results (2026-12-06, a small test plugin and `claude -p`)

1. **`maxTurns` is enforced** for plugin agents: an agent with `maxTurns: 3` stopped after 3 of 10 asked-for calls. A turn is one model message, and one message can hold several tool calls. That is why Cohere's strategist made 27 calls under a limit of 20 and still ran out.
2. **`effort:` is honoured** in plugin agent frontmatter. On the same planning prompt with Sonnet, `low` used 731 output tokens in 11 s and `high` used 1,894 in 23 s. That is one sample, so treat it as a direction.
3. **A failing PreToolUse hook does not block**, even with `onFailure: block` (exit 1 let the Write through). A check only blocks with an explicit deny (exit 2 or `permissionDecision: deny`), which is how `guard_write.py` already works. S5 uses deny only.
4. **SubagentStart and SubagentStop carry `agent_type` and `agent_id`**, but **SubagentStop did not fire when the agent hit its turn limit**. So the hook can stamp `end` for normal ends, and the coordinator's `cl-time end` stays only as the fallback after a turn-limit notice.

### Per-step budgets, now vs target (owner's targets, 2026-12-06)

Goal: efficiency, not more features. Something is added only if it replaces something slower or keeps the run safe and working. The rule for every step: numbers live in files written by code, and judgement lives in agent files. A checkpoint change to numbers then needs no agent pass, and the KUKA lesson still holds because the file holding the split is updated, by code, before the next step.

"Now" is the Cohere Full run's machine time per stage, without the sleep (the stages add up to 93.7).

| Stage | Now | Target | What it does that changes none of the five decisions → cut, or move to code | How it hits the target |
|---|---|---|---|---|
| **Research wave** (5 agents in parallel, then the merge) | 13.0 + merge 3.7 | **12 max** (plan 9) | Competitors: `cross_check` prose, `also_seen`, social recency → cut; sources as id + URL only. Content: one-day volume/quality snapshots → cut; homepage history (teardowns) → weekly watch only; keep content gaps and plan implications. Ads: one attempt per library, not per competitor (E8); `trade_media` is also in market → kept once, in market. Market: holidays (also at Setup) → kept once, at Setup. Brand: detail on product lines not chosen (3.5 KB) → only the chosen product; `channels` (same as competitors) → cut. | Market researcher split into two parallel briefs (S8), with full caps kept. Step files under the 8 KB flag. Copywriter-style trims don't apply here: Full keeps every check. The merge runs by `cl-merge` (it exists); the coordinator only reads its output. |
| **Strategy + challenge** (including the checkpoint-2 update) | 37.3 (strategy 10.9 + retry 7.3, challenger 4.7 + retry 2.1, checkpoint pass 7.1, gaps) | **8** | Strategy: `stop_rules` and `assumptions` (the media planner owns them) → cut; `channels_rejected` (market already scores channels) → one line naming the scoring; `to_confirm` → code collects it from every file's `gaps`; organic plan (1.6 KB) → 3 lines; the split's numbers → the balance output written by `cl-simulate` (exists). Challenger: `reasoning` prose (its contradictions say it) → cut; options written as balance-input changes only. | One strategist pass at `effort: medium`, about 4 min, with turn limit 30 and the file written after the first usable result (S1). Challenger at `medium`, about 2.5 min. Checkpoint 2: the bolder pick runs by code; the strategist is resumed (Edit only, about 1.5 min) only when the hook or channel reasoning changes. |
| **Copy** | 13.9 | **6** | `hook_why`, `cta_why`, `hypothesis` → one line together; `variants` → one alternate headline per piece; `claims` list → built by code from the `{P7}` tags. Kept in Full: every piece (V110), the second language, form fields and offer (V85). | Copywriter at `effort: low` (probe: about half the time). A per-piece shape: headline, alternate, at most 2 body lines, call to action; landing page 5 lines. |
| **Media plan** (including the checkpoint-3 update) | 26.6 (13.3 + retry 5.3 + checkpoint pass 8.0) | **6** | Option results, `costs`, `assumptions` and `assumption_gaps` repeat the simulation input → code writes them into `08-simulation.json` (code owns it); `summary`, `key_findings` and `decisions` (4.3 KB) → 3 lines; `segment_check`, `connections` → cut. | `cl-plan` drafts the simulation input from the balance and the planner edits it (S3). The planner writes only judgement: stop rules, learning budgets, scale steps, and the sources of the top 3 inputs (V89, kept). `effort: medium`. Checkpoint 3: `cl-simulate --rebalance` (code only); the media plan has no numbers to update, so there is no pass. |
| **Coordinator alone** | 20.0 (Setup 4.4, merge and checkpoint 1 prep, 35 clock stamps, 49 `state.json` edits, 36 ad-hoc reads, 18 `inputs.md` edits) | **5** | Clock stamps → SubagentStop hook. `state.json` edits → `cl-state`. Checkpoint summaries and ad-hoc reads → `cl-checkpoint`. `inputs.md` edits after Setup → `cl-state setup`, which writes them from `setup_answers` (18 edits become 1 call). Holidays: about 6 WebSearch calls → one search per country, at most. | Each of the 224 tool calls was a model turn; target is about 50. Briefs keep their four parts at about 1,500 characters (V102). |
| **Verify, simulation, recommendation** | 3.0 + 4.7 | **3** | Recommendation: everything except the 3-line story (budget, channel, expected, stop rules, trigger points, sensitivities, break-even, to-confirm) → drafted by code from the step files (X3). | Verifier: Haiku, V87 scope kept, about 2 min. Simulation by `cl-simfiles` (exists, 0.2 min). Recommendation: code draft plus the coordinator's story, about 0.5 min. |
| **Total, Full** | **93.7** | **≤ 40** | | Critical path: research 9 + strategy 8 + max(copy 6 then verify 2, media 6) 8 + simulation and recommendation 1 + coordinator 5 ≈ **31 min planned**, **40 at the targets' upper ends**. Both estimated until a real run measures them. |
| **Total, Quick** | – | **< 25** | Quick cuts (a) and (b), approved 2026-12-06: copy in the main language only (the second language is added at the final step), and no verifier when the code check finds no untagged fact. No challenger (V119). Research reuse. | Research 5 + strategy 4 + copy 4 beside media 4 + simulation and recommendation 1 + coordinator 3 ≈ **17 min planned**, estimated. |

The fixes S1–S8 and E1–E8 above stay as written (the owner's yes, 2026-12-06), with these changes:
- E8 drops the paid search-API connection (a new feature that doesn't replace anything slower).
- S2 and S3 move the media plan's numbers into code-owned files instead of having the planner rewrite them.
- E4 and S6 share `cl-state`.

### Status of this plan

Built in 1.2.0-dev.7 (b0db8b9) as V121–V134, with the changes listed in the budgets section. The quality check and the open fixes are under "Start here".

### Standing rules to keep in mind

- Don't touch `docs/linkedin`.
- Every push to GitHub republishes the artifact in the same step (`CLAUDE.md`). If the republish fails, don't push.
- No claude.ai artifact link in the repo (V71).
- Test before every commit: `python3 tools/test_affected.py`.

### Not in the repo

- The research probe scripts behind the numbers in `plan-balancing.md`: they wrapped `simulate.ceiling_check` and are described in its method notes.
- The mockups (checkpoints, the balanced checkpoint 2, the final card for all three examples): shown to the owner as images.

To reproduce any number, rerun `scripts/simulate.py` on the example's `raw/08-sim-input.json` with the changed levers.
