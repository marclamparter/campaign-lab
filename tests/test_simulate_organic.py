"""Tests for the organic and mixed modes of scripts/simulate.py.

Run from the project root:
    python3 -m unittest discover -s tests -v

The first tests are hand-checkable: the expected numbers are worked out in the comments.
"""
import copy
import json
import os
import shutil
import sys
import tempfile
import unittest

from _lab import REPO, PLUGIN, PROJECT, SCRIPTS, FIXTURES, EXAMPLE_RUN, env  # noqa: E402,F401
import simulate as sim  # noqa: E402

ORGANIC_FIXTURE = os.path.join(FIXTURES, "sample-organic.json")
RUNS = 1000
WPM = 52 / 12


def load_organic():
    with open(ORGANIC_FIXTURE) as fh:
        return json.load(fh)


def fixed(v):
    return {"value": v, "type": "observed", "source": "test"}


def rng_(lo, hi):
    return {"low": lo, "high": hi, "source": "test"}


def social_only(months=12, **acc):
    """Company page: 2 posts a week, 2 h each, 500 impressions, 1% click rate. Fixed values for hand checks."""
    a = {"id": "page", "type": "company_page", "posts_per_week": 2, "hours_per_post": fixed(2),
         "impressions_per_post": fixed(500), "click_rate": fixed(0.01)}
    a.update(acc)
    return {"goal": "growth", "mode": "organic", "hourly_rate": fixed(75),
            "assumptions": {"click_to_lead": fixed(0.05), "lead_to_mql": fixed(0.5)},
            "options": [{"id": "org", "kind": "organic", "months": months,
                         "costs": {"tools_per_month": fixed(100)}, "accounts": [a]}]}


def seo_only(months=12, now=8, target=4, **seo):
    """One keyword, 1,000 searches a month, position 8 -> 4 (CTR 2% -> 7%), ramp midpoint month 7."""
    s = {"articles_per_month": 1, "hours_per_article": fixed(5),
         "ramp": {"mid_month": fixed(7)},
         "ctr_by_position": {"4": fixed(0.07), "8": fixed(0.02), "3": fixed(0.1), "20": fixed(0.005)},
         "keywords": [{"term": "roboter kaufen", "intent": "product", "position_now": now,
                       "position_target": target, "volume": fixed(1000)}]}
    s.update(seo)
    return {"goal": "growth", "mode": "organic", "hourly_rate": fixed(75),
            "assumptions": {"click_to_lead": fixed(0.05), "lead_to_mql": fixed(0.5)},
            "options": [{"id": "seo", "kind": "organic", "months": months, "seo": s,
                         "downside": {"seo_click_loss": fixed(0.3), "source": "test"}}]}


def paid_part(budget=5000, days=30, team=None):
    p = {"buying": "cpc", "budget": budget, "days": days,
         "assumptions": {"cpc": fixed(6.0), "ctr": fixed(0.01), "click_to_lead": fixed(0.1),
                         "lead_to_mql": fixed(0.5)}}
    if team:
        p["team"] = team
    return p


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_cfg(self, cfg, **kw):
        path = os.path.join(self.tmp, "in.json")
        with open(path, "w") as fh:
            json.dump(cfg, fh)
        return sim.run(path, runs=kw.get("runs", RUNS), seed=kw.get("seed", 42), daily=kw.get("daily"))

    def assertBetween(self, x, lo, hi, msg=""):
        self.assertTrue(lo <= x <= hi, f"{msg} {x} not in [{lo}, {hi}]")

    def assertInputError(self, cfg, text):
        with self.assertRaises(sim.InputError) as cm:
            self.run_cfg(cfg)
        self.assertIn(text, str(cm.exception))


