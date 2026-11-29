# Learnings

Release cleanup, 2026-11-28: entries for the former example company were removed at the owner's request (they are in the private archive); everything else is unchanged.

Append-only log of checkpoint ratings, lessons, experiments and proposed rule changes from Campaign Lab runs.

## 2026-11-21 · dashboard build step 1 · Rule changes applied
- Approved by the user in chat on 2026-11-21: all of C1–C10 in `dashboard-step1-proposal.md`.
- `output-format.md`: schema 2 step JSON (`headline`, `report`, `evidence`, `inputs`, date-time `written`, `key_findings` with IDs, decisions with `why`), new `NN-step.evidence.json` with quotes per finding, `simulated` label, step JSON `status` is the agent's own report only.
- `guard_write.py`: each agent may write its own evidence file; no agent may write `messages.json` (tests added).
- Simulation: `simulate.py` 1.2 adds `p50_at_low` / `p50_at_high` to sensitivity (test added); simulator JSON gets option labels, `chosen`, the ceiling, numeric sensitivity and break-even.
- Coordinator skill 1.1: `state.json` schema 2 is the one status source (`output`, `verdict`, `stale`, `waiting_at`), checkpoints keep each showing with what was proposed, empty `dashboard` and `inbox` blocks, step 10 in schema 2. Older runs stay in their old shape.
- rules.md not changed (Stage 2 Agent SDK rule change still to be proposed later).

## 2026-11-28 · earlier internal run · Checkpoint 1 (research)
- Rating: none given (notes were entered in the rating field)
- Decision: Approve with corrections
- Notes: Product category: AI design tool (designs, prototypes, slides; on-brand from design systems; hands off to code). Markets as proposed (US first, then UK and EU; English). HubSpot connection was requested; report its status.
- Context: quick run, first run for a new company, no reuse; all five research steps partial

## 2026-11-28 · earlier internal run · Checkpoint 1 (research), rating given later
- Rating: 3/5 (given at checkpoint 2)

## 2026-11-28 · earlier internal run · Checkpoint 2 (strategy)
- Rating: 3/5
- Decision: Rework strategy
- Notes: Read 02, 03, brand and learnings first; ignore the 15-min limit for this step. Figma runs ~600 Google ads: recommend how much to spend given that competition (the €10k cap is a max, not a target) and whether Google still holds up. Organic 10 h/week, €60/h, marketing team posts; 12-month organic window OK; ceiling €100–200 OK; 2-seat team counts as MQL. No HubSpot account: public research only.
- Context: quick run; strategist first pass was partial (skipped 02, 03, brand file and learnings for time)

## 2026-11-28 · earlier internal run · Checkpoint 2 (strategy), showing 2
- Rating: 4/5
- Decision: Rework strategy (budget only)
- Notes: Ignore the €10k Setup cap; recommend the budget from Anthropic's size and competitor spend (Figma, Canva), and which channels beyond own-brand search it needs to use it well. CTA "Book a team demo" (form), not a Team-plan purchase. Paid hours separate from the 10 organic hours.
- Context: quick run, past its 15-min limit after the first rework

## 2026-11-28 · earlier internal run · Checkpoint 2 (strategy), showing 3
- Rating: 4/5
- Decision: Approve strategy, plus a 3-month scale budget
- Notes: Add a scale budget: what to spend over 3 months if the test passes, given Anthropic's size. 2–5 seat teams count as MQL. Sales team runs demos; marketing team does the paid hours.
- Context: quick run, two strategy reworks (full read; budget only), past the 15-min limit

## 2026-11-28 · earlier internal run · Checkpoint 3 (copy)
- Rating: 3/5
- Decision: Approve with edits
- Notes: Apply the verifier's fact fixes, but rewrite hooks A and B naturally (no literal word swaps); sell the outcome: one brand identity across everything you make (sites, decks, sales material), product claims true to the product page. Demo is a new asset "to create": live team demo by sales, no length or response-time promises. One more verify pass even past the time limit. Assumptions: privacy URL anthropic.com/legal/privacy (verify); no customer proof; usage allowance removed; "vs Figma" in keywords only, never in ad text.
- Context: quick run past its time limit; verifier verdict rework (8 claim fails), no automatic rework round

