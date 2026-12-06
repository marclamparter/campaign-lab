"""The coordinator's work moved into code (S2, S3, S6, E4, E7): cl-state, cl-checkpoint, cl-plan and cl-simulate
--rebalance, on copies of the shipped examples with a timing.json written here."""
import json
import os
import shutil
import subprocess
import sys
import unittest

from _lab import PLUGIN, PROJECT, env
from _lab import clean as tearDownModule  # noqa: E402,F401 (its test runs leave the shared project)
import simulate as sim  # noqa: E402
import sim_files  # noqa: E402
import checkpoint_summary  # noqa: E402

BIN = os.path.join(PLUGIN, "bin")
RUNS = 1000
VERSION = json.load(open(os.path.join(PLUGIN, ".claude-plugin", "plugin.json")))["version"]


def sh(*args):
    e = env()
    e.pop("CLAUDE_PLUGIN_ROOT", None)  # the version comes from the script's own plugin
    r = subprocess.run([os.path.join(BIN, args[0])] + list(args[1:]), cwd=PROJECT, env=e, capture_output=True, text=True)
    if r.returncode:
        raise AssertionError(r.stderr + r.stdout)
    return r.stdout


def copy_run(ex, name):
    run = os.path.join(PROJECT, "runs", name)
    if os.path.exists(run):
        shutil.rmtree(run)
    shutil.copytree(os.path.join(PROJECT, "runs", ex), run)
    for f in os.listdir(run):  # a run from 1.2.0-dev.4 on has no .md reports; stale ones would cite sources a rewrite drops
        if f.endswith(".md"):
            os.remove(os.path.join(run, f))
    st = json.load(open(os.path.join(run, "state.json"), encoding="utf-8"))
    st.pop("example", None)
    st.update(run="runs/" + name, name=name, plugin_version="1.2.0-dev.4")
    json.dump(st, open(os.path.join(run, "state.json"), "w"), indent=1)
    return run


def state(run):
    return json.load(open(os.path.join(run, "state.json"), encoding="utf-8"))


TIMING = {"schema": "campaign-lab/timing@1", "started": "2026-12-05T10:00:00+01:00", "ended": None,
          "passes": [{"step": "04-market", "why": "first", "by": "agent", "started": "2026-12-05T10:10:00+01:00",
                      "ended": "2026-12-05T10:20:00+01:00", "seconds": 600},
                     {"step": "04-market", "why": "retry", "by": "agent", "started": "2026-12-05T10:21:00+01:00",
                      "ended": "2026-12-05T10:24:00+01:00", "seconds": 180}],
          "waits": [{"what": "question", "started": "2026-12-05T10:01:00+01:00", "ended": "2026-12-05T10:02:00+01:00", "seconds": 60},
                    {"what": "question", "started": "2026-12-05T10:30:00+01:00", "ended": "2026-12-05T10:35:00+01:00", "seconds": 300},
                    {"what": "chat", "started": "2026-12-05T10:40:00+01:00", "ended": "2026-12-05T10:41:00+01:00", "seconds": 60},
                    {"what": "question", "started": "2026-12-05T11:00:00+01:00", "ended": "2026-12-05T11:20:00+01:00", "seconds": 1200},
                    {"what": "question", "started": "2026-12-05T12:00:00+01:00", "ended": "2026-12-05T12:05:00+01:00", "seconds": 300}]}


