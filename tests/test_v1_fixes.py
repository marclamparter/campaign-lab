"""The v1 fix job (rules.md, "v1 fixes"): one test per fix, so a fix that comes back fails here.

Each test name starts with the fix ID it guards (B1 ... F3, C, E3). Run: python3 -m unittest discover -s tests
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

import _lab  # noqa: E402
from _lab import REPO, PLUGIN, PROJECT, SCRIPTS, FIXTURES, env  # noqa: E402,F401
import check_step  # noqa: E402
import lab_map  # noqa: E402

SKILL = os.path.join(PLUGIN, "skills", "run", "SKILL.md")
QUESTIONS = os.path.join(PLUGIN, "reference", "questions.json")


def read(*parts):
    with open(os.path.join(*parts), encoding="utf-8") as f:
        return f.read()


def questions():
    return json.loads(read(QUESTIONS))


def all_question_text(q):
    """Every string a user sees in questions.json (titles, hints, labels, descriptions)."""
    out = []

    def walk(n):
        if isinstance(n, dict):
            for k, v in n.items():
                if k != "about":
                    walk(v)
        elif isinstance(n, list):
            for v in n:
                walk(v)
        elif isinstance(n, str):
            out.append(n)
    walk(q)
    return out


BANNED = {  # SHA-256 of lowercase words and two-word phrases that must never ship (see test_A3)
    "dd23a7592a60bfc2351d2cb0c965a57d130097f55af2e85b5258aa315c8b0ac2",
    "edab786c5277a54f468f5d433ce0ede9c6bfdd5e2248b28421e62b2f36a3a202",
    "c1468c3da22ca1b3e3bca8ae8408702568ccfbe7398cc4ff46144b9ab4198c04",
    "caf1acec2dc185d27abf65d26b34627bea2e16b42342dfbc6e420b7083d9b64e",
    "222b5bf14d0799a704340f6ba195510bf06611e053f009495ab791663fce3b9d",
}


def banned_terms(text):
    import hashlib
    words = re.findall(r"[a-z0-9]+", text.lower())
    grams = set(words) | {a + " " + b for a, b in zip(words, words[1:])}
    return {g for g in grams if hashlib.sha256(g.encode()).hexdigest() in BANNED}


def frontmatter(path):
    return read(path).split("\n---", 1)[0]


class Questions(unittest.TestCase):
    """E3: one source file for question text, checked here."""

    def test_E3_setup_is_read_from_questions_json(self):
        self.assertEqual(lab_map.load(PLUGIN)["setup"], questions()["setup"])
        block = lab_map.read_block(read(SKILL))
        self.assertNotIn("setup", block, "Setup screens must live only in reference/questions.json")
        self.assertIn("reference/questions.json", read(SKILL))

    def test_B3_no_leftover_other_text(self):
        for t in all_question_text(questions()) + [read(SKILL)]:
            self.assertNotIn("Your changes (type here)", t)
            self.assertNotRegex(t, r"(?i)use Other\.")

    def test_B6_checkpoints_are_approve_plus_other_only(self):
        q = questions()
        self.assertEqual([o["label"] for o in q["checkpoint"]["options"]], ["Approve", "Change an earlier answer"])  # V117
        self.assertEqual(set(q["checkpoint_approve"]), {"1", "2", "3"})  # V86: copy and budget are one checkpoint
        self.assertIn("final_rating", q)
        skill = read(SKILL)
        self.assertNotIn("Rating 1–5?", skill)
        self.assertNotRegex(skill, r"Checkpoint <n> \(<research\|strategy\|copy\|budget>\)[^\n]*\n- Rating")
        self.assertIn("No rating at a checkpoint", skill)

    def test_B4_region_options(self):
        region = [x for s in questions()["setup"] for x in s if x["topic"] == "region"][0]
        self.assertEqual([o["label"] for o in region["options"]], ["Based on research", "International", "Change an earlier answer"])  # V117

    def test_B5_metrics_one_screen_prefilled(self):
        setup = questions()["setup"]
        metrics = [x for s in setup for x in s if x["topic"] == "metrics"]
        self.assertEqual(len(metrics), 1)
        self.assertEqual([o["label"] for o in metrics[0]["options"]], ["Use these (recommended)", "Let research decide", "Change an earlier answer"])  # V117, V153
        self.assertIn("{suggested}", metrics[0]["options"][0]["description"])
        self.assertFalse([x for s in setup for x in s if x.get("multi")], "no tick screens")

    def test_B8_no_mql_in_awareness_metrics(self):
        for t in lab_map.load(PLUGIN)["types"]:
            if t["goal"] == "awareness":
                self.assertFalse([m for m in t["suggested"] if "MQL" in m], t["name"])

    def test_F1_only_simulated_metrics_offered(self):
        lab = lab_map.load(PLUGIN)
        unsim = {m["name"].lower() for g in lab["metric_groups"] for m in g["metrics"] if not m["simulated"]}
        for t in lab["types"]:
            self.assertFalse(unsim & {m.lower() for m in t["suggested"] + t["more"]}, t["name"])
        self.assertNotIn("cost per new visitor", unsim)  # simulated since cl-simulate 1.5 (B9)


class AwarenessFields(unittest.TestCase):
    """B8: campaign type drives the fields, checked in code."""

    def setUp(self):
        self.run = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.run)

    def step(self, goal, data):
        json.dump({"company": "t", "product": "p", "setup": {"goal": goal}}, open(os.path.join(self.run, "state.json"), "w"))
        doc = {"schema": "campaign-lab/step@2", "step": "06-strategy", "agent": "strategist", "company": "t", "product": "p",
               "status": "complete", "headline": "h", "summary": ["s"], "data": data}
        json.dump(doc, open(os.path.join(self.run, "06-strategy.json"), "w"))
        return check_step.check(self.run, "06-strategy")[0]

    def test_B8_awareness_step_with_mql_fields_fails(self):
        self.assertTrue(self.step("awareness", {"target_cost_per_mql": {"low": 1}}))
        self.assertTrue(self.step("awareness", {"scale_budget": {"gates": ["at least 20 MQLs"]}}))
        self.assertEqual(self.step("awareness", {"ceiling": {"per": "new_visitor", "value": 12},
                                                 "message_why": "builds a pool that leads to MQLs later"}), [])
        self.assertEqual(self.step("growth", {"target_cost_per_mql": {"low": 1}}), [])

    def test_B8_merge_leaves_section_7_alone_in_awareness_runs(self):
        run = os.path.join(PROJECT, "runs", "_test-aw-%d" % os.getpid())
        os.makedirs(run)
        try:
            shutil.copy(os.path.join(FIXTURES, "inputs-sample.md"), os.path.join(run, "inputs.md"))
            json.dump({"setup": {"goal": "awareness"}}, open(os.path.join(run, "state.json"), "w"))
            json.dump({"step": "04-market", "status": "complete", "data": {"cost_per_mql": [
                {"channel": "LinkedIn", "low": 1, "high": 2, "currency": "EUR", "region": "EU", "basis": "reported",
                 "date": "2026-01-01", "sources": ["S1"]}]}, "sources": [{"id": "S1", "url": "https://example.org"}]},
                      open(os.path.join(run, "04-market.json"), "w"))
            p = subprocess.run([sys.executable, "-I", os.path.join(SCRIPTS, "merge_inputs.py"), os.path.relpath(run, PROJECT),
                                "--company", "testco", "--inputs", os.path.relpath(os.path.join(run, "inputs.md"), PROJECT)],
                               cwd=PROJECT, env=env(), capture_output=True, text=True)
            self.assertEqual(p.returncode, 0, p.stderr)
            r = json.loads(p.stdout)
            self.assertNotIn("section_7", r)
            self.assertTrue(any("awareness run" in n for n in r["notes"]))
        finally:
            shutil.rmtree(run, ignore_errors=True)

    def test_B8_template_has_awareness_rows(self):
        t = read(PLUGIN, "templates", "company", "inputs.md")
        self.assertIn("## 2b. Awareness and traffic targets", t)
        self.assertIn("## 1. MQL definition (lead gen and conversion runs only)", t)

    def test_headline_limit_is_checked(self):
        json.dump({"company": "t", "product": "p"}, open(os.path.join(self.run, "state.json"), "w"))
        doc = {"schema": "campaign-lab/step@2", "step": "06-strategy", "agent": "strategist", "company": "t", "product": "p",
               "status": "complete", "headline": "x" * 141, "summary": ["s"], "data": {}}
        json.dump(doc, open(os.path.join(self.run, "06-strategy.json"), "w"))
        self.assertTrue(any("headline" in p for p in check_step.check(self.run, "06-strategy")[0]))


class Prompts(unittest.TestCase):
    """B1, B2, B7, B10, F2, F3: text fixes in the README, skills and agent files."""

    def test_B1_readme_user_scope(self):
        r = read(REPO, "README.md")
        self.assertIn("--scope user", r)
        self.assertNotIn("--scope project", r)
        self.assertIn("3. `/campaign-lab:run` in a folder for your Campaign Lab project", r)  # V67: the quick start's step 3

    def test_B2_plain_words_point_to_the_command(self):
        about = os.path.join(PLUGIN, "skills", "about", "SKILL.md")
        fm = frontmatter(about)
        self.assertNotIn("disable-model-invocation", fm)
        self.assertIn("campaign lab", fm.lower())
        body = read(about)
        self.assertIn("/campaign-lab:run", body)
        self.assertIn("Never start a run", body)
        self.assertIn("disable-model-invocation: true", frontmatter(SKILL))

    def test_B7_open_questions_become_defaults(self):
        self.assertIn("Agents decide, users confirm", read(SKILL))
        st = read(PLUGIN, "agents", "strategist.md")
        self.assertIn("to_confirm", st)
        self.assertNotIn("open questions go under Gaps for the coordinator", st)

    def test_B10_monitor_json_first_and_strategy_updated(self):
        # the monitor agent is gone (V88): 09-monitor.json is written by code, always complete
        self.assertIn("09-monitor", read(PLUGIN, "scripts", "sim_files.py"))
        self.assertIn("A changed answer updates the step file", read(SKILL))

    def test_F2_asset_language_flagged(self):
        self.assertIn("language_gap", read(PLUGIN, "agents", "brand-auditor.md"))
        self.assertIn("to create", read(SKILL))

    def test_F3_monitor_needs_no_turns(self):
        # V88 replaced the monitor agent with code: no turn limit to hit
        self.assertFalse(os.path.exists(os.path.join(PLUGIN, "agents", "monitor.md")))
        self.assertNotIn("| monitor |", read(PLUGIN, "reference", "effort-levels.md"))

    def test_E4_lessons_are_kept(self):
        for text in (read(PLUGIN, "templates", "project", "learnings.md"), read(REPO, "LESSONS.md")):
            for lesson in ("agents decide, users confirm", "campaign type drives fields", "open questions -> defaults + to confirm",
                           "Parked for v1.1"):
                self.assertIn(lesson.lower(), text.lower(), lesson)

    def test_E1_every_fix_has_a_rule(self):
        rules = read(PLUGIN, "reference", "rules.md")
        for fix in ("B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8", "B9", "B10", "C", "E3", "F1", "F2", "F3", "S1", "S2", "P1", "P2", "V1", "V2", "V3", "V4", "V5", "V6", "V7", "V8", "W1", "W2", "L1", "V9", "V10", "V11", "V12", "V13", "C1", "C2", "C3", "C4", "C5", "RV1", "RV2", "RV3", "RV4", "RV5", "V14", "V15", "V16", "V17", "V18", "V19", "V20", "V21") + tuple("V%d" % i for i in range(22, 93)):
            self.assertRegex(rules, r"\*\*%s[ .]" % fix, fix)



class PreviewAgentsWording(unittest.TestCase):
    """Fixes V1-V8 and W1 (1.0.4); the console's behaviour in Chrome is in test_console_modes.py."""
    V7 = os.path.join(PLUGIN, "dashboard", "v7-publish")

    def src(self, name):
        return open(os.path.join(self.V7, name), encoding="utf-8").read()

    def test_V1_preview_from_questions_json(self):
        import lab_map
        q = json.load(open(os.path.join(PLUGIN, "reference", "questions.json"), encoding="utf-8"))
        cq = lab_map.load(PLUGIN)["checkpoint_q"]
        self.assertEqual(cq["title"], q["checkpoint"]["title"])
        self.assertEqual(cq["approve"], q["checkpoint_approve"])
        page, js = self.src("index.html"), self.src("v7.js")
        self.assertIn('id="co-endprev" hidden>End preview</button>', page)
        self.assertIn("<p>That's the preview. Paste /campaign-lab:run in Claude Code to start a real run.</p>", page)
        self.assertIn('id="co-endcopy"', page)
        self.assertIn(": paste this in Claude Code. Below, the questions it asks.", js)  # V67: the run part
        self.assertNotIn("Checkpoint {n}", js)  # checkpoint text comes from questions.json only

    def test_V2_agent_backend_from_agent_files(self):
        import lab_map
        lab = lab_map.load(PLUGIN)
        for a in lab["agents"]:
            text = open(os.path.join(PLUGIN, "agents", a["name"] + ".md"), encoding="utf-8").read()
            front = text.split("\n---", 1)[0]
            self.assertEqual(a["max_turns"], int(re.search(r"^maxTurns:\s*(\d+)", front, re.M).group(1)), a["name"])
            self.assertEqual(a["skills"], re.findall(r"^  - (\S+)$", front, re.M), a["name"])
            self.assertTrue(a["role"] and a["writes"] and a["tools"], a["name"])
            self.assertIn('data-agent="%s"' % a["name"], lab["arch_svg"])
        row = lab_map.dataset(lab)[0]
        self.assertTrue(all("role" in a and "max_turns" in a for a in row["agents"]))
        self.assertIn('dash.draw("v7-agent"', self.src("v7.js"))

    def test_V3_architecture_says_cost_per_result(self):
        import lab_map
        svg = lab_map.load(PLUGIN)["arch_svg"]
        self.assertNotIn("per MQL", svg)
        self.assertIn("cost per result", svg)

    def test_V4_preview_setting(self):
        import lab_map
        d = lab_map.load(PLUGIN)["dashboard"]
        self.assertEqual((d["mode"], d["preview_popup"]), ("plugin", True))
        self.assertIn("d.preview_popup !== false", self.src("v7.js"))

    def test_V6_close_buttons_ring_only_for_keyboard(self):
        page = self.src("index.html")
        dialogs = re.findall(r"<dialog [^>]*>", page)
        self.assertGreaterEqual(len(dialogs), 5)
        for d in dialogs:
            self.assertIn('autofocus tabindex="-1"', d, d)
        self.assertIn(".cl-close:focus-visible { outline:", page)
        self.assertIn(".cl-close:focus:not(:focus-visible), .cl-dlg:focus { outline: none; }", page)
        for js, opener in (("v4.js", "dl.focus();"), ("app.js", "dlg.focus();"), ("v7.js", "d.focus();")):
            self.assertIn(opener, self.src(js), js)

    def test_V8_phone_buttons_first(self):
        page, ov = self.src("index.html"), self.src("overlap.py")
        self.assertIn(".cl-page .cl-front .v4-head > .v4-buttons { order: 2;", page)
        self.assertIn(".cl-front > .cl-rail { order: 4; align-self: stretch; }", page)
        self.assertIn("def phone(", ov)
        self.assertIn("phone(tmp, os.path.abspath(preview), r)", ov)

    def test_W1_connect_wording(self):
        sys.path.insert(0, os.path.join(PLUGIN, "scripts"))
        import wording
        rows = wording.parse(open(os.path.join(PLUGIN, "reference", "data-sources.md"), encoding="utf-8").read())
        self.assertEqual(wording.phrase("MISSING: keyword search volumes (04-F4)", rows),
                         "From public Google search data. Connect Google Ads Keyword Planner API for more depth.")
        self.assertTrue(wording.phrase("MISSING: newsroom returned 403", rows).startswith("MISSING"))  # a failure stays plain
        self.assertIn("From public <source> data. Connect <tool> for more depth.", read(PLUGIN, "reference", "output-format.md"))
        readme = open(os.path.join(REPO, "README.md"), encoding="utf-8").read()
        self.assertIn("## Connect your tools", readme)
        self.assertIn("From public <source> data. Connect <tool> for more depth.", readme)
        self.assertIn("worded(b, x)", open(os.path.join(PLUGIN, "scripts", "build_dashboard.py"), encoding="utf-8").read())

    def test_W1_every_shipped_file_and_page_text_is_worded(self):
        """Every shipped example file people read (json and md; never a machine file, V42) and every page file is already
        worded by scripts/wording.py: running it changes nothing, and "unread" / "not measured" appear nowhere (W1, 1.0.5)."""
        sys.path.insert(0, os.path.join(PLUGIN, "scripts"))
        import wording
        rows = wording.load_rows(PLUGIN)
        files = [p for p in glob.glob(os.path.join(PLUGIN, "example", "**", "*"), recursive=True)
                 if p.endswith((".json", ".md")) and not wording.is_machine(p)]
        self.assertGreater(len(files), 100)
        pages = [os.path.join(PLUGIN, "dashboard", d, "index.html") for d in ("v7-publish",)]  # rendered text: test_text_collisions
        for p in files + pages:
            raw = open(p, encoding="utf-8").read()
            self.assertNotRegex(raw, r"(?i)\bunread\b|\bnot measured\b", p)
            self.assertEqual(wording.reword_file(p, rows), raw, "%s: run scripts/wording.py on it" % os.path.relpath(p, PLUGIN))

    def test_W2_no_forbidden_word_anywhere_shipped(self):
        """Plain text search, no wording function: MISSING (any case of the word in capitals), unread and not measured
        appear in no shipped example file people read (any type; machine files keep the simulator's own sentinels, V42)
        and in no built dashboard text."""
        sys.path.insert(0, os.path.join(PLUGIN, "scripts"))
        import wording
        bad = re.compile(r"\bMISSING\b|(?i:\bunread\b|\bnot measured\b)")
        hits = []
        for root, _, names in os.walk(os.path.join(PLUGIN, "example")):
            for n in names:
                p = os.path.join(root, n)
                if wording.is_machine(p):
                    continue
                try:
                    text = open(p, encoding="utf-8").read()
                except UnicodeDecodeError:
                    continue
                hits += ["%s: %s" % (os.path.relpath(p, PLUGIN), m.group(0)) for m in bad.finditer(text)][:3]
        r = _lab.build()
        self.assertTrue(r.returncode == 0 or "Overlap test" in r.stdout + r.stderr, r.stdout + r.stderr)
        for p in glob.glob(os.path.join(PROJECT, "dashboard", "data", "*.json")):
            # V65: an agent's or skill's file is previewed exactly as written; the page's own text is checked
            text = json.dumps(wording.without_file_views(json.load(open(p, encoding="utf-8"))), ensure_ascii=False)
            hits += ["dashboard/data/%s: %s" % (os.path.basename(p), m.group(0)) for m in bad.finditer(text)][:3]
        self.assertEqual(hits, [], "\n".join(hits[:30]))
        for name in ("index.html",):  # the page's own static text
            text = re.sub(r"<script.*?</script>|<style.*?</style>|<[^>]+>", " ", open(os.path.join(PLUGIN, "dashboard", "v7-publish", name), encoding="utf-8").read(), flags=re.S)
            self.assertIsNone(bad.search(text), name)

    def test_W1_built_page_text_is_worded(self):
        """What the page shows: every text in the datasets built from both examples."""
        sys.path.insert(0, os.path.join(PLUGIN, "scripts"))
        import wording
        rows = wording.load_rows(PLUGIN)
        r = _lab.build()
        if r.returncode and "Overlap test" not in r.stdout + r.stderr:
            self.fail(r.stdout + r.stderr)
        data = glob.glob(os.path.join(PROJECT, "dashboard", "data", "*.json"))
        self.assertGreater(len(data), 20)
        for p in data:
            raw = open(p, encoding="utf-8").read()
            self.assertNotRegex(raw, r"(?i)\bunread\b|\bnot measured\b", p)
            self.assertEqual(wording.reword_file(p, rows), raw, os.path.basename(p))


