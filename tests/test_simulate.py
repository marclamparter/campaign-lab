"""Tests for scripts/simulate.py and its guard rule.

Run from the project root:
    python3 -m unittest discover -s tests -v

Every test uses known inputs with expected ranges. The first ones are hand-checkable:
the expected number can be worked out on paper.
"""
import copy
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

from _lab import REPO, PLUGIN, PROJECT, SCRIPTS, FIXTURES, EXAMPLE_RUN, env  # noqa: E402,F401
ROOT = PROJECT
import simulate as sim  # noqa: E402

FIXTURE = os.path.join(FIXTURES, "sample-growth.json")
RUNS = 1000


def load_fixture():
    with open(FIXTURE) as fh:
        return json.load(fh)


def fixed(v):
    return {"value": v, "type": "observed", "source": "test"}


def rng_(lo, hi):
    return {"low": lo, "high": hi, "source": "test"}


GROWTH_FIXED = {"lead_to_mql": fixed(0.5)}  # Campaign Lab measures up to the MQL
PIPELINE_FIXED = {  # optional pipeline view, only with real deal values
    "mql_to_sql": fixed(0.5), "sql_to_opp": fixed(0.4), "win_rate": fixed(0.25),
    "deal_value": {"value": 50000, "type": "confirmed", "source": "test"},
}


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

    def growth(self, budget=5000, days=30, cpc=6.0, ctr=0.01, cvr=0.1, pipeline=False, **opt):
        o = {"id": "a", "buying": "cpc", "budget": budget, "days": days,
             "assumptions": {"cpc": fixed(cpc), "ctr": fixed(ctr), "click_to_lead": fixed(cvr)}}
        o.update(opt)
        shared = copy.deepcopy(GROWTH_FIXED)
        if pipeline:
            shared.update(copy.deepcopy(PIPELINE_FIXED))
        return {"goal": "growth", "assumptions": shared, "options": [o]}

    def assertBetween(self, x, lo, hi, msg=""):
        self.assertTrue(lo <= x <= hi, f"{msg} {x} not in [{lo}, {hi}]")


