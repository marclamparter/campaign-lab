"""The 70% field and the plan balance (V78-V83, docs/research/plan-balancing.md), on the shipped examples' own
simulation inputs. The examples are not re-run: their inputs are read, a balance block is added, and the script is
run on that copy."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

import numpy as np

from _lab import PLUGIN, PROJECT, env  # noqa: F401
import simulate as sim  # noqa: E402

EX = os.path.join(PLUGIN, "example", "runs")
RUNS = 2000


def balance_input(run, pick, balance):
    d = json.load(open(os.path.join(EX, run, "raw", "08-sim-input.json"), encoding="utf-8"))
    d["options"] = [o for o in d["options"] if o["id"] == pick]
    d["balance"] = dict(balance, option=pick)
    f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
    json.dump(d, f)
    f.close()
    return f.name


KUKA = ("example-kuka-linear-units", "C", {
    "locks": {"budget": True, "target": False, "days": False},
    "capacity": {"google": {"spend": 4500, "days": 56, "source": "08-media-plan google spend_capacity_56d, typical"}}})
PERPLEXITY = ("example-perplexity-search-api", "tldr-weighted", {
    "locks": {"budget": True, "target": True, "days": False},
    "unknown": {"part": "tldr-ai", "assumption": "price_per_placement", "how": "ask TLDR AI for its rate card"}})
CLAUDE_DESIGN = ("example-claude-design", "strategy-organic", {"locks": {"budget": False, "target": False, "days": False}})

_CACHE = {}


def balanced(case):
    if case[0] not in _CACHE:
        path = balance_input(*case)
        try:
            _CACHE[case[0]] = sim.run_balance(path, runs=RUNS)
        finally:
            os.unlink(path)
    return _CACHE[case[0]]


class TargetAt70(unittest.TestCase):
    def test_V78_target_at_70_is_the_70th_percentile(self):
        """The Perplexity input: 52% under €1,333, and €1,992 is the level with a 70% chance (key-metric-targets.md)."""
        cfg = sim.load_input(os.path.join(EX, "example-perplexity-search-api", "raw", "08-sim-input.json"))
        o = next(x for x in cfg["options"] if x["id"] == "tldr-weighted")
        _, both = sim.simulate_mix(o, cfg["goal"], RUNS, 42)
        cc = sim.ceiling_check(o, cfg, both["tot"])["cost_per_mql"]
        a = np.asarray(both["tot"]["cost_per_mql"], dtype=float)
        a = np.where(np.isfinite(a), a, np.inf)
        self.assertEqual(cc["target_at_70"], sim.rnd(float(np.quantile(a, 0.7))))
        self.assertEqual(cc["target_at_70"], 1992)
        self.assertAlmostEqual(cc["prob_under_ceiling"], 0.5245, places=3)

    def test_V81_rounding_up(self):
        for x, want in ((12.12, 13), (13, 13), (489.2, 490), (1992, 2000), (2000, 2000), (2001, 2050)):
            self.assertEqual(sim.round_up_target(x), want, x)


class Balance(unittest.TestCase):
    def test_V79_V80_kuka_reaches_70_with_google_under_its_capacity(self):
        r = balanced(KUKA)
        p = r["pick"]
        self.assertTrue(r["reaches"])
        self.assertGreaterEqual(p["chance"], 0.70)
        self.assertIsNone(r["blocked"])
        google = next(x for x in p["parts"] if x["part"] == "google")
        self.assertLessEqual(google["budget"], 4500 * p["days"] / 56 + 1, "Google above its search capacity")
        self.assertIn("spend_capacity", google["capacity_source"])
        self.assertLessEqual(p["budget"], 30000, "a budget lock is a cap")
        self.assertEqual(r["target_set"], sim.round_up_target(r["target_set"]))
        self.assertGreater(p["volume"], r["start"]["volume"])
        self.assertIn("target", [c["lever"] for c in r["changes"]])
        for part in p["parts"]:  # a channel with no researched capacity never rises above the plan's share
            if part["capacity"] is None:
                was = next(x for x in r["start"]["parts"] if x["part"] == part["part"])
                self.assertLessEqual(part["share"], was["share"] + 1e-6)

    def test_V81_a_target_the_run_sets_reaches_70(self):
        r = balanced(CLAUDE_DESIGN)
        self.assertLess(r["start"]["chance"], 0.70)
        self.assertEqual(r["target_set"], 490)
        self.assertGreaterEqual(r["pick"]["chance"], 0.70)

    def test_V82_V83_locks_that_rule_out_70(self):
        r = balanced(PERPLEXITY)
        self.assertFalse(r["reaches"])
        self.assertIsNotNone(r["blocked"])
        self.assertEqual(r["pick"]["budget"], 20000)
        ch = r["choices"]
        self.assertLessEqual(len(ch), 3)
        self.assertTrue(ch[0].get("recommended"))
        self.assertEqual(ch[-1]["id"], "keep")
        self.assertEqual(ch[0]["id"], "test_unknown")
        self.assertLess(ch[0]["value"], 6500)
        self.assertEqual(ch[0]["direction"], "at or below")
        target = next(c for c in ch if c["id"] == "target")
        self.assertGreaterEqual(target["chance"], 0.70)
        self.assertEqual(target["value"], 2000)
        budget = next(x for x in r["blocked"]["loosen"] if x["lock"] == "budget")
        self.assertIsNone(budget["value"])

    def test_must_use_is_never_dropped(self):
        path = balance_input(KUKA[0], KUKA[1], dict(KUKA[2], must_use=["linkedin", "google", "flex"]))
        try:
            vecs = sim._share_vectors({"linkedin": 0.6, "google": 0.2, "flex": 0.2}, ["linkedin", "google", "flex"])
            self.assertTrue(all(v[k] > 0 for v in vecs for k in v))
            free = sim._share_vectors({"linkedin": 0.6, "google": 0.2, "flex": 0.2}, [])
            self.assertTrue(any(v["flex"] == 0 for v in free), "without must_use a channel may be dropped")
        finally:
            os.unlink(path)

    def test_needs_locks(self):
        path = balance_input(KUKA[0], KUKA[1], {"capacity": {}})
        try:
            with self.assertRaises(sim.InputError):
                sim.run_balance(path, runs=1000)
        finally:
            os.unlink(path)

    def test_cli_writes_the_balance(self):
        path = balance_input(*CLAUDE_DESIGN)
        out = os.path.join(PROJECT, "runs", "balance-cli-test", "raw", "06-strategy-balance.json")
        try:
            r = subprocess.run([os.path.join(PLUGIN, "bin", "cl-simulate"), path, "--balance", "--runs", "1000",
                                "--out", out], env=env(), capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("choices: approve", r.stdout)
            self.assertIn("target_set", json.load(open(out)))
        finally:
            os.unlink(path)


if __name__ == "__main__":
    unittest.main()
