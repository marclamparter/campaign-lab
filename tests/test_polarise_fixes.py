"""The Polarise run fixes (rules V165-V172, 2026-12-14): every chosen key metric on the page and loud dashboard
failures (V165), one user-requested research pass per agent (V166), no channel dropped for missing data, big outlets
weighed and a bigger option (V167), proof notes beside the copy and local-language quotes (V168, V169), share of voice
offered for awareness and PR runs (V171), passes closed when agents stop (V172). The rules split (V170) is in
test_rules_split.py."""
import contextlib
import io
import json
import re
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

import _lab  # noqa: F401
from _lab import PLUGIN, SCRIPTS
import check_step  # noqa: E402
import timing  # noqa: E402

V7 = os.path.join(PLUGIN, "dashboard", "v7-publish")
sys.path.insert(0, V7)
TIME = os.path.join(SCRIPTS, "timing.py")
GUARD = os.path.join(SCRIPTS, "guard_write.py")
NEW = "1.2.6"


def run(args, cwd, stdin=None):
    e = dict(os.environ, CLAUDE_PROJECT_DIR=cwd)
    return subprocess.run([sys.executable, "-I"] + args, cwd=cwd, input=stdin, capture_output=True, text=True, env=e)


def save(obj, *p):
    os.makedirs(os.path.dirname(os.path.join(*p)), exist_ok=True)
    json.dump(obj, open(os.path.join(*p), "w", encoding="utf-8"), ensure_ascii=False)


class Project(unittest.TestCase):
    def setUp(self):
        self.root = os.path.realpath(tempfile.mkdtemp(prefix="cl-polarise-"))
        self.run_dir = os.path.join(self.root, "runs", "2026-12-14-acme-run")
        os.makedirs(self.run_dir)
        self.st = {"plugin_version": NEW, "company": "acme", "effort": "full", "setup": {"goal": "awareness"}}
        save(self.st, self.run_dir, "state.json")

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def time(self, *a):
        return run([TIME, self.run_dir] + list(a), self.root)

    def hook(self, **ev):
        return run([TIME, "--hook"], self.root, json.dumps(ev))

    def guard(self, call, agent=None):
        return run([GUARD] + ([agent] if agent else []), self.root, json.dumps(dict(call, cwd=self.root)))

    def passes(self):
        return json.load(open(os.path.join(self.run_dir, "timing" + ".json")))["passes"]


class Dashboard(unittest.TestCase):
    """V165."""

    def test_mql_allowed_when_the_owner_chose_it(self):
        import overlap
        page = '<script type="application/json" id="cl-preview-data">%s</script>' % json.dumps({"front": [
            {"cl_run": "1", "goal": "awareness", "key_metrics": ["Reach", "MQLs"]},
            {"cl_run": "2", "goal": "awareness", "key_metrics": ["Reach", "New visitors"]},
            {"cl_run": "3", "goal": "growth", "key_metrics": ["Cost per MQL"]}]})
        self.assertEqual(overlap.awareness_runs(page), {"2"})
        self.assertEqual(overlap.key_metrics(page)["1"], ["Reach", "MQLs"])

    def test_a_chosen_key_metric_left_off_the_grid_is_a_guideline(self):
        """V165 is a guideline: the build's own check (measure) passes; overlap.guideline reports it for the release test."""
        import overlap
        probe = {"found": True, "overlap": 0, "label_clash": 0, "mql": ["MQLs —"], "km": ["Reach", "MQLs"],
                 "shift": 0, "moved": 0, "frames": 5}
        dom = '<pre id="cl-overlap">%s</pre>' % json.dumps(probe).replace('"', "&quot;")
        real = overlap.chrome
        overlap.chrome = lambda cmd, *a, **k: dom
        try:
            self.assertIsNone(overlap.measure("/x.html", "1", 1440, 900, False, ["Reach", "MQLs", "Share of voice"]))
            self.assertEqual(overlap.guideline("/x.html", "1", ["Reach", "MQLs"]), [])
            self.assertEqual(overlap.guideline("/x.html", "1", ["Reach", "Share of voice"]),
                             ["run 1: key metric chosen but not shown: Share of voice"])
            self.assertIn("shows MQL", overlap.measure("/x.html", "2", 1440, 900, True, ["Reach"]))
        finally:
            overlap.chrome = real

    def test_the_grid_draws_every_key_metric(self):
        js = open(os.path.join(V7, "v7.js"), encoding="utf-8").read()
        self.assertIn("(R.metrics || []).forEach", js)  # V182: the cells come from the results file
        self.assertIn("no range in this run", js)
        bd = open(os.path.join(PLUGIN, "scripts", "build_dashboard.py"), encoding="utf-8").read()
        self.assertIn('for k in f.get("key_metrics") or []:', bd[bd.index("def results_doc"):])

    def test_a_failed_check_prints_the_path_and_the_reason(self):
        import make
        with tempfile.TemporaryDirectory() as out:
            open(os.path.join(out, "preview.html"), "w").write("<html></html>")
            real, make.OUT = make.OUT, out
            buf = io.StringIO()
            try:
                with contextlib.redirect_stdout(buf), self.assertRaises(SystemExit) as e:
                    make.fail("overlap test:\nrun 7 at 1440x900: an awareness page shows MQL")
            finally:
                make.OUT = real
            self.assertEqual(e.exception.code, 1)
            self.assertIn("Dashboard check failed: overlap test:", buf.getvalue())
            self.assertIn("The page was built anyway: file://" + os.path.join(os.path.abspath(out), "preview.html"), buf.getvalue())

    def test_a_project_with_no_runs_says_so(self):
        with tempfile.TemporaryDirectory() as root:
            os.makedirs(os.path.join(root, "runs"))
            r = subprocess.run([sys.executable, os.path.join(V7, "make.py")], cwd=root, capture_output=True, text=True,
                               env=dict(os.environ, CLAUDE_PROJECT_DIR=root, CL_SKIP_LAYOUT_CHECKS="1"))
            self.assertEqual(r.returncode, 1)
            self.assertIn("Dashboard check failed: no schema-2 runs", r.stdout)
            self.assertIn("The folder it writes to", r.stdout)


