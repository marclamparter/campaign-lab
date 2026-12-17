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
    "competitor-scout": ["runs/*/01-competitors.json",
                         "runs/*/01-competitors.evidence.json"],
    "content-analyst": ["runs/*/02-content.json", "runs/*/raw/02-*",
                        "runs/*/02-content.evidence.json"],
    "ads-analyst": ["runs/*/03-ads.json", "runs/*/raw/03-*",
                    "runs/*/03-ads.evidence.json"],
    "market-researcher": ["runs/*/04-market.json", "benchmarks/channels.md",
                          "runs/*/04-market.evidence.json", "runs/*/raw/04-keywords.csv"],
    "brand-auditor": ["companies/*/brand.md", "runs/*/05-brand.json",
                      "runs/*/05-brand.evidence.json"],
    "strategist": ["runs/*/06-strategy.json",
                   "runs/*/06-strategy.evidence.json"],
    "challenger": ["runs/*/06a-challenge.json",
                   "runs/*/06a-challenge.evidence.json"],
    "copywriter": ["runs/*/07-copy.json",
                   "runs/*/07-copy.evidence.json"],
    "verifier": ["runs/*/07-verify.json",
                 "runs/*/07-verify.evidence.json"],
    "media-planner": ["runs/*/08-media-plan.json",
                      "runs/*/08-media-plan.evidence.json", "runs/*/raw/08-sim-input.json"],  # V88: cl-simfiles reads it
}

# Bash: command must start with one of these prefixes, with no shell chaining.
TEARDOWN = "cl-teardown "  # bin/: the reverse-engineer-marketing teardown script
SIMULATE = "cl-simulate "  # bin/: scripts/simulate.py
TIME = "cl-time "  # bin/: scripts/timing.py; agents may only ask how much of their budget is left (V94)
PLAN = "cl-plan "  # bin/: scripts/plan_draft.py; the media planner runs only --keep-sourced (V136)
CHECK = "cl-check-step "  # bin/: scripts/check_step.py; read-only
# V155: every agent may also run `cl-time <run> left <step>`; an agent's other commands are listed here, and every
# agent's tools list holds Bash (tests/test_release_120.py checks the lists and this table match)
ALLOWED_COMMANDS = {
    "content-analyst": [TEARDOWN],
    "ads-analyst": [TEARDOWN],
    "strategist": [SIMULATE],  # V79: balances its plan before checkpoint 2 (--balance, --out raw/06-strategy-*)
    "media-planner": [SIMULATE, PLAN],  # V37: simulated ranges for its options before checkpoint 4 (--out raw/08-media-plan-*)
    "challenger": [SIMULATE],  # read-only: --summary or --limits (no --out path of its own)
    "copywriter": [SIMULATE],  # read-only: --summary (V138: numbers from code's lines)
    "verifier": [CHECK],  # V87: runs cl-check-step <run> 07-copy
}
HARNESS_TOOLS = {"SubagentHandback"}  # V155: an agent hands its report back with it; on every agent's tools list
BLOCKED_TEARDOWN = {"sc-ads", "filings"}  # paid API / needs coordinator approval
SHELL_META = re.compile(r"[;&|`<>]|\$\(|\n")
PLUGIN = "campaign-lab"  # plugin name: agent_type prefix and agent-memory folder prefix
PROTECTED = [["companies", "_template"]]  # no agent writes here, whatever its patterns say


def own_command(cmd):
    """V186: the plugin's own command called by its full path ("/…/bin/cl-time …", quoted or not) reads as "cl-time …",
    so the allow-list matches the form agents use."""
    m = re.match(r"""^(?:"([^"]*)/bin/(cl-[a-z-]+)"|'([^']*)/bin/(cl-[a-z-]+)'|(\S*)/bin/(cl-[a-z-]+))(?=\s|$)""", cmd)
    if not m:
        return cmd
    root = next(g for g in (m.group(1), m.group(3), m.group(5)) if g is not None)
    ours = os.environ.get("CLAUDE_PLUGIN_ROOT")
    if (os.path.realpath(root) != os.path.realpath(ours)) if ours else ("campaign-lab" not in root):
        return cmd  # another folder's bin: not the plugin's own command
    return (m.group(2) or m.group(4) or m.group(6)) + cmd[m.end():]