class HandChecks(Base):
    def test_5000_eur_at_6_eur_cpc_gives_about_833_clicks(self):
        # 5,000 / 6 = 833 clicks. No saturation, no fatigue: only Poisson noise (sd ~29).
        r = self.run_cfg(self.growth())["options"][0]["results"]
        self.assertEqual(r["spend"]["p50"], 5000)
        self.assertBetween(r["clicks"]["p50"], 815, 850, "clicks P50")
        self.assertBetween(r["clicks"]["p10"], 780, 833, "clicks P10")
        self.assertBetween(r["clicks"]["p90"], 833, 885, "clicks P90")
        self.assertBetween(r["cpc"]["p50"], 5.85, 6.15, "CPC P50")

    def test_funnel_to_mql_and_cost_per_mql(self):
        # 10,000 / 10 = 1,000 clicks -> x0.1 = 100 leads -> x0.5 = 50 MQL. Cost per MQL = 10,000 / 50 = 200.
        o = self.run_cfg(self.growth(budget=10000, cpc=10.0))["options"][0]
        r = o["results"]
        self.assertEqual(o["main_metric"], "cost_per_mql")
        self.assertBetween(r["leads"]["p50"], 92, 108, "leads")
        self.assertBetween(r["cpl"]["p50"], 92, 109, "CPL")
        self.assertBetween(r["mql"]["p50"], 44, 56, "MQL")
        self.assertBetween(r["cost_per_mql"]["p50"], 178, 228, "cost per MQL")
        # No deal value given: no pipeline view, nothing past the MQL.
        self.assertIsNone(o["pipeline_view"])
        for k in ("sql", "opportunities", "pipeline_value", "roi_pipeline"):
            self.assertNotIn(k, r)

    def test_optional_pipeline_view_on_fixed_rates(self):
        # 50 MQL -> x0.5 = 25 SQL -> x0.4 = 10 opportunities -> x 50,000 = 500,000 pipeline.
        # ROI = (500k - 10k) / 10k = 49. The main metric stays cost per MQL.
        out = self.run_cfg(self.growth(budget=10000, cpc=10.0, pipeline=True))
        o = out["options"][0]
        self.assertEqual(o["main_metric"], "cost_per_mql")
        self.assertNotIn("pipeline_value", o["results"])
        pv = o["pipeline_view"]["results"]
        self.assertIn("not revenue", o["pipeline_view"]["note"])
        self.assertBetween(pv["sql"]["p50"], 21, 29, "SQL")
        self.assertBetween(pv["opportunities"]["p50"], 8, 12, "opportunities")
        self.assertBetween(pv["pipeline_value"]["p50"], 400000, 600000, "pipeline")
        self.assertBetween(pv["roi_pipeline"]["p50"], 39, 59, "ROI on pipeline")
        self.assertEqual([r["metric"] for r in out["comparison"]][-1], "cost_per_mql")
        self.assertIn("pipeline_value", [r["metric"] for r in out["pipeline_comparison"]])
        # Confirmed deal value: no warning about it.
        self.assertFalse(any("deal value" in w for w in o["warnings"]))

    def test_awareness_cpm_reach_and_frequency(self):
        # 3,000 at CPM 30 = 100,000 impressions; CTR 0.5% = 500 clicks.
        # Reach = 50,000 x (1 - e^-2) = 43,233; frequency = 100,000 / 43,233 = 2.31.
        cfg = {"goal": "awareness", "options": [{
            "id": "aw", "buying": "cpm", "budget": 3000, "days": 20, "audience_size": 50000,
            "assumptions": {"cpm": fixed(30), "ctr": fixed(0.005), "new_visitor_share": fixed(0.8)}}]}
        r = self.run_cfg(cfg)["options"][0]["results"]
        self.assertBetween(r["impressions"]["p50"], 99000, 101000, "impressions")
        self.assertBetween(r["clicks"]["p50"], 470, 530, "clicks")
        self.assertBetween(r["reach"]["p50"], 43000, 43500, "reach")
        self.assertBetween(r["frequency"]["p50"], 2.29, 2.33, "frequency")
        self.assertBetween(r["new_visitors"]["p50"], 370, 430, "new visitors")
        self.assertNotIn("pipeline_value", r)
        self.assertNotIn("cost_per_mql", r)

    def test_awareness_cost_per_new_visitor_is_simulated(self):
        # Fix B9: 3,000 / about 400 new visitors = about €7.5 per new visitor, per run, with the ceiling chance.
        cfg = {"goal": "awareness", "ceiling": {"cost_per_new_visitor": 8}, "options": [{
            "id": "aw", "buying": "cpm", "budget": 3000, "days": 20, "audience_size": 50000,
            "assumptions": {"cpm": fixed(30), "ctr": fixed(0.005), "new_visitor_share": fixed(0.8)}}]}
        o = self.run_cfg(cfg)["options"][0]
        self.assertEqual(set(o["results"]["cost_per_new_visitor"]), {"p10", "p50", "p90"})
        self.assertBetween(o["results"]["cost_per_new_visitor"]["p50"], 7.0, 8.1, "cost per new visitor")
        c = o["ceiling_check"]["cost_per_new_visitor"]
        self.assertTrue(c["passes_p50"])
        self.assertGreater(c["prob_under_ceiling"], 0.5)
        part = lambda pid, budget: {"id": pid, "channel": pid, "buying": "cpm", "budget": budget, "days": 20,
                                    "audience_size": 50000, "assumptions": copy.deepcopy(cfg["options"][0]["assumptions"])}
        cfg["options"] = [{"id": "m", "kind": "paid", "mix": [part("li", 2000), part("gs", 1000)]}]
        o = self.run_cfg(cfg)["options"][0]
        self.assertIn("cost_per_new_visitor", o["results"])
        self.assertIn("cost_per_new_visitor", o["ceiling_check"])


