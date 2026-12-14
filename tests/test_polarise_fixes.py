"""The Polarise run fixes (rules V165-V172, 2026-12-14): every chosen key metric on the page and loud dashboard
failures (V165), one user-requested research pass per agent (V166), no channel dropped for missing data, big outlets
weighed and a bigger option (V167), proof notes beside the copy and local-language quotes (V168, V169), share of voice
offered for awareness and PR runs (V171), passes closed when agents stop (V172). The rules split (V170) is in
test_rules_split.py."""
import contextlib
import io
import json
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

    def test_a_chosen_key_metric_left_off_the_grid_fails(self):
        import overlap
        probe = {"found": True, "overlap": 0, "label_clash": 0, "mql": ["MQLs —"], "km": ["Reach", "MQLs"],
                 "shift": 0, "moved": 0, "frames": 5}
        dom = '<pre id="cl-overlap">%s</pre>' % json.dumps(probe).replace('"', "&quot;")
        real = overlap.chrome
        overlap.chrome = lambda cmd, *a, **k: dom
        try:
            self.assertIsNone(overlap.measure("/x.html", "1", 1440, 900, False, ["Reach", "MQLs"]))
            msg = overlap.measure("/x.html", "1", 1440, 900, False, ["Reach", "MQLs", "Share of voice"])
            self.assertIn("key metrics chosen but not shown: Share of voice", msg)
            self.assertIn("shows MQL", overlap.measure("/x.html", "2", 1440, 900, True, ["Reach"]))
        finally:
            overlap.chrome = real

    def test_the_grid_draws_every_key_metric(self):
        js = open(os.path.join(V7, "v7.js"), encoding="utf-8").read()
        self.assertIn("(f.key_metrics || []).forEach", js)
        self.assertIn("no range in this run", js)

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


if __name__ == "__main__":
    unittest.main()
