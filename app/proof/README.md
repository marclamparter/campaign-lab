# SDK proof

A tiny proof, not the app. `proof.mjs` uses the Claude Agent SDK (TypeScript SDK, plain Node, no build step) to:

1. start `/campaign-lab` in a copy of this project,
2. catch Setup 1/4 (AskUserQuestion) and print each question with numbered options,
3. send your typed answer back, so Claude Code carries on to the next question,
4. stop as soon as the first question after Setup 1/4 appears.

It proves a console can drive the coordinator's checkpoints from outside Claude Code. Tested on 2026-11-28: Setup 1/4 (run size, company) was answered from the terminal, Claude moved on to Setup 2/4, and the real `runs/` was unchanged (checksums compared before and after).

## How to run

Needs Node 18+ and a logged-in Claude Code (`claude`). Each run is a real Claude session and costs tokens.

```bash
cd app/proof && npm install
```

```bash
rsync -a --exclude .git --exclude node_modules --exclude app ../../ /tmp/campaign-lab-copy/
```

```bash
node proof.mjs /tmp/campaign-lab-copy
```

Type the option number, several numbers separated by commas for multi-select, or any text for "Other". The script refuses to run on the real `Desktop/campaign-lab` folder.

## Open points for the app

- **Plain-chat questions.** "Company name and website?" (New company, or a company typed under Other) is asked as plain chat, not with AskUserQuestion, so `canUseTool` never sees it. The console has to handle plain-chat questions too: show Claude's text when a turn ends and send the reply as the next user message.
- **Exact keys and screen ends.** Answers go back as `updatedInput.answers`, keyed by the exact question text (multi-select labels joined with commas). There is no "Setup screen done" event: the end of a screen is found from the "Setup n/4:" prefix the skill puts on every Setup question.
- **Copy only until writes are safe.** Blocking writes doesn't work: when Write, Edit or Bash is hidden or denied by a hook, the coordinator sees it can't create the run folder and stops before Setup. So the proof allows every tool and runs only on a throwaway copy of the lab. The app needs a safe way to write (its own run folder, or the lab's `guard_write.py` rules applied to the main session) before it points at the real project.