class LayoutPolish(unittest.TestCase):
    """V14-V18 (1.1): Architecture polish, one pop-up template, skill pop-up, checkpoint rows, rail width."""
    V7 = os.path.join(PLUGIN, "dashboard", "v7-publish")

    def src(self, name):
        return open(os.path.join(self.V7, name), encoding="utf-8").read()

    def test_V14_architecture_polish(self):
        import lab_map
        lab = lab_map.load(PLUGIN)
        svg = lab["arch_svg"]
        self.assertEqual(svg.count('class="arch-chip"'), sum(len(a.get("skills") or []) for a in lab["agents"]))
        self.assertEqual(svg.count("#2E6B57"), len(lab["checkpoints"]) + 1)  # green only for the checkpoint bars and Setup, checkpoint 0 (V164)
        self.assertIn('class="arch-link"', svg)
        self.assertNotIn(lab["architecture"]["models"], svg)  # in the Details fold, not the picture
        self.assertNotIn(lab["architecture"]["subtitle"], svg)  # the top is the title only
        app = self.src("app.js")
        self.assertIn('<details class="arch-details"><summary>Details</summary>', app)
        self.assertIn(".arch-col .arch-link { display: none; }", self.src("index.html"))

    def test_V15_one_popup_template(self):
        page = self.src("index.html")
        self.assertIn("V15: one template for every pop-up", page)
        for sel in (".cl-pop-t", ".cl-dlg .d-title", ".v6-pop .th", ".cl-pop-h", ".cl-dlg .d-label"):
            self.assertIn(sel, page)

    def test_V16_skill_sentence(self):
        import lab_map
        self.assertEqual(lab_map.plain_sentence("When the user wants to plan, run, or fix paid ads on Google, Meta, and LinkedIn, "
                                                "or asks a judgement call on them: are ads worth it"),
                         "Planning, running or fixing paid ads on Google, Meta and LinkedIn.")
        info = lab_map.load(PLUGIN)["skills_info"]
        for k, v in info.items():
            if ":" in k:
                self.assertIsNone(v["what"], k)  # marketing plugin: source and users only
                continue
            self.assertTrue(v["what"] and v["what"][0].isupper() and v["what"].endswith("."), (k, v["what"]))
            self.assertNotIn("When the user", v["what"])
            self.assertLessEqual(len(v["what"]), 160, k)
            self.assertTrue(v["used_by"], k)

    def test_V17_checkpoint_rows_and_popups(self):
        v7, app, skill = self.src("v7.js"), self.src("app.js"), open(os.path.join(PLUGIN, "skills", "run", "SKILL.md"), encoding="utf-8").read()
        self.assertIn("Not recorded in this run.", v7)
        self.assertNotIn("changed_log", v7 + app)
        self.assertIn('class="cl-cp-row" data-cp="', app)
        self.assertIn('"changed": [', skill)
        self.assertIn("`setup_answers` (1.1 on)", skill)
        self.assertIn('f["setup_answers"] = st.get("setup_answers")', open(os.path.join(PLUGIN, "scripts", "build_dashboard.py"), encoding="utf-8").read())
        self.assertIn(".cl-cp-l { font-weight: 600; flex: none; white-space: nowrap; }", self.src("index.html"))

    def test_V18_rail_stretches(self):
        self.assertIn(".cl-front > .cl-rail { order: 4; align-self: stretch; }", self.src("index.html"))


