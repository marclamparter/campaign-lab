"""The leaner run from the Cohere review (rules.md V121-V134): Setup asks every question, budgets meet the owner's
stage targets, agents carry their effort and turn limits, and the new checks (E2, E3, E7, S7, S8) stop or flag."""
import json
import os
import re
import shutil
import tempfile
import unittest

from _lab import PLUGIN
import check_step  # noqa: E402
import timing  # noqa: E402

NEW, OLD = "1.2.0-dev.7", "1.2.0-dev.6"
TOPICS = ["run size", "company", "product", "region", "campaign type", "campaign focus", "mode", "duration", "launch", "lead", "metrics",
          "currency", "budget", "max cost", "channels", "connections"]


def read(*p):
    return open(os.path.join(PLUGIN, *p), encoding="utf-8").read()


def questions():
    return json.loads(read("reference", "questions.json"))


def level(msg):
    return check_step.classify(msg)["level"]


class Run(unittest.TestCase):
    """A bare run folder in a bare project: companies/acme/brand.md, runs/r/state.json."""

    def setUp(self):
        self.root = tempfile.mkdtemp(prefix="cl-speed3-")
        self.addCleanup(shutil.rmtree, self.root, True)
        self.run_dir = os.path.join(self.root, "runs", "r")
        os.makedirs(os.path.join(self.run_dir, "raw"))
        os.makedirs(os.path.join(self.root, "companies", "acme"))
        self.st = {"plugin_version": NEW, "company": "acme", "product": "p", "effort": "full",
                   "setup": {"goal": "growth"}, "setup_answers": [{"topic": t, "answer": "x"} for t in TOPICS]}

    def write(self, name, obj):
        with open(os.path.join(self.run_dir, name), "w", encoding="utf-8") as fh:
            fh.write(obj if isinstance(obj, str) else json.dumps(obj))

    def doc(self, step, data):
        return {"schema": "campaign-lab/step@2", "step": step, "agent": "x", "company": "acme", "product": "p",
                "status": "complete", "headline": "h", "summary": [], "data": data}


class SetupScreens(unittest.TestCase):
    def test_V121_every_screen_fits_and_every_topic_is_there(self):
        setup = questions()["setup"]
        for screen in setup:
            self.assertLessEqual(len(screen), 4, [q["chip"] for q in screen])  # AskUserQuestion's limit
        topics = [q["topic"] for s in setup for q in s]
        self.assertEqual(sorted(set(topics)), sorted(TOPICS))
        self.assertEqual(len(topics), len(set(topics)), "one topic per question")
        conn = next(q for s in setup for q in s if q["topic"] == "connections")
        self.assertNotIn("once", conn)  # asked every run
        self.assertEqual([q["topic"] for s in setup for q in s if q["topic"] == "connections"], ["connections"])
        self.assertEqual(conn["options"][0]["label"], "Public research only")  # V154
        skill = read("skills", "run", "SKILL.md")
        self.assertIn('"Setup <n>:"', skill)  # V153: no total
        self.assertNotIn("Setup <n>/5", skill)
        self.assertNotRegex(read("reference", "rules.md"), r"connections once|asked once at Setup")


class SetupCheck(Run):
    def test_V121_checkpoint_stops_on_an_unasked_topic(self):
        self.assertEqual(check_step.setup_problems(self.st), [])
        for gone in ("connections", "currency"):
            st = dict(self.st, setup_answers=[a for a in self.st["setup_answers"] if a["topic"] != gone])
            p = check_step.setup_problems(st)
            self.assertEqual(len(p), 1)
            self.assertIn(gone, p[0])
            self.assertEqual(level(p[0]), "hard")
        args = dict(self.st, setup_answers=[dict(a, answer="quick (from the arguments)") if a["topic"] == "run size" else a
                                            for a in self.st["setup_answers"]])
        self.assertEqual(check_step.setup_problems(args), [])  # settled by an argument still counts
        aware = {"setup": {"goal": "awareness"}, "setup_answers": [a for a in self.st["setup_answers"] if a["topic"] != "lead"]}
        self.assertEqual(check_step.setup_problems(aware), [])  # the lead question is for Lead gen and Conversion

    def test_V121_gated_on_the_version(self):
        st = dict(self.st, setup_answers=[a for a in self.st["setup_answers"] if a["topic"] != "connections"])
        for v, want in ((NEW, True), (OLD, False)):
            self.write("state.json", dict(st, plugin_version=v))
            self.write("timing.json", {"passes": []})
            got = any("Setup did not record" in p for p in check_step.checkpoint_problems(self.run_dir))
            self.assertEqual(got, want, v)


