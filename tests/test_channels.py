"""Fix C4: Reddit, X, sponsored articles and backlinks are full channels in the media plan and the simulator.

Hand-checkable numbers in the comments, like test_simulate_organic.py.
"""
import json
import os
import re
import shutil
import tempfile
import unittest

from _lab import PLUGIN  # noqa: E402
import simulate as sim  # noqa: E402

RUNS = 1000


def fixed(v):
    return {"value": v, "type": "observed", "source": "test"}


def org(**extra):
    o = {"id": "org", "kind": "organic", "months": 3}
    o.update(extra)
    return {"goal": "growth", "mode": "organic", "hourly_rate": fixed(75),
            "assumptions": {"click_to_lead": fixed(0.05), "lead_to_mql": fixed(0.5)}, "options": [o]}


class Channels(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_cfg(self, cfg):
        path = os.path.join(self.tmp, "in.json")
        with open(path, "w") as fh:
            json.dump(cfg, fh)
        return sim.run(path, runs=RUNS, seed=42)

    def test_C4_sponsored_articles_flat_fee(self):
        # Two placements: €6,000 at €3,000 each, 30,000 impressions per placement -> 60,000 impressions,
        # CTR 1% -> 600 clicks, 5% -> 30 leads, 50% -> 15 MQLs, €400 per MQL.
        cfg = {"goal": "growth", "options": [{"id": "articles", "channel": "Sponsored articles", "buying": "flat",
                                              "budget": 6000, "days": 30,
                                              "assumptions": {"price_per_placement": fixed(3000),
                                                              "impressions_per_placement": fixed(30000),
                                                              "ctr": fixed(0.01), "click_to_lead": fixed(0.05),
                                                              "lead_to_mql": fixed(0.5)}}]}
        r = self.run_cfg(cfg)["options"][0]["results"]
        self.assertAlmostEqual(r["spend"]["p50"], 6000, delta=1)
        self.assertTrue(59000 <= r["impressions"]["p50"] <= 61000, r["impressions"])
        self.assertTrue(560 <= r["clicks"]["p50"] <= 640, r["clicks"])
        self.assertTrue(10 <= r["mql"]["p50"] <= 20, r["mql"])
        cfg["options"][0]["assumptions"].pop("impressions_per_placement")
        with self.assertRaises(sim.InputError) as cm:
            self.run_cfg(cfg)
        self.assertIn("impressions_per_placement", str(cm.exception))

    def test_C4_reddit_and_x_paid_and_organic(self):
        # Paid Reddit or X ads are ordinary CPC/CPM options; organic accounts name their platform.
        acc = {"type": "company_page", "posts_per_week": 2, "hours_per_post": fixed(1),
               "impressions_per_post": fixed(400), "click_rate": fixed(0.01)}
        cfg = org(accounts=[dict(acc, id="r", platform="reddit"), dict(acc, id="x", platform="x"), dict(acc, id="li")])
        o = self.run_cfg(cfg)["options"][0]
        self.assertEqual(o["accounts_by_platform"], {"reddit": ["r"], "x": ["x"], "linkedin": ["li"]})
        # 3 accounts x 2 posts x 400 x 52/12 x 3 months = 31,200 impressions
        self.assertTrue(30500 <= o["results"]["impressions"]["p50"] <= 31900, o["results"]["impressions"])
        with self.assertRaises(sim.InputError) as cm:
            self.run_cfg(org(accounts=[dict(acc, id="t", platform="tiktok")]))
        self.assertIn("platform must be one of", str(cm.exception))

    def test_C4_backlinks(self):
        # 2 links a month, 10 referral visits per live link per month, 3 months: 2x10x(1+2+3) = 120 visits.
        # Cost: 2 links x 3 h x 75 x 3 months = 1,350 time + 2 x 200 x 3 = 1,200 fees = 2,550.
        cfg = org(backlinks={"links_per_month": 2, "referral_visits_per_link": fixed(10),
                             "hours_per_link": fixed(3), "cost_per_link": fixed(200)})
        o = self.run_cfg(cfg)["options"][0]
        r = o["results"]
        self.assertTrue(100 <= r["backlink_visits"]["p50"] <= 140, r["backlink_visits"])
        self.assertAlmostEqual(r["total_cost"]["p50"], 2550, delta=1)
        self.assertIn("backlink_visits", o["per_month"][0])
        with self.assertRaises(sim.InputError) as cm:
            self.run_cfg(org(backlinks={"links_per_month": 2, "referral_visits_per_link": fixed(10)}))
        self.assertIn("never free", str(cm.exception))

    def test_C4_agents_plan_the_channels(self):
        mp = open(os.path.join(PLUGIN, "agents", "media-planner.md"), encoding="utf-8").read()
        si = mp  # V88: the media planner writes the final simulation input
        for name in ("Reddit", "X", "sponsored articles", "backlinks"):
            self.assertRegex(mp, r"\b%s\b" % re.escape(name), "media planner")
        for key in ('"buying": "flat"', '"platform"', '"backlinks"'):
            self.assertIn(key, si, "media planner (simulation input)")


if __name__ == "__main__":
    unittest.main()
