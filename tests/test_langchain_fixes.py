"""V183-V186: the LangChain run fixes (2026-12-17). Nothing here stops a run or adds time to it."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

import _lab
from _lab import PLUGIN, SCRIPTS
import check_step  # noqa: E402
import guard_write  # noqa: E402


def read(*p):
    return open(os.path.join(PLUGIN, *p), encoding="utf-8").read()


class MarketJoin(unittest.TestCase):
    """V186: code joins the channels brief into 04-market.json; a soft flag, never a FIX."""

    def run_dir(self, channels_in_main):
        run = tempfile.mkdtemp()
        os.makedirs(os.path.join(run, "raw"))
        main = {"step": "04-market", "data": {"keywords": ["a"]} if not channels_in_main else {"channels": [{"name": "old"}]}}
        json.dump(main, open(os.path.join(run, "04-market.json"), "w"))
        json.dump({"findings": [{"id": "04-F1"}]}, open(os.path.join(run, "04-market.evidence.json"), "w"))
        json.dump({"data": {"channels": [{"name": "Reddit"}], "benchmarks": [1]}, "findings": [{"id": "04-F9"}]},
                  open(os.path.join(run, "raw", "04-market-channels.json"), "w"))
        if channels_in_main:  # the channels brief wrote later than the main file
            t = os.path.getmtime(os.path.join(run, "04-market.json"))
            os.utime(os.path.join(run, "raw", "04-market-channels.json"), (t + 60, t + 60))
        return run

    def check(self, run):
        doc = json.load(open(os.path.join(run, "04-market.json")))
        return check_step.focus_problems(run, "04-market", doc, {"plugin_version": "1.2.9"})

    def test_missing_channels_are_joined_by_code(self):
        run = self.run_dir(False)
        p = self.check(run)
        self.assertFalse([x for x in p if x.startswith("FIX") and "04-market-channels" in x], p)
        self.assertTrue([x for x in p if x.startswith("flag") and "V186" in x], p)
        d = json.load(open(os.path.join(run, "04-market.json")))["data"]
        self.assertEqual(d["channels"], [{"name": "Reddit"}])
        self.assertEqual(d["keywords"], ["a"])
        ids = [f["id"] for f in json.load(open(os.path.join(run, "04-market.evidence.json")))["findings"]]
        self.assertEqual(ids, ["04-F1", "04-F9"])

    def test_a_newer_channels_file_is_joined_again(self):
        run = self.run_dir(True)
        self.check(run)
        self.assertEqual(json.load(open(os.path.join(run, "04-market.json")))["data"]["channels"], [{"name": "Reddit"}])


class Guard(unittest.TestCase):
    """V186: the plugin's own commands by their full path, and cl-check-step for every agent."""

    def call(self, agent, cmd):
        call = {"agent_type": "campaign-lab:" + agent, "tool_name": "Bash", "tool_input": {"command": cmd}, "cwd": _lab.PROJECT}
        return subprocess.run([sys.executable, os.path.join(SCRIPTS, "guard_write.py")], input=json.dumps(call),
                              capture_output=True, text=True, env=dict(_lab.env(), CLAUDE_PLUGIN_ROOT=PLUGIN))

    def test_full_path_commands_and_checks_pass(self):
        for agent in ("brand-auditor", "copywriter", "verifier", "challenger"):
            for cmd in ('"%s/bin/cl-time" runs/r left 07-copy' % PLUGIN, "%s/bin/cl-check-step runs/r 07-copy" % PLUGIN,
                        "cl-time runs/r left 05-brand", "cl-check-step runs/r 05-brand"):
                r = self.call(agent, cmd)
                self.assertEqual(r.returncode, 0, "%s: %s -> %s" % (agent, cmd, r.stdout + r.stderr))

    def test_other_commands_stay_blocked(self):
        for cmd in ("/tmp/bin/cl-time runs/r left x", "cl-check-step runs/r 07-copy; rm -rf x", "rm -rf runs"):
            self.assertNotEqual(self.call("copywriter", cmd).returncode, 0, cmd)
        self.assertEqual(guard_write.own_command("/elsewhere/bin/cl-time r left x"), "/elsewhere/bin/cl-time r left x")


class AgentText(unittest.TestCase):
    def test_V184_strategist_weighs_several_offers(self):
        s = read("agents", "strategist.md")
        self.assertIn("offers_weighed", s)
        self.assertIn("at least three", s)

    def test_V185_few_pieces_and_a_facts_only_verifier(self):
        self.assertIn("at most one more the chosen channel needs", read("agents", "strategist.md"))
        v = read("agents", "verifier.md")
        self.assertIn("Only facts and claims can fail (V185)", v)
        self.assertNotIn("tone, address form and terms from the brand file", v)

    def test_V183_upside_beside_the_plan(self):
        self.assertIn("data.upside", read("agents", "media-planner.md"))
        self.assertIn("Upside, unverified (not planned on)", read("scripts", "checkpoint_summary.py"))