class Passes(Project):
    """V166, V172."""

    def web(self, agent="market-researcher"):
        return self.guard({"tool_name": "WebSearch", "tool_input": {"query": "x"}}, agent)

    def test_V166_one_user_requested_pass_per_agent(self):
        self.time("begin")
        self.time("start", "04-market", "--why", "checkpoint")
        self.assertEqual(self.web().returncode, 2, "a checkpoint pass writes from its files")
        self.time("end", "04-market")
        self.assertEqual(self.time("start", "04-market", "--why", "rework", "--user-requested", "dig deeper").returncode, 2)
        self.assertEqual(self.time("start", "04-market", "--why", "checkpoint", "--user-requested", "").returncode, 2)
        r = self.time("start", "04-market", "--why", "checkpoint", "--user-requested", "deepen the news channels")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertEqual(self.passes()[-1]["user_requested"], "deepen the news channels")
        self.assertEqual(self.web().returncode, 0, "the owner asked: this pass searches")
        self.time("end", "04-market")
        r = self.time("start", "04-market-channels", "--why", "checkpoint", "--user-requested", "more")
        self.assertEqual(r.returncode, 1, "one per agent: the second brief is the same agent")
        self.assertEqual(self.time("start", "02-content", "--why", "checkpoint", "--user-requested", "more").returncode, 0)

    def test_V166_agents_cannot_start_passes(self):
        cmd = 'cl-time runs/r start 04-market --why checkpoint --user-requested "more"'
        self.assertEqual(self.guard({"tool_name": "Bash", "tool_input": {"command": cmd}}, "market-researcher").returncode, 2)

    def test_V172_passes_close_when_the_last_agent_stops(self):
        self.time("begin")
        self.time("start", "04-market")
        self.time("start", "04-market-channels")
        kind = "campaign-lab:market-researcher"
        self.hook(hook_event_name="SubagentStart", agent_type=kind)
        self.hook(hook_event_name="SubagentStart", agent_type=kind)
        self.hook(hook_event_name="SubagentStop", agent_type=kind)
        self.assertEqual([p["ended"] for p in self.passes()], [None, None], "one brief still runs")
        self.hook(hook_event_name="SubagentStop", agent_type=kind)
        self.assertTrue(all(p["ended"] for p in self.passes()), "the second stop closes both briefs")
        self.time("start", "04-market", "--why", "retry")
        self.hook(hook_event_name="SubagentStart", agent_type=kind)
        self.hook(hook_event_name="SubagentStop", agent_type=kind)
        self.assertTrue(self.passes()[-1]["ended"], "a retry pass closes too: it never blocks the next pass")
        self.assertEqual(self.web().returncode, 0, "no open pass left to block lookups")

    def test_V172_parallel_stops_lose_no_update(self):
        self.time("begin")
        steps = {"competitor-scout": "01-competitors", "content-analyst": "02-content", "ads-analyst": "03-ads",
                 "brand-auditor": "05-brand"}
        for a, s in steps.items():
            self.time("start", s)
            self.hook(hook_event_name="SubagentStart", agent_type="campaign-lab:" + a)
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(lambda a: self.hook(hook_event_name="SubagentStop", agent_type="campaign-lab:" + a), steps))
        self.assertTrue(all(p["ended"] for p in self.passes()), self.passes())


