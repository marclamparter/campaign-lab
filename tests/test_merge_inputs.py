"""Tests for scripts/merge_inputs.py: wave-1 rows into companies/<company>/inputs.md.

Works on a copy of a fixed sample inputs file (tests/fixtures/inputs-sample.md: the setup version,
with sections 6 and 7 empty) in a throwaway run folder; the real file is never touched.
Run: python3 -m unittest discover -s tests
"""
import json
import os
import shutil
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lab import REPO, PLUGIN, PROJECT, SCRIPTS, FIXTURES, EXAMPLE_RUN, env  # noqa: E402,F401
ROOT = PROJECT
MERGE = os.path.join(SCRIPTS, "merge_inputs.py")
REAL_INPUTS = os.path.join(ROOT, "companies", "anthropic", "inputs.md")
SAMPLE_INPUTS = os.path.join(FIXTURES, "inputs-sample.md")


def brand_json(offers, status="complete"):
    return {"step": "05-brand", "status": status, "data": {"offers": offers},
            "sources": [{"id": "S1", "url": "https://www.acme.example/downloads"},
                        {"id": "S2", "url": "https://www.acme.example/robo-rental"}]}


def market_json(rows, status="complete"):
    return {"step": "04-market", "status": status, "data": {"cost_per_mql": rows},
            "sources": [{"id": "S6", "url": "https://example.org/b2b-benchmarks-2026"},
                        {"id": "S7", "url": "https://example.org/eu-linkedin"}]}


WHITEPAPER = {"offer": "Automation whitepaper", "type": "lead magnet", "product": "ROBO",
              "link": "https://www.acme.example/downloads/whitepaper", "gated": True,
              "last_seen": "2026-11-20", "status": "current", "sources": ["S1"]}
RENTAL = {"offer": "ROBO rental", "type": "rental", "product": "ROBO",
          "link": "https://www.acme.example/robo-rental", "gated": False,
          "last_seen": "2026-11-20", "status": "current", "sources": ["S2"]}
LINKEDIN = {"channel": "LinkedIn", "low": 150, "high": 400, "currency": "EUR", "region": "EU", "basis": "derived",
            "cpl": {"low": 60, "high": 120}, "lead_to_mql": {"low": 0.3, "high": 0.4}, "date": "2026-05-01",
            "sources": ["S6"]}


