"""The leaner flow (V84-V92, docs/research/run-review.md), on a fresh project's copies of the shipped examples.

- cl-simfiles writes 08-simulation and 09-monitor by code, they pass cl-check-step, the chosen option's chance is the
  example's own, and the page builds from them (V88);
- the copy code check: quoted and tagged facts pass, paraphrase, untagged numbers, risk words, competitor names and
  a verifier fix not applied fail (V85, V87); the page shows no tags;
- the strategy's reasoning cites IDs that exist, the challenger checks it, gating is the strategist's (V84, V86);
- the media planner's source checks, research's plan implications and SEO (V89-V91);
- timing: every step and the coordinator's work, and the timing report (V92).
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

from _lab import PLUGIN
import check_step  # noqa: E402
import sim_files  # noqa: E402

VERSION = json.load(open(os.path.join(PLUGIN, ".claude-plugin", "plugin.json")))["version"]
CHOSEN = {"example-claude-design": "strategy-organic", "example-kuka-linear-units": "C",
          "example-perplexity-search-api": "tldr-weighted"}
_ROOT = {}


def root(kind="checks"):
    """One fresh project per kind: "sim" (built into a page) and "checks" (step files edited by the tests)."""
    if kind not in _ROOT:
        r = os.path.realpath(tempfile.mkdtemp(prefix="cl-lean-%s-" % kind))
        import atexit
        atexit.register(shutil.rmtree, r, True)
        subprocess.run([sys.executable, os.path.join(PLUGIN, "scripts", "setup_project.py"), r], check=True,
                       capture_output=True, env=dict(os.environ, CLAUDE_PROJECT_DIR=r))
        _ROOT[kind] = r
    return _ROOT[kind]


def load(*p):
    return json.load(open(os.path.join(*p), encoding="utf-8"))


def save(obj, *p):
    json.dump(obj, open(os.path.join(*p), "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def new_run(src, name, kind="checks"):
    """A copy of an example as a new run: of this version for the checks; keeping the example's own step files and
    version for the simulation files (their other steps were written before 1.2)."""
    run = os.path.join(root(kind), "runs", name)
    if not os.path.exists(run):
        shutil.copytree(os.path.join(root(kind), "runs", src), run)
        st = load(run, "state.json")
        st.pop("example", None)
        st.update(run="runs/" + name, name=name)
        if kind == "checks":
            st["plugin_version"] = VERSION
        save(st, run, "state.json")
    return run


class SimFiles(unittest.TestCase):
    def test_V88_simulation_and_monitor_by_code(self):
        for ex, chosen in CHOSEN.items():
            with self.subTest(run=ex):
                stored = load(PLUGIN, "example", "runs", ex, "08-simulation.json")["data"]
                was = next(o for o in stored["options"] if o.get("chosen"))
                run = new_run(ex, "2026-12-04-lean-" + ex.split("-")[1], "sim")
                sim_doc, mon_doc = sim_files.run_files(run, chosen)
                for step in ("08-simulation", "09-monitor"):
                    problems, _ = check_step.check(run, step, need_report=True)
                    self.assertEqual(problems, [], step)
                now = next(o for o in sim_doc["data"]["options"] if o["chosen"])
                self.assertEqual(now["prob_under_ceiling"], was["prob_under_ceiling"], "the same model, the same chance")
                self.assertIsNotNone(now["target_at_70"])
                self.assertEqual(len(sim_doc["data"]["options"]), len(load(run, "raw", "08-sim-input.json")["options"]))
                self.assertTrue(mon_doc["data"]["daily_files"])
                self.assertTrue(all(a.get("action") for o in mon_doc["data"]["options"] for a in o["actions"]))
                d = load(run, "raw", sim_files.daily_name(chosen))["option"]
                if d.get("parts"):  # L6: a mix's day-by-day file carries each part's events
                    self.assertEqual(len(d["part_events"]), len(d["parts"]))
        r = subprocess.run([sys.executable, os.path.join(PLUGIN, "dashboard", "v7-publish", "make.py")], cwd=root("sim"),
                           env=dict(os.environ, CLAUDE_PROJECT_DIR=root("sim"), CL_SKIP_LAYOUT_CHECKS="1"),
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout[-2000:] + r.stderr[-2000:])

    def test_V88_cli(self):
        run = new_run("example-kuka-linear-units", "2026-12-04-lean-cli")
        r = subprocess.run([os.path.join(PLUGIN, "bin", "cl-simfiles"), run, "--chosen", "C", "--runs", "1000"],
                           capture_output=True, text=True, env=dict(os.environ, CLAUDE_PROJECT_DIR=root()))
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("08-simulation:", r.stdout)
        r = subprocess.run([os.path.join(PLUGIN, "bin", "cl-simfiles"), run, "--chosen", "nope"], capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)


class CopyCodeCheck(unittest.TestCase):
    """V85, V87 on a copy of the Claude Design run (brand file companies/anthropic, P3 is a quoted proof point)."""
    P3 = "Describe a visual and Claude builds a first version, on brand."

    def setUp(self):
        self.run = new_run("example-claude-design", "2026-12-04-lean-copy")
        # in-line tags are the format of runs before 1.2.6; from 1.2.6 proof goes in a note (test_polarise_fixes.py, V168)
        self.st = dict(load(self.run, "state.json"), plugin_version="1.2.5")

    def check(self, fields, claims, fixes=None):
        d = {"copy": {"pieces": [{"id": "A", "name": "Variant A", "fields": [{"label": "Body", "main": t, "second": None}
                                                                             for t in fields]}]},
             "claims": claims, "offer": {"title": "Your design system, in decks", "outline": []}}
        path = os.path.join(self.run, "07-verify.json")
        if fixes is not None:
            save({"data": {"verdict": "rework", "fixes": fixes}}, path)
        elif os.path.exists(path):
            os.remove(path)
        return check_step.copy_code_check(self.run, self.st, d)

    def test_V85_quoted_and_tagged_passes(self):
        t = "Start from your system. %s {P3}" % self.P3
        self.assertEqual(self.check([t], [{"text": self.P3, "where": "A.body", "source": "P3"}]), [])

    def test_V85_research_quote_passes(self):
        q = "The median SaaS CPC for non-brand search campaigns is $8.50–$14.00 in 2026."
        self.assertEqual(self.check(["Search costs. %s {04-F1}" % q], [{"text": q, "where": "A.body", "source": "04-F1"}]), [])

    def test_V85_what_the_code_check_catches(self):
        cases = {
            "paraphrase": (["Claude makes on-brand first drafts {P3}"], [{"text": "Claude makes on-brand first drafts", "source": "P3"}]),
            "no such proof point": (["x {P99}"], [{"text": "x", "source": "P99"}]),
            "words before the tag not in its source": (["%s zzqx {P3}" % self.P3], []),  # V127: claims built from the tags
            "untagged number": (["Ship 3x faster decks"], []),
            "risk word": (["The best way to make decks"], []),
            "free": (["Try it free"], []),
            "competitor name": (["Better than Canva for decks"], []),
        }
        for name, (fields, claims) in cases.items():
            with self.subTest(case=name):
                self.assertTrue(self.check(fields, claims), name)

    def test_V87_a_verifier_fix_is_applied_word_for_word(self):
        fix = [{"where": "A.body", "find": "Made for teams", "replace": "Made for design teams"}]
        self.assertTrue(self.check(["Made for teams"], [], fixes=fix))
        self.assertTrue(self.check(["Made for product teams"], [], fixes=fix))  # rewritten, not applied
        self.assertEqual(self.check(["Made for design teams"], [], fixes=fix), [])

    def test_V85_no_tag_on_the_page(self):
        import build_dashboard
        self.assertEqual(build_dashboard.COPY_TAG.sub("", "Fast {P3} and {04-F12} cheap"), "Fast and cheap")
        self.assertEqual(build_dashboard.COPY_TAG.sub("", "a {brace} stays"), "a {brace} stays")


class Strategy(unittest.TestCase):
    def setUp(self):
        self.run = new_run("example-claude-design", "2026-12-04-lean-strategy")
        self.st = load(self.run, "state.json")
        self.d = load(self.run, "06-strategy.json")

    def test_V84_V86_reasoning_cites_ids_that_exist(self):
        d = dict(self.d["data"], _decisions=self.d.get("decisions") or [])
        d["hook_why"] = {"text": "...", "based_on": ["P3"]}
        d["offer_gating"] = {"gated": False, "why": "...", "other": "..."}
        d["message_why"] = {"text": "...", "based_on": ["04-F1"]}
        d["channel_why"] = {"text": "...", "based_on": ["04-F1", "P3"]}
        self.assertEqual(check_step.cites_problems(self.run, self.st, d), [])
        d["channel_why"] = {"text": "...", "based_on": ["04-F999"]}
        self.assertTrue(check_step.cites_problems(self.run, self.st, d))
        d.pop("hook_why")
        self.assertTrue(any("hook_why" in x for x in check_step.cites_problems(self.run, self.st, d)))
        d.pop("offer_gating")
        self.assertTrue(any("offer_gating" in x for x in check_step.cites_problems(self.run, self.st, d)))

    def test_V84_V89_V91_required_parts(self):
        lean = lambda step, data, st=None: check_step.lean_problems(self.run, step, {"data": data}, st or self.st)
        self.assertTrue(lean("06a-challenge", {"verdict": "follows"}, dict(self.st, plugin_version="1.2.0-dev.6")))  # V126: no reasoning list from dev.7
        self.assertEqual(lean("06a-challenge", {"reasoning": [{"field": "channel_why", "result": "supported"}]}), [])
        self.assertTrue(lean("08-media-plan", {"input_checks": [{"assumption": "cpc", "result": "pass"}]}))
        three = [{"assumption": a, "result": "pass"} for a in ("cpc", "ctr", "lead_to_mql")]
        self.assertEqual(lean("08-media-plan", {"input_checks": three}), [])
        self.assertTrue(lean("03-ads", {}))
        self.assertEqual(lean("03-ads", {"plan_implications": [{"text": "...", "based_on": ["03-F1"]}]}), [])
        organic = dict(self.st, mode="organic")
        self.assertTrue(lean("04-market", {}, organic))
        self.assertEqual(lean("04-market", {"seo": {"keywords": [{"keyword": "x"}]}}, organic), [])
        self.assertEqual(lean("04-market", {}, dict(self.st, mode="paid")), [])


class Timing(unittest.TestCase):
    def test_V92_the_coordinator_is_timed(self):
        p = {"started": "2026-12-04T10:00:00+01:00", "ended": "2026-12-04T10:02:00+01:00", "seconds": 120, "why": "first"}
        st = {"plugin_version": VERSION, "steps": {"checkpoint-2": {"status": "done"}, "07-copy": {"status": "done", "passes": [p]}},
              "elapsed": {"machine_seconds": 120}}
        out = check_step.passes_problems(st)
        self.assertTrue(any("checkpoint-2" in x for x in out))
        self.assertTrue(any("coordinator_seconds" in x for x in out))
        st["steps"]["checkpoint-2"]["passes"] = [dict(p, by="coordinator", seconds=30)]
        st["elapsed"]["coordinator_seconds"] = 30
        self.assertEqual(check_step.passes_problems(st), [])
        old = {"plugin_version": "1.1.8", "steps": {"checkpoint-2": {"status": "done"}}}
        self.assertEqual(check_step.passes_problems(old), [])  # runs before 1.2 keep their shape
        d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, d, True)
        save(st, d, "state.json")
        r = subprocess.run([sys.executable, os.path.join(PLUGIN, "scripts", "check_step.py"), d, "timing"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertRegex(r.stdout, r"07-copy\s+2\.0 min\s+agent")
        self.assertRegex(r.stdout, r"checkpoint-2\s+0\.5 min\s+coordinator")
        self.assertRegex(r.stdout, r"total\s+2\.5 min")


class Flow(unittest.TestCase):
    def test_V86_V88_V90_the_run_shape(self):
        import lab_map
        agents = {a["name"] for a in lab_map.read_agents(PLUGIN)}
        self.assertEqual(len(agents), 10)
        self.assertFalse({"seo", "simulator", "monitor"} & agents)
        skill = open(os.path.join(PLUGIN, "skills", "run", "SKILL.md"), encoding="utf-8").read()
        self.assertEqual([n for n in ("1", "2", "3", "4") if "### Checkpoint %s:" % n in skill], ["1", "2", "3"])
        self.assertIn("start `copywriter` and `media-planner` **in one message**", skill)
        self.assertIn("cl-simfiles <run> --chosen <option id>", skill)
        q = json.load(open(os.path.join(PLUGIN, "reference", "questions.json"), encoding="utf-8"))
        self.assertTrue(q["offer_gating"]["title"].startswith("Checkpoint 2"))


if __name__ == "__main__":
    unittest.main()