class Strategy(Project):
    """V167."""

    def setUp(self):
        super().setUp()
        save({"data": {"channels": [{"name": "heise online", "fit": 5}, {"name": "Handelsblatt, FAZ", "fit": 4},
                                    {"name": "Meta", "fit": 2}]}}, self.run_dir, "04-market.json")
        self.d = {"channels": ["heise", "LinkedIn"], "pr_plan": {"targets": ["Handelsblatt"]},
                  "channel_mix": {"weighed": [{"mix": "With t3n", "why_not": "costs more per visitor than heise"}]},
                  "budget_flag": {"small": False}}

    def p(self, d, st=None):
        return check_step.polarise_problems(self.run_dir, "06-strategy", {"data": d}, st or self.st)

    def test_a_plan_that_follows_V167_passes(self):
        self.assertEqual(self.p(self.d), [])

    def test_missing_price_or_audience_never_drops_a_channel(self):
        for why in ("No public price; may buy no placement", "unpriced", "audience unknown", "prices unverified"):
            with self.subTest(why=why):
                d = dict(self.d, channels_rejected=[{"channel": "Datacenter-Insider", "why_not": why}])
                self.assertTrue(any("never drops a channel" in x for x in self.p(d)), why)
        d = dict(self.d, channels_rejected=[{"channel": "G2", "why_not": "fit 2: no IT buyers there"}])
        self.assertEqual(self.p(d), [])

    def test_big_outlets_are_always_weighed(self):
        d = dict(self.d, pr_plan={"targets": []})
        self.assertTrue(any("Handelsblatt, FAZ" in x for x in self.p(d)))

    def test_a_small_budget_shows_a_bigger_option(self):
        d = dict(self.d, budget_flag={"small": True, "why": "..."})
        self.assertTrue(any("bigger option" in x for x in self.p(d)))
        self.assertEqual(self.p(dict(d, bigger_option={"budget": 34100, "adds": "Handelsblatt advertorial, EUR 9,100 (estimate)"})), [])
        fixed = dict(self.st, setup={"goal": "awareness", "locks": {"budget": "fixed"}})
        self.assertEqual(self.p(d, fixed), [], "a fixed amount is the owner's")

    def test_older_runs_keep_their_rules(self):
        self.assertFalse(check_step.notes_run({"plugin_version": "1.2.5"}))
        self.assertTrue(check_step.notes_run({"plugin_version": NEW}))


class Copy(Project):
    """V168, V169."""
    EN = "Rise needs no setup, no API keys, no code"
    DE = "Rise braucht kein Setup, keine API-Keys, keinen Code"

    def setUp(self):
        super().setUp()
        os.makedirs(os.path.join(self.root, "companies", "acme"))
        self.brand(True)

    def brand(self, de, cell=None):
        head = "| ID | Product | Claim | Exact quote |%s Source | Date | Status |" % (" Quote (de) |" if de else "")
        row = '| P14 | rise | No setup | "%s" |%s S1 | 2026-12-14 | current |' % (self.EN, " %s |" % (self.DE if cell is None else cell) if de else "")
        open(os.path.join(self.root, "companies", "acme", "brand.md"), "w").write("\n".join([head, "|---|", row]) + "\n")

    def check(self, main, proof, lang="de"):
        d = {"language": lang, "copy": {"pieces": [{"id": "A", "fields": [{"label": "Body", "main": main, "second": None,
                                                                              "proof": proof}]}]},
             "offer": {"title": "Souveränität ist Struktur", "outline": []}}
        return check_step.copy_code_check(self.run_dir, self.st, d)

    def test_V168_a_note_beside_a_german_line_passes(self):
        self.assertEqual(self.check("Für Ihr Team: " + self.DE, [{"id": "P14", "words": self.DE}]), [])

    def test_V168_a_tag_inside_the_line_fails(self):
        p = self.check("Für Ihr Team: %s {P14}" % self.DE, [])
        self.assertTrue(any("inside the line" in x for x in p), p)

    def test_V168_english_quote_in_a_german_line_fails(self):
        p = self.check("Für Ihr Team: " + self.EN, [{"id": "P14", "words": self.EN}])
        self.assertTrue(any("not word for word" in x for x in p), p)

    def test_V168_note_words_must_be_in_the_line(self):
        p = self.check("Für Ihr Team.", [{"id": "P14", "words": self.DE}])
        self.assertTrue(any("are not in the line" in x for x in p), p)

    def test_V169_no_german_quote_no_german_fact(self):
        self.brand(True, cell="none: no German page says it")
        p = self.check("Für Ihr Team: " + self.DE, [{"id": "P14", "words": self.DE}])
        self.assertTrue(any("no de quote" in x for x in p), p)

    def test_V168_english_copy_quotes_the_proof_point(self):
        self.assertEqual(self.check("For your team: " + self.EN, [{"id": "P14", "words": self.EN}], lang="en"), [])

    def test_V169_brand_file_has_the_copy_language_quote(self):
        b = lambda d: check_step.polarise_problems(self.run_dir, "05-brand", {"data": d}, self.st)
        self.assertEqual(b({"copy_language": "de"}), [])
        self.assertTrue(any("copy_language" in x for x in b({})))
        self.brand(False)
        self.assertTrue(any('"Quote (de)" column' in x for x in b({"copy_language": "de"})))
        self.brand(True, cell="")
        self.assertTrue(any("P14 has no de quote" in x for x in b({"copy_language": "de"})))
        self.assertEqual(b({"copy_language": "en"}), [])

    def test_every_new_message_has_a_plain_line(self):
        for msg in ("FIX: 07-copy.json A.Body.main has the tag {P14} inside the line: put it in the field's proof note",
                    "FIX: 06-strategy.json shows no bigger option", "FIX: Setup did not offer share of voice: x",
                    "FIX: 06-strategy.json never names X (fit 4 in 04-market.json): every relevant channel, big outlets included"):
            self.assertNotEqual(check_step.classify(msg)["id"], "unknown", msg)


