# Campaign Lab dashboard: plan

Status: plan only, nothing built. Written 2026-11-21 from `CLAUDE.md`, `.claude/reference/output-format.md`, `.claude/skills/campaign-lab/SKILL.md` and the finished run `runs/example-claude-design/`. Visual design is left open on purpose (references to come).

**Goal (added 2026-11-21):** help decide which campaign to run next, whether it will likely stay under the cost-per-MQL target, and what to confirm before spending. Every claim traces back to evidence.

**Rule:** if something doesn't help the story or trace its evidence, it doesn't go on the front page.

Two layers, one source of truth:

| Layer | Where it runs | Reads | Writes |
|---|---|---|---|
| **Presentation** (Claude Dashboards) | claude.ai, private to the user's account | the run's JSON + markdown, as uploaded snapshots | nothing back to this folder |
| **Input** (local page) | `127.0.0.1` on the user's Mac | the same run files, live from disk | `runs/<run>/messages.json` only |

The run folder stays the only master copy (CLAUDE.md, Technical setup). The dashboard is a published read-only copy; the local page is the only way to talk back.

---

## 0. How Claude Code publishes to Claude Dashboards, and the limits

Checked in this session against the Artifact tool and the "Data" artifact type (Dashboard type, runtime contract 0.2.67).

**How it works**

1. Claude Code creates a dashboard once with the Artifact tool (`type_url` of the Data type + a title). That returns a private claude.ai URL.
2. Data files (our JSON/CSV/markdown) are uploaded to that dashboard's asset store (`Artifact` publish with `asset: true`), each giving a `/_blob/<id>` address.
3. One `ArtifactData` batch writes the dashboard's store: `dash/meta` (title, language), one `datasets/<id>` per data file (`source: {kind: "file", url, name, format}` with `updated: {at, by}`), and `files/index.html` (the page: HTML + scripts) plus any helper files (`files/<name>.js`).
4. After the write, Claude Code reads `data/users/me/check` and `runs` to see whether the page loaded and every marked number matched its data. Claude cannot see the page itself, only those reports.
5. A later publish to the same URL replaces the data and page in place. The URL is stored in the run's `state.json`.

**What it supports**

