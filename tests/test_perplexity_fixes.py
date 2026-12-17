"""Fixes V22-V39 from the Perplexity Search API run (rules.md, "Perplexity run fixes (1.1)"). V39's numbers are in
test_simulate_organic.py (test_V39_...); V29's zero layout shift is also checked after every cl-dashboard build."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

import _lab  # noqa: E402
from _lab import PLUGIN, PROJECT, SCRIPTS, env  # noqa: E402
import build_dashboard  # noqa: E402
import check_step  # noqa: E402
import guard_write  # noqa: E402
import lab_map  # noqa: E402
import wording  # noqa: E402

PPLX = os.path.join(PLUGIN, "example", "runs", "example-perplexity-search-api")
DASH = os.path.join(PLUGIN, "dashboard", "v7-publish")


def read(*p):
    with open(os.path.join(*p), encoding="utf-8") as f:
        return f.read()


def built():
    """The test project's dashboard data, built once (layout checks run in V29's own test)."""
    if not hasattr(built, "data"):
        r = _lab.build()
        assert r.returncode == 0, r.stdout + r.stderr
        d = os.path.join(PROJECT, "dashboard", "data")
        built.data = {f[:-5]: json.loads(read(d, f)) for f in os.listdir(d)}
        built.n = next(r["n"] for r in lab_map.read_runs(PROJECT) if r["folder"].endswith("example-perplexity-search-api"))
    return built.data


def row(name):
    return [r for r in built()[name] if r["cl_run"] == built.n]


class Dashboard(unittest.TestCase):
    def test_V22_every_example_label_follows_the_pattern(self):
        ex = [r for r in lab_map.read_runs(PROJECT) if str(r["n"]).startswith("example")]
        self.assertEqual(len(ex), 6)  # six examples from 1.2.9
        for r in ex:
            st = json.load(open(os.path.join(PROJECT, r["folder"], "state.json"), encoding="utf-8"))
            kind = st["setup"]["campaign_type"].replace("_", " ")
            self.assertRegex(r["short_name"], r"^Example · \S.* \(%s, (quick|full)\)$" % re.escape(kind), r)
            self.assertEqual(lab_map.run_label(PROJECT, st, r["n"]), r["short_name"])
        self.assertIn("Example · Perplexity Search API (lead gen, quick)", [r["short_name"] for r in ex])
        self.assertIn('"<prefix> · <Company> <Product> (<objective>, quick|full)"', _lab.rules())

    def test_V24_definitions_with_the_key_metric_never_custom(self):
        f = row("front")[0]
        self.assertFalse(any(re.search(r"\bMQL\b|definition", c) for c in f.get("custom") or []), f.get("custom"))
        self.assertEqual(f["definitions"]["mql"], "a sign-up that buys credits")
        self.assertIn("definitions", read(DASH, "v7.js"))
        kuka = [r for r in built()["front"] if r.get("goal") == "awareness"][0]
        self.assertIsNone(kuka.get("definitions"))  # B8: no MQL fields on an awareness page

    def test_V25_labels_follow_the_run_definitions(self):
        f = row("front")[0]
        self.assertEqual(f["lead_word"], "sign-up")
        self.assertIn("cost per sign-up", f["metrics"])
        self.assertEqual(build_dashboard.lead_word("an API sign-up (an account with an API key)"), "sign-up")
        self.assertEqual(build_dashboard.lead_word(None), "lead")
        labels = [s["label"] for s in f.get("sensitivity") or []] + [r.get("label") for r in row("front_sens")]
        self.assertTrue(any("sign-up" in str(x) for x in labels), labels)
        self.assertFalse(any(re.search(r"\blead\b", str(x), re.I) for x in labels), labels)

    def test_V26_channel_names_keep_their_casing(self):
        self.assertEqual(build_dashboard.assumption_label("tldr-ai.ctr", "TLDR AI newsletter"), "Click-through rate (TLDR AI)")
        text = json.dumps([row(n) for n in ("front", "front_sens", "rail", "step_view")], ensure_ascii=False)
        self.assertNotIn("Tldr", text)

    def test_V27_rail_shows_the_final_verdict(self):
        v = [r for r in row("rail") if r.get("lab") == "07-verify"]
        self.assertTrue(v)
        found = v[0].get("found") or ""
        self.assertTrue(found.startswith("Verdict: ready"), found)
        self.assertNotIn("rework;", found)

    def test_V28_organic_field_is_the_plan_summary(self):
        story = [r for r in row("story") if r.get("key") == "copy"][0]
        org = [g for g in story["groups"] if g["key"] == "organic"][0]
        self.assertTrue(org["lead"]["main"].startswith("12-month plan"), org["lead"])
        self.assertNotIn("Disclosure", org["lead"]["main"])

    def test_V29_rail_answers_wait_for_the_fonts(self):
        self.assertIn(".cl-rail:has(~ .cl-main.page-loading) .cl-cp-a { visibility: hidden; }", read(DASH, "index.html"))
        sys.path.insert(0, DASH)
        import overlap
        if not os.path.exists(overlap.CHROME):
            self.skipTest("Chrome not found")
        built()
        page = read(PROJECT, "dashboard", "preview.html")
        with tempfile.TemporaryDirectory() as tmp:  # the page with the layout check's watcher and probe, as overlap.check does
            path = os.path.join(tmp, "overlap.html")
            with open(path, "w", encoding="utf-8") as f:
                f.write(page.replace("<head>", "<head>" + overlap.WATCH, 1).replace("</body>", overlap.PROBE, 1))
            self.assertIsNone(overlap.measure(path, built.n, 1000, 900))

    def test_V43_chart_gets_its_room_back_when_the_window_widens(self):
        sys.path.insert(0, DASH)
        import overlap
        if not os.path.exists(overlap.CHROME):
            self.skipTest("Chrome not found")
        built()
        probe = """<html><body style="margin:0"><iframe id="f" src="file://%s?run=example-3" style="width:360px;height:900px;border:0"></iframe>
