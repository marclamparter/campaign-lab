#!/usr/bin/env python3
"""PreToolUse hook: each Campaign Lab agent may write only to its own output files.

One plugin-level hook (hooks/hooks.json) for every tool call:
    python3 -I "${CLAUDE_PLUGIN_ROOT}/scripts/guard_write.py"
The calling agent comes from the hook input's `agent_type` ("campaign-lab:<agent>"); calls from the
main conversation or another plugin's agents carry no Campaign Lab agent and are not checked here.
(`guard_write.py <agent>` still names the agent by hand, for tests.)

Reads the tool call as JSON on stdin. Exit 0 allows it; exit 2 blocks it and the
message on stderr goes back to the agent. Write/Edit are checked against the
agent's allowed paths; Bash is checked against the agent's allowed commands.
"""
import fnmatch
import json
import os
import re
import sys

# Paths are relative to the project root. No agent may write companies/<company>/inputs.md:
# the brand auditor and market researcher put their rows in 05-brand.json / 04-market.json,
# and the coordinator merges them with scripts/merge_inputs.py after wave 1.
# Each step also writes NN-step.evidence.json (findings with sources and quotes).
# No agent writes runs/*/messages.json: only the inbox helper and the coordinator do.
# `*` in the run folder matches any run, including weekly watch folders (runs/<date>-<company>-watch/).
# `*` in companies/ matches any company folder except the template (see PROTECTED).
ALLOWED_PATHS = {
    "competitor-scout": ["runs/*/01-competitors.md", "runs/*/01-competitors.json",
                         "runs/*/01-competitors.evidence.json"],
    "content-analyst": ["runs/*/02-content.md", "runs/*/02-content.json", "runs/*/raw/02-*",
                        "runs/*/02-content.evidence.json"],
    "ads-analyst": ["runs/*/03-ads.md", "runs/*/03-ads.json", "runs/*/raw/03-*",
                    "runs/*/03-ads.evidence.json"],
    "market-researcher": ["runs/*/04-market.md", "runs/*/04-market.json", "benchmarks/channels.md",
                          "runs/*/04-market.evidence.json", "runs/*/raw/04-keywords.csv"],
    "brand-auditor": ["companies/*/brand.md", "runs/*/05-brand.md", "runs/*/05-brand.json",
                      "runs/*/05-brand.evidence.json"],
    "strategist": ["runs/*/06-strategy.md", "runs/*/06-strategy.json",
                   "runs/*/06-strategy.evidence.json"],
    "challenger": ["runs/*/06a-challenge.md", "runs/*/06a-challenge.json",
                   "runs/*/06a-challenge.evidence.json"],
    "seo": ["runs/*/06b-seo.md", "runs/*/06b-seo.json", "runs/*/06b-seo.evidence.json"],
    "copywriter": ["runs/*/07-copy.md", "runs/*/07-copy.json",
                   "runs/*/07-copy.evidence.json"],
    "verifier": ["runs/*/07-verify.md", "runs/*/07-verify.json",
                 "runs/*/07-verify.evidence.json"],
    "media-planner": ["runs/*/08-media-plan.md", "runs/*/08-media-plan.json",
                      "runs/*/08-media-plan.evidence.json"],
    "simulator": ["runs/*/08-simulation.md", "runs/*/08-simulation.json", "runs/*/raw/08-*",
                  "runs/*/08-simulation.evidence.json"],
    "monitor": ["runs/*/09-monitor.md", "runs/*/09-monitor.json", "runs/*/raw/09-*",
                "runs/*/09-monitor.evidence.json"],
}

# Bash: command must start with one of these prefixes, with no shell chaining.
TEARDOWN = "cl-teardown "  # bin/: the reverse-engineer-marketing teardown script
SIMULATE = "cl-simulate "  # bin/: scripts/simulate.py
ALLOWED_COMMANDS = {
    "content-analyst": [TEARDOWN],
    "ads-analyst": [TEARDOWN],
    "strategist": [SIMULATE],  # V79: balances its plan before checkpoint 2 (--balance, --out raw/06-strategy-*)
    "simulator": [SIMULATE],
    "media-planner": [SIMULATE],  # V37: simulated ranges for its options before checkpoint 4 (--out raw/08-media-plan-*)
    "monitor": [SIMULATE],
}
BLOCKED_TEARDOWN = {"sc-ads", "filings"}  # paid API / needs coordinator approval
SHELL_META = re.compile(r"[;&|`<>]|\$\(|\n")
PLUGIN = "campaign-lab"  # plugin name: agent_type prefix and agent-memory folder prefix
PROTECTED = [["companies", "_template"]]  # no agent writes here, whatever its patterns say


def block(msg):
    print(f"guard_write: blocked. {msg}", file=sys.stderr)
    sys.exit(2)


