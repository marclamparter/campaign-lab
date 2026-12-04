#!/usr/bin/env python3
"""Run times stamped by code from the system clock (rules.md, V93). Never typed by an agent or the coordinator.

Usage:  cl-time <run> begin                      the run's clock starts (at the /campaign-lab:run prompt if the hook saw it)
        cl-time <run> start <step> [--why W] [--by coordinator]   a pass starts (W: first|rework|checkpoint|retry|narrow)
        cl-time <run> end <step>                 the step's open pass ends
        cl-time <run> ask <what>                 a wait for the user starts (closed by the next prompt or `answer`)
        cl-time <run> answer                     the open wait ends
        cl-time <run> left <step>                minutes used and left in the step's time budget (agents may run it)
        cl-time <run> report [--json]            minutes per step, the coordinator's, waits, machine time vs the target
        cl-time <run> finish                     the run's clock stops
        cl-time --hook                           hooks: UserPromptSubmit, Stop, Pre/PostToolUse (stdin: the hook input)

Everything goes into <run>/timing.json, which only this script writes (the guard blocks Write and Edit on it).
Machine time = the run's clock minus the waits for the user: an AskUserQuestion until its answer, and a turn that
ends with no agent pass open until the user's next prompt (or the coordinator's next tool call). The coordinator's
own time = machine time minus the time any agent pass was open.
"""
import json
import os
import sys
import time
from datetime import datetime, timezone

SCHEMA = "campaign-lab/timing@1"
WHY = ("first", "rework", "checkpoint", "retry", "narrow")
# Time budgets in minutes per step (effort-levels.md, V94). A pass past 80% of its budget hands in what it has.
BUDGETS = {
    "full": {"01-competitors": 5, "02-content": 9, "03-ads": 8, "04-market": 10, "05-brand": 8, "06-strategy": 8,
             "06a-challenge": 4, "07-copy": 6, "07-verify": 3, "08-media-plan": 9},
    "quick": {"01-competitors": 3, "02-content": 4, "03-ads": 4, "04-market": 5, "05-brand": 4, "06-strategy": 6,
              "06a-challenge": 3, "07-copy": 5, "07-verify": 2, "08-media-plan": 7},
}
NARROW_BUDGET = 3  # minutes for a narrow, retry or checkpoint pass (no web lookups, V95)
TARGETS = {"full": 60, "quick": 30}
PENDING = os.path.join(".claude", "campaign-lab-timing.json")  # before the run folder exists (Setup screen 1)


def now():
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


def secs(a, b):
    return max(0.0, (datetime.fromisoformat(b) - datetime.fromisoformat(a)).total_seconds())


def path(run):
    return os.path.join(run, "timing.json")


def load(run):
    try:
        return json.load(open(path(run), encoding="utf-8"))
    except (OSError, ValueError):
        return None


def save(run, t):
    tmp = path(run) + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(t, f, ensure_ascii=False, indent=1)
    os.replace(tmp, path(run))


def effort(run):
    try:
        return json.load(open(os.path.join(run, "state.json"), encoding="utf-8")).get("effort") or "full"
    except (OSError, ValueError):
        return "full"


def open_passes(t):
    return [p for p in t.get("passes", []) if not p.get("ended")]


def close_wait(t, at):
    w = t.get("open_wait")
    if w:
        t.setdefault("waits", []).append({"what": w["what"], "started": w["started"], "ended": at,
                                          "seconds": round(secs(w["started"], at))})
        t["open_wait"] = None


def union_seconds(spans):
    """Seconds covered by any of the (start, end) spans: parallel passes counted once."""
    total, cur = 0.0, None
    for a, b in sorted(spans):
        if cur and a <= cur[1]:
            cur[1] = max(cur[1], b)
        else:
            if cur:
                total += (cur[1] - cur[0]).total_seconds()
            cur = [a, b]
    if cur:
        total += (cur[1] - cur[0]).total_seconds()
    return total