class ShareOfVoice(unittest.TestCase):
    """V171."""

    def p(self, setup, answers=()):
        return check_step.share_of_voice_problems({"plugin_version": NEW, "setup": setup, "setup_answers": list(answers)})

    def test_awareness_and_pr_runs_offer_it(self):
        self.assertTrue(self.p({"goal": "awareness", "metrics": [{"name": "reach"}]}))
        self.assertTrue(self.p({"goal": "growth", "campaign_style": "PR led", "metrics": [{"name": "cost per MQL"}]}))
        self.assertEqual(self.p({"goal": "awareness", "metrics": [{"name": "share of voice", "simulated": False}]}), [])
        self.assertEqual(self.p({"goal": "awareness", "metrics": [{"name": "reach"}]},
                                [{"topic": "key metrics", "answer": "Use these, without share of voice"}]), [])
        self.assertEqual(self.p({"goal": "growth", "metrics": [{"name": "cost per MQL"}]}), [])

    def test_the_playbook_offers_it_tracked(self):
        import lab_map
        lab = lab_map.load(PLUGIN)
        sov = [m for g in lab["metric_groups"] for m in g["metrics"] if m["name"] == "share of voice"]
        self.assertEqual([m["simulated"] for m in sov], [False])
        self.assertIn("share of voice (V171)", open(os.path.join(PLUGIN, "reference", "playbook.md")).read())


class EnglishFirstEveryRun(unittest.TestCase):
    """V180: Quick runs write the English master and each market version in the copy step, no pass after checkpoint 3."""

    def test_quick_copy_is_english_first_in_one_pass(self):
        import timing
        cw = open(os.path.join(PLUGIN, "agents", "copywriter.md"), encoding="utf-8").read()
        skill = open(os.path.join(PLUGIN, "skills", "run", "SKILL.md"), encoding="utf-8").read()
        self.assertIn("Every run, Quick included (V180)", cw)
        self.assertNotIn("after checkpoint 3 to add the second language", cw)
        self.assertNotIn("the second language added after checkpoint 3", skill)
        self.assertIn("V180", _lab.rules())
        self.assertEqual(timing.BUDGETS["quick"]["07-copy"], 5)


if __name__ == "__main__":
    unittest.main()


