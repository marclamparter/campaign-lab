"""The focused, lean run (docs/research/speed-and-quality.md, rules.md V93-V113): times stamped by code, the guard's
new rules, every check sorted hard or soft, the file allow-list.

Run: python3 -m pytest tests/test_focus.py
"""
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tokenize
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lab import PLUGIN, SCRIPTS  # noqa: E402

sys.path.insert(0, SCRIPTS)
import check_step  # noqa: E402
import timing  # noqa: E402

TIME = os.path.join(SCRIPTS, "timing.py")
GUARD = os.path.join(SCRIPTS, "guard_write.py")


def run(args, cwd, stdin=None, env=None):
    e = dict(os.environ, CLAUDE_PROJECT_DIR=cwd, **(env or {}))
    return subprocess.run([sys.executable, "-I"] + args, cwd=cwd, input=stdin, capture_output=True, text=True, env=e)


class Project(unittest.TestCase):
    def setUp(self):
        self.root = os.path.realpath(tempfile.mkdtemp())
        os.makedirs(os.path.join(self.root, "runs"))
        self.run_dir = os.path.join(self.root, "runs", "2026-12-05-acme-t")

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def hook(self, **ev):
        return run([TIME, "--hook"], self.root, json.dumps(ev))

    def time(self, *a):
        return run([TIME, self.run_dir] + list(a), self.root)

    def t(self):
        return json.load(open(os.path.join(self.run_dir, "timing.json")))


class Timing(Project):
    """V93: times come from the clock, never typed; waits for the user never count."""

    def test_setup_waits_and_passes(self):
        self.hook(hook_event_name="UserPromptSubmit", prompt="/campaign-lab:run company=acme")
        self.hook(hook_event_name="PreToolUse", tool_name="AskUserQuestion")
        self.hook(hook_event_name="PostToolUse", tool_name="AskUserQuestion")
        self.assertEqual(self.time("begin").returncode, 0)
        t = self.t()
        self.assertEqual(len(t["waits"]), 1)  # the Setup question, carried over from before the run folder existed
        self.assertFalse(os.path.exists(os.path.join(self.root, timing.PENDING)))
        self.time("start", "01-competitors")
        self.hook(hook_event_name="Stop")  # agents running: the coordinator idles, nobody is waiting on the user
        self.assertIsNone(self.t()["open_wait"])
        self.time("end", "01-competitors")
        self.hook(hook_event_name="Stop")  # nothing running: the user is being asked
        self.assertEqual(self.t()["open_wait"]["what"], "chat")
        self.hook(hook_event_name="UserPromptSubmit", prompt="Approve")
        self.assertEqual(len(self.t()["waits"]), 2)
        r = timing.report(self.run_dir)
        self.assertIn("01-competitors", r["steps"])
        self.assertEqual(r["machine_seconds"] + r["wait_seconds"], r["wall_seconds"])

    def test_agent_tool_calls_never_touch_the_clock(self):
        self.time("begin")
        self.hook(hook_event_name="Stop")
        before = self.t()
        self.hook(hook_event_name="PreToolUse", tool_name="Bash", agent_type="campaign-lab:strategist", agent_id="a1")
        self.assertEqual(self.t(), before)
        self.hook(hook_event_name="PreToolUse", tool_name="Bash")  # the coordinator woken by a notice: not a wait
        self.assertIsNone(self.t()["open_wait"])

    def test_left_says_hand_in_past_80_percent(self):
        self.time("begin")
        self.time("start", "07-copy", "--why", "narrow")
        t = self.t()
        t["passes"][-1]["started"] = "2020-01-01T00:00:00+00:00"
        json.dump(t, open(os.path.join(self.run_dir, "timing.json"), "w"))
        self.assertIn("Hand in now", self.time("left", "07-copy").stdout)

    def test_hook_never_fails(self):
        self.assertEqual(run([TIME, "--hook"], self.root, "not json").returncode, 0)


def guard(root, call, agent=None):
    return run([GUARD] + ([agent] if agent else []), root, json.dumps(dict(call, cwd=root)))


