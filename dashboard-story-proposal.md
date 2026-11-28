# Proposal: output-format fields for the front-page story

Status: **approved and applied 2026-11-21** (S1–S5). Runs written before that date keep these cards MISSING; their files are never rewritten.

The dashboard's front page has six cards (dashboard-plan.md 1.4). Four card fields have no place in the current format, so they show MISSING for every run, not only for the schema-1 first run:

| Card | Field missing | Why the build cannot fill it |
|---|---|---|
| 1 Research | the 3 key findings | each step has its own `key_findings`; nobody picks the 3 that matter for the run |
| 2 Messaging | why this message | `06-strategy.json` holds the message but not the reason |
| 3 Copy | which copy runs with the chosen option | the copy is written before the budget choice; e.g. the first run's option 1 runs the whitepaper listing, while the hook A/B is on the newsletter ad, which option 1 leaves out |
| 3 Copy | why this hook, why this CTA | `07-copy.json` has the test hypothesis, not a reason for the hook or CTA |

The channel, budget and final cards can already be filled from existing fields (simulation results, `budget_choice`, checkpoint 4, `to_confirm`, `top_sensitivities`).

## S1. Strategist (`.claude/agents/strategist.md`, JSON `data`)

Add, each with `based_on` (finding, decision or source IDs):

```json
"message_why": {"text": "1-2 sentences", "based_on": ["04-F3", "05-F7"]},
"channel_why": {"text": "1-2 sentences", "based_on": ["04-F9"]},
"channels_rejected": [{"channel": "...", "why_not": "...", "based_on": ["..."]}]
```

`channels_rejected` replaces the free-text `alternative` (keep `alternative` readable for old runs).

## S2. Copywriter (`.claude/agents/copywriter.md`, JSON `data`)

```json
"hook_why": {"text": "why this hook for this audience", "based_on": ["06-D3", "P3"]},
"cta_why": {"text": "why this CTA for this goal", "based_on": ["06-D4"]}
```

## S3. Coordinator (`.claude/skills/campaign-lab/SKILL.md`, `10-recommendation.json` `data`)

Add a `story` block, written at the final recommendation from upstream files only (no new claims; every item names its IDs):

```json
"story": {
  "research": {"findings": [{"text": "...", "based_on": ["01-F2"]}, {...}, {...}],
               "partial": "one line: which research was partial and why"},
  "copy": {"recommend": {"for_option": "test", "piece": "listing|variant A|variant B|landing",
                         "de": {"headline": "...", "body": "...", "cta": "..."},
                         "en": {"headline": "...", "body": "...", "cta": "..."}},
           "based_on": ["07-F2", "10-D1"]}
}
```

Exactly 3 research findings, picked for the decision (what shaped audience, channel and offer), each tracing to a research finding ID.

## S4. `output-format.md`

One line under JSON file: "Fields named in your agent file as feeding the dashboard story (`message_why`, `channel_why`, `hook_why`, `cta_why`) are required, one or two sentences, with `based_on`."

## S5. Build (after approval)

`scripts/build_dashboard.py` reads S1–S3 into `story.json`; the current fallbacks (derived from the simulation and `budget_choice`) stay for old runs. Test: a synthetic schema-2 run with these fields shows no MISSING on the front page.