class DailyNewVisitors(Base):
    def test_D8_daily_mode_adds_up_new_visitors(self):
        cfg = {"goal": "awareness", "options": [{
            "id": "aw", "buying": "cpm", "budget": 3000, "days": 20, "audience_size": 50000,
            "assumptions": {"cpm": fixed(30), "ctr": fixed(0.005), "new_visitor_share": fixed(0.8)}}]}
        d = self.run_cfg(cfg, daily="aw")["option"]["per_day"]
        r = self.run_cfg(cfg)["options"][0]["results"]["new_visitors"]
        self.assertEqual(len(d), 20)
        self.assertLessEqual(d[0]["new_visitors"]["p50"], d[-1]["new_visitors"]["p50"])
        self.assertBetween(d[-1]["new_visitors"]["p50"], r["p50"] - 15, r["p50"] + 15, "day 20 vs summary")
        self.assertNotIn("new_visitors", self.run_cfg(self.growth(), daily="a")["option"]["per_day"][-1])


class ChannelMix(Base):
    def mix(self):
        part = lambda pid, budget, cpc: {"id": pid, "channel": pid, "buying": "cpc", "budget": budget, "days": 30,
                                         "assumptions": {"cpc": fixed(cpc), "ctr": fixed(0.01), "click_to_lead": fixed(0.1)}}
        cfg = self.growth()
        cfg["options"] = [{"id": "m", "kind": "paid", "label": "LinkedIn + sponsored",
                           "mix": [part("linkedin", 6000, 6.0), part("sponsored", 4000, 10.0)]}]
        return cfg

    def test_parts_add_up(self):
        # 6,000 / 6 = 1,000 clicks and 4,000 / 10 = 400 clicks: 1,400 clicks, 140 leads, 70 MQL for 10,000.
        o = self.run_cfg(self.mix())["options"][0]
        r = o["results"]
        self.assertEqual(r["spend"]["p50"], 10000)
        self.assertBetween(r["clicks"]["p50"], 1360, 1440, "clicks")
        self.assertBetween(r["mql"]["p50"], 62, 78, "MQL")
        self.assertBetween(r["cost_per_mql"]["p50"], 128, 162, "cost per MQL")
        self.assertEqual([m["id"] for m in o["mix"]], ["m/linkedin", "m/sponsored"])
        self.assertEqual([m["share"] for m in o["mix"]], [0.6, 0.4])
        self.assertEqual(o["mix"][1]["results"]["spend"]["p50"], 4000)

    def test_daily_takes_a_part(self):
        d = self.run_cfg(self.mix(), daily="m/sponsored")
        self.assertEqual(d["option"]["id"], "m/sponsored")

    def test_daily_whole_mix_matches_summary(self):
        # the parts added up per run, day by day: the last day equals the summary's results
        d = self.run_cfg(self.mix(), daily="m")["option"]
        r = self.run_cfg(self.mix())["options"][0]["results"]
        self.assertEqual(d["parts"], ["m/linkedin", "m/sponsored"])
        self.assertEqual(len(d["per_day"]), 30)
        for k in ("spend", "mql", "cost_per_mql"):
            self.assertEqual(d["per_day"][-1][k]["p50"], r[k]["p50"], k)

    def staged(self):
        cfg = self.mix()
        uk = cfg["options"][0]["mix"][1]
        uk.update(days=20, start_day=11, gate={"part": "linkedin", "day": 10, "min_mql": 1})
        return cfg

    def test_staged_daily_runs_on_one_calendar(self):
        # sponsored starts on day 11 and runs 20 days: the mix lasts 30 days, day 10 has no sponsored spend
        d = self.run_cfg(self.staged(), daily="m")["option"]
        r = self.run_cfg(self.staged())["options"][0]
        self.assertEqual(len(d["per_day"]), 30)
        self.assertEqual(d["per_day"][9]["spend"]["p50"], 2000)  # 10 days x 200/day LinkedIn only
        self.assertEqual(d["per_day"][-1]["spend"]["p50"], r["results"]["spend"]["p50"])
        self.assertEqual(r["mix"][1]["start_day"], 11)

    def test_gate_holds_back_the_part(self):
        cfg = self.staged()
        cfg["options"][0]["mix"][1]["gate"]["min_mql"] = 10 ** 6  # never reached: sponsored never runs
        r = self.run_cfg(cfg)["options"][0]
        self.assertEqual(r["mix"][1]["released_share"], 0)
        self.assertEqual(r["results"]["spend"]["p50"], 6000)

    def test_gate_must_name_another_part(self):
        cfg = self.staged()
        cfg["options"][0]["mix"][1]["gate"]["part"] = "nope"
        with self.assertRaises(sim.InputError):
            self.run_cfg(cfg)

    def test_one_part_runs_an_empty_mix_is_refused(self):
        # V97: a single-channel option may be a mix with one part (it used to be refused); no parts is an error
        cfg = self.mix()
        cfg["options"][0]["mix"] = cfg["options"][0]["mix"][:1]
        o = self.run_cfg(cfg)["options"][0]
        self.assertEqual(len(o["mix"]), 1)
        self.assertEqual(o["results"]["spend"]["p50"], o["mix"][0]["results"]["spend"]["p50"])
        cfg["options"][0]["mix"] = []
        cfg["options"][0]["budget"], cfg["options"][0]["days"] = 0, 0  # a plain block with no budget either
        with self.assertRaises(sim.InputError):
            self.run_cfg(cfg)


