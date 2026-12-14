#!/usr/bin/env python3
"""Run times stamped by code from the system clock (rules.md, V93). Never typed by an agent or the coordinator.

Usage:  cl-time <run> begin                      the run's clock starts (at the /campaign-lab:run prompt if the hook saw it)
        cl-time <run> start <step> [--why W] [--by coordinator]   a pass starts (W: first|rework|checkpoint|retry|narrow)
        cl-time <run> end <step>                 the step's open pass ends
        cl-time <run> ask <what>                 a wait for the user starts (closed by the next prompt or `answer`)
        cl-time <run> answer                     the open wait ends
        cl-time <run> left <step>                minutes used and left in the step's time budget (agents may run it)
        cl-time <run> report [--json]            minutes per step and per pass, the coordinator's, waits, machine time vs the target
        cl-time <run> sleep <from> <to> --source S   records a sleep the heartbeat missed (e.g. from `pmset -g log`); left out
        cl-time <run> finish                     the run's clock stops
        cl-time --hook                           hooks: UserPromptSubmit, Stop, Pre/PostToolUse, SubagentStop (stdin)

Everything goes into <run>/timing.json, which only this script writes (the guard blocks Write and Edit on it).
Machine time = the run's clock minus the waits for the user: an AskUserQuestion until its answer, and a turn that
ends with no agent pass open until the user's next prompt (or the coordinator's next tool call). The coordinator's
own time = machine time minus the time any agent pass was open. Every hook call appends a line to <run>/heartbeat.log;
a gap of more than SLEEP_GAP between two lines is sleep (the Mac's lid closed) and is left out of every time (E5).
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
    "full": {"01-competitors": 4, "02-content": 6, "03-ads": 5, "04-market": 6, "04-market-channels": 6, "05-brand": 6,
             "06-strategy": 9, "06a-challenge": 3, "07-copy": 6, "07-verify": 2, "08-media-plan": 6},
    "quick": {"01-competitors": 2, "02-content": 3, "03-ads": 3, "04-market": 4, "05-brand": 3, "06-strategy": 5,
              "06a-challenge": 3, "07-copy": 4, "07-verify": 2, "08-media-plan": 4},
}
NARROW_BUDGET = 3  # minutes for a narrow, retry or checkpoint pass (no web lookups, V95)
TARGETS = {"full": 60, "quick": 30}
PENDING = os.path.join(".claude", "campaign-lab-timing.json")  # before the run folder exists (Setup screen 1)
HEARTBEAT = "heartbeat.log"  # beside timing.json: one ISO time per hook call, appended (E5)
SLEEP_GAP = 600  # seconds: design choice; longest tool call seen ~3 min
REPAIRS = ("retry", "rework")  # S1, V95: a step gets one repair; checkpoint and narrow passes are not limited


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


def budget(run, p):
    """Minutes for a pass: a first pass, or a checkpoint pass the owner asked more research in (V166), gets the
    step's budget; narrow, retry and other checkpoint passes NARROW_BUDGET."""
    if p.get("why") == "first" or p.get("user_requested"):
        return BUDGETS.get(effort(run), BUDGETS["full"]).get(p["step"], 8)
    return NARROW_BUDGET


class locked:
    """V172: one hook or command at a time changes the run's times (parallel agents' hooks fire together, and a lost
    update left a pass open). The lock is on heartbeat.log, a file the run already has."""
    def __init__(self, run):
        self.run = run

    def __enter__(self):
        import fcntl
        self.f = open(os.path.join(self.run, HEARTBEAT), "a")
        fcntl.flock(self.f, fcntl.LOCK_EX)
        return self

    def __exit__(self, *a):
        self.f.close()  # closing releases the lock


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


def heartbeat(run):
    """One line per hook call. O_APPEND: parallel agents' hooks never overwrite each other's lines."""
    fd = os.open(os.path.join(run, HEARTBEAT), os.O_WRONLY | os.O_APPEND | os.O_CREAT, 0o644)
    try:
        os.write(fd, (now() + "\n").encode())
    finally:
        os.close(fd)


def sleep_gaps(run, start, end):
    """(from, to) of every gap over SLEEP_GAP between consecutive heartbeats inside the run's wall time."""
    beats = []
    try:
        for line in open(os.path.join(run, HEARTBEAT), encoding="utf-8"):
            try:
                beats.append(datetime.fromisoformat(line.strip()))
            except ValueError:
                pass
    except OSError:
        return []
    beats = sorted(b for b in beats if start <= b <= end)
    return [(a, b) for a, b in zip(beats, beats[1:]) if (b - a).total_seconds() > SLEEP_GAP]


def cut(a, b, gaps):
    """The parts of the span (a, b) outside the gaps."""
    out = []
    for g0, g1 in gaps:
        if g1 <= a or g0 >= b:
            continue
        if g0 > a:
            out.append((a, g0))
        a = max(a, g1)
    return out + ([(a, b)] if a < b else [])