class State(unittest.TestCase):
    """S6, E4: cl-state writes steps, checkpoint stamps and plugin_version by code, never typed."""

    def setUp(self):
        self.run_dir = copy_run("example-perplexity-search-api", "2026-12-06-speed2-state")
        json.dump(TIMING, open(os.path.join(self.run_dir, "timing.json"), "w"))
        st = state(self.run_dir)
        st["checkpoints"] = {}
        st.pop("budget_choice", None)
        json.dump(st, open(os.path.join(self.run_dir, "state.json"), "w"))
        self.rel = os.path.relpath(self.run_dir, PROJECT)

    def test_step_takes_attempts_output_and_the_plugin_version(self):
        sh("cl-state", self.rel, "step", "04-market", "--note", "thin proxies")
        st = state(self.run_dir)
        self.assertEqual(st["plugin_version"], VERSION)
        s = st["steps"]["04-market"]
        self.assertEqual((s["status"], s["attempts"], s["note"]), ("done", 2, "thin proxies"))
        self.assertEqual(s["output"], json.load(open(os.path.join(self.run_dir, "04-market.json")))["status"])
        st["plugin_version"] = "1.2.0-dev.6"  # V149: a resume on a newer plugin keeps the run's own version
        json.dump(st, open(os.path.join(self.run_dir, "state.json"), "w"))
        sh("cl-state", self.rel, "step", "05-brand")
        st = state(self.run_dir)
        self.assertEqual((st["plugin_version"], st["resumed_on"]), ("1.2.0-dev.6", VERSION))
        sh("cl-state", self.rel, "step", "07-verify")
        self.assertEqual(state(self.run_dir)["steps"]["07-verify"]["verdict"],
                         json.load(open(os.path.join(self.run_dir, "07-verify.json")))["data"].get("verdict"))

    def test_checkpoint_stamps_are_the_waits_after_setup(self):
        q = [w for w in TIMING["waits"] if w["what"] == "question"][1:]  # the first is a Setup screen
        sh("cl-state", self.rel, "checkpoint", "1", "shown", "--json", '{"summary": ["a"], "shown": "1999-01-01"}')
        sh("cl-state", self.rel, "checkpoint", "1", "answered", "--json", '{"option": "approve", "at": "1999-01-01"}')
        sh("cl-state", self.rel, "checkpoint", "2", "answered", "--json", '{"option": "approve"}')
        sh("cl-state", self.rel, "checkpoint", "3", "answered", "--budget", "tldr-weighted", "--json", '{"option": "approve"}')
        st = state(self.run_dir)
        got = [(c["showings"][-1]["shown"], c["showings"][-1]["answer"]["at"]) for _, c in sorted(st["checkpoints"].items())]
        self.assertEqual(got, [(w["started"], w["ended"]) for w in q])
        self.assertEqual(st["checkpoints"]["1"]["showings"][0]["summary"], ["a"])
        self.assertEqual(st["budget_choice"]["at"], q[2]["ended"])
        self.assertEqual(st["budget_choice"]["option"], "tldr-weighted")
        self.assertEqual((st["status"], st["waiting_at"]), ("running", None))

    def test_setup_writes_the_inputs_file_once(self):
        co = os.path.join(PROJECT, "companies", "speed2-co")
        shutil.rmtree(co, True)
        os.makedirs(co)
        shutil.copy(os.path.join(PLUGIN, "templates", "company", "inputs.md"), co)
        st = state(self.run_dir)
        st.update(company="speed2-co", product="north")
        st["setup"] = {"goal": "growth", "budget": {"total": 10000, "max_cost": {"per": "mql", "value": "research"}},
                       "region": {"choice": "other", "value": "US"}, "at": "2026-12-05T10:00:00+01:00"}
        st["setup_answers"] = [{"topic": "lead", "question": "What counts as a lead, and as an MQL?",
                                "answer": "A demo request from a company of 1,000+ people"},
                               {"topic": "budget", "question": "Currency?", "answer": "$ (recommended)"}]
        q = json.load(open(os.path.join(PLUGIN, "reference", "questions.json"), encoding="utf-8"))  # V152: every topic answered
        st["setup_answers"] += [{"topic": x["topic"], "answer": {"currency": "$ (recommended)", "product": "north"}.get(x["topic"], "x")}
                                for sc in q["setup"] for x in sc
                                if x["topic"] not in ("lead", "budget")]
        json.dump(st, open(os.path.join(self.run_dir, "state.json"), "w"))
        sh("cl-state", self.rel, "setup")
        text = open(os.path.join(co, "inputs.md"), encoding="utf-8").read()
        for want in ("| A demo request from a company of 1,000+ people | given by the user at Setup, 2026-12-05 |",
                     "| research decides (Setup, 2026-12-05) | given by the user at Setup, 2026-12-05 |",
                     "| $10,000 per test campaign |", "| Markets: US |", "| north | north | MISSING |"):
            self.assertIn(want, text)
        self.assertNotIn("Campaign Lab template (example definition", text)  # V112: checkpoint 1 is not blocked
        self.assertEqual(text.count("coordinator (cl-state setup)"), 5)
        self.assertIn("nothing to change", sh("cl-state", self.rel, "setup"))
        self.assertEqual(open(os.path.join(co, "inputs.md"), encoding="utf-8").read(), text)