class Distributions(Base):
    def test_lognormal_hits_p10_and_p90(self):
        import numpy as np
        a = sim.parse_range("cpc", rng_(4, 9), [])
        x = sim.sample(a, np.random.default_rng(1), 50000)
        p10, p90 = np.percentile(x, [10, 90])
        self.assertBetween(p10, 3.9, 4.1, "lognormal P10")
        self.assertBetween(p90, 8.8, 9.2, "lognormal P90")

    def test_beta_roughly_hits_p10_and_p90(self):
        import numpy as np
        a = sim.parse_range("ctr", rng_(0.004, 0.008), [])
        self.assertEqual(a["dist"], "beta")
        x = sim.sample(a, np.random.default_rng(1), 50000)
        p10, p90 = np.percentile(x, [10, 90])
        self.assertBetween(p10, 0.0038, 0.0044, "beta P10")
        self.assertBetween(p90, 0.0076, 0.0083, "beta P90")
        self.assertTrue((x >= 0).all() and (x <= 1).all())

    def test_market_factor_scales_the_range(self):
        a = sim.parse_range("cpc", {"low": 5, "high": 10, "source": "x", "us_based": True, "market_factor": 1.2}, [])
        self.assertAlmostEqual(a["low"], 6.0)
        self.assertAlmostEqual(a["high"], 12.0)


