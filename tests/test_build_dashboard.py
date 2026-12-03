"""Tests for scripts/build_dashboard.py: run folder -> dashboard datasets.

Two kinds of run:
- the shipped example run (runs/example-claude-design): built into a temp folder with no errors,
  the run's own files must stay unchanged;
- a small synthetic schema-2 run written into a temp project, to check pass-through,
  validation errors and warnings.
Run: python3 -m unittest discover -s tests
"""
import copy
import re
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

from _lab import REPO, PLUGIN, PROJECT, SCRIPTS, FIXTURES, EXAMPLE_RUN, env  # noqa: E402,F401
import build_dashboard as bd  # noqa: E402

SCRIPT = os.path.join(SCRIPTS, "build_dashboard.py")


def load(out, name):
    with open(os.path.join(out, name), encoding="utf-8") as f:
        return json.load(f)


def tree_hash(path):
    h = hashlib.sha256()
    for dirpath, dirnames, filenames in sorted(os.walk(path)):
        dirnames[:] = sorted(d for d in dirnames if d != "dashboard")
        for fn in sorted(filenames):
            p = os.path.join(dirpath, fn)
            h.update(os.path.relpath(p, path).encode())
            with open(p, "rb") as f:
                h.update(f.read())
    return h.hexdigest()


def walk_missing_are_null(testcase, obj, where="root"):
    """Every field a row lists under 'missing' must be null or empty: never a made-up value."""
    if isinstance(obj, dict):
        for field in (obj.get("missing") or {}):
            v = obj.get(field)
            testcase.assertTrue(v is None or v == [] or v == {},
                                "%s.%s is listed missing but holds %r" % (where, field, v))
        for k, v in obj.items():
            walk_missing_are_null(testcase, v, "%s.%s" % (where, k))
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            walk_missing_are_null(testcase, v, "%s[%d]" % (where, i))


# ------------------------------------------------------------------ synthetic schema-2 run

RUN = "2026-12-01-sample"


def run_steps(run_dir):
    """The step files this run has (a step added to the lab after the run is absent, not an error)."""
    return [k for k in bd.STEP_FILES if os.path.exists(os.path.join(run_dir, k + ".json"))]


def step_doc(key, agent, extra=None):
    d = {"schema": "campaign-lab/step@2", "step": key, "agent": agent, "run": "runs/" + RUN,
         "mode": "mixed", "written": "2026-12-01T10:00:00+01:00", "status": "complete",
         "headline": "Headline of %s." % key, "report": "runs/%s/%s.md" % (RUN, key),
         "evidence": "runs/%s/%s.evidence.json" % (RUN, key), "inputs": [],
         "summary": ["Summary of %s." % key],
         "key_findings": [{"id": "%s-F1" % key.split("-")[0], "text": "Finding one.", "label": "observed"}],
         "key_numbers": {"n": {"value": 3, "unit": "items", "source": "S1", "type": "observed"}},
         "decisions": [{"id": "%s-D1" % key.split("-")[0], "decision": "Do X.", "why": "Because Y.",
                        "based_on": ["S1"], "alternatives": []}],
         "data": {}, "gaps": ["MISSING: something"],
         "sources": [{"id": "S1", "title": "Source one", "url": "https://example.org/a",
                      "published": "2026-10-01", "accessed": "2026-12-01"},
                     {"id": "S2", "title": "Source two", "url": "https://example.org/b",
                      "published": "undated", "accessed": "2026-12-01"}]}
    if extra:
        d.update(extra)
    return d


def evidence_doc(key):
    return {"schema": "campaign-lab/evidence@1", "step": key, "run": "runs/" + RUN,
            "findings": [{"id": "%s-F1" % key.split("-")[0], "text": "Finding one.", "label": "observed",
                          "evidence": [{"source": "S1", "quote": "exact words", "quote_by": "vendor",
                                        "snippet_unverified": False}],
                          "upstream": [], "section": "Summary"}],
            "decisions": ["%s-D1" % key.split("-")[0]]}


SIM_DATA = {
    "runs": 1000, "input": "raw/08-sim-input.json", "output": "raw/08-sim-output.json",
    "ceiling": {"metric": "cost_per_mql", "value": 400, "currency": "EUR", "status": "confirmed",
                "source": "companies/testco/inputs.md"},
    "options": [
        {"id": "a", "label": "Option A", "channel": "search", "chosen": True, "budget": 3000, "days": 30,
         "can_stop": True,
         "results": {"leads": {"p10": 10, "p50": 20, "p90": 30}, "cpl": {"p10": 90, "p50": 150, "p90": 300},
                     "mql": {"p10": 3, "p50": 6, "p90": 9}, "cost_per_mql": {"p10": 300, "p50": 380, "p90": 900},
                     "reach": None, "spend": {"p10": 2000, "p50": 3000, "p90": 3000}},
         "prob_under_ceiling": 0.55, "passes_ceiling_p50": True,
         "variants": [{"label": "without stop rules", "results": {"cost_per_mql": {"p10": 310, "p50": 420, "p90": 950},
                                                                  "spend": {"p10": 3000, "p50": 3000, "p90": 3000}},
                       "prob_under_ceiling": 0.45}],
         "pipeline_view": None}],
    "sensitivity": [{"option": "a", "assumption": "lead_to_mql", "metric": "cost_per_mql", "spearman": -0.7,
                     "swing_p50": -500, "p50_at_low": 700, "p50_at_high": 200, "unit": "EUR"}],
    "breakeven": [{"option": "a", "assumption": "lead_to_mql", "value": 0.12, "planned": 0.15}],
    "ab_callable": {"answer": False}, "triggers": [{"if": "x", "then": "y"}],
}

REC_DATA = {"goal": "growth", "mode": "mixed", "option": "Option A", "channel": "search", "audience": "aud",
            "offer": "offer", "budget": {"total": 3000, "daily": 100, "days": 30, "currency": "EUR"},
            "expected": {"mqls": {"p10": 3, "p50": 6, "p90": 9}, "cost_per_mql": {"p10": 300, "p50": 380, "p90": 900}},
            "target_cost_per_mql": {"low": 200, "high": 400, "status": "confirmed"}, "passes_ceiling": True,
            "top_sensitivities": [], "stop_rules": [], "to_confirm": [], "checkpoints": {}}


