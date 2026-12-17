# Campaign Lab — rules: Phase 3 — Copy and the verifier

The coordinator reads it before copy and the verifier. Rule IDs are the same as before the split (`rules.md`, Rule files).

## Perplexity run fixes (1.1)

From the Perplexity Search API run (2026-11-30, 91 min, rating 4). The builder, agents and scripts are fixed, never the run's own files (the run ships rebuilt, not rerun, as the third example). Tests: `tests/test_perplexity_fixes.py`, names starting with the ID.

- **V40. A rework verifier round checks only what changed.** `cl-check-step <run> verify-scope` lists the claims new or changed since the last round (or not passed then) to recheck and the rest to carry over; the verifier rechecks those and the rules the change touches, in at most 10 turns, and research fails go to that research agent in parallel, never as an extra round. Why: three full verifier rounds were the second-largest cost of the 91-minute run (`docs/run-time-analysis.md`); round 2 would have rechecked 27 of 48 claims.

## A leaner run (1.2)

From the whole-run review (`docs/research/run-review.md`, approved with option C for the verifier): the quick Perplexity run took 51 minutes, 43% of it copy and verification, and every verifier round 0 failed. Each rule names its source; "design choice" where none was found.

- **V85. Working copy, every fact quoted and tagged, checked in code.** The copywriter writes A and B (the test variable only), the landing headline, offer line, one CTA, form fields and the content offer, with a second-language version of these fields. A fact is written word for word from its source and tagged `{P7}` (a brand proof point) or `{04-F3}` (a research finding's quote); nothing else states a fact. `cl-check-step <run> 07-copy` checks every tag exists, the claim's words are in that source, and that no untagged number, superlative, "free", "guaranteed" or competitor name is left. The dashboard strips the tags. *Source:* advertising law asks for evidence before a claim runs ([FTC](https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business), [CAP Code 3.7](https://www.asa.org.uk/type/non_broadcast/code_section/03.html), [UWG §5](https://www.gesetze-im-internet.de/uwg_2004/__5.html)); run logs, 32 of 43 ad-copy fails were paraphrase beyond the source; working copy is the owner's decision, 2026-12-04 ([Google Ads tests combinations itself](https://support.google.com/google-ads/answer/7684791)). Why: rounds found the same kind of fail again on rewritten lines.
- **V86. Copy runs beside the media plan; gating is asked at checkpoint 2; checkpoints 3 and 4 are one.** After checkpoint 2 the coordinator starts the copywriter and the media planner in one message. The offer's gating (the strategist's pick, `data.offer_gating`) is asked with checkpoint 2, so both start from the same answer. Checkpoint 3 shows the budget and the copy together. *Source:* design choice, from the dependencies: copy never fed the simulation except through gating (`run-review.md` §5: no outside source found). Why: copy and verification sat on the critical path for 22 of 51 minutes.
- **V87. One independent check, no rounds; a fix is applied word for word.** After the code check the verifier (Haiku) makes one pass and checks only what code can't: is each tagged proof point on its page, does untagged text imply a fact, does the second language drift, law and brand. Each fail has an exact fix `{where, find, replace}`; the copywriter applies it word for word and the code check fails a fix not in the copy as written. What can't be settled goes to `to_confirm`. *Source:* a model checking its own work is weak ([Huang et al. 2023](https://arxiv.org/abs/2310.01798); [Panickssery et al. 2024](https://arxiv.org/abs/2404.13076)), so the check stays independent; run logs, round 0 failed 11 of 11 runs and 5 of 7 later rounds failed again. Why: rounds cost 12 of the quick run's 51 minutes.

## The focused run (1.2): speed and quality

From the xAI full run (2026-12-04, 1.2.0-dev.3): 105 minutes of machine time against a 32-minute estimate (`docs/research/speed-and-quality.md`, measured from the session transcripts). The purpose above judges each rule; runs from 1.2.0-dev.4 on follow them. Tests: `tests/test_focus.py`, `tests/test_sim_focus.py`, `tests/test_render.py`.

- **V105. The copy is checked after every copy pass, and key findings must be in the evidence file at the step.** The check the dashboard build ran at wrap-up now runs at the step. *Source:* the build failed at wrap-up on a key finding missing from the evidence.
- **V110. Copy is a mock-up; the copywriter drafts every piece.** Angle, keywords, one call to action; every piece the strategy lists (`copy_pieces`) gets a draft, a missing fact is `[NEED: …]` in place, never a skipped piece; the copywriter may look up basic public facts (at most 5 pages), tagged as its own findings. *Source:* the comparison pages were skipped.

## The leaner run (1.2): from the Cohere run

From the Cohere full run (2026-12-05, 1.2.0-dev.6): 93.7 minutes of machine time without the Mac's sleep, against 60 for Full (`docs/handover.md`, measured from the session transcripts). The owner said yes to these fixes on 2026-12-06: efficiency, not more features. Numbers live in files written by code; judgement lives in agent files. Full keeps every check. Runs from 1.2.0-dev.7 on follow them. Tests: `tests/test_speed3.py`.

- **V127. Copy is lighter per piece, every piece kept.** Each piece: one headline, one alternate, at most 2 body lines and one call to action; the landing page 5 fields. One `hook_why` line for hook, CTA and test together. The claims list is built by code from the tags (the words right before a tag must be the source's words). Every piece is still drafted (V110), with the second language, form fields and the offer (V85). `cl-check-step` flags a longer piece. *Source:* the Cohere copywriter wrote 81k output tokens for a 14 KB file; the 6-minute target is the owner's.
- **V133. Two quick-run cuts.** (a) Replaced by V180 (1.2.8): Quick runs write every language in the copy step. (b) The verifier is skipped when the code check finds no untagged fact. *Cost in quality:* when it is skipped, brand and language drift are checked only by code. *Source:* owner's decision, 2026-12-06.
- **V138. Copy cites proof, and briefs carry numbers by code.** A copy piece with a body and no `{P#}` or finding tag, while the strategy lists proof points, is flagged (soft). Briefs never type a number: they name the code-owned file (`raw/*-balance*.json`) or paste `cl-simulate --summary` or `cl-checkpoint <run> <n>` lines unchanged; numbers in the copy and in the offer's `gated_why` come only from those outputs. *Source:* Cohere replay 2026-12-06, Q4: the copy cited only P4, and `gated_why` mixed numbers from two old balances.
- **V157. The copywriter gets its inputs by code, too.** The SubagentStart hook gives the copywriter, like the strategist (V147), learnings.md, the playbook and the run's `04-market.json` as must-read paths for the Read tool. *Source:* the Supabase run (2026-12-06): the copywriter's one shell `cat` was blocked and it never read the playbook, learnings.md or 04-market; nine of ten agents had their report hand-back blocked until V155. Owner's decision, 2026-12-06.

## Release 1.1.0 fixes

Every item here has a test in `tests/test_release_fixes.py`.

- **V54. The verifier file and the run state always agree.** A fix confirmed after the verifier's last pass is written into `07-verify.json` and `.md` (the claims checked, with a "coordinator check:" source, counts, verdict), never left as a `stale` note; `steps.07-verify.verdict` is the file's verdict. `cl-check-step <run> checkpoint` fails when they differ (runs from 1.1.0 on). Why: the quick Perplexity run's file said rework while its state said ready.

## Content offer and channels (branch content-offer)

Tests: `tests/test_content_offer.py` and `tests/test_channels.py`, names starting with the ID.

- **C1. The copywriter drafts the content offer.** Not only its name: `07-copy.json` → `data.offer` with a title, a format (guide, checklist, webinar, tool or template), an outline, gated or ungated and why, the form fields if gated, where it lives, and its status (`exists`, or `to create` and listed in `data.needs`). Its factual statements go into `data.claims` with `where` `offer.…`. `scripts/check_step.py` requires it for runs that record a `plugin_version` in `state.json` (from 1.1 on); older runs and the shipped examples have none and stay valid. Why: the recommendation named an offer nobody had drafted.
- **C2. The verifier checks the offer like the copy.** Every claim whose `where` starts with `offer` is traced and listed in `07-verify.json` → `claims` with the same text; `check_step.py` names any offer claim left out. A gated offer's form fields are as few as the goal needs; an offer marked `exists` is checked at its `lives_at`.

## Polarise run fixes (1.2.6)

From the Polarise run (2026-12-14). Tests: `tests/test_polarise_fixes.py`.

- **V168. Proof goes in a note beside the line, never inside it.** From 1.2.6 a copy field carries its facts' proof as `proof: [{"id": "P14", "words": "<the source's words the line uses>"}]` (the offer: `offer.proof`); a `{P14}` tag inside a line fails the code check. In a copy language other than English, a proof point's words come from its quote in that language in the brand file (V169), so no English lands inside a German line; a proof point without one is not used as a fact there. Code builds the claims from the notes and checks each note's words are in its line and word for word in its source (V85, V127). *Source:* the Polarise run (2026-12-14, 1.2.5), German lines carried English proof tags and quotes, and the owner had to ask at checkpoint 3 for them to be translated; owner's decision 2026-12-14.
- **V179. English is the master copy; each market gets an adapted version.** Hooks, body, CTAs and claims are written in English first; each market gets its own lines, as a native copywriter there would write them (own idioms, rhythm, tone), never matched one to one; only the offer and the verified claims stay, no new claims (German: formal "Sie"). The verifier compares offer and claims, never words. Never a stop. *Source:* the owner, 2026-12-14 (run 8's English read as a translation).

## English first in every run (1.2.8)

Tests: `tests/test_polarise_fixes.py`.

- **V180. Every run writes the English master first, Quick included.** The copywriter writes the English copy, then each market version natively in the same copy pass, before checkpoint 3 (V179); no second-language pass after checkpoint 3. The copy step stays lean: short pieces (V127), the market version only for the fields of V85, the Quick copy budget 5 minutes (was 4). *Source:* the owner, 2026-12-14.

## The LangChain run fixes (1.2.9)

From the LangChain run (2026-12-17). Tests: `tests/test_results_file.py`, `tests/test_langchain_fixes.py`.

- **V185. Copy is a placeholder; the verifier checks facts and claims only.** Angle, hook, keywords, one CTA; the strategist lists few copy pieces (ad A, ad B, landing, offer, at most one more the channel needs). The verifier fails only an unsupported or implied fact, a changed offer or new claim in a market version, and a misleading claim or comparison; tone, wording and phrasing are never a fail, so there is no creative rework round. *Source:* the owner, 2026-12-17.