def block(msg):
    print(f"guard_write: blocked. {msg} Don't retry this call: note what you couldn't do in 'gaps' and go on "
          f"(rules.md, V155).", file=sys.stderr)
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
    guard_timing(call)
    guard_plugin(call)
    if len(sys.argv) > 1:
        agent = sys.argv[1]
    else:
        kind = call.get("agent_type") or ""
        if not kind.startswith(PLUGIN + ":"):
            if not kind:
                guard_coordinator(call)  # the coordinator (main conversation)
            sys.exit(0)  # or another plugin's agent
        agent = kind[len(PLUGIN) + 1:]
    if agent not in ALLOWED_PATHS:
        block(f"unknown agent '{agent}'.")
    tool = call.get("tool_name", "")
    args = call.get("tool_input", {}) or {}
    root = os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or call.get("cwd") or os.getcwd())

    tools = agent_tools(agent)
    if tools is not None and tool not in tools:
        block(f"{agent} may use only {', '.join(sorted(tools))} (its agent file's tools list).")
    if tool in WEB_TOOLS or tool.startswith(CHROME):
        why = web_closed(agent, root)
        if why:
            block(why)
    if tool == "Bash":
        cmd = own_command((args.get("command") or "").strip())
        if cmd.startswith(TIME) and not SHELL_META.search(cmd) and cmd.split()[2:3] == ["left"]:
            sys.exit(0)
        if cmd.startswith(CHECK) and not SHELL_META.search(cmd):
            sys.exit(0)  # V186: every agent may check its own file (read-only apart from code's own fixes)
        prefixes = ALLOWED_COMMANDS.get(agent, [])
        if not any(cmd.startswith(p) for p in prefixes):
            block(f"{agent} may only run: cl-time <run> left <step>"
                  f"{''.join(', ' + p.strip() for p in prefixes)}; one command per call (files: use Read and Glob).")
        if SHELL_META.search(cmd):
            block("no pipes, redirects or chained commands.")
        words = cmd.split()
        if cmd.startswith(SIMULATE) and ("--summary" in words or "--limits" in words) and "--out" not in words:
            sys.exit(0)  # X5: read-only: the compact summary of an existing output, or the input limits
        if cmd.startswith(SIMULATE):
            # simulate.py always writes to --out, so it must be one of this agent's files.
            out = words[words.index("--out") + 1] if "--out" in words[:-1] else ""
            if not path_ok(agent, out, root):
                block(f"--out must be one of {ALLOWED_PATHS[agent]}.")
        if cmd.startswith(PLAN) and words[2:] != ["--keep-sourced"]:
            block("the media planner runs only `cl-plan <run> --keep-sourced` (rules.md, V136).")
        if cmd.startswith(TEARDOWN):
            if len(words) > 1 and words[1] in BLOCKED_TEARDOWN:  # cl-teardown <command>
                block(f"teardown command '{words[2]}' needs coordinator approval.")
            if "--out" in words:
                i = words.index("--out")
                out = words[i + 1] if i + 1 < len(words) else ""
                if not path_ok(agent, out, root):
                    block(f"--out must be one of {ALLOWED_PATHS[agent]}.")
        sys.exit(0)

    if tool not in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
        sys.exit(0)  # reading and looking up: allowed when the tool is on the agent's list
    path = args.get("file_path") or args.get("notebook_path") or ""
    if not path_ok(agent, path, root):
        block(f"{agent} may only write {ALLOWED_PATHS[agent]} ; got '{path}'.")
    sys.exit(0)


def agent_step(agent):
    return next(os.path.basename(p).split(".")[0] for p in ALLOWED_PATHS[agent] if p.startswith("runs/*/") and p.endswith(".json"))


EXTRA_STEPS = {"market-researcher": ["04-market-channels"]}  # V125: its second brief is timed as its own step


def agent_steps(agent):
    """Every step whose passes are this agent's (V172): its step file's, plus a second brief's."""
    return [agent_step(agent)] + EXTRA_STEPS.get(agent, [])


PLUGIN_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB_TOOLS = ("WebSearch", "WebFetch")
CHROME = "mcp__claude-in-chrome__"


def agent_tools(agent):
    """V101: the tools an agent may use are its agent file's `tools:` list, enforced here (Claude Code did not
    enforce it for plugin agents: the media planner edited files with no Edit in its list)."""
    try:
        head = open(os.path.join(PLUGIN_ROOT, "agents", agent + ".md"), encoding="utf-8").read().split("---")[1]
    except (OSError, IndexError):
        return None
    m = re.search(r"^tools:\s*(.+)$", head, re.M)
    return {t.strip() for t in m.group(1).split(",")} if m else None


