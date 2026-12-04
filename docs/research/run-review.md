# Whole-run review: a leaner flow (final proposal)

Status: **approved by the owner on 2026-12-04, with option C for the verifier (section 3) and the conditions below. Not built.** Built on the plan-balancing branch after balancing, released together as 1.2.0 (see `docs/handover.md`). Balancing (`plan-balancing.md`) is built in another session; this doc only says where it sits.

## Conditions (owner, 2026-12-04)

1. **Built after the balancing build is approved.** Both touch step 8 and `cl-simulate`.
2. **Every run records minutes per step, coordinator time included.** This is permanent and has a test: `cl-check-step <run> checkpoint` fails a finished step, or coordinator work, with no timing.
3. **After the build:**
   - one real Quick run, measured against the estimate (about 25 minutes, see 4);
   - a Perplexity before/after showing plan quality at least as good: same or higher chance at the target, the same number of options, every number sourced.
4. **Agreed:**
   - merge checkpoints 3 and 4;
   - fold SEO, the simulator and the monitor into other steps.

## Data used

- **Minutes:** only the quick Perplexity run records time per pass (V41). It used 3,075 s against a 35-minute target.
- **Pass counts:** the other 10 runs (3 shipped examples, the full Perplexity run, 7 archived runs).
- **Verifier results:** all 59 failed claims in 11 runs' verifier rounds (`raw/07-verify-r*.json`), each one sorted by hand.
- **Not measured anywhere:** the coordinator's own time. Condition 2 fixes this.

## 1. Where the time goes

### Quick Perplexity run (measured)

| Step | Seconds | Share |
|---|---|---|
| Research, waves 1 + 2 (parallel, wall time) | ~300 | 10% |
| 06 Strategist (first 257, checkpoint 121, narrow 60) | 438 | 14% |
| 06a Challenger | 133 | 4% |
| 06b SEO | 160 | 5% |
| **07 Copywriter** (first 342, rework 240) | **582** | **19%** |
| **07 Verifier** (first 300, rework 444) | **744** | **24%** |
| 08 Media planner | 403 | 13% |
| 08 Simulator | 136 | 4% |
| 09 Monitor | 175 | 6% |
| **Total** | **3,075 (51 min)** | |

- **Copy and verification take 43% of the run.** After research, every step runs one after another.
- **The first passes alone take 35 minutes.** That is the whole quick target before any rework.

### Full runs (back-calculated)

Full runs record passes, not minutes. I took the quick run's per-pass minutes for the steps whose caps are the same in both sizes (strategist, challenger, copywriter, verifier, simulator). Research is what remains of each run's measured total.

| Run | Total | Passes | Research (remainder) |
|---|---|---|---|
| KUKA | 60 min | 19 | ~12 min |
| Claude Design | 63 min | 23 | ~8 min |
| Perplexity, full | 92 min | 37 (rename pass, 4 verifier rounds) | – |

So a clean Full run today is about 60 minutes: research 8–12, strategy about 7, copy and verify about 25 to 35 (two rework rounds are always run), step 8 about 12.

## 2. Problems

1. **The verifier never passes on its first round.**
   - Round 0 said `rework` in 11 of 11 runs.
   - 5 of the 7 later rounds failed again, mostly on lines the copywriter had just rewritten.
   - The narrow round (V40) still took 444 s.
2. **What the verifier finds, all 59 fails:**

   | Kind | Fails | Example |
   |---|---|---|
   | Ad copy goes beyond its cited source (scope, wording, generalising) | 32 | "six years" warranty for the whole robot; the source says drivetrain |
   | Strategy text (message, hook, `*_why`) checked as copy | 16 | KUKA "the target role reads these titles": not in the media kits |
   | No source at all | 6 | "free of charge"; "we follow up after the form" |
   | The cited proof point is not on its page | 5 | Claude Design "site capture"; a 31% figure the release doesn't contain |
   | Second-language meaning drift | 2 | "Fewer people" for a staff shortage |
   | Unfair competitor comparison | 1 | SEO meta implying a named competitor lacks a feature |

