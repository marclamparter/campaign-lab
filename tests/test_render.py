"""A step's readable report made from its JSON and evidence (scripts/render.py), and a run from 1.2.0-dev.4 on, whose agents
write no .md: the builder renders every report and shows the run's machine time from timing.json (V93).
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _lab  # noqa: E402
import build_dashboard as bd  # noqa: E402
import render  # noqa: E402

DOC = {
    "schema": "campaign-lab/step@2", "step": "04-market", "agent": "market-researcher", "mode": "paid",
    "written": "2026-12-04T10:00:00+01:00", "status": "partial", "headline": "LinkedIn costs €160–€551 per MQL.",
    "summary": ["LinkedIn is the dearest channel.", "Search is cheaper but thin."],
    "key_findings": [{"id": "04-F1", "text": "LinkedIn CPC runs €6–€9 in DACH.", "label": "observed"}],
    "key_numbers": {"linkedin_cpc": {"low": 6, "high": 9, "unit": "EUR", "source": "S1", "type": "observed"}},
    "decisions": [{"id": "04-D1", "decision": "Use the DACH range.", "why": "The only region with a dated source.",
                   "based_on": ["04-F1", "S1"], "alternatives": ["EU average"]}],
    "data": {"channels": [{"name": "LinkedIn", "cpc": {"low": 6, "high": 9}, "notes": ["dated", "DACH"]},
                          {"name": "Google", "cpc": {"low": 2, "high": 4}, "notes": []}],
             "regions": ["DACH", "UK"], "basis": {"currency": "EUR", "year": 2026}},
    "gaps": ["MISSING: keyword search volumes", "MISSING: Reddit (blocked for agents)"],
    "sources": [{"id": "S1", "title": "LinkedIn ad benchmarks", "url": "https://example.com/b", "published": "2026-10-02",
                 "accessed": "2026-12-04"},
                {"id": "S2", "title": "Earlier run", "url": None, "internal": True, "published": None, "accessed": "2026-12-04"}],
}
EVIDENCE = {
    "schema": "campaign-lab/evidence@1", "step": "04-market",
    "findings": [{"id": "04-F1", "text": "LinkedIn CPC runs €6–€9 in DACH.", "label": "observed", "section": "Costs",
                  "evidence": [{"source": "S1", "quote": "average CPC of €6 to €9", "quote_by": "analyst"}]},
                 {"id": "04-F2", "text": "Search volume is low.", "label": "inferred", "section": "Demand",
                  "evidence": [], "upstream": ["01-F3"]}],
}


class Render(unittest.TestCase):
    def test_sections_from_json_and_evidence(self):
        md = render.render_step(DOC, EVIDENCE)
        for h in ("# 04-market", "## Summary", "## Key findings", "## More findings", "### Demand", "## Key numbers",
                  "## Decisions", "## Details", "### Channels", "### Regions", "## Gaps", "## Sources"):
            self.assertIn(h + "\n", md)
        self.assertIn("- **Agent:** market-researcher", md)
        self.assertIn("- **Status:** partial", md)
        self.assertIn('[S1] "average CPC of €6 to €9" (analyst)', md)  # the key finding's quote and source
        self.assertIn("- **04-F1** LinkedIn CPC runs €6–€9 in DACH. _(observed)_", md)
        self.assertIn("Builds on: 01-F3", md)
        self.assertIn("  - Why: The only region with a dated source.", md)
        self.assertIn("| Linkedin cpc | 6–9 EUR | observed | S1 |", md)
        self.assertIn("1. [S1] LinkedIn ad benchmarks, https://example.com/b, published 2026-10-02", md)
        self.assertIn("2. [S2] Earlier run, earlier internal run, published undated", md)
        self.assertIn("| LinkedIn | 6–9 | dated, DACH |", md)  # a list of flat rows is a small table
        self.assertNotIn("MISSING", md)
        self.assertIn("Could not be read: Reddit", md)
        self.assertNotIn('{"', md)  # never a raw JSON dump

    def test_cli_prints_the_report(self):
        r = subprocess.run([sys.executable, os.path.join(_lab.SCRIPTS, "render.py"), _lab.EXAMPLE_RUN, "01-competitors"],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue(r.stdout.startswith("# 01-competitors\n"))
        self.assertIn("## Sources", r.stdout)
        self.assertNotIn("MISSING", r.stdout)


class FreshRunWithoutReports(unittest.TestCase):
    """A run from 1.2.0-dev.4: no NN-step.md files, a timing.json. The build passes and renders every report."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.mkdtemp(prefix="cl-render-")
        project = os.path.join(cls.tmp, "project")
        shutil.copytree(_lab.PROJECT, project, ignore=shutil.ignore_patterns("dashboard"))
        cls.rdir = os.path.join(project, "runs", "2026-12-04-freshco-lean")
        shutil.move(os.path.join(project, "runs", "example-claude-design"), cls.rdir)
        cls.gone = [n[:-3] for n in os.listdir(cls.rdir) if n.endswith(".md")]
        for n in cls.gone:
            os.remove(os.path.join(cls.rdir, n + ".md"))
        st = json.load(open(os.path.join(cls.rdir, "state.json"), encoding="utf-8"))
        st.pop("example", None)
        st.update(run="runs/2026-12-04-freshco-lean", plugin_version="1.2.0-dev.4", effort="full")
        json.dump(st, open(os.path.join(cls.rdir, "state.json"), "w", encoding="utf-8"))
        for d, _, names in os.walk(cls.rdir):  # the run's files name their run
            for n in names:
                p = os.path.join(d, n)
                t = open(p, encoding="utf-8").read().replace("runs/example-claude-design", "runs/2026-12-04-freshco-lean")
                open(p, "w", encoding="utf-8").write(t)
        p = os.path.join(cls.rdir, "07-copy.json")  # runs from 1.1 on draft the content offer (check_step.py)
        doc = json.load(open(p, encoding="utf-8"))
        doc["data"]["offer"] = {"title": "Design system starter", "format": "template", "outline": ["Tokens", "Components"],
                                "gated": False, "gated_why": "Reach first.", "lives_at": "new landing page", "status": "to create"}
        json.dump(doc, open(p, "w", encoding="utf-8"))
        json.dump({"schema": "campaign-lab/timing@1", "started": "2026-12-04T09:00:00+01:00",
                   "ended": "2026-12-04T10:10:00+01:00", "open_wait": None,
                   "waits": [{"what": "question", "started": "2026-12-04T09:30:00+01:00",
                              "ended": "2026-12-04T09:48:00+01:00", "seconds": 1080}],
                   "passes": [{"step": "01-competitors", "why": "first", "by": "agent",
                               "started": "2026-12-04T09:01:00+01:00", "ended": "2026-12-04T09:06:00+01:00"}]},
                  open(os.path.join(cls.rdir, "timing.json"), "w", encoding="utf-8"))
        cls.out = os.path.join(cls.tmp, "out")
        cls.man = bd.build(cls.rdir, cls.out)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, True)

    def test_build_passes_and_renders_the_reports(self):
        self.assertTrue(self.gone)
        self.assertEqual(self.man["validation"]["errors"], [])
        reports = {r["step"]: r for r in json.load(open(os.path.join(self.out, "reports.json"), encoding="utf-8"))}
        for step in [k for k in self.gone if k in bd.STEP_FILES]:  # 06b-seo is not a dashboard step (V90)
            p = os.path.join(self.out, "reports", step + ".md")
            self.assertTrue(os.path.exists(p), step)
            text = open(p, encoding="utf-8").read()
            self.assertTrue(text.startswith("# %s\n" % step), step)
            self.assertIn("## Summary", text)
            self.assertEqual(reports[step]["text"], text)
            self.assertNotIn("MISSING", text)
        steps = {s["step"]: s for s in json.load(open(os.path.join(self.out, "step_view.json"), encoding="utf-8"))}
        self.assertEqual(steps["01-competitors"]["report"], "runs/2026-12-04-freshco-lean/01-competitors.json")
        self.assertEqual(steps["01-competitors"]["report_file"], "reports/01-competitors.md")
        self.assertEqual(steps["05-brand"]["report"], "companies/anthropic/brand.md")  # the brand auditor's own file stays
        self.assertFalse(reports["05-brand"]["text"].startswith("# 05-brand\n"))

    def test_run_time_in_front_data(self):
        f = json.load(open(os.path.join(self.out, "front.json"), encoding="utf-8"))[0]
        self.assertEqual(f["machine_minutes"], 52)  # 70 min on the clock minus an 18 min wait for the user
        self.assertEqual(f["target_minutes"], 60)
        self.assertEqual(f["time_effort"], "full")

    def test_old_run_without_a_report_still_stops(self):
        """A run before 1.2.0-dev.4 needs its .md: the build stops, as before."""
        st = os.path.join(self.rdir, "state.json")
        keep = open(st, encoding="utf-8").read()
        try:
            d = json.loads(keep)
            d["plugin_version"] = "1.2.0-dev.3"
            json.dump(d, open(st, "w", encoding="utf-8"))
            with self.assertRaises(SystemExit):
                bd.build(self.rdir, os.path.join(self.tmp, "old"))
        finally:
            open(st, "w", encoding="utf-8").write(keep)

    def test_example_front_has_no_run_time(self):
        out = os.path.join(self.tmp, "ex")
        bd.build(os.path.join(_lab.PROJECT, "runs", "example-kuka-linear-units"), out)
        f = json.load(open(os.path.join(out, "front.json"), encoding="utf-8"))[0]
        self.assertNotIn("machine_minutes", f)