def web_closed(agent, root):
    """V95, V94: no web lookups in a narrow, retry or checkpoint pass, nor after 80% of a first pass's time budget:
    those turns are for writing. V166: a checkpoint pass the owner asked for more research in (`--user-requested`)
    searches like a first pass. Reads the run's code-stamped clock (timing.json); with two briefs open (V125) a
    lookup is allowed when either pass allows it."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import timing
    act = timing.active_run(root)
    if not act:
        return None
    steps = agent_steps(agent)
    live = [p for p in act[2].get("passes", []) if p.get("step") in steps and not p.get("ended")]
    if not live:
        return None
    why = None
    for p in reversed(live):
        if p.get("why") != "first" and not p.get("user_requested"):
            why = why or ("no web lookups in a %s pass: use the files you have and write (rules.md, V95)." % p.get("why"))
            continue
        budget = timing.budget(act[1], p)
        used = timing.secs(p["started"], timing.now()) / 60
        if budget and used >= 0.8 * budget:
            why = why or ("time budget: %.1f of %d min used. Stop researching and write your JSON with what you have; "
                          "list what is left in 'gaps' (rules.md, V94)." % (used, budget))
            continue
        return None
    return why


def guard_timing(call):
    """V93: timing.json is written only by cl-time and its hooks, never by hand (by an agent or the coordinator)."""
    tool, args = call.get("tool_name", ""), call.get("tool_input", {}) or {}
    if tool in ("Write", "Edit", "MultiEdit", "NotebookEdit") and os.path.basename(
            args.get("file_path") or args.get("notebook_path") or "") == "timing.json":
        block("timing.json is stamped by code: use cl-time (rules.md, V93).")
    cmd = (args.get("command") or "") if tool == "Bash" else ""
    if "timing.json" in cmd and not cmd.strip().startswith("cl-time "):
        block("timing.json is stamped by code: use cl-time (rules.md, V93).")


PLUGIN_EDIT = "A run never edits plugin files (rules.md): note the bug in the step's gaps and tell the owner."
REDIRECT = re.compile(r">>?\s*([^\s;&|<>]+)")


def guard_plugin(call):
    """E6: while a run's clock is open, nobody writes under the plugin's folder or the plugin cache (the Cohere run
    patched sim_files.py). A developer session, with no run open, is not blocked."""
    tool, args = call.get("tool_name", ""), call.get("tool_input", {}) or {}
    if tool in ("Write", "Edit", "MultiEdit", "NotebookEdit"):
        targets = [args.get("file_path") or args.get("notebook_path") or ""]
    elif tool == "Bash":
        cmd = args.get("command") or ""
        targets = REDIRECT.findall(cmd)
        for seg in re.split(r"[;&|\n]+", cmd):
            w = seg.split()
            if w and w[0] in ("cp", "mv"):
                targets.append(w[-1])  # the destination
            elif w and (w[0] == "tee" or (w[0] == "sed" and any(x.startswith("-i") for x in w))):
                targets += w[1:]
    else:
        return
    root = os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or call.get("cwd") or os.getcwd())
    guarded = [os.path.realpath(os.environ.get("CLAUDE_PLUGIN_ROOT") or PLUGIN_ROOT),
               os.path.realpath(os.path.expanduser("~/.claude/plugins"))]
    hit = False
    for t in targets:
        full = os.path.realpath(os.path.join(root, os.path.expandvars(os.path.expanduser(t.strip("'\"")))))
        hit = hit or any(full == g or full.startswith(g + os.sep) for g in guarded)
    if not hit:
        return
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import timing
    if timing.active_run(root) or os.path.exists(os.path.join(root, timing.PENDING)):
        block(PLUGIN_EDIT)


COORDINATOR_OK = ("state.json", "10-recommendation.json", "10-recommendation.evidence.json")


def guard_coordinator(call):
    """V102: the coordinator never writes an agent's step files (it overwrote the challenger's balance inputs);
    it sends the agent a message instead. It writes state.json, the recommendation and raw/coord-* files."""
    tool, args = call.get("tool_name", ""), call.get("tool_input", {}) or {}
    if tool not in ("Write", "Edit", "MultiEdit"):
        return
    p = (args.get("file_path") or "").replace(os.sep, "/")
    m = re.search(r"(?:^|/)runs/[^/]+/(raw/)?([^/]+)$", p)
    if not m or os.path.basename(p) in COORDINATOR_OK or m.group(2).startswith("coord-"):
        return
    owner = next((a for a in ALLOWED_PATHS if m.group(2).startswith(agent_step(a))), None)
    if owner:
        block(f"{m.group(2)} belongs to the {owner}: send it a message with the change (rules.md, V102).")


def extra_files(agent):
    """V30: an agent may also write its own extra files (a keyword CSV, a table) in the run folder, named after its
    step: runs/<run>/<step>-<name> and runs/<run>/raw/<step>-<name> (e.g. 04-market-keywords.csv). Never another step's."""
    step = agent_step(agent)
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
    # Match segment by segment, so `*` never spans a folder boundary.
    for pat in ALLOWED_PATHS[agent] + extra_files(agent):
        segs = pat.split("/")
        if len(segs) == len(parts) and all(fnmatch.fnmatchcase(p, s) for p, s in zip(parts, segs)):
            return True
    return False


if __name__ == "__main__":
    main()
