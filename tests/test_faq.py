"""Tests for the front page FAQ (scripts/build_dashboard.py build_faq -> faq.json) and the gap ->
data source table (.claude/reference/data-sources.md).

Rule under test: every answer line traces to the run's files (its `from` names them, and the
values in it match those files), or it shows MISSING with a reason. Nothing is invented, and the
questions work for any company.
Run: python3 -m unittest discover -s tests
"""
import copy
import json
import os
import re
import shutil
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_dashboard as bd  # noqa: E402
import test_build_dashboard as tb  # noqa: E402  (helpers only; imported as a module so its tests do not run twice)

DATA_SOURCES = os.path.join(ROOT, ".claude", "reference", "data-sources.md")
QUESTIONS = ["why_option", "why_not_others", "why_not_channel", "why_mql", "fallback", "reliability"]
FROM_RE = re.compile(r"^(\d\d-[a-z-]+)\.json (gaps|data\.[a-z_]+)(?:\[(\d+)\])?")


def by_q(rows):
    out = {q: [] for q in QUESTIONS}
    for r in rows:
        out[r["q"]].append(r)
    return out


def assert_lines_trace(tc, rows, run_dir):
    """Each line: text plus a non-empty `from` whose file references resolve in the run, or text
    null with a MISSING reason. Keys unique, questions in order, every question present."""
    tc.assertEqual(len({r["key"] for r in rows}), len(rows), "faq keys not unique")
    tc.assertEqual(sorted({r["q"] for r in rows}, key=QUESTIONS.index), QUESTIONS)
    tc.assertEqual([r["n"] for r in rows], sorted(r["n"] for r in rows), "questions out of order")
    docs = {}
    for r in rows:
        tc.assertTrue(r["question"].endswith("?"), r["key"])
        if r["text"] is None:
            tc.assertTrue((r.get("missing") or {}).get("text"), "%s: no text and no MISSING reason" % r["key"])
            continue
        tc.assertNotIn("text", r.get("missing") or {}, "%s: has text but is listed MISSING" % r["key"])
        tc.assertTrue(r["from"], "%s: line without a source" % r["key"])
        tc.assertIn("text", r.get("derived") or {}, r["key"])
        for src in r["from"]:
            m = FROM_RE.match(src)
            if not m:
                tc.assertRegex(src, r"^(\d\d[a-z]?-[a-z-]+(\.json)? |\d\d[a-z]?-[a-z-]+$|state\.json|CLAUDE\.md|"
                                    r"\.claude/reference/data-sources\.md)", "%s: unknown source %r" % (r["key"], src))
                if src.startswith("state.json"):
                    tc.assertTrue(os.path.exists(os.path.join(run_dir, "state.json")))
                continue
            step, field, idx = m.group(1), m.group(2), m.group(3)
            if step not in docs:
                with open(os.path.join(run_dir, step + ".json"), encoding="utf-8") as f:
                    docs[step] = json.load(f)
            node = docs[step]
            for part in field.split("."):
                tc.assertIn(part, node, "%s: %s has no %s" % (r["key"], step, field))
                node = node[part]
            if idx is not None:
                tc.assertLess(int(idx), len(node), "%s: %s out of range" % (r["key"], src))


def gap_text(run_dir, ref):
    m = FROM_RE.match(ref)
    with open(os.path.join(run_dir, m.group(1) + ".json"), encoding="utf-8") as f:
        return json.load(f)["gaps"][int(m.group(3))]


def source_rows():
    with open(DATA_SOURCES, encoding="utf-8") as f:
        text = f.read()
    rows = []
    for line in text.splitlines():
        if line.startswith("|") and not set(line.replace("|", "").strip()) <= {"-", " ", ":"}:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells[0] != "Gap":
                rows.append(cells)
    return rows


class DataSourcesFile(unittest.TestCase):
    def test_every_row_is_labelled_not_connected(self):
        rows = source_rows()
        self.assertGreaterEqual(len(rows), 8)
        for cells in rows:
            self.assertEqual(len(cells), 4, cells)
            self.assertEqual(cells[3], "not connected in this demo", cells[0])
            self.assertTrue(cells[1] and cells[2], cells[0])

    def test_named_sources_are_mapped(self):
        text = " ".join(" ".join(c) for c in source_rows())
        for name in ("Google Ads Keyword Planner API", "Search Console", "Semrush", "Ahrefs", "Similarweb",
                     "Meta Ad Library API", "LinkedIn Ad Library API", "YouTube Data API", "HubSpot API"):
            self.assertIn(name, text)
        mapping = {c[0]: c[2] for c in source_rows()}
        self.assertIn("Keyword Planner", mapping["Search volumes, trends and keyword costs"])
        self.assertIn("Meta Ad Library API", mapping["Competitor ad activity"])
        self.assertIn("YouTube Data API", mapping["YouTube activity"])
        self.assertIn("HubSpot API", mapping["Real lead-to-MQL rate and MQL rules"])

    def test_company_neutral(self):
        with open(DATA_SOURCES, encoding="utf-8") as f:
            text = f.read().lower()
        for name in ("anthropic", "claude design", "figma", "canva"):
            self.assertNotIn(name, text)

    def test_build_reads_the_table(self):
        b = bd.Build(tb.EXAMPLE_RUN)
        rows = bd.read_data_sources(b)
        self.assertEqual([r["gap"] for r in rows], [c[0] for c in source_rows()])
        yt = [r for r in rows if r["gap"] == "YouTube activity"][0]
        self.assertTrue(yt["re"].search("LinkedIn and YouTube posting data"))


