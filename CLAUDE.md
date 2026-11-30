# Campaign Lab — plugin source

This repository is the Campaign Lab Claude Code plugin and its marketplace, nothing else.

- The plugin is `plugins/campaign-lab/` (manifest `.claude-plugin/plugin.json`); the marketplace is `.claude-plugin/marketplace.json`.
- The rules every run follows are `plugins/campaign-lab/reference/rules.md`, with the playbook beside it. Read them before changing agents, skills or scripts.
- No company data here: `companies/` and `runs/` live in a Campaign Lab project (set up with `/campaign-lab:setup`), and `.gitignore` blocks them. The one shipped example is `plugins/campaign-lab/example/`.
- Changes to rules, playbook, agents or skills are proposed and applied only after approval (rules.md, Self-learning).
- Check a change: before a commit `python3 tools/test_affected.py` (only the tests the change can affect), before a release `python3 -m pytest` (the full suite, in parallel; both run against a temporary project; dev tools in `requirements-dev.txt`), and `claude plugin validate plugins/campaign-lab`. Never commit with a red test: rerun a failing test first, and fix it if it fails again (rules.md, V21, V44).
- A release: set the version in `plugins/campaign-lab/.claude-plugin/plugin.json`, run `python3 tools/build_demo.py` (rebuilds the public demo, `docs/demo/index.html`), then the full suite and validate above, commit, tag `campaign-lab--v<version>`, push main and the tag (rules.md, V9), then republish the Claude artifact (below).
- Every push to GitHub (a release or not) republishes the Claude artifact "Campaign Lab v7" in the same step, without asking: `python3 tools/publish_artifact.py prepare <dir>`; if its digest is the one in `docs/artifact.json` the artifact already holds this build, else upload the data files, write the artifact's datasets and files in one batch (same artifact, sharing untouched), then `python3 tools/publish_artifact.py record campaign-lab--v<version> <dir>` and commit `docs/artifact.json` before the push. If the republish fails, stop and tell the owner, and don't push: GitHub and the artifact are never on different builds (rules.md, V63).
- On a dev branch (version `x.y.z-dev.N`): run `python3 tools/bump_dev.py` before every commit that changes the plugin, so a reinstall always picks it up (rules.md, V19).