class HandChecks(Base):
    def test_social_cost_is_time_and_funnel_to_mql(self):
        # Impressions: 2 posts x 500 x 52/12 weeks x 12 months = 52,000. Clicks x1% = 520.
        # Leads x5% = 26. MQL x50% = 13.
        # Hours: 2 posts x 2 h x 52/12 x 12 = 208 h x 75 = 15,600, plus tools 100 x 12 = 1,200 -> 16,800.
        # Cost per MQL = 16,800 / 13 = 1,292.
        o = self.run_cfg(social_only())["options"][0]
        r = o["results"]
        self.assertEqual(o["kind"], "organic")
        self.assertAlmostEqual(r["hours"]["p50"], 208, delta=0.5)
        self.assertAlmostEqual(r["hours_per_week"]["p50"], 4, delta=0.01)
        self.assertAlmostEqual(r["time_cost"]["p50"], 15600, delta=1)
        self.assertAlmostEqual(r["total_cost"]["p50"], 16800, delta=1)
        self.assertBetween(r["impressions"]["p50"], 51500, 52500, "impressions")
        self.assertBetween(r["social_clicks"]["p50"], 490, 550, "clicks")
        self.assertBetween(r["leads"]["p50"], 21, 31, "leads")
        self.assertBetween(r["mql"]["p50"], 10, 16, "MQL")
        self.assertBetween(r["cost_per_mql"]["p50"], 1050, 1680, "cost per MQL")
        self.assertEqual(r["cost_per_mql_total"], r["cost_per_mql"])
        self.assertIn("never free", o["note"])

    def test_ramp_is_a_slow_s_curve(self):
        # (L(m) - L(0)) / (1 - L(0)), L(x) = 1 / (1 + e^(-0.6 (x - 7))), L(0) = 0.0148.
        self.assertAlmostEqual(float(sim.ramp(0)), 0.0, places=6)
        self.assertAlmostEqual(float(sim.ramp(3)), 0.0694, places=3)   # L(3) = 0.0832
        self.assertAlmostEqual(float(sim.ramp(6)), 0.3447, places=3)   # L(6) = 0.3543
        self.assertAlmostEqual(float(sim.ramp(9)), 0.7651, places=3)   # L(9) = 0.7685
        self.assertAlmostEqual(float(sim.ramp(12)), 0.9519, places=3)  # L(12) = 0.9526
        straight = [m / 12 for m in range(1, 13)]
        curve = [float(sim.ramp(m)) for m in range(1, 13)]
        self.assertTrue(all(c < s for c, s in zip(curve[:5], straight[:5])), "slower than a straight line early")
        self.assertEqual(curve, sorted(curve))

    def test_seo_visits_follow_volume_ctr_gain_and_ramp(self):
        # Full ramp: 1,000 x (0.07 - 0.02) = 50 extra visits a month. Only the gain over position 8 counts.
        # 12 months: 50 x sum(ramp(1..12)) = 50 x 5.43 = 271 visits (Poisson sd ~16).
        # Downside cuts clicks by 30%: 0.7 x 271 = 190.
        total_ramp = sum(float(sim.ramp(m)) for m in range(1, 13))
        self.assertAlmostEqual(total_ramp, 5.43, delta=0.01)
        o = self.run_cfg(seo_only())["options"][0]
        self.assertBetween(o["results"]["seo_visits"]["p50"], 256, 287, "SEO visits")
        self.assertBetween(o["downside"]["results"]["seo_visits"]["p50"], 177, 203, "downside SEO visits")
        self.assertEqual(o["keywords"][0]["visits_per_month_at_full_ramp"]["p50"], 50)
        # Month 9: 50 x 0.766 = 38 visits; month 3: 50 x 0.070 = 3.5.
        self.assertBetween(o["per_month"][8]["seo_visits"]["p50"], 32, 44, "month 9")
        self.assertBetween(o["per_month"][2]["seo_visits"]["p50"], 1, 6, "month 3")
        # Hours: 1 article x 5 h a month x 12 = 60 h x 75 = 4,500 (no tools given).
        self.assertAlmostEqual(o["results"]["total_cost"]["p50"], 4500, delta=1)
        self.assertTrue(any("time only" in w for w in o["warnings"]))

    def test_downside_never_beats_base(self):
        o = self.run_cfg(load_organic())["options"][0]
        base, down = o["results"], o["downside"]["results"]
        self.assertLess(down["visits"]["p50"], base["visits"]["p50"])
        self.assertGreaterEqual(down["cost_per_mql"]["p50"], base["cost_per_mql"]["p50"])
        self.assertEqual(down["total_cost"], base["total_cost"])  # same hours, fewer clicks


