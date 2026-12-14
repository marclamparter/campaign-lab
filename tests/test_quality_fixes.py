"""The Cohere replay fixes (rules.md V135-V139, docs/handover.md Q1-Q5): every funnel balanced in one call, the media
planner's unsourced changes kept at the sourced value, a channel's cost move flagged, copy without proof flagged, and
the strategist's 5-minute budget."""
import inspect
import _lab  # noqa: E402
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

from _lab import PLUGIN, PROJECT, SCRIPTS
import check_step  # noqa: E402
import plan_draft  # noqa: E402
import sim_files  # noqa: E402
import simulate as sim  # noqa: E402
import timing  # noqa: E402

NEW, OLD = "1.2.0-dev.8", "1.2.0-dev.7"
EX = os.path.join(PLUGIN, "example", "runs")


def read(*p):
    return open(os.path.join(PLUGIN, *p), encoding="utf-8").read()


class Funnels(unittest.TestCase):
    """V135 (Q1): --balance balances every option of the input and gives one row per funnel."""

    @classmethod
    def setUpClass(cls):
        d = json.load(open(os.path.join(EX, "example-perplexity-search-api", "raw", "08-sim-input.json"), encoding="utf-8"))
        d["balance"] = {"option": "tldr-weighted", "locks": {"budget": True, "target": False, "days": False}}
        cls.path = os.path.join(PROJECT, "runs", "quality-funnels.json")
        os.makedirs(os.path.dirname(cls.path), exist_ok=True)
        json.dump(d, open(cls.path, "w", encoding="utf-8"))
        cls.ids = [o["id"] for o in d["options"]]
        cls.r = sim.run_balance(cls.path, runs=1000)

    def test_V135_a_row_per_funnel_at_the_plans_target(self):
        rows = self.r["funnels"]
        self.assertEqual([f["id"] for f in rows], self.ids)
        judged = self.r["target_set"] or self.r["target"]
        for f in rows:
            self.assertEqual(f["target"], judged)
            for k in ("chance", "volume", "cost_per_result_p50"):
                self.assertIsNotNone(f[k], (f["id"], k))
        self.assertEqual(rows[0]["chance"], self.r["pick"]["chance"])
        self.assertTrue(any(l.startswith("  funnel tldr-only:") for l in sim.balance_lines(self.r)))

    def test_V135_one_option_has_no_rows(self):
        d = json.load(open(self.path, encoding="utf-8"))
        d["options"] = d["options"][:1]
        p = self.path.replace(".json", "-one.json")
        json.dump(d, open(p, "w", encoding="utf-8"))
        self.assertNotIn("funnels", sim.run_balance(p, runs=1000))


def part(pid, budget, **assumptions):
    return {"id": pid, "channel": pid, "buying": "cpc", "budget": budget, "days": 56, "assumptions": assumptions}


