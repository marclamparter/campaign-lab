# Campaign Lab: lessons archive

The lessons that changed how Campaign Lab works, kept here when a release applies them. Each one is also in `plugins/campaign-lab/templates/project/learnings.md` (copied into every new project) and, as a rule, in `plugins/campaign-lab/reference/rules.md` ("v1 fixes").

## Principles from v1 (2026-11-29)

1. **Agents decide, users confirm.** Setup asks only what research cannot decide; open questions become defaults.
2. **Campaign type drives fields.** Awareness and traffic runs have no MQL fields or gates; `cl-check-step` enforces it.
3. **Open questions -> defaults + to confirm.** Every default is listed as "to confirm" at the end of the run and on the dashboard.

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

## 2026-11-30 · runs/example-perplexity-search-api · Parked for 1.2
- Organic sign-up forecast: organic leads (sign-ups) per month for a self-serve product, next to the paid sign-ups, so a mixed run's organic part has a sign-up figure and not only MQLs on the total-cost basis.
