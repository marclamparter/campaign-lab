# Campaign Lab coordinator: reference

Read the part you need, when you reach it (V120): Step 10 when you write the recommendation, Wrap-up at the end, Connections when the user asks to add or remove one, Resume when a run resumes. The core of the run is `SKILL.md`.

## Step 10: final recommendation

First run `cl-simfiles <run> --recommendation`: code drafts `10-recommendation.json` from the step files (budget, channel, expected ranges, stop rules, trigger points, sensitivities, break-even, to confirm collected from every file's `gaps`; V130). You write only the story: the five-line recommendation, why this option, and the headline, by Edit, and the evidence file (no `.md` from 1.2.0-dev.4 on: the dashboard renders it, V96). Never retype or recompute a number the draft holds. Follow the readout structure of the `marketing:performance-report` skill, adapted to a plan rather than a report on live results. Every number is a range from the simulation, never a single figure.

The recommendation's content (in the JSON's `summary`, `key_findings`, `decisions` and `data`; older runs wrote it as `10-recommendation.md`):

1. **Header** as in `output-format.md` (agent: `campaign-lab`).
2. **Recommendation, in five lines:** which option, on which channel, for which audience and role, with which offer, at what budget and for how long. Then one line with the 3-month scale budget if the test passes, and its gates (from `08-media-plan.json` → `scale_budget`).
3. **What it is expected to deliver:** growth: leads, MQLs and **cost per MQL** at P10/P50/P90 against the target; awareness: reach and new visitors, plus the path to MQLs. Organic or mixed: cost per MQL on the total-cost basis (hours × rate plus tools and production; paid including its team hours), the downside scenario next to the base, the months it takes, and the hours per week it needs; for mixed, paid, organic and combined side by side. Leading indicators only where MQLs can't be measured, labelled as such. Every Setup key metric gets a line; one marked `simulated: false` shows its target and "not simulated yet", never a number. Then one line **Break-even (assumption)** for the chosen option, from `08-simulation.json` → `deal_breakeven`: deals that pay back the campaign and the deal value at which one deal does, or the formula and `MISSING` when deal value or margin is missing. Pipeline value only if the inputs file has confirmed deal values, in its own section after this one.
4. **Why this option** over the others (from the simulation and checkpoint 3).
5. **Risks and assumptions:** the 3 assumptions that move the result most (sensitivity), and every business input still marked as an assumption.
6. **Stop rules and trigger points** (from `08-simulation` and `09-monitor`).
7. **Before launch:** what the company must confirm or provide (MQL definition, target, budget, visuals, consent text).
8. **Sources:** links to the run files 01–09 and the sources they cite for the key numbers.

`10-recommendation.json`: the standard format (schema 2) with `"step": "10-recommendation"`, `"agent": "campaign-lab"`, a `headline` (the recommendation in one sentence), `report`, `evidence`, `inputs: ["06-strategy", "07-copy", "08-media-plan", "08-simulation", "09-monitor"]`, `key_findings` and `decisions` with `why`, and this `data`:

```json
{"goal": "growth|awareness", "company": "<company>", "product": "<product>", "mode": "paid|organic|mixed", "option": "...", "channel": "...", "audience": "...", "offer": "...",
 "budget": {"total": 0, "daily": 0, "days": 0, "currency": "EUR"},
 "expected": {"mqls": {"p10": 0, "p50": 0, "p90": 0}, "cost_per_mql": {"p10": 0, "p50": 0, "p90": 0}},
 "target_cost_per_mql": {"low": 0, "high": 0, "status": "assumption|confirmed"}, "passes_ceiling": true,
 "target_kept": null,
 "deal_breakeven": {"...": "copied from the chosen option in 08-simulation.json"},
 "top_sensitivities": ["..."], "stop_rules": ["..."], "to_confirm": ["..."],
 "checkpoints": {"1": {"decision": "...", "showings": 1}, "2": {}, "3": {}}, "rating": null,
 "story": {
   "research": {"findings": [{"text": "...", "based_on": ["01-F2"]}, {"text": "...", "based_on": ["04-F5"]}, {"text": "...", "based_on": ["05-F3"]}],
                "partial": "one line: which research was partial and why"},
   "copy": {"recommend": {"for_option": "<option id>", "piece": "listing|variant A|variant B|landing",
                          "languages": {"main": "<main copy language code>", "second": "<code>|null"},
                          "main": {"headline": "...", "body": "...", "cta": "..."},
                          "second": {"headline": "...", "body": "...", "cta": "..."}},
            "based_on": ["07-F2", "10-D1"]}}}
```