class OrganicModel(Base):
    def test_fixture_output_shape(self):
        out = self.run_cfg(load_organic())
        self.assertEqual(out["meta"]["channel_mode"], "organic")
        self.assertEqual(out["meta"]["label"], "simulated")
        self.assertEqual(out["ceiling"], {"cost_per_mql": 500})
        self.assertEqual([r["metric"] for r in out["comparison"]][-1], "cost_per_mql_total")
        o = out["options"][0]
        self.assertEqual(o["main_metric"], "cost_per_mql")
        self.assertEqual(len(o["per_month"]), 12)
        self.assertEqual(o["accounts_by_type"], {"company_page": ["company-page"], "personal": ["founder"]})
        self.assertIn("Leading indicators", o["leading_indicators"]["note"])
        for k in ("impressions", "engagements", "visits", "returning_visitors"):
            self.assertIn(k, o["leading_indicators"])
        self.assertIn("cost_per_mql", o["ceiling_check"])
        self.assertIn("share_over_capacity", o["hours"])
        self.assertIn("month_under_ceiling", o)
        top = o["sensitivity"]["ranked"][0]
        for k in ("spearman", "swing_p50", "p50_at_low", "p50_at_high"):
            self.assertIsInstance(top[k], (int, float))
        self.assertTrue({t["month"] for t in o["triggers"]} <= {3, 6, 9, 12})
        self.assertTrue(any("informational" in k["intent"] for k in o["keywords"]))

    def test_personal_profile_modelled_apart_from_company_page(self):
        cfg = social_only()
        cfg["options"][0]["accounts"].append(
            {"id": "engineer", "type": "personal", "role": "engineer", "posts_per_week": 1,
             "hours_per_post": fixed(1), "impressions_per_post": fixed(2000), "click_rate": fixed(0.01)})
        o = self.run_cfg(cfg)["options"][0]
        # Engineer adds 1 x 2,000 x 52/12 x 12 = 104,000 impressions on top of the page's 52,000.
        self.assertBetween(o["results"]["impressions"]["p50"], 155000, 157000, "impressions")
        self.assertAlmostEqual(o["results"]["hours"]["p50"], 208 + 52, delta=0.5)
        self.assertEqual(o["accounts_by_type"]["personal"], ["engineer"])

    def test_more_hours_than_capacity_is_flagged(self):
        cfg = social_only()
        cfg["capacity_hours_per_week"] = 3  # plan needs 4
        o = self.run_cfg(cfg)["options"][0]
        self.assertEqual(o["hours"]["share_over_capacity"], 1.0)
        self.assertTrue(any("hours per week available" in w for w in o["warnings"]))

    def test_existing_position_only_gain_counts(self):
        o = self.run_cfg(seo_only(now=None, target=8))["options"][0]
        # New page to position 8: full gain 1,000 x 0.02 = 20 a month.
        self.assertEqual(o["keywords"][0]["visits_per_month_at_full_ramp"]["p50"], 20)

    def test_ctr_curve_keeps_order_within_a_run(self):
        import numpy as np
        table = {4: sim.parse_range("c4", rng_(0.05, 0.09), [], "lognormal"),
                 8: sim.parse_range("c8", rng_(0.015, 0.035), [], "lognormal")}
        c = sim.ctr_curve(table, np.random.default_rng(1).standard_normal(5000))
        self.assertTrue((c[4] > c[8]).all())


class Warnings(Base):
    def warnings_of(self, cfg):
        return " ".join(self.run_cfg(cfg)["options"][0]["warnings"])

    def test_big_ranking_jump_is_flagged(self):
        cfg = seo_only(now=20, target=3)
        self.assertIn("big jump", self.warnings_of(cfg))
        self.assertNotIn("big jump", self.warnings_of(seo_only(now=8, target=4)))

    def test_new_page_into_top_positions_is_flagged(self):
        self.assertIn("ambitious", self.warnings_of(seo_only(now=None, target=3)))

    def test_informational_volume_is_flagged(self):
        cfg = seo_only()
        cfg["options"][0]["seo"]["keywords"][0]["intent"] = "informational"
        self.assertIn("intent beats volume", self.warnings_of(cfg))

    def test_horizon_outside_6_to_12_is_flagged(self):
        self.assertIn("outside the usual 6-12", self.warnings_of(social_only(months=18)))
        self.assertNotIn("outside the usual", self.warnings_of(social_only(months=9)))

    def test_fast_ramp_is_flagged(self):
        cfg = seo_only()
        cfg["options"][0]["seo"]["ramp"] = {"mid_month": fixed(3)}
        self.assertIn("faster than", self.warnings_of(cfg))