class Run(unittest.TestCase):
    """A run folder with a strategy balance, the planner's sim input and media plan."""

    def setUp(self):
        self.root = tempfile.mkdtemp(prefix="cl-quality-")
        self.addCleanup(shutil.rmtree, self.root, True)
        self.run_dir = os.path.join(self.root, "runs", "r")
        os.makedirs(os.path.join(self.run_dir, "raw"))
        os.makedirs(os.path.join(self.root, "companies", "acme"))
        self.st = {"plugin_version": NEW, "company": "acme", "product": "p", "effort": "full", "mode": "paid",
                   "setup": {"goal": "growth"}}
        self.write("state.json", self.st)
        base = [part("linkedin", 18000, cpc={"low": 8, "high": 16, "source": "S20 04-market"}),
                part("google", 8000, ctr={"low": 0.03, "high": 0.06, "source": "assumption (non-brand search)"},
                     click_to_lead={"low": 0.03, "high": 0.08, "source": "assumption (gated demo)"})]
        self.write("raw/06-strategy-balance-input.json", {"goal": "growth", "options": [{"id": "test", "mix": base}],
                                                          "balance": {"option": "test"}})
        self.write("raw/06-strategy-balance.json", {"pick": {"parts": [
            {"part": "linkedin", "budget": 18000, "results_p50": 29}, {"part": "google", "budget": 8000, "results_p50": 7.39}]}})
        self.write("06-strategy.json", {"data": {"balance": {"source": "raw/06-strategy-balance.json"}, "proof_points": ["P1"]}})
        new = json.loads(json.dumps(base))
        new[0]["assumptions"]["cpc"] = {"low": 10, "high": 18, "source": "assumption: higher"}  # checked below: kept
        new[1]["assumptions"]["ctr"] = {"low": 0.02, "high": 0.05, "source": "assumption: no sourced CTR this run"}
        new[1]["assumptions"]["click_to_lead"] = {"low": 0.025, "high": 0.04, "source": "benchmarks/channels.md [S9]"}
        self.write("raw/08-sim-input.json", {"goal": "growth", "drafted_from": "raw/06-strategy-balance.json",
                                             "options": [{"id": "test", "mix": new}]})
        self.media({"input_checks": [{"assumption": "linkedin.cpc", "result": "pass"}],
                    "options": [{"id": "test", "recommended": True}]})

    def write(self, name, obj):
        with open(os.path.join(self.run_dir, name), "w", encoding="utf-8") as fh:
            json.dump(obj, fh)

    def load(self, name):
        return json.load(open(os.path.join(self.run_dir, name), encoding="utf-8"))

    def media(self, data):
        self.write("08-media-plan.json", {"data": data})
        return data