class Model(Base):
    def test_reproducible_with_fixed_seed(self):
        a = self.run_cfg(load_fixture())
        b = self.run_cfg(load_fixture())
        c = self.run_cfg(load_fixture(), seed=7)
        self.assertEqual(a["comparison"], b["comparison"])
        self.assertNotEqual(a["comparison"], c["comparison"])

    def test_diminishing_returns_past_saturation(self):
        sat = {"daily_spend": 100, "elasticity": 0.5}
        one = self.run_cfg(self.growth(budget=3000, saturation=sat))["options"][0]["results"]["clicks"]["p50"]
        two = self.run_cfg(self.growth(budget=6000, saturation=sat))["options"][0]["results"]["clicks"]["p50"]
        # Daily 100 -> 200: effective spend 100 x 2^0.5 = 141, so clicks x1.41, not x2.
        self.assertBetween(two / one, 1.33, 1.49, "clicks ratio with saturation")
        flat_one = self.run_cfg(self.growth(budget=3000))["options"][0]["results"]["clicks"]["p50"]
        flat_two = self.run_cfg(self.growth(budget=6000))["options"][0]["results"]["clicks"]["p50"]
        self.assertBetween(flat_two / flat_one, 1.9, 2.1, "clicks ratio without saturation")

    def test_fatigue_cuts_ctr_over_time(self):
        fat = {"basis": "days", "half_life": 10, "floor": 0.5}
        self.assertAlmostEqual(sim.fatigue_mult(fat, 10, None, 0), 0.75)
        fresh = self.run_cfg(self.growth())["options"][0]["results"]["clicks"]["p50"]
        tired = self.run_cfg(self.growth(fatigue=fat))["options"][0]["results"]["clicks"]["p50"]
        # Mean multiplier over days 0..29 = 0.5 + 0.5 x (1 - 0.5^3) / (30 x (1 - 0.5^0.1)) = 0.718
        self.assertBetween(tired / fresh, 0.69, 0.75, "fatigued / fresh clicks")

    def test_stop_rule_pauses_spend(self):
        rule = {"id": "never", "metric": "cpl", "op": ">", "threshold": 1, "after_day": 5, "for_days": 3,
                "action": "pause"}
        o = self.run_cfg(self.growth(stop_rules=[rule]))["options"][0]
        sr = o["stop_rules"][0]
        self.assertEqual(sr["share_triggered"], 1.0)
        self.assertEqual(sr["trigger_day"]["p50"], 7)  # days 5, 6, 7 -> fires end of day 7
        self.assertBetween(o["results"]["spend"]["p50"], 1166, 1167, "spend after pause (7 x 166.67)")

    def test_flag_rule_does_not_pause(self):
        rule = {"id": "flag", "metric": "cpl", "op": ">", "threshold": 1, "action": "flag"}
        o = self.run_cfg(self.growth(stop_rules=[rule]))["options"][0]
        self.assertEqual(o["results"]["spend"]["p50"], 5000)

    def test_sensitivity_ranks_the_widest_driver_first(self):
        cfg = self.growth()
        cfg["options"][0]["assumptions"]["cpc"] = rng_(3, 12)
        cfg["assumptions"]["lead_to_mql"] = rng_(0.48, 0.52)
        s = self.run_cfg(cfg)["options"][0]["sensitivity"]
        self.assertEqual(s["target"], "cost_per_mql")
        self.assertEqual(s["ranked"][0]["assumption"], "cpc")
        self.assertGreater(s["ranked"][0]["spearman"], 0.3)  # dearer clicks -> dearer MQL

    def test_sensitivity_reports_p50_at_each_decile(self):
        cfg = self.growth()
        cfg["options"][0]["assumptions"]["cpc"] = rng_(3, 12)
        top = self.run_cfg(cfg)["options"][0]["sensitivity"]["ranked"][0]
        self.assertGreater(top["p50_at_high"], top["p50_at_low"])  # dearer clicks -> dearer MQL
        self.assertAlmostEqual(top["p50_at_high"] - top["p50_at_low"], top["swing_p50"], delta=1)

    def test_triggers_and_ceiling(self):
        # 5,000 / 6 = 833 clicks -> 83 leads (CPL 60) -> 42 MQL (cost per MQL 120).
        cfg = self.growth()
        cfg["ceiling"] = {"cost_per_mql": 100, "cpl": 80}
        o = self.run_cfg(cfg)["options"][0]
        self.assertFalse(o["ceiling_check"]["cost_per_mql"]["passes_p50"])  # ~120 > 100
        self.assertTrue(o["ceiling_check"]["cpl"]["passes_p50"])             # ~60 < 80
        cfg["ceiling"] = {"cost_per_mql": 150}
        self.assertTrue(self.run_cfg(cfg)["options"][0]["ceiling_check"]["cost_per_mql"]["passes_p50"])
        days = {t["day"] for t in o["triggers"]}
        self.assertEqual(days, {7, 14, 15, 30})
        self.assertIn("cumulative cost_per_mql", {t["metric"] for t in o["triggers"]})
        self.assertTrue(all("if" in t and "then" in t for t in o["triggers"]))

    def test_stop_rule_on_cost_per_mql(self):
        rule = {"id": "mql-cap", "metric": "cost_per_mql", "op": ">", "threshold": 50, "after_day": 10,
                "for_days": 2, "action": "pause"}
        o = self.run_cfg(self.growth(stop_rules=[rule]))["options"][0]
        self.assertEqual(o["stop_rules"][0]["share_triggered"], 1.0)  # ~120 per MQL is always above 50
        self.assertEqual(o["stop_rules"][0]["trigger_day"]["p50"], 11)

    def test_fixture_reports_cost_per_mql_without_pipeline(self):
        out = self.run_cfg(load_fixture())
        metrics = [r["metric"] for r in out["comparison"]]
        self.assertIn("cost_per_mql", metrics)
        self.assertNotIn("pipeline_value", json.dumps(out["comparison"]))
        self.assertNotIn("pipeline_comparison", out)
        self.assertTrue(any("cost per MQL" in n for n in out["meta"]["notes"]))
        self.assertEqual(len(out["options"]), 3)
        for o in out["options"]:
            self.assertIn("cost_per_mql", o["ceiling_check"])
            self.assertIsNone(o["pipeline_view"])
            for v in o["results"].values():
                self.assertEqual({"p10", "p50", "p90"}, set(v) - {"undefined_share"})

    def test_pipeline_view_flags_unconfirmed_deal_value(self):
        cfg = self.growth(pipeline=True)
        cfg["assumptions"]["deal_value"] = rng_(40000, 90000)
        out = self.run_cfg(cfg)
        self.assertTrue(any("not revenue" in n for n in out["meta"]["notes"]))
        self.assertTrue(any("not confirmed" in w for w in out["options"][0]["warnings"]))