<script>var f=document.getElementById('f');setTimeout(function(){var d=f.contentDocument,h=d.querySelector('[data-draw="v3-timeline"]');
var at360=h.__keyH;f.style.width='1000px';setTimeout(function(){void d.body.offsetHeight;f.contentWindow.dash.draw('v3-timeline')},300);setTimeout(function(){var k=h.querySelector('.v3-key'),p=document.createElement('pre');
p.id='r';p.textContent=JSON.stringify([at360,h.__keyH,k?k.offsetHeight+6:null]);document.body.appendChild(p)},1500)},4000)</script></body></html>"""
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "grow.html")
            open(path, "w", encoding="utf-8").write(probe % os.path.join(PROJECT, "dashboard", "preview.html"))
            out = overlap.chrome([overlap.CHROME, "--headless=new", "--allow-file-access-from-files", "--window-size=1100,900",
                                  "--virtual-time-budget=9000", "--dump-dom", "file://" + path]) or ""
        m = re.search(r'<pre id="r">(.*?)</pre>', out)
        self.assertTrue(m, "probe did not run")
        at360, at1000, key = json.loads(m.group(1))
        self.assertGreater(at360, at1000)  # the notes wrap more at 360 px than at 1000 px
        self.assertEqual(at1000, max(30, key))  # the room kept for them follows the current width

    def test_V31_checkpoint_text_in_plain_words(self):
        text = " ".join(" ".join(s["summary"]) for r in row("checkpoints") for s in r["showings"])
        self.assertFalse(wording.CHECKPOINT_BAD.search(text), wording.CHECKPOINT_BAD.search(text))
        self.assertEqual(wording.checkpoint_line("Goal growth, 56 days", [], "Lead gen"), "Goal Lead gen, 56 days")
        self.assertEqual(check_step.checkpoint_problems(PPLX), [])  # the shipped run's own text passes the check
        self.assertIn("cl-check-step <run> checkpoint", read(PLUGIN, "skills", "run", "SKILL.md"))


class Agents(unittest.TestCase):
    def new_run(self, step, data, **state):
        """A temporary run from 1.1.0-dev.3 on with one step file."""
        d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, d, True)
        st = dict({"plugin_version": "1.1.0-dev.3", "company": "c", "product": "p", "setup": {"goal": "growth"}}, **state)
        json.dump(st, open(os.path.join(d, "state.json"), "w"))
        json.dump({"schema": "s", "step": step, "agent": "a", "company": "c", "product": "p", "status": "complete",
                   "headline": "h", "summary": ["s"], "data": data}, open(os.path.join(d, step + ".json"), "w"))
        return check_step.check(d, step)[0]

    def test_V23_one_dated_rate_when_currencies_mix(self):
        mixed = {"budget": "€20,000", "cpl": "$80"}
        self.assertTrue(any("V23" in p for p in self.new_run("06-strategy", mixed)))
        rate = {"pair": "EUR/USD", "rate": 1.0894, "date": "2026-11-30", "source": "https://www.ecb.europa.eu/x",
                "quote": "USD 1.0894"}
        self.assertFalse([p for p in self.new_run("06-strategy", mixed, fx=rate) if "V23" in p])
        summary = dict(rate, source="S1 08-media-plan.json")  # a rate taken from another step's summary
        self.assertTrue(any("V23" in p for p in self.new_run("06-strategy", mixed, fx=summary)))
        self.assertFalse(self.new_run("06-strategy", {"budget": "€20,000"}))
        old = self.new_run("06-strategy", mixed, plugin_version="1.1.0-dev.2")  # older runs keep their shape
        self.assertFalse([p for p in old if "V23" in p])
        self.assertIn("data.fx", read(PLUGIN, "agents", "market-researcher.md"))

    def test_V30_agents_write_their_own_extra_files(self):
        root = os.path.realpath(tempfile.gettempdir())
        ok = lambda a, p: guard_write.path_ok(a, p, root)
        self.assertTrue(ok("market-researcher", "runs/r/04-market-keywords.csv"))
        self.assertTrue(ok("market-researcher", "runs/r/raw/04-keywords.csv"))
        self.assertTrue(ok("copywriter", "runs/r/raw/07-copy-offer.md"))
        self.assertFalse(ok("copywriter", "runs/r/07-verify.json"))
        self.assertFalse(ok("copywriter", "runs/r/raw/07-verify-r0.json"))
        self.assertFalse(ok("strategist", "runs/r/07-copy-x.md"))

    def test_V32_product_name_checked_before_research(self):
        skill = read(PLUGIN, "skills", "run", "SKILL.md")
        start = skill.split("## Phase 1: research", 1)[0]
        self.assertIn("Product name check (V32)", start)
        self.assertIn("setup.product_check", start)

    def test_V33_big_platform_pick_needs_a_reason(self):
        pick = {"channels": ["Google", "Reddit"], "channel_why": {"text": "t"}}
        self.assertTrue(any("V33" in p for p in self.new_run("06-strategy", pick)))
        pick["channel_why"]["vs_cheaper"] = "TLDR AI is €51 per sign-up but reaches 1/10 of the searchers"
        self.assertFalse(self.new_run("06-strategy", pick))
        self.assertFalse(self.new_run("06-strategy", {"channels": ["TLDR AI", "Reddit"]}))
        self.assertIn("Any channel is allowed", read(PLUGIN, "agents", "strategist.md"))

    def test_V34_gated_or_ungated_always_asked(self):
        q = json.loads(read(PLUGIN, "reference", "questions.json"))["offer_gating"]
        self.assertIn("(recommended)", q["options"][0]["label"])
        self.assertIn("**The funnel decides the gating (V108, was V86's separate question).**", read(PLUGIN, "skills", "run", "SKILL.md"))

    def test_V35_rating_before_the_wrap_up_entry(self):
        wrap = read(PLUGIN, "skills", "run", "reference.md").split("## Wrap-up", 1)[1].split("\n## ", 1)[0]  # V120: read when needed
        steps = re.findall(r"^(\d+)\. \*\*([^*]+)\*\*", wrap, re.M)
        self.assertTrue(steps[0][1].startswith("Rating first"), steps)
        self.assertLess(wrap.index("final_rating"), wrap.index("Lessons"))

    def test_V36_V37_media_plan_learning_and_simulated_ranges(self):
        bare = {"options": [{"id": "a"}]}
        probs = self.new_run("08-media-plan", bare, mode="paid")
        self.assertTrue(any("V36" in p for p in probs))
        self.assertTrue(any("V37" in p for p in probs))
        ok = {"learning": [{"channel": "Reddit", "min_budget": 1500, "days": 14, "source": "S1"}],
              "options": [{"id": "a", "simulated": {"p10": 1, "p50": 2, "p90": 3, "prob_under_ceiling": 0.6}}]}
        self.assertFalse(self.new_run("08-media-plan", ok, mode="paid"))
        self.assertIn("media-planner", guard_write.ALLOWED_COMMANDS)
        self.assertIn("Bash", read(PLUGIN, "agents", "media-planner.md").split("\n---", 1)[0])

    def test_V38_every_cost_row_has_its_unit(self):
        row_ = {"channel": "TLDR AI", "low": 80, "high": 400, "currency": "USD"}
        self.assertTrue(any("V38" in p for p in self.new_run("04-market", {"cost_per_mql": [row_]})))
        row_.update(unit="per MQL", source_definition="demo, trial or content sign-up")
        self.assertFalse([p for p in self.new_run("04-market", {"cost_per_mql": [row_]}) if "V38" in p])

    def test_V39_turn_limits(self):
        turns = lambda a: int(re.search(r"^maxTurns: (\d+)$", read(PLUGIN, "agents", a + ".md"), re.M).group(1))
        self.assertEqual(turns("media-planner"), 45)  # V124
        self.assertIn('"paid"', read(PLUGIN, "skills", "campaign-simulation", "SKILL.md"))  # mixed with a paid mix (V39)

    def test_V40_rework_round_checks_only_what_changed(self):
        d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, d, True)
        os.makedirs(os.path.join(d, "raw"))
        w = lambda p, x: json.dump({"data": x}, open(os.path.join(d, p), "w"))
        w("raw/07-copy-r0.json", {"claims": [{"text": "same"}, {"text": "was failed"}, {"text": "old wording"}]})
        w("raw/07-verify-r0.json", {"claims": [{"text": "same", "result": "pass", "source": "P1"},
                                               {"text": "was failed", "result": "fail"}, {"text": "old wording", "result": "pass"}]})
        w("07-copy.json", {"claims": [{"text": "same"}, {"text": "was failed"}, {"text": "new wording"}]})
        s = check_step.verify_scope(d)
        self.assertEqual(s["round"], 1)
        self.assertEqual(s["recheck"], ["was failed", "new wording"])
        self.assertEqual(s["carry"], [{"text": "same", "result": "pass", "source": "P1"}])
        self.assertEqual(check_step.main([d, "verify-scope"]), 0)
        real = check_step.verify_scope(PPLX)  # the Perplexity run: round 2 rechecks part of the claims, not all
        self.assertTrue(real["recheck"] and real["carry"])
        # V87 replaced rounds with one pass; verify_scope stays for runs made before 1.2
        self.assertIn("No rounds", read(PLUGIN, "skills", "run", "SKILL.md"))
        self.assertIn("one pass", read(PLUGIN, "agents", "verifier.md"))

    def test_V41_every_agent_pass_is_timed(self):
        st = {"plugin_version": "1.1.0-dev.4", "steps": {"01-competitors": {"status": "done"},
                                                         "checkpoint-1": {"status": "done"}, "02-content": {"status": "pending"}}}
        self.assertEqual(len(check_step.passes_problems(st)), 1)
        st["steps"]["01-competitors"]["passes"] = [{"started": "a", "ended": "b", "seconds": 300, "why": "first"}]
        self.assertFalse(check_step.passes_problems(st))
        st["steps"]["01-competitors"]["passes"].append({"started": "a", "ended": "b", "seconds": 60, "why": "because"})
        self.assertEqual(len(check_step.passes_problems(st)), 1)
        self.assertFalse(check_step.passes_problems(dict(st, plugin_version="1.1.0-dev.3")))  # older runs: none
        self.assertIn("every agent pass is recorded (V41) by code", read(PLUGIN, "skills", "run", "SKILL.md"))  # V93

    def test_V42_cl_simulate_reruns_every_example_input(self):
        """Machine files are never reworded, so every example's simulator input still runs (V42)."""
        import glob
        import simulate
        inputs = sorted(glob.glob(os.path.join(PLUGIN, "example", "runs", "*", "raw", "08-sim-input*.json")))
        self.assertEqual(len({p.split(os.sep)[-3] for p in inputs}), 6)  # six examples from 1.2.9
        for p in inputs:
            out = simulate.run(p, runs=1000, seed=42)
            self.assertTrue(out["options"], p)
            if p.endswith("-nostop.json") and not os.path.exists(p.replace("08-sim-input", "08-sim-output")):
                continue  # cl-simfiles saves the no-stop input only and uses its results in memory (sim_files.py)
            shipped = json.loads(read(p.replace("08-sim-input", "08-sim-output")))
            self.assertEqual([o["id"] for o in out["options"]], [o["id"] for o in shipped["options"]], p)
        self.assertTrue(wording.is_machine(inputs[0]))

    def test_proposals_and_parked_items_are_written_down(self):
        rules = _lab.rules()
        for doc in ("docs/challenger-checkpoint-mockup.md", "docs/run-time-analysis.md"):
            self.assertIn(doc, rules)
            self.assertTrue(os.path.exists(os.path.join(os.path.dirname(PLUGIN), "..", doc)))
        self.assertIn("rename pass", read(os.path.dirname(PLUGIN), "..", "docs", "run-time-analysis.md").lower())
        self.assertIn("Parked for 1.2", rules)


if __name__ == "__main__":
    unittest.main()
