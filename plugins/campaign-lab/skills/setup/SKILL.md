---
name: setup
description: Sets up a Campaign Lab project in the current folder - companies/, runs/, learnings.md, channel benchmarks, the Claude Design example and .gitignore lines - and checks Python, numpy and Anthropic's marketing plugin. Start with /campaign-lab:setup [--no-example].
disable-model-invocation: true
argument-hint: "[--no-example]"
---

# Campaign Lab setup

1. Run `cl-setup $ARGUMENTS` with Bash in the working folder. It adds only what is missing and never overwrites a file.
2. Tell the user in 2–4 lines what it added, and whether Python, numpy and the marketing plugin are ready. If numpy is missing, show the install command it printed in a `bash` block and say the simulation needs it. If the marketing plugin is missing, show its two install commands in `bash` blocks and say which five skills the agents then cannot load (rules.md, V20). Never install packages or plugins yourself.
3. Close with the next steps: `/campaign-lab:dashboard` to see the example, `/campaign-lab:run` to start a run.

Never write to `${CLAUDE_PLUGIN_ROOT}`: the plugin is read-only.