class Budgets(unittest.TestCase):
    def test_V122_stage_targets(self):
        for lvl in ("full", "quick"):
            b = timing.BUDGETS[lvl]
            self.assertLessEqual(b["01-competitors"] + max(b["02-content"], b["03-ads"]), 12, lvl)  # research wave
            self.assertLessEqual(b["04-market"], 12)
            self.assertLessEqual(b["07-copy"], 6)
            self.assertLessEqual(b["08-media-plan"], 6)
            self.assertLessEqual(b["07-verify"], 2)
        f = timing.BUDGETS["full"]
        self.assertLessEqual(f["06-strategy"] + f["06a-challenge"], 12)  # V140: strategist 9 (was 8 in all)
        self.assertLessEqual(f["04-market-channels"], 12)  # S8: the channels brief beside the market brief
        effort = read("reference", "effort-levels.md")
        self.assertRegex(effort, r"(?m)^\| Full run \| about 70 minutes, aim 60 .*measured.*70.6")
        self.assertRegex(effort, r"(?m)^\| Quick run \| about 20 minutes, limit 30 .*estimated")
        self.assertIn("Quick run (~20 min)", questions()["setup"][0][0]["title"])  # V154: one figure
        self.assertIn("Full run (~70 min)", questions()["setup"][0][0]["title"])


class Agents(unittest.TestCase):
    def front(self, a):
        return read("agents", a + ".md").split("\n---", 1)[0]

    def test_V124_effort_and_turns_match_the_table(self):
        table = read("reference", "effort-levels.md")
        names = {"competitor scout": "competitor-scout", "content analyst": "content-analyst", "ads analyst": "ads-analyst",
                 "market researcher": "market-researcher", "brand auditor": "brand-auditor", "strategist": "strategist",
                 "challenger": "challenger", "copywriter": "copywriter", "verifier": "verifier", "media planner": "media-planner"}
        for name, agent in names.items():
            row = re.search(r"(?m)^\| %s \| \d+ / [^/|]+ / [^/|]+ / (\d+) \|.*\| (\w+) \|$" % name, table)
            self.assertTrue(row, name)
            fm = self.front(agent)
            self.assertEqual(int(re.search(r"(?m)^maxTurns: (\d+)$", fm).group(1)), int(row.group(1)), agent)
            eff = re.search(r"(?m)^effort: (\w+)$", fm)
            self.assertEqual(eff.group(1) if eff else "default", row.group(2), agent)
        self.assertIn("maxTurns: 30", self.front("strategist"))
        self.assertIn("maxTurns: 45", self.front("media-planner"))
        self.assertIn("effort: low", self.front("copywriter"))
        self.assertIn("the media planner has 45 turns", read("reference", "rules.md"))  # V39 follows

    def test_V123_every_agent_writes_early(self):
        for f in os.listdir(os.path.join(PLUGIN, "agents")):
            self.assertIn("**Write early (V123):**", read("agents", f), f)

    def test_V126_to_V129_trims(self):
        s, c = read("agents", "strategist.md"), read("agents", "challenger.md")
        self.assertNotIn('"stop_rules"', s)
        self.assertNotIn('"assumptions"', s)
        self.assertNotIn('"reasoning"', c)
        self.assertNotIn('"claims"', read("agents", "copywriter.md"))
        mp = read("agents", "media-planner.md")
        self.assertIn("cl-plan", mp)
        self.assertNotIn('"costs"', mp)
        self.assertIn("--rebalance", mp)
        ads = read("agents", "ads-analyst.md")
        self.assertIn("One attempt per library, not per competitor", ads)  # E8: a block is recorded once per library
        self.assertIn('"blocked": [{"library"', ads)
        self.assertIn("Two briefs in a full run (V125)", read("agents", "market-researcher.md"))