class PageWords(unittest.TestCase):
    """V173, from the owner's check of the Polarise dashboard."""

    def test_formats_take_their_own_channel(self):
        import build_dashboard as bd
        strat = {"channel": "Earned-first PR (two pressetext DACH releases), heise advertorial, t3n sponsored post (probe), "
                            "LinkedIn thought leadership ads", "format": "Press releases, sponsored articles, promoted posts"}
        got = bd.paired_formats(["heise", "t3n", "pressetext", "LinkedIn"], ["Sponsored articles", "Thought Leader Ads", "Press releases"],
                                strat, [["heise"], ["t3n"], ["pressetext"]])
        self.assertEqual(got, ["Sponsored articles (heise, t3n)", "Thought Leader Ads (LinkedIn)", "Press releases (pressetext)"])
        # a pairing with nothing certain to change stays as the plan's order gave it
        self.assertEqual(bd.paired_formats(["TLDR AI"], ["Newsletter sponsorships", "Articles"], {"channel": "TLDR AI newsletter"},
                                           [["TLDR AI"], []]), ["Newsletter sponsorships (TLDR AI)"])

    def test_acronyms_and_product_case(self):
        import build_dashboard as bd
        import lab_map
        self.assertEqual(bd.assumption_label("pr.ctr"), "Click-through rate (PR)")
        st = {"company": "polarise", "product": "drive, rise", "setup": {"goal": "awareness", "product_check": {"name": "Drive, Rise"}}}
        self.assertIn("Drive, Rise", lab_map.run_label("/nonexistent", st, "7"))

    def test_no_about_zero_and_main_language_copy(self):
        js = open(os.path.join(V7, "v7.js"), encoding="utf-8").read()
        self.assertIn("if (v == null || isNaN(v)) return null;", js)  # about() of a missing value is never "0"
        self.assertIn("String(ld.main || ld.second", js)  # the Recommendation's copy line: the main copy language
        import overlap
        probe = {"found": True, "overlap": 0, "label_clash": 0, "mql": [], "km": [], "zero": ["about 0 reached"],
                 "shift": 0, "moved": 0, "frames": 5}
        dom = '<pre id="cl-overlap">%s</pre>' % json.dumps(probe).replace('"', "&quot;")
        real, overlap.chrome = overlap.chrome, lambda cmd, *a, **k: dom
        try:
            self.assertIn("about 0", " ".join(overlap.guideline("/x.html", "1", [])))
            self.assertIsNone(overlap.measure("/x.html", "1", 1440, 900, False, []), "never a build check")
        finally:
            overlap.chrome = real


class StepFoundAndEstimate(unittest.TestCase):
    """V173 (every step that ran has a Found line; product case) and V174 (MQLs estimated) on a copy of the KUKA example."""

    @classmethod
    def setUpClass(cls):
        import setup_project
        cls.root = os.path.realpath(tempfile.mkdtemp(prefix="cl-polarise-kuka-"))
        setup_project.setup(cls.root)
        run = os.path.join(cls.root, "runs", "example-kuka-linear-units")
        st = json.load(open(os.path.join(run, "state.json"), encoding="utf-8"))
        prod = "Robot Periphery"  # the example's product is "Robot periphery": the case Setup checked wins
        st["setup"] = dict(st.get("setup") or {}, product_check={"name": prod})
        st["setup"]["metrics"] = list(st["setup"].get("metrics") or []) + [{"name": "MQLs", "simulated": False}]
        save(st, run, "state.json")
        m = json.load(open(os.path.join(run, "04-market.json"), encoding="utf-8"))
        m["data"].pop("cost_per_mql", None)
        m["data"]["channels"] = [{"channel": "LinkedIn", "fit": 4}, {"channel": "Trade press", "fit": 5}]
        save(m, run, "04-market.json")
        cls.out = os.path.join(cls.root, "out")
        r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "build_dashboard.py"), run, "--out", cls.out],
                           capture_output=True, text=True, env=dict(os.environ, CLAUDE_PROJECT_DIR=cls.root))
        assert r.returncode == 0, r.stdout[-2000:] + r.stderr[-2000:]
        cls.st, cls.prod = st, prod

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.root, ignore_errors=True)

    def load(self, name):
        d = json.load(open(os.path.join(self.out, name + ".json"), encoding="utf-8"))
        return d

    def test_V173_market_researcher_found_falls_back_to_scored_channels(self):
        rail = {r["key"]: r for r in self.load("rail")}
        self.assertEqual(rail["market-researcher"]["found"], "2 channels scored; best fit Trade press (5 of 5)")

    def test_V173_product_keeps_its_checked_case(self):
        f = self.load("front")
        f = f[0] if isinstance(f, list) else f
        self.assertEqual(f["product_name"], self.prod)

    def test_V174_mqls_estimated_with_their_basis(self):
        f = self.load("front")
        f = f[0] if isinstance(f, list) else f
        self.assertIn("MQLs", f["key_metrics"])
        self.assertIsNotNone(f["mqls_p50"])
        self.assertLessEqual(f["mqls_p10"], f["mqls_p50"])
        self.assertLessEqual(f["mqls_p50"], f["mqls_p90"])
        self.assertIn("playbook default", f["mqls_basis"])