- Charts and tables drawn with `d3` v7 and the `dash` helper (`dash.data`, `dash.calc`, `dash.onData`, filters via `dash.params`).
- A built-in **Sources** panel: every figure shows which dataset it came from and when it was written. This fits the "every claim has a source" rule.
- Datasets from files (CSV, TSV, JSON, text). Text is enough to carry each markdown report.
- Filters, hash links between views (`#overview`, `#step-06`, `#evidence`, `#checkpoints`, `#simulation`).
- Comments on the page (the shell's own comment UI). Claude Code can read and answer them with `ArtifactComments`.
- Saved rows (`db`) that people with Contributor access can write on the page. Not used in this plan (see 2.6).
- Private by default; the user decides whether to share.

**Limits (what this plan has to work around)**

1. **No link back to local files.** The page cannot open `file://` paths, reach `localhost`, or fetch any other host. "Linked to the full report" therefore means: the markdown file is uploaded as a text dataset and shown inside the dashboard. Links to the user's machine are impossible.
2. **No talking back to this folder.** The dashboard cannot write `messages.json`. That is why the input layer is a separate local page.
3. **Snapshot, not live.** File datasets are copies from publish time. The dashboard is only as fresh as the last publish. There is no timer in the type.
4. **Every number needs a dataset and a mark.** A figure typed into the HTML is a fault. Derived numbers (e.g. share of steps partial) must be a `dash.calc`, so they show their working.
5. **Page code limits.** No React, no `type="module"`, no `on…=` attributes, no outside `<script src>`: only `d3`, `dash` and our own `files/*.js`. Data must be shown with `textContent`, never `innerHTML`, so a small safe markdown renderer has to be written by us (no external library).
6. **Size.** One store document ≤ 256 KB (the page and each helper file); uploaded assets up to 20 MiB. The biggest run file is `07-copy.md` at 36 KB, so this is fine, but the page code must stay modular.
7. **Whole files are visible.** Anyone the dashboard is shared with can read every uploaded file in full, not only what the page shows. Run files hold no personal data (GDPR rule), so this is acceptable; `raw/` and `state.json` notes should still be checked before upload.
8. **Beta.** The type and its contract version can change. Pin what we use (contract `0.2.67`) and keep the page template in this repo so a rebuild is one publish.
9. **One reader's check only.** `check`/`runs` report on the user's own open page; if nobody has it open, nothing has judged it yet.
10. **Publishing is outward-facing** (to the user's claude.ai account). It stays private, but the coordinator asks in chat every time before publishing (decided 2026-11-21).

---

## 1. Presentation layer (Claude Dashboards)

### 1.1 One dashboard per run

- Title: `Campaign Lab · <run name>`; URL saved to `state.json` → `dashboard: {url, published, files_hash}`.
- Republishing the same run (e.g. after inbox changes) updates the same URL.
- Decided 2026-11-21: one dashboard per run for now. A run picker (or a small "Runs index" dashboard listing every run's URL, headline and date) comes later.

### 1.2 Build pipeline (plain code first, AI only to publish)

Following efficiency rule 4 (plain code where possible):

1. **`scripts/build_dashboard.py <run>`** (standard library, no AI): reads `state.json`, every `NN-*.json`, the markdown files and `messages.json`, and writes normalised datasets to `runs/<run>/dashboard/`:
   - `steps.json`: one row per step card (see 1.3)
   - `findings.json`: one row per finding (step, id, text, label, source ids)
   - `sources.json`: one row per source (step, id, title, url, published, accessed, quote)
   - `checkpoints.json`: one row per checkpoint showing
   - `sim_options.json`, `sim_sensitivity.json`, `sim_breakeven.json`
   - `reports/<step>.md`: copies of the markdown reports
   - `manifest.json`: file list, hashes, schema version, run status
   It also validates (code check from CLAUDE.md Testing): every step has its files, every `[Sn]` reference resolves, every finding has a source.
2. **Page template in the repo**: `dashboard/template/index.html` + `dashboard/template/*.js` (render helpers, markdown renderer). Same code for every run; only the data changes.
3. **Publish step in `/campaign-lab`** (wrap-up, only after the user says yes in chat, asked every run): upload the files in `runs/<run>/dashboard/` as assets, write `dash/meta`, `datasets/*` and `files/*` in one batch, read `check`/`runs`, fix and repeat until it passes, save the URL.
4. A manual entry point too: `/campaign-lab dashboard [run]` to republish any run.

### 1.3 Views

The page opens on **The story** (`#story`, section 1.4). Everything below sits one click deeper, under **Behind the scenes**, with a small "how this was worked out" toggle that shows the `derived: ...` notes (hidden by default). Behind the scenes: Steps and statuses (`#overview`), Step reports (`#steps`), Checkpoints, Simulation, Evidence, Competitor activity (`#competitors`, labelled as proxies) and Build check (`#build`).

**Steps and statuses** (`#overview`)
- Run header: name, dates, effort level and reason, focus, run status, which research was reused.
- The steps as cards in workflow order. Each card: step number and name, agent, status (from the step JSON and `state.json`), attempts, the one-line main result, gap count, open-message count.
- Cards for the 10 workflow steps; sub-steps that have their own files (07-verify, 08-media-plan, 08-simulation, inputs merge) shown inside the parent card, not as extra cards. Checkpoints shown as markers between the cards at the points where they happen.
- Ends in the recommendation card: option, channel, budget, days, MQL and cost per MQL P10/P50/P90, passes ceiling yes/no, the conditions.

**Step reports** (`#steps`)
- Summary bullets, key numbers (with their type: observed, inferred, proxy, assumption), key findings, the decision made and why, gaps (`MISSING` / `[NEED]`), sources count.
- For later steps (6–10), which upstream steps it used (they cite `[08-simulation]`, not `[Sn]`).
- "Full report": the markdown rendered inside the dashboard.

**Evidence** (`#evidence`)
- Table of findings → sources: claim, label, step, source title (link out to the URL), published date, accessed date, quote, quote speaker (buyer, vendor, editorial).
- Filters: step, label (observed / inferred / proxy / snippet unverified), undated sources.
- Flags: sources without a date, findings without a quote, `snippet, unverified`.

**Checkpoints** (`#checkpoints`)
- One block per checkpoint showing (checkpoint 3 had two): what was proposed (options offered, recommended one first), what the user chose, rating, notes, date, whether it was logged to `learnings.md`.
- Rating trend across checkpoints, and later across runs.

**Simulation** (`#simulation`)
- Options side by side: budget, days, can stop yes/no, spend P10/P50/P90, leads, MQLs, cost per MQL P10/P50/P90, against the ceiling line.
- Chance of staying under the ceiling per option (with and without stop rules for LinkedIn).
- Sensitivity check: which assumption moves cost per MQL most (tornado-style).
- Break-even lead-to-MQL rate per option, against the assumed rate.
- Trigger points (if … then …) and the downside run (P10).
- Stamp: "simulated, not a forecast; number of runs; target is an assumption".

**Competitor activity** (`#competitors`)
- One row per competitor from `02-content`: activity score, channels with volume, quality, spikes and top topics, sources. Stamped as a proxy: reach, clicks and cost per lead are not public.

**Not in the dashboard:** answering messages. A small line per card shows open messages (from the `messages.json` snapshot) with the local page's address as text.

### 1.4 Front page: the story

Six cards in this order, built by `scripts/build_dashboard.py` into `story.json`. Each card shows what we recommend, why (2–3 lines) and "See evidence" links into Behind the scenes. Nothing else is on the front page.

| # | Card | What we recommend | Why | Evidence |
|---|---|---|---|---|
| 1 | Research | who we researched (competitors, market, brand) and the 3 key findings; one line on which research was partial and why | the key findings | 01–05, all sources |
| 2 | Messaging | message and audience | why this message | 06 |
| 3 | Copy | the recommended ad, in the main language with the market version if there is one | why this hook and CTA | 07, 07-verify |
| 4 | Channel | the channel and the options it beat | why | 06, 08-media-plan, 08-simulation |
| 5 | Budget and expected result | spend, duration, MQLs and cost per MQL P10/P50/P90, chance of staying under the ceiling | the checkpoint 4 choice | 08-media-plan, 08-simulation |
| 6 | Final recommendation | one line, "confirm before spending" items, the top 3 assumptions that would change it | the conditions and fallback | 10, 09 |

**Front page design (2026-11-21, in progress):** briefing style, see `dashboard/mockups/c-briefing-v1-comp.html` (frozen reference, never edited) and `c-briefing-v2.html`. For the real build, every short line on the front page (each step's found / suggest / decided line, KPI labels, verdict, fallback, partial-research line) must be generated from the run files by `scripts/build_dashboard.py`, never written by hand, and must work for any company.

**Noise rule:** MISSING only for information the run should have but doesn't. Features that don't exist yet (no `messages.json`, no `dashboard`/`inbox` block in a schema-1 state file, reach in a growth run, inputs of a research step) show "none" (`absent` in the datasets; not counted as missing).

**Tests** (`tests/test_build_dashboard.py`, `FirstRunStory`, `SyntheticStory`): each of the six cards has a recommendation, a why and at least one evidence link, or the missing part is flagged MISSING with a reason; values are checked against the run files; never invented.

**Story fields** (approved and applied 2026-11-21, [dashboard-story-proposal.md](dashboard-story-proposal.md)): strategist `message_why`, `channel_why`, `channels_rejected`; copywriter `hook_why`, `cta_why`; coordinator `story` in `10-recommendation.json` (3 research findings, partial line, the copy that runs with the chosen option). Each carries `based_on` IDs, shown on the card next to the evidence links. Runs written before that date show these as MISSING.

---

## 2. Input layer (local page)

### 2.1 Stage 1: plain Python helper

- **`scripts/inbox_server.py`**: Python standard library only (`http.server`, `json`, `pathlib`), no AI, no network calls.
- Binds to `127.0.0.1` only (never `0.0.0.0`), one port (default 8765). Checks the `Host` and `Origin` headers to block other sites calling it.
- Serves one static page, `inbox/index.html` + `inbox/app.js` (no build step, no CDN), and a small JSON API.
- Reads run files read-only; writes only `runs/<run>/messages.json`, nothing else. Run names are matched against the folders in `runs/`, so no path tricks.
- Writes are atomic (write temp file, then rename) and carry a revision number, so the helper and the coordinator never overwrite each other's change (see 2.4).

**API** (this is the contract Stage 2 must keep)

| Method | Path | Does |
|---|---|---|
| GET | `/api/runs` | list runs with name, status, updated |
| GET | `/api/runs/<run>` | `state.json` + the step list (status, summary, decisions, gaps) |
| GET | `/api/runs/<run>/files/<name>` | one run file, read only (`.md`/`.json` in the run folder) |
| GET | `/api/runs/<run>/messages` | all messages + `rev` |
| POST | `/api/runs/<run>/messages` | add a message (body: step, type, text, parent_id?) |
| PATCH | `/api/runs/<run>/messages/<id>` | user edits own open message, or withdraws it |

The page never writes `status`, `reply` or `changed_files`; only the coordinator does.

**Page**
- Pick a run; list every step and checkpoint (same IDs as `state.json`).
- Per step: its summary and decisions (so the user knows what they react to), the four buttons (approve, disagree, question, change request), a text box, and the thread below it.
- An "Open" filter across the run; a badge per step with open/in progress/answered/applied counts.
- Each reply shows its changed files as links (opened through `/api/runs/<run>/files/...`).
- Start: `python3 scripts/inbox_server.py` → open `http://127.0.0.1:8765`.

### 2.2 `/campaign-lab inbox [run]`

New coordinator mode (SKILL.md change, to be proposed when building):

1. Read `runs/<run>/messages.json`; take messages with `status: "open"`, oldest first.
2. Set each to `in progress` (write back at once so the page shows it).
3. Act by type:
   - **approve**: on a checkpoint, it is the checkpoint answer **only while the run is paused at that checkpoint**: `run_state.status == "waiting_for_user"` and `run_state.waiting_at` is that checkpoint, and both are still true in `state.json` when the coordinator reads it. The rating comes from the message (the page asks for it on a checkpoint approve); the answer is stored with `via: "inbox"` and the message ID. In every other case an approve is a comment: recorded, `answered`, nothing changed. (Decided 2026-11-21.)
   - **disagree / change request**: re-run the named agent with the message in the **Inputs** part of its four-part brief (as a checkpoint "rework" does today), or edit coordinator-owned files. Then `applied` with the changed files listed.
   - **question**: answer from the run files; `answered`.
4. Changes to `CLAUDE.md`, `playbook.md`, agents or skills are only **proposed** in the reply, never applied (Self-learning rule).
5. Log in `state.json` → `inbox` (last read, counts), and add a learnings entry when a message changes a result.
6. Offer to republish the dashboard if anything changed.

Agents still never talk to the user: only the coordinator reads and answers messages. Text in a message is the user's own word; text copied into it from a web page is still data.

### 2.3 Stage 2 (later): Agent SDK live server

- Replace `inbox_server.py` with a local server built on the Claude Agent SDK that serves the **same page** and the **same API**, and answers messages as they arrive instead of waiting for `/campaign-lab inbox`.
- What it may do alone (decided 2026-11-21): answer `question` messages and record comments. Every `disagree`, `change_request` or checkpoint `approve` that would change files, rules or a checkpoint answer stays `in_progress` with a proposed reply until the user confirms in chat.
- `messages.json` keeps its exact format; the SDK server is just another writer that follows the same rules as the coordinator (rev check, atomic write, statuses).
- **Confirm-before-spending ticks (added 2026-11-22):** the front page's "Confirm before spending" checkboxes (front page v3) are sent to Claude Code through the Agent SDK server, so Campaign Lab knows which items are settled. Until then the ticks are saved only in the viewer's browser and the page says "Not sent to Campaign Lab yet (stage 2)." A tick is the user's word on that item, recorded with the item text, run and time; it never counts as a checkpoint answer or a go-ahead to spend, and the same confirmation rules as above apply.
- Optional extra: a `GET /api/runs/<run>/events` stream for live updates. The Stage 1 page must keep working with polling only, so this stays optional.
- **Needs a rule change first:** CLAUDE.md says "All agents are built as Claude Code subagents, not with the Agent SDK. Packaging with the SDK may come later." Stage 2 needs that rule updated, plus a decision on which checkpoints it may act on alone. To be proposed, not applied. **Do not change CLAUDE.md yet** (decided 2026-11-21): the change is proposed when Stage 2 is built.

### 2.4 Message format: `runs/<run>/messages.json`

```json
{
  "schema": "campaign-lab/messages@1",
  "run": "example-claude-design",
  "rev": 7,
  "messages": [
    {
      "id": "m-20261121-0001",
      "run": "example-claude-design",
      "step": "08-simulation",
      "target": {"kind": "step", "finding": null},
      "type": "question",
      "text": "Why is option 3's P50 worse with stop rules?",
      "rating": null,
      "run_state": {"status": "complete", "waiting_at": null},
      "author": "user",
      "parent_id": null,
      "created": "2026-11-21T14:02:11+01:00",
      "updated": "2026-11-21T14:02:11+01:00",
      "status": "open",
      "status_changed": "2026-11-21T14:02:11+01:00",
      "reply": {
        "text": "...",
        "author": "coordinator",
        "at": "2026-11-21T15:10:00+01:00",
        "changed_files": ["runs/example-claude-design/08-simulation.md"],
        "proposed_rule_changes": []
      }
    }
  ]
}
```

- `step`: a key from `state.json` → `steps` (`01-competitors` … `10-recommendation`, `07-verify`, `08-media-plan`) or `checkpoint-1` … `checkpoint-4`, or `run` for the whole run.
- `target.finding`: optional finding ID (e.g. `F3`) once steps have finding IDs (gap G3).
- `type`: `approve` | `disagree` | `question` | `change_request` (snake case on disk, "change request" on screen).
- `status`: `open` → `in_progress` → `answered` | `applied`; the user can also set `withdrawn` while still `open`.
- `rating`: 1–5, only on an `approve` of a checkpoint; otherwise `null`.
- `run_state`: copied by the helper from `state.json` (`status`, `waiting_at`) when the message is written, so the coordinator can tell whether an approve was given while the run was paused at that checkpoint.
- `author`: a role, not a name (`user`, `coordinator`, later `agent-server`). No personal data.
- `reply` is `null` until answered. A follow-up is a new message with `parent_id`, so a thread is the chain of messages; Stage 1 and Stage 2 read it the same way.
- `changed_files`: paths relative to the project root, always inside `runs/<run>/` or files the coordinator may change.
- Timestamps: ISO 8601 with offset.
- Write rules: read → check `rev` unchanged → write temp → rename → `rev + 1`. If `rev` changed, re-read and retry once.
- `guard_write.py`: no agent may write `messages.json` (the coordinator and the helper are not agents, so the hook does not apply to them). Worth adding an explicit deny so a subagent cannot.

### 2.5 Testing

- `tests/inbox/`: unit tests for the helper (add, edit, withdraw, rev conflict, bad run name, path outside `runs/`, non-local Origin refused).
- A fixture `messages.json` per status; `build_dashboard.py` tested on the first run's files.
- Stage 2 acceptance: the Stage 1 page and test suite run unchanged against the SDK server.

### 2.6 Option not taken (for the record)

The Data type can save rows and comments on the dashboard itself, which Claude Code can read back with `ArtifactData` / `ArtifactComments`. That would put talking back inside the dashboard, but it would move the master copy of messages off this machine, needs the dashboard open in claude.ai, and does not fit the Stage 2 local server. Kept to the brief: local page + `messages.json`. Dashboard comments can still be read as an extra inbox source later.

---

## 3. Gaps: what the step JSON files do not yet carry

Checked against all 12 JSON summaries of the first run plus `state.json`. "Need" = which part needs it (P = presentation, I = input).

| # | Gap | Where seen | Need | Proposed fix |
|---|---|---|---|---|
| G1 | **No one-line headline result.** Cards would have to pick `summary[0]`, which is sometimes housekeeping ("Round 4 final fixes…" in 07-copy, "Round-4 quick check" in 07-verify). | 07-copy, 07-verify, 03-ads | P | Add `headline` (one sentence, the main result). |
| G2 | **No quotes in JSON.** The format asks for a quote per company fact, but quotes live only in the markdown; `sources[]` has id, title, url, published, accessed. Evidence view cannot show them. | all steps (only 05-brand `proof_points` and 04-market `buyer_language` carry quotes) | P | Add `findings[]` (see G3) with `quote` and `quote_by`. |
| G3 | **No finding IDs and no claim → source map.** Findings sit inside step-specific `data` shapes; `summary` bullets carry `[Sn]` only in 02, 07, 07-verify. A message cannot point at one finding. | all | P, I | Add `findings: [{id, text, label, sources, quote, quote_by}]`, top 6–8, `more_in_md`. Full list in a sidecar `NN-step.evidence.json` to keep the summary at 1–2k tokens (needs `guard_write.py` + output-format change). |
| G4 | **Decisions have no "why".** `decisions` are plain strings, the reason mixed in or missing. | all | P | `decisions: [{decision, why, sources}]`. |
| G5 | **Two status vocabularies.** Step JSON: `complete/partial/blocked`; `state.json`: `pending/running/done`. 07-verify JSON says `complete` with verdict `rework` while state says `running` and the note calls the verdict stale. | 07-verify, state.json | P | Card shows both (work state + output quality); the coordinator writes a `superseded_by`/`stale` note into the step JSON when it fixes something after the agent (lesson already logged). |
| G6 | **Checkpoints lack "what was proposed".** `state.json` keeps decision, rating, notes, date, but not the options offered or the summary shown. Checkpoint 3's two showings are merged into one notes string. | state.json | P | `checkpoints.<n>.showings: [{date, proposed: [options], recommended, summary_file, decision, rating, notes}]`. |
| G7 | **No link to the readable report.** The `.md` path is only implied by name; 05-brand's readable output is `companies/<company>/brand.md` (05-brand.md was not written, guard issue). | 05-brand, all | P, I | Add `report: "<path>"`. |
| G8 | **Option labels missing in the simulation.** `08-simulation.json` options are `test`, `trade_ab`, `linkedin` without names; labels are in 08-media-plan and 09-monitor. | 08-simulation | P | Add `label` per option (or the build script joins on `id`). |
| G9 | **No ceiling value in the simulation file.** `prob_under_ceiling` exists, but the ceiling (EUR 500) is only in 08-media-plan `ceiling` and 06-strategy. | 08-simulation | P | Add `ceiling: {value, currency, status: "assumption"}`. |
| G10 | **Sensitivity is free text.** `sensitivity[].effect` is a sentence ("swings EUR -766 (opt 1)…"); cannot be charted. | 08-simulation | P | `sensitivity: [{assumption, option, low, high, delta, unit}]` with low/high P50 cost per MQL. |
| G11 | **Simulated outputs typed as `assumption`.** The format allows only observed/inferred/proxy/assumption, so simulator results are labelled `assumption`. | 08-simulation, 09-monitor | P | Add `simulated` to the `type` list in output-format.md. |
| G12 | **Upstream inputs not listed.** Steps 6–10 cite `[08-simulation]` etc. in markdown, not `[Sn]`; JSON has no `inputs` list, so the evidence chain stops at step 5. | 06–10 | P | `inputs: ["01-competitors", …]` and, once G3 exists, finding IDs used. |
| G13 | **Time only as a date.** `written` has no time; `state.json` `finished` too. Fine for the dashboard, too coarse to order replies after changes. | all | I | `written` as ISO date-time (keep date-only readable). |
| G14 | **Undated sources common.** 48 of 144 sources are `undated` (7 of 12 in 05-brand, 5 of 7 in 03-ads). | most | P | Not a schema gap; the Evidence view flags them. |
| G15 | **Summaries over the size budget.** Step JSON files are 4–18 KB (format asks ~1–2k tokens). Adding G2–G4 inline would make this worse. | 02, 07-verify, 08-media-plan, 04 | P | Sidecar evidence file (G3) rather than growing the summary. |
| G16 | **No messages hook in the state file.** `state.json` has no `inbox` or `dashboard` block. | state.json | I, P | Add `dashboard: {url, published}` and `inbox: {last_read, open, applied}`. |

Not a gap: every `key_numbers` entry already has `source` and `type`; every source has `published` and `accessed`; step and checkpoint keys in `state.json` are stable and can be the message `step` IDs.

**Order of fixes:** G1, G7, G8, G9 are cheap and can be filled by `build_dashboard.py` from existing files for old runs. G3/G2/G4, G6, G10, G11 change the output format and agent files, so they are rule changes: propose them together, apply after approval, then run the first new run with them.

---

## 4. Build order (one step per session, per CLAUDE.md)

1. Propose the output-format and state-file changes (G1–G13, G16) and the `guard_write.py` changes; apply after approval.
2. `scripts/build_dashboard.py` + tests, run on the first run (fills what it can for old files).
3. Visual design from the user's references; page template in `dashboard/template/`.
4. First publish of the first run; `/campaign-lab dashboard` mode in SKILL.md (proposed).
5. `scripts/inbox_server.py` + `inbox/` page + tests.
6. `/campaign-lab inbox` mode in SKILL.md (proposed); try it on the first run.
7. Later: Stage 2 Agent SDK server, after the CLAUDE.md rule change.

## 5. Decisions and open questions

Decided 2026-11-21:
- One dashboard per run for now; a run picker later.
- An `approve` from the page counts as a checkpoint answer only while the run is paused at that checkpoint; otherwise it is a comment (see 2.2).
- Stage 2 needs the CLAUDE.md change for the Agent SDK; CLAUDE.md is not changed yet.
- Build step 1 (format and state-file changes) is written up in [dashboard-step1-proposal.md](dashboard-step1-proposal.md).

- **Publishing:** the coordinator may publish the dashboard at wrap-up only after the user says yes in chat, every time. No standing yes, and no yes taken from an inbox message. The same applies to `/campaign-lab dashboard`.
- **Stage 2 server:** may answer `question` messages and record comments (including an `approve` that is not a checkpoint answer) on its own. Anything that changes files, rules or a checkpoint answer needs the user's confirmation in chat first.
- Build step 1 was approved and applied on 2026-11-21 (C1–C10); runs from now on use schema 2.

Build step 2 done 2026-11-21: `scripts/build_dashboard.py`, the page template in `dashboard/template/` and tests. A first private test dashboard of the first run was published on 2026-11-21 (https://claude.ai/artifact/4SH5xsd6S2LhXN9P4rzCfB, not shared; the run's `state.json` is not rewritten, so the URL is kept here only).

Live check status of that test dashboard (as of 2026-11-21):
- Overview: passed. Simulation: drew without errors or disagreeing marks when opened (the type writes `check` only on a failure between turns).
- Steps, Evidence, Checkpoints: **not yet checked live**. Do the full live check of every view after the front page is rebuilt (next session).
- **Link-to-view is unconfirmed:** opening the dashboard with `#steps` in the address bar (in Chrome) still showed the Overview. Unknown whether the type passes the hash to the page, or whether the page reads it too early. `dash.setLink` itself works (the app reported `place: simulation`).
- Found on the live page and fixed: nested values inside JSON rows reach the page as JSON text; the page parses them back.

Live checks: done (see below). Link-to-view: known limitation (see below).

Republished 2026-11-21 with the six-card story front page (same URL; new datasets `story`, `competitors`; page and script replaced). Live check of that version (2026-11-21): **all eight views passed.** The story drew correctly; Steps and statuses passed on the user's open page; the user then opened Step reports, Checkpoints, Simulation, Evidence, Competitor activity and Build check, and no view wrote a failure (`check` stayed `passed`, no `runs` report, so no code error and no number that disagrees with its data). The Build check view lists 9 data warnings from the schema-1 run (6 headlines over 140 characters, 8 report source IDs missing from step source lists); these are run-file issues, not page faults.

**Known limitation: links to a view do not work.** Opening the dashboard with `#simulation` (or any view name) in the address shows The story; the hash does not reach the page. Navigation inside the page works. No fix planned for now (decided 2026-11-21).

**Front page built from v2 (2026-11-21).** The template's front page is now the briefing from `dashboard/mockups/c-briefing-v2.html`: header, KPI band with range bars and the floor note, the step rail with centred pop-ups (one small chart each, DE | EN switch for copy), the options and sensitivity charts, the break-even line, "confirm before spending" and the final recommendation. `scripts/build_dashboard.py` writes its data to `front.json`, `rail.json`, `front_sens.json` and `market_cpm.json`. Every line is built from the run files by fixed rules (no handwritten text), MISSING with a reason where the run lacks a field and "none" for features that don't exist yet. The six story cards and Behind the scenes are now **the lab**, behind "Open the lab", "Open in the lab" in each pop-up, and "Back to overview". Colours and fonts use the type's tokens, with the v2 look as the fallback in the local preview. Tests: `FirstRunFront`, `AllNewFieldsFront` and `test_front_page_is_the_briefing`. Not yet published: publishing comes after the second run.

**Local preview server:** `.claude/launch.json` serves the project folder (`python3 -m http.server 8766`). On this Mac the app's preview runner is blocked by macOS privacy protection from reading `~/Desktop` (`PermissionError: Operation not permitted`). It works once the Claude app is allowed to open files in the Desktop folder (System Settings → Privacy & Security → Files and Folders), or when the project sits outside `~/Desktop`.

**FAQ box (2026-11-21).** A small box under the final recommendation, collapsed by default: "Questions about this recommendation". Six questions, built by `scripts/build_dashboard.py` into `faq.json` (one row per answer line, each with `from`: the run files and fields it came from; MISSING with a reason where the run lacks it): why this option, why not the other options, why not another channel (06-strategy `channels_rejected`, else schema-1 `alternative`, plus research gaps that say a channel was not measured and why), why MQLs and not ROI (CLAUDE.md rule, pipeline view, break-even line, what deal values are needed), what if the plan falls through (conditions, fallback, trigger points) and what would make the result more reliable (every step gap grouped by the source that would close it, from `.claude/reference/data-sources.md`; each source labelled "not connected in this demo"). Tests: `tests/test_faq.py`, `test_faq_box_is_collapsed_under_the_verdict`.

**Lab styled like the front page (2026-11-21).** The lab views use the same `--cl-*` tokens as the briefing (Dashboards tokens first, the v2 look as the local fallback): serif headings, panel cards, pill navigation, tables with a header band, stamps as soft bands, figures like the KPI band, and rendered reports in a card. The story's copy card uses the same ad cards and DE | EN switch as the pop-up (one shared language state) instead of showing both versions side by side. Tests: `test_lab_has_the_front_page_look`, `test_lab_copy_uses_the_language_switch`.

**Options chart: one line per option name (2026-11-21).** The "Cost per MQL by option" chart puts each option's name on its own full-width line above its bar, with P50 on the right, so long names are no longer cut off. Checked in a headless-Chrome screenshot of the first run's preview at 1280 px and 390 px. Updated the same day: long names now wrap onto further lines instead of being cut off with "…", P50 sits at the right end of the bar line, and the target band, grid and dashed ceiling line are drawn only beside the bars, so they no longer cross the names (checked on the second run's preview at 1280 px and 390 px).

**Known issue: old runs read the current brand file (2026-11-21).** `tests/test_source_ids.py` fails for the first run: its 05-brand report now shows S13–S16 as cited but not listed, because the second run rewrote the company's `brand.md` and the first run's 05-brand step reads that shared file instead of the version it was written with. Not fixed yet. Fix: old runs need their own copy of the brand file (for example a snapshot in `runs/<run>/raw/brand.md` that the dashboard and tests read for that run).



**Front page mockup v3 (2026-11-22).** `dashboard/mockups/c-briefing-v3.html`, second run's data: a new right-hand section that fits a 1440×900 laptop screen with a short scroll (about 50 px to the last verdict lines). The step rail, pop-ups and lab are the template's, unchanged (the mockup is the run's `preview.html` with only `<main>` replaced). New: one-row top band (company and product, goal, audience, budget and duration, MQLs P50 against the floor, cost per MQL P50 against the target, chance under the ceiling); a campaign timeline, 30 Nov to 22 Jan with the holiday pause, showing money spent and MQLs added up day by day (P10–P90 band, P50 line) from `raw/09-daily-linkedin.json`, with the stop-rule and fatigue days marked; smaller option and sensitivity charts with short option names; "Confirm before spending" as clickable checkboxes saved only in the browser ("Not sent to Campaign Lab yet (stage 2)."); a compact final recommendation at the bottom. Checked in headless Chrome at 1440×900 and 390 px wide (no sideways scroll). The template and the published dashboards are not changed.

**Bugs for the real build (found on the v3 mockup, fixed there in the mockup's data copy only):**
1. **"Only if MISSING".** `front.conditions` reads only `state.json` → `budget_choice.conditions`, which this run doesn't have. Use the run's real conditions from `10-recommendation.json`: the first action before spending (10-D3) and the lead-to-MQL break-even (10-F3, about 22%). The coordinator should write them as a `conditions` field in `10-recommendation.json`; the build reads that first.
2. **"Fallback: none named".** The fallback is a trade-media whitepaper package (10-D1 alternatives; €5,200 over 42 days, P50 €400, 65% under the ceiling), with its caveat: different offer, paid up front, not stoppable. The build looks only at the budget choice; it should also read `10-recommendation.json` (better: a `fallback` field the coordinator writes there).
3. **Double period at the end of the research line.** `front.partial` already ends with "."; the template adds another. Add the period only when the text doesn't end in one.
4. **"MISSING MISSING" in the break-even line** (found while building v3). `front.missing.breakeven` starts with "MISSING" and the page adds its own bold MISSING. Strip the word from the reason in the build.
5. **Short option names.** The options need a `short_label` (e.g. "LinkedIn lead-gen", "Google Search", "Trade-media whitepaper"), with the full label kept for tooltips and caveats shown as a note.
6. **Timeline data.** The build needs a dataset from the monitor's day-by-day output (spend and MQLs P10/P50/P90 per live day) plus the calendar (start, pause, restart, end, marked days) from `09-monitor`. The mockup hard-codes the calendar from the 09-monitor calendar note.


**Front page mockup v4 (2026-11-22).** `dashboard/mockups/c-briefing-v4.html`, built from v3 (v3 kept as it is): large title "Campaign Lab · Simulation dashboard" with company, product and run count, the campaign dates in one bold line, goal and audience in one sentence, assumptions in one small line; only four numbers in the band; source labels shown on hover only; timeline and charts as in v3; "Confirm before spending (0 of 5)" and "Architecture" open pop-ups; the final recommendation is a card with three tiles (Only if, Fallback, Break-even); a "How to run" box at the bottom of the step rail. The diagram is also saved as `dashboard/mockups/architecture.svg` and `.png`. At a true 1440×900 viewport the verdict card ends at about 965 px (about 65 px of scroll); with browser toolbars on a 900 px screen the scroll is longer.

7. **Rail cannot scroll to its end** (bug in the template, found on v4). `.cl-rail` has `max-height: 100vh` with 46 px of padding and `box-sizing: content-box`, so its last 46 px never scroll into view. Fix: `box-sizing: border-box` on `.cl-rail` (done in the v4 mockup only).
8. **B8 Break-even tile wording.** When deal value or gross margin are not in the inputs file, the tile shows "not provided yet" in muted text instead of MISSING.
9. **B9 Research note says it twice.** "Research was partial in 5 of 5 research steps: All five research steps were partial (quick caps): …" Keep one sentence, e.g. "Research was partial in 5 of 5 steps (quick caps): search volumes and trends missing, …".
10. **B10 Pop-up close button has a square box.** The × shows a square outline around it. Remove the box: a plain ×, with a light tint on hover.