# Keys for connections live only in this file (gitignored). No tool call may name it: only
# scripts/connect.py reads it, inside its own process. Project-wide hook: --secrets.
SECRETS_FILE = "secrets.local.env"
SECRETS_OK = "cl-connect "


def strings(v):
    if isinstance(v, str):
        yield v
    elif isinstance(v, dict):
        for x in v.values():
            yield from strings(x)
    elif isinstance(v, list):
        for x in v:
            yield from strings(x)


def guard_secrets(call):
    tool, args = call.get("tool_name", ""), call.get("tool_input", {}) or {}
    # what the call touches (file, folder, search, command), not text it writes: a file may name the secrets file
    touched = [args.get(k) for k in ("file_path", "notebook_path", "path", "pattern", "glob", "command")]
    if not any("secrets.local" in s for s in strings(touched)):
        sys.exit(0)
    cmd = (args.get("command") or "").strip() if tool == "Bash" else ""
    if cmd.startswith(SECRETS_OK) and not SHELL_META.search(cmd):
        sys.exit(0)
    block(f"{SECRETS_FILE} holds API keys: no tool reads, searches or edits it. "
          f"Use '{SECRETS_OK.strip()} add-key <NAME>' for a new key line; the user fills it in.")


def main():
    if sys.argv[1:2] == ["--secrets"]:
        guard_secrets(json.load(sys.stdin))
    call = json.load(sys.stdin)
    if len(sys.argv) > 1:
        agent = sys.argv[1]
    else:
        kind = call.get("agent_type") or ""
        if not kind.startswith(PLUGIN + ":"):
            sys.exit(0)  # the coordinator (main conversation) or another plugin's agent
        agent = kind[len(PLUGIN) + 1:]
    if agent not in ALLOWED_PATHS:
        block(f"unknown agent '{agent}'.")
    tool = call.get("tool_name", "")
    args = call.get("tool_input", {}) or {}
    root = os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or call.get("cwd") or os.getcwd())

    if tool == "Bash":
        cmd = (args.get("command") or "").strip()
        prefixes = ALLOWED_COMMANDS.get(agent, [])
        if not any(cmd.startswith(p) for p in prefixes):
            block(f"{agent} may only run: {', '.join(p.strip() for p in prefixes) or 'no commands'}.")
        if SHELL_META.search(cmd):
            block("no pipes, redirects or chained commands.")
        words = cmd.split()
        if cmd.startswith(SIMULATE):
            # simulate.py always writes to --out, so it must be one of this agent's files.
            out = words[words.index("--out") + 1] if "--out" in words[:-1] else ""
            if not path_ok(agent, out, root):
                block(f"--out must be one of {ALLOWED_PATHS[agent]}.")
        if cmd.startswith(TEARDOWN):
            if len(words) > 1 and words[1] in BLOCKED_TEARDOWN:  # cl-teardown <command>
                block(f"teardown command '{words[2]}' needs coordinator approval.")
            if "--out" in words:
                i = words.index("--out")
                out = words[i + 1] if i + 1 < len(words) else ""
                if not path_ok(agent, out, root):
                    block(f"--out must be one of {ALLOWED_PATHS[agent]}.")
        sys.exit(0)

    path = args.get("file_path") or args.get("notebook_path") or ""
    if not path_ok(agent, path, root):
        block(f"{agent} may only write {ALLOWED_PATHS[agent]} or its memory folder; got '{path}'.")
    sys.exit(0)


def extra_files(agent):
    """V30: an agent may also write its own extra files (a keyword CSV, a table) in the run folder, named after its
    step: runs/<run>/<step>-<name> and runs/<run>/raw/<step>-<name> (e.g. 04-market-keywords.csv). Never another step's."""
    step = next(os.path.basename(p).split(".")[0] for p in ALLOWED_PATHS[agent] if p.startswith("runs/*/") and p.endswith(".md"))
    return ["runs/*/%s-*" % step, "runs/*/raw/%s-*" % step]


def path_ok(agent, path, root):
    if not path:
        return False
    full = os.path.realpath(os.path.join(root, path))
    if not full.startswith(root + os.sep):
        return False
    parts = os.path.relpath(full, root).split(os.sep)
    if any(parts[:len(p)] == p for p in PROTECTED):
        return False
    if parts[:3] == [".claude", "agent-memory", f"{PLUGIN}-{agent}"] and len(parts) > 3:
        return True  # memory: project folder
    # Match segment by segment, so `*` never spans a folder boundary.
    for pat in ALLOWED_PATHS[agent] + extra_files(agent):
        segs = pat.split("/")
        if len(segs) == len(parts) and all(fnmatch.fnmatchcase(p, s) for p, s in zip(parts, segs)):
            return True
    return False


if __name__ == "__main__":
    main()