def showing(n, decision="Approve", rating=4):
    return {"n": n, "shown": "2026-12-01T11:00:00+01:00", "summary": ["bullet"], "files": ["01-competitors.md"],
            "proposed": [{"id": "approve", "label": "Approve", "recommended": True}],
            "answer": {"option": "approve", "decision": decision, "rating": rating, "notes": "ok",
                       "at": "2026-12-01T11:10:00+01:00", "via": "chat", "message_id": None},
            "outcome": "accepted", "logged": True}


# 07-copy.json data.copy: the copywriter's standard place for the copy, any format.
STD_COPY = {"format": "Google Search responsive search ad", "lead": "A", "pieces": [
    {"id": "A", "name": "Variant A", "fields": [{"label": "Headline 1 (pinned)", "main": "Kopf A", "second": "Head A"},
                                                {"label": "Path", "main": "widget/test", "second": "widget/test"}]},
    {"id": "shared", "name": "Shared headlines", "fields": [{"label": "Headlines", "main": "H eins\nH zwei", "second": "H one\nH two"}]},
    {"id": "keywords", "name": "Keywords", "fields": [{"label": "Widgets", "main": "widget (phrase)", "second": None}]}]}


def make_run(base, mutate=None):
    project = os.path.join(base, "project")
    run = os.path.join(project, "runs", RUN)
    os.makedirs(os.path.join(run, "raw"))
    os.makedirs(os.path.join(project, "runs", "2026-11-30-testco-watch"))  # the weekly watch state.json reuses
    os.makedirs(os.path.join(project, "companies", "testco"))
    with open(os.path.join(project, "companies", "testco", "brand.md"), "w") as f:
        f.write("# Brand\n")
    docs = {}
    for key in bd.STEP_FILES:
        extra = None
        if key == "08-simulation":
            extra = {"data": SIM_DATA}
        if key == "10-recommendation":
            extra = {"data": REC_DATA}
        if key == "07-verify":
            extra = {"data": {"verdict": "ready"}}
        if key == "06a-challenge":  # V48: the plan follows its research, one line, no options
            extra = {"data": {"verdict": "follows", "follows_line": "The plan follows the research.", "contradictions": [], "options": []}}
        if key == "07-copy":
            extra = {"data": {"copy": STD_COPY}}
        docs[key] = step_doc(key, bd.AGENTS[key], extra)
    steps = {k: {"status": "done", "attempts": 1, "finished": "2026-12-01T12:00:00+01:00", "note": "",
                 "output": "complete", "verdict": None, "stale": None}
             for k in bd.STEP_FILES + ["inputs-merge", "checkpoint-1", "checkpoint-2", "checkpoint-3",
                                       "checkpoint-4", "wrap-up"]}
    steps["07-verify"]["verdict"] = "ready"
    state = {"schema": "campaign-lab/state@2", "run": "runs/" + RUN, "name": "sample", "started": "2026-12-01",
             "updated": "2026-12-01", "status": "complete", "waiting_at": None, "mode": "mixed",
             "company": "testco", "product": "widget", "company_reason": "named in arguments",
             "mode_reason": "named in arguments", "effort": "quick", "effort_reason": "test",
             "focus": "widget", "reused": {"watch": "runs/2026-11-30-testco-watch", "run": None}, "steps": steps,
             "verify_rounds": 0,
             "checkpoints": {"1": {"status": "done", "showings": [showing(1)]},
                             "2": {"status": "done", "showings": [showing(1, "Rework", 2), showing(2)]},
                             "3": {"status": "done", "showings": [showing(1)]},
                             "4": {"status": "done", "showings": [showing(1, "Option A", 5)]}},
             "inputs_merge": None, "budget_choice": {"option": "a", "conditions": ["c1"], "fallback": None},
             "dashboard": {"url": None, "published": None, "manifest_hash": None},
             "inbox": {"last_read": None, "open": 0, "in_progress": 0, "answered": 0, "applied": 0}}
    messages = {"schema": "campaign-lab/messages@1", "run": RUN, "rev": 1,
                "messages": [{"id": "m1", "step": "06-strategy", "status": "open"},
                             {"id": "m2", "step": "07-verify", "status": "answered"}]}
    if mutate:
        mutate(docs, state)
    for key, doc in docs.items():
        with open(os.path.join(run, key + ".json"), "w") as f:
            json.dump(doc, f)
        with open(os.path.join(run, key + ".md"), "w") as f:
            f.write("# %s\n\nClaim [S1]. Other [S2].\n" % key)
        with open(os.path.join(run, key + ".evidence.json"), "w") as f:
            json.dump(evidence_doc(key), f)
    with open(os.path.join(run, "state.json"), "w") as f:
        json.dump(state, f)
    with open(os.path.join(run, "messages.json"), "w") as f:
        json.dump(messages, f)
    return run