class FixedWords(unittest.TestCase):
    def test_fixed_words_name_no_company(self):
        # The fixed words name no company: every company name in the FAQ comes from the run's files.
        fixed = " ".join([bd.FAQ_RULE_MQL, bd.FAQ_RULE_ROI] + [q for _, q in bd.FAQ]).lower()
        for name in ("anthropic", "figma", "canva", "linkedin"):
            self.assertNotIn(name, fixed)


@unittest.skipUnless(os.path.isdir(tb.EXAMPLE_RUN), "example run not present")
class ExampleRunFaq(unittest.TestCase):
    def test_every_line_traces_or_is_missing(self):
        tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, tmp)
        manifest = bd.build(tb.EXAMPLE_RUN, os.path.join(tmp, "dash"))
        assert_lines_trace(self, tb.load(os.path.join(tmp, "dash"), "faq.json"), tb.EXAMPLE_RUN)
        self.assertIn("faq", [f["dataset"] for f in manifest["files"]])


class SyntheticFaq(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    @staticmethod
    def full(docs, state):
        tb.AllNewFieldsFront.mutate(docs, state)
        sim = docs["08-simulation"]["data"]
        other = copy.deepcopy(sim["options"][0])
        other.update({"id": "b", "label": "Option B", "channel": "social", "chosen": False, "budget": 4000,
                      "prob_under_ceiling": 0.30, "variants": [], "deal_breakeven": None})
        other["results"]["cost_per_mql"] = {"p10": 350, "p50": 450, "p90": 1100}
        sim["options"].append(other)
        sim["pipeline_view"] = "not shown: deal values are assumptions"
        state["budget_choice"]["fallback"] = "b (Option B)"
        docs["03-ads"]["gaps"] = ["MISSING: Meta ad library data (403)", "[NEED: Acme Media: written price]"]

    def build(self, mutate):
        run = tb.make_run(self.tmp, mutate)
        tb.write_inputs(run)
        out = os.path.join(self.tmp, "out")
        m = bd.build(run, out)
        return run, tb.load(out, "faq.json"), m

    def test_schema2_run_answers_every_question(self):
        run, rows, m = self.build(self.full)
        self.assertEqual(m["validation"]["errors"], [])
        assert_lines_trace(self, rows, run)
        q = by_q(rows)
        self.assertEqual([r for r in rows if r["text"] is None], [])
        self.assertEqual(q["why_not_channel"][0]["text"], "Search: CPC too high")
        self.assertEqual(q["why_not_channel"][0]["from"], ["06-strategy.json data.channels_rejected[0]"])
        self.assertTrue(any(r["text"] == "Not measured: Meta ad library data (403)." for r in q["why_not_channel"]))
        others = [r["text"] for r in q["why_not_others"]]
        self.assertEqual(len(others), 1)
        self.assertIn("Option B, EUR 4,000 over 30 days: P50 EUR 450 per MQL", others[0].replace("€", "EUR "))
        self.assertIn("30% of runs under the ceiling", others[0])
        self.assertIn("Kept as the fallback.", others[0])
        mql = [r["text"] for r in q["why_mql"]]
        self.assertTrue(mql[2].startswith("Break-even (assumption): 1 closed deal pays back"))
        self.assertIn("assumptions until the company confirms them", mql[3])
        fb = [r["text"] for r in q["fallback"]]
        self.assertTrue(fb[1].startswith("Otherwise run Option B"))
        self.assertEqual(fb[2], "If x, then y.")
        rel = [r["text"] for r in q["reliability"]]
        self.assertTrue(any(t.startswith("Competitor ad activity: 1 gap (step 03)") for t in rel), rel)
        self.assertTrue(any(t.startswith("To confirm with Acme Media: 1 item (step 03)") for t in rel), rel)

    def test_no_fallback_is_said_not_missing(self):
        def mutate(docs, state):
            tb.AllNewFieldsFront.mutate(docs, state)
        run, rows, m = self.build(mutate)
        fb = [r for r in rows if r["q"] == "fallback"]
        self.assertIn("No fallback was named at the budget choice.", [r["text"] for r in fb])
        self.assertEqual(by_q(rows)["why_not_others"][0]["missing"]["text"],
                         "only one option in 08-simulation.json (the media plan should offer 2–3)")

    def test_empty_run_shows_missing_not_invented(self):
        def mutate(docs, state):
            for k in docs:
                docs[k]["data"] = {}
                docs[k]["gaps"] = []
            state["budget_choice"] = {}
            state["checkpoints"]["4"] = {"status": "pending", "showings": []}
        run, rows, m = self.build(mutate)
        assert_lines_trace(self, rows, run)
        q = by_q(rows)
        for name in ("why_option", "why_not_others", "fallback"):
            self.assertTrue(all(r["text"] is None for r in q[name]) or name == "fallback", name)
            self.assertTrue(any(r["text"] is None for r in q[name]), name)
        self.assertIn("channels_rejected", q["why_not_channel"][0]["missing"]["text"])
        # The rule line is not run data: it is always there, sourced to CLAUDE.md.
        self.assertEqual(q["why_mql"][0]["from"], ["CLAUDE.md, Purpose and Simulation rules"])
        self.assertEqual([r["text"] for r in q["reliability"]],
                         ["No MISSING or NEED gaps recorded in this run's step files."])


if __name__ == "__main__":
    unittest.main()
