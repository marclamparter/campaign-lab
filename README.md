# Campaign Lab

**A B2B campaign simulator for Claude Code, as a plugin.** A team of AI agents researches a company's market, competitors and brand, proposes one small digital campaign, writes the copy and simulates running it thousands of times. **Nothing is published and no money is spent.** The result is a recommendation management can act on: which campaign, for whom, on which channel, with which offer, at what budget, and the expected cost per marketing qualified lead (MQL), always as a range.

It works for any company. The plugin holds the rules, agents and scripts; your company data and runs stay in your own project folder.

> **Quick start**
>
> 1. Install the plugin (below) in a project folder.
> 2. Type `/campaign-lab:run`. The first time, it sets up the folder for you.
> 3. Answer the Setup screens and the 4 checkpoints. **At checkpoints, type your changes under Other.**

## Install

1. Install [Claude Code](https://claude.com/claude-code) and sign in.
2. Have Python 3.8+ with `numpy` (for the simulation): `python3 -m pip install --user numpy`.
3. In the folder you want as your Campaign Lab project, add the marketplace and install the plugin:

```bash
claude plugin marketplace add marclamparter/campaign-lab
```

```bash
claude plugin install campaign-lab@campaign-lab --scope project
```

4. Open Claude Code in that folder and type `/campaign-lab:run`. The first time, it sets up the project (the same as `/campaign-lab:setup`): it adds `companies/`, `runs/`, `learnings.md`, the channel benchmarks, the example and `.gitignore` lines, never overwriting a file, and checks Python and numpy.
5. Optional: Google Chrome with the Claude in Chrome extension, so research agents can read social platforms and ad libraries (read only). Without it those channels are marked "not measured".

## Commands

| Command | What it does |
|---|---|
| `/campaign-lab:setup` | Sets up the current folder as a Campaign Lab project (`--no-example` leaves the example out) |
| `/campaign-lab:run` | Starts a run: `/campaign-lab:run company=<company> product=<product> <run-name> quick\|full`, or `/campaign-lab:run resume` |
| `/campaign-lab:dashboard` | Builds the dashboard for every run in the project and opens the preview |

On the dashboard, the console's copy button copies `/campaign-lab:run` to paste into Claude Code; "Run in Claude Code" opens the console.

## Try the example

Setup copies one finished example run into your project: **Anthropic, Claude Design** (US first, then UK, mixed paid and organic), in `runs/example-claude-design/` with its company folder `companies/anthropic/`. Start with `runs/example-claude-design/10-recommendation.md`, or type `/campaign-lab:dashboard` (it opens on "Example run · Claude Design"; your own runs are added to the Run dropdown as 1, 2, 3 …).

## A run

1. **Setup (4 screens):** run size and company (**New company** first; the example company is offered too), campaign type, mode (paid, organic or mixed), duration and launch date, product, region and key metrics, then the budget for the first test. A new company's folder is created for you from the plugin's template.
2. **Research runs on its own** (competitors, content, ads, market, brand). No questions until checkpoint 1.
3. **Four checkpoints** (research, strategy, copy, budget). Each asks two things: your decision (**Approve**, **Redo** or **Stop**; at checkpoint 4, a budget option) and a rating from 1 to 5. **To change anything, type your changes under Other** ("Your changes (type here)"): Other means approve with your changes.
4. **Read the result:** `runs/<date>-<company>-<name>/10-recommendation.md`, and the run's page in the dashboard.

| Run size | Machine time | Simulation runs | When |
|---|---|---|---|
| **Quick** | about 35 minutes | 2,000 | a company already run once, with research under 30 days old to reuse |
| **Full** | about 60 minutes | 5,000 | a company's first run (always), or when the market has changed |

Time counts machine time only, not time waiting for you. **Interrupted?** Type `/campaign-lab:run resume`; nothing finished is repeated.

## How it works

- `/campaign-lab:run` starts the **coordinator**, a skill that works like a project manager: it starts each agent with a four-part brief (goal, output, inputs, boundaries), keeps the run's `state.json` and runs the checkpoints.
- Each agent **starts fresh** and hands over through files in the run folder: a readable report (`.md`) and a short JSON summary (`.json`). The plugin's write guard (a hook that reads which agent is calling) lets each agent write only its own files.
- **The 12 agents:** competitor scout, content analyst, ads analyst, market researcher and brand auditor (research); strategist, SEO specialist (organic and mixed runs), copywriter and verifier (decisions and copy); media planner, simulator and monitor (simulation). The coordinator writes the final recommendation.
- **The simulation** (`cl-simulate`) is plain code: rates as Beta distributions, costs as log-normal, P10 / P50 / P90 over thousands of runs, with diminishing returns, ad fatigue and stop rules.
- **Connections** ("add our HubSpot data", "send results to Slack", "exclude Meta") are saved in `companies/<company>/connections.md`. Claude connectors are the default; for an API key or webhook, Campaign Lab adds an empty line to `secrets.local.env` and **you** fill in the value (never in the chat). Check with `cl-connect status <company>`.

## Where things are

| In your project | In the plugin (read-only) |
|---|---|
| `companies/<company>/`: inputs, brand file, idea bank, connections | `reference/rules.md` and `reference/playbook.md`: the rules every run follows |
| `runs/<date>-<company>-<name>/`: one file per step, `10-recommendation` first | `agents/`, `skills/`: the 12 agents, the coordinator and the copied marketing skills |
| `learnings.md`, `benchmarks/channels.md`: grow with every run | `scripts/`, `bin/`, `hooks/`: plain code, the `cl-*` commands and the guards |
| `dashboard/preview.html`: built by `/campaign-lab:dashboard` | `example/`: the Claude Design example |

Your project's `.gitignore` keeps company folders, runs, keys and the built dashboard out of git. To change the playbook for one project, put your own `playbook.md` in the project folder: it wins over the plugin's.

## Good to know

- All numbers are ranges and estimates, never facts. Growth campaigns are judged on cost per MQL against a ceiling; in mixed runs the ceiling judges the paid part, and organic is judged on its own measures.
- Keys never go in project files or git: only in `secrets.local.env` (git-ignored), read only by `cl-connect`; a hook blocks every other tool from it.
- Campaign Lab never changes its own rules: it proposes changes at the end of a run and applies them only if you ask.

## Developing the plugin

This repository is the plugin (`plugins/campaign-lab/`) and its marketplace (`.claude-plugin/marketplace.json`), with no company data. Test with `python3 -m unittest discover -s tests` (runs against a temporary project) and `claude plugin validate plugins/campaign-lab`. Try a local copy with `claude --plugin-dir <path-to-repo>/plugins/campaign-lab` in a project folder.

## Licence

MIT for Campaign Lab's own code and text ([LICENSE](LICENSE)). Several skills in `plugins/campaign-lab/skills/` are adapted copies of [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (commit `5b2b400`, MIT licence, Corey Haines): `ab-testing`, `ad-creative`, `ads`, `competitor-profiling`, `content-strategy`, `copywriting`, `customer-research`, `reverse-engineer-marketing` and `social`. They keep their own licence file, [skills/LICENSE-marketingskills.txt](plugins/campaign-lab/skills/LICENSE-marketingskills.txt), and each keeps a source line and a "Campaign Lab adaptations" block at the top of its `SKILL.md`; the upstream text below it is unchanged. The Anthropic Marketing plugin is a separate plugin, not copied. See [SKILLS-MAP.md](plugins/campaign-lab/skills/SKILLS-MAP.md).