class Checks(Run):
    def test_V125_mql_proposal_when_research_decides(self):
        self.st["setup_answers"] = [dict(a, answer="Let research decide") if a["topic"] == "lead" else a
                                    for a in self.st["setup_answers"]]
        p = check_step.slim_problems(self.run_dir, "04-market", self.doc("04-market", {}), self.st)
        self.assertEqual(len(p), 1)
        self.assertEqual(level(p[0]), "hard")
        ok = self.doc("04-market", {"mql_proposal": {"definition": "a demo request", "why": "w", "based_on": ["04-F1"]}})
        self.assertEqual(check_step.slim_problems(self.run_dir, "04-market", ok, self.st), [])
        aware = dict(self.st, setup={"goal": "awareness"})
        self.assertEqual(check_step.slim_problems(self.run_dir, "04-market", self.doc("04-market", {}), aware), [])

    def test_V125_the_two_market_briefs_are_joined(self):
        doc = self.doc("04-market", {})
        flag = [m for m in check_step.focus_problems(self.run_dir, "04-market", doc, self.st, 1) if "channel" in m]
        self.assertTrue(flag and level(flag[0]) == "soft")  # the channels brief has not landed yet
        self.write("raw/04-market-channels.json", {"data": {"channels": []}, "findings": []})
        hard = [m for m in check_step.focus_problems(self.run_dir, "04-market", doc, self.st, 1) if "channel" in m]
        self.assertTrue(hard and level(hard[0]) == "hard", hard)

    def test_V131_channel_over_target(self):
        self.write("raw/06-strategy-balance.json", {"target": 300, "pick": {"parts": [
            {"part": "google", "channel": "Google Search", "budget": 6000, "results_p50": 10},
            {"part": "tldr", "channel": "TLDR AI", "budget": 4000, "results_p50": 40}]}})
        doc = self.doc("06-strategy", {"balance": {"source": "raw/06-strategy-balance.json", "target": 300}})
        p = check_step.slim_problems(self.run_dir, "06-strategy", doc, self.st)
        self.assertEqual(len(p), 1)
        self.assertIn("Google Search", p[0])
        self.assertIn("drop it or keep it as a probe", p[0])
        self.assertEqual(check_step.classify(p[0])["id"], "channel-over-target")

    def test_V132_checkpoint_3_paid_result_is_the_simulated_one(self):
        self.write("08-simulation.json", {"data": {"options": [
            {"id": "a", "chosen": False, "results": {"mql": {"p50": 60}}},
            {"id": "b", "chosen": True, "results": {"mql": {"p50": 83}}}]}})
        line = "Paid result, 42 days (option b): about %d MQLs at P50 (40–150), €400 per MQL (P10–P90 €200–€900)"
        for shown, bad in ((90, True), (83, False)):
            self.st["checkpoints"] = {"3": {"showings": [{"n": 1, "summary": [line % shown]}]}}
            p = check_step.paid_result_problems(self.run_dir, self.st)
            self.assertEqual(bool(p), bad, p)
            if p:
                self.assertEqual(level(p[0]), "hard")
        self.st["checkpoints"] = {"3": {"showings": [{"n": 1, "summary": ["Option b: something"]}]}}
        self.assertTrue(check_step.paid_result_problems(self.run_dir, self.st))  # no paid line at all

    def test_V127_claims_built_from_the_tags_and_the_piece_shape(self):
        with open(os.path.join(self.root, "companies", "acme", "brand.md"), "w", encoding="utf-8") as fh:
            fh.write('| P1 | p | price | "Search costs $5 per 1,000 requests" | S1 | 2026-12-01 | current |\n')
        pieces = lambda body: {"copy": {"pieces": [{"id": "A", "fields": [{"label": "Headline", "main": "Search for agents"},
                                                                          {"label": "Body", "main": body}]}]}}
        claims, p = check_step.copy_claims(self.run_dir, pieces("Just $5 per 1,000 requests {P1}."), self.st)
        self.assertEqual(p, [])
        self.assertEqual([(c["text"], c["source"]) for c in claims], [("$5 per 1,000 requests", "P1")])
        self.assertEqual(check_step.copy_code_check(self.run_dir, self.st, pieces("Just $5 per 1,000 requests {P1}.")), [])
        bad = check_step.copy_code_check(self.run_dir, self.st, pieces("Cheap at five dollars {P1}."))
        self.assertTrue(bad and level(bad[0]) == "hard", bad)
        old = dict(self.st, plugin_version=OLD)
        self.assertEqual(check_step.copy_claims(self.run_dir, pieces("$5 per 1,000 requests {P1}"), old)[0], [])
        long = {"copy": {"pieces": [{"id": "A", "fields": [{"label": "Body", "main": "one\ntwo\nthree"}]}]}}
        flag = check_step.slim_problems(self.run_dir, "07-copy", self.doc("07-copy", long), self.st)
        self.assertTrue(flag and level(flag[0]) == "soft", flag)

    def test_V126_V128_dropped_fields_are_not_required(self):
        ch = check_step.lean_problems(self.run_dir, "06a-challenge", self.doc("06a-challenge", {}), self.st)
        self.assertFalse([m for m in ch if "data.reasoning" in m])
        old = dict(self.st, plugin_version=OLD)
        self.assertTrue([m for m in check_step.lean_problems(self.run_dir, "06a-challenge", self.doc("06a-challenge", {}), old)
                         if "data.reasoning" in m])
        mp = self.doc("08-media-plan", {"options": [{"id": "a", "total": 1, "days": 1}], "learning": [{"channel": "x"}]})
        self.assertFalse([m for m in check_step.new_run_problems(self.run_dir, "08-media-plan", mp, self.st) if "simulated" in m])
        self.assertTrue([m for m in check_step.new_run_problems(self.run_dir, "08-media-plan", mp, old) if "simulated" in m])


class Docs(unittest.TestCase):
    def test_V130_V133_coordinator_uses_the_commands(self):
        skill = read("skills", "run", "SKILL.md")
        for cmd in ("cl-state <run> step", "cl-state <run> checkpoint", "cl-checkpoint <run>", "cl-plan <run>",
                    "--rebalance", "SubagentStop", "SendMessage", "skipped", "1,500 characters"):
            self.assertIn(cmd, skill, cmd)
        rules = read("reference", "rules.md")
        for rid in range(121, 135):
            m = re.search(r"(?m)^- \*\*V%d\. .*$" % rid, rules)
            self.assertTrue(m, rid)
            self.assertRegex(m.group(0), r"\*Source:\*|design choice", rid)  # every rule names its source


if __name__ == "__main__":
    unittest.main()