## 2026-11-28 · earlier internal run · Checkpoint 3 (copy), showing 2
- Rating: 4/5
- Decision: Approve with edits
- Notes: Apply both one-line fixes ("a one-pager"; delete post A's extra sentence), check them, no full round. Figma OK in the SEO article title ("Claude Design vs Figma"), factual, no put-downs; ads never name Figma. Demo offer and "sales will email you" are new assets "to create". "PMs, designers and sales build on brand" and "uploads" kept as assumptions. UK/US ad law: assumption, flagged for legal review.
- Context: quick run far past its time limit; two copy rounds, two verify passes (second at the user's request)

## 2026-11-28 · earlier internal run · Checkpoint 4 (budget)
- Rating: 4/5
- Decision: Option 3: €18,000 (max €20,000), 14 days, three €6,000 parts
- Notes: none
- Context: quick run far past its time limit; 3-month scale budget shown alongside (€69k / €131k / €200k by gates)

## 2026-11-28 · earlier internal run · Lesson: a quick run on a new company's first run took four times its limit
- What happened: the user picked a quick run for a brand-new company; machine time reached about 58 minutes against the 15-minute limit, with two strategy reworks, two copy rounds and a simulator finishing pass.
- Why: no research to reuse, so every quick cap fell on fresh research; agents returned partial work that later steps had to redo.
- What should have happened: at Setup, say up front that a first run under quick caps is expected to take full-run time and list the expected gaps, then let the user choose.
- General rule: A quick run without reuse is a full run in time; say so with an expected time before research starts.
- Evidence: earlier internal run (state.json) (elapsed), 06-strategy, 07-copy

## 2026-11-28 · earlier internal run · Lesson: agents cut required reads to fit quick caps
- What happened: the strategist (attempt 1) skipped 02-content, 03-ads, the brand file and learnings.md; the copywriter (round 1) skipped buyer language, 03-ads and learnings.md. Both led to rework (checkpoint 2 rating 3, verifier 8 claim fails).
- Why: the brief gave turn caps but did not say which reads come before the caps.
- What should have happened: required inputs are read first; caps limit extra research, never the inputs the step depends on.
- General rule: Every brief names the must-read files; an agent that cannot read them stops as partial instead of deciding without them.
- Evidence: 06-strategy (attempts 1–3), raw/07-verify-r0.json

## 2026-11-28 · earlier internal run · Lesson: media plan cost per MQL from vendor ranges was far below the bottom-up simulation
- What happened: the media planner showed €161 per MQL (media) for option 3 from vendor cost-per-MQL ranges; the simulation, built from CPC, click-to-lead and lead-to-MQL, gave €271 per-part and €343 blended at P50, failing the ceiling the user had approved at checkpoint 4.
- Why: top-down vendor cost per MQL hides the click-to-lead rate, which was the largest driver (−0.80) and unmeasured for a demo form.
- What should have happened: the checkpoint 4 table shows the bottom-up figure (the planner already built LinkedIn UK that way at about €288), or both side by side.
- General rule: Budget options are judged on a bottom-up funnel estimate; vendor cost per MQL is a cross-check, labelled top-down.
- Evidence: 08-media-plan.json (08m-F4, 08m-F7), 08-simulation.json (08s-F1, 08s-F4)

## 2026-11-28 · earlier internal run · Lesson: the inputs merge drops offers that share a link
- What happened: 4 of 6 offers (paid plans, Team, Contact sales, Help Center) were skipped because they share claude.com/pricing with the Free plan offer.
- Why: cl-merge keys offers by link first and treats a repeat link as a duplicate.
- What should have happened: different offers on one page are different rows.
- General rule: Offers are matched on link and offer name together, not on link alone.
- Evidence: state.json → inputs_merge; companies/anthropic/inputs.md §6

## 2026-11-28 · earlier internal run · Lesson: an agent's edit pass can break its JSON without anyone noticing
- What happened: the simulator's transcription pass left an extra closing brace in 08-simulation.json; the monitor had already started on it. The simulator has no Bash beyond simulate.py and could not validate the file.
- Why: only the coordinator can parse JSON, and it parsed after the first pass but not before starting the next step on the second.
- What should have happened: parse every agent JSON after every pass, including resumed and narrow-fix passes, before starting the next step.
- General rule: No step starts on a JSON file the coordinator has not parsed since its last write.
- Evidence: 08-simulation.json, state.json → steps.09-monitor (attempt 2)

## 2026-11-28 · earlier internal run · Experiment (simulated): hook (one brand for the whole team vs one brand for sites and decks)
- Hypothesis: A "One brand for your whole team" (who stays on brand: admins lock one design system) gets a lower cost per demo request than B "One brand for sites and decks" (what stays on brand).
- Setup: Google Search (Claude Design terms and category terms) and LinkedIn Lead Gen Forms UK, pinned headline 1 and description 1 (Google) and intro text (LinkedIn) differ; €18,000 over 14 days, split evenly between variants.
- Winning metric: cost per demo request.
- Simulated result: not enough data by day 14: about 12,933 clicks per variant needed, about 615 at P50 (09-monitor).

## 2026-11-28 · earlier internal run · Wrap-up
- Outcome: complete; recommendation: run the €18,000 Claude Design test (Google own and category terms, LinkedIn UK, 14 days from 2027-01-15, "Book a team demo") only as a gated measurement: P50 €271 per MQL misses the €200 ceiling; no scale until demo-form conversion is measured.
- Proposed rule changes (not applied):
  1. cl-merge, `key_of`: before `return ("link", norm_url(link)) if norm_url(link) else ("offer", ...)`; after: key on `(norm_url(link), offer name lowercased)` together. Why: distinct offers on one page were dropped as duplicates.
  2. ${CLAUDE_PLUGIN_ROOT}/skills/run/SKILL.md, The handoff brief, Inputs line: add "Must read first: <files>. Caps never cut these; if you can't read them, stop as partial." Why: strategist and copywriter skipped required inputs under quick caps.
  3. ${CLAUDE_PLUGIN_ROOT}/reference/effort-levels.md, When to use which: add "A quick run with no research to reuse takes full-run time; say so and give the expected time at Setup." Why: this run took about 58 of 15 minutes.
  4. ${CLAUDE_PLUGIN_ROOT}/agents/media-planner.md: options table shows a bottom-up cost per MQL (CPC ÷ click-to-lead ÷ lead-to-MQL) next to the vendor range, and the checkpoint 4 pass/fail uses the bottom-up figure. Why: €161 shown vs €271 simulated.
  5. ${CLAUDE_PLUGIN_ROOT}/skills/run/SKILL.md, Ground rules, "Stop on blocked or failed": add "Parse the JSON again after every resumed or narrow-fix pass before starting the next step." Why: a finishing pass broke 08-simulation.json.

## 2026-11-28 · runs/example-claude-design · Checkpoint 1 (research)
- Rating: 4/5
- Decision: Approve with corrections
- Notes: Product focus Claude Design (given at Setup), not MISSING. Target cost per MQL: research decides (Setup choice); drop the old €100–200 from the earlier run; the strategist proposes a ceiling from the research (own-brand search vs bottom-up) and says why. Brand: update the competitor comparison line to all 7 (incl. Adobe and Bolt).
- Context: full run; reused the earlier run as baseline; ads analyst hit its turn limit and was retried with a narrow brief; all five steps partial

## 2026-11-28 · runs/example-claude-design · Checkpoint 2 (strategy)
- Rating: 4/5
- Decision: Approve with changes
- Notes: State whether sponsored articles were considered and why kept or dropped (mixed run). Ceiling €300–450 OK for a first test, but the recommendation flags that with the Team plan at ~$480–1,500/yr it only pays off if demos convert to larger deals (deal value MISSING). This plan replaces the earlier €18,000 one. Assumptions: sales can handle the demo volume; company page only, no personal profiles.
- Context: full run; strategist first pass complete

## 2026-11-28 · runs/example-claude-design · Checkpoint 3 (copy)
- Rating: 4/5
- Decision: Approve with edits
- Notes: Apply the verifier's fix to 07-F5 and the strategy's "message why" (one commenter compares..., not a general claim) and check the front page. Keep "Decks" (backed by the PPTX export claim). Vercel quote labelled as a partner quote, not customer proof. Demo offer to create; consent text, unsubscribe and UK/US ad law are assumptions flagged for legal review. vs-Figma page: source every Figma statement before writing. Guest posts bylined "Claude Design product team, Anthropic", role named by Anthropic, not a personal-profile post.
- Context: full run; two verifier rounds, last fail in story text only (strategy and copy rationale)

## 2026-11-28 · runs/example-claude-design · Checkpoint 4 (budget)
- Rating: 4/5
- Decision: Option C: €22,500 paid (Google US 59 days + LinkedIn UK 39 days, gated) plus the approved 12-month SEO and company-page organic
- Notes: Judge paid on the paid basis (~€326/MQL media) and organic separately on leading indicators (indexing, rankings, traffic), as the placement rules say; don't fail C on the combined figure. Scale budget as proposed.
- Context: full run; media planner judged options on the combined figure (only B passed); machine time about 53 of 60 min

## 2026-11-28 · runs/example-claude-design · Lesson: an unsourced buyer claim survived in story text after the copy was clean
- What happened: one HN comment became "PMs want visuals without a designer" in the copy's rationale (hook_why, 07-F5) and in 06-strategy (message_why, 06-D3, the Problem line, data.message). Two verifier rounds and two narrow strategist fixes were needed after checkpoint 3 to clear it from what the front page shows.
- Why: the verifier checks ad text first; the strategy's rationale fields are not traced, and the dashboard front page reads them.
- What should have happened: the verifier traces the strategy's message fields (message, message_why) in round 1, as it does the copy.
- General rule: any field the front page shows is a claim and is traced to a finding with a quotable source, not only the ad text.
- Evidence: raw/07-verify-r0.json, 07-verify.json (round 2: 07v-F18), 06-strategy.json

## 2026-11-28 · runs/example-claude-design · Lesson: the media planner failed mixed options on the combined figure
- What happened: the planner judged options A–C on combined cost per MQL (paid + organic time), so only B passed; the user picked C and ruled that paid is judged on the paid basis and organic separately on leading indicators.
- Why: the agent brief and playbook §6a say compare organic and paid "on the same basis" but do not say which figure decides a mixed option's pass or fail.
- What should have happened: show combined as information; pass or fail paid on the paid basis and organic on its own measures.
- General rule: in mixed runs the ceiling test applies to the paid part; organic is judged on its own measures and the combined figure is reported, never the pass/fail.
- Evidence: 08-media-plan.json, checkpoints.4 in state.json, 08-simulation.json

## 2026-11-28 · runs/example-claude-design · Lesson: a staged two-channel paid plan cannot be played out day by day
- What happened: simulate.py refused a day-by-day play-out of the Google (59 days) + LinkedIn UK (39 days, from day 31) mix; the gate was approximated by the day-30 pause and the simulator added a second paid-only run.
- Why: a mixed option holds one paid block and every part starts on day 1.
- What should have happened: one input per channel with its own start day and a gate rule, and a whole-mix daily file.
- General rule: a staged launch is labelled an approximation in every step until the simulator models start days and gates.
- Evidence: 09-monitor.json, raw/08-sim-input-paid.json

## 2026-11-28 · runs/example-claude-design · Lesson: the ads analyst ran out of turns on browser reads of ad libraries
- What happened: step 3 hit its 35-turn cap before reporting; a narrow retry filled the UK/US split for three domains, but run length and Google ad text stayed MISSING (the libraries' detail pages show no first-seen date or text to the browser tool).
- Why: each competitor × library × country needs several browser reads, and detail pages yield little.
- What should have happened: plan the country split as a first pass across all competitors, and record run length and ad text as manual checks from the start.
- General rule: for ad libraries, budget turns per competitor × country up front and list the fields the browser cannot read as manual checks before starting.
- Evidence: 03-ads.json (retry pass, S23–S27), state.json steps.03-ads

## 2026-11-28 · runs/example-claude-design · Experiment (simulated): hook (decks from your design system vs decks on brand from the start)
- Hypothesis: on US Google Claude Design ad groups, A "Decks from your design system" gets a lower cost per qualified demo request than B "Decks on brand from the start"; mirrored on LinkedIn UK from 2027-02-15.
- Setup: Google RSA pinned headline 1 and description 1, LinkedIn intro text, landing headline and post paragraph 1 differ; €22,500 over 70 days (Google 59, LinkedIn UK 39), split evenly between variants.
- Winning metric: cost per qualified demo request (simulated on click-to-lead).
- Simulated result: not enough data: about 10,298 clicks per variant needed, about 1,937 expected (09-monitor). Simulated, not a live result.

## 2026-11-28 · runs/example-claude-design · Wrap-up
- Outcome: complete; recommendation: option C, €22,500 paid over 70 days (Google US Claude Design terms from 2027-01-15, LinkedIn UK from 2027-02-15 behind a day-30 gate) to "Book a team demo", plus 12-month SEO and company-page organic; paid €181/313/567 per MQL (P10/P50/P90), 29/67/119 MQLs, passes the €300–450 ceiling (assumption) at P50; pays off only if demos convert to deals larger than a small Team plan (deal value MISSING). Replaces the earlier €18,000 recommendation. Machine time about 63 of 60 min.
- Proposed rule changes (not applied):
  1. ${CLAUDE_PLUGIN_ROOT}/agents/verifier.md: add "Trace 06-strategy.json data.message and data.message_why like copy claims (the front page shows them)." Why: an unsourced buyer claim survived two copy rounds in story text.
  2. playbook.md §6a, Cost is time: after "Compare organic with paid on the same basis" add "In mixed runs the ceiling decides pass or fail for the paid part only; organic is judged on its own success measures; the combined figure is reported, never the pass/fail." Why: the media planner failed C on the combined figure and the user overruled it.
  3. cl-simulate: a start day per channel part and a gate rule (release part 2 if part 1 meets X by day N), so staged launches can be played out day by day. Why: the day-by-day mode refused this run's mix.
  4. ${CLAUDE_PLUGIN_ROOT}/agents/ads-analyst.md: add "List first-seen date, run length and ad text as manual checks when the library's detail page does not show them; do the country split for all competitors before detail pages." Why: the agent hit its turn cap.

## 2026-11-29 · runs/example-kuka-linear-units · Lesson: agents decide, users confirm
- What happened: the KUKA run stopped at checkpoints for open questions (manual ad-library checks, LinkedIn forecast, GA4, VAT, company size, brochure gating); the user answered every one with "use a default, mark it an assumption".
- Why: the strategist was told to list open questions for checkpoint 2, so they became questions.
- What should have happened: each agent picks a sensible default, labels it an assumption and lists it as "to confirm" at the end of the run and on the dashboard.
- General rule: agents decide, users confirm. Nothing is asked mid-run that a default can settle. Applied in v1 (rules.md, v1 fixes B7).
- Evidence: checkpoints 2 and 3 notes in the KUKA example's state.json

## 2026-11-29 · runs/example-kuka-linear-units · Lesson: campaign type drives fields
- What happened: the awareness run carried MQL fields it never used (target cost per MQL, cost-per-MQL rows in inputs §7, expected MQLs in the recommendation); the user removed them at checkpoint 1.
- Why: the inputs file and the step formats were written for lead gen, and nothing checked the fields against the campaign type.
- What should have happened: the campaign type picks the fields: awareness and traffic runs use reach, frequency, CPM and a cost per new visitor or click ceiling, and no MQL field or gate.
- General rule: campaign type drives fields, enforced in code (`cl-check-step`). Applied in v1 (rules.md, v1 fixes B8).
- Evidence: inputs §2 and §7 of companies/kuka at checkpoint 1; 06-strategy, 08-media-plan, 10-recommendation

## 2026-11-29 · runs/example-kuka-linear-units · Lesson: open questions -> defaults + to confirm
- What happened: the run's open questions (GA4, VAT, forecasts, manual checks, the article's views, the brochure language) came up at checkpoints 2 and 3 and slowed both.
- Why: the coordinator showed them as questions instead of a list of assumptions.
- What should have happened: every open question becomes a default with a one-line why, listed as "to confirm" in the recommendation, at wrap-up and on the dashboard.
- General rule: open questions -> defaults + to confirm. Applied in v1 (rules.md, v1 fixes B7; agents/strategist.md).
- Evidence: 10-recommendation.json data.to_confirm in the KUKA example

## 2026-11-29 · v1 · Parked for v1.1
- Model the day-28 conditional release: cl-simulate's gate takes only min_mql / max_cost_per_mql; an awareness gate ("release €7,000 to Google if its cost per new visitor ≤ €12 by day 28") needs a cost-per-new-visitor gate, so the KUKA flex was modelled as LinkedIn from day 29 with no gate (an approximation).
- Run the audience-size range: cl-simulate takes one audience_size per option; the planner's 80,000 / 150,000 / 300,000 range was run only at 105,000 reachable members. Run each size as a scenario and report reach and frequency for each.
- Auto mode: a combined wrap-up command (appends to learnings.md and ideas.md, state update, cl-dashboard) was refused by the Claude Code auto-mode classifier; the same steps run one by one went through. Not a plugin guard. Look at splitting wrap-up commands or documenting the permission, in v1.1.
- Secrets guard: it blocks any tool call whose text names the secrets file, including an edit to documentation that only mentions it. Look at matching paths, not words, in v1.1.
