"""The 1.2.0 release fixes from the Harvey run (rules.md V141-V147): a wide channel scan in one pass, no invented
defaults, a why for numbers that move between checkpoints 2 and 3, the two-level campaign type, the wrap-up that
starts by itself, minutes per pass and recorded sleeps, and the strategist's must-read files by code."""
import io
import _lab  # noqa: E402
import re
import json
import os
import shutil
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest import mock

from _lab import PLUGIN
import check_step  # noqa: E402
import plan_draft  # noqa: E402
import timing  # noqa: E402

NEW = "1.2.0-dev.11"


class Run(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp(prefix="cl-rel120-")
        self.addCleanup(shutil.rmtree, self.root, True)
        self.run_dir = os.path.join(self.root, "runs", "r")
        os.makedirs(os.path.join(self.run_dir, "raw"))
        self.state({"plugin_version": NEW, "status": "running", "setup": {"goal": "growth"}, "steps": {}})

    def write(self, name, obj):
        with open(os.path.join(self.run_dir, name), "w", encoding="utf-8") as fh:
            json.dump(obj, fh)

    def state(self, st):
        self.write("state.json", st)

    def hook(self, call):
        out = io.StringIO()
        with redirect_stdout(out), mock.patch.dict(os.environ, {"CLAUDE_PROJECT_DIR": self.root}):
            timing.hook(json.dumps(dict(call, cwd=self.root)))
        return out.getvalue()


def part(channel, spec, probe=False):
    p = {"channel": channel, "budget": 1000, "assumptions": {"ctr": spec}}
    if probe:
        p["probe"] = True
    return p


class WideScan(unittest.TestCase):
    def test_V141_every_kind_or_a_fix(self):
        rows = [{"type": t} for t in ("search", "social", "video", "communities", "review site", "podcast", "newsletter")]
        msg = check_step.kinds_problems({"channels": rows}, "04-market.json")
        self.assertEqual(len(msg), 1)
        self.assertIn("no event channel", msg[0])
        self.assertEqual(check_step.classify(msg[0])["level"], "hard")
        self.assertEqual(check_step.kinds_problems({"channels": rows + [{"type": "events"}]}, "x"), [])


class NoInventedDefaults(unittest.TestCase):
    def test_V142_typed_default_narrow_unknown_and_missing_probe(self):
        typed = {"options": [{"paid": {"mix": [part("g", {"low": 0.01, "high": 0.02, "source": "assumption: typical"})]}}]}
        self.assertIn("has no source", check_step.unknown_problems(typed, "x")[0])
        narrow = {"options": [{"paid": {"mix": [part("g", {"low": 0.01, "high": 0.02, "source": "unknown: no CTR"})]}}]}
        msgs = " ".join(check_step.unknown_problems(narrow, "x"))
        self.assertNotIn("must be wide", msgs)  # V177: widened by code, never a stop
        spec = narrow["options"][0]["paid"]["mix"][0]["assumptions"]["ctr"]
        self.assertAlmostEqual(spec["high"] / spec["low"], 3.0, places=6)
        self.assertIn('"probe": true', msgs)
        for m in check_step.unknown_problems(narrow, "x"):
            self.assertEqual(check_step.classify(m)["id"], "unknown-input")
        sourced = {"options": [{"paid": {"mix": [part("g", {"low": 0.01, "high": 0.02, "source": "04-F3"})]}}]}
        self.assertEqual(check_step.unknown_problems(sourced, "x"), [])

    def test_V142_cl_plan_widens_and_marks_the_probe(self):
        cfg = {"options": [{"paid": {"mix": [part("g", {"low": 0.01, "high": 0.02, "source": "unknown (carried)"}),
                                             part("l", {"value": 0.5, "type": "fixed", "source": "unknown"})]}}]}
        plan_draft._unknown_wide(cfg)
        self.assertEqual(check_step.unknown_problems(cfg, "x"), [])
        rate = cfg["options"][0]["paid"]["mix"][1]["assumptions"]["ctr"]
        self.assertLessEqual(rate["high"], 1.0)


class KeepSourced(Run):
    def test_V142_V136_an_unknown_input_is_not_put_back(self):
        """cl-simfiles' V136 pass never undoes cl-plan's widening of an unknown input."""
        narrow = {"low": 0.01, "high": 0.02, "source": "unknown: no CTR"}
        self.write("raw/b.json", {"balance": {"option": "a"}, "options": [{"id": "a", "paid": {"mix": [part("g", dict(narrow))]}}]})
        cfg = {"drafted_from": "raw/b-out.json", "options": [{"id": "a", "paid": {"mix": [part("g", dict(narrow))]}}]}
        plan_draft._unknown_wide(cfg)
        self.write("raw/08-sim-input.json", cfg)
        self.write("raw/b-out.json", {})
        self.assertEqual(plan_draft.unsourced_changes(self.run_dir, fix=True), [])


class MovedWhy(Run):
    def test_V143_moved_numbers_need_a_why(self):
        self.write("raw/bal-out.json", {"pick": {"budget": 25000, "p50": 333, "volume": 75}})
        self.write("raw/08-sim-input.json", {"drafted_from": "raw/bal-out.json", "options": [
            {"id": "a", "paid": {"mix": [{"channel": "l", "budget": 25000}]}}, {"id": "a-lean"}]})
        self.write("raw/08-sim-output.json", {"options": [
            {"id": "a", "results": {"mql": {"p50": 58}, "cost_per_mql": {"p50": 351}}},
            {"id": "a-lean", "results": {"mql": {"p50": 40}, "cost_per_mql": {"p50": 300}}}]})
        self.assertEqual(check_step.moved(self.run_dir, "growth"), [("mql", 75, 58)])
        d = {"schema": "x", "step": "08-media-plan", "agent": "x", "company": "c", "product": "p", "status": "complete",
             "headline": "h", "summary": [], "data": {}}
        st = {"plugin_version": NEW, "setup": {"goal": "growth"}, "mode": "paid"}
        self.assertTrue(any("changed_why" in m for m in check_step.wide_problems(self.run_dir, "08-media-plan", d, st)))
        d["data"]["changed_why"] = "LinkedIn CTR re-sourced lower"
        self.assertFalse(any("changed_why" in m for m in check_step.wide_problems(self.run_dir, "08-media-plan", d, st)))


def setup_q():
    return json.load(open(os.path.join(PLUGIN, "reference", "questions.json"), encoding="utf-8"))


def read_p(*p):
    return open(os.path.join(PLUGIN, *p), encoding="utf-8").read()


class CampaignType(unittest.TestCase):
    def screen(self):
        return next(s for s in setup_q()["setup"] if any(x["topic"] == "campaign type" for x in s))

    def test_V151_1_objective_everywhere(self):
        self.assertEqual(self.screen()[0]["chip"], "Objective")
        self.assertIn("<span>Objective</span><output class=\"v4-val v8-g v8-tags\" aria-label=\"Objective\" data-draw=\"v10-objective\"", read_p("dashboard", "v7-publish", "index.html"))  # V195: tags
        self.assertIn('["Objective", f.campaign_type]', read_p("dashboard", "v7-publish", "v7.js"))  # old runs: new label, own value
        for f in (("agents", "strategist.md"), ("skills", "run", "SKILL.md"), ("..", "..", "README.md")):
            self.assertNotRegex(read_p(*f), r"(?i)campaign type", f)

    def test_V151_2_two_button_questions_one_line_each(self):
        obj, focus = self.screen()
        self.assertFalse(obj.get("chat") or focus.get("chat"))
        self.assertEqual(obj["options"][0], {"each": "types", "names": ["Lead gen", "Awareness", "Conversion"]})
        self.assertEqual(obj["options"][1]["label"], "Let research decide")
        self.assertEqual([o["label"] for o in focus["options"]], ["Demand gen", "ABM", "Product launch", "Let research decide"])
        self.assertTrue(all(o.get("description") for o in obj["options"][1:] + focus["options"]))
        import lab_map
        lines = {t["name"]: t.get("line") for t in lab_map.load(PLUGIN)["types"]}
        self.assertTrue(all(lines[n] for n in obj["options"][0]["names"]))

    def test_V151_3_titles_name_the_other_choices(self):
        obj, focus = self.screen()
        self.assertIn("Also possible: Traffic, Engagement, App promotion, etc. (type it under Other).", obj["title"])
        self.assertIn("Also possible: Nurture, Events/webinars, Re-engagement, Retention, None, etc. (type it under Other).",
                      focus["title"])
        conn = next(x for s in setup_q()["setup"] for x in s if x["topic"] == "connections")
        for tool in ("Google Ads", "LinkedIn Ads", "HubSpot", "Clay"):
            self.assertIn(tool, conn["title"])

    def test_V151_4_metrics_follow_the_objective_focus_adds_at_most_one(self):
        book = read_p("reference", "playbook.md")
        self.assertIn("| Engagement | awareness |", book)
        focus = book[book.index("**Focus (optional"):].split("\n", 1)[0]
        self.assertIn("never the key metrics", focus)
        extras = focus[focus.index("At most one extra metric"):]
        self.assertEqual(len(re.findall(r"(ABM|Product launch|Events/webinars), ([^;.]+)", extras)), 3)
        for name, extra in re.findall(r"(ABM|Product launch|Events/webinars), ([^;.]+)", extras):
            self.assertNotIn(",", extra.replace("*", ""), name)  # one metric each
        self.assertIn("The metrics follow the objective only (V151)", read_p("skills", "run", "SKILL.md"))
        self.assertIn("suggested: function (o) { return (tp.suggested", read_p("dashboard", "v7-publish", "v7.js"))  # objective only

    def test_V144_focus_topic_only_from_dev11(self):
        old = {"plugin_version": "1.2.0-dev.10", "setup": {"goal": "growth"}, "setup_answers": []}
        self.assertNotIn("campaign focus", check_step.setup_problems(old)[0])
        self.assertIn("campaign focus", check_step.setup_problems(dict(old, plugin_version=NEW))[0])


class SetupAsksAgain(unittest.TestCase):
    """V150: 'Change an earlier answer' once per screen; an unanswered question is asked again, never research."""

    def test_V150_change_once_per_screen_on_its_last_question(self):
        q = json.load(open(os.path.join(PLUGIN, "reference", "questions.json"), encoding="utf-8"))
        for i, screen in enumerate(q["setup"]):
            where = [j for j, x in enumerate(screen) for o in x["options"] if o.get("label") == "Change an earlier answer"]
            if i and not where:  # the last question's four options are full: it says so in its hint (V151)
                self.assertEqual(len(screen[-1]["options"]) + len(screen[-1]["options"][0].get("names") or [1]) - 1, 4)
                self.assertIn("To change an earlier answer, type it under Other.", screen[-1]["hint"])
                continue
            self.assertEqual(where, [len(screen) - 1], [x["topic"] for x in screen])
            self.assertEqual(screen[-1]["options"][-1]["label"], "Change an earlier answer")
        for x in [x for s in q["setup"] for x in s]:
            self.assertNotRegex(x.get("hint") or "", r"(?i)skip it to let research", x["topic"])
            if x["topic"] in ("mode", "lead"):
                self.assertIn("Let research decide", [o.get("label") for o in x["options"]], x["topic"])
            self.assertLessEqual(len(x["options"]), 4 if not x.get("chat") else 99, x["topic"])

    def test_V150_unanswered_is_asked_again_never_research(self):
        skill = open(os.path.join(PLUGIN, "skills", "run", "SKILL.md"), encoding="utf-8").read()
        self.assertIn("An unanswered question is asked again, never decided for the user (V150)", skill)
        self.assertIn("ask again every question of the current screen that has no answer yet (never record them as research)", skill)
        self.assertNotIn("A skipped question** (no option picked", skill)
        self.assertNotIn("a skipped answer is \"Let research decide\"", skill)


class MetricsAsked(Run):
    """V152: key metrics is a button question, and cl-state setup stops while a Setup question is unanswered."""

    def test_V152_metrics_has_buttons_and_no_skip_wording(self):
        m = next(x for s in setup_q()["setup"] for x in s if x["topic"] == "metrics")
        self.assertGreaterEqual(len(m["options"]), 2)  # the question tool needs two options
        skill = read_p("skills", "run", "SKILL.md")
        self.assertNotIn("asked in chat", skill)
        self.assertNotRegex(skill, r"no (answer|reply)\)? keeps")
        self.assertNotIn("asked in chat", setup_q()["about"])

    def test_V152_cl_state_setup_stops_on_a_missing_answer(self):
        import run_state
        topics = [x["topic"] for s in setup_q()["setup"] for x in s]
        answers = [{"topic": t, "answer": "x"} for t in topics if t != "metrics"]
        self.state({"plugin_version": NEW, "version_stamped": True, "company": "acme", "setup": {"goal": "growth"},
                    "setup_answers": answers, "steps": {}})
        with redirect_stdout(io.StringIO()) as out:
            self.assertEqual(run_state.main([self.run_dir, "setup"]), 1)
        self.assertIn("metrics", out.getvalue())


class SetupOrder(unittest.TestCase):
    """V153: every Setup screen is asked as a question (buttons), key metrics right after the objective, no total."""

    def test_V153_every_screen_is_a_button_question(self):
        for s in setup_q()["setup"]:
            for x in s:
                self.assertFalse(x.get("chat"), x["topic"])  # a screen shown only as text fails
                n = sum(len(o.get("names") or [1]) if o.get("each") else 1 for o in x["options"])
                self.assertGreaterEqual(n, 2, x["topic"])  # the question tool needs two options
                self.assertLessEqual(n, 4, x["topic"])
        skill = read_p("skills", "run", "SKILL.md")
        for k in range(1, 8):
            head = re.search(r"\*\*Screen %d: [^*]+\*\* \(one AskUserQuestion" % k, skill)
            self.assertTrue(head, "Screen %d is not asked with AskUserQuestion" % k)

    def test_V153_metrics_right_after_the_objective_with_three_buttons(self):
        topics = [s[0]["topic"] for s in setup_q()["setup"]]
        self.assertEqual(topics.index("metrics"), topics.index("campaign type") + 1)
        self.assertLess(topics.index("metrics"), topics.index("lead"))
        m = next(s[0] for s in setup_q()["setup"] if s[0]["topic"] == "metrics")
        self.assertEqual([o["label"] for o in m["options"]],
                         ["Use these (recommended)", "Let research decide", "Change an earlier answer"])
        self.assertIn("{suggested}", m["options"][0]["description"])

    def test_V153_no_screen_total(self):
        self.assertIn('"Setup <n>:"', read_p("skills", "run", "SKILL.md"))
        for f in (("skills", "run", "SKILL.md"), ("reference", "questions.json")):
            self.assertNotIn("<total>", read_p(*f), f)
        self.assertNotIn("<total>", _lab.rules())


class ShortSetup(unittest.TestCase):
    """V154: short, plain Setup questions; one run-time figure from effort-levels.md."""

    def q(self, topic):
        return next(x for s in setup_q()["setup"] for x in s if x["topic"] == topic)

    def test_V154_1_company_one_line_and_the_new_company_note(self):
        c = self.q("company")
        self.assertEqual(c["title"], "Company name and website? (e.g. Acme, https://acme.com)")
        self.assertEqual(c["new_company_note"], "First run for a new company is always Full.")
        self.assertNotIn("New company", [o.get("label") for o in c["options"]])  # typed under Other, not asked twice
        self.assertIn("new_company_note", read_p("skills", "run", "SKILL.md"))

    def test_V154_2_one_time_figure_from_effort_levels(self):
        import lab_map
        runs, mins = lab_map.read_effort(read_p("reference", "effort-levels.md"))
        self.assertEqual((mins["quick"], mins["full"]), (30, 60))  # V158: the purpose's limits
        want = "Quick run (under %d min) or Full run (under %d min)?" % (mins["quick"], mins["full"])
        self.assertEqual(self.q("run size")["title"], want)
        readme = read_p("..", "..", "README.md")
        self.assertIn("| **Quick** | under %d minutes |" % mins["quick"], readme)
        self.assertIn("| **Full** | under %d minutes |" % mins["full"], readme)
        rules = _lab.rules()
        self.assertIn("quick under %d min" % mins["quick"], rules)
        self.assertIn("full under %d min" % mins["full"], rules)
        lab = lab_map.load(PLUGIN)
        self.assertIn("full run under %d min" % mins["full"], lab_map.dataset(lab)[0]["dashboard"].get("time_value", "")
                      or json.dumps(lab_map.dataset(lab)[0]))
        for text in [read_p(*f) for f in (("skills", "run", "SKILL.md"), ("reference", "questions.json"), ("..", "..", "README.md"))] + [_lab.rules()]:
            self.assertNotRegex(text, r"(?i)(full|first|quick) run[^.|]{0,40}(~|about )\d+ ?min")

    def test_V154_3_connections_buttons_and_examples(self):
        c = self.q("connections")
        self.assertEqual([o["label"] for o in c["options"]], ["Public research only", "Use what's already connected",
                                                               "Connect a tool (API key or webhook)", "Change an earlier answer"])
        for tool in ("Google Ads", "LinkedIn Ads", "HubSpot", "Clay"):
            self.assertIn(tool, c["title"] + c.get("hint", ""))

    def test_V154_4_every_question_short_and_plain(self):
        for x in [x for s in setup_q()["setup"] for x in s]:
            self.assertNotIn("\n", x["title"], x["topic"])
            self.assertLessEqual(len(x["title"]), 120, x["topic"])
            h = x.get("hint") or ""
            self.assertLessEqual(len(h), 60, x["topic"])
            self.assertNotIn("\n", h, x["topic"])
            if h:
                self.assertNotIn(x["title"].rstrip("?"), h, x["topic"])
                for o in x["options"]:
                    if o.get("label") and len(o["label"]) > 12:
                        self.assertNotIn(o["label"], h, x["topic"])


class ToolListsMatchTheGuard(unittest.TestCase):
    """V155: every agent's tools list and guard_write.py agree; a block says not to retry."""

    def guard(self, agent, tool, args=None):
        import subprocess
        import sys
        call = {"agent_type": "campaign-lab:" + agent, "tool_name": tool, "tool_input": args or {}, "cwd": PLUGIN}
        return subprocess.run([sys.executable, os.path.join(PLUGIN, "scripts", "guard_write.py")], input=json.dumps(call),
                              capture_output=True, text=True, env=dict(os.environ, CLAUDE_PROJECT_DIR=tempfile.gettempdir()))

    def test_V155_every_agent_list_and_the_guard_agree(self):
        import guard_write
        for agent in guard_write.ALLOWED_PATHS:
            tools = guard_write.agent_tools(agent)
            self.assertTrue(guard_write.HARNESS_TOOLS <= tools, agent)
            self.assertEqual(self.guard(agent, "SubagentHandback").returncode, 0, agent)
            self.assertIn("Bash", tools, agent)  # every agent may at least read its clock
            r = self.guard(agent, "Bash", {"command": "cl-time runs/r left x"})
            self.assertEqual(r.returncode, 0, (agent, r.stderr))
            for prefix in guard_write.ALLOWED_COMMANDS.get(agent, []):
                self.assertIn("Bash", tools, agent)
        for agent, cmd in (("challenger", "cl-simulate runs/r/raw/06-strategy-balance.json --summary"),
                           ("copywriter", "cl-simulate runs/r/raw/06-strategy-balance.json --summary"),
                           ("verifier", "cl-check-step runs/r 07-copy")):
            r = self.guard(agent, "Bash", {"command": cmd})
            self.assertEqual(r.returncode, 0, (agent, r.stderr))
        self.assertEqual(set(guard_write.ALLOWED_PATHS), {os.path.basename(f)[:-3] for f in
                                                          __import__("glob").glob(os.path.join(PLUGIN, "agents", "*.md"))})

    def test_V155_a_block_says_do_not_retry(self):
        r = self.guard("challenger", "Bash", {"command": "cd runs/r && ls"})
        self.assertEqual(r.returncode, 2)
        self.assertIn("Don't retry this call", r.stderr)
        self.assertIn("cl-time <run> left <step>", r.stderr)
        self.assertIn("A blocked tool is never retried (V155)", read_p("reference", "output-format.md"))


class ShownAsPrinted(unittest.TestCase):
    def test_V156_code_built_lines_are_never_reworded(self):
        self.assertIn("paste its lines exactly as printed (V156", read_p("skills", "run", "SKILL.md"))
        msg = check_step.paid_result_problems.__code__.co_consts
        self.assertTrue(any("never reworded" in str(c) for c in msg))
        self.assertIn("V156", _lab.rules())


class WrapUpAndMustRead(Run):
    def setUp(self):
        super().setUp()
        self.write("timing.json", {"schema": timing.SCHEMA, "started": timing.now(), "ended": None, "passes": [],
                                   "waits": [], "open_wait": None})

    def test_V145_stop_is_sent_back_once_while_wrap_up_is_due(self):
        self.state({"plugin_version": NEW, "status": "running",
                    "steps": {"10-recommendation": {"status": "done"}, "wrap-up": {"status": "pending"}}})
        self.assertIn('"decision": "block"', self.hook({"hook_event_name": "Stop"}))
        self.assertEqual(self.hook({"hook_event_name": "Stop", "stop_hook_active": True}), "")
        self.state({"plugin_version": NEW, "status": "running",
                    "steps": {"10-recommendation": {"status": "done"}, "wrap-up": {"status": "done"}}})
        self.assertEqual(self.hook({"hook_event_name": "Stop"}), "")

    def test_V147_strategist_gets_learnings_and_playbook(self):
        open(os.path.join(self.root, "learnings.md"), "w").close()
        out = json.loads(self.hook({"hook_event_name": "SubagentStart", "agent_type": "campaign-lab:strategist"}))
        ctx = out["hookSpecificOutput"]["additionalContext"]
        self.assertIn("learnings.md", ctx)
        self.assertIn("playbook.md", ctx)
        self.assertEqual(self.hook({"hook_event_name": "SubagentStart", "agent_type": "campaign-lab:verifier"}), "")

    def test_V157_copywriter_gets_playbook_learnings_and_market(self):
        open(os.path.join(self.root, "learnings.md"), "w").close()
        self.write("04-market.json", {})
        out = json.loads(self.hook({"hook_event_name": "SubagentStart", "agent_type": "campaign-lab:copywriter"}))
        ctx = out["hookSpecificOutput"]["additionalContext"]
        for f in ("learnings.md", "playbook.md", "04-market.json"):
            self.assertIn(f, ctx)


class Timing(Run):
    def test_V146_minutes_per_pass_and_a_recorded_sleep(self):
        self.write("timing.json", {"schema": timing.SCHEMA, "started": "2026-12-05T10:00:00+01:00",
                                   "ended": "2026-12-05T18:00:00+01:00", "waits": [], "open_wait": None, "passes": [
            {"step": "06-strategy", "why": "first", "by": "agent", "started": "2026-12-05T10:00:00+01:00", "ended": "2026-12-05T10:10:00+01:00"},
            {"step": "06-strategy", "why": "retry", "by": "agent", "started": "2026-12-05T10:10:00+01:00", "ended": "2026-12-05T10:15:00+01:00"}]})
        with redirect_stdout(io.StringIO()):
            self.assertEqual(timing.cmd(self.run_dir, "sleep", ["2026-12-05T11:00:00+01:00", "2026-12-05T17:00:00+01:00",
                                                                 "--source", "pmset"]), 0)
        r = timing.report(self.run_dir)
        self.assertEqual(r["steps"]["06-strategy"]["each"], [{"why": "first", "minutes": 10.0}, {"why": "retry", "minutes": 5.0}])
        self.assertEqual(r["sleep_seconds"], 6 * 3600)
        self.assertEqual(r["machine_seconds"], 2 * 3600)

    def test_V146_coordinator_runs_at_medium(self):
        head = open(os.path.join(PLUGIN, "skills", "run", "SKILL.md"), encoding="utf-8").read().split("---")[1]
        self.assertIn("effort: medium", head)


class SpeedGuard(unittest.TestCase):
    """The owner's speed guard for 1.2.0 (2026-12-06): no fix may make a Full run slower than Harvey's 70.6 minutes,
    so no step's time budget goes up. Lower a number here when a budget is lowered; never raise one."""
    CEILING = {"full": {"01-competitors": 4, "02-content": 6, "03-ads": 5, "04-market": 6, "04-market-channels": 6,
                        "05-brand": 6, "06-strategy": 9, "06a-challenge": 3, "07-copy": 6, "07-verify": 2, "08-media-plan": 6},
               "quick": {"01-competitors": 2, "02-content": 3, "03-ads": 3, "04-market": 4, "05-brand": 3, "06-strategy": 5,
                         "06a-challenge": 3, "07-copy": 5, "07-verify": 2, "08-media-plan": 4}}  # 07-copy 4->5: V180, owner's yes

    def test_no_step_budget_goes_up(self):
        for level, steps in timing.BUDGETS.items():
            for step, minutes in steps.items():
                self.assertIn(step, self.CEILING[level], "%s %s: a new step with a budget adds time" % (level, step))
                self.assertLessEqual(minutes, self.CEILING[level][step], "%s %s budget went up" % (level, step))
        self.assertLessEqual(timing.NARROW_BUDGET, 3)
        self.assertLessEqual(timing.TARGETS["full"], 60)
        self.assertLessEqual(timing.TARGETS["quick"], 30)


if __name__ == "__main__":
    unittest.main()


class PageFixes(unittest.TestCase):
    """V159-V161: the run's currency on the page, formats next to their channels, the brand file's proof points,
    the focus in the Objective box."""

    @classmethod
    def setUpClass(cls):
        import _lab
        _lab.build()
        import lab_map
        d = os.path.join(_lab.PROJECT, "dashboard", "data")
        fronts = {r["cl_run"]: r for r in json.load(open(os.path.join(d, "front.json"), encoding="utf-8"))}
        rail = json.load(open(os.path.join(d, "rail.json"), encoding="utf-8"))
        cls.by = {}
        for x in lab_map.read_runs(_lab.PROJECT):
            name = x["folder"].split("example-", 1)[-1]
            cls.by[name] = (fronts[x["n"]], {r.get("lab"): r for r in rail if r["cl_run"] == x["n"]})

    def test_V159_one_money_formatter_with_the_runs_currency(self):
        for f in ("v4.js", "v7.js"):
            code = re.sub(r"//[^\n]*|/\*.*?\*/", "", read_p("dashboard", "v7-publish", f), flags=re.S)
            self.assertNotIn("€", code, f)  # every amount goes through window.clMoney
        self.assertIn("window.clMoney = function (v, cur, short)", read_p("dashboard", "v7-publish", "app.js"))
        self.assertEqual(self.by["harvey-command-center"][0]["currency"], "USD")
        self.assertEqual(self.by["supabase-database"][0]["currency"], "USD")

    def test_V160_each_format_next_to_its_channel(self):
        self.assertEqual(self.by["supabase-database"][0]["formats"],
                         ["Native ads (EthicalAds, daily.dev)", "Promoted posts (Reddit)",
                          "Newsletter sponsorships (Developer newsletters)", "Search ads (Google)"])
        self.assertEqual(self.by["harvey-command-center"][0]["formats"],
                         ["Lead Gen Form ads (LinkedIn)", "Search ads (Google)", "Newsletter placement (Newsletter)"])
        self.assertEqual(self.by["supabase-database"][0]["campaign_focus"], "Focus: research decides")

    def test_V161_brand_proof_points_from_the_brand_file(self):
        self.assertTrue(self.by["harvey-command-center"][1]["05-brand"]["found"].startswith("12 proof points"))


class OpenDashboard(unittest.TestCase):
    """V163: the wrap-up opens the dashboard and prints its link; the link only when opening fails."""

    def make(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location("cl_make", os.path.join(PLUGIN, "dashboard", "v7-publish", "make.py"))
        m = importlib.util.module_from_spec(spec)
        import _lab
        with mock.patch.dict(os.environ, {"CLAUDE_PROJECT_DIR": _lab.PROJECT}):
            spec.loader.exec_module(m)
        return m

    def test_V163_open_per_platform_and_link_only_on_failure(self):
        m = self.make()
        calls = []
        ok = lambda cmd, **kw: (calls.append(cmd), mock.Mock(returncode=0))[1]
        for plat, first in (("darwin", "open"), ("linux", "xdg-open"), ("win32", "cmd")):
            with mock.patch.object(m.sys, "platform", plat), mock.patch.object(m.subprocess, "run", ok):
                lines = m.open_lines("/p/dashboard/preview.html")
            self.assertEqual(calls[-1][0], first)
            self.assertEqual(lines, ["Dashboard: file:///p/dashboard/preview.html", "Your dashboard is open in your browser."])
        self.assertEqual(calls[-1][:4], ["cmd", "/c", "start", ""])
        with mock.patch.object(m.subprocess, "run", side_effect=OSError("no browser")):
            self.assertEqual(m.open_lines("/p/dashboard/preview.html"), ["Dashboard: file:///p/dashboard/preview.html"])
        with mock.patch.object(m.subprocess, "run", lambda cmd, **kw: mock.Mock(returncode=1)):
            self.assertEqual(len(m.open_lines("/p/dashboard/preview.html")), 1)
        self.assertIn("cl-dashboard --open", read_p("skills", "run", "reference.md"))