@unittest.skipUnless(os.path.isdir(EXAMPLE_RUN), "example run not present")
class ExampleRun(unittest.TestCase):
    def test_builds_without_errors_and_leaves_the_run_unchanged(self):
        out = os.path.join(tempfile.mkdtemp(), "out")
        self.addCleanup(shutil.rmtree, os.path.dirname(out))
        before = tree_hash(EXAMPLE_RUN)
        r = subprocess.run([sys.executable, SCRIPT, EXAMPLE_RUN, "--out", out], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn(" 0 errors", r.stdout)
        self.assertEqual(tree_hash(EXAMPLE_RUN), before)


class Schema2Run(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def build(self, mutate=None):
        run = make_run(self.tmp, mutate)
        out = os.path.join(self.tmp, "out")
        return bd.build(run, out), out

    def test_pass_through(self):
        m, out = self.build()
        self.assertEqual(m["validation"]["errors"], [])
        run = load(out, "run.json")
        self.assertEqual(run["mode"], "mixed")
        self.assertNotIn("derived", run)
        steps = {s["step"]: s for s in load(out, "step_view.json")}
        s = steps["01-competitors"]
        self.assertEqual(s["headline"], "Headline of 01-competitors.")
        self.assertNotIn("headline", s.get("derived", {}))
        self.assertEqual(s["decisions"][0]["why"], "Because Y.")
        self.assertEqual(s["mode"], "mixed")
        findings = load(out, "findings.json")
        self.assertEqual(len(findings), len(bd.STEP_FILES))
        self.assertTrue(all(f["key"] for f in findings))
        ev = load(out, "evidence.json")
        self.assertEqual(ev[0]["quote"], "exact words")
        self.assertEqual(ev[0]["title"], "Source one")
        cps = {c["n"]: c for c in load(out, "checkpoints.json")}
        self.assertEqual(len(cps[2]["showings"]), 2)
        self.assertEqual(cps[2]["showings"][0]["rating"], 2)
        self.assertEqual(cps[2]["final"]["rating"], 4)
        self.assertEqual(cps[1]["showings"][0]["proposed"][0]["recommended"], True)
        opts = load(out, "sim_options.json")
        self.assertEqual([o["variant"] for o in opts], ["main", "without stop rules"])
        self.assertEqual(opts[0]["label"], "Option A")
        self.assertNotIn("label", opts[0].get("derived", {}))
        self.assertEqual(opts[1]["cost_per_mql_p50"], 420)
        self.assertEqual(opts[0]["ceiling"], 400)
        sens = load(out, "sim_sensitivity.json")
        self.assertEqual((sens[0]["p50_at_low"], sens[0]["p50_at_high"]), (700, 200))
        self.assertEqual(load(out, "sim_breakeven.json")[0]["planned"], 0.15)
        cards = {c["n"]: c for c in load(out, "steps.json")}
        self.assertEqual(cards[6]["open_messages"], 1)
        self.assertEqual(cards[7]["open_messages"], 0)
        rec = load(out, "recommendation.json")[0]
        self.assertEqual(rec["mode"], "mixed")
        self.assertEqual(rec["prob_under_ceiling"], 0.55)
        for name in ("steps", "step_view", "checkpoints", "sim_options", "recommendation"):
            walk_missing_are_null(self, load(out, name + ".json"), name)

    def test_budget_choice_id_is_read_as_option(self):
        def mutate(docs, state):
            bc = state["budget_choice"]
            state["budget_choice"] = dict({k: v for k, v in bc.items() if k != "option"}, id=bc["option"])
        m, out = self.build(mutate)
        chosen = [o["option"] for o in load(out, "sim_options.json") if o.get("chosen") and o["variant"] == "main"]
        self.assertEqual(chosen, ["a"])
        self.assertFalse(any("budget_choice" in w["text"] for w in m["validation"]["warnings"]))

    def test_budget_choice_without_option_or_id_warns(self):
        def mutate(docs, state):
            state["budget_choice"] = {"total": 5000}
        m, _ = self.build(mutate)
        self.assertTrue(any('neither "option" nor "id"' in w["text"] for w in m["validation"]["warnings"]))

    def test_missing_paid_daily_file_warns(self):
        """Mixed run on the paid-media basis without raw/09-daily-<paid option>.json: a clear warning, not a silent fallback."""
        def mutate(docs, state):
            d = docs["08-simulation"]["data"] = copy.deepcopy(docs["08-simulation"]["data"])  # the fixture is shared
            d["extra_output"] = "raw/08-sim-output-parts.json"
            d["options"][0]["variants"] = list(d["options"][0].get("variants") or []) + [
                {"label": "paid per part, media only", "results": {"mql": {"p10": 1, "p50": 2, "p90": 3},
                                                                    "cost_per_mql": {"p10": 100, "p50": 200, "p90": 300}}}]
        run = make_run(self.tmp, mutate)
        os.makedirs(os.path.join(run, "raw"), exist_ok=True)
        with open(os.path.join(run, "raw", "08-sim-output-parts.json"), "w") as f:
            json.dump({"options": [{"id": "a-parts", "results": {}, "ceiling_check": {}}]}, f)
        m = bd.build(run, os.path.join(self.tmp, "out"))
        self.assertTrue(any("09-daily-a-parts.json is missing" in w["text"] for w in m["validation"]["warnings"]))

    def test_key_finding_not_in_evidence_is_an_error(self):
        def mutate(docs, state):
            docs["03-ads"]["key_findings"].append({"id": "03-F9", "text": "x", "label": "observed"})
        m, _ = self.build(mutate)
        self.assertTrue(any("03-F9" in e["text"] for e in m["validation"]["errors"]))
        self.assertFalse(m["validation"]["ok"])

    def test_missing_step_file_is_an_error_and_cli_exits_1(self):
        run = make_run(self.tmp)
        os.remove(os.path.join(run, "04-market.json"))
        r = subprocess.run([sys.executable, SCRIPT, run, "--out", os.path.join(self.tmp, "o")],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)
        self.assertIn("04-market.json is missing", r.stdout + r.stderr)  # the pre-check stops before building

    def test_ceiling_as_a_range_builds(self):
        def as_range(docs, state):
            docs["08-simulation"] = copy.deepcopy(docs["08-simulation"])  # the fixture is shared
            c = docs["08-simulation"]["data"].setdefault("ceiling", {"metric": "cost_per_mql", "currency": "EUR"})
            c["value"] = {"low": 300, "high": 450}
        run = make_run(self.tmp, as_range)
        r = subprocess.run([sys.executable, SCRIPT, run, "--out", os.path.join(self.tmp, "o")],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_mixed_run_reads_the_paid_part_as_its_basis(self):
        def paid_part(docs, state):
            docs["08-simulation"] = copy.deepcopy(docs["08-simulation"])  # the fixture is shared
            docs["08-simulation"]["data"]["options"][0]["parts"] = {"paid": {
                "results": {"cost_per_mql": {"p10": 150, "p50": 250, "p90": 500}}, "prob_under_ceiling": 0.7}}
        run = make_run(self.tmp, paid_part)
        out = os.path.join(self.tmp, "o")
        r = subprocess.run([sys.executable, SCRIPT, run, "--out", out], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        row = [o for o in json.load(open(os.path.join(out, "sim_options.json")))
               if o["chosen"] and o["variant"] == "main"][0]
        self.assertEqual((row["cost_per_mql_p50"], row["prob_under_ceiling"], row["basis"]), (250, 0.7, "paid media"))
        self.assertEqual(row["combined_cost_per_mql_p50"], 380)  # paid + organic stays for the one note

    def test_page_never_mixes_two_simulations(self):
        def other_range(docs, state):
            docs["10-recommendation"] = copy.deepcopy(docs["10-recommendation"])  # the fixture is shared
            docs["10-recommendation"]["data"]["expected"]["cost_per_mql"] = {"p10": 100, "p50": 200, "p90": 300}
        run = make_run(self.tmp, other_range)
        out = os.path.join(self.tmp, "o")
        r = subprocess.run([sys.executable, SCRIPT, run, "--out", out], capture_output=True, text=True)
        self.assertIn("differs from the simulation", r.stdout)
        front = json.load(open(os.path.join(out, "front.json")))
        front = front[0] if isinstance(front, list) else front
        self.assertEqual(front["cost_per_mql_p50"], 380)  # the chosen option's own figure, as on the chart

    def test_monitor_suggest_is_a_manager_action_not_a_note(self):
        def notes(docs, state):
            docs["09-monitor"] = copy.deepcopy(docs["09-monitor"])  # the fixture is shared
            docs["09-monitor"]["summary"] = ["Whole-mix daily file not produced: played out per channel."]
            docs["09-monitor"]["data"] = {"options": [{"id": "a", "chosen": True, "actions": [
                {"day": 4, "action": "Holiday: no decision"}, {"day": 7, "action": "Check the day-7 triggers"}]}]}
        run = make_run(self.tmp, notes)
        out = os.path.join(self.tmp, "o")
        bd.build(run, out)
        mon = [r for r in load(out, "rail.json") if r["key"] == "monitor"][0]
        self.assertEqual(mon["suggest"], "Day 7: Check the day-7 triggers")

    def test_dollar_amounts_keep_their_currency(self):
        self.assertEqual(bd.money_eur("cost per MQL about $500-$972"), "cost per MQL about $500-$972")

    def test_ref_to_a_run_not_in_runs_stops_the_build(self):
        run = make_run(self.tmp)
        with open(os.path.join(run, "06-strategy.md"), "a", encoding="utf-8") as f:
            f.write("\nBaseline: runs/2026-01-01-gone/08-simulation.json\n")
        r = subprocess.run([sys.executable, SCRIPT, run, "--out", os.path.join(self.tmp, "o")],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)
        self.assertIn("runs/2026-01-01-gone", r.stdout + r.stderr)

    def test_missing_report_stops_before_building(self):
        run = make_run(self.tmp)
        os.remove(os.path.join(run, "09-monitor.md"))
        r = subprocess.run([sys.executable, SCRIPT, run, "--out", os.path.join(self.tmp, "o")],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)
        self.assertIn("readable report", r.stdout + r.stderr)

    def test_step_newer_than_the_run_is_not_an_error(self):
        """A step added to the lab after this run (not in state.json, no files) builds, marked absent."""
        def drop(docs, state):
            del docs["09-monitor"], state["steps"]["09-monitor"]
        run = make_run(self.tmp, drop)  # make_run writes files only for the docs it keeps
        r = subprocess.run([sys.executable, SCRIPT, run, "--out", os.path.join(self.tmp, "o")],
                           capture_output=True, text=True)
        self.assertNotIn("09-monitor.json: file missing", r.stdout)
        self.assertNotIn("09-monitor: report missing", r.stdout)

    def test_copy_from_the_standard_place(self):
        run = make_run(self.tmp)
        out = os.path.join(self.tmp, "o")
        bd.build(run, out)
        copy = {s["key"]: s for s in load(out, "story.json")}["copy"]
        self.assertEqual([p["name"] for p in copy["variants"]], ["Variant A", "Shared headlines", "Keywords"])
        self.assertEqual(copy["lead"], {"piece": "A", "label": "Headline 1 (pinned)", "main": "Kopf A", "second": "Head A"})
        self.assertEqual(copy["variants"][1]["fields"][0]["main"], "H eins\nH zwei")

    def test_no_copy_is_an_error(self):
        def mutate(docs, state):
            docs["07-copy"]["data"] = {"variants": [{"id": "A", "fields": {"headline": "H2-H12, see md"}}]}
        run = make_run(self.tmp, mutate)
        r = subprocess.run([sys.executable, SCRIPT, run, "--out", os.path.join(self.tmp, "o")],
                           capture_output=True, text=True)
        self.assertEqual(r.returncode, 1)
        self.assertIn("07-copy: no copy", r.stdout)

    def test_no_copy_chosen_at_setup_is_not_an_error(self):
        def mutate(docs, state):
            docs["07-copy"]["data"] = {}
            state["setup"] = {"copy": "none", "custom": [{"label": "Trade fair", "text": "June"}, "Bring samples"]}
        run = make_run(self.tmp, mutate)
        r = subprocess.run([sys.executable, SCRIPT, run, "--out", os.path.join(self.tmp, "o")],
                           capture_output=True, text=True)
        self.assertNotIn("07-copy: no copy", r.stdout)
        copy = {s["key"]: s for s in load(os.path.join(self.tmp, "o"), "story.json")}["copy"]
        self.assertTrue(copy["no_copy"])
        front = load(os.path.join(self.tmp, "o"), "front.json")[0]
        self.assertEqual(front["custom"], ["Trade fair: June", "Bring samples"])  # extras with no field: Custom

    def test_report_outside_project_is_an_error(self):
        def mutate(docs, state):
            docs["02-content"]["report"] = "../../etc/passwd"
        m, out = self.build(mutate)
        self.assertTrue(any("outside the project" in e["text"] for e in m["validation"]["errors"]))
        self.assertFalse(os.path.exists(os.path.join(out, "reports", "02-content.md")))

    def test_warnings_unknown_ref_long_headline_email(self):
        def mutate(docs, state):
            docs["06-strategy"]["headline"] = "x" * 141
        run = make_run(self.tmp, mutate)
        with open(os.path.join(run, "04-market.md"), "a") as f:
            f.write("\nSee [S9] and write to someone@example.com.\n")
        m = bd.build(run, os.path.join(self.tmp, "out"))
        text = json.dumps(m["validation"]["warnings"])
        self.assertIn("S9", text)
        self.assertIn("headline is 141 characters", text)
        self.assertIn("email address", text)

    def test_no_messages_file_shows_none_not_missing(self):
        run = make_run(self.tmp)
        os.remove(os.path.join(run, "messages.json"))
        out = os.path.join(self.tmp, "out")
        bd.build(run, out)
        card = load(out, "steps.json")[0]
        self.assertIsNone(card["open_messages"])
        self.assertIn("open_messages", card["absent"])
        self.assertNotIn("open_messages", card.get("missing", {}))

    def test_non_web_source_url_is_flagged(self):
        def mutate(docs, state):
            docs["01-competitors"]["sources"][0]["url"] = "javascript:alert(1)"
        m, out = self.build(mutate)
        src = [s for s in load(out, "sources.json") if s["step"] == "01-competitors"][0]
        self.assertFalse(src["url_is_web"])



class KeyMetrics(unittest.TestCase):
    """V76: the run data holds the key metrics as one clean list: main metric(s) first, a combined label split, each once."""

    def test_V76_key_metrics_clean_list(self):
        import build_dashboard as bd
        self.assertEqual(bd.LAB["main_metric"], {"growth": ["Cost per MQL"], "awareness": ["Reach", "New visitors"]})
        self.assertEqual(bd.key_metrics(["Reach", "New visitors"], ["reach", "frequency", "new visitors", "CPM"]),
                         ["Reach", "New visitors", "Frequency", "CPM"])
        self.assertEqual(bd.key_metrics(["Reach and new visitors"], ["Reach"]), ["Reach", "New visitors"])
        self.assertEqual(bd.key_metrics(["Cost per MQL"], ["leads", "cost per MQL"], "sign-up"), ["Cost per MQL", "Sign-ups"])
        runs = os.path.join(PLUGIN, "example", "runs")
        for name in sorted(os.listdir(runs)):  # every shipped example, as built
            with tempfile.TemporaryDirectory() as out:
                bd.build(os.path.join(runs, name), out)
                km = load(out, "front.json")[0]["key_metrics"]
            self.assertEqual(len({m.lower() for m in km}), len(km), (name, km))
            self.assertFalse([m for m in km if " and " in m], (name, km))


if __name__ == "__main__":
    unittest.main()


# ---------------------------------------------------------------- front page story (dashboard-plan.md 1.4)

STORY_KEYS = ["research", "messaging", "copy", "channel", "budget", "final"]


def assert_story_cards(tc, story):
    """Each of the six cards shows a recommendation, a why and at least one evidence link, or the
    missing part is flagged MISSING (null + reason). Never a made-up value."""
    tc.assertEqual([r["key"] for r in story], STORY_KEYS)
    tc.assertEqual([r["n"] for r in story], [1, 2, 3, 4, 5, 6])
    for r in story:
        for field in ("recommend", "why"):
            has = r.get(field) not in (None, "", [])
            flagged = field in (r.get("missing") or {})
            tc.assertTrue(has != flagged, "%s.%s: has value %r, flagged %r" % (r["key"], field, has, flagged))
            if flagged:
                tc.assertTrue(r["missing"][field], "%s.%s MISSING without a reason" % (r["key"], field))
        tc.assertGreaterEqual(len(r["evidence"]), 1, r["key"])
        for e in r["evidence"]:
            tc.assertIn(e["view"], ("steps", "evidence", "simulation"))
            if e["view"] == "steps":
                tc.assertIsNotNone(e["step"])
    walk_missing_are_null(tc, story, "story")


class SyntheticStory(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_schema2_run_cards(self):
        run = make_run(self.tmp)
        out = os.path.join(self.tmp, "out")
        bd.build(run, out)
        assert_story_cards(self, load(out, "story.json"))

    def test_empty_recommendation_is_missing_not_invented(self):
        def mutate(docs, state):
            docs["10-recommendation"]["data"] = {}
            docs["06-strategy"]["data"] = {}
            docs["07-copy"]["data"] = {}
        run = make_run(self.tmp, mutate)
        out = os.path.join(self.tmp, "out")
        bd.build(run, out)
        story = load(out, "story.json")
        assert_story_cards(self, story)
        s = {r["key"]: r for r in story}
        for key in ("messaging", "copy", "channel"):
            self.assertIn("recommend", s[key]["missing"], key)
        self.assertIn("variants", s["copy"]["missing"])


class CompanyFolders(unittest.TestCase):
    """company and product come from state.json; runs before company folders derive the company."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_company_and_product_from_state(self):
        run = make_run(self.tmp)
        out = os.path.join(self.tmp, "out")
        m = bd.build(run, out)
        self.assertEqual(m["validation"]["errors"], [])
        r = load(out, "run.json")
        self.assertEqual((r["company"], r["product"]), ("testco", "widget"))
        story = {s["key"]: s for s in load(out, "story.json")}
        self.assertTrue(any("testco's own channels" in w for w in story["research"]["recommend"]))

    def test_step_file_for_another_company_is_an_error(self):
        def mutate(docs, state):
            docs["04-market"]["company"] = "other"
        run = make_run(self.tmp, mutate)
        m = bd.build(run, os.path.join(self.tmp, "out"))
        self.assertIn("company 'other'", json.dumps(m["validation"]["errors"]))

    def test_main_and_second_copy_keys(self):
        def mutate(docs, state):
            docs["10-recommendation"]["data"]["story"] = {"copy": {"recommend": {
                "piece": "variant A", "languages": {"main": "fr", "second": None},
                "main": {"headline": "Titre", "body": "Texte", "cta": "Go"}, "second": None}}}
            docs["07-copy"]["data"] = {"variants": [{"id": "A", "fields": {"headline": "Titre"},
                                                     "fields_second": {"headline": "Title"}}]}
        run = make_run(self.tmp, mutate)
        out = os.path.join(self.tmp, "out")
        bd.build(run, out)
        copy = {s["key"]: s for s in load(out, "story.json")}["copy"]
        self.assertEqual(copy["ad"]["headline"], "Titre")
        self.assertIn("headline_en", copy["ad"]["absent"])  # no second language named: none, not missing
        self.assertEqual(copy["variants"][0]["fields"][0]["second"], "Title")


class StoryFields(unittest.TestCase):
    """Schema-2 run with the story fields (strategist, copywriter, 10-recommendation story):
    the front page shows no MISSING and keeps every value as written."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_story_fields_fill_every_card(self):
        def mutate(docs, state):
            d6 = docs["06-strategy"].setdefault("data", {})
            d6.update({"message": "Lifetime cost, not purchase price.",
                       "audience": {"role": "Production manager", "industry": "Metal", "company_size": "50-499",
                                    "countries": ["DE"]},
                       "message_why": {"text": "Buyers ask about running costs.", "based_on": ["04-F3"]},
                       "channel_why": {"text": "Buyers read trade media.", "based_on": ["04-F9"]},
                       "channels_rejected": [{"channel": "Google Search", "why_not": "CPC too high",
                                              "based_on": ["04-F2"]}]})
            d7 = docs["07-copy"].setdefault("data", {})
            d7.update({"hook_why": {"text": "Cost is the first question.", "based_on": ["06-D3"]},
                       "cta_why": {"text": "A download fits the MQL path.", "based_on": ["06-D4"]}})
            d10 = docs["10-recommendation"].setdefault("data", {})
            d10["story"] = {
                "research": {"findings": [{"text": "F one", "based_on": ["01-F1"]},
                                          {"text": "F two", "based_on": ["04-F5"]},
                                          {"text": "F three", "based_on": ["05-F3"]}],
                             "partial": "Social blocked."},
                "copy": {"recommend": {"for_option": "test", "piece": "listing",
                                       "de": {"headline": "Was kostet ein Roboter?", "body": "Text.", "cta": "Laden"},
                                       "en": {"headline": "What does a robot cost?", "body": "Text.", "cta": "Get it"}},
                         "based_on": ["07-F2"]}}
        run = make_run(self.tmp, mutate)
        out = os.path.join(self.tmp, "out")
        bd.build(run, out)
        story = load(out, "story.json")
        assert_story_cards(self, story)
        s = {r["key"]: r for r in story}
        for key in ("research", "messaging", "copy"):
            self.assertNotIn("why", s[key].get("missing", {}), key)
        self.assertEqual(s["research"]["why"], ["F one", "F two", "F three"])
        self.assertEqual(s["research"]["partial"], "Social blocked.")
        self.assertEqual(s["messaging"]["why"], "Buyers ask about running costs.")
        self.assertEqual(s["messaging"]["based_on"], ["04-F3"])
        self.assertEqual(s["copy"]["recommend"], "listing for option test")
        self.assertEqual((s["copy"]["ad"]["headline"], s["copy"]["ad"]["headline_en"]),
                         ("Was kostet ein Roboter?", "What does a robot cost?"))
        self.assertEqual(s["copy"]["why"], "Cost is the first question.")
        self.assertEqual(s["copy"]["why_cta"], "A download fits the MQL path.")
        self.assertNotIn("why", s["copy"].get("derived", {}))
        self.assertIn("Rejected at strategy: Google Search: CPC too high", s["channel"]["beat"])
        why = s["channel"]["why"]
        self.assertEqual((why if isinstance(why, list) else [why])[0], "Buyers read trade media.")

    def test_old_runs_keep_working_without_story_fields(self):
        run = make_run(self.tmp)
        out = os.path.join(self.tmp, "out")
        bd.build(run, out)
        s = {r["key"]: r for r in load(out, "story.json")}
        self.assertIn("story field added", s["messaging"]["missing"]["why"])


class ProductBrand(unittest.TestCase):
    """The brand audit box: the campaign product's positioning and USP from 05-brand.json
    data.products (brand file product sections, added 2026-11-21)."""

    PRODUCTS = [
        {"product": "widget", "name": "Widget", "positioning": "Widgets for small plants.",
         "usp": "Runs ten years without service.", "usp_label": "observed",
         "vs_competitors": {"text": "Simpler than the cobot segment.", "segment": "cobots", "label": "inferred",
                            "based_on": ["01-competitors: Acme, 2026-12-01"], "status": "done"},
         "audience": "Plant managers", "core_messages": [{"message": "Durable", "proof_points": ["P1"]}],
         "proof_strength": "strong", "proof_note": "Every message has current proof.", "last_checked": "2026-12-01"},
        {"product": "gadget", "name": "Gadget", "positioning": "Gadgets for labs.", "usp": "Learns tasks.",
         "usp_label": "inferred",
         "vs_competitors": {"text": None, "label": "inferred", "based_on": [], "status": "pending"},
         "proof_strength": "weak", "proof_note": "Weak: key claims unclear.", "last_checked": "2026-12-01"}]

    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def box(self, mutate):
        run = make_run(self.tmp, mutate)
        out = os.path.join(self.tmp, "out")
        bd.build(run, out)
        steps = {s["step"]: s for s in load(out, "step_view.json")}
        walk_missing_are_null(self, steps["05-brand"], "05-brand")
        return steps["05-brand"]["product_brand"]

    def test_run_product_section_is_shown(self):
        def mutate(docs, state):
            docs["05-brand"].setdefault("data", {})["products"] = copy.deepcopy(self.PRODUCTS)
        p = self.box(mutate)
        self.assertEqual(p["product"], "widget")
        self.assertIn("state.json", p["derived"]["product"])
        self.assertEqual(p["positioning"], "Widgets for small plants.")
        self.assertEqual(p["usp"], "Runs ten years without service.")
        self.assertEqual(p["proof_strength"], "strong")
        self.assertEqual(p["vs_competitors"]["label"], "inferred")
        self.assertNotIn("missing", p)

    def test_strategy_product_wins_and_pending_competitor_line_is_missing(self):
        def mutate(docs, state):
            state["product"] = "all"
            docs["05-brand"].setdefault("data", {})["products"] = copy.deepcopy(self.PRODUCTS)
            docs["06-strategy"].setdefault("data", {})["product"] = "gadget"
        p = self.box(mutate)
        self.assertEqual(p["product"], "gadget")
        self.assertEqual((p["usp"], p["usp_label"], p["proof_strength"]), ("Learns tasks.", "inferred", "weak"))
        self.assertIn("pending", p["missing"]["vs_competitors"])

    def test_all_products_without_strategy_pick_is_missing(self):
        def mutate(docs, state):
            state["product"] = "all"
            docs["05-brand"].setdefault("data", {})["products"] = copy.deepcopy(self.PRODUCTS)
        p = self.box(mutate)
        self.assertIsNone(p["product"])
        self.assertIn("product", p["missing"])
        self.assertIsNone(p["positioning"])

    def test_old_brand_file_without_products_is_missing(self):
        p = self.box(None)
        self.assertEqual(p["product"], "widget")
        self.assertIn("no data.products", p["missing"]["positioning"])
        self.assertIn("no data.products", p["missing"]["usp"])


class BreakevenLine(unittest.TestCase):
    """Budget card: one break-even line from the chosen option's deal_breakeven (playbook §6 item 6).
    The EUR 60,000 / 40% values are test fixtures only, not any company's numbers."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def budget_card(self, deal):
        def mutate(docs, state):
            if deal is not None:  # copy: SIM_DATA is shared with other tests
                data = docs["08-simulation"]["data"]
                opts = [dict(data["options"][0], deal_breakeven=deal)] + data["options"][1:]
                docs["08-simulation"]["data"] = dict(data, options=opts)
        run = make_run(self.tmp, mutate)
        out = os.path.join(self.tmp, "out")
        bd.build(run, out)
        return {r["key"]: r for r in load(out, "story.json")}["budget"]

    def test_numbers_hand_checked(self):
        # cost 3,000: 3,000 / (60,000 x 0.40 = 24,000) = 0.125 -> 1 deal; one deal from 3,000 / 0.40 = 7,500
        b = self.budget_card({
            "status": "assumption", "missing_inputs": [], "cost_basis": "spend",
            "campaign_cost": {"p50": 3000, "p90": 3000},
            "deal_value": {"low": 60000.0, "high": 60000.0, "type": "assumption", "source": "test fixture"},
            "gross_margin": {"low": 0.4, "high": 0.4, "type": "assumption", "source": "test fixture"},
            "gross_profit_per_deal": {"low": 24000, "high": 24000}, "deals_exact": {"low": 0.125, "high": 0.125},
            "deals_to_break_even": {"low": 1, "high": 1}, "deal_value_for_one_deal": {"low": 7500, "high": 7500}})
        self.assertEqual(b["breakeven_status"], "assumption")
        self.assertTrue(b["breakeven"].startswith("1 closed deal pays back EUR 3,000"), b["breakeven"])
        self.assertIn("from a deal value of EUR 7,500, at EUR 60,000 deal value and 40% gross margin",
                      b["breakeven"])
        self.assertIn("breakeven", b["derived"])

    def test_missing_shows_formula_not_a_number(self):
        b = self.budget_card({
            "status": "missing", "missing_inputs": ["deal_value", "gross_margin"], "cost_basis": "spend",
            "campaign_cost": {"p50": 3000, "p90": 3000}, "deal_value": "MISSING", "gross_margin": "MISSING",
            "deals_to_break_even": "MISSING", "deal_value_for_one_deal": "MISSING"})
        self.assertIsNone(b["breakeven"])
        self.assertIn("Connect HubSpot for your deal values (deal value, gross margin", b["missing"]["breakeven"])  # W2
        self.assertIn("campaign cost ÷ (deal value × gross margin)", b["missing"]["breakeven"])

    def test_run_without_the_view_is_missing(self):
        b = self.budget_card(None)
        self.assertIsNone(b["breakeven"])
        self.assertIn("no break-even view", b["missing"]["breakeven"])


# ------------------------------------------------------------------ front page (briefing)

# The front dataset's briefing fields (the list the old page template drew, kept as the contract when the template went, V68).
FRONT_FIELDS = sorted("""assumptions audience key_metrics breakeven breakeven_label budget_daily budget_total ceiling_value channel company_name
conditions confirm_more cost_per_mql_p10 cost_per_mql_p50 cost_per_mql_p90 days fallback fallback_budget
fallback_cost_per_mql_p50 fallback_days fallback_prob_pct goal messages_open mode mql_floor mql_p10 mql_p50 mql_p90 offer
option partial partial_count prob_under_ceiling_pct product_name research_count runs schema_note started status
target_high target_low target_status updated verdict""".split())


def front_fields():
    """Every briefing field the front dataset must hold."""
    return FRONT_FIELDS


def assert_traced(tc, row, fields, where):
    """Each field is in the row; it holds a value, or it is listed MISSING (with a reason) or absent."""
    for f in fields:
        tc.assertIn(f, row, "%s.%s not built" % (where, f))
        has = row[f] not in (None, "", [])
        listed = f in (row.get("missing") or {}) or f in (row.get("absent") or {})
        tc.assertTrue(has or listed, "%s.%s is empty but not listed MISSING or absent" % (where, f))
        tc.assertFalse(has and f in (row.get("missing") or {}), "%s.%s has a value but is listed MISSING" % (where, f))
        if f in (row.get("missing") or {}):
            tc.assertTrue(row["missing"][f], "%s.%s MISSING without a reason" % (where, f))


def write_inputs(run):
    project = os.path.dirname(os.path.dirname(run))
    with open(os.path.join(project, "companies", "testco", "inputs.md"), "w") as f:
        f.write("# testco\n\n## Company profile\n\n| Field | Value | Status | Source |\n|---|---|---|---|\n"
                "| Company name | Test Company | observed | site |\n\n"
                "| Slug | Product line | What it is | Segments | Status | Source |\n|---|---|---|---|---|---|\n"
                "| widget | Widget One | A widget | small | assumption | brief |\n\n"
                "## 1. MQL definition\n\n| Value | Status | Source |\n|---|---|---|\n"
                "| A lead that asks for a demo. | confirmed — sales, 2026-12-01 | brief |\n")


class AllNewFieldsFront(unittest.TestCase):
    """A schema-2 run with every field added since the first run (story fields, product sections,
    break-even view): the front page shows no MISSING."""

    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    @staticmethod
    def mutate(docs, state):
        docs["01-competitors"]["data"] = {"competitors": [{"rank": 1, "name": "Acme"}, {"rank": 2, "name": "Beta"}],
                                               "gaps_openings": ["No vendor talks about running cost."]}
        docs["02-content"]["data"] = {"competitors": [{"name": "Acme", "score": 7.5, "channels": []},
                                                      {"name": "Beta", "score": 3.0, "channels": []}],
                                      "content_gaps": ["Running-cost content in the main language"]}
        docs["04-market"]["data"] = {"cost_per_mql": [
            {"channel": "Trade media", "low": 180, "high": 420, "currency": "EUR", "region": "EU", "basis": "derived", "sources": ["S1"]},
            {"channel": "Search", "low": 350, "high": 800, "currency": "USD", "region": "US", "basis": "derived", "sources": ["S1"]}]}
        docs["05-brand"]["data"] = {"positioning": "Brand line.", "proof_points": [{"id": "P1"}], "offers": [{"offer": "Guide"}],
                                    "products": copy.deepcopy(ProductBrand.PRODUCTS)}
        docs["06-strategy"]["data"] = {
            "product": "widget", "goal": "growth", "message": "Lifetime cost, not purchase price.",
            "channels": ["Trade media"], "formats": ["Newsletter ads"],
            "audience": {"role": "Plant manager", "industry": "Metal", "company_size": "50-499", "countries": ["DE"]},
            "message_why": {"text": "Buyers ask about running costs.", "based_on": ["04-F1"]},
            "channel_why": {"text": "Buyers read trade media.", "based_on": ["04-F1"]},
            "channels_rejected": [{"channel": "Search", "why_not": "CPC too high", "based_on": ["04-F1"]}],
            "assumptions": [{"name": "test_budget_eur", "value": {"low": 2000, "high": 4000}, "source": "assumption (inputs §3)"}]}
        docs["07-copy"]["data"] = {
            "language": "de", "languages": ["de", "en"], "test_variable": "hook", "test_channel": "newsletter",
            "variants": [{"id": "A", "fields": {"headline": "Was kostet es?", "body": "Text.", "cta": "Laden"},
                          "fields_second": {"headline": "What does it cost?", "body": "Text.", "cta": "Get it"}}],
            "hook_why": {"text": "Cost is the first question.", "based_on": ["06-D1"]},
            "cta_why": {"text": "A download fits the MQL path.", "based_on": ["06-D1"]}}
        docs["07-verify"]["data"] = {"verdict": "ready", "counts": {"pass": 10, "fail": 0, "unknown": 1}}
        docs["08-media-plan"]["data"] = {"floor": {"min_conversions": 30, "note": "30 MQLs need about EUR 12,000"}}
        sim = copy.deepcopy(SIM_DATA)
        sim["options"][0]["deal_breakeven"] = {
            "status": "assumption", "missing_inputs": [], "cost_basis": "spend",
            "campaign_cost": {"p50": 3000, "p90": 3000},
            "deal_value": {"low": 60000.0, "high": 60000.0}, "gross_margin": {"low": 0.4, "high": 0.4},
            "deals_to_break_even": {"low": 1, "high": 1}, "deal_value_for_one_deal": {"low": 7500, "high": 7500}}
        sim["breakeven_sweep_p50_cost_per_mql"] = {"rate": [0.1, 0.15, 0.2], "a": [600, 400, 300]}
        docs["08-simulation"]["data"] = sim
        rec = copy.deepcopy(REC_DATA)
        rec.update({"to_confirm": ["Terms in writing", "Real MQL rate"], "stop_rules": ["Fewer than 5 leads by day 14"],
                    "top_sensitivities": ["lead_to_mql"]})
        rec["story"] = {
            "research": {"findings": [{"text": "F one", "based_on": ["01-F1"]}, {"text": "F two", "based_on": ["04-F1"]},
                                      {"text": "F three", "based_on": ["05-F1"]}], "partial": "Social blocked."},
            "copy": {"recommend": {"for_option": "a", "piece": "variant A", "languages": {"main": "de", "second": "en"},
                                   "main": {"headline": "Was kostet es?", "body": "Text.", "cta": "Laden"},
                                   "second": {"headline": "What does it cost?", "body": "Text.", "cta": "Get it"}},
                     "based_on": ["07-F1"]}}
        docs["10-recommendation"]["data"] = rec

    def test_no_missing_on_the_front_page(self):
        run = make_run(self.tmp, self.mutate)
        write_inputs(run)
        out = os.path.join(self.tmp, "out")
        m = bd.build(run, out)
        self.assertEqual(m["validation"]["errors"], [])
        front = load(out, "front.json")[0]
        rail = load(out, "rail.json")
        self.assertNotIn("missing", front, front.get("missing"))
        assert_traced(self, front, front_fields(), "front")
        for r in rail:
            self.assertNotIn("missing", r, (r["key"], r.get("missing")))
            self.assertEqual(r["notes"], [], r["key"])
            assert_traced(self, r, ("found", "suggest", "decision"), "rail." + r["key"])
        brand = [r for r in rail if r["lab"] == "05-brand"][0]
        self.assertEqual(brand["product"]["missing"], {})
        self.assertEqual(brand["suggest"], "Widgets for small plants.")
        self.assertEqual((front["company_name"], front["product_name"]), ("Test Company", "Widget One"))
        self.assertNotIn("MQL definition", front["assumptions"])          # confirmed in the inputs file
        self.assertIn("test budget €2,000–4,000", front["assumptions"])
        self.assertTrue(front["breakeven"].startswith("1 closed deal pays back EUR 3,000"))
        self.assertIn("fallback", front["absent"])                         # none named: none, not MISSING
        self.assertEqual(front["messages_open"], 1)
        self.assertEqual(len(load(out, "front_sens.json")), 1)
        self.assertEqual(len(load(out, "market_cpm.json")), 2)