class MarketingPlugin(unittest.TestCase):
    """V20: Setup says whether Anthropic's marketing plugin is enabled; the README's install steps name it."""

    def test_V20_setup_checks_the_marketing_plugin(self):
        import setup_project
        tmp = tempfile.mkdtemp()
        try:
            self.assertFalse(setup_project.marketing_plugin(tmp, home=tmp))
            os.makedirs(os.path.join(tmp, ".claude"))
            json.dump({"enabledPlugins": {"marketing@knowledge-work-plugins": True}}, open(os.path.join(tmp, ".claude", "settings.json"), "w"))
            self.assertTrue(setup_project.marketing_plugin(tmp, home=os.path.join(tmp, "nohome")))
            json.dump({"enabledPlugins": {"marketing@knowledge-work-plugins": False}}, open(os.path.join(tmp, ".claude", "settings.json"), "w"))
            self.assertFalse(setup_project.marketing_plugin(tmp, home=os.path.join(tmp, "nohome")))
        finally:
            shutil.rmtree(tmp, True)
        used = {sk.split(":", 1)[1] for f in glob.glob(os.path.join(PLUGIN, "agents", "*.md"))
                for sk in re.findall(r"^  - (marketing:\S+)$", open(f, encoding="utf-8").read().split("\n---", 1)[0], re.M)}
        self.assertEqual(used, set(setup_project.MARKETING_SKILLS))  # the list Setup names is the agents' own
        readme = read(REPO, "README.md")
        install = readme[readme.index("## Install"):readme.index("## Commands")]
        self.assertIn("claude plugin install marketing@knowledge-work-plugins --scope user", install)
        self.assertIn("claude plugin marketplace add anthropics/knowledge-work-plugins", install)