class Rebalance(unittest.TestCase):
    """S2: a checkpoint-3 budget move by code: a fixed probe, the rest to the cheapest channel up to its cap."""

    def test_fixed_probe_and_the_rest_by_cost_per_result(self):
        run = copy_run("example-perplexity-search-api", "2026-12-06-speed2-rebalance")
        inp = os.path.join(run, "raw", "08-sim-input.json")
        out = os.path.join(run, "raw", "08-sim-output.json")
        rel = os.path.relpath(inp, PROJECT)
        printed = sh("cl-simulate", rel, "--out", os.path.relpath(out, PROJECT), "--runs", str(RUNS), "--rebalance",
                     json.dumps({"option": "tldr-weighted", "fixed": {"ethicalads": 1000}, "caps": {"tldr-ai": 17000},
                                 "stop_rules": {"ethicalads": [{"id": "probe", "metric": "mql", "op": "<", "threshold": 1,
                                                                "after_day": 14, "for_days": 1, "action": "pause"}]}}))
        self.assertIn("rebalance tldr-weighted", printed)
        self.assertIn("left unspent", printed)  # 20,000 - 1,000 fixed, tldr-ai capped at 17,000: 2,000 left
        mix = {p["id"]: p for p in next(o for o in json.load(open(inp))["options"] if o["id"] == "tldr-weighted")["mix"]}
        self.assertEqual((mix["tldr-ai"]["budget"], mix["ethicalads"]["budget"]), (17000, 1000))
        self.assertIn("probe", [r["id"] for r in mix["ethicalads"]["stop_rules"]])
        res = json.load(open(out))
        self.assertEqual(res["rebalance"]["after"], {"tldr-ai": 17000, "ethicalads": 1000})
        self.assertEqual(res["rebalance"]["unspent"], 2000)

    def test_greedy_order_and_the_kuka_mix(self):
        run = copy_run("example-kuka-linear-units", "2026-12-06-speed2-rebalance-kuka")
        inp = os.path.join(run, "raw", "08-sim-input.json")
        before = {p["id"]: p["budget"] for p in json.load(open(inp))["options"][0]["mix"]}
        _, m = sim.rebalance(inp, {"option": "C", "fixed": {"google": 2000}, "caps": {"flex": 8000}}, runs=RUNS)
        self.assertEqual(sum(m["after"].values()), sum(before.values()))
        self.assertEqual(m["after"]["google"], 2000)
        cheap = min(("linkedin", "flex"), key=lambda k: m["cost_per_result_p50"][k])
        freed = before["google"] - 2000
        want = min(8000, before["flex"] + freed) if cheap == "flex" else before["flex"]
        self.assertEqual(m["after"]["flex"], want)
        with self.assertRaises(sim.InputError):
            sim.rebalance(inp, {"option": "C", "fixed": {"nope": 1}}, runs=RUNS)