class Guard(Project):
    def test_nobody_writes_timing_by_hand(self):
        for call in ({"tool_name": "Write", "tool_input": {"file_path": "runs/r/timing.json"}},
                     {"tool_name": "Bash", "tool_input": {"command": "echo {} > runs/r/timing.json"}}):
            self.assertEqual(guard(self.root, call).returncode, 2)
            self.assertEqual(guard(self.root, dict(call, agent_type="campaign-lab:strategist")).returncode, 2)
        self.assertEqual(guard(self.root, {"tool_name": "Bash", "tool_input": {"command": "cl-time runs/r report"}}).returncode, 0)

    def test_coordinator_never_writes_an_agents_files(self):
        w = lambda p: guard(self.root, {"tool_name": "Write", "tool_input": {"file_path": p}}).returncode
        self.assertEqual(w("runs/r/raw/06a-challenge-balance-1.json"), 2)
        self.assertEqual(w("runs/r/06-strategy.json"), 2)
        self.assertEqual(w("runs/r/state.json"), 0)
        self.assertEqual(w("runs/r/10-recommendation.json"), 0)
        self.assertEqual(w("runs/r/raw/coord-x-only.json"), 0)

    def test_tool_lists_are_enforced(self):
        """V101: the verifier has no WebSearch; the media planner may edit (its list says so)."""
        self.assertEqual(guard(self.root, {"tool_name": "WebSearch", "tool_input": {"query": "x"}}, "verifier").returncode, 2)
        self.assertEqual(guard(self.root, {"tool_name": "Edit", "tool_input": {"file_path": "runs/r/08-media-plan.json"}},
                               "media-planner").returncode, 0)

    def test_no_web_in_a_narrow_pass(self):
        """V95: a narrow, retry or checkpoint pass writes; it doesn't search."""
        self.time("begin")
        json.dump({"effort": "full"}, open(os.path.join(self.run_dir, "state.json"), "w"))
        self.time("start", "04-market", "--why", "narrow")
        r = guard(self.root, {"tool_name": "WebSearch", "tool_input": {"query": "x"}}, "market-researcher")
        self.assertEqual(r.returncode, 2)
        self.assertIn("narrow", r.stderr)
        self.time("end", "04-market")
        self.time("start", "04-market")
        self.assertEqual(guard(self.root, {"tool_name": "WebSearch", "tool_input": {"query": "x"}}, "market-researcher").returncode, 0)

    def test_agents_may_ask_their_time_left(self):
        self.assertEqual(guard(self.root, {"tool_name": "Bash", "tool_input": {"command": "cl-time runs/r left 06-strategy"}},
                               "strategist").returncode, 0)
        self.assertEqual(guard(self.root, {"tool_name": "Bash", "tool_input": {"command": "cl-time runs/r end 06-strategy"}},
                               "strategist").returncode, 2)


def fix_messages(path):
    """Every FIX message in a script, with %s/%d/%r filled, as the checks would print it."""
    src = open(path, encoding="utf-8").read()
    out, cur = [], []
    for tok in tokenize.generate_tokens(io.StringIO(src).readline):
        if tok.type == tokenize.STRING:
            cur.append(eval(tok.string))  # noqa: S307 - our own source's literals
            continue
        if tok.type in (tokenize.NL, tokenize.NEWLINE, tokenize.COMMENT) and cur:
            continue
        if cur:
            out.append("".join(cur))
            cur = []
    full = [s for s in out if s.startswith("FIX: ") and len(s) > 25]
    assigns = [(m.start(), m.group(1), eval(m.group(2))) for m in re.finditer(r"(\w+), ?\w* = (\"FIX: [^\"]*\")|(\w+) = (\"FIX: [^\"]*\")", src)
               if m.group(2)] + [(m.start(), m.group(3), eval(m.group(4))) for m in re.finditer(r"(\w+), ?\w* = (\"FIX: [^\"]*\")|(\w+) = (\"FIX: [^\"]*\")", src)
                                 if m.group(4)]  # noqa: S307
    for m in re.finditer(r"\b(\w+) \+ (\"[^\"]*\")", src):
        pre = [a for a in assigns if a[1] == m.group(1) and a[0] < m.start()]
        if pre:
            full.append(max(pre)[2] + eval(m.group(2)))  # noqa: S307
    return [re.sub(r"%%", "%", re.sub(r"%[sr]", "'x'", re.sub(r"%d", "12", m))) for m in full]


