"""The simulation focus (V97-V100, X5): ranges as balance levers, a one-part mix, the short stdout summary, results per
channel and the floor flag in the balance, --limits, and the simulation files of new runs (the paid result first,
options that differ, JSON only)."""
import json
import os
import shutil
import subprocess
import tempfile
import unittest

from _lab import PLUGIN, PROJECT, env
from _lab import clean as tearDownModule  # noqa: E402,F401 (its test runs leave the shared project)
import simulate as sim  # noqa: E402
import sim_files  # noqa: E402

EX = os.path.join(PLUGIN, "example", "runs")
CLI = os.path.join(PLUGIN, "bin", "cl-simulate")
RUNS = 1000
_CACHE = {}


def sim_input(run, pick=None, **extra):
    d = json.load(open(os.path.join(EX, run, "raw", "08-sim-input.json"), encoding="utf-8"))
    if pick:
        d["options"] = [o for o in d["options"] if o["id"] == pick]
    d.update(extra)
    path = os.path.join(PROJECT, "runs", "focus-%d.json" % len(_CACHE.setdefault("files", [])))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(d, open(path, "w", encoding="utf-8"))
    _CACHE["files"].append(path)
    return path


def kuka(capacity):
    return sim_input("example-kuka-linear-units", "C", balance={
        "option": "C", "locks": {"budget": True, "target": False, "days": False},
        "capacity": {"google": dict(capacity, source="04-market")}})


def perplexity_balance(**b):
    return sim_input("example-perplexity-search-api", "tldr-weighted", balance=dict(
        {"option": "tldr-weighted", "locks": {"budget": True, "target": False, "days": True}}, **b))


def cached_balance(key, path_fn):
    if key not in _CACHE:
        _CACHE[key] = sim.run_balance(path_fn(), runs=RUNS)
    return _CACHE[key]


class Ranges(unittest.TestCase):
    """V97: a capacity (or other lever number) may be {low, high}; the balance caps with the low end."""

    def test_the_challenger_crash_input_runs(self):
        cap = {"tldr-ai": {"spend": {"low": 11128, "high": 21996}, "days": 30, "source": "04-market"}}
        r = sim.run_balance(perplexity_balance(capacity=cap), runs=RUNS)
        tldr = next(p for p in r["pick"]["parts"] if p["part"] == "tldr-ai")
        self.assertLessEqual(tldr["budget"], 11128 * r["pick"]["days"] / 30 + 1, "capped with the low end")
        self.assertEqual(tldr["capacity"], round(11128 * r["pick"]["days"] / 30))
        self.assertEqual(tldr["capacity_range"], {"low": round(11128 * r["pick"]["days"] / 30),
                                                  "high": round(21996 * r["pick"]["days"] / 30)})

    def test_a_range_balances_as_its_low_end(self):
        number = cached_balance("kuka-number", lambda: kuka({"spend": 4500, "days": 56}))
        rng = cached_balance("kuka-range", lambda: kuka({"spend": {"low": 4500, "high": 9000}, "days": {"low": 40, "high": 56}}))
        for k in ("budget", "days", "chance", "volume"):
            self.assertEqual(rng["pick"][k], number["pick"][k], k)
        self.assertEqual([p["share"] for p in rng["pick"]["parts"]], [p["share"] for p in number["pick"]["parts"]])
        self.assertNotIn("capacity_range", next(p for p in number["pick"]["parts"] if p["part"] == "google"))

    def test_days_limits_and_floor_take_ranges(self):
        raw, opt, b, *_ = sim.balance_input(perplexity_balance(days={"min": {"low": 30, "high": 42}, "max": {"low": 60, "high": 90}},
                                                              floor={"min_conversions": {"low": 10, "high": 20}}))
        self.assertEqual((b["days"]["min"], b["days"]["max"], b["_floor"]), (42, 60, 20))

    def test_a_bad_lever_is_an_input_error(self):
        for cap in ({"spend": "a lot"}, {"spend": {"low": 9, "high": 1}}):
            with self.subTest(cap=cap), self.assertRaises(sim.InputError):
                sim.balance_input(kuka(cap))

    def test_one_part_mix_balances_and_runs(self):
        d = json.load(open(os.path.join(EX, "example-perplexity-search-api", "raw", "08-sim-input.json"), encoding="utf-8"))
        one = next(o for o in d["options"] if o["id"] == "tldr-only")
        plain = {k: v for k, v in one.items() if k not in ("id", "label", "kind")}
        as_mix = {"id": "one", "kind": "paid", "label": "TLDR only, as a mix", "mix": [dict(plain, id="tldr-ai")]}
        path = sim_input("example-perplexity-search-api", "tldr-only", balance={
            "option": "one", "locks": {"budget": True, "target": False, "days": True}})
        cfg = json.load(open(path))
        cfg["options"] = [one, as_mix]
        json.dump(cfg, open(path, "w"))
        out = sim.run(path, runs=RUNS)
        self.assertEqual([o["id"] for o in out["options"]], ["tldr-only", "one"])
        r = sim.run_balance(path, runs=RUNS)
        self.assertEqual([p["part"] for p in r["pick"]["parts"]], ["tldr-ai"])
        self.assertIsNotNone(r["pick"]["parts"][0]["results_p50"])