class KeepSourced(Run):
    """V136 (Q2): an unsourced change goes back to the balance input's value, a soft flag, never a stop."""

    def test_V136_only_the_unsourced_change_is_kept_back(self):
        self.assertEqual(plan_draft.unsourced_changes(self.run_dir), ["test/google.ctr"])
        flags = check_step.quality_problems(self.run_dir, "08-media-plan", self.load("08-media-plan.json"), self.st)
        self.assertTrue(any("google.ctr was changed" in f for f in flags))
        self.assertEqual(plan_draft.unsourced_changes(self.run_dir, fix=True), ["test/google.ctr"])
        cfg = self.load("raw/08-sim-input.json")
        g = cfg["options"][0]["mix"][1]["assumptions"]
        self.assertEqual(g["ctr"], {"low": 0.03, "high": 0.06, "source": "assumption (non-brand search)"})
        self.assertEqual(g["click_to_lead"]["low"], 0.025, "a sourced change stays")
        self.assertEqual(cfg["options"][0]["mix"][0]["assumptions"]["cpc"]["low"], 10, "a passed check keeps it")
        self.assertEqual(cfg["kept_sourced"], ["test/google.ctr"])
        self.assertEqual(plan_draft.unsourced_changes(self.run_dir), [])
        flags = check_step.quality_problems(self.run_dir, "08-media-plan", self.load("08-media-plan.json"), self.st)
        self.assertTrue(any("kept the balance input's sourced value" in f for f in flags))
        for f in flags:
            self.assertEqual(check_step.classify(f)["level"], "soft", f)

    def test_V136_the_cli_and_the_guard(self):
        out = subprocess.run([sys.executable, os.path.join(SCRIPTS, "plan_draft.py"), self.run_dir, "--keep-sourced"],
                             capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("flag: test/google.ctr", out.stdout)

        def guard(cmd):
            call = {"tool_name": "Bash", "tool_input": {"command": cmd}, "cwd": PROJECT}
            return subprocess.run([sys.executable, "-I", os.path.join(SCRIPTS, "guard_write.py"), "media-planner"],
                                  input=json.dumps(call), capture_output=True, text=True,
                                  env=dict(os.environ, CLAUDE_PROJECT_DIR=PROJECT)).returncode
        self.assertEqual(guard("cl-plan runs/r --keep-sourced"), 0)
        self.assertEqual(guard("cl-plan runs/r --force"), 2)

    def test_V136_simfiles_applies_it_before_the_final_simulation(self):
        src = inspect.getsource(sim_files.run_files)
        self.assertLess(src.index("unsourced_changes(run, fix=True)"), src.index("simulate.run(inp"))


class CostMove(Run):
    """V137 (Q3): Google $1,083 per MQL in the strategy, $612 in the media plan, no checked source."""

    def sim(self, google, linkedin=640):
        self.write("raw/08-media-plan-sim.json", {"options": [{"id": "test", "kind": "paid", "mix": [
            {"id": "test/linkedin", "results": {"cost_per_mql": {"p50": linkedin}}},
            {"id": "test/google", "results": {"cost_per_mql": {"p50": google}}}]}]})

    def flags(self):
        return check_step.cost_move_problems(self.run_dir, self.load("08-media-plan.json")["data"], self.st)

    def test_V137_cohere_google(self):
        self.sim(612)
        got = self.flags()
        self.assertEqual(len(got), 1, got)
        self.assertIn("google's cost per result moves from 1083", got[0])
        self.assertEqual(check_step.classify(got[0])["level"], "soft")

    def test_V137_a_checked_channel_or_a_small_move_passes(self):
        self.sim(900)
        self.assertEqual(self.flags(), [])
        self.sim(612)
        self.media({"input_checks": [{"assumption": "google.cpc", "result": "fail", "resourced": {"low": 9}}],
                    "options": [{"id": "test", "recommended": True}]})
        self.assertEqual(self.flags(), [])


class CopyProof(Run):
    """V138 (Q4): a piece with a body and no proof tag, while the strategy has proof points, is flagged."""

    def copy(self, pieces):
        return {"step": "07-copy", "data": {"copy": {"pieces": pieces}}}

    def test_V138_piece_without_proof(self):
        doc = self.copy([
            {"id": "A", "fields": [{"label": "Headline", "main": "Ship agents"}, {"label": "Body", "main": "Run it in your cloud."}]},
            {"id": "B", "fields": [{"label": "Body", "main": "Private by design {P1}"}]},
            {"id": "seo", "group": "seo", "fields": [{"label": "Meta descriptions", "main": "x"}]},
            {"id": "C", "fields": [{"label": "Headline", "main": "No body here"}]}])
        got = check_step.quality_problems(self.run_dir, "07-copy", doc, self.st)
        self.assertEqual(len(got), 1, got)
        self.assertIn("'A' cites no proof point", got[0])
        self.assertEqual(check_step.classify(got[0])["level"], "soft")
        self.write("06-strategy.json", {"data": {"proof_points": []}})
        self.assertEqual(check_step.quality_problems(self.run_dir, "07-copy", doc, self.st), [])

    def test_V138_gated_on_the_version(self):
        for v, want in ((NEW, True), (OLD, False)):
            self.write("state.json", dict(self.st, plugin_version=v))
            self.write("06-strategy.json", {"data": {"proof_points": ["P1"], "copy_pieces": ["A"]}})
            doc = {"schema": "campaign-lab/step@2", "step": "07-copy", "agent": "copywriter", "company": "acme",
                   "product": "p", "status": "complete", "headline": "h", "summary": [],
                   "data": {"copy": {"pieces": [{"id": "A", "fields": [{"label": "Body", "main": "Run it in your cloud."}]}]}}}
            self.write("07-copy.json", doc)
            hard, warnings = check_step.check(self.run_dir, "07-copy")
            self.assertEqual(any("cites no proof point" in w for w in warnings), want, (v, hard, warnings))
            self.assertFalse(any("cites no proof point" in h for h in hard))

    def test_V138_numbers_by_code_in_briefs_and_copy(self):
        self.assertIn("A brief never types a number (V138)", read("skills", "run", "SKILL.md"))
        cw = read("agents", "copywriter.md")
        self.assertIn("Numbers from code only (V138)", cw)
        self.assertIn("gated_why", cw)


class Strategist(unittest.TestCase):
    """V139 (Q5) and V135, V136 in the agent files."""

    def test_V140_nine_minutes_full_five_quick(self):
        self.assertEqual(timing.BUDGETS["full"]["06-strategy"], 9)
        self.assertEqual(timing.BUDGETS["quick"]["06-strategy"], 5)
        self.assertRegex(read("reference", "effort-levels.md"), r"(?m)^\| strategist \| 9 / .*\| 5 / ")

    def test_V135_V139_strategist_relies_on_the_one_call(self):
        s = read("agents", "strategist.md")
        self.assertIn("Never leave a funnel for step 8", s)
        self.assertIn("one call for every funnel", s)
        self.assertIn("none is typed from judgement (V139)", s)

    def test_V136_media_planner_looks_up_first(self):
        s = read("agents", "media-planner.md")
        self.assertLess(s.index("1. **Look up first (V89, V136).**"), s.index("2. **Edit the draft**"))
        self.assertIn("`cl-plan <run> --keep-sourced`", s)

    def test_rules_have_sources(self):
        rules = _lab.rules()
        for n, q in ((135, "Q1"), (136, "Q2"), (137, "Q3"), (138, "Q4"), (139, "Q5")):
            line = next(l for l in rules.splitlines() if l.startswith("- **V%d." % n))
            self.assertIn("Cohere replay 2026-12-06, %s" % q, line)


if __name__ == "__main__":
    unittest.main()


class ReplayTwoFixes(unittest.TestCase):
    """Cohere replay 2 (2026-12-06): gated_why numbers, unsourced draft numbers, the checkpoint currency."""

    def test_numbers_in_gated_why_are_a_soft_flag(self):
        c = check_step.classify("FIX: 07-copy.json data.offer gated_why names numbers: say why in words; "
                                "checkpoint 2 shows the funnel numbers from code (V138).")
        self.assertEqual(c["level"], "soft", c)

    def test_draft_labels_numbers_carried_without_a_source(self):
        node = {"ctr_by_position": {"4": {"low": 0.04, "high": 0.09}}, "cpc": {"low": 5, "high": 9, "source": "S20"}}
        plan_draft._label_unsourced(node, "assumption (carried)")
        self.assertEqual(node["ctr_by_position"]["4"]["source"], "assumption (carried)")
        self.assertEqual(node["cpc"]["source"], "S20")

    def test_checkpoint_currency_from_setup(self):
        import checkpoint_summary
        run = tempfile.mkdtemp()
        with open(os.path.join(run, "state.json"), "w") as f:
            json.dump({"setup": {"goal": "growth"}, "setup_answers": [
                {"topic": "currency", "question": "Currency?", "answer": "$ (recommended)"}]}, f)
        self.assertEqual(checkpoint_summary.ctx(run)[2], "USD")
        shutil.rmtree(run, True)


class ReadingChecks(unittest.TestCase):
    """V140: the strategy cites every research step; the copy spreads its proof points (soft flags)."""

    def _run(self, files):
        run = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, run, True)
        for name, doc in files.items():
            with open(os.path.join(run, name), "w") as f:
                json.dump(doc, f)
        return run

    def test_strategy_flags_a_research_step_it_never_cites(self):
        run = self._run({"01-competitors.json": {}, "02-content.json": {}, "05-brand.json": {}})
        doc = {"data": {"why": "From 01-F3 and P4."}}
        p = check_step.quality_problems(run, "06-strategy", doc, {"mode": "paid"})
        self.assertEqual([x for x in p if "no finding" in x],
                         ["FIX: 06-strategy.json cites no finding from 02-content.json: read it and use what changes a "
                          "decision (rules.md, V140)."])
        self.assertEqual(check_step.classify(p[0])["level"], "soft")

    def test_copy_flags_a_single_proof_point(self):
        run = self._run({"06-strategy.json": {"data": {"proof_points": ["P1", "P4", "P9"]}}})
        one = {"data": {"copy": {"pieces": [{"id": "a", "fields": [{"label": "Body", "main": "Runs on-prem {P4}"}]}]}}}
        two = {"data": {"copy": {"pieces": [{"id": "a", "fields": [{"label": "Body", "main": "On-prem {P4}, fast {P1}"}]}]}}}
        p = [x for x in check_step.quality_problems(run, "07-copy", one, {"mode": "paid"}) if "only one" in x]
        self.assertEqual(len(p), 1)
        self.assertEqual(check_step.classify(p[0])["level"], "soft")
        self.assertEqual([x for x in check_step.quality_problems(run, "07-copy", two, {"mode": "paid"}) if "only one" in x], [])