def report(run, t=None):
    t = t or load(run)
    if not t:
        return None
    end = t.get("ended") or now()
    wall = secs(t["started"], end)
    waits = sum(w["seconds"] for w in t.get("waits", [])) + (secs(t["open_wait"]["started"], end) if t.get("open_wait") else 0)
    dt = datetime.fromisoformat
    gaps = sorted(sleep_gaps(run, dt(t["started"]), dt(end)) + [(dt(z["from"]), dt(z["to"])) for z in t.get("sleeps", [])])
    wspans = [(dt(w["started"]), dt(w["ended"])) for w in t.get("waits", [])]
    wspans += [(dt(t["open_wait"]["started"]), dt(end))] if t.get("open_wait") else []
    sleep = union_seconds(wspans + gaps) - union_seconds(wspans)  # a sleep during a wait is already left out
    steps, spans = {}, []
    for p in t.get("passes", []):
        parts = cut(dt(p["started"]), dt(p.get("ended") or end), gaps)
        row = steps.setdefault(p["step"], {"seconds": 0, "passes": 0, "by": p.get("by", "agent"), "each": []})
        sec = sum((b - a).total_seconds() for a, b in parts)
        row["seconds"] += sec
        row["passes"] += 1
        row["each"].append({"why": p.get("why", "first"), "minutes": round(sec / 60, 1)})  # V146: minutes per pass
        if p.get("by", "agent") == "agent":
            spans += parts
    machine = max(0.0, wall - waits - sleep)
    level = effort(run)
    return {"machine_seconds": round(machine), "wait_seconds": round(waits), "wall_seconds": round(wall),
            "sleep_seconds": round(sleep), "agent_seconds": round(union_seconds(spans)), "coordinator_seconds": round(max(0.0, machine - union_seconds(spans))),
            "target_minutes": TARGETS.get(level, 60), "effort": level, "finished": bool(t.get("ended")),
            "steps": {k: {"minutes": round(v["seconds"] / 60, 1), "passes": v["passes"], "by": v["by"], "each": v["each"]}
                      for k, v in steps.items()}}