class Summary(unittest.TestCase):
    """X5: a short summary on stdout after a run, and again from the output file with --summary."""

    def run_cli(self, *args):
        r = subprocess.run([CLI] + list(args), env=env(), capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r.stdout

    def test_summary_after_a_run_and_from_the_file(self):
        for ex, n in (("example-claude-design", 3), ("example-kuka-linear-units", 3), ("example-perplexity-search-api", 2)):
            with self.subTest(run=ex):
                out = os.path.join(PROJECT, "runs", "focus-summary", ex + ".json")
                text = self.run_cli(sim_input(ex), "--out", out, "--runs", str(RUNS))
                lines = text.strip().splitlines()
                self.assertLess(len(lines), 60)
                self.assertEqual(sum(1 for x in lines if x.startswith("[")), n)
                for want in ("chance under", "target_at_70", "spend P50", "top sensitivities", "P10", "P90"):
                    self.assertIn(want, text)
                again = self.run_cli("--summary", out).strip().splitlines()
                self.assertEqual(again, lines[:-1], "the same summary, without the written: line")
                if ex == "example-perplexity-search-api":
                    self.assertIn("  channel tldr-ai: mql P50", text)
                    self.assertIn("cost_per_mql P50", text)
                if ex == "example-claude-design":
                    self.assertIn("paid part (the result)", text)
                    self.assertIn("combined paid + organic (organic forecast", text)

    def test_balance_summary_from_the_file(self):
        out = os.path.join(PROJECT, "runs", "focus-summary", "balance.json")
        text = self.run_cli(perplexity_balance(), "--balance", "--out", out, "--runs", str(RUNS))
        self.assertIn("choices:", text)
        self.assertIn("flag: ", text)
        self.assertEqual(self.run_cli("--summary", out).strip().splitlines(), text.strip().splitlines()[:-1])

    def test_limits(self):
        text = self.run_cli("--limits")
        for want in ("1 to 3", '{"low", "high"}', 'a "mix" with one part', "locks {budget, target, days}", "floor"):
            self.assertIn(want, text)
        self.assertLess(len(text.splitlines()), 40)


class FloorFlag(unittest.TestCase):
    """V98: results per channel in the balance, and a plain flag for a channel under the floor."""

    def test_results_per_channel_and_the_flag(self):
        r = cached_balance("perplexity", perplexity_balance)
        for plan in [r["pick"]] + r["alternatives"]:
            for p in plan["parts"]:
                self.assertEqual(p["results_metric"], "mql")
                self.assertIn("results_p50", p)
                self.assertEqual(p["under_floor"], p["results_p50"] is None or p["results_p50"] < 15)
        under = [p for p in r["pick"]["parts"] if p["under_floor"]]
        self.assertTrue(under, "EthicalAds buys only a few MQLs at its share")
        self.assertEqual(r["floor"], 15)
        self.assertEqual(len(r["flags"]), sum(p["under_floor"] for pl in [r["pick"]] + r["alternatives"] for p in pl["parts"]))
        p = under[0]
        line = next(f for f in r["flags"] if f.startswith(p["channel"]))
        self.assertIn("%d%% (€%s) buys about %d MQLs; under the 15 needed to judge it. Drop it or keep it as a probe."
                      % (round(100 * p["share"]), "{:,}".format(p["budget"]), round(p["results_p50"])), line)

    def test_the_floor_comes_from_the_input(self):
        r = sim.run_balance(perplexity_balance(floor={"min_conversions": 1}), runs=RUNS)
        self.assertEqual(r["floor"], 1)
        self.assertEqual(r["flags"], [])


def new_run(ex, name, version):
    run = os.path.join(PROJECT, "runs", name)
    if os.path.exists(run):
        shutil.rmtree(run)
    shutil.copytree(os.path.join(PROJECT, "runs", ex), run)
    for f in ("08-simulation.md", "09-monitor.md"):
        if os.path.exists(os.path.join(run, f)):
            os.remove(os.path.join(run, f))
    st = json.load(open(os.path.join(run, "state.json"), encoding="utf-8"))
    st.pop("example", None)
    st.update(run="runs/" + name, name=name, plugin_version=version)
    json.dump(st, open(os.path.join(run, "state.json"), "w"), indent=1)
    return run


NEW = "1.2.0-dev.4"


class SimFilesNewRuns(unittest.TestCase):
    """V99, V100 and JSON only, for runs made with 1.2.0-dev.4 or later; older runs keep today's files."""

    def files(self, ex, chosen, version=NEW):
        key = (ex, version)
        if key not in _CACHE:
            run = new_run(ex, "2026-12-04-focus-%s-%s" % (ex.split("-")[1], version.replace(".", "")), version)
            _CACHE[key] = (run,) + sim_files.run_files(run, chosen, runs=RUNS)
        return _CACHE[key]

    def test_V99_the_paid_part_is_the_result(self):
        run, sim_doc, _ = self.files("example-claude-design", "strategy-organic")
        raw = next(o for o in json.load(open(os.path.join(run, "raw", "08-sim-output.json")))["options"]
                   if o["id"] == "strategy-organic")
        paid = raw["parts"]["paid"]
        row = next(o for o in sim_doc["data"]["options"] if o["chosen"])
        self.assertEqual(row["results"]["cost_per_mql"], paid["results"]["cost_per_mql"])
        self.assertEqual(row["prob_under_ceiling"], paid["ceiling_check"]["cost_per_mql"]["prob_under_ceiling"])
        self.assertEqual(row["target_at_70"], paid["ceiling_check"]["cost_per_mql"]["target_at_70"])
        self.assertEqual(sim_doc["key_numbers"]["cost_per_mql"]["p50"], paid["results"]["cost_per_mql"]["p50"])
        self.assertEqual(row["combined"]["results"]["cost_per_mql"], raw["results"]["cost_per_mql"])
        self.assertEqual(row["combined"]["prob_under_ceiling"], raw["ceiling_check"]["cost_per_mql"]["prob_under_ceiling"])
        self.assertIn("not confirmed", row["combined"]["label"])
        self.assertEqual(row["organic"]["label"], "Organic forecast, 12 months, not confirmed")
        self.assertEqual(row["organic"]["results"]["mql"], raw["parts"]["organic"]["results"]["mql"])
        self.assertIn("(paid part)", sim_doc["summary"][0])
        self.assertIn("%d%% chance" % round(100 * row["prob_under_ceiling"]), sim_doc["headline"])

    def test_V100_options_that_do_not_differ_show_once(self):
        _, sim_doc, mon_doc = self.files("example-kuka-linear-units", "C")
        self.assertEqual([o["id"] for o in sim_doc["data"]["options"]], ["C"])
        self.assertEqual(len(sim_doc["data"]["flags"]), 2)
        self.assertTrue(all(f.startswith("Options C and ") and f.endswith("showing one (C).") for f in sim_doc["data"]["flags"]))
        self.assertEqual([o["id"] for o in mon_doc["data"]["options"]], ["C"])
        _, other, _ = self.files("example-perplexity-search-api", "tldr-weighted")  # different channel sets: both stay
        self.assertEqual(len(other["data"]["options"]), 2)
        self.assertEqual(other["data"]["flags"], [])
        a = {"_channels": {"x"}, "budget": 10000, "days": 30}
        self.assertFalse(sim_files.differs(a, dict(a, budget=11900, days=37)))
        self.assertTrue(sim_files.differs(a, dict(a, budget=12000)))
        self.assertTrue(sim_files.differs(a, dict(a, days=38)))
        self.assertTrue(sim_files.differs(a, dict(a, _channels={"x", "y"})))

    def test_json_only_and_small(self):
        for ex, chosen in (("example-claude-design", "strategy-organic"), ("example-kuka-linear-units", "C"),
                           ("example-perplexity-search-api", "tldr-weighted")):
            with self.subTest(run=ex):
                run, sim_doc, mon_doc = self.files(ex, chosen)
                for step in ("08-simulation", "09-monitor"):
                    self.assertFalse(os.path.exists(os.path.join(run, step + ".md")))
                    self.assertTrue(os.path.exists(os.path.join(run, step + ".evidence.json")))
                    self.assertNotIn("report", json.load(open(os.path.join(run, step + ".json"))))
                    # about 6 KB; three mixed options with organic forecasts are the largest case
                    self.assertLess(os.path.getsize(os.path.join(run, step + ".json")), 10000, step)
                self.assertTrue(os.path.exists(os.path.join(run, sim_doc["data"]["detail"])))
                self.assertTrue(os.path.exists(os.path.join(run, mon_doc["data"]["detail"])))

    def test_old_runs_keep_their_files(self):
        run, sim_doc, mon_doc = self.files("example-perplexity-search-api", "tldr-weighted", "1.1.0-dev.5")
        for step in ("08-simulation", "09-monitor"):
            self.assertTrue(os.path.exists(os.path.join(run, step + ".md")))
        self.assertEqual(sim_doc["report"], "runs/%s/08-simulation.md" % os.path.basename(run))
        self.assertNotIn("flags", sim_doc["data"])
        self.assertNotIn("detail", sim_doc["data"])
        stored = json.load(open(os.path.join(EX, "example-perplexity-search-api", "08-simulation.json")))["data"]
        self.assertEqual([o["id"] for o in sim_doc["data"]["options"]], [o["id"] for o in stored["options"]])


class CodeNumbers(unittest.TestCase):
    """E7, X3 and the currency fix, for runs from 1.2.0-dev.7: labels that name amounts come from the mix, organic sits on
    its own line after the paid result, sensitivity is in the run's currency, the recommendation's numbers are drafted."""

    def test_E7_label_amounts_from_the_mix_and_the_unit_from_the_currency(self):
        run = new_run("example-perplexity-search-api", "2026-12-06-code-numbers", "1.2.0-dev.7")
        p = os.path.join(run, "raw", "08-sim-input.json")
        d = json.load(open(p, encoding="utf-8"))
        d["currency"] = "USD"
        d["options"][0]["label"] = "Approved: TLDR AI $9,999 / EthicalAds $1"  # typed before a reallocation
        json.dump(d, open(p, "w", encoding="utf-8"))
        mp = json.load(open(os.path.join(run, "08-media-plan.json"), encoding="utf-8"))
        for o in mp["data"].get("options") or []:
            o.pop("name", None)  # the label comes from the input
        json.dump(mp, open(os.path.join(run, "08-media-plan.json"), "w", encoding="utf-8"))
        sim_doc, _ = sim_files.run_files(run, "tldr-weighted", runs=RUNS)
        row = next(o for o in sim_doc["data"]["options"] if o["chosen"])
        self.assertEqual(row["label"], "Approved: TLDR AI $16,000 / EthicalAds $4,000")
        self.assertTrue(sim_doc["summary"][0].startswith("Approved: TLDR AI $16,000 / EthicalAds $4,000 ("))
        self.assertTrue(sim_doc["data"]["sensitivity"])
        self.assertTrue(all(x["unit"] in ("USD", "count") for x in sim_doc["data"]["sensitivity"]))
        self.assertIn("USD", [x["unit"] for x in sim_doc["data"]["sensitivity"]])
        self.assertEqual(sim_files.mix_label("Plan: Google $5", {"kind": "paid", "mix": [{"id": "x", "budget": 7}]}, "USD"),
                         "Plan: x $7")
        self.assertEqual(sim_files.mix_label("No amounts here", {"kind": "paid", "budget": 7}, "USD"), "No amounts here")

    def test_E7_organic_on_its_own_line_and_X3_the_recommendation_draft(self):
        run = new_run("example-claude-design", "2026-12-06-code-numbers-mixed", "1.2.0-dev.7")
        sim_doc, _ = sim_files.run_files(run, "strategy-organic", runs=RUNS)
        self.assertIn("(paid part, ", sim_doc["summary"][0])
        self.assertTrue(sim_doc["summary"][1].startswith("Organic: 12-month forecast, not confirmed: about "))
        os.remove(os.path.join(run, "10-recommendation.json"))
        doc = sim_files.draft_recommendation(run)
        row = next(o for o in sim_doc["data"]["options"] if o["chosen"])
        d = doc["data"]
        self.assertEqual(d["option"], "strategy-organic")
        self.assertEqual(d["expected"]["mqls"]["p50"], row["results"]["mql"]["p50"])
        self.assertEqual(d["expected"]["cost_per_mql"], {k: row["results"]["cost_per_mql"][k] for k in ("p10", "p50", "p90")})
        self.assertEqual(d["deal_breakeven"], row["deal_breakeven"])
        self.assertTrue(d["top_sensitivities"] and d["to_confirm"])
        self.assertTrue(all(":" in x for x in d["to_confirm"]))
        self.assertLessEqual(len(doc["headline"]), 140)
        doc["data"]["story"] = {"kept": True}
        json.dump(doc, open(os.path.join(run, "10-recommendation.json"), "w"))
        self.assertEqual(sim_files.draft_recommendation(run)["data"]["story"], {"kept": True})  # the coordinator's story stays


if __name__ == "__main__":
    unittest.main()
