---
name: about
description: "When the user types the plain words \"campaign lab\" or \"campaign-lab\" (without the slash command), or asks what Campaign Lab is or how to start it. Points to /campaign-lab:run and never starts a run itself."
metadata:
  version: 1.0
  written: 2026-11-29
---

# Campaign Lab: how to start

The user typed "campaign lab" (or asked about it) without the slash command. **Never start a run, ask Setup questions, start an agent or run a `cl-*` command from this skill.** A run starts only when the user types `/campaign-lab:run` (the coordinator skill has `disable-model-invocation: true`).

Answer in 3–5 lines:

1. Campaign Lab researches a company's market, competitors and brand, proposes one small digital campaign, writes the copy and simulates it. Nothing is published and no money is spent.
2. To start a run, type `/campaign-lab:run` (to continue one: `/campaign-lab:run resume`). The first run sets up the folder.
3. Other commands: `/campaign-lab:dashboard` (build the local dashboard), `/campaign-lab:setup` (set up the folder only).
4. If the folder already has runs (`runs/*/state.json`), say in one line which companies and whether one is unfinished. Read only; change nothing.