class ABTests(Base):
    def ab_cfg(self, lift, budget, cpm=20, ctr=0.01):
        o = {"id": "ab", "buying": "cpm", "budget": budget, "days": 30,
             "assumptions": {"cpm": fixed(cpm), "ctr": fixed(ctr), "click_to_lead": fixed(0.1)},
             "ab": {"metric": "ctr", "mde": 0.2, "lift_b": lift}}
        return {"goal": "growth", "assumptions": copy.deepcopy(GROWTH_FIXED), "options": [o]}

    def test_sample_size_matches_reference_table(self):
        # sample-size-guide.md: 1% baseline, 20% lift -> ~43,000 per variant.
        ab = self.run_cfg(self.ab_cfg(fixed(1.2), 2000))["options"][0]["ab"]
        self.assertBetween(ab["needed_per_variant"], 41000, 44000, "needed per variant")

    def test_small_volume_calls_no_winner(self):
        # 2,000 at CPM 20 = 100k impressions, 50k per variant: barely enough; 500 euros is not.
        ab = self.run_cfg(self.ab_cfg(fixed(1.2), 500))["options"][0]["ab"]
        self.assertFalse(ab["callable"])
        self.assertEqual(ab["share_winner_called"], 0)

    def test_real_lift_is_called_correctly(self):
        ab = self.run_cfg(self.ab_cfg(fixed(1.5), 6000))["options"][0]["ab"]
        self.assertTrue(ab["callable"])
        self.assertGreater(ab["share_winner_called"], 0.9)
        self.assertGreater(ab["share_called_correctly"], 0.99)

    def test_no_lift_keeps_false_winners_rare(self):
        ab = self.run_cfg(self.ab_cfg(fixed(1.0), 6000))["options"][0]["ab"]
        self.assertLess(ab["share_winner_called"], 0.07)  # alpha 0.05 across two looks

    def test_daily_mode_paths_and_events(self):
        out = self.run_cfg(load_fixture(), daily="test-linkedin")
        o = out["option"]
        self.assertEqual(out["meta"]["mode"], "daily")
        self.assertEqual(len(o["per_day"]), 30)
        self.assertEqual(set(o["paths"]), {"p10", "p50", "p90"})
        self.assertEqual(o["paths"]["p50"]["ranked_by"], "total MQL")
        mql = [o["paths"][k]["days"][-1]["cum_mql"] for k in ("p10", "p50", "p90")]
        self.assertTrue(mql[0] <= mql[1] <= mql[2])
        self.assertIn("cost_per_mql", o["per_day"][-1])
        events = [e for d in o["paths"]["p50"]["days"] for e in d["events"]]
        self.assertTrue(any("fatigue" in e for e in events))
        self.assertEqual(len(o["ab"]["share_called_by_day"]), 30)
        spend = [d["spend"]["p50"] for d in o["per_day"]]
        self.assertEqual(spend, sorted(spend))