class Validation(Base):
    def test_beyond_24_months_is_refused(self):
        self.assertInputError(social_only(months=25), "stop at 24 months")

    def test_straight_line_ramp_is_refused(self):
        cfg = seo_only()
        cfg["options"][0]["seo"]["ramp"] = {"shape": "linear"}
        self.assertInputError(cfg, "s-curve")

    def test_seo_needs_a_downside(self):
        cfg = seo_only()
        del cfg["options"][0]["downside"]
        self.assertInputError(cfg, "downside.seo_click_loss")

    def test_hourly_rate_is_required(self):
        cfg = social_only()
        del cfg["hourly_rate"]
        self.assertInputError(cfg, "hourly_rate")

    def test_target_position_must_be_in_ctr_table(self):
        self.assertInputError(seo_only(target=5), "not in ctr_by_position")

    def test_mode_and_kind_must_match(self):
        cfg = social_only()
        cfg["mode"] = "paid"
        self.assertInputError(cfg, "takes only paid options")
        cfg["mode"] = "rented"
        self.assertInputError(cfg, "mode must be one of")

    def test_mixed_run_needs_a_mixed_option(self):
        cfg = social_only()
        cfg["mode"] = "mixed"
        self.assertInputError(cfg, "at least one option of kind 'mixed'")

    def test_daily_mode_refuses_organic(self):
        with self.assertRaises(sim.InputError):
            self.run_cfg(social_only(), daily="org")


class PaidOnTheSameBasis(Base):
    def test_default_mode_is_paid_and_unchanged(self):
        cfg = {"goal": "growth", "options": [dict(paid_part(), id="a")]}
        out = self.run_cfg(cfg)
        self.assertEqual(out["meta"]["channel_mode"], "paid")
        r = out["options"][0]["results"]
        self.assertNotIn("total_cost", r)
        self.assertEqual(out["options"][0]["kind"], "paid")

    def test_team_hours_add_to_paid_total_cost(self):
        # 5 h a week x 30/7 weeks = 21.4 h x 80 = 1,714. Total = 5,000 + 1,714 = 6,714.
        # 5,000 / 6 = 833 clicks -> 83 leads -> 42 MQL: total cost per MQL = 6,714 / 42 = 161.
        cfg = {"goal": "growth", "hourly_rate": fixed(80),
               "options": [dict(paid_part(team={"hours_per_week": fixed(5)}), id="a")]}
        o = self.run_cfg(cfg)["options"][0]
        r = o["results"]
        self.assertAlmostEqual(r["team_cost"]["p50"], 1714, delta=1)
        self.assertAlmostEqual(r["total_cost"]["p50"], 6714, delta=1)
        self.assertBetween(r["cost_per_mql_total"]["p50"], 140, 185, "total cost per MQL")
        self.assertLess(r["cost_per_mql"]["p50"], r["cost_per_mql_total"]["p50"])
        # Adding a team block doesn't change the paid draws.
        plain = self.run_cfg({"goal": "growth", "options": [dict(paid_part(), id="a")]})["options"][0]
        self.assertEqual(plain["results"]["mql"], r["mql"])

    def test_paid_without_team_is_flagged_outside_paid_mode(self):
        cfg = social_only()
        cfg["mode"] = "mixed"
        cfg["options"].append({"id": "mix", "kind": "mixed", "paid": paid_part(),
                               "organic": copy.deepcopy(cfg["options"][0])})
        cfg["options"][1]["organic"].pop("id")
        cfg["options"][1]["organic"].pop("kind")
        out = self.run_cfg(cfg)
        mix = out["options"][1]
        self.assertTrue(mix["warnings"][0].startswith("paid: no team hours"))