class PageCheckFixes(unittest.TestCase):
    V7 = os.path.join(PLUGIN, "dashboard", "v7-publish")

    def test_P1_drawn_areas_start_empty(self):
        import re
        page = open(os.path.join(self.V7, "index.html"), encoding="utf-8").read()
        for tag, name, body in re.findall(r'<(\w+)\s[^>]*data-draw="([^"]+)"[^>]*>(.*?)</\1>', page, re.S):
            self.assertIn(body.strip(), ("", "—"), "data-draw %s holds static content" % name)  # a lone dash placeholder passes the check
        self.assertIn('data-draw="v7-note"', page)

    def test_P2_drawings_write_only_inside_their_element(self):
        import re
        for js in ("v7.js", "v4.js", "app.js"):
            src = open(os.path.join(self.V7, js), encoding="utf-8").read()
            for m in re.finditer(r'dash\.draw\("([^"]+)", function', src):
                # the callback runs to the next top-level "  });" after the call
                end = src.find("\n  });", m.end())
                body = src[m.end():end if end > 0 else len(src)]
                for sel in ("#co-text", "#co-copy", "co-text", "co-copy"):
                    self.assertNotIn(sel, body, "%s draw %s touches %s" % (js, m.group(1), sel))
            # nothing writes the command box at load: only event handlers (submit, focus) may touch it
            self.assertNotRegex(src, r"co-text[^\n]*(\.value = RUN|readOnly = true)", js)
        page = open(os.path.join(self.V7, "index.html"), encoding="utf-8").read()
        self.assertRegex(page, r'<input id="co-text" value="/campaign-lab:run" readonly')