class ChallengeWidening(unittest.TestCase):
    def test_V183_challenge_balance_inputs_are_widened_never_stopped(self):
        run = tempfile.mkdtemp()
        os.makedirs(os.path.join(run, "raw"))
        cfg = {"options": [{"id": "b1", "assumptions": {"cpc": {"low": 2, "high": 3, "source": "unknown: no price"}}}]}
        json.dump(cfg, open(os.path.join(run, "raw", "06a-challenge-balance-1.json"), "w"))
        p = check_step.wide_problems(run, "06a-challenge", {"data": {}}, {})
        self.assertFalse([x for x in p if x.startswith("FIX")], p)
        a = json.load(open(os.path.join(run, "raw", "06a-challenge-balance-1.json")))["options"][0]["assumptions"]["cpc"]
        self.assertGreaterEqual(a["high"] / a["low"], 2.99)


class BenchmarkRows(unittest.TestCase):
    """1.2.9: three shipped benchmark rows fixed (withdrawn Ryze ranges, MDMPPC as a CTR, Toolradar as cost per MQL)."""

    def test_rows(self):
        t = read("templates", "project", "benchmarks", "channels.md")
        rows = [l for l in t.splitlines() if l.startswith("|")]
        self.assertFalse([r for r in rows if "Ryze" in r and ("| CPC |" in r or "| CPL |" in r)])
        self.assertTrue([r for r in rows if "| CTR | 1.30% (MDMPPC)" in r])
        self.assertTrue([r for r in rows if "| Conversion rate | 0.50% (MDMPPC)" in r])
        self.assertFalse([r for r in rows if "0.5–1.3%" in r])
        self.assertRegex(t, r"Toolradar.*\*\*cost per MQL\*\*")


class PrLedShareOfVoice(unittest.TestCase):
    def test_share_of_voice_up_front_when_the_focus_is_pr_led(self):
        import build_dashboard as bd
        f = {"goal": "growth", "currency": "USD", "key_metrics": ["MQLs", "Share of voice"], "mql_p50": 40,
             "share_of_voice_p10": 20, "share_of_voice_p50": 23, "share_of_voice_p90": 26, "share_of_voice_basis": "Estimate: x"}
        place = lambda doc: {m["key"]: m["place"] for m in doc["metrics"]}["share of voice"]
        self.assertEqual(place(bd.results_doc(f, [])), "more")
        self.assertEqual(place(bd.results_doc(dict(f, campaign_focus="Focus: PR-led demand gen"), [])), "main")


class SetupOrder(unittest.TestCase):
    """V189 (owner's mockup, 2026-12-17): Channels right after Paid / Organic / Mixed; the currency follows the region."""

    def setUp(self):
        self.q = json.load(open(os.path.join(PLUGIN, "reference", "questions.json"), encoding="utf-8"))["setup"]

    def test_channels_follow_the_mode(self):
        topics = [x["topic"] for scr in self.q for x in scr]
        self.assertEqual(topics[topics.index("mode") + 1], "channels")
        self.assertEqual([x["topic"] for x in self.q[4]], ["mode", "channels", "duration", "launch"])
        self.assertEqual([x["topic"] for x in self.q[6]], ["currency", "budget", "max cost"])

    def test_screens_stay_within_the_question_tool(self):
        for scr in self.q:
            self.assertLessEqual(len(scr), 4)
            for i, x in enumerate(scr):
                self.assertLessEqual(len(x["options"]), 4, x["topic"])
                change = any(o.get("label") == "Change an earlier answer" for o in x["options"])
                if change:
                    self.assertEqual(i, len(scr) - 1, "%s: Change an earlier answer only on a screen's last question" % x["topic"])

    def test_a_us_run_defaults_to_usd(self):
        import run_state
        self.assertEqual(run_state.currency_default("US"), ("USD", "EUR"))
        self.assertEqual(run_state.currency_default("United States and Canada")[0], "USD")
        self.assertEqual(run_state.currency_default("UK")[0], "GBP")
        self.assertEqual(run_state.currency_default("DACH")[0], "EUR")
        self.assertEqual(run_state.currency_default("Based on research", "CHF")[0], "CHF")
        self.assertIn("{currency_default}", open(os.path.join(PLUGIN, "skills", "run", "SKILL.md"), encoding="utf-8").read())


tearDownModule = _lab.clean

if __name__ == "__main__":
    unittest.main()
