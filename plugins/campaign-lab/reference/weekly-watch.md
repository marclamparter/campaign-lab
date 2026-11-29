# Weekly watch (R11): shared by content analyst, ads analyst, market researcher

Read this only when the prompt says **weekly watch** or **watch review**.

## Schedule and models

- Runs every Monday morning, once per company that has runs, started by the weekly schedule, not by `/campaign-lab:run`. The schedule names the company in the prompt; every watch JSON records `company` like a run step.
- **Scan:** each agent runs on **Haiku** (the schedule overrides the agent's Sonnet default).
- **Review:** every item the scan flags as a spike or major change (`needs_review: true`) gets a short **Sonnet** review before it goes into the weekly report. The schedule starts the same agent on Sonnet with the prompt "watch review" and the watch folder.
- The weekly report is assembled by the schedule from the three JSON files after the review. Agents never write it.

| Agent | Watch part | File in `runs/<date>-<company>-watch/` |
|---|---|---|
| content analyst | Competitor watch: new content and PR | `02-content.md` / `.json` |
| ads analyst | Competitor watch: new and stopped ads | `03-ads.md` / `.json` |
| market researcher | Industry and audience watch: trending topics, search demand, buyer questions, new trade-media topics | `04-market.md` / `.json` |

## Scan mode (Haiku)

1. **Baseline:** read the same file in the latest earlier `runs/*-<company>-watch/` folder of the same company. If none, use the company's latest campaign run. If neither, this week is the baseline: say so and flag nothing as a spike.
2. **Competitors:** take them from the latest `01-competitors.json`. Don't add new ones; list any new name you saw under "Possible new competitors".
3. **Window:** since the baseline date (normally 7 days). Only new items. Each with date, source link and short quote.
4. **Score:** content analyst recomputes the activity score per competitor (`${CLAUDE_PLUGIN_ROOT}/reference/activity-score.md`) on the 7-day window and shows the change against baseline.
5. **Flag** `needs_review: true` when any of these holds:
   - volume on a channel ≥ 2× its weekly baseline (spike);
   - activity score change ≥ 1 point;
   - a new product, price, offer, partnership, funding or major hire announcement (company-level, no names of private people);
   - new ad campaign or more than 3 new ads from one competitor; an ad running ≥ 60 days (proven performer);
   - a topic or search term that is new or ≥ 2× its baseline (market researcher).
6. Keep it short: changes only, no repeat of the baseline. Cap at about 15 searches and 25 fetches.

## Review mode (Sonnet)

- Read the scan's JSON and open only the flagged items.
- For each: re-check the source, confirm or correct the finding, and add one line on what it means for the company (inferred, labelled).
- Set `review: "confirmed" | "corrected" | "dropped"` and `reviewed_by: "sonnet"` on each flagged item, and update the `.md` to match. Unflagged items stay as they are.

## JSON `data` for watch files

```json
{"mode": "watch", "baseline": "runs/<date>-<company>-watch/02-content.json", "window": {"from": "2026-11-16", "to": "2026-11-23"},
 "items": [{"competitor_or_topic": "...", "channel": "...", "what": "...", "date": "2026-11-18", "sources": ["S1"],
   "type": "observed|inferred|proxy", "needs_review": false, "review": null}],
 "scores": [{"competitor": "...", "score": 0, "baseline": 0, "change": 0}],
 "possible_new_competitors": []}
```

`scores` is used by the content analyst only. All other R1 rules (`${CLAUDE_PLUGIN_ROOT}/reference/output-format.md`) apply.