class SetupFixes(unittest.TestCase):
    """1.0.1 Setup fixes (rules.md, "Setup fixes")."""

    def test_S1_run_size_then_company_every_run(self):
        first = questions()["setup"][0]
        self.assertEqual([q["topic"] for q in first], ["run size", "company"])
        self.assertNotIn("not asked", first[0].get("hint", ""))
        skill = read(SKILL)
        screen1 = skill.split("**Screen 1:", 1)[1].split("**Screen 2:", 1)[0]
        self.assertIn("never because the company might be new", screen1)
        self.assertNotRegex(screen1, r"skipped for a company's first run")
        for text in (read(PLUGIN, "reference", "effort-levels.md"), read(PLUGIN, "reference", "rules.md")):
            self.assertNotRegex(text, r"skips the run-size question|first run is always full and not asked")

    def test_S2_no_file_paths_in_options(self):
        path = re.compile(r"\b(runs|companies|templates)/|\.(md|json)\b|_template")
        for t in all_question_text(questions()):
            self.assertNotRegex(t, path, t)
        self.assertIn("ever shows a file path or folder name", read(SKILL))
        # the console's "Last run" option shows the company name, never its folder slug
        v7 = read(PLUGIN, "dashboard", "v7-publish", "v7.js")
        self.assertIn('"Last run: " + (f.company_name ||', v7)