`story` feeds the dashboard's front page (dashboard-plan.md 1.4). Write it from upstream files only, never a new claim: exactly 3 research findings, the ones that shaped audience, channel and offer, each tracing to a research finding ID; `partial` names the research steps that were partial and why, in one line; `copy.recommend` is the copy piece that actually runs with the chosen option, copied word for word from `07-copy.json` (`main` in the main copy language, `second` in the second market language from the inputs file, `null` if it names none; language codes in `languages`). Runs written before company folders used `de` and `en`; readers accept both.

`passes_ceiling` is true when the chosen option's chance under its target is 70% or more (V78). `target_kept`: only when the owner kept a target below 70% at checkpoint 2 or 3 (`answer.target_kept`): `{"target": 1333, "chance": 0.52, "target_at_70": 1992, "at": "checkpoint 2"}` with the chance and 70% level from `08-simulation.json`; otherwise `null`. The dashboard's card says it once (V83).

`cheaper_options` in `data`: for every option whose P50 main result (cost per MQL, or per new visitor for awareness) is lower than the chosen option's, `{"option": "<id>", "why": "<why the chosen option still wins, from the simulation or checkpoint 3>"}`; say the same under **Why this option**. The dashboard build fails without it.

`checkpoints` in `data` comes from each checkpoint's last showing. Also write `10-recommendation.evidence.json`: one finding per claim in the recommendation, with `upstream` naming the finding IDs from steps 6–9 it rests on.

Then show the user the five-line recommendation and the expected cost per MQL range, with a link to the file.

## Wrap-up (also after a stopped run)

