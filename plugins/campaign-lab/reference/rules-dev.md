# Campaign Lab — rules: maintainers

For changing and releasing the plugin. No run step reads it. Rule IDs are the same as before the split (`rules.md`, Rule files).

## Testing

- **Code checks:** output files exist, follow the format, every claim has a source.
- **AI judge:** one judge per quality criterion, with a rubric and the option to answer "unknown".
- **Human calibration:** compare the judge's scores with the user's ratings on 20–30 cases before trusting it.

## Technical setup

- Campaign Lab is a Claude Code plugin (`${CLAUDE_PLUGIN_ROOT}`); a project is any folder set up by `cl-setup` (`/campaign-lab:run` runs it on first use; `/campaign-lab:setup` runs it alone). The file names `rules.md` and `playbook.md` must stay exactly as they are.
- The plugin's source repository is the only master copy of the plugin's files. The installed copy is replaced on update, so changes to rules, agents or skills are made in the source and released as a new version.
- **V20. The marketing plugin is checked at Setup.** The agents preload five skills from Anthropic's marketing plugin (`marketing:campaign-plan`, `brand-review`, `competitive-brief`, `seo-audit`, `draft-content`). Setup (`scripts/setup_project.py`) reports whether it is enabled (user or project settings) and, if not, which skills are missing and the two install commands; the README's install steps say the same. Why: a user without it got no word that five skills were not loaded.
- **V21. Never commit with a red test.** Before a commit the affected tests run green (`python3 tools/test_affected.py`: pytest-testmon plus every test file that names a changed file); before a release the whole suite (`python3 -m pytest`, V44). A test that fails is rerun first; if it fails again it is fixed, never committed around. A flaky test is made reliable (find why, then fix), not ignored. Why: a commit went in with one failing test that was later shown to be flaky.
- **V19. Every dev commit bumps the dev version.** On a dev branch the version is `x.y.z-dev.N`, and each commit that changes the plugin raises N first (`python3 tools/bump_dev.py`), so `claude plugin update` always picks it up (the plugin cache is keyed by version). `tests/test_dev_version.py` fails when two commits share a dev version or when changed plugin files would be committed under the last commit's version. A release drops the `-dev` part and is set by hand. The demo (V9) may stay at its dev series (`x.y.z-dev`) between dev commits. Why: a branch update kept 1.1.0-dev, so the install kept the old copy.
- **V9. The demo is part of every release.** A release sets the new version in `.claude-plugin/plugin.json`, then rebuilds the public demo (`docs/demo/index.html` in the source repository, served on GitHub Pages) with `tools/build_demo.py`: both shipped examples, built by this version, the version stamped in the page, no local paths. `tests/test_demo.py` fails when the demo's version is not the one in `plugin.json`. Then tests, validate, commit, tag. Why: the demo stayed at 1.0.6 while the plugin moved on.
- All agents are built as Claude Code subagents, not with the Agent SDK. Packaging with the SDK may come later.
- Agents live in `${CLAUDE_PLUGIN_ROOT}/agents/<name>.md` with frontmatter: name, description, tools (least privilege), model, skills to preload, `memory: project`, `maxTurns`.
- **Lab map:** each agent's frontmatter also has a one-line `lab:` field (step, phase, wave, outputs, summary); the Setup questions, checkpoints, rail and the rest of the run's shape live in the lab map at the end of the campaign-lab skill. A new agent, step, question or metric is added there (or in playbook §2a) and nowhere else: the dashboard draws everything from these sources on the next build.
- Agents start with a fresh context, so each agent file must be self-contained, and every handoff happens through files in `runs/`.
- Every agent saves two files per step in `runs/` (V96): a short JSON summary (e.g. `06-strategy.json`, about 6 KB, with key numbers, decisions, sources and status) and its evidence file (`06-strategy.evidence.json`). The readable report is rendered from them by code; runs before 1.2.0-dev.4 also kept a markdown file.
- The coordinator is a skill at `${CLAUDE_PLUGIN_ROOT}/skills/run/SKILL.md` with `disable-model-invocation: true`. It runs in the main conversation and owns all three checkpoints. Agents never ask the user directly.
- `cl-simulate` models rates (CTR, conversion, funnel steps) as Beta distributions and costs (CPC, CPM) as log-normal, runs at least 1,000 times, and reports P10/P50/P90.

## v1 fixes (2026-11-29)

From the first KUKA run. Each fix has a test in `tests/test_v1_fixes.py` (or the test named) that fails if it comes back.