class Plan(unittest.TestCase):
    """S3: cl-plan drafts raw/08-sim-input.json from the strategy's balance; the draft runs through cl-simulate."""

    def test_draft_from_the_balance(self):
        run = copy_run("example-kuka-linear-units", "2026-12-06-speed2-plan")
        d = json.load(open(os.path.join(run, "raw", "08-sim-input.json")))
        d["options"] = [o for o in d["options"] if o["id"] == "C"]
        d["balance"] = {"option": "C", "locks": {"budget": True, "target": False, "days": False},
                        "capacity": {"google": {"spend": 4500, "days": 56, "source": "08-media-plan"}}}
        bal_in = os.path.join(run, "raw", "06-strategy-balance-input.json")
        json.dump(d, open(bal_in, "w"))
        out = sim.run_balance(bal_in, runs=RUNS)
        json.dump(out, open(os.path.join(run, "raw", "06-strategy-balance.json"), "w"))
        s = json.load(open(os.path.join(run, "06-strategy.json")))
        s["data"]["balance"] = {"source": "raw/06-strategy-balance.json"}
        json.dump(s, open(os.path.join(run, "06-strategy.json"), "w"))
        rel = os.path.relpath(run, PROJECT)
        with self.assertRaises(AssertionError):  # the planner's file is never replaced by accident
            sh("cl-plan", rel)
        sh("cl-plan", rel, "--force")
        draft = json.load(open(os.path.join(run, "raw", "08-sim-input.json")))
        self.assertEqual([o["id"] for o in draft["options"]], ["C-lean", "C", "C-stretch"])
        pick = {x["part"]: x["budget"] for x in out["pick"]["parts"]}
        mid = {p["id"]: p["budget"] for p in draft["options"][1]["mix"]}
        self.assertEqual(mid, {k: round(v) for k, v in pick.items()})
        lean = {p["id"]: p["budget"] for p in draft["options"][0]["mix"]}
        for k in pick:
            self.assertAlmostEqual(lean[k], 0.8 * pick[k], delta=1)
        g = next(p for p in draft["options"][2]["mix"] if p["id"] == "google")
        self.assertLessEqual(g["budget"], 4500 * g["days"] / 56 + 1, "stretch held at Google's capacity")
        self.assertNotIn("balance", draft)
        self.assertEqual(len(sim.run(os.path.join(run, "raw", "08-sim-input.json"), runs=RUNS)["options"]), 3)


class Checkpoint(unittest.TestCase):
    """S6, E7: cl-checkpoint's lines from the step files; checkpoint 3 shows the paid result first."""

    def test_checkpoint_3_paid_first_equals_the_simulation(self):
        run = copy_run("example-claude-design", "2026-12-06-speed2-cp3")
        st = state(run)
        st["plugin_version"] = "1.2.0-dev.7"
        json.dump(st, open(os.path.join(run, "state.json"), "w"))
        sim_doc, _ = sim_files.run_files(run, "strategy-organic", runs=RUNS)
        lines = checkpoint_summary.summary(run, 3)
        row = next(o for o in sim_doc["data"]["options"] if o["chosen"])
        self.assertTrue(lines[0].startswith("Paid result, "), lines[0])
        self.assertIn("about %s MQLs at P50" % checkpoint_summary.n(row["results"]["mql"]["p50"]), lines[0])
        self.assertIn("(option strategy-organic)", lines[0])
        self.assertTrue(lines[1].startswith("Organic: 12-month forecast, not confirmed"), lines[1])
        self.assertTrue(lines[-2].startswith("Machine time"))

    def test_checkpoints_1_and_2_print(self):
        run = copy_run("example-perplexity-search-api", "2026-12-06-speed2-cp12")
        json.dump(TIMING, open(os.path.join(run, "timing.json"), "w"))
        one = sh("cl-checkpoint", os.path.relpath(run, PROJECT), "1").splitlines()
        self.assertTrue(any(l.startswith("Market: ") for l in one))
        self.assertTrue(any(l.startswith("Key metrics: ") for l in one))
        self.assertTrue(any(l.startswith("Machine time: ") and " min (" in l for l in one))
        m = json.load(open(os.path.join(run, "04-market.json")))
        m["data"]["mql_proposal"] = {"definition": "A demo request from a 50+ company", "why": "04-F2"}
        json.dump(m, open(os.path.join(run, "04-market.json"), "w"))
        self.assertIn("MQL proposal to approve: A demo request from a 50+ company (04-F2)",
                      checkpoint_summary.summary(run, 1))
        self.assertTrue(sh("cl-checkpoint", os.path.relpath(run, PROJECT), "2").strip())


if __name__ == "__main__":
    unittest.main()