1. **Rating first, optional (V35).** Ask `questions.json` → `final_rating` once (one AskUserQuestion) before writing anything, so the wrap-up entry carries the answer. Record it in `state.json` → `rating`; a skip records `null`. Why: the wrap-up entry was written before the question and said "skipped" next to a 4.
2. **Lessons.** Append 1–5 lessons to `learnings.md`, each: what happened, why, what should have happened, the general rule. Base them on the checkpoint notes, the run's rating, rework rounds, blocked steps and gaps. Skip anything that is only true for this run.
3. **Experiment log.** For a growth run with an A/B test, append one experiment entry (hypothesis, setup, winning metric, simulated result). It is marked **simulated**, never a live result.
4. **Idea bank.** Append every idea this run considered and did not use (hook, offer, channel, angle: the strategist's alternative and rejected channels, the losing or placeholder hooks, budget options not chosen, offers not compared) to `companies/<company>/ideas.md`, one line each: `- <idea> · <why not used> · <run folder> · <when it could work>`. Append only, with a quoted heredoc as for `learnings.md`; an idea already in the file gets a new line only if this run adds a new reason or condition, naming both runs. If the file does not exist, create it from `${CLAUDE_PLUGIN_ROOT}/templates/company/ideas.md`. Never write to `${CLAUDE_PLUGIN_ROOT}/templates/company/`. No agent writes this file.
5. **Proposed rule changes.** If a lesson suggests changing `${CLAUDE_PLUGIN_ROOT}/reference/rules.md`, `${CLAUDE_PLUGIN_ROOT}/reference/playbook.md`, an agent file, a skill or `guard_write.py`, list each proposal: file, the exact text to change (before / after), and why. Write them into the wrap-up entry in `learnings.md` as "proposed, not applied" and show them to the user. **Never apply them.** A change happens only if the user later asks for that specific change.
6. **Results out.** For each `outputs` entry in `connections.md` (e.g. a webhook), ask the user (AskUserQuestion) whether to send the run's summary and dashboard link there now; only on their yes run `cl-connect send <company> <output> --run <run> --yes`, and report the result in one line. No yes, no send.
7. **Dashboard label.** Set `state.json` → `dashboard.short_name` to one to three words naming what this run tests (e.g. "Baseline", "No LinkedIn", "UK only"). The Run dropdown shows it as `<n> · <short name>`. Then run `cl-dashboard --open`: it adds the run to the v7 dashboard's Run dropdown, runs the overlap test (a failure there is reported to the user, not skipped), opens the dashboard in the default browser and prints a `Dashboard: file://…` link, then "Your dashboard is open in your browser." when it opened. Paste both lines as printed (V156, V163); when opening failed, only the link is printed: show the link only. **A failed check is never silent (V165):** it prints "Dashboard check failed: <reason>" and the page's path (the page is still built and opened); show the user both, as printed, and the reason in one plain line. Every key metric the owner chose has a cell on the page; one without a simulated range says so.
8. **To confirm.** Show the user one list: every default an agent set instead of asking (`10-recommendation.json` → `data.to_confirm`, the same list the dashboard shows). Nothing on it was asked during the run.
9. Run `cl-time <run> finish` and `cl-check-step <run> files` (V111): delete any file it lists unless the user asked for it. Set `wrap-up` to `done` and the run status to `complete` (or keep `stopped`). End with `cl-time <run> report` and the list of output files.

## learnings.md: append only

Never edit or delete earlier text. Append with a quoted heredoc so no text is changed by the shell:

```bash
cat >> learnings.md <<'CAMPAIGN_LAB_EOF'
...entry...
CAMPAIGN_LAB_EOF
```

If the file is empty, the first entry starts with `# Learnings` and one line: "Append-only log of checkpoint decisions, run ratings, lessons, experiments and proposed rule changes from Campaign Lab runs." No personal data in any entry.

**Checkpoint entry**

```markdown
## <date> · <run> · Checkpoint <n> (<research|strategy|copy|budget>)[, showing <k> when k > 1]
- Decision: <decision>
- Notes: <user's notes, or "none">
- Context: <effort level; rework rounds or redo, if any>
```

**Lesson entry**

```markdown
## <date> · <run> · Lesson: <short title>
- What happened:
- Why:
- What should have happened:
- General rule:
- Evidence: <run files>
```

**Experiment entry**

```markdown
## <date> · <run> · Experiment (simulated): <test variable>
- Hypothesis:
- Setup: <channel, variants, budget share, days>
- Winning metric:
- Simulated result: <winner or "not enough data by day N">, from 09-monitor
```

**Wrap-up entry**

```markdown
## <date> · <run> · Wrap-up
- Outcome: <complete|stopped at step X>; recommendation: <one line>
- Rating: <1–5>/5, or "skipped"
- Proposed rule changes (not applied): <file: change, why> or "none"
```

## Connections: add or remove by prompt

Outside a run or between steps, "add our HubSpot data", "send results to Slack" or "stop using HubSpot" changes `companies/<company>/connections.md` the same way as Setup screen 5, question 3:

1. Read `connections.md` (create it from the template if it is missing). Add, change or remove the one entry, with what it feeds (`feeds`: the steps that use it) or sends.
2. A Claude connector: ask the user to sign in with `/mcp` if it is not connected. A key or webhook URL: run `cl-connect add-key <COMPANY>_<NAME>` and ask the user to fill in that line of `secrets.local.env` themselves (not in the chat). No tool reads that file.
3. Check it: `cl-connect status <company>`; for a connector, one read-only call. Tell the user the status in one line.
4. It applies from the next step or run that uses it. Removing an entry leaves its key line; tell the user they can delete it from `secrets.local.env`.

## Resume

1. Find the run: the folder in the arguments, else the newest `runs/*/state.json` that is not `complete` or `stopped`. If none, say so and stop.
2. Read `state.json`. If `steps.setup` is not `done`, do Setup first (a state file without `setup` was written before Setup: carry on without it, and never add it). Tell the user in one or two lines: the run, the company and product, the mode and effort level (both kept from the state file; a state file without `mode` is `paid`), which steps are done, and where it continues.
3. A step marked `done` stays done if its JSON file still exists; if the file is gone, run the step again. A step marked `running` was interrupted: run it again from scratch. A `blocked` or `failed` step: show its note and ask retry, skip or stop.
4. A checkpoint marked `done` is not asked again. A checkpoint marked `running` is asked again: if its last showing has no `answer`, reuse that showing; if the last showing's `logged` is already `true`, don't append its learnings entry a second time.
5. A run written before schema 2 (no `schema` key) keeps its old shape: read `checkpoints.<n>.decision` etc. as one showing, and don't rewrite it.
6. In wave 1, re-run only the agents not yet done; start wave 2 as soon as `01-competitors` is done. Run the merge again if it is not `done` (it is safe to run twice).
7. Continue with the normal order from there.