- **B1. Install at user scope.** The README installs the plugin once with `--scope user`, then: make a folder, open Claude Code there, type `/campaign-lab:run`. Why: a project-scope install has to be repeated in every folder.
- **C. Shipped examples.** KUKA (awareness, DACH), Perplexity Search API (lead gen, mixed), and from 1.2.0 Harvey Command Center and Supabase Database (lead gen, mixed, real Full runs frozen on 1.2.0-dev.10 and dev.18, V148; `example_order` keeps the older examples' numbers) ship next to Claude Design (lead gen). Labels follow V22. Why: one example showed only the lead-gen shape.

## Perplexity run fixes (1.1)

From the Perplexity Search API run (2026-11-30, 91 min, rating 4). The builder, agents and scripts are fixed, never the run's own files (the run ships rebuilt, not rerun, as the third example). Tests: `tests/test_perplexity_fixes.py`, names starting with the ID.

- **V44. A fast test suite, same tests.** `python3 -m pytest` runs the suite in parallel (pytest-xdist, a whole file per worker, `pytest.ini`); every page check is a tab of one shared Chrome per process over the DevTools pipe (`dashboard/v7-publish/browser.py`, same viewport and virtual-time budget as the command line; `CL_CHROME_PER_CHECK=1` starts one Chrome per check as before); the test project's dashboard is built once per process and the full layout check runs once (`tests/_lab.py` `build`); the collision sweep loads each page once and widens it through every width, all runs side by side; the page's fonts are self-hosted and inlined (`dashboard/v7-publish/fonts/`, SIL OFL), so no check waits on the network. `python3 -m unittest discover -s tests` still runs the same tests. Dev tools: `requirements-dev.txt`. Why: the suite took over 3 minutes, and one Chrome start and one font fetch per check were most of it.

## The leaner run (1.2): from the Cohere run

From the Cohere full run (2026-12-05, 1.2.0-dev.6): 93.7 minutes of machine time without the Mac's sleep, against 60 for Full (`docs/handover.md`, measured from the session transcripts). The owner said yes to these fixes on 2026-12-06: efficiency, not more features. Numbers live in files written by code; judgement lives in agent files. Full keeps every check. Runs from 1.2.0-dev.7 on follow them. Tests: `tests/test_speed3.py`.

- **V148. Shipped examples are frozen with the version they were made on.** An example is copied in once, in the release that adds it, and never rebuilt or re-run by a later release; its `state.json` keeps the `plugin_version` it was made with, and the page is to show that version beside the run (planned for 1.2.1, not built in 1.2.0). Checks for newer versions skip it by that version (the `*_FROM` gates). *Source:* owner's decision, 2026-12-06, after rebuilding the Cohere run on a newer build changed its numbers (83 to 16 MQLs).
- **V162. Install by pasting one line.** The install steps (lab map `dashboard.install`, the README's quick start, the console's install screen) are: paste "Install the Campaign Lab plugin: run claude plugin marketplace add marclamparter/campaign-lab, then claude plugin install campaign-lab@campaign-lab." into Claude Code; start a new session; `/campaign-lab:run`. The `/plugin` commands stay as one small "Or in Terminal:" line; the console's subtitle says "Paste this into Claude Code." (one message). The install text never says "restart" (1.2.2). *Source:* owner's decision, 2026-12-06 (1.2.1).

## Releases: the Claude artifact

- **V63. Every push to GitHub republishes the Claude artifact, in the same step.** A release or any other push: `tools/publish_artifact.py prepare` builds every shipped example and the page files; when the payload's digest differs from the one in `docs/artifact.json`, its data files are uploaded and the artifact "Campaign Lab v7" gets its datasets and files in one batch (same artifact and link, sharing untouched, each dataset naming its release), then `tools/publish_artifact.py record` reads the artifact back and writes the release and digest only when the live artifact holds this build (V74), committed before the push. It needs no question to the owner; if it fails, the push stops and the owner is told, so GitHub and the artifact are never on different builds. `tests/test_artifact.py` rebuilds the payload and fails when its digest, the plugin version or the latest release tag differs from the record; the digest check is skipped on a dev version (`x.y.z-dev.N`), where the artifact still holds the last release, and always runs on a release version, so "never commit with a red test" (V21) holds on a dev branch. A hand check the owner reports is recorded (`publish_artifact.py checked`) until the payload changes. The artifact's link is never in the public repository. Why: the artifact stayed at 1.0.6 while the plugin reached 1.1.1.
- **V71. No claude.ai artifact link in the repository.** Artifacts are private; their links never go in a tracked file. The privacy scan (`tests/test_release_fixes.py`, V58) fails on any claude.ai artifact link in a shipped file, whatever its shape (`/artifact/`, `/code/artifact/`, `/public/artifacts/`). Why: an old private test artifact's link sat in `docs/dashboard-plan.md`.
- **V72. Every release retakes the README screenshots from the built demo and checks the README against it.** After `tools/build_demo.py`, `tools/screenshots.py` shoots `docs/dashboard.png` (the whole front page, install/run bar included) and `docs/architecture.png` (the whole Architecture pop-up) from `docs/demo/index.html` in headless Chrome, 1440 px wide, and records the demo's and each picture's sha256 in `docs/screenshots.json`. `tests/test_readme.py` fails when the demo changed after the pictures were taken or a picture was changed by hand, and when the README's tagline, "Simulation steps" rail, "/ install first, then run" bar, agent count, checkpoint count or Setup screens differ from the build (the install steps: `tests/test_install_steps.py`, V67). Why: at 1.1.4 the README still showed 1.0.4 screenshots and described a console that was gone.
- **V73. A browser test waits for what it checks, never for a time.** A test that drives the page does each step as an action and the condition that says it has happened (`browser.Tab.wait`: the expression is polled until it holds, up to a timeout that names it), and reads the page only then; no `setTimeout`, `sleep` or virtual-time budget decides when a click has landed or a pop-up is open. Why: `tests/test_console_modes.py` clicked at 1.5 s and read at 2.5 s of virtual time and failed under the full suite's load at 1.1.5.
- **V74. The artifact record is the live artifact, read back by code.** `tools/publish_artifact.py record <release> <dir> <readback.json>` reads the artifact back itself: it downloads every dataset's upload from the artifact's public frame host (`https://<artifact id>.frame.claudeusercontent.com/_blob/<id>`; readback.json names the host and each dataset's upload id as the artifact's dataset documents give it; no other host is accepted) and hashes the bytes exactly as it hashes the payload. The five page files (index.html, app.js, v4.js, v7.js, markdown.js) are either read back in full or checked by the owner on the live page, recorded with each file's database version and update time and the owner's words. It writes `docs/artifact.json` (the live digest, the day, how the data and the page files were read back) only when the read-back matches the build; otherwise nothing is written and the push stops (V63). A read-back made of local copies, a local host, a dataset not read back or a page check without the owner's words and every file's version fails. `tests/test_artifact.py` fails when the record has no live digest or it differs from the build's, and tests these refusals. Why: at 1.1.5 `docs/artifact.json` said 1.1.4 while the artifact still held 1.1.3 data (the record had been written from the build); at 1.2.6 the artifact tools could no longer save a read-back to disk, and a read-back assembled from local files was refused (owner's decision, 2026-12-14).