class Merge(unittest.TestCase):
    def setUp(self):
        self.run = os.path.join(ROOT, "runs", f"_test-merge-{os.getpid()}")
        os.makedirs(self.run)
        self.inputs = os.path.join(self.run, "inputs.md")
        shutil.copy(SAMPLE_INPUTS, self.inputs)
        with open(REAL_INPUTS, encoding="utf-8") as fh:
            self.real_before = fh.read()

    def tearDown(self):
        shutil.rmtree(self.run, ignore_errors=True)
        with open(REAL_INPUTS, encoding="utf-8") as fh:
            self.assertEqual(fh.read(), self.real_before, "real inputs file was changed")

    def put(self, name, doc):
        with open(os.path.join(self.run, name), "w", encoding="utf-8") as fh:
            json.dump(doc, fh)

    def run_merge(self, *extra, date="2026-11-20", inputs=True):
        args = [sys.executable, "-I", MERGE, os.path.relpath(self.run, ROOT), "--date", date]
        if inputs:
            args += ["--inputs", os.path.relpath(self.inputs, ROOT)]
        return subprocess.run(args + list(extra), cwd=ROOT, env=env(), capture_output=True, text=True)

    def merge(self, *extra, date="2026-11-20"):
        if "--company" not in extra:
            extra = ("--company", "testco") + extra
        p = self.run_merge(*extra, date=date)
        self.assertEqual(p.returncode, 0, p.stderr)
        return json.loads(p.stdout)

    def text(self):
        with open(self.inputs, encoding="utf-8") as fh:
            return fh.read()

    def section(self, number):
        t = self.text()
        start = t.index(f"## {number}.")
        end = t.index("\n## ", start + 1)
        return t[start:end]

    def head(self):
        """Everything before section 6 (sections 1-5), minus the Last updated line."""
        t = self.text()
        return "\n".join(l for l in t[:t.index("## 6.")].split("\n") if not l.startswith("Last updated:"))

    # --- tests ---

    def test_adds_rows_and_leaves_sections_1_to_5_alone(self):
        before = self.head()
        self.put("05-brand.json", brand_json([WHITEPAPER, RENTAL]))
        self.put("04-market.json", market_json([LINKEDIN]))
        r = self.merge()
        self.assertEqual(r["section_6"]["added"], 2)
        self.assertEqual(r["section_7"]["added"], 1)
        self.assertEqual(self.head(), before)
        s6, s7 = self.section(6), self.section(7)
        self.assertIn("| Automation whitepaper | lead magnet | ROBO |", s6)
        self.assertIn("| yes |", s6)
        self.assertIn("| €150–400 | €60–120 | 30%–40% | EU | derived |", s7)
        self.assertIn("https://example.org/b2b-benchmarks-2026", s7)
        self.assertIn("Last updated: 2026-11-20 (merge from runs/_test-merge", self.text())
        self.assertEqual(self.text().count("coordinator (merge_inputs.py)"), 2)

    def test_second_run_changes_nothing(self):
        self.put("05-brand.json", brand_json([WHITEPAPER]))
        self.put("04-market.json", market_json([LINKEDIN]))
        self.merge()
        once = self.text()
        r = self.merge()
        self.assertFalse(r["changed"])
        self.assertEqual(self.text(), once)

    def test_confirmed_row_never_overwritten(self):
        self.put("05-brand.json", brand_json([WHITEPAPER]))
        self.put("04-market.json", market_json([LINKEDIN]))
        self.merge()
        t = self.text()
        old6 = next(l for l in t.split("\n") if l.startswith("| Automation whitepaper"))
        old7 = next(l for l in t.split("\n") if l.startswith("| LinkedIn"))
        new6 = old6.replace("| current |", "| confirmed — acme marketing, 2026-11-21 |")
        new7 = old7.replace("| derived |", "| confirmed — acme, 2026-11-21 |")
        with open(self.inputs, "w", encoding="utf-8") as fh:
            fh.write(t.replace(old6, new6).replace(old7, new7))
        # Next run: different values for the same keys, and the offer missing from a complete audit.
        changed = dict(WHITEPAPER, product="NOVA")
        self.put("05-brand.json", brand_json([changed]))
        self.put("04-market.json", market_json([dict(LINKEDIN, low=999)]))
        r = self.merge(date="2026-12-01")
        self.assertIn(new6, self.text())
        self.assertIn(new7, self.text())
        self.assertEqual(r["section_6"]["kept_confirmed"], 1)
        self.assertEqual(r["section_7"]["kept_confirmed"], 1)
        # And a confirmed offer that disappears is not marked not found either.
        self.put("05-brand.json", brand_json([RENTAL]))
        self.merge(date="2026-12-02")
        self.assertIn(new6, self.text())

    def test_agent_cannot_mark_a_row_confirmed(self):
        self.put("05-brand.json", brand_json([dict(WHITEPAPER, status="confirmed")]))
        self.merge()
        row = next(l for l in self.text().split("\n") if l.startswith("| Automation whitepaper"))
        self.assertIn("unconfirmed", row)
        # so the next run may still update it
        self.put("05-brand.json", brand_json([dict(WHITEPAPER, product="both")]))
        r = self.merge()
        self.assertEqual(r["section_6"]["updated"], 1)

    def test_unconfirmed_row_updated_and_missing_offer_marked(self):
        self.put("05-brand.json", brand_json([WHITEPAPER, RENTAL]))
        self.merge()
        self.put("05-brand.json", brand_json([dict(WHITEPAPER, product="both")]))
        r = self.merge(date="2026-12-01")
        self.assertEqual(r["section_6"]["updated"], 1)
        self.assertEqual(r["section_6"]["not_found"], 1)
        self.assertIn("| ROBO rental |", self.text())
        self.assertIn("not found 2026-12-01", self.text())

    def test_partial_audit_marks_nothing_not_found(self):
        self.put("05-brand.json", brand_json([WHITEPAPER, RENTAL]))
        self.merge()
        self.put("05-brand.json", brand_json([WHITEPAPER], status="partial"))
        r = self.merge(date="2026-12-01")
        self.assertEqual(r["section_6"]["not_found"], 0)
        self.assertNotIn("not found", self.section(6).split("|---|")[-1])

    def test_new_source_keeps_older_cost_row(self):
        self.put("04-market.json", market_json([LINKEDIN]))
        self.merge()
        self.put("04-market.json", market_json([dict(LINKEDIN, low=200, sources=["S7"])]))
        r = self.merge()
        self.assertEqual(r["section_7"]["added"], 1)
        self.assertEqual(self.section(7).count("| LinkedIn |"), 2)

    def test_missing_or_blocked_file_skips_section(self):
        self.put("05-brand.json", brand_json([WHITEPAPER], status="blocked"))
        r = self.merge()
        self.assertNotIn("section_6", r)
        self.assertNotIn("section_7", r)
        self.assertEqual(len(r["notes"]), 2)
        self.assertFalse(r["changed"])

    def test_pipes_and_newlines_in_agent_text_stay_in_one_cell(self):
        self.put("05-brand.json", brand_json([dict(WHITEPAPER, offer="Guide | Teil 1\nneu")]))
        self.merge()
        row = next(l for l in self.text().split("\n") if l.startswith("| Guide"))
        self.assertIn("Guide \\| Teil 1 neu", row)

    def test_dry_run_writes_nothing(self):
        before = self.text()
        self.put("05-brand.json", brand_json([WHITEPAPER]))
        r = self.merge("--dry-run")
        self.assertTrue(r["changed"])
        self.assertEqual(self.text(), before)

    def test_company_from_state_json(self):
        self.put("state.json", {"company": "acme", "product": "all"})
        self.put("05-brand.json", brand_json([WHITEPAPER]))
        p = self.run_merge()
        self.assertEqual(p.returncode, 0, p.stderr)
        r = json.loads(p.stdout)
        self.assertEqual((r["company"], r["company_from"]), ("acme", "state.json"))

    def test_company_from_legacy_brand_path(self):
        doc = brand_json([WHITEPAPER])
        doc["data"]["brand_file"] = "brand/acme-brand.md"
        self.put("05-brand.json", doc)
        p = self.run_merge()
        self.assertEqual(p.returncode, 0, p.stderr)
        r = json.loads(p.stdout)
        self.assertEqual((r["company"], r["company_from"]), ("acme", "legacy brand path in 05-brand.json"))

    def test_default_inputs_path_is_the_company_folder(self):
        self.put("05-brand.json", brand_json([WHITEPAPER]))
        r = json.loads(self.run_merge("--company", "anthropic", "--dry-run", inputs=False).stdout)  # the shipped example folder
        self.assertEqual(r["inputs"], "companies/anthropic/inputs.md")

    def test_no_company_fails(self):
        self.put("05-brand.json", brand_json([WHITEPAPER]))
        p = self.run_merge()
        self.assertEqual(p.returncode, 2)
        self.assertIn("no company", p.stderr)

    def test_unknown_company_and_template_fail(self):
        self.put("05-brand.json", brand_json([WHITEPAPER]))
        p = self.run_merge("--company", "no-such-company", inputs=False)
        self.assertEqual(p.returncode, 2)
        self.assertIn("companies/_template/", p.stderr)
        p = self.run_merge("--company", "_template", inputs=False)
        self.assertEqual(p.returncode, 2)

    def test_step_file_for_another_company_fails(self):
        doc = brand_json([WHITEPAPER])
        doc["company"] = "other"
        self.put("05-brand.json", doc)
        p = self.run_merge("--company", "acme")
        self.assertEqual(p.returncode, 2)
        self.assertIn("'other'", p.stderr)

    def test_template_merges_cleanly(self):
        """A new company's inputs file (copied from the template, empty tables) takes the first merge."""
        shutil.copy(os.path.join(PLUGIN, "templates", "company", "inputs.md"), self.inputs)
        self.put("05-brand.json", brand_json([WHITEPAPER]))
        r = self.merge()
        self.assertEqual(r["section_6"]["added"], 1)
        self.assertIn("whitepaper", self.text())

    def test_run_folder_must_be_under_runs(self):
        p = subprocess.run([sys.executable, "-I", MERGE, "brand"], cwd=ROOT, env=env(),
                           capture_output=True, text=True)
        self.assertEqual(p.returncode, 2)


if __name__ == "__main__":
    unittest.main()
