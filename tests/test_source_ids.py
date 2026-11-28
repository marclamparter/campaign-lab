"""Code check: every source an agent cites in its report must be in its own JSON source list.

For each run in runs/ and each step that has a JSON summary and a readable report, every [Sn] or
[Mn] reference in the report must match an "id" in that step's JSON "sources" (an id written as
"04-market S7" counts for [S7]). Lesson in learnings.md, 2026-11-21 (unresolved source IDs).

The first run predates the rule: its known gaps are listed below and must stay exactly as they
are (the run files are a record and are not rewritten). Any other run must have none.
Schema-2 runs also get the headline check (output-format.md: a result, at most 140 characters).
Run: python3 -m unittest discover -s tests
"""
import json
import os
import re
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import build_dashboard as bd  # noqa: E402

RUNS = os.path.join(ROOT, "runs")

# Known gaps per run folder, recorded in learnings.md; never "fixed" by editing a run's files.
KNOWN = {}


def report_text(run_dir, key, doc):
    rep = (doc or {}).get("report")
    candidates = []
    if rep:
        candidates.append(os.path.join(ROOT, rep))
    candidates.append(os.path.join(run_dir, key + ".md"))
    if key == "05-brand":
        # Runs before company folders: the brand file named brand/<company>-brand.md now lives in
        # companies/<company>/brand.md.
        brand = ((doc or {}).get("data") or {}).get("brand_file") or ""
        m = re.match(r"^brand/([a-z0-9-]+)-brand\.md$", brand)
        company = (doc or {}).get("company") or (m.group(1) if m else None)
        if rep and re.match(r"^brand/([a-z0-9-]+)-brand\.md$", rep):
            company = company or re.match(r"^brand/([a-z0-9-]+)-brand\.md$", rep).group(1)
        if company:
            candidates.append(os.path.join(ROOT, "companies", company, "brand.md"))
    for p in candidates:
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                return f.read()
    return None


def scan(run_dir):
    found = {}
    for key in bd.STEP_FILES:
        p = os.path.join(run_dir, key + ".json")
        if not os.path.exists(p):
            continue
        with open(p, encoding="utf-8") as f:
            doc = json.load(f)
        text = report_text(run_dir, key, doc)
        if text is None:
            continue
        bad = bd.unresolved_refs(doc, text)
        if bad:
            found[key] = bad
    return found


def runs():
    if not os.path.isdir(RUNS):
        return []
    return sorted(d for d in os.listdir(RUNS) if os.path.isdir(os.path.join(RUNS, d)))


class SourceIdsInRuns(unittest.TestCase):
    def test_every_cited_source_is_listed(self):
        checked = 0
        for name in runs():
            run_dir = os.path.join(RUNS, name)
            if not any(os.path.exists(os.path.join(run_dir, k + ".json")) for k in bd.STEP_FILES):
                continue
            checked += 1
            with self.subTest(run=name):
                self.assertEqual(scan(run_dir), KNOWN.get(name, {}))
        self.assertGreater(checked, 0)

    def test_schema2_headlines(self):
        for name in runs():
            for key in bd.STEP_FILES:
                p = os.path.join(RUNS, name, key + ".json")
                if not os.path.exists(p):
                    continue
                with open(p, encoding="utf-8") as f:
                    doc = json.load(f)
                if not bd.is_schema2(doc):
                    continue
                with self.subTest(run=name, step=key):
                    h = doc.get("headline") or ""
                    self.assertTrue(h, "no headline")
                    self.assertLessEqual(len(h), 140)
                    self.assertNotRegex(h, r"(?i)^(round \d|final fixes|fixed|re-?run|quick check)")


class UnresolvedRefs(unittest.TestCase):
    def doc(self, *ids):
        return {"sources": [{"id": i} for i in ids]}

    def test_plain_and_list_refs(self):
        text = "A [S1]. B [S2, S4]. C [M3]. D [S10]."
        self.assertEqual(bd.unresolved_refs(self.doc("S1", "S2", "M3"), text), ["S4", "S10"])

    def test_prefixed_ids_count(self):
        self.assertEqual(bd.unresolved_refs(self.doc("04-market S7"), "x [S7]"), [])

    def test_other_brackets_ignored(self):
        text = "[NEED: price] [08-simulation] [P3] [S] [link](https://x.org) [S1]"
        self.assertEqual(bd.unresolved_refs(self.doc("S1"), text), [])

    def test_no_sources_at_all(self):
        self.assertEqual(bd.unresolved_refs({}, "[S1]"), ["S1"])


if __name__ == "__main__":
    unittest.main()