def report(run, t=None):
    t = t or load(run)
    if not t:
        return None
    end = t.get("ended") or now()
    wall = secs(t["started"], end)
    waits = sum(w["seconds"] for w in t.get("waits", [])) + (secs(t["open_wait"]["started"], end) if t.get("open_wait") else 0)
    steps, spans = {}, []
    for p in t.get("passes", []):
        e = p.get("ended") or end
        s = secs(p["started"], e)
        row = steps.setdefault(p["step"], {"seconds": 0, "passes": 0, "by": p.get("by", "agent")})
        row["seconds"] += s
        row["passes"] += 1
        if p.get("by", "agent") == "agent":
            spans.append((datetime.fromisoformat(p["started"]), datetime.fromisoformat(e)))
    machine = max(0.0, wall - waits)
    level = effort(run)
    return {"machine_seconds": round(machine), "wait_seconds": round(waits), "wall_seconds": round(wall),
            "agent_seconds": round(union_seconds(spans)), "coordinator_seconds": round(max(0.0, machine - union_seconds(spans))),
            "target_minutes": TARGETS.get(level, 60), "effort": level, "finished": bool(t.get("ended")),
            "steps": {k: {"minutes": round(v["seconds"] / 60, 1), "passes": v["passes"], "by": v["by"]} for k, v in steps.items()}}


def cmd(run, action, args):
    t = load(run)
    at = now()
    if action == "begin":
        os.makedirs(run, exist_ok=True)
        if t:
            print("timing: already started at %s" % t["started"])
            return 0
        started, waits = at, []
        root = os.path.dirname(os.path.dirname(os.path.abspath(run)))
        pend = os.path.join(root, PENDING)
        try:
            p = json.load(open(pend, encoding="utf-8"))
            if secs(p["started"], at) < 3600:  # the /campaign-lab:run prompt of this Setup
                started = p["started"]
                waits = p.get("waits", [])
                if p.get("open_wait"):
                    waits.append({"what": p["open_wait"]["what"], "started": p["open_wait"]["started"], "ended": at,
                                  "seconds": round(secs(p["open_wait"]["started"], at))})
            os.remove(pend)
        except (OSError, ValueError, KeyError):
            pass
        save(run, {"schema": SCHEMA, "started": started, "ended": None, "passes": [], "waits": waits, "open_wait": None})
        print("timing: run clock started %s" % started)
        return 0
    if not t:
        print("timing: no timing.json in %s: run `cl-time %s begin` first" % (run, run))
        return 1
    if action == "start":
        step = args[0]
        why = args[args.index("--why") + 1] if "--why" in args else "first"
        by = args[args.index("--by") + 1] if "--by" in args else "agent"
        if why not in WHY:
            print("timing: --why must be one of %s" % ", ".join(WHY))
            return 2
        for p in open_passes(t):
            if p["step"] == step:
                p["ended"] = at  # a pass never runs twice at once
        t["passes"].append({"step": step, "why": why, "by": by, "started": at, "ended": None})
        close_wait(t, at)
    elif action == "end":
        step = args[0]
        hit = [p for p in open_passes(t) if p["step"] == step]
        for p in hit:
            p["ended"] = at
            p["seconds"] = round(secs(p["started"], at))
        if not hit:
            print("timing: %s has no open pass" % step)
    elif action == "ask":
        close_wait(t, at)
        t["open_wait"] = {"what": " ".join(args) or "question", "started": at}
    elif action == "answer":
        close_wait(t, at)
    elif action == "finish":
        for p in open_passes(t):
            p["ended"] = at
            p["seconds"] = round(secs(p["started"], at))
        close_wait(t, at)
        t["ended"] = at
    elif action == "left":
        step = args[0]
        ps = [p for p in t["passes"] if p["step"] == step]
        if not ps:
            print("timing: %s has not started" % step)
            return 1
        p = ps[-1]
        budget = NARROW_BUDGET if p["why"] != "first" else BUDGETS.get(effort(run), BUDGETS["full"]).get(step, 8)
        used = secs(p["started"], p.get("ended") or at) / 60
        left = budget - used
        print("%s: %.1f of %d min used, %.1f left.%s" % (step, used, budget, left,
              " Hand in now: write your JSON with what you have, gaps in 'gaps'." if used >= 0.8 * budget else ""))
        return 0
    elif action == "report":
        r = report(run, t)
        if "--json" in args:
            print(json.dumps(r, indent=1))
            return 0
        for k, v in r["steps"].items():
            print("%-20s %6.1f min  %d pass%s  %s" % (k, v["minutes"], v["passes"], "" if v["passes"] == 1 else "es", v["by"]))
        print("%-20s %6.1f min" % ("coordinator", r["coordinator_seconds"] / 60))
        print("%-20s %6.1f min (not counted)" % ("waiting for you", r["wait_seconds"] / 60))
        print("%-20s %6.1f min of %d (%s run)" % ("machine time", r["machine_seconds"] / 60, r["target_minutes"], r["effort"]))
        return 0
    else:
        print(__doc__.strip().splitlines()[2])
        return 2
    save(run, t)
    return 0