class FreshMixedRun(unittest.TestCase):
    """V99 on the dashboard: a mixed run from 1.2.0-dev.4 whose simulation files scripts/sim_files.py wrote. The paid
    part is the result; the combined and organic figures are their own labelled fields; 08 and 09 have no .md."""

    @classmethod
    def setUpClass(cls):
        import sim_files
        from test_sim_focus import new_run
        cls.rdir = new_run("example-claude-design", "2026-12-04-render-mixed", "1.2.0-dev.4")
        p = os.path.join(cls.rdir, "07-copy.json")  # runs from 1.1 on draft the content offer (check_step.py)
        doc = json.load(open(p, encoding="utf-8"))
        doc["data"]["offer"] = {"title": "Design system starter", "format": "template", "outline": ["Tokens"],
                                "gated": False, "gated_why": "Reach first.", "lives_at": "new landing page", "status": "to create"}
        json.dump(doc, open(p, "w", encoding="utf-8"))
        cls.sim = sim_files.run_files(cls.rdir, "strategy-organic", runs=1000)[0]
        p = os.path.join(cls.rdir, "10-recommendation.json")  # the example's pick, said against the new paid figures
        doc = json.load(open(p, encoding="utf-8"))
        doc["data"]["cheaper_options"] = [{"option": o["id"], "why": "Paid alone, no organic plan."}
                                          for o in cls.sim["data"]["options"] if not o["chosen"]]
        json.dump(doc, open(p, "w", encoding="utf-8"))
        cls.out = tempfile.mkdtemp(prefix="cl-render-mixed-")
        cls.man = bd.build(cls.rdir, cls.out)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.out, True)
        shutil.rmtree(cls.rdir, True)

    def load(self, name):
        return json.load(open(os.path.join(self.out, name + ".json"), encoding="utf-8"))

    def test_V99_paid_is_the_result_combined_and_organic_labelled(self):
        self.assertEqual(self.man["validation"]["errors"], [])
        src = next(o for o in self.sim["data"]["options"] if o["chosen"])
        self.assertNotIn("parts", src)
        row = next(r for r in self.load("sim_options") if r["chosen"] and r["variant"] == "main")
        self.assertEqual(row["cost_per_mql_p50"], src["results"]["cost_per_mql"]["p50"])  # the paid part
        self.assertEqual(row["prob_under_ceiling"], round(src["prob_under_ceiling"], 4))
        self.assertEqual(row["basis"], "paid media")
        self.assertEqual(row["combined_cost_per_mql_p50"], src["combined"]["results"]["cost_per_mql"]["p50"])
        self.assertNotEqual(row["combined_cost_per_mql_p50"], row["cost_per_mql_p50"])
        self.assertIn("not confirmed", row["combined_label"])
        self.assertEqual(row["organic_label"], src["organic"]["label"])
        self.assertEqual(row["organic_mql_p50"], src["organic"]["results"]["mql"]["p50"])
        f = self.load("front")[0]
        self.assertEqual(f["cost_per_mql_p50"], row["cost_per_mql_p50"])  # never the combined figure as the headline
        self.assertEqual(f["prob_under_ceiling_pct"], round(100 * src["prob_under_ceiling"]))

    def test_simulation_and_monitor_reports_are_rendered(self):
        for step in ("08-simulation", "09-monitor"):
            self.assertFalse(os.path.exists(os.path.join(self.rdir, step + ".md")))
            text = open(os.path.join(self.out, "reports", step + ".md"), encoding="utf-8").read()
            self.assertTrue(text.startswith("# %s\n" % step))
            self.assertNotIn("MISSING", text)


if __name__ == "__main__":
    unittest.main()
