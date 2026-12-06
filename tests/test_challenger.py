"""V45-V49: the challenger between the strategist and checkpoint 2 (rules.md, "Challenger (1.1)"). The shipped Perplexity
example ran the challenger; tests/fixtures/challenge/ (built from the mock-up) is the shape check's good input."""
import copy
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

from _lab import FIXTURES, PLUGIN, SCRIPTS  # noqa: E402,F401
import check_step  # noqa: E402
import guard_write  # noqa: E402
import lab_map  # noqa: E402

SKILL = os.path.join(PLUGIN, "skills", "run", "SKILL.md")
FIX = os.path.join(FIXTURES, "challenge")


def read(*p):
    with open(os.path.join(*p), encoding="utf-8") as f:
        return f.read()


def frontmatter():
    return read(PLUGIN, "agents", "challenger.md").split("\n---", 1)[0]


class Built:
    """A project with the shipped examples (the Perplexity one ran the challenger), built once."""
    data = None

    @classmethod
    def get(cls):
        if cls.data is None:
            cls.tmp = tempfile.mkdtemp(prefix="cl-challenge-")
            proj = os.path.join(cls.tmp, "proj")
            env = dict(os.environ, CLAUDE_PROJECT_DIR=proj, CL_SKIP_LAYOUT_CHECKS="1")
            os.makedirs(proj)
            subprocess.run([sys.executable, os.path.join(SCRIPTS, "setup_project.py")], env=env, check=True, capture_output=True)
            r = subprocess.run([sys.executable, os.path.join(PLUGIN, "dashboard", "v7-publish", "make.py")], cwd=proj, env=env,
                               capture_output=True, text=True)
            assert r.returncode == 0, r.stdout + r.stderr
            d = os.path.join(proj, "dashboard", "data")
            cls.data = {f[:-5]: json.loads(read(d, f)) for f in os.listdir(d)}
            cls.n = next(x["n"] for x in lab_map.read_runs(proj) if x["folder"].endswith("perplexity-search-api"))
        return cls.data


class Challenger(unittest.TestCase):
    @classmethod
    def tearDownClass(cls):
        if getattr(Built, "tmp", None):
            shutil.rmtree(Built.tmp, True)

    def test_V45_reads_only_this_run_and_proposes_bolder_options(self):
        fm = frontmatter()
        tools = re.search(r"^tools: (.*)$", fm, re.M).group(1)
        self.assertFalse({"WebSearch", "WebFetch"} & {t.strip() for t in tools.split(",")})  # no web: this run's files only
        body = read(PLUGIN, "agents", "challenger.md")
        self.assertIn("this run's files only", body)
        self.assertIn("1 or 2 bolder options", body)
        root = os.path.realpath(tempfile.gettempdir())
        self.assertTrue(guard_write.path_ok("challenger", "runs/r/06a-challenge.json", root))
        self.assertFalse(guard_write.path_ok("challenger", "runs/r/06-strategy.json", root))  # never edits the plan
        good = json.loads(read(FIX, "06a-challenge.json"))["data"]
        self.assertEqual(check_step.challenge_problems(good), [])
        for broken in (lambda d: d["options"].append(dict(d["options"][0], id="bolder-3")),  # three options
                       lambda d: d["options"][0].pop("cost_per_result"),  # no cost
                       lambda d: d["options"][0].update(changes=["budget"]),  # changes none of channels, offer, hook
                       lambda d: d["contradictions"][0].pop("based_on")):  # no finding ID
            d = copy.deepcopy(good)
            broken(d)
            self.assertTrue(check_step.challenge_problems(d), d)
        self.assertIn("| 6a | `challenger` |", read(SKILL))

    def test_V46_opus_ten_turns_timed(self):
        fm = frontmatter()
        self.assertIn("model: opus", fm)
        self.assertIn("maxTurns: 15", fm)  # V124
        self.assertIn("| challenger | 3 / – / – / 15 | none (V119) |", read(PLUGIN, "reference", "effort-levels.md"))  # V94, V119
        st = {"plugin_version": "1.1.0-dev.5", "steps": {"06a-challenge": {"status": "done"}}}
        self.assertTrue(check_step.passes_problems(st))  # timed like every agent (V41)
        self.assertIn('"06a-challenge": {}', read(SKILL))

    def test_V47_checkpoint_2_shows_plan_and_options(self):
        q = json.loads(read(PLUGIN, "reference", "questions.json"))["challenge"]
        self.assertEqual(len(q["options"]), 4)  # at most three choices plus Change an earlier answer (V83, V117)
        self.assertEqual(q["options"][-1]["label"], "Change an earlier answer")
        skill = read(SKILL)
        self.assertIn("**at most three options** (V83)", skill)  # the run asks three of the four at most
        self.assertIn("**Plan and challenge side by side (V47, V108).**", skill)
        self.assertIn("`bolder-1`, `bolder-2`", skill)
        self.assertIn('"after": "06a-challenge"', skill)

    def test_V48_follows_says_so_and_adds_no_options(self):
        ok = {"verdict": "follows", "follows_line": "Every channel is the research's cheapest where the audience is.",
              "contradictions": [], "options": []}
        self.assertEqual(check_step.challenge_problems(ok), [])
        self.assertTrue(check_step.challenge_problems(dict(ok, options=[{"id": "bolder-1"}])))
        self.assertTrue(check_step.challenge_problems(dict(ok, follows_line="")))
        self.assertIn("never invent a challenge", read(PLUGIN, "agents", "challenger.md").lower())

    def test_V49_in_architecture_and_rail_with_skills(self):
        lab = lab_map.load(PLUGIN)
        agent = [a for a in lab["agents"] if a["name"] == "challenger"][0]
        self.assertEqual(agent["model"], "Opus")
        self.assertIn("campaign-simulation", agent.get("skills") or [])  # V103: preloads trimmed
        rail = [r["key"] for r in lab["rail"]]
        self.assertEqual(rail[rail.index("strategist") + 1], "challenger")
        self.assertIn("challenger", lab["arch_svg"])
        d = Built.get()
        rows = {r["key"]: r for r in d["rail"] if r["cl_run"] == Built.n}
        self.assertEqual(rows["challenger"]["decided_by"], "Checkpoint 2")
        self.assertEqual(rows["strategist"]["decided_by"], "Checkpoint 2")
        self.assertEqual(rows["challenger"]["found"], "2 choices the research doesn't back")
        self.assertEqual(rows["challenger"]["suggest"], "Bolder 1: Free allowance first")
        old = [r["key"] for r in d["rail"] if r["cl_run"] == "example"]  # a run made before the challenger
        self.assertNotIn("challenger", old)
        self.assertIn("strategist", old)


if __name__ == "__main__":
    unittest.main()
