"""Fixes RV1-RV5 from the review of all runs (rules.md, Research rules and "Run review fixes")."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

from _lab import PLUGIN, SCRIPTS  # noqa: E402
import check_step  # noqa: E402


def read(*p):
    with open(os.path.join(PLUGIN, *p), encoding="utf-8") as f:
        return f.read()


KUKA = os.path.join(PLUGIN, "example", "runs", "example-kuka-linear-units")


class ReviewFixes(unittest.TestCase):
    def test_RV1_known_unreadable_pages_skipped(self):
        rules = read("reference", "rules.md")
        rv1 = rules[rules.index("**RV1."):].split("\n")[0]
        for page in ("LinkedIn company pages and posts", "YouTube channel pages", "X", "Reddit"):
            self.assertIn(page, rv1)
        self.assertIn("From public <source> data. Connect <tool> for more depth.", rv1)
        self.assertNotIn("could not be read", rv1)
        for tool in ("LinkedIn Community Management API", "YouTube Data API v3", "X API", "Reddit Data API"):
            self.assertIn(tool, rv1)
        for agent in ("content-analyst", "competitor-scout", "brand-auditor"):
            a = read("agents", agent + ".md")
            self.assertIn("(rules.md, RV1)", a, agent)
            self.assertIn("From public <source> data. Connect <tool> for more depth.", a, agent)

    def test_RV2_offers_sharing_one_link_both_kept(self):
        tmp = tempfile.mkdtemp()
        try:
            proj = os.path.join(tmp, "p")
            subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, %r); import setup_project; setup_project.setup(%r)"
                            % (SCRIPTS, proj)], check=True, capture_output=True, env=dict(os.environ, CLAUDE_PROJECT_DIR=proj))
            run = os.path.join(proj, "runs", "example-kuka-linear-units")
            doc = json.load(open(os.path.join(run, "05-brand.json"), encoding="utf-8"))
            page = "https://www.example.com/pricing"
            doc["data"]["offers"] = [{"offer": "Team plan", "type": "plan", "product": "all", "link": page, "gated": False},
                                     {"offer": "Enterprise plan", "type": "plan", "product": "all", "link": page, "gated": False}]
            json.dump(doc, open(os.path.join(run, "05-brand.json"), "w", encoding="utf-8"))
            r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "merge_inputs.py"), run], capture_output=True, text=True,
                               env=dict(os.environ, CLAUDE_PROJECT_DIR=proj))
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            st = json.load(open(os.path.join(run, "state.json"), encoding="utf-8"))
            inputs = open(os.path.join(proj, "companies", st["company"], "inputs.md"), encoding="utf-8").read()
            sec6 = inputs[inputs.index("## 6."):inputs.index("## 7.")]
            self.assertIn("| Team plan |", sec6)
            self.assertIn("| Enterprise plan |", sec6)
        finally:
            shutil.rmtree(tmp, True)

    def test_RV3_company_constants_never_a_rework_alone(self):
        tpl = read("templates", "company", "inputs.md")
        sec5 = tpl[tpl.index("## 5."):tpl.index("## 6.")]
        for row in ("Privacy policy URL", "Consent text for forms", "Ad label"):
            self.assertIn(row, sec5)
        self.assertIn("never a rule fail on its own", read("agents", "verifier.md"))
        need = {"rule": "consent line on the form", "result": "fail", "note": "[NEED: privacy policy URL] on the form"}
        self.assertTrue(check_step.constants_problems({"verdict": "rework", "rules": [need]}))
        other = {"rule": "character limits", "result": "fail", "note": "headline 75/70"}
        self.assertEqual(check_step.constants_problems({"verdict": "rework", "rules": [need, other]}), [])
        self.assertEqual(check_step.constants_problems({"verdict": "ready", "rules": [need]}), [])

    def test_RV4_search_volume_source_at_setup(self):
        q = json.load(open(os.path.join(PLUGIN, "reference", "questions.json"), encoding="utf-8"))
        conn = [x for s in q["setup"] for x in s if x.get("topic") == "connections"][0]
        self.assertIn("search-volume source", conn["hint"])
        self.assertIn("Keyword Planner", conn["hint"])
        mr = read("agents", "market-researcher.md")
        self.assertIn("raw/04-keywords.csv", mr)
        self.assertIn("spend no searches on volumes", mr)

    def test_RV5_competitor_line_in_its_own_pass(self):
        ba, skill = read("agents", "brand-auditor.md"), read("skills", "run", "SKILL.md")
        self.assertIn("never write the competitor line in your main pass", ba)
        self.assertNotIn("As the last thing before writing, read `<run>/01-competitors.json`", ba)
        wave2 = skill[skill.index("2. **Wave 2.**"):skill.index("3. **Merge")]
        self.assertIn("competitor-line pass", wave2)
        self.assertIn("at most 5 turns", skill[skill.index("4. **Competitor lines (RV5).**"):])


if __name__ == "__main__":
    unittest.main()
