"""V190-V193: planning defaults, the benchmark rules, the owner learning loop and the published benchmark pages.
Nothing here adds a stop to a run or time to it."""
import csv
import io
import json
import os
import re
import shutil
import sys
import tempfile
import unittest

import _lab
from _lab import PLUGIN, REPO, SCRIPTS
import benchmarks  # noqa: E402
import check_step  # noqa: E402
import owner_loop  # noqa: E402

D = benchmarks.load()


class Defaults(unittest.TestCase):
    def test_rows_carry_tier_weak_and_sources(self):
        self.assertGreaterEqual(len(D["rows"]), 40)
        for r in D["rows"]:
            for reg in ("us", "dach"):
                x = r[reg]
                self.assertIn("weak", x)
                self.assertIn("sources_named", x)
                if not x["gap"]:
                    self.assertIn(x["tier"], ("A", "B", "C", "D"), r["metric"])
        self.assertTrue(any(r["us"]["gap"] or r["dach"]["gap"] for r in D["rows"]), "gaps are labelled")

    def test_fills_name_simulator_inputs_only(self):
        keys = {"ctr", "click_to_lead", "lead_to_mql", "cpc", "cpm", "price_per_placement", "impressions_per_placement"}
        for f in D["fills"]:
            self.assertIn(f["key"], keys)
            self.assertLessEqual(f["low"], f["high"])

    def test_V191_never_narrower_and_cautious(self):
        for f in D["fills"]:
            lo, hi = benchmarks.widened(f)
            self.assertLessEqual(lo, f["low"])
            self.assertGreaterEqual(hi, f["high"])
            self.assertGreaterEqual(hi / lo, 2.999, f)  # a wide range for every default
            if f["key"] in benchmarks.COST:
                self.assertEqual(lo, round(f["low"], 6), "a cost keeps its source's low end")
            elif not f.get("conflict"):
                self.assertEqual(hi, round(min(f["high"], 1.0), 6), "a rate keeps its source's high end")
        l2m = next(f for f in D["fills"] if f["key"] == "lead_to_mql" and f["region"] == "us")
        self.assertLessEqual(benchmarks.widened(l2m)[0], 0.19, "sources disagree: the range reaches the cautious end")


class Fill(unittest.TestCase):
    def cfg(self, src="unknown: no CPC source", currency_part="reddit"):
        return {"options": [{"id": "a", "paid": {"mix": [{"id": currency_part, "channel": currency_part, "budget": 1000,
                "assumptions": {"cpc": {"low": 1, "high": 2, "source": src}, "ctr": {"low": 0.01, "high": 0.02, "source": "04-F3"}}}]}}]}

    def test_only_unknown_inputs_are_filled_and_labelled(self):
        c = self.cfg()
        done = benchmarks.fill(c, "US", "USD")
        a = c["options"][0]["paid"]["mix"][0]["assumptions"]
        self.assertEqual(len(done), 1)
        self.assertTrue(a["cpc"]["source"].startswith("benchmark default (weak)"))
        self.assertEqual(a["ctr"]["source"], "04-F3", "run research always wins")

    def test_owner_kept_range_and_other_currency_are_left(self):
        c = self.cfg("unknown: cautious range kept at checkpoint 3 (owner)")
        self.assertEqual(benchmarks.fill(c, "US", "USD"), [])
        self.assertEqual(benchmarks.fill(self.cfg(), "US", "EUR"), [], "money only in the source's currency")
        self.assertEqual(benchmarks.fill(self.cfg(), "Japan", "USD"), [], "no defaults for a region they don't cover")

    def test_runs_before_1_2_10_are_never_filled(self):
        run = tempfile.mkdtemp()
        os.makedirs(os.path.join(run, "raw"))
        p = os.path.join(run, "raw", "08-sim-input.json")
        for ver, want in (("1.2.9", 0), ("1.2.10", 1)):
            json.dump({"plugin_version": ver, "setup": {"region": {"value": "US"}, "currency": "USD"}}, open(os.path.join(run, "state.json"), "w"))
            json.dump(self.cfg(), open(p, "w"))
            self.assertEqual(len(benchmarks.fill_file(p)), want, ver)
        shutil.rmtree(run, True)

    def test_a_default_counts_as_sourced_never_a_stop(self):
        c = self.cfg()
        benchmarks.fill(c, "US", "USD")
        self.assertFalse([m for m in check_step.unknown_problems(c, "x") if "no source" in m])


class SoftNotes(unittest.TestCase):
    def test_every_flag_note_in_the_checks_is_soft(self):
        """A note-style message the checks append must be registered soft in checks.json, or it would stop a run."""
        src = open(os.path.join(SCRIPTS, "check_step.py"), encoding="utf-8").read()
        notes = re.findall(r'"flag: ([^"%]{12,})', src)
        self.assertTrue(notes)
        for n in notes:
            self.assertEqual(check_step.classify("flag: " + n)["level"], "soft", n)

    def test_mixed_lead_bases_are_a_soft_flag(self):
        cfg = {"options": [{"id": "a", "x": "platform-counted leads", "y": "CRM-counted leads"}]}
        m = check_step.mixed_bases(cfg, "raw/08-sim-input.json")
        self.assertEqual(len(m), 1)
        self.assertEqual(check_step.classify(m[0])["level"], "soft")


