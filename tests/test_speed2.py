"""The next round's speed fixes (docs/handover.md, Cohere Full run): sleep left out of the clock (E5), one repair per
step (S1), SubagentStop stamps the end (S6), the step check before the write (S5), runs never edit the plugin (E6).

Run: python3 -m pytest tests/test_speed2.py
"""
import json
import os
import subprocess
import sys
import unittest
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lab import PLUGIN, SCRIPTS  # noqa: E402
from test_focus import GUARD, Project, run  # noqa: E402

sys.path.insert(0, SCRIPTS)
import timing  # noqa: E402

CHECK = os.path.join(SCRIPTS, "check_step.py")
T0 = datetime(2026, 12, 5, 9, 0).astimezone()


def iso(m):
    return (T0 + timedelta(minutes=m)).isoformat(timespec="seconds")


class Sleep(Project):
    """E5: a gap of more than 10 min between heartbeats is sleep, left out of machine time and of the pass."""

    def test_six_hour_gap_inside_an_agent_pass(self):
        os.makedirs(self.run_dir)
        json.dump({"schema": timing.SCHEMA, "started": iso(0), "ended": iso(400), "waits": [], "open_wait": None,
                   "passes": [{"step": "02-content", "why": "first", "by": "agent", "started": iso(10), "ended": iso(390)}]},
                  open(os.path.join(self.run_dir, "timing.json"), "w"))
        beats = list(range(0, 21)) + list(range(380, 401))  # every minute, then a 6-hour gap (20 -> 380)
        open(os.path.join(self.run_dir, timing.HEARTBEAT), "w").write("".join(iso(m) + "\n" for m in beats))
        r = timing.report(self.run_dir)
        self.assertEqual(r["sleep_seconds"], 360 * 60)
        self.assertEqual(r["machine_seconds"], 40 * 60)
        self.assertEqual(r["steps"]["02-content"]["minutes"], 20.0)
        self.assertEqual(r["agent_seconds"], 20 * 60)
        self.assertIn("sleep left out", self.time("report").stdout)

    def test_sleep_during_a_wait_is_not_left_out_twice(self):
        os.makedirs(self.run_dir)
        json.dump({"schema": timing.SCHEMA, "started": iso(0), "ended": iso(100), "passes": [], "open_wait": None,
                   "waits": [{"what": "question", "started": iso(10), "ended": iso(90), "seconds": 80 * 60}]},
                  open(os.path.join(self.run_dir, "timing.json"), "w"))
        open(os.path.join(self.run_dir, timing.HEARTBEAT), "w").write("".join(iso(m) + "\n" for m in (0, 10, 90, 100)))
        r = timing.report(self.run_dir)
        self.assertEqual((r["sleep_seconds"], r["machine_seconds"]), (0, 20 * 60))

    def test_hooks_write_heartbeats_and_parallel_writers_stay_intact(self):
        self.time("begin")
        self.hook(hook_event_name="PreToolUse", tool_name="Bash", agent_type="campaign-lab:strategist", agent_id="a1")
        hb = os.path.join(self.run_dir, timing.HEARTBEAT)
        self.assertEqual(len(open(hb).read().splitlines()), 1)  # an agent's call is a heartbeat too
        code = "import sys; sys.path.insert(0, %r); import timing\nfor _ in range(200): timing.heartbeat(%r)" % (SCRIPTS, self.run_dir)
        procs = [subprocess.Popen([sys.executable, "-c", code]) for _ in range(4)]
        for p in procs:
            p.wait()
        lines = open(hb).read().splitlines()
        self.assertEqual(len(lines), 801)
        for line in lines:
            datetime.fromisoformat(line)


class Repairs(Project):
    """S1, V95: one repair per step; checkpoint and narrow passes are not limited."""

    def test_second_repair_refused(self):
        self.time("begin")
        self.time("start", "06-strategy")
        self.assertEqual(self.time("start", "06-strategy", "--why", "retry").returncode, 0)
        r = self.time("start", "06-strategy", "--why", "retry")
        self.assertNotEqual(r.returncode, 0)
        self.assertEqual(r.stdout.strip(), "06-strategy already had its one repair (V95): report it at the checkpoint instead")
        for why in ("checkpoint", "narrow", "checkpoint"):
            self.assertEqual(self.time("start", "06-strategy", "--why", why).returncode, 0)
        self.time("start", "08-media-plan", "--why", "rework")
        self.assertNotEqual(self.time("start", "08-media-plan", "--why", "retry").returncode, 0)