3. **Copy is on the critical path but doesn't change the plan's numbers.** Only gating (gated or ungated) links them, and gating is asked at checkpoint 3 today (V34).
4. **Step 8 simulates three times:**
   - the media planner runs `cl-simulate` (V37);
   - the simulator runs it again;
   - the monitor replays it day by day.
5. **Research isn't tied to what the balance needs.** There is no capacity per channel today (balancing, condition 1).
6. **The research spot-check comes too late.** The verifier spot-checks research at step 7, after checkpoint 2. That is too late to change the plan, and it picks claims at random rather than the numbers the result depends on.

## 3. Option A: drop the verifier?

You asked to compare **A**, where the copywriter self-checks with a code check and no agent, with **B**, the facts-only verifier from the first draft.

| | A: copywriter + code check | B: facts-only verifier, one round | **C (recommended): A's rules + one independent pass** |
|---|---|---|---|
| How claims are written | Only `P#` proof points | Any sourced claim | Fact parts quoted word for word from a `P#` (or a cited research quote), tagged `{P7}`; nothing else factual |
| Code check | Every tag on the list; risk words (superlatives, "free", "guaranteed", competitor names, untagged numbers) | – | The same, plus: tagged text must appear in that `P#`'s quote |
| Agent check | none | One Haiku pass, all claims | One Haiku pass, no rounds, only what code can't judge: is the `P#` on its page, and does untagged text imply a fact |
| Fixes | Copywriter's own | Fix applied word for word, code-checked | Same as B |
| Of the 43 ad-copy fails in past runs, caught by code | ~6 (no source) + some risk words, **about 10 of 43** | – | Most of the 32 "beyond its source" (no paraphrase of facts allowed) + 6 + risk words, **about 35 of 43** |
| Left to the agent | – (the 33 others ship) | all 43 | proof point not on its page (5), drift in untagged text, translations (2) |
| **Wall time** | 0 s | ~3 min, **off the critical path** (beside step 8) | ~2 min, off the critical path |
| What the plan loses | Competitor facts (Perplexity's price hook rests on competitors' published prices, not on `P#`) unless research quotes are allowed | – | Nothing: research quotes are allowed as tagged facts |