def active_run(root):
    """The run whose clock is running: the newest runs/*/timing.json without 'ended'."""
    best = None
    base = os.path.join(root, "runs")
    try:
        names = os.listdir(base)
    except OSError:
        return None
    for n in names:
        p = os.path.join(base, n, "timing.json")
        try:
            m = os.path.getmtime(p)
        except OSError:
            continue
        t = load(os.path.join(base, n))
        if t and not t.get("ended") and (best is None or m > best[0]):
            best = (m, os.path.join(base, n), t)
    return best


def hook(stdin):
    """Never blocks and never fails: timing must not stop a run."""
    try:
        call = json.loads(stdin or "{}")
        ev = call.get("hook_event_name") or ""
        if call.get("agent_type") or call.get("agent_id"):
            return 0  # an agent's own tool call: its pass is timed by start/end
        root = os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or call.get("cwd") or os.getcwd())
        at = now()
        act = active_run(root)
        pend_path = os.path.join(root, PENDING)
        if act:
            run, t = act[1], act[2]
        else:
            run = None
            try:
                t = json.load(open(pend_path, encoding="utf-8"))
            except (OSError, ValueError):
                t = None
        tool = call.get("tool_name") or ""
        if ev == "UserPromptSubmit":
            prompt = (call.get("prompt") or "").strip()
            if prompt.startswith("/campaign-lab:run") and not act:
                os.makedirs(os.path.dirname(pend_path), exist_ok=True)
                t = {"started": at, "waits": [], "open_wait": None}
            elif t is None:
                return 0
            else:
                close_wait(t, at)
        elif t is None:
            return 0
        elif ev == "Stop":
            if not open_passes(t) and not t.get("open_wait"):
                t["open_wait"] = {"what": "chat", "started": at}
        elif ev == "PreToolUse" and tool == "AskUserQuestion":
            close_wait(t, at)
            t["open_wait"] = {"what": "question", "started": at}
        elif ev == "PostToolUse" and tool == "AskUserQuestion":
            close_wait(t, at)
        elif ev == "PreToolUse":
            if (t.get("open_wait") or {}).get("what") == "chat":
                close_wait(t, at)  # woken by an agent's notice, not by the user
            else:
                return 0
        else:
            return 0
        if run:
            save(run, t)
        else:
            tmp = pend_path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(t, f)
            os.replace(tmp, pend_path)
    except Exception:  # noqa: BLE001 - a timing hook never stops the run
        pass
    return 0


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv == ["--hook"]:
        return hook(sys.stdin.read())
    if len(argv) < 2:
        print(__doc__.strip().splitlines()[2])
        return 2
    return cmd(argv[0], argv[1], argv[2:])


if __name__ == "__main__":
    sys.exit(main())