class SubagentStop(Project):
    """S6: the hook ends the agent's open pass; `cl-time end` after it is a no-op."""

    def test_stop_ends_the_agents_pass(self):
        self.time("begin")
        self.time("start", "06-strategy")
        self.time("start", "04-market", "--why", "narrow")
        r = self.hook(hook_event_name="SubagentStop", agent_id="x", agent_type="campaign-lab:strategist")
        self.assertEqual(r.returncode, 0)
        ps = {p["step"]: p for p in self.t()["passes"]}
        self.assertTrue(ps["06-strategy"]["ended"])
        self.assertIsNone(ps["04-market"]["ended"])
        self.assertEqual(self.time("end", "06-strategy").returncode, 0)  # the coordinator's fallback: no error
        self.assertEqual(self.hook(hook_event_name="SubagentStop", agent_type="other:thing").returncode, 0)
        self.assertEqual(run([timing.__file__, "--hook"], self.root, "{bad").returncode, 0)
        hooks = json.load(open(os.path.join(PLUGIN, "hooks", "hooks.json")))["hooks"]
        self.assertIn("timing.py", json.dumps(hooks["SubagentStop"]))


BASE = {"schema": "campaign-lab/step@1", "step": "01-competitors", "agent": "competitor-scout", "company": "acme",
        "product": "x", "status": "complete", "headline": "Three rivals.", "summary": ["a"], "data": {}}


class Prewrite(Project):
    """S5: hard problems are denied before the write; soft flags pass; older runs are not checked before."""

    def setUp(self):
        super().setUp()
        os.makedirs(self.run_dir)
        self.state("1.2.0-dev.7")
        self.path = os.path.join(self.run_dir, "01-competitors.json")

    def state(self, v):
        json.dump({"plugin_version": v}, open(os.path.join(self.run_dir, "state.json"), "w"))

    def pre(self, tool, **args):
        call = {"hook_event_name": "PreToolUse", "tool_name": tool, "tool_input": dict(args, file_path=self.path)}
        return run([CHECK, "--hook"], self.root, json.dumps(call))

    def test_write_and_edit(self):
        self.assertEqual(self.pre("Write", content=json.dumps(BASE)).returncode, 0)
        self.assertEqual(self.pre("Write", content=json.dumps(dict(BASE, headline="x" * 200))).returncode, 0)  # soft
        r = self.pre("Write", content=json.dumps(dict(BASE, step="02-content")))
        self.assertEqual(r.returncode, 2)
        self.assertIn("says step", r.stderr)
        self.assertEqual(self.pre("Write", content="{not json").returncode, 2)
        self.assertEqual(self.pre("Write", content=json.dumps(dict(BASE, data={"x": "y" * 17000}))).returncode, 2)  # V96
        json.dump(BASE, open(self.path, "w"))
        self.assertEqual(self.pre("Edit", old_string='"complete"', new_string='"bogus"').returncode, 2)
        self.assertEqual(self.pre("Edit", old_string='"Three rivals."', new_string='"Four rivals."').returncode, 0)
        self.state("1.2.0-dev.6")
        self.assertEqual(self.pre("Write", content="{not json").returncode, 0)  # before PREWRITE_FROM
        hooks = json.load(open(os.path.join(PLUGIN, "hooks", "hooks.json")))["hooks"]
        self.assertIn("check_step.py", json.dumps(hooks["PreToolUse"]))
        self.assertIn("check_step.py", json.dumps(hooks["PostToolUse"]))  # still parsed after every pass


def guard(root, call):
    return run([GUARD], root, json.dumps(dict(call, cwd=root)), env={"CLAUDE_PLUGIN_ROOT": PLUGIN})


class PluginFiles(Project):
    """E6: with a run's clock open, no write under the plugin or the plugin cache; developer sessions are free."""

    def test_blocked_only_while_a_run_is_open(self):
        target = os.path.join(SCRIPTS, "sim_files.py")
        cache = os.path.expanduser("~/.claude/plugins/cache/x/scripts/a.py")
        calls = [{"tool_name": "Edit", "tool_input": {"file_path": target}},
                 {"tool_name": "Write", "tool_input": {"file_path": cache}},
                 {"tool_name": "Bash", "tool_input": {"command": "sed -i '' 's/a/b/' %s" % target}},
                 {"tool_name": "Bash", "tool_input": {"command": "echo x > %s" % target}},
                 {"tool_name": "Bash", "tool_input": {"command": "cp /tmp/a ~/.claude/plugins/cache/x/a.py"}}]
        for c in calls:
            self.assertEqual(guard(self.root, c).returncode, 0, c)  # no run open
        self.time("begin")
        for c in calls:
            r = guard(self.root, c)
            self.assertEqual(r.returncode, 2, c)
            self.assertIn("A run never edits plugin files", r.stderr)
        self.assertEqual(guard(self.root, {"tool_name": "Bash", "tool_input": {"command": "cp %s runs/x.py" % target}}).returncode, 0)
        self.assertEqual(guard(self.root, {"tool_name": "Write", "tool_input": {"file_path": "runs/r/state.json"}}).returncode, 0)


if __name__ == "__main__":
    unittest.main()