**Why not A alone.**
- **Speed.** Once copy runs beside step 8 (L5), the verifier no longer adds wall time, so dropping it saves about 0 minutes.
- **Risk.** The code check would have let about 33 of the 43 past ad-copy fails through, including the warranty scope and "free tier" claims, which are UWG and FTC risks.
- **Best practice.**
  - Ad law asks for evidence before publishing: FTC, "Advertisers must have evidence to back up their claims" ([FTC](https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business)); CAP Code 3.7, "marketers must hold documentary evidence to prove claims" ([ASA/CAP](https://www.asa.org.uk/type/non_broadcast/code_section/03.html)); UWG §5, misleading means "unwahre Angaben" ([§5 UWG](https://www.gesetze-im-internet.de/uwg_2004/__5.html)).
  - A model checking its own work is weak: "LLMs struggle to self-correct their responses without external feedback" ([Huang et al. 2023](https://arxiv.org/abs/2310.01798)), and evaluators favour their own outputs ([Panickssery et al. 2024](https://arxiv.org/abs/2404.13076)).
  - That is the maker-checker principle ([overview](https://en.wikipedia.org/wiki/Maker-checker); I found no regulator's page that loads, so that link is background only).

**Why C over B.** C is about a minute faster than B. More importantly, the rule "quote facts, don't paraphrase them" prevents the largest kind of fail instead of finding it afterwards. That is why rounds aren't needed.

**What C costs the copy.** Fact clauses read like the source ("$5 per 1,000 successful requests"). You decided copy is an example people rewrite, so that is acceptable. Angle, hook and keywords stay free.

## 4. Proposed leaner flow

```
Setup (CP0)
Research waves 1+2 (market researcher adds capacity per channel; SEO keywords and backlinks on organic/mixed)
06 Strategist + cl-simulate --balance (other session) → 06a Challenger (also checks the plan's reasoning)
CP1, CP2 (gated/ungated now asked here, with the offer)
        ┌── 07 Copy (working copy, tagged facts) → code check → 1 independent pass (option C)
        └── 08 Media planner (prices, rebalance, sources of the 3 most sensitive inputs, final sim + daily)
CP3: copy and budget together
10 Recommendation (coordinator)
```

### Changes and what each one could cost the plan

| # | Change | Could the plan lose? | How it's kept |
|---|---|---|---|
| L1 | **Strategy text moves out of the verifier.** `*_why`, message and hook cite finding IDs or `P#`, checked in code. The challenger, before checkpoint 2, checks that each cited finding says what the line says. | The 16 strategy fails were real reasoning errors (KUKA channel_why), so dropping the check would weaken the plan | Not dropped, moved earlier: errors are found before checkpoint 2, where they can still change the plan |
| L2 | **Working copy.** A and B (test variable only), landing headline, offer line, one CTA, form fields, offer title and outline. Second language for these fields only. | A ready landing-page body, extra CTA wordings, reply drafts. Nothing the simulation uses (it never reads copy text) | Creative matters for results: Nielsen puts creative as "the single most important factor" ([Nielsen 2017](https://www.nielsen.com/insights/2017/perspectives-want-a-successful-ad-get-creative/)). The plan's numbers assume benchmark creative; your own creative is what decides it, which is why the copy is an example |
| L3 | **Option C**, one pass, no rounds; open items go to "to confirm" | A fix that the copywriter rewrites instead of applying could slip through | Only the verifier's fix, word for word, passes the code check; anything else goes back to one narrow recheck |
| L3b | **The research spot-check moves to step 8.** The media planner opens the sources of the 3 inputs the sensitivity check ranks highest (quote and date) | The random 3–5 spot-checks at step 7 | Better aimed: the checks land on the numbers the result depends on. Units and currency stay in code (V23, V38) |
| L4 | **SEO folded in.** Keywords, volumes and backlink candidates go to the market researcher (wave 1, parallel; when mode is decided at CP2, one narrow pass beside copy). Titles and metas go to the copywriter | Depth of keyword and backlink research | Same research, done by the agent that already searches keywords, with web tools (the copywriter has none) |
| L5 | **Copy beside step 8.** Gating moves to checkpoint 2; checkpoints 3 and 4 merge | The simulation once used the CP3 gating answer | Gating is set at CP2, before either starts, so both use the same answer. Copy never fed the numbers otherwise |
| L6 | **One simulation step.** `cl-simulate` (after the balancing build) reports per option: stop-rule trigger days at P10/P50/P90, the fatigue day, and the day an A/B result can be called (sample size). The media planner runs it with `--daily` | The monitor's written play-out | Same model and numbers as today; the monitor already only read `cl-simulate` output. 2–3 options stay |
| L7 | **Research serves the balance.** Per channel: cost per result with unit, capacity with source, learning budget. Content and ads analysts end with "what this changes in the plan" | – | Adds; nothing removed |
| L8 | **Balancing** (other session): one `--balance` at step 6, a rebalance at step 8 | – | Raises the plan to 70% |
| L9 | **Coordinator timed** (condition 2) | – | – |

Research depth, caps and agents stay unchanged. The challenger stays.

### Time per step

| Step | Quick now (measured) | Quick lean (estimate) | Full now (back-calc.) | Full lean (estimate) |
|---|---|---|---|---|
| Research | 5 | 5.5 | 8–12 | 9–13 |
| Strategy + balance + CP2 narrow passes | 7.3 | 8.5 | 7 | 9.5 |
| Challenger | 2.2 | 2.7 | 2.2 (new since) | 2.7 |
| SEO | 2.7 | 0 (folded) | 2.7 | 0 |
| Copy + verify | 22 | 7–8, **in parallel** | 25–35 | 8, **in parallel** |
| Step 8 (planner, simulator, monitor) | 11.9 | 8.7 | 12–15 | 10–11 |
| **Total (critical path)** | **51** | **about 25** | **about 60** | **about 32 (28–38)** |

- The first draft said 24 minutes for Quick. It is now **about 25**, because L1 and L3b add work to the challenger and step 8.
- If copy and verify took twice the estimate, they would still sit beside step 8, and Quick would stay under 30 minutes.
- None of this counts the coordinator's time (condition 2 measures it).

## 5. Best practice: the order of planning

- **Objective, then budget from the objective, then message and media.**
  - The objective-and-task method sets budgets "based on the objectives set for activities planned".
  - The advertising plan runs objectives → strategy → budget → message and media → execution → assessment ([OpenStax, Principles of Marketing, 14.2](https://openstax.org/books/principles-marketing/pages/14-2-major-decisions-in-developing-an-advertising-plan)).
  - Campaign Lab follows that: research, then the strategy with a target, a budget balanced to reach it (L8), then message and media.
- **Media and creative in parallel after the brief:** I found no source I could open that says this (Think with Google's pages on it are gone, and IPA's briefing guide is a summary page only). L5 is therefore **a design choice**, from the dependencies: copy doesn't feed the numbers, and step 8 doesn't need the copy.
- **Media matters for results too:** Nielsen's 2017 work says the effect of media on sales has "increased to 36% from 15%" ([Nielsen](https://www.nielsen.com/insights/2017/when-it-comes-to-advertising-effectiveness-what-is-key/)). That supports spending the run's time on the plan and the budget. The often-quoted "creative is 47%" figure I could not find on Nielsen's own page, so it isn't cited.

## 6. Rules and their sources

| Rule | Source |
|---|---|
| Facts in copy are quoted from a source, tagged, and checked in code, plus one independent pass | FTC; CAP 3.7; UWG §5 (above); Huang et al. 2023 and Panickssery et al. 2024 (independent check); run logs (32 of 43 ad fails were paraphrase beyond the source) |
| Copy is working copy | Owner's decision, 2026-12-04; Google tests variants itself, "Google Ads tests different combinations" ([Google Ads Help](https://support.google.com/google-ads/answer/7684791)) |
| No verifier rounds; the fix is applied word for word | Run logs: round 0 failed 11 of 11; 5 of 7 later rounds failed on rewritten lines |
| Strategy reasoning checked before checkpoint 2 | Run logs: 16 of 59 fails were strategy text, found only after checkpoint 2 |
| The research check goes to the most sensitive inputs | Value of information: measure the most uncertain input first ([Hubbard, ch. 5](https://www.oreilly.com/library/view/how-to-measure/9781118836446/c05.xhtml), cited in `key-metric-targets.md`) |
| Budget from the objective, then message and media | OpenStax 14.2 (objective-and-task) |
| Copy beside step 8 | Design choice (no outside source found) |
| One simulation step | V37 already simulates at step 8; the monitor only read `cl-simulate` output. Design choice |
| Capacity per channel | Balancing condition 1 (owner, 2026-12-04) |
| 70% and balancing | `key-metric-targets.md`, `plan-balancing.md` (approved) |

## 7. Open questions, with suggested answers

1. **Option C for the verifier?** Suggested: yes (section 3).
2. **Full runs also one pass, no rounds?** Suggested: yes, the same for both run sizes.
3. **Second-language version in working copy?** Suggested: yes for ad and landing fields (rules.md, Purpose); no for organic drafts.
4. **The fact-tag format (`{P7}` in copy text, stripped on the page)?** Suggested: settle it in the build, with the dashboard test showing no tags.
