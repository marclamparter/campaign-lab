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
        r = subprocess.run([sys.executable, os.path.join(DASH, "make.py")], capture_output=True, text=True,
                           env=dict(env(), CL_SKIP_LAYOUT_CHECKS="1"))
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
        self.assertEqual(len(ex), 3)
        for r in ex:
            st = json.load(open(os.path.join(PROJECT, r["folder"], "state.json"), encoding="utf-8"))
            kind = st["setup"]["campaign_type"].replace("_", " ")
            self.assertRegex(r["short_name"], r"^Example · \S.* \(%s\)$" % re.escape(kind), r)
            self.assertIn(lab_map.example_label(PROJECT, st), r["short_name"])
        self.assertIn("Example · Perplexity Search API (lead gen)", [r["short_name"] for r in ex])
        self.assertIn('"Example · <Company> <Product> (<campaign type>)"', read(PLUGIN, "reference", "rules.md"))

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

    def test_V31_checkpoint_text_in_plain_words(self):
        text = " ".join(" ".join(s["summary"]) for r in row("checkpoints") for s in r["showings"])
        self.assertFalse(wording.CHECKPOINT_BAD.search(text), wording.CHECKPOINT_BAD.search(text))
        self.assertIn("Goal Lead gen", text)
        # the check the coordinator runs before asking: it still sees the run's own (older) text
        self.assertTrue(any("'growth'" in p for p in check_step.checkpoint_problems(PPLX)))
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
        self.assertIn("Gated or ungated, always asked (V34)", read(PLUGIN, "skills", "run", "SKILL.md"))

    def test_V35_rating_before_the_wrap_up_entry(self):
        wrap = read(PLUGIN, "skills", "run", "SKILL.md").split("## Wrap-up", 1)[1].split("\n## ", 1)[0]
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
        self.assertEqual(turns("simulator"), 35)
        self.assertEqual(turns("media-planner"), 35)
        self.assertIn('"paid": {"mix": [...]}', read(PLUGIN, "agents", "simulator.md"))

    def test_proposals_and_parked_items_are_written_down(self):
        rules = read(PLUGIN, "reference", "rules.md")
        for doc in ("docs/challenger-checkpoint-mockup.md", "docs/run-time-analysis.md"):
            self.assertIn(doc, rules)
            self.assertTrue(os.path.exists(os.path.join(os.path.dirname(PLUGIN), "..", doc)))
        self.assertIn("rename pass", read(os.path.dirname(PLUGIN), "..", "docs", "run-time-analysis.md").lower())
        self.assertIn("Parked for 1.2", rules)


if __name__ == "__main__":
    unittest.main()