class Mixed(Base):
    def mixed_cfg(self):
        org = social_only()["options"][0]
        org.pop("id")
        org.pop("kind")
        return {"goal": "growth", "mode": "mixed", "hourly_rate": fixed(75), "ceiling": {"cost_per_mql": 500},
                "assumptions": {"click_to_lead": fixed(0.05), "lead_to_mql": fixed(0.5)},
                "options": [{"id": "mix", "kind": "mixed", "label": "LinkedIn test plus company page",
                             "paid": paid_part(team={"hours_per_week": fixed(5)}), "organic": org}]}

    def test_parts_and_combined(self):
        # Paid: 833 clicks x 0.1 -> 83 leads -> 42 MQL; total cost 5,000 + 5 h x 30/7 x 75 = 6,607.
        # Organic (hand check above): 13 MQL, 16,800. Combined: 55 MQL, 23,407 -> 426 per MQL.
        # The paid part keeps its own click_to_lead (0.1), not the shared one (0.05).
        o = self.run_cfg(self.mixed_cfg())["options"][0]
        self.assertEqual(o["kind"], "mixed")
        paid, org = o["parts"]["paid"], o["parts"]["organic"]
        self.assertEqual(paid["kind"], "paid")
        self.assertEqual(org["kind"], "organic")
        self.assertBetween(paid["results"]["mql"]["p50"], 35, 49, "paid MQL")
        self.assertBetween(org["results"]["mql"]["p50"], 10, 16, "organic MQL")
        self.assertBetween(o["results"]["mql"]["p50"], 47, 63, "combined MQL")
        self.assertAlmostEqual(o["results"]["total_cost"]["p50"], 6607 + 16800, delta=2)
        self.assertBetween(o["results"]["cost_per_mql"]["p50"], 370, 500, "combined cost per MQL")
        self.assertIn("cost_per_mql", o["ceiling_check"])
        self.assertIn("No synergy", o["note"])
        self.assertBetween(o["shares"]["organic_share_of_mql_p50"], 0.15, 0.32, "organic share of MQL")
        self.assertEqual(o["horizon"], {"paid_days": 30, "organic_months": 12})
        self.assertIn("downside", o)
        self.assertTrue(any(r["assumption"].startswith("paid.") or r["assumption"].startswith("organic.")
                            for r in o["sensitivity"]["ranked"]) or o["sensitivity"]["ranked"] == [])

    def test_V39_two_paid_channels_plus_organic_in_one_result(self):
        """rules.md V39: a mixed option's paid block may be a channel mix; combined = both paid parts + organic."""
        cfg = self.mixed_cfg()
        one = self.run_cfg(copy.deepcopy(cfg))["options"][0]
        p = cfg["options"][0]["paid"]
        cfg["options"][0]["paid"] = {"mix": [dict(copy.deepcopy(p), id="a"), dict(copy.deepcopy(p), id="b")]}
        o = self.run_cfg(cfg)["options"][0]
        paid, org = o["parts"]["paid"], o["parts"]["organic"]
        self.assertEqual(paid["buying"], "mix")
        self.assertEqual([m["id"] for m in paid["mix"]], ["mix/paid/a", "mix/paid/b"])
        self.assertEqual(org["results"]["mql"], one["parts"]["organic"]["results"]["mql"])  # organic unchanged
        # two equal paid parts: about twice the paid MQLs, and the combined result adds organic on top
        self.assertBetween(paid["results"]["mql"]["p50"], 2 * 35, 2 * 49, "paid MQL, two parts")
        self.assertBetween(o["results"]["mql"]["p50"], paid["results"]["mql"]["p50"] + 8,
                           paid["results"]["mql"]["p50"] + 18, "combined MQL")
        self.assertAlmostEqual(o["results"]["total_cost"]["p50"], 2 * 6607 + 16800, delta=4)
        day = self.run_cfg(cfg, daily="mix")
        self.assertEqual(day["option"]["id"], "mix/paid")

    def test_daily_mode_on_mixed_plays_the_paid_part(self):
        out = self.run_cfg(self.mixed_cfg(), daily="mix")
        self.assertEqual(out["option"]["id"], "mix/paid")
        self.assertTrue(any("paid part" in n for n in out["meta"]["notes"]))


if __name__ == "__main__":
    unittest.main()