@unittest.skipUnless(os.path.exists(__import__("overlap").CHROME), "needs Chrome")
class ShippedExamplesGuideline(unittest.TestCase):
    """V165, V173 release test: every shipped example's page shows each key metric chosen at Setup and never "about 0"."""

    def test_examples_show_what_was_chosen(self):
        import overlap
        r = _lab.build()
        self.assertEqual(r.returncode, 0, r.stdout[-1500:] + r.stderr[-1500:])
        preview = os.path.join(_lab.PROJECT, "dashboard", "preview.html")
        page = open(preview, encoding="utf-8").read()
        km = overlap.key_metrics(page)
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "g.html")
            open(path, "w", encoding="utf-8").write(page.replace("<head>", "<head>" + overlap.WATCH, 1).replace("</body>", overlap.PROBE, 1))
            issues = [x for run in km if str(run).startswith("example") for x in overlap.guideline(path, run, km[run])]
        self.assertEqual(issues, [])


class ReachEstimate(unittest.TestCase):
    """V175."""

    def test_reach_and_frequency_from_the_simulated_channels(self):
        import build_dashboard as bd
        tri = lambda a, b, c: {"p10": a, "p50": b, "p90": c}
        opt = {"parts": {"paid": {"mix": [{"results": {"reach": tri(100, 200, 400), "impressions": tri(110, 240, 520)}},
                                          {"results": {"reach": tri(1000, 2000, 4000), "impressions": tri(1200, 2400, 5000)}}]}}}
        f = {"key_metrics": ["Reach", "Frequency"], "reach_p50": None}
        bd.reach_estimate(f, opt)
        self.assertEqual((f["reach_p10"], f["reach_p50"], f["reach_p90"]), (1100, 2200, 4400))
        self.assertEqual(f["frequency_p50"], round(2640 / 2200, 2))
        self.assertIn("estimate", f["reach_basis"].lower())
        g = {"key_metrics": ["Reach"], "reach_p50": None}
        bd.reach_estimate(g, {"parts": {"paid": {"results": {"impressions": tri(1200, 1600, 2000)}}}})
        self.assertEqual(g["reach_p50"], int(1600 / 1.6))
        self.assertIn("default frequency", g["reach_basis"])
        h = {"key_metrics": ["Reach"], "reach_p50": 5000}
        bd.reach_estimate(h, opt)
        self.assertEqual(h["reach_p50"], 5000, "a reach the run gives is kept")
        self.assertEqual(bd.money_eur("176,083 reached, 698 new visitors (P50) at €34 each"),
                         "176,083 reached, 698 new visitors (P50) at €34 each", "a reach is not money")
        e = {"key_metrics": ["Reach"], "reach_p50": None}
        bd.reach_estimate(e, {})
        self.assertIsNone(e["reach_p50"], "nothing to go on: the page shows a dash, nothing fails")


class ShareOfVoiceEstimate(unittest.TestCase):
    """V176."""

    def test_share_of_voice_from_baseline_and_pr_plan(self):
        import build_dashboard as bd
        content = {"share_of_voice": {"counts": {"Langdock": 5, "Mistral": 3, "Polarise": 2, "T-Systems": 1}}}
        f = {"company_name": "Polarise", "days": 56}
        bd.sov_estimate(f, content, {"pr_plan": {"releases": 2}})
        rivals = 9 * 56 / 365.0
        self.assertEqual(f["share_of_voice_p10"], round(100 * 4 / (11 + 2 + rivals)))
        self.assertEqual(f["share_of_voice_p90"], round(100 * 10 / (11 + 8 + rivals)))
        self.assertEqual(f["share_of_voice_baseline"], 18)
        self.assertIn("default", f["share_of_voice_basis"])
        g = {"company_name": "Polarise", "days": 56}
        bd.sov_estimate(g, content, {"pr_plan": {"releases": 1, "pickup_per_release": {"low": 3, "high": 3}}})
        self.assertEqual(g["share_of_voice_p50"], round(100 * 5 / (11 + 3 + rivals)))
        h = {"company_name": "Polarise", "days": 56}
        bd.sov_estimate(h, {}, {"pr_plan": {"releases": 2}})
        self.assertNotIn("share_of_voice_p50", h, "no baseline: a dash, nothing fails")

    def test_metric_order_follows_the_objective(self):
        js = open(os.path.join(V7, "v7.js"), encoding="utf-8").read()
        self.assertIn('"More (" + later.length + "): secondary, estimate"', js)
        bd = open(os.path.join(PLUGIN, "scripts", "build_dashboard.py"), encoding="utf-8").read()  # V182: the order lives in results_doc
        self.assertIn('("share of voice", "percent")', bd)
        self.assertIn('(f.get("offer_detail") or {}).get("gated")', bd)  # MQLs on an awareness run with a gated offer stay up front


