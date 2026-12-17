# Campaign Lab — rules: Phase 1 — Research and checkpoint 1

The coordinator reads it before the research wave (steps 1–5) and checkpoint 1. Rule IDs are the same as before the split (`rules.md`, Rule files).

## v1 fixes (2026-11-29)

From the first KUKA run. Each fix has a test in `tests/test_v1_fixes.py` (or the test named) that fails if it comes back.

- **F2. Asset language is flagged.** The brand auditor marks every offer or page not in the copy language as "to create" (`language_gap`); checkpoint 1 lists them. Why: the KUKA copy offered an English-only brochure to German buyers until the verifier caught it.

## Run review fixes (1.1)

From the review of all 8 runs (learnings, ideas, LESSONS.md and the run logs). RV1 is in Research rules. Tests: `tests/test_review_fixes.py`, names starting with the ID.

- **RV2. Offers are matched on link and offer name together**, never on the link alone (`scripts/merge_inputs.py`). Why: four of six offers that shared one pricing link were merged away.
- **RV3. Company constants are collected once.** The privacy policy URL, consent text and ad label are rows in inputs §5. A `[NEED]` the company must supply (one of those) goes to `to_confirm` and is never a rule fail on its own: it never makes the verify verdict `rework` (`scripts/check_step.py` says so for runs with a `plugin_version`). Why: two runs went to rework only for a missing privacy URL.
- **RV5. The competitor line is its own short pass.** The brand auditor never writes it in wave 1; the coordinator starts a pass of at most 5 turns with wave 2, once steps 1 and 5 are done. Why: the line was pending or stale in most runs and needed a re-run anyway.

## A leaner run (1.2)

From the whole-run review (`docs/research/run-review.md`, approved with option C for the verifier): the quick Perplexity run took 51 minutes, 43% of it copy and verification, and every verifier round 0 failed. Each rule names its source; "design choice" where none was found.

- **V90. SEO is part of research and copy.** The market researcher writes `data.seo` (keywords with volumes and backlink targets) in organic, mixed and research-mode runs, and once more narrowly when checkpoint 2 makes a paid run organic or mixed; the copywriter writes page titles and meta descriptions. *Source:* design choice: the same research by the agent that already searches keywords (`run-review.md` L4). Why: a separate SEO pass cost 2.7 minutes on the critical path.
- **V91. Research says what it changes in the plan.** The content and ads analysts end with `data.plan_implications`, 1–3 lines with the findings they rest on; the market researcher gives each channel its capacity (V80). *Source:* balancing condition 1 (owner, 2026-12-04); `run-review.md` L7. Why: research wasn't tied to what the balance needs.

## The focused run (1.2): speed and quality

From the xAI full run (2026-12-04, 1.2.0-dev.3): 105 minutes of machine time against a 32-minute estimate (`docs/research/speed-and-quality.md`, measured from the session transcripts). The purpose above judges each rule; runs from 1.2.0-dev.4 on follow them. Tests: `tests/test_focus.py`, `tests/test_sim_focus.py`, `tests/test_render.py`.

- **V106. The channel list is built from the audience, scored fairly.** The market researcher scores every type (search, social, video, communities, newsletters, review sites, niche publishers, podcasts) for fit and confidence; thin data lowers confidence, never fit. Every channel with fit 3 or more enters the balance as a candidate. *Source:* the run compared six channels and rejected the rest in a line each.
- **V107. Research covers the audience the strategy targets.** Segments follow the buyer and the job; buyer language covers every buying role; a strategy role with no buyer voice is a flag and a 4-minute research pass beside the challenger. *Source:* the plan targeted support leaders nobody in the research had heard from.
- **V109. The company's own published claims are usable as they stand.** A proof point read on the company's own page is quoted and tagged without a question at a checkpoint. *Source:* owner's rating note.

## The leaner run (1.2): from the Cohere run

From the Cohere full run (2026-12-05, 1.2.0-dev.6): 93.7 minutes of machine time without the Mac's sleep, against 60 for Full (`docs/handover.md`, measured from the session transcripts). The owner said yes to these fixes on 2026-12-06: efficiency, not more features. Numbers live in files written by code; judgement lives in agent files. Full keeps every check. Runs from 1.2.0-dev.7 on follow them. Tests: `tests/test_speed3.py`.