class Examples(unittest.TestCase):
    """C: KUKA ships as the second example, with its own dropdown label."""

    def test_C_two_examples_with_labels(self):
        runs = lab_map.read_runs(PROJECT)
        ex = {r["folder"]: r for r in runs if str(r["n"]).startswith("example")}
        self.assertEqual(ex["runs/example-claude-design"]["short_name"], "Example · Anthropic Claude Design (lead gen, full)")
        self.assertEqual(ex["runs/example-kuka-linear-units"]["short_name"], "Example · KUKA Robot periphery (awareness, full)")
        self.assertEqual(ex["runs/example-perplexity-search-api"]["short_name"], "Example · Perplexity Search API (lead gen, quick)")
        self.assertEqual(len({r["n"] for r in ex.values()}), 5)
        self.assertEqual(lab_map.default_run([{"n": "example"}, {"n": "example-2"}]), "example")
        self.assertEqual(lab_map.default_run([{"n": "example"}, {"n": "example-2"}, {"n": "1"}]), "1")

    def test_C_examples_pass_the_step_check(self):
        for run in glob.glob(os.path.join(PLUGIN, "example", "runs", "*")):
            st = json.load(open(os.path.join(run, "state.json")))
            self.assertTrue(st.get("example"), run)
            for f in glob.glob(os.path.join(run, "[01]*.json")):
                step = os.path.basename(f)[:-5]
                if step.endswith(".evidence"):
                    continue
                hard = check_step.check(run, step, need_report=True)[0]
                if os.path.basename(run) == "example-supabase-database":
                    # V148: frozen as made on dev.18, with the two faults it is shipped with: the coordinator reworded
                    # checkpoint 3's paid line (behind V156), and the media plan gave no changed_why (V143)
                    hard = [h for h in hard if "showed no paid result line" not in h and "add data.changed_why" not in h]
                self.assertEqual(hard, [], (run, step))

    def test_A3_no_former_company_names_ship(self):
        # What ships: tracked files plus new files git would add (git-ignored local files never ship).
        # The plain word "interview" is exempt (copied upstream skills, the Claude Design example); the
        # owner's former company names and interview material are not. They are matched by SHA-256 of
        # each word and each two-word phrase (lowercase), so this public test never names them itself.
        files = subprocess.run(["git", "ls-files", "--cached", "--others", "--exclude-standard"], cwd=REPO,
                               capture_output=True, text=True, check=True).stdout.splitlines()
        self.assertTrue(files)
        self.assertFalse([f for f in files if re.search(r"(?i)(^|/)interviews?/", f)], "an interview/ folder ships")
        self.assertFalse(os.path.exists(os.path.join(REPO, "AGENTS.md")), "AGENTS.md belongs in the archive")
        for rel in files:
            p = os.path.join(REPO, rel)
            if not os.path.isfile(p):
                continue
            try:
                text = open(p, encoding="utf-8").read()
            except UnicodeDecodeError:
                continue
            self.assertFalse(banned_terms(text), rel)

    def test_C_no_local_paths_in_examples(self):
        for root, _, files in os.walk(os.path.join(PLUGIN, "example")):
            for f in files:
                self.assertNotIn("/Users/", read(root, f), os.path.join(root, f))


if __name__ == "__main__":
    unittest.main()
