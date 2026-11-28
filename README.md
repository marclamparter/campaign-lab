# Campaign Lab

**A B2B campaign simulator for Claude Code.** A team of AI agents researches a company's market, competitors and brand, proposes one small digital campaign, writes the copy and simulates running it thousands of times. **Nothing is published and no money is spent.** The result is a recommendation management can act on: which campaign, for whom, on which channel, with which offer, at what budget, and the expected cost per marketing qualified lead (MQL), always as a range.

It works for any company: each company has its own folder under `companies/`, and everything else is shared. The rules live in [CLAUDE.md](CLAUDE.md) and [playbook.md](playbook.md).

> **Quick start**
>
> 1. Open the campaign-lab folder in Claude Code.
> 2. Type `/campaign-lab`.
> 3. Answer the Setup screens and the 4 checkpoints. **At checkpoints, type your changes under Other.**

## Install

1. Install [Claude Code](https://claude.com/claude-code) and sign in.
2. Get this folder (clone or download it) and open it in Claude Code: `cd campaign-lab && claude`.
3. Have Python 3 (for the simulation and dashboard scripts; standard library plus `numpy`): `python3 -m pip install numpy`.
4. Optional: Google Chrome with the Claude in Chrome extension, so research agents can read social platforms and ad libraries (read only). Without it those channels are marked "not measured".

Check the install with `python3 -m unittest discover -s tests`.

## Try the example

The project ships with one finished example run: **Anthropic, Claude Design** (US first, then UK, mixed paid and organic), in [runs/example-claude-design/](runs/example-claude-design/) with its company folder [companies/anthropic/](companies/anthropic/). Start with [10-recommendation.md](runs/example-claude-design/10-recommendation.md), or open the dashboard:

```bash
python3 dashboard/v7-publish/make.py
```

then open `dashboard/v7-publish/preview.html` (it opens on "Example run · Claude Design"; your own runs are added to the Run dropdown as 1, 2, 3 …).

## Run /campaign-lab

Type `/campaign-lab` (optionally `company=<company> product=<product> <run-name> quick|full`). Then:

1. **Setup (4 screens):** run size and company (**New company** first; the example company is offered too), campaign type, mode (paid, organic or mixed), duration and launch date, product, region and key metrics, then the budget for the first test. A new company's folder is created for you from `companies/_template/`.
2. **Research runs on its own** (competitors, content, ads, market, brand). No questions until checkpoint 1.
3. **Four checkpoints** (research, strategy, copy, budget). Each asks two things: your decision (**Approve**, **Redo** or **Stop**; at checkpoint 4, a budget option) and a rating from 1 to 5. **To change anything, type your changes under Other** ("Your changes (type here)"): Other means approve with your changes.
4. **Read the result:** `runs/<date>-<company>-<name>/10-recommendation.md`, and the run's page in the dashboard.

| Run size | Machine time | Simulation runs | When |
|---|---|---|---|
| **Quick** | about 35 minutes | 2,000 | a company already run once, with research under 30 days old to reuse |
| **Full** | about 60 minutes | 5,000 | a company's first run (always), or when the market has changed |

Time counts machine time only, not time waiting for you. **Interrupted?** Type `/campaign-lab resume`; nothing finished is repeated.

## Add agents and connections by prompt

You change the lab by asking for it in Claude Code, in plain words. Campaign Lab proposes rule changes and applies them only when you say yes.

- **An agent or step:** e.g. "Add an agent that checks our pricing page before the copy step." It gets a file in `.claude/agents/` with a one-line `lab:` field, its place in the lab map at the end of `.claude/skills/campaign-lab/SKILL.md`, and its own files in the write guard (`scripts/guard_write.py`). The dashboard draws the new step on the next build.
- **A connection:** e.g. "add our HubSpot data", "send results to Slack", "stop using HubSpot", "exclude Meta". It is saved in `companies/<company>/connections.md`. Claude connectors (`/mcp`) are the default; for an API key or webhook, Campaign Lab adds an empty line to `secrets.local.env` and **you** fill in the value (never in the chat). Check with `python3 scripts/connect.py status <company>`.

## How the agents work

- `/campaign-lab` starts the **coordinator**, a skill that works like a project manager: it starts each agent with a four-part brief (goal, output, inputs, boundaries), keeps the run's `state.json` and runs the checkpoints.
- Each agent **starts fresh** and hands over through files in the run folder: a readable report (`.md`) and a short JSON summary (`.json`). A write guard lets each agent write only its own files.
- **The 12 agents:** competitor scout, content analyst, ads analyst, market researcher and brand auditor (research); strategist, SEO specialist (organic and mixed runs), copywriter and verifier (decisions and copy); media planner, simulator and monitor (simulation). The coordinator writes the final recommendation.
- **The simulation** (`scripts/simulate.py`) is plain code: rates as Beta distributions, costs as log-normal, P10 / P50 / P90 over thousands of runs, with diminishing returns, ad fatigue and stop rules.

## Where the outputs are

Everything for one run is in `runs/<date>-<company>-<name>/`: steps `01`–`09` (research, strategy, copy and check, media plan, simulation, day-by-day monitor), **`10-recommendation` (start here)**, `state.json` and `raw/` (working files). Per company: `companies/<company>/inputs.md` (business inputs, all assumptions until confirmed), `brand.md` (brand file), `ideas.md` (unused ideas) and `connections.md`. Shared: [benchmarks/channels.md](benchmarks/channels.md) and [learnings.md](learnings.md) (ratings, lessons, proposed rule changes).

Your own company folders and runs stay local: they are git-ignored and left out of packages. Only the example ships.

## Good to know

- All numbers are ranges and estimates, never facts. Growth campaigns are judged on cost per MQL against a ceiling; in mixed runs the ceiling judges the paid part, and organic is judged on its own measures.
- Keys never go in project files or git: only in `secrets.local.env` (git-ignored), read only by `scripts/connect.py`; a hook blocks every other tool from it.
- Campaign Lab never changes its own rules: it proposes changes at the end of a run and applies them only if you ask.

## Third-party skills and licence

Several skills in `.claude/skills/` are adapted copies of [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (commit `5b2b400`, MIT licence, Corey Haines): `ab-testing`, `ad-creative`, `ads`, `competitor-profiling`, `content-strategy`, `copywriting`, `customer-research`, `reverse-engineer-marketing` and `social`. Each copy keeps a source line and a "Campaign Lab adaptations" block at the top of its `SKILL.md`; the upstream text below it is unchanged. The licence text is in [.claude/skills/LICENSE-marketingskills.txt](.claude/skills/LICENSE-marketingskills.txt); keep it with the copies if you share this project. The Anthropic Marketing plugin is enabled as a plugin, not copied. See [.claude/skills/SKILLS-MAP.md](.claude/skills/SKILLS-MAP.md).