- **V125. In a full run the market researcher runs as two parallel briefs.** (a) Market and buyer voice, writing `04-market.json` and, when Setup left the MQL to research, `data.mql_proposal` (a hard stop without it on Lead gen and Conversion runs: checkpoint 1 shows it to approve); (b) channels, costs, capacity and scoring, writing `raw/04-market-channels.json`. Whoever finishes second joins them; the check refuses a `04-market.json` without channels once the channels file is there. Each brief keeps the full caps; a quick run has one brief. *Source:* the market researcher set the Cohere wave's length (12.1 minutes); "let research decide" left the MQL "still open" at checkpoint 1 (V112).
- **V129. Research keeps what changes a decision.** Competitors: no cross-check reasons, no "also seen", no social recency; sources as ID and URL. Content: one score per competitor, no one-day volume and quality breakdown, homepage history only in the weekly watch. Ads: one attempt per library, not per competitor; Chrome only for the Google Ads Transparency Center's domain counts; trade media only in the market file. Brand: full detail only for the run's product; no channel list in the JSON. *Source:* the Cohere run, where every ad library was blocked for all 8 competitors and was retried for each; the cut fields are a design choice from the purpose.
- **V141. The channels pass scans wide, in its one pass.** The market researcher's channels brief (the whole step in a quick run) scores at least one row for every kind: search, social, video, community, review site, podcast, newsletter and event (plus publishers and trade media), within its fixed budget; a kind with no audience is a row with fit 1 and why. There is no later "look wider" pass. The check denies the write of `raw/04-market-channels.json` or `04-market.json` without every kind. *Source:* the Harvey run (2026-12-06) scored 5 kinds, and the owner's "look wider" at checkpoint 1 cost a 9.3-minute extra pass. Owner's decision, 2026-12-06.

## Content offer and channels (branch content-offer)

Tests: `tests/test_content_offer.py` and `tests/test_channels.py`, names starting with the ID.

- **C4. Reddit, X, sponsored articles and backlinks are full channels.** The media planner plans them with costs like any channel; the simulator models them: Reddit and X ads as CPC or CPM options; organic Reddit and X accounts with `platform`; sponsored articles and newsletter placements with `"buying": "flat"` (fee per placement, impressions per placement); backlinks as an organic `backlinks` block (links per month, hours and/or fee per link, referral visits per live link per month). The `campaign-simulation` skill has the input format.

## Polarise run fixes (1.2.6)

From the Polarise full run (2026-12-14, 1.2.5, an awareness run with a PR focus in DACH). Each fix is a rule, a code check and a test (`tests/test_polarise_fixes.py`).

- **V169. The brand auditor records each proof point in the copy language.** `05-brand.json` → `data.copy_language` (inputs §5); when it is not English, the brand file's proof-point table has a `Quote (<language>)` column with each claim word for word from the company's own page in that language, or `none: <why>`, never a translation. `cl-check-step` fails a table without the column or with an empty cell. *Source:* the Polarise run (2026-12-14, 1.2.5), owner's decision 2026-12-14.

## The LangChain run fixes (1.2.9)

From the LangChain run (2026-12-17). Tests: `tests/test_results_file.py`, `tests/test_langchain_fixes.py`.

- **V186. Code joins the market briefs; agents may run their checks.** When `raw/04-market-channels.json` is newer than `04-market.json`, or `04-market.json` has no channels, `cl-check-step <run> 04-market` copies its data and findings in (a soft flag says so), never a stop. The guard reads the plugin's own command by its full path (`…/bin/cl-time`) as the command, and every agent may run `cl-check-step`. *Source:* the LangChain run: the join was skipped twice and four agents were blocked from `cl-time left` and `cl-check-step`.

## Planning defaults (1.2.10)

Tests: `tests/test_benchmarks.py`.

- **V190. Planning defaults first; research only for gaps.** `reference/benchmark-defaults.json` holds one row per key metric, US and DACH (value, range, tier, weak flag, the sources it names, GAP where none is usable). The market researcher and the media planner read it before searching and search only for a GAP, a market or industry it doesn't cover, or a figure the decision turns on. Run research always wins. When a simulator input is still `unknown`, `cl-simulate` fills it from the defaults (runs from 1.2.10), labelled "benchmark default" with its tier and sources; money only in the source's currency; a range an owner kept at a checkpoint is never replaced. *Source:* the owner, 2026-12-17; figures from the verified benchmarks research of 2026-12-17.