def steps_of(step):
    """The steps timed for the agent that owns `step` (V166, V172): one, or the market researcher's two briefs."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import guard_write
    for agent in guard_write.ALLOWED_PATHS:
        try:
            mine = guard_write.agent_steps(agent)
        except StopIteration:  # an agent with no step file of its own
            continue
        if step in mine:
            return mine
    return [step]


def cmd(run, action, args):
    if action != "begin" and os.path.isdir(run):
        with locked(run):
            return _cmd(run, action, args)
    return _cmd(run, action, args)


def _cmd(run, action, args):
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
        if why == "retry" and any(p["step"] == step and p.get("why") in REPAIRS for p in t["passes"]):
            print("%s already had its one repair (V95): report it at the checkpoint instead" % step)
            return 1
        asked = args[args.index("--user-requested") + 1].strip() if "--user-requested" in args[:-1] else None
        if "--user-requested" in args and not asked:
            print("timing: --user-requested needs the owner's words, quoted (V166)")
            return 2
        if asked:  # V166: one extra web research pass per agent, only when the owner asked for it at a checkpoint
            if why != "checkpoint":
                print("timing: --user-requested goes with --why checkpoint: the owner asks for more research at a checkpoint (V166)")
                return 2
            mine = steps_of(step)
            if any(p["step"] in mine and p.get("user_requested") for p in t["passes"]):
                print("%s already had its one user-requested research pass (V166): this pass writes from the files it has" % step)
                return 1
        for p in open_passes(t):
            if p["step"] == step:
                p["ended"] = at  # a pass never runs twice at once
        t["passes"].append(dict({"step": step, "why": why, "by": by, "started": at, "ended": None},
                                **({"user_requested": asked} if asked else {})))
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
    elif action == "sleep":
        if len(args) < 4 or args[2] != "--source" or secs(args[0], args[1]) <= 0:
            print("usage: cl-time <run> sleep <from ISO> <to ISO> --source <where it was measured>")
            return 2
        t.setdefault("sleeps", []).append({"from": args[0], "to": args[1], "source": " ".join(args[3:])})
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
        mins = budget(run, p)
        used = secs(p["started"], p.get("ended") or at) / 60
        left = mins - used
        print("%s: %.1f of %d min used, %.1f left.%s" % (step, used, mins, left,
              " Hand in now: write your JSON with what you have, gaps in 'gaps'." if used >= 0.8 * mins else ""))
        return 0
    elif action == "report":
        r = report(run, t)
        if "--json" in args:
            print(json.dumps(r, indent=1))
            return 0
        for k, v in r["steps"].items():
            print("%-20s %6.1f min  %d pass%s  %s" % (k, v["minutes"], v["passes"], "" if v["passes"] == 1 else "es", v["by"]))
            if v["passes"] > 1:
                for i, e in enumerate(v["each"], 1):
                    print("  pass %d %-11s %6.1f min" % (i, e["why"], e["minutes"]))
        print("%-20s %6.1f min" % ("coordinator", r["coordinator_seconds"] / 60))
        print("%-20s %6.1f min (not counted)" % ("waiting for you", r["wait_seconds"] / 60))
        print("%-20s %6.1f min" % ("sleep left out", r["sleep_seconds"] / 60))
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
        root = os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or call.get("cwd") or os.getcwd())
        act = active_run(root)
        if act:
            heartbeat(act[1])  # E5: agents' calls too, so a sleep inside an agent pass shows as a gap
        if ev == "SubagentStart" and act:
            subagent_start(act[1], call.get("agent_type") or "")
            return must_read(root, call.get("agent_type") or "", act[1])
        if ev == "SubagentStop" and act:
            return subagent_stop(act[1], call.get("agent_type") or "")
        if ev == "Stop" and act and not call.get("stop_hook_active") and wrap_up_due(act[1]):
            print(json.dumps({"decision": "block", "reason": "The recommendation is written: the wrap-up starts by itself "
                              "(rules.md, V145). Ask questions.json final_rating now and go on with the wrap-up."}))
            return 0
        if call.get("agent_type") or call.get("agent_id"):
            return 0  # an agent's own tool call: its pass is timed by start/end
        at = now()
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
            with locked(run):  # V172: this hook changes only the waits; keep passes an agent's hook closed meanwhile
                fresh = load(run) or t
                fresh["waits"], fresh["open_wait"] = t.get("waits", []), t.get("open_wait")
                save(run, fresh)
        else:
            tmp = pend_path + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(t, f)
            os.replace(tmp, pend_path)
    except Exception:  # noqa: BLE001 - a timing hook never stops the run
        pass
    return 0


MUST_READ = {"strategist": [], "copywriter": ["04-market.json"]}  # V147, V157: learnings.md, the playbook, and these run files


def must_read(root, kind, run=None):
    """V147, V157: the strategist's and copywriter's context gets the project's learnings.md, the playbook (the
    project's own, else the plugin's) and the run files in MUST_READ as must-read paths, whatever the brief says
    (SubagentStart additionalContext)."""
    agent = kind.split(":", 1)[-1]
    if agent not in MUST_READ:
        return 0
    plugin = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    book = os.path.join(root, "playbook.md")
    files = [os.path.join(root, "learnings.md"), book if os.path.exists(book) else os.path.join(plugin, "reference", "playbook.md")]
    files += [os.path.join(run, f) for f in MUST_READ[agent] if run]
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "SubagentStart", "additionalContext":
          "Must read with the Read tool before you start (rules.md, V147, V157): %s. Follow what they say worked, don't "
          "repeat a failed test, and cite the entries you used in decisions." % ", ".join(f for f in files if os.path.exists(f))}}))
    return 0


def wrap_up_due(run):
    """V145: the run's recommendation is done and its wrap-up is not (runs from 1.2.0-dev.11 on)."""
    try:
        st = json.load(open(os.path.join(run, "state.json"), encoding="utf-8"))
    except (OSError, ValueError):
        return False
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import check_step
    steps = st.get("steps") or {}
    return (check_step.version(st.get("plugin_version")) >= check_step.WIDE_FROM
            and st.get("status") not in ("stopped", "complete")
            and (steps.get("10-recommendation") or {}).get("status") == "done"
            and (steps.get("wrap-up") or {}).get("status") != "done")


def plugin_agent(kind):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # -I leaves the script's folder off the path
    import guard_write
    agent = kind.split(":", 1)[1] if kind.startswith(guard_write.PLUGIN + ":") else ""
    return agent if agent in guard_write.ALLOWED_PATHS else ""


def subagent_start(run, kind):
    """V172: count the agents of each kind that are running, so the last one to stop closes its steps' passes."""
    agent = plugin_agent(kind)
    if not agent:
        return
    with locked(run):
        t = load(run)
        if t:
            t.setdefault("running", {})[agent] = t.get("running", {}).get(agent, 0) + 1
            save(run, t)


def subagent_stop(run, kind):
    """S6, V172: an agent's end closes its steps' open passes when no other agent of its kind is still running (the
    market researcher runs as two briefs, V125: the second to stop closes both). A pass left open blocked a checkpoint
    rework's lookups for minutes in the Polarise run. The hook does not fire at a turn limit, so the coordinator's
    `cl-time end` stays as the fallback; ending an ended pass is a no-op."""
    agent = plugin_agent(kind)  # puts the scripts folder on the path first (-I)
    if not agent:
        return 0
    import guard_write
    with locked(run):
        t = load(run)
        if not t:
            return 0
        left = max(0, t.get("running", {}).get(agent, 1) - 1)
        t.setdefault("running", {})[agent] = left
        if not left:
            at = now()
            for p in open_passes(t):
                if p["step"] in guard_write.agent_steps(agent) and p.get("by", "agent") == "agent":
                    p["ended"] = at
                    p["seconds"] = round(secs(p["started"], at))
        save(run, t)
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