class OwnerLoop(unittest.TestCase):
    def setUp(self):
        self.p = tempfile.mkdtemp()
        self.run = os.path.join(self.p, "runs", "r1")
        os.makedirs(self.run)
        json.dump({"data": {"input_checks": [{"assumption": "cpc", "quote": "CPC $3", "url": "https://example.org/a", "accessed": "2026-12-17",
                                              "result": "pass"}]}}, open(os.path.join(self.run, "08-media-plan.json"), "w"))
        open(os.path.join(self.p, "learnings.md"), "w").write("## 2026-12-17 · runs/r1 · Lesson: x\n- General rule: y\n")

    def tearDown(self):
        shutil.rmtree(self.p, True)

    def test_off_by_default_nothing_written(self):
        self.assertIsNone(owner_loop.run(self.p, self.run))
        self.assertFalse(os.path.exists(os.path.join(self.p, "candidates")))

    def test_on_saves_candidates_once_and_says_one_line(self):
        os.makedirs(os.path.join(self.p, ".claude"))
        json.dump({"learning_loop": True}, open(os.path.join(self.p, owner_loop.SETTING), "w"))
        before = open(benchmarks.DEFAULTS, encoding="utf-8").read()
        line = owner_loop.run(self.p, self.run)
        self.assertEqual(line.count("\n"), 0)
        self.assertIn("1 figure and 1 lesson", line)
        self.assertIn("0 figures and 0 lessons", owner_loop.run(self.p, self.run), "each line once")
        self.assertEqual(open(benchmarks.DEFAULTS, encoding="utf-8").read(), before, "never edits the defaults")


class Pages(unittest.TestCase):
    def test_both_pages_and_csvs_are_built_from_the_data(self):
        sys.path.insert(0, os.path.join(REPO, "tools"))
        import build_benchmarks
        w = build_benchmarks.build()
        self.assertEqual(sorted(w), ["defaults.csv", "index.html", "review.csv", "review.html"])
        rows = list(csv.reader(io.StringIO(w["review.csv"])))[1:]
        self.assertTrue(rows)
        for r in rows:
            self.assertIn(r[8], ("yes", "fixed"), "verified rows only")
            self.assertTrue(r[5].startswith("http"), "each with its source link")
        self.assertEqual(len(list(csv.reader(io.StringIO(w["defaults.csv"])))) - 1, len(D["rows"]))
        for page in ("index.html", "review.html"):
            self.assertIn("Download CSV", w[page])
        self.assertIn("build_benchmarks", open(os.path.join(REPO, "tools", "build_demo.py"), encoding="utf-8").read())

    def test_readme_links_the_pages_and_the_short_tagline(self):
        readme = open(os.path.join(REPO, "README.md"), encoding="utf-8").read()
        self.assertIn("campaign-lab/benchmarks/", readme)
        self.assertIn("benchmarks/review.html", readme)
        self.assertIn("**Simulate your campaign before you spend.**", readme)
        self.assertIn('<p class="v7-tag">Simulate your campaign before you spend.</p>',
                      open(os.path.join(PLUGIN, "dashboard", "v7-publish", "index.html"), encoding="utf-8").read())

    def test_agents_read_the_defaults_first(self):
        for a in ("market-researcher", "media-planner"):
            self.assertIn("reference/benchmark-defaults.json", open(os.path.join(PLUGIN, "agents", a + ".md"), encoding="utf-8").read())


class InputsAndCurrency(unittest.TestCase):
    """V194, V195 (owner's approved mockup, 2026-12-17)."""

    def test_inputs_are_tags_and_budget_is_just_budget(self):
        page = open(os.path.join(PLUGIN, "dashboard", "v7-publish", "index.html"), encoding="utf-8").read()
        for draw in ("v10-objective", "v10-mode", "v7-budget", "v7-audience", "v7-custom"):
            self.assertRegex(page, r'<output class="v4-val v8-g v8-tags"[^>]*data-draw="%s"' % draw)
        self.assertIn('<label class="v4-f w-budget"><span>Budget</span>', page)
        self.assertIn('<select name="run" id="run-pick"', page, "Run stays a dropdown")
        js = open(os.path.join(PLUGIN, "dashboard", "v7-publish", "v7.js"), encoding="utf-8").read()
        self.assertIn("split(/\\s+/).length <= 4", js, "pieces up to 4 words are tags")
        self.assertIn('"+" + rest.length + " more"', js, "longer pieces behind one +N more tag")  # V196: with "(…)" notes and wrapping tags
        self.assertNotRegex(js[js.index("function tagField"):js.index('dash.draw("v7-custom"')], "text-overflow|…")

    def test_step_lines_use_the_run_currency(self):
        import build_dashboard as bd
        f = {"fx_eur_usd": 1.0711, "budget_total": 25000}
        self.assertEqual(bd.in_run_currency("Cost per MQL from €467–908 (Google Search)", "USD", f),
                         "Cost per MQL from ≈$500–973 / €467–908 (Google Search)")
        self.assertEqual(bd.in_run_currency("€25,000 buys about 28 MQLs", "USD", f), "$25,000 buys about 28 MQLs")
        self.assertEqual(bd.in_run_currency("€467–908", "EUR", f), "€467–908", "a euro run keeps euros")
        self.assertEqual(bd.in_run_currency("€467–908", "USD", {}), "€467–908", "no recorded rate: left as written")


tearDownModule = _lab.clean

if __name__ == "__main__":
    unittest.main()
