"""Hand-checkable tests for the break-even view in scripts/simulate.py (playbook §6, Ceiling item 6).

Run from the project root:
    python3 -m unittest tests.test_deal_breakeven -v

Every expected number can be worked out on paper. The campaign is a paid test of
EUR 5,200 over 42 days with no stop rules, so every simulated run spends exactly
5,200 and the P50 and P90 campaign cost are both 5,200.

The deal values here (EUR 60,000 at 40%, EUR 10,000 at 25%) are test fixtures only.
They are not any company's numbers and never go into companies/<company>/inputs.md.
"""
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import simulate as sim  # noqa: E402

RUNS = 1000


def fixed(v):
    return {"value": v, "type": "observed", "source": "test"}


def config(deal=None, **extra):
    cfg = {
        "goal": "growth", "currency": "EUR", "ceiling": {"cost_per_mql": 500},
        "options": [{
            "id": "test", "budget": 5200, "days": 42, "buying": "cpc",
            "assumptions": {"cpc": fixed(6.0), "ctr": fixed(0.01), "click_to_lead": fixed(0.05),
                            "lead_to_mql": fixed(0.5)},
        }],
    }
    if deal is not None:
        cfg["deal_breakeven"] = deal
    cfg.update(extra)
    return cfg


def view(cfg):
    import json
    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
        json.dump(cfg, fh)
        path = fh.name
    try:
        return sim.run(path, runs=RUNS)["options"][0]["deal_breakeven"]
    finally:
        os.unlink(path)


def deal(value, margin, kind="assumption"):
    return {"deal_value": {"value": value, "type": kind, "source": "test fixture"},
            "gross_margin": {"value": margin, "type": kind, "source": "test fixture"}}


class HandChecked(unittest.TestCase):
    def test_one_deal_pays_back(self):
        # gross profit per deal = 60,000 x 0.40 = 24,000
        # deals = 5,200 / 24,000 = 0.217 -> 1 whole deal
        # deal value for one deal = 5,200 / 0.40 = 13,000
        v = view(config(deal(60000, 0.40)))
        self.assertEqual(v["status"], "assumption")
        self.assertEqual(v["cost_basis"], "spend")
        self.assertEqual(v["campaign_cost"], {"p50": 5200, "p90": 5200})
        self.assertEqual(v["gross_profit_per_deal"], {"low": 24000, "high": 24000})
        self.assertEqual(v["deals_exact"], {"low": 0.2167, "high": 0.2167})
        self.assertEqual(v["deals_to_break_even"], {"low": 1, "high": 1})
        self.assertEqual(v["deal_value_for_one_deal"], {"low": 13000, "high": 13000})

    def test_three_deals_needed(self):
        # gross profit per deal = 10,000 x 0.25 = 2,500
        # deals = 5,200 / 2,500 = 2.08 -> 3 whole deals
        # deal value for one deal = 5,200 / 0.25 = 20,800
        v = view(config(deal(10000, 0.25)))
        self.assertEqual(v["gross_profit_per_deal"], {"low": 2500, "high": 2500})
        self.assertEqual(v["deals_exact"], {"low": 2.08, "high": 2.08})
        self.assertEqual(v["deals_to_break_even"], {"low": 3, "high": 3})
        self.assertEqual(v["deal_value_for_one_deal"], {"low": 20800, "high": 20800})

    def test_exact_multiple_is_not_rounded_up(self):
        # 5,200 / (13,000 x 0.40) = 5,200 / 5,200 = exactly 1 deal, not 2
        v = view(config(deal(13000, 0.40)))
        self.assertEqual(v["deals_to_break_even"], {"low": 1, "high": 1})

    def test_ranges_best_and_worst_case(self):
        # low end: 5,200 / (20,000 x 0.50 = 10,000) = 0.52 -> 1; one deal from 5,200 / 0.50 = 10,400
        # high end: 5,200 / (10,000 x 0.25 = 2,500) = 2.08 -> 3; one deal from 5,200 / 0.25 = 20,800
        d = {"deal_value": {"low": 10000, "high": 20000, "source": "test fixture"},
             "gross_margin": {"low": 0.25, "high": 0.50, "source": "test fixture"}}
        v = view(config(d))
        self.assertEqual(v["gross_profit_per_deal"], {"low": 2500, "high": 10000})
        self.assertEqual(v["deals_to_break_even"], {"low": 1, "high": 3})
        self.assertEqual(v["deal_value_for_one_deal"], {"low": 10400, "high": 20800})

    def test_confirmed_values(self):
        self.assertEqual(view(config(deal(60000, 0.40, "confirmed")))["status"], "confirmed")


class Missing(unittest.TestCase):
    def assert_no_numbers(self, v, keys):
        for k in keys:
            self.assertEqual(v[k], "MISSING", k)

    def test_both_missing_shows_formula_only(self):
        v = view(config({"deal_value": "MISSING", "gross_margin": "MISSING"}))
        self.assertEqual(v["status"], "missing")
        self.assertEqual(v["missing_inputs"], ["deal_value", "gross_margin"])
        self.assertIn("rounded up", v["formula"]["deals_to_break_even"])
        self.assert_no_numbers(v, ["deal_value", "gross_margin", "gross_profit_per_deal", "deals_exact",
                                   "deals_to_break_even", "deal_value_for_one_deal"])

    def test_no_block_counts_as_missing(self):
        v = view(config())
        self.assertEqual(v["status"], "missing")
        self.assert_no_numbers(v, ["deals_to_break_even", "deal_value_for_one_deal"])

    def test_missing_margin(self):
        v = view(config({"deal_value": {"value": 60000, "source": "test fixture"}, "gross_margin": "MISSING"}))
        self.assertEqual(v["missing_inputs"], ["gross_margin"])
        self.assert_no_numbers(v, ["gross_profit_per_deal", "deals_to_break_even", "deal_value_for_one_deal"])

    def test_missing_deal_value_still_gives_value_for_one_deal(self):
        # needs only cost and margin: 5,200 / 0.40 = 13,000; deals stay MISSING
        v = view(config({"deal_value": "MISSING", "gross_margin": {"value": 0.40, "source": "test fixture"}}))
        self.assertEqual(v["status"], "missing")
        self.assertEqual(v["deals_to_break_even"], "MISSING")
        self.assertEqual(v["deal_value_for_one_deal"], {"low": 13000, "high": 13000})


class Inputs(unittest.TestCase):
    def test_bare_number_refused(self):
        with self.assertRaises(sim.InputError):
            sim.parse_deal_inputs({"deal_value": 60000})

    def test_margin_above_one_refused(self):
        with self.assertRaises(sim.InputError):
            sim.parse_deal_inputs({"gross_margin": {"value": 40, "source": "x"}})

    def test_pipeline_view_stays_off(self):
        # break-even never turns on the pipeline view or ROI
        import json
        import tempfile
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            json.dump(config(deal(60000, 0.40)), fh)
            path = fh.name
        try:
            out = sim.run(path, runs=RUNS)
        finally:
            os.unlink(path)
        self.assertIsNone(out["options"][0]["pipeline_view"])
        self.assertNotIn("pipeline_comparison", out)


if __name__ == "__main__":
    unittest.main()