class MqlEstimate(unittest.TestCase):
    """V174."""

    def test_estimate_from_the_run_rates(self):
        import build_dashboard as bd
        f = {"key_metrics": ["Reach", "MQLs", "Cost per MQL"], "new_visitors_p10": 100, "new_visitors_p50": 200, "new_visitors_p90": 400}
        plan = {"visitor_to_mql": {"click_to_lead": {"low": .01, "high": .03, "source": "04-F2"},
                                   "lead_to_mql": {"low": .2, "high": .4, "source": "04-F3"}}}
        bd.mql_estimate(f, plan, 10000)
        self.assertEqual((f["mqls_p10"], f["mqls_p50"], f["mqls_p90"]), (0.2, 1.2, 4.8))
        self.assertEqual(f["cost_per_mql_p50"], round(10000 / 1.2))
        self.assertIn("04-F2", f["mqls_basis"])
        g = {"key_metrics": ["Reach"], "new_visitors_p50": 200}
        bd.mql_estimate(g, plan, 10000)
        self.assertNotIn("mqls_p50", g, "only a chosen metric is estimated")

    def test_setup_and_media_plan_checks(self):
        st = {"plugin_version": NEW, "setup": {"goal": "awareness", "metrics": [{"name": "reach"}, {"name": "MQLs"}]}, "setup_answers": []}
        self.assertTrue(any("lead" in x for x in check_step.setup_problems(st)), "the lead question is asked")
        plain = dict(st, setup={"goal": "awareness", "metrics": [{"name": "reach"}]})
        self.assertFalse(any(" lead" in x or "lead," in x for x in check_step.setup_problems(plain)))
        p = lambda d: check_step.polarise_problems("/nonexistent", "08-media-plan", {"data": d}, st)
        self.assertEqual(p({}), [], "missing rates never fail a run: code uses the playbook default")
        self.assertTrue(check_step.mqls_chosen(st))


