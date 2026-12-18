"""V182: every run has one results file the page's key metrics read (front.results, or the run's 10-results.json).

Builds every shipped example and fails when a chosen metric is blank, a money figure carries another currency than the
run's, or a label contradicts its number (an estimate without its basis, a range out of order, a confidence sentence
that does not say the chance and the ceiling shown).
"""
import glob
import json
import os
import re
import shutil
import tempfile
import unittest

import _lab
from _lab import PROJECT
import build_dashboard  # noqa: E402

SIGN = {"EUR": "€", "USD": "$", "GBP": "£"}


def files(runs):
    import hashlib
    return {p: hashlib.sha256(open(p, "rb").read()).hexdigest() for r in runs for d, _, fs in os.walk(r)
            if "/dashboard" not in d for f in fs for p in [os.path.join(d, f)]}


def built(run):
    out = tempfile.mkdtemp()
    try:
        build_dashboard.build(run, os.path.join(out, "d"))
        return json.load(open(os.path.join(out, "d", "front.json"), encoding="utf-8"))[0]
    finally:
        shutil.rmtree(out, True)


class ResultsFile(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.runs = sorted(glob.glob(os.path.join(PROJECT, "runs", "example-*")))
        cls.files_before = files(cls.runs)
        cls.fronts = {os.path.basename(r): built(r) for r in cls.runs}

    def test_a_build_never_changes_a_run(self):
        """V186: the step checks' own fixes (join, widening) never run inside a dashboard build."""
        self.assertEqual(files(self.runs), self.files_before)

    def test_every_example_is_built(self):
        self.assertGreaterEqual(len(self.runs), 5)

    def test_every_chosen_metric_has_a_value_or_says_why(self):
        for name, f in self.fronts.items():
            res = f.get("results") or {}
            self.assertEqual(res.get("schema"), build_dashboard.RESULTS_SCHEMA, name)
            keys = {m["key"] for m in res["metrics"]}
            self.assertEqual(len(keys), len(res["metrics"]), "%s: a metric shown twice" % name)
            for k in f.get("key_metrics") or []:
                self.assertIn(str(k).lower(), keys, "%s: %s has no results row" % (name, k))
            for m in res["metrics"]:
                if m["status"] == "none":
                    self.assertTrue(m.get("basis"), "%s: %s is blank with no reason" % (name, m["key"]))
                    own = re.sub(r"[^a-z0-9]+", "_", m["key"])
                    self.assertIsNone(f.get(own + "_p50"), "%s: %s has a value the results leave out" % (name, m["key"]))
                else:
                    self.assertIsNotNone(m["p50"], "%s: %s" % (name, m["key"]))

    def test_currency_is_the_runs(self):
        for name, f in self.fronts.items():
            res = f["results"]
            self.assertEqual(res["currency"], f.get("currency") or "EUR", name)
            for m in res["metrics"]:
                self.assertEqual(m["currency"], res["currency"] if m["unit"] == "money" else None, "%s: %s" % (name, m["key"]))
            if res.get("confidence") and res.get("ceiling") is not None:
                self.assertIn(SIGN.get(res["currency"], res["currency"]), res["confidence"], name)

    def test_labels_match_their_numbers(self):
        for name, f in self.fronts.items():
            res = f["results"]
            for m in res["metrics"]:
                if m["status"] == "estimate":
                    self.assertTrue(m.get("basis"), "%s: %s estimate without its basis" % (name, m["key"]))
                if m["status"] == "simulated":
                    self.assertFalse(m.get("basis"), "%s: %s simulated but labelled" % (name, m["key"]))
                vals = [m[q] for q in ("p10", "p50", "p90") if m[q] is not None]
                if len(vals) == 3 and not m["key"].startswith("cost"):
                    self.assertLessEqual(vals[0], vals[1], "%s: %s" % (name, m["key"]))
                    self.assertLessEqual(vals[1], vals[2], "%s: %s" % (name, m["key"]))
                if m["unit"] == "percent" and m["p50"] is not None:
                    self.assertTrue(0 <= m["p50"] <= 100, "%s: %s" % (name, m["key"]))
            if res.get("chance_pct") is not None and res.get("ceiling") is not None:
                c = res["confidence"]
                self.assertTrue(c.startswith("%d%% chance of staying under " % res["chance_pct"]), "%s: %s" % (name, c))
                self.assertIn("{:,}".format(int(res["ceiling"])) if float(res["ceiling"]).is_integer() else str(res["ceiling"]), c, name)
                self.assertNotRegex(c, r"(?i)won.t be hit", name)

    def test_notes_are_plain_english(self):
        """V182: no file names, section refs or markers ([NEED, inputs.md, "script limit") in the card's Notes."""
        for name, f in self.fronts.items():
            for item in f.get("card_notes") or []:
                self.assertNotRegex(item, build_dashboard.NOTE_MARKERS, name)
                self.assertNotRegex(item, r"\[|\]|\.md\b|§|script limit|\(pick\)", name)
                self.assertLessEqual(len(item), 112, name)
        js = open(os.path.join(_lab.PLUGIN, "dashboard", "v7-publish", "v7.js"), encoding="utf-8").read()
        self.assertIn('dash.draw("v11-notes"', js)  # V196: the notes are behind the Notes pill

    def test_notes_clean_internal_markers(self):
        n = build_dashboard.plain_note("Consent text and privacy URL still not found (inputs.md §5); the landing form carries [NEED: url]")
        self.assertEqual(n, "Consent text and privacy URL still not found")
        self.assertEqual(build_dashboard.plain_note("Combined cost not simulated (script limit)"), "Combined cost not simulated")

    def test_the_page_reads_only_the_results_file(self):
        js = open(os.path.join(_lab.PLUGIN, "dashboard", "v7-publish", "v7.js"), encoding="utf-8").read()
        cells = js[js.index('dash.draw("v7-metrics"'):js.index('dash.draw("v7-metric",')]
        self.assertIn("R.metrics", cells)
        self.assertNotRegex(cells, r"f\.(mql|reach|share_of_voice|cost_per_mql)_p50")

    def test_the_final_step_writes_it_and_never_stops(self):
        import sim_files
        msg = sim_files.write_results(os.path.join(PROJECT, "runs", "no-such-run"))
        self.assertIn("not written", msg)

    def test_no_bare_same_budget_label(self):
        lab = re.compile(r"(?i)^same (budget|mix|channels?)$")
        for r in self.runs:
            out = tempfile.mkdtemp()
            try:
                build_dashboard.build(r, os.path.join(out, "d"))
                chans = (json.load(open(os.path.join(r, "06-strategy.json"), encoding="utf-8")).get("data") or {}).get("channels") or []
                ids = [build_dashboard.channel_slug(c) for c in chans if isinstance(c, str) and build_dashboard.channel_slug(c) != c]
                for o in json.load(open(os.path.join(out, "d", "v3_options.json"), encoding="utf-8")):
                    self.assertFalse(lab.match(o["short"]), o["short"])
                    for i in ids:  # V182: channel names as in the plan, never their ids
                        self.assertNotRegex(o["short"], r"(?<![\w-])%s(?![\w-])" % re.escape(i), o["short"])
            finally:
                shutil.rmtree(out, True)
        self.assertEqual(build_dashboard.plan_names("tldr-ai $12,500 / reddit $7,500", ["TLDR AI", "Reddit"]),
                         "TLDR AI $12,500 + Reddit $7,500")


tearDownModule = _lab.clean

if __name__ == "__main__":
    unittest.main()