## Release 1.1.0 fixes

Every item here has a test in `tests/test_release_fixes.py`.

- **V57. The quick Perplexity run is the third example.** The quick run (free-tier guide, with the challenger) replaces the full Perplexity run: words per W1/W2, no local paths, references to the earlier full run as plain text. Why: it shows the challenger and a quick run.
- **V58. No personal data in what ships or is pushed.** The repository's git identity is "Marcelo Lamparter" with the GitHub noreply address; a test scans every shipped file and the history of main and the release tags (authors, committers, messages, every added line) for the machine's user and host names and home-folder paths, and fails on any. Why: early commits carried the machine's name and email.

## Challenger (1.1)

Built from the mock-up (`docs/challenger-checkpoint-mockup.md`) after the user approved it. Tests: `tests/test_challenger.py`, names starting with the ID.

**Proposed, not applied (approval first):** the remaining time fixes in `docs/run-time-analysis.md` (a budget line at checkpoints, more checks before the verifier). **Parked for 1.2:** an organic sign-up forecast (organic leads per month for a sign-up product).

## Content offer and channels (branch content-offer)

Tests: `tests/test_content_offer.py` and `tests/test_channels.py`, names starting with the ID.

- **C5. Old runs stay as they are.** Both shipped examples build and pass every test unchanged; nothing above is required of a run made before 1.1.

## Polarise run fixes (1.2.6)

From the Polarise full run (2026-12-14, 1.2.5, an awareness run with a PR focus in DACH). Each fix is a rule, a code check and a test (`tests/test_polarise_fixes.py`).

- **V170. The rules are split so each step reads only what it needs.** `rules.md` holds what every step needs; `rules-run.md` the run-wide rules; `rules-setup.md`, `rules-research.md`, `rules-decisions.md` and `rules-simulation.md` one phase each; `rules-dashboard.md` and `rules-dev.md` are for the code and maintainers, and no run step reads them. `reference/must-read.json` lists the coordinator's files per step. `tests/test_rules_split.py` fails when a rules file is over 40 KB, a step's must-read is over 90 KB, a rule ID is in two files, or a rules file is in no step's list and not marked for maintainers. A new rule goes in the file of the phase it steers. *Source:* the Polarise run (2026-12-14, 1.2.5), rules.md had grown to 133 KB and the coordinator read it only in part; owner's decision 2026-12-14.