class Patch127(unittest.TestCase):
    """1.2.7: V177 (narrow unknown ranges widened by code) and V178 (no lost or borrowed run data; estimated wording)."""

    def test_V178_run_dashboard_folder_is_a_run_file(self):
        with tempfile.TemporaryDirectory() as run:
            os.makedirs(os.path.join(run, "dashboard", "reports"))
            open(os.path.join(run, "dashboard", "front.json"), "w").write("[]")
            open(os.path.join(run, "dashboard", "reports", "01-competitors.md"), "w").write("x")
            open(os.path.join(run, "scratch.tmp"), "w").write("x")
            self.assertEqual([x for x in check_step.stray_files(run)], [
                "FIX: scratch.tmp is not on the allowed list of run files (rules.md, V111)."])

    def test_V178_a_new_run_never_renumbers_an_older_one(self):
        import lab_map
        with tempfile.TemporaryDirectory() as root:
            for name in ("2026-12-14-polarise-run", "2026-12-14-polarise-run-2"):
                save({"schema": "campaign-lab/state@2", "company": "polarise", "product": "drive",
                      "setup": {"goal": "awareness"}}, root, "runs", name, "state.json")
            got = {r["folder"]: r["n"] for r in lab_map.read_runs(root)}
            self.assertEqual(got, {"runs/2026-12-14-polarise-run": "1", "runs/2026-12-14-polarise-run-2": "2"})

    def test_V178_no_other_runs_data_on_a_missing_run(self):
        for f in ("app.js", "v4.js"):
            js = open(os.path.join(V7, f), encoding="utf-8").read()
            self.assertIn("return String(p.run || firstRun());", js, f)

    def test_V177_narrow_unknown_range_is_widened_never_a_stop(self):
        cfg = {"options": [{"id": "a", "paid": {"mix": [{"id": "nl", "channel": "newsletter", "budget": 5800, "probe": True,
               "assumptions": {"price_per_placement": {"low": 1000, "high": 1500, "source": "unknown: no rate card"}}}]}}]}
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "08-sim-input.json")
            save(cfg, path)
            p = check_step.unknown_problems(json.load(open(path)), "raw/08-sim-input.json", path)
            self.assertEqual(p, [], "a narrow unknown range is no stop")
            spec = json.load(open(path))["options"][0]["paid"]["mix"][0]["assumptions"]["price_per_placement"]
            self.assertAlmostEqual(spec["high"] / spec["low"], 3.0, delta=0.01)
            self.assertAlmostEqual((spec["low"] * spec["high"]) ** 0.5, (1000 * 1500) ** 0.5, delta=2)
            self.assertEqual(spec["typed"], [1000, 1500])
            self.assertIn("widened by code", spec["source"])

    def test_V178_recommendation_report_shows_the_estimate(self):
        import build_dashboard as bd
        doc = {"data": {"metrics": [{"name": "share of voice", "value": "baseline 2 of 11; not simulated yet", "simulated": False},
                                    {"name": "new visitors", "value": "698", "simulated": True}]}}
        f = {"share_of_voice_p10": 28, "share_of_voice_p50": 40, "share_of_voice_p90": 49, "share_of_voice_basis": "Estimate: baseline"}
        out = bd.estimated_metrics(doc, f)
        self.assertEqual(out["data"]["metrics"][0]["value"], "28% / 40% / 49% (P10/P50/P90), estimate: baseline")
        self.assertEqual(out["data"]["metrics"][0]["simulated"], "estimate")
        self.assertIn("not simulated yet", doc["data"]["metrics"][0]["value"], "the run file is never rewritten")
        self.assertIs(bd.estimated_metrics({"data": {"metrics": [doc["data"]["metrics"][1]]}}, f)["data"]["metrics"][0],
                      doc["data"]["metrics"][1])

    def test_V178_share_of_voice_said_estimated(self):
        import checkpoint_summary as cs
        self.assertTrue(cs.ESTIMATED.search("share of voice") and cs.ESTIMATED.search("MQLs"))
        self.assertIn('marked "estimated"', open(os.path.join(PLUGIN, "skills", "run", "SKILL.md"), encoding="utf-8").read())
        self.assertNotIn("tracked, not simulated", open(os.path.join(PLUGIN, "reference", "playbook.md"), encoding="utf-8").read())
        p = check_step.share_of_voice_problems({"plugin_version": NEW, "setup": {"goal": "awareness", "metrics": [{"name": "reach"}]}})
        self.assertIn("estimated", p[0])

    def test_V178_share_of_voice_releases_from_the_pr_budget(self):
        import build_dashboard as bd
        f = {"company_name": "Polarise", "days": 56}
        bd.sov_estimate(f, {"share_of_voice": {"counts": {"Polarise": 2, "Langdock": 9}}}, {"pr_plan": {}}, (1.0, 3.5))
        self.assertLess(f["share_of_voice_p10"], f["share_of_voice_p90"])
        self.assertIn("PR budget / price per placement", f["share_of_voice_basis"])

    def test_V178_plural_channel_names_its_format(self):
        import build_dashboard as bd
        self.assertTrue(re.search(bd.name_re("Newsletters"), "Newsletter sends", re.I))
        self.assertTrue(re.search(bd.name_re("EthicalAds"), "Developer native (EthicalAds, daily.dev)", re.I))
        strat = {"channel": "heise advertorial and CIO/Computerwoche sponsored article (probes), heise/t3n newsletter sends"}
        got = bd.paired_formats(["PR", "heise", "Newsletters", "Computerwoche", "LinkedIn"],
                                ["Press release", "Sponsored articles", "Newsletter sends", "Sponsored content"], strat,
                                [["PR"], ["heise"], ["Computerwoche"], ["Newsletters"]])
        self.assertEqual(got, ["Press release (PR)", "Sponsored articles (heise, Computerwoche)",
                               "Newsletter sends (Newsletters)", "Sponsored content (LinkedIn)"])


class EnglishMaster(Copy):
    """V179: English is the master copy; a market version is adapted, and may be worded differently without failing."""

    def test_V179_adapted_market_version_passes(self):
        d = {"language": "de", "second_language": "en",
             "copy": {"pieces": [{"id": "A", "fields": [{"label": "Body",
                      "main": "Kein Umstieg über Nacht: " + self.DE, "second": "Start this week. " + self.EN,
                      "proof": [{"id": "P14", "words": self.DE}]}]}]},
             "offer": {"title": "Souveränität ist Struktur", "outline": []}}
        self.assertEqual(check_step.copy_code_check(self.run_dir, self.st, d), [])

    def test_V179_agents_say_master_and_transcreation(self):
        cw = open(os.path.join(PLUGIN, "agents", "copywriter.md"), encoding="utf-8").read()
        vf = open(os.path.join(PLUGIN, "agents", "verifier.md"), encoding="utf-8").read()
        self.assertIn("**English is the master copy (V179):**", cw)
        self.assertIn('formal "Sie"', cw)
        self.assertIn("Compare the offer and the claims, never words", vf)
        self.assertIn("Keep only the same offer and the same verified claims; no new claims.", cw)
        self.assertIn("native copywriter", cw)
