"""Dashboard fixes D1-D7 (rules.md, "Dashboard fixes"): the page follows the campaign type and the chosen
option. Each test name starts with the fix it guards. Run: python3 -m unittest discover -s tests
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

import _lab  # noqa: E402
from _lab import PLUGIN, PROJECT, SCRIPTS, env  # noqa: E402,F401

SCRIPT = os.path.join(SCRIPTS, "build_dashboard.py")
PAGE = os.path.join(PLUGIN, "dashboard", "v7-publish")
KUKA = os.path.join(PROJECT, "runs", "example-kuka-linear-units")
CLAUDE = os.path.join(PROJECT, "runs", "example-claude-design")


def read(*p):
    with open(os.path.join(*p), encoding="utf-8") as f:
        return f.read()


class Built(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp()
        cls.out = {}
        for name, run in (("kuka", KUKA), ("claude", CLAUDE)):
            out = os.path.join(cls.tmp, name)
            r = subprocess.run([sys.executable, SCRIPT, run, "--out", out], capture_output=True, text=True, env=env())
            assert r.returncode == 0, r.stdout + r.stderr
            cls.out[name] = out

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def ds(self, run, name):
        d = json.load(open(os.path.join(self.out[run], name + ".json"), encoding="utf-8"))
        return d[0] if name == "front" and isinstance(d, list) else d

    def test_D1_awareness_page_has_no_mql_chart_or_floor(self):
        f = self.ds("kuka", "front")
        self.assertEqual(f["goal"], "awareness")
        self.assertIsNone(f["mql_floor"])
        self.assertFalse([r for r in self.ds("kuka", "v3_daily") if any(k.startswith("mql_") for k in r)])
        self.assertEqual(f["max_cost_per"], "new visitor")
        self.assertIsNotNone(f["new_visitors_p50"])
        self.assertIsNotNone(f["reach_p50"])
        # a lead-gen page keeps its MQL panel and floor
        self.assertEqual(self.ds("claude", "front")["mql_floor"], 30)
        self.assertTrue(any("mql_p50" in r for r in self.ds("claude", "v3_daily")))

    def test_D2_awareness_shows_the_simulated_chance(self):
        f = self.ds("kuka", "front")
        self.assertEqual(f["prob_under_ceiling_pct"], 52)
        self.assertEqual(f["cost_per_new_visitor_p50"], 11.76)  # simulated, not spend / P50 visitors
        js = read(PAGE, "v7.js")
        self.assertNotIn("none for awareness", js)
        self.assertIn("' per ' + esc(f.max_cost_per || \"MQL\")", js)

    def test_D3_labels_and_card_follow_the_chosen_option(self):
        f = self.ds("kuka", "front")
        self.assertEqual(f["channels"], ["LinkedIn", "Google"])
        self.assertEqual(f["formats"], ["Single image ads (LinkedIn)", "Search ads (Google)"])  # V160: each next to its channel
        chosen = [o for o in self.ds("kuka", "v3_options") if o["chosen"]][0]
        self.assertNotIn("Sponsored", chosen["short"])
        self.assertEqual(self.ds("claude", "front")["channels"], ["Google", "LinkedIn", "SEO"])  # V53: every channel the option runs

    def test_D7_awareness_rail_names_no_mql(self):
        for r in self.ds("kuka", "rail"):
            for k in ("found", "suggest"):
                self.assertNotRegex(str(r.get(k) or ""), r"\bMQLs?\b", (r.get("key"), k))


    def test_D8_awareness_day_chart_has_new_visitors(self):
        last = self.ds("kuka", "v3_daily")[-1]
        self.assertEqual((last["new_visitors_p10"], last["new_visitors_p50"], last["new_visitors_p90"]), (1683, 2552, 3901))
        self.assertNotIn("new_visitors_p50", self.ds("claude", "v3_daily")[-1])
        v4 = read(PAGE, "v4.js")
        self.assertIn('last.new_visitors_p50 != null ? "new_visitors"', v4)
        self.assertIn("Money spent and new visitors, added up day by day.", read(PAGE, "index.html"))

    def test_D9_every_option_has_its_chance(self):
        for run in ("kuka", "claude"):
            for o in self.ds(run, "v3_options"):
                self.assertIsNotNone(o["under_pct"], (run, o["key"]))

    def test_D10_cheaper_option_has_a_reason(self):
        opts = self.ds("kuka", "v3_options")
        pick = [o for o in opts if o["chosen"]][0]
        cheaper = [o for o in opts if o["p50"] < pick["p50"]]
        self.assertTrue(cheaper)
        for o in cheaper:
            self.assertTrue(o.get("why_not_picked"), o["key"])


class BuildFails(unittest.TestCase):
    """D9 and D10 stop the build when the reason or the chance is missing."""

    def copy(self):
        run = os.path.join(PROJECT, "runs", "_test-dash-%d-%s" % (os.getpid(), self._testMethodName[-12:]))
        shutil.copytree(KUKA, run)
        return run, run  # a run sits directly under runs/, so the builder finds the project

    def build(self, run):
        out = tempfile.mkdtemp()
        try:
            return subprocess.run([sys.executable, SCRIPT, run, "--out", out], capture_output=True, text=True, env=env())
        finally:
            shutil.rmtree(out, ignore_errors=True)

    def edit(self, path, fn):
        d = json.load(open(path, encoding="utf-8"))
        fn(d)
        json.dump(d, open(path, "w", encoding="utf-8"))

    def test_D10_build_fails_without_the_reason(self):
        tmp, run = self.copy()
        try:
            self.edit(os.path.join(run, "10-recommendation.json"), lambda d: d["data"].pop("cheaper_options"))
            r = self.build(run)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("cheaper than the pick", r.stdout)
        finally:
            shutil.rmtree(tmp)

    def test_D9_build_fails_without_the_chance(self):
        tmp, run = self.copy()
        try:
            def drop(d):
                for o in d["data"]["options"]:
                    if o["id"] == "B":
                        o.pop("prob_under_ceiling", None)
            self.edit(os.path.join(run, "08-simulation.json"), drop)
            r = self.build(run)
            self.assertEqual(r.returncode, 0, r.stdout)  # raw ceiling_check fills it
            self.edit(os.path.join(run, "raw", "08-sim-output.json"),
                      lambda d: [o.pop("ceiling_check", None) for o in d["options"] if o["id"] == "B"])
            r = self.build(run)
            self.assertEqual(r.returncode, 1, r.stdout)
            self.assertIn("no chance under the ceiling", r.stdout)
        finally:
            shutil.rmtree(tmp)


CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OLD_CSS = ".v6-timeline .v3-tl { flex: 1 1 0; min-height: 200px; height: auto; }"  # the pre-D11 "fill the free height"


class LayoutShift(unittest.TestCase):
    """D11: the page never moves after it shows; the build check fails if it does."""

    def test_D11_css_and_reveal(self):
        html, js = read(PAGE, "index.html"), read(PAGE, "v7.js")
        self.assertIn(".v6-timeline .v3-tl { flex: 0 0 auto; height: 200px; min-height: 0; }", html)
        self.assertNotIn("flex: 1 1 0; min-height: 200px", html)
        self.assertIn('<main class="cl-main v3 v4 page-loading">', html)
        self.assertIn("document.fonts.ready", js)
        self.assertIn("the layout shifts after load", read(PAGE, "overlap.py"))

    @unittest.skipUnless(os.path.exists(CHROME), "needs Chrome")
    def test_D11_check_fails_when_the_layout_shifts(self):
        sys.path.insert(0, PAGE)
        import overlap  # noqa: E402
        tmp = tempfile.mkdtemp()
        try:
            # A light build (the page only): this test measures the fixed and the broken page itself, 2 Chrome loads
            r = _lab.build()
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            page = read(PROJECT, "dashboard", "preview.html")
            watch = lambda p: p.replace("<head>", "<head>" + overlap.WATCH, 1).replace("</body>", overlap.PROBE, 1)
            good, path = os.path.join(tmp, "good.html"), os.path.join(tmp, "p.html")
            with open(good, "w", encoding="utf-8") as f:
                f.write(watch(page))
            self.assertIsNone(overlap.measure(good, "example", 1456, 835))  # the fixed page never moves
            bad = page.replace("cl-main v3 v4 page-loading", "cl-main v3 v4").replace("</style>", OLD_CSS + "</style>", 1)
            with open(path, "w", encoding="utf-8") as f:
                f.write(watch(bad))
            msg = overlap.measure(path, "example", 1456, 835)
            self.assertIsNotNone(msg)
            self.assertIn("the layout shifts after load", msg)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


class PageCode(unittest.TestCase):
    def test_D4_option_labels_one_line_and_size_checked(self):
        v4 = read(PAGE, "v4.js")
        aw = v4[v4.index("function awarenessOptions"):]
        aw = aw[:aw.index("\n  }\n")]
        self.assertIn("kv(o.short + (on ? \" ✓\" : \"\"), money(o.p50)", aw)  # L1: one .cl-kv row, "…" and the full name on hover
        self.assertIn('if (one) l.title = label;', v4)
        ov = read(PAGE, "overlap.py")
        self.assertIn("(1456, 835)", ov)
        self.assertIn("label_clash", ov)

    @unittest.skipUnless(shutil.which("node"), "needs node")
    def test_D5_money_under_20_keeps_one_decimal(self):
        # V159: the one formatter (app.js window.clMoney), in the run's currency; € when a run has none
        src = read(PAGE, "app.js")
        sign = re.search(r"var SIGN = \{[^}]*\};", src).group(0)
        fns = re.search(r"window\.clSign = .*?\n  window\.clMoney = function \(v, cur, short\) \{.*?\n  \};", src, re.S).group(0)
        js = "var window = {};\n" + sign + "\n" + fns + "\nvar m = window.clMoney;\nconsole.log([m(11.76), m(12), m(341), m(22500), m(341, 'USD'), m(25000, 'USD', true)].join('|'))"
        out = subprocess.run(["node", "-e", js], capture_output=True, text=True).stdout.strip()
        self.assertEqual(out, "€11.8|€12|€341|€22,500|$341|$25k")

    def test_D6_plugin_footer(self):
        js = read(PAGE, "v7.js")
        self.assertIn("During a run, Claude Code pauses at checkpoints. Reply Approve or type your changes.", js)
        self.assertNotIn("choose Other and type it", js + read(PAGE, "index.html"))

    def test_D7_build_check_fails_on_mql_in_awareness_pages(self):
        ov = read(PAGE, "overlap.py")
        self.assertIn("def awareness_runs", ov)
        self.assertIn("an awareness page shows MQL", ov)

    def test_D_rules_exist(self):
        rules = read(PLUGIN, "reference", "rules.md")
        for fix in ("D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8", "D9", "D10", "D11"):
            self.assertRegex(rules, r"\*\*%s\." % fix, fix)


if __name__ == "__main__":
    unittest.main()