class Validation(Base):
    def assertInputError(self, cfg, text):
        with self.assertRaises(sim.InputError) as cm:
            self.run_cfg(cfg)
        self.assertIn(text, str(cm.exception))

    def test_single_number_is_rejected(self):
        cfg = self.growth()
        cfg["options"][0]["assumptions"]["cpc"] = 6
        self.assertInputError(cfg, "not a single number")

    def test_missing_funnel_step(self):
        cfg = self.growth()
        del cfg["assumptions"]["lead_to_mql"]
        self.assertInputError(cfg, "lead_to_mql")

    def test_partial_pipeline_view_is_rejected(self):
        cfg = self.growth(pipeline=True)
        del cfg["assumptions"]["win_rate"]
        self.assertInputError(cfg, "win_rate")

    def test_rate_above_one(self):
        cfg = self.growth()
        cfg["options"][0]["assumptions"]["ctr"] = rng_(0.5, 1.5)
        self.assertInputError(cfg, "between 0 and 1")

    def test_too_few_runs(self):
        with self.assertRaises(sim.InputError):
            sim.run(FIXTURE, runs=500)

    def test_warnings_for_unsourced_and_us_values(self):
        cfg = self.growth()
        cfg["options"][0]["assumptions"]["cpc"] = {"low": 5, "high": 8, "us_based": True}
        w = " ".join(self.run_cfg(cfg)["options"][0]["warnings"])
        self.assertIn("no source", w)
        self.assertIn("US-based", w)
        self.assertIn("no saturation", w)


class CLIAndGuard(unittest.TestCase):
    OUT = os.path.join(PROJECT, "tests", "_out")

    def tearDown(self):
        shutil.rmtree(self.OUT, ignore_errors=True)

    def cli(self, *args):
        return subprocess.run([sys.executable, os.path.join(SCRIPTS, "simulate.py"), *args], cwd=ROOT, env=env(),
                              capture_output=True, text=True)

    def test_cli_writes_output(self):
        p = self.cli(FIXTURE, "--out", "tests/_out/s.json")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("cost_per_mql", p.stdout)
        with open(os.path.join(self.OUT, "s.json")) as fh:
            self.assertEqual(json.load(fh)["meta"]["runs"], 2000)

    def test_cli_refuses_out_outside_project(self):
        p = self.cli("tests/fixtures/sample-growth.json", "--out", "/tmp/x.json")
        self.assertEqual(p.returncode, 2)
        self.assertIn("inside the project", p.stderr)

    def guard(self, agent, command):
        call = {"tool_name": "Bash", "tool_input": {"command": command}, "cwd": ROOT}
        env = dict(os.environ, CLAUDE_PROJECT_DIR=ROOT)
        return subprocess.run([sys.executable, "-I", os.path.join(SCRIPTS, "guard_write.py"), agent], cwd=ROOT, env=env,
                              input=json.dumps(call), capture_output=True, text=True).returncode

    def test_guard_limits_simulate_out_path(self):
        ok = "cl-simulate runs/x/raw/08-media-plan-sim-input.json --out runs/x/raw/08-media-plan-sim.json"
        self.assertEqual(self.guard("media-planner", ok), 0)
        self.assertEqual(self.guard("strategist", "cl-simulate runs/x/raw/06-strategy-balance-input.json --balance "
                                                  "--out runs/x/raw/06-strategy-balance.json"), 0)
        self.assertEqual(self.guard("media-planner", ok.replace("08-media-plan-sim.json", "../01-competitors.json")), 2)
        self.assertEqual(self.guard("strategist", ok), 2)  # the strategist may not write 08-*
        self.assertEqual(self.guard("media-planner", "cl-simulate in.json"), 2)  # no --out
        self.assertEqual(self.guard("media-planner", ok + " > x.txt"), 2)
        self.assertEqual(self.guard("copywriter", ok), 2)  # no commands


if __name__ == "__main__":
    unittest.main()