class HardSoft(unittest.TestCase):
    """V104: every check has a level and a plain line; hard only for illegal, invented or nonsense."""

    def test_every_fix_message_is_in_the_table(self):
        msgs = fix_messages(os.path.join(SCRIPTS, "check_step.py"))
        self.assertGreater(len(msgs), 40)
        for m in msgs:
            with self.subTest(m=m[:80]):
                self.assertNotEqual(check_step.classify(m)["id"], "unknown")

    def test_table_shape(self):
        for c in check_step.check_table():
            self.assertIn(c["level"], ("hard", "soft"))
            self.assertTrue(c["plain"].strip(), c["id"])
            re.compile(c["match"])

    def test_purpose_sort(self):
        c = check_step.classify
        self.assertEqual(c("FIX: 07-copy.json claim 'x' is not word for word in P3")["level"], "hard")
        self.assertEqual(c("FIX: 07-copy.json ad.A.main names the competitor 'Ada': a comparison")["level"], "soft")
        self.assertEqual(c("FIX: 06-strategy.json plan reaches its target with 52%: adopt")["level"], "soft")
        self.assertEqual(c("FIX: 04-market.json headline is 151 characters; one")["level"], "soft")
        self.assertEqual(c("FIX: raw/08-sim-input.json has numbers without a source: x")["level"], "hard")

    def test_split_keeps_old_runs_strict(self):
        msgs = ["FIX: 04-market.json headline is 151 characters; one sentence"]
        self.assertEqual(check_step.split(msgs, {"plugin_version": "1.2.0-dev.3"}), (msgs, []))
        hard, soft = check_step.split(msgs, {"plugin_version": "1.2.0-dev.4"})
        self.assertEqual(hard, [])
        self.assertEqual(len(soft), 1)


class Files(Project):
    """V111: a run holds only files on the allowed list."""

    def test_allow_list(self):
        os.makedirs(os.path.join(self.run_dir, "raw"))
        for f in ("state.json", "timing.json", "04-market.json", "04-market.evidence.json", "raw/04-keywords.csv",
                  "raw/coord-x-only.json", "raw/06-strategy-balance.json"):
            open(os.path.join(self.run_dir, f), "w").write("{}")
        self.assertEqual(check_step.stray_files(self.run_dir), [])
        for f in ("04-market.md", "raw/scratch.txt", "notes.tmp"):
            open(os.path.join(self.run_dir, f), "w").write("x")
        self.assertEqual(len(check_step.stray_files(self.run_dir)), 3)


class Agreements(unittest.TestCase):
    """V94, V118: the budgets in effort-levels.md are timing.py's; the model table is the agent files'."""

    def test_budgets_match(self):
        text = open(os.path.join(PLUGIN, "reference", "effort-levels.md"), encoding="utf-8").read()
        names = {"competitor scout": "01-competitors", "content analyst": "02-content", "ads analyst": "03-ads",
                 "market researcher": "04-market", "brand auditor": "05-brand", "strategist": "06-strategy",
                 "challenger": "06a-challenge", "copywriter": "07-copy", "verifier": "07-verify", "media planner": "08-media-plan"}
        for name, step in names.items():
            row = re.search(r"^\| %s \| (\d+) /[^|]*\| (\d+|none)" % name, text, re.M)
            self.assertTrue(row, name)
            self.assertEqual(int(row.group(1)), timing.BUDGETS["full"][step], name)
            if row.group(2) != "none":
                self.assertEqual(int(row.group(2)), timing.BUDGETS["quick"][step], name)

    def test_models(self):
        want = {"strategist": "opus", "challenger": "opus", "verifier": "haiku"}
        for f in [x for x in os.listdir(os.path.join(PLUGIN, "agents")) if x.endswith(".md")]:
            head = open(os.path.join(PLUGIN, "agents", f), encoding="utf-8").read().split("\n---", 1)[0]
            model = re.search(r"^model: (\w+)", head, re.M).group(1)
            self.assertEqual(model, want.get(f[:-3], "sonnet"), f)
            self.assertNotIn("memory: project", head, f)  # V103
        self.assertIn("model: sonnet", open(os.path.join(PLUGIN, "skills", "run", "SKILL.md")).read().split("\n---", 1)[0])


if __name__ == "__main__":
    unittest.main()
