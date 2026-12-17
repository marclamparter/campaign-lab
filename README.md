# Campaign Lab

**Simulate your campaign before you spend.**

**Live demo, no login:** [marclamparter.github.io/campaign-lab/demo](https://marclamparter.github.io/campaign-lab/demo/) — the dashboard with the six examples (Claude Design, KUKA, Perplexity Search API, Harvey Command Center, Supabase Database and LangChain LangSmith Platform), Architecture with the agent pop-ups, and a preview of the questions a run asks.

**Benchmarks, no login:** the [planning defaults](https://marclamparter.github.io/campaign-lab/benchmarks/) runs start from (US and DACH, tier and weak flags) and the [verified review table](https://marclamparter.github.io/campaign-lab/benchmarks/review.html) behind them, each source linked, each with a Download CSV button.

**A lean campaign simulator for Claude Code, as a plugin, for planning before budget is committed.** A team of AI agents researches how the market and competitors advertise and where the audience can be reached, then proposes a few options side by side, each with its channel mix, funnel, budget and forecast range, drafts mock-up copy (angle, keywords, one call to action) and simulates each option thousands of times. You choose at the checkpoints; the run ends with one recommendation for the chosen path. **Nothing is published and no money is spent.** The forecast is cost per marketing qualified lead (MQL) for lead gen, reach and cost per new visitor for awareness, always as a range: directional, not a guarantee, so refine and re-run. Quick runs take under 30 minutes, full runs under 60.

![The Campaign Lab dashboard for the Claude Design example: the Simulation steps rail, inputs, simulated key metrics, cost per MQL by option, the campaign day by day, the recommendation and the install/run bar](docs/dashboard.png)

It works for any company. The plugin holds the rules, agents and scripts; your company data and runs stay in your own project folder.

> **Quick start**, in Claude Code (on the dashboard, "install" in the "/ install first, then run" bar shows these same three steps):
>
> 1. `Install the Campaign Lab plugin: run claude plugin marketplace add marclamparter/campaign-lab, then claude plugin install campaign-lab@campaign-lab.` Paste this into Claude Code.
> 2. Start a new session.
> 3. `/campaign-lab:run` in a folder for your Campaign Lab project. The first time, it sets up the folder for you.
>
> Or in Terminal: `/plugin marketplace add marclamparter/campaign-lab`, then `/plugin install campaign-lab@campaign-lab`.
>
> Then answer the Setup screens. At each of the 3 checkpoints, **Approve**, pick **Change an earlier answer**, or type your changes. You can press **Esc** or ask a question at any time. The full install, with the marketing plugin and the terminal commands, is below.

## Install

1. Install [Claude Code](https://claude.com/claude-code) and sign in.
2. Have Python 3.8+ with `numpy` (for the simulation): `python3 -m pip install --user numpy`.
3. Add the marketplace and install the plugin once, at **user scope**, so it works in every folder:

```bash
claude plugin marketplace add marclamparter/campaign-lab
```

```bash
claude plugin install campaign-lab@campaign-lab --scope user
```

4. Install Anthropic's marketing plugin too: the agents preload two of its skills (`marketing:brand-review`, `marketing:seo-audit`). Without it those skills are not loaded; Setup says so.

```bash
claude plugin marketplace add anthropics/knowledge-work-plugins
```

```bash
claude plugin install marketing@knowledge-work-plugins --scope user
```

5. Make a folder for your Campaign Lab project, open Claude Code there, and type `/campaign-lab:run`. (Typing "campaign lab" without the slash only explains the command; it never starts a run.) The first time, it sets up the project (the same as `/campaign-lab:setup`): it adds `companies/`, `runs/`, `learnings.md`, the channel benchmarks, the three examples and `.gitignore` lines, never overwriting a file, and checks Python, numpy and the marketing plugin.
6. Optional: Google Chrome with the Claude in Chrome extension, so research agents can read ad libraries and other public pages (read only). Social platforms are not fetched either way: each says "From public <source> data. Connect <tool> for more depth."

## Commands

| Command | What it does |
|---|---|
| `/campaign-lab:setup` | Sets up the current folder as a Campaign Lab project (`--no-example` leaves the examples out) |
| `/campaign-lab:run` | Starts a run: `/campaign-lab:run company=<company> product=<product> <run-name> quick\|full`, or `/campaign-lab:run resume` |
| `/campaign-lab:dashboard` | Builds the dashboard for every run in the project and opens the preview |

On the dashboard, "Run in Claude Code" copies `/campaign-lab:run`, for you to paste into Claude Code. The bar at the bottom reads "/ install first, then run": "install" shows the three install steps (the one message to paste, a new session, `/campaign-lab:run`), then "Already installed → Next"; "run" shows `/campaign-lab:run` with its copy button. Both open a preview of the questions Claude Code will ask (Setup and the three checkpoints); nothing in the preview is saved or run.

## Try the examples

Setup copies six finished example runs into your project:

- **Anthropic, Claude Design** (lead gen, US first then UK, mixed paid and organic): `runs/example-claude-design/`, company folder `companies/anthropic/`.
- **KUKA, robot linear units** (awareness, DACH, paid LinkedIn and Google Search): `runs/example-kuka-linear-units/`, company folder `companies/kuka/`. It shows how an awareness run differs: no MQL fields, a ceiling per new visitor, CPM and reach targets.
- **Perplexity, Search API** (lead gen, US, mixed: TLDR AI newsletter and Reddit ads plus organic comparison pages): `runs/example-perplexity-search-api/`, company folder `companies/perplexity/`. A lead is an API sign-up; an MQL is a sign-up that buys credits.
- **Harvey, Command Center** (lead gen, US law firms, mixed: LinkedIn, Google Search and a trade newsletter around a gated benchmark report): `runs/example-harvey-command-center/`, company folder `companies/harvey/`. A real Full run on 1.2.0-dev.10.
- **Supabase, Database** (lead gen, US developers, mixed): `runs/example-supabase-database/`, company folder `companies/supabase/`. A real Full run on 1.2.0-dev.18 with the two-level objective (focus left to research).
- **LangChain, LangSmith Platform** (lead gen, US AI engineers, mixed: a PR-led eval kit with TLDR AI newsletter ads and Reddit): `runs/example-langchain-langsmith-platform/`, company folder `companies/langchain/`. A real Full run on 1.2.8, with share of voice estimated and an unverified upside shown beside the plan.

Start with any run's `10-recommendation.md`, or type `/campaign-lab:dashboard`: the Run dropdown shows "Example · Anthropic Claude Design (lead gen, full)", "Example · KUKA Robot periphery (awareness, full)", "Example · Perplexity Search API (lead gen, quick)", "Example · Harvey Command Center (lead gen, full)", "Example · Supabase Database (lead gen, full)" and "Example · LangChain LangSmith Platform (lead gen, full)"; your own runs are added as "1 · <Company> <Product> (<type>, quick|full)", 2, 3 ….

## A run

1. **Setup (7 short screens, every question asked on every run):** run size and company (**New company** first; the example company is offered too); product (read from the company's site) and region; objective (Lead gen, Awareness or Conversion, others under Other) and an optional focus (such as Demand gen, ABM or Product launch); mode (paid, organic or mixed), duration and launch date, and for lead gen what counts as a lead and an MQL; key metrics (pre-filled for the objective, with share of voice tracked for awareness and PR runs: approve or change them); currency ($ for the US, € elsewhere), the budget for the first test, the max cost per result and any channels the plan must keep; connections (anything to exclude or connect, your current choice first). Every screen after the first offers **Change an earlier answer** once; a question left unanswered is asked again, never decided for you. A new company's folder is created for you from the plugin's template. Everything else (open questions, tracking, VAT, forecasts) is not asked: the agents pick defaults and list them as **to confirm** at the end.
2. **Research runs on its own** (competitors, content, ads, market, brand). No questions until checkpoint 1.
3. **Three checkpoints** (research, strategy, copy and budget). At checkpoints 2 and 3 you compare a few options side by side, each with its channel mix, funnel, budget and forecast range, and choose; or type your changes (or "redo …" / "stop"). Warnings come with one plain line: what they mean and what to answer. At checkpoint 3, Approve takes the media planner's pick; type another option's letter to pick it. One optional rating (1–5) comes at the end of the run.
4. **Read the result:** the run's page in the dashboard (`/campaign-lab:dashboard`), with the recommendation for the chosen path, a directional forecast as a range: the **Simulation steps** rail on the left lists Setup, every step and the three checkpoints; click a step for its details.

| Run size | Machine time | Simulation runs | When |
|---|---|---|---|
| **Quick** | under 30 minutes | 2,000 | a company already run once, with research under 30 days old to reuse |
| **Full** | under 60 minutes | 5,000 | a company's first run (always), or when the market has changed |

Time counts machine time only, stamped by code; time waiting for you never counts, and the dashboard shows the run's machine time. **Interrupted?** Type `/campaign-lab:run resume`; nothing finished is repeated.

## How it works

- `/campaign-lab:run` starts the **coordinator**, a skill that works like a project manager: it starts each agent with a four-part brief (goal, output, inputs, boundaries), keeps the run's `state.json` and runs the checkpoints.
- Each agent **starts fresh** and hands over through files in the run folder: a short JSON summary and an evidence file per step; the readable report is rendered from them, so nothing is written twice. The plugin's write guard (a hook that reads which agent is calling) lets each agent write only its own files.
- **The 10 agents:** competitor scout, content analyst, ads analyst, market researcher (with SEO research) and brand auditor (research); strategist (balances the plan to a 70% chance) and challenger (checks the plan's reasoning and proposes bolder options) (decisions); copywriter (mock-up copy: angle, keywords, one call to action) and verifier beside the media planner (copy and budget). The simulation and day-by-day files are written by code (`cl-simfiles`); the coordinator writes the final recommendation.
- **The simulation** (`cl-simulate`) is plain code: rates as Beta distributions, costs as log-normal, P10 / P50 / P90 over thousands of runs, with diminishing returns, ad fatigue and stop rules.
- **Connections** ("add our HubSpot data", "send results to Slack", "exclude Meta") are saved in `companies/<company>/connections.md`. Claude connectors are the default; for an API key or webhook, Campaign Lab adds an empty line to `secrets.local.env` and **you** fill in the value (never in the chat). Check with `cl-connect status <company>`.

![The Architecture view of Campaign Lab: Setup, the research, strategy, copy and simulation steps and the three checkpoints, in run order](docs/architecture.png)

On the dashboard, **Architecture** shows this picture. It is the system, the same for every run. Click an agent or skill to see its file as written: the front matter (role, model, tools, skills, turn limit) as a table, then the whole text, with a View on GitHub link. Click Setup for its questions and who runs the run, and a checkpoint for what it reviews, the question and the options. Hover over a box to see its category: Setup, Research, Strategy, Content and media planning, or Simulation and recommendation. What an agent found in a run is in that step's pop-up in the Simulation steps rail.

## Connect your tools

Without connections, every run works from public data: Google autocomplete for search demand, the public ad libraries, public social pages, published benchmarks for costs and conversion rates. Each step says so: "From public <source> data. Connect <tool> for more depth." A real failure (a page that returned an error, a blocked platform) is said plainly instead.

To go deeper, connect the tool the step names: for example Google Ads Keyword Planner for search volumes, the ad library APIs for competitor ads, LinkedIn Campaign Manager for cost forecasts, or HubSpot for your real lead-to-MQL rate. Tell Campaign Lab in a run ("add our HubSpot data") and it saves the connection in `companies/<company>/connections.md`; see the Connections line above for keys. The full list of sources, and the tool that closes each gap, is in the plugin's `reference/data-sources.md`.

## Where things are

| In your project | In the plugin (read-only) |
|---|---|
| `companies/<company>/`: inputs, brand file, idea bank, connections | `reference/rules.md` (with the per-phase `rules-*.md`) and `reference/playbook.md`: the rules every run follows |
| `runs/<date>-<company>-<name>/`: one file per step, `10-recommendation` first | `agents/`, `skills/`: the 10 agents, the coordinator and the copied marketing skills |
| `learnings.md`, `benchmarks/channels.md`: grow with every run | `scripts/`, `bin/`, `hooks/`: plain code, the `cl-*` commands and the guards |
| `dashboard/preview.html`: built by `/campaign-lab:dashboard` | `example/`: the six examples (Claude Design, KUKA, Perplexity Search API, Harvey Command Center, Supabase Database, LangChain LangSmith Platform) |

Your project's `.gitignore` keeps company folders, runs, keys and the built dashboard out of git. To change the playbook for one project, put your own `playbook.md` in the project folder: it wins over the plugin's.

## Good to know

- All numbers are ranges and estimates, never facts. Growth campaigns are judged on cost per MQL against a ceiling; in mixed runs the ceiling judges the paid part, and organic is judged on its own measures.
- Keys never go in project files or git: only in `secrets.local.env` (git-ignored), read only by `cl-connect`; a hook blocks every other tool from it.
- Campaign Lab never changes its own rules: it proposes changes at the end of a run and applies them only if you ask.

## Developing the plugin

This repository is the plugin (`plugins/campaign-lab/`) and its marketplace (`.claude-plugin/marketplace.json`), with no company data. Test with `python3 tools/test_affected.py` (only the tests a change can affect) or `python3 -m pytest` (the full suite, in parallel; dev tools in `requirements-dev.txt`), both against a temporary project, and `claude plugin validate plugins/campaign-lab`. A release rebuilds the demo (`python3 tools/build_demo.py`) and retakes the README screenshots from it (`python3 tools/screenshots.py`). Try a local copy with `claude --plugin-dir <path-to-repo>/plugins/campaign-lab` in a project folder.

## Licence

MIT for Campaign Lab's own code and text ([LICENSE](LICENSE)). Several skills in `plugins/campaign-lab/skills/` are adapted copies of [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (commit `5b2b400`, MIT licence, Corey Haines): `ad-creative`, `competitor-profiling`, `copywriting`, `customer-research`, `reverse-engineer-marketing` and `social`. They keep their own licence file, [skills/LICENSE-marketingskills.txt](plugins/campaign-lab/skills/LICENSE-marketingskills.txt), and each keeps a source line and a "Campaign Lab adaptations" block at the top of its `SKILL.md`; the upstream text below it is unchanged. The Anthropic Marketing plugin is a separate plugin, not copied. See [SKILLS-MAP.md](plugins/campaign-lab/skills/SKILLS-MAP.md).
