"""V78-V83 end to end on a fresh Quick run with a target that's too tight.

A fresh project (the plugin's own setup) gets two new runs of the user's own, made from the Perplexity example's
step files (a quick run) with the Setup an owner would give: a €20,000 budget and a max cost of €900 per MQL, both
locked. Each run goes through what the run does with the plugin's own scripts:
1. step 6: the strategist's balance (the write hook allows the command; `cl-simulate --balance` on the plan),
   recorded in 06-strategy.json and checked by cl-check-step;
2. checkpoint 2: the locks rule out 70%, so at most three choices, the recommended first, Keep last;
3. the owner's pick: one run keeps €900 ("won't be hit", once, on the card), the other takes the suggested target
   (a plain chance of 70% or more, no label);
4. step 8 and the dashboard: cl-simulate at the run's target, then the plugin's make.py and the page in Chrome.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lab import PLUGIN  # noqa: E402
import check_step  # noqa: E402

sys.path.insert(0, os.path.join(PLUGIN, "dashboard", "v7-publish"))
import collide  # noqa: E402

VERSION = json.load(open(os.path.join(PLUGIN, ".claude-plugin", "plugin.json")))["version"]
TIGHT = 900
KEEP, TAKE = "2026-12-04-tightco-keep", "2026-12-04-tightco-take"
_DIR = {}


def run_cmd(args, root, **kw):
    env = dict(os.environ, CLAUDE_PROJECT_DIR=root, CL_TEST_PROJECT=root, CL_SKIP_LAYOUT_CHECKS="1")
    return subprocess.run(args, cwd=root, env=env, capture_output=True, text=True, **kw)


def load(*p):
    return json.load(open(os.path.join(*p), encoding="utf-8"))


def save(obj, *p):
    json.dump(obj, open(os.path.join(*p), "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def new_run(root, name):
    run = os.path.join(root, "runs", name)
    shutil.copytree(os.path.join(root, "runs", "example-perplexity-search-api"), run)
    st = load(run, "state.json")
    st.pop("example", None)
    # dev.10: the inputs are the Perplexity example's, typed before V142 (unknown inputs); this test is about V78-V83
    st.update(run="runs/" + name, name=name, started="2026-12-04", updated="2026-12-04", plugin_version="1.2.0-dev.10",
              effort="quick")
    st["dashboard"] = {"url": None, "published": None, "manifest_hash": None}
    st["setup"]["budget"] = {"total": 20000, "max_cost": {"per": "mql", "value": TIGHT}, "must_use": []}
    st["setup"]["locks"] = {"budget": True, "target": True, "days": False, "must_use": []}
    save(st, run, "state.json")
    return run, st


def strategist_balance(root, run, st):
    """Step 6: the plan as a cl-simulate input with the balance block, run as the strategist runs it."""
    plan = load(run, "raw", "08-sim-input.json")
    plan["options"] = [o for o in plan["options"] if o["id"] == "tldr-weighted"]
    plan["ceiling"] = {"cost_per_mql": TIGHT}
    locks = st["setup"]["locks"]
    plan["balance"] = {"option": "tldr-weighted", "metric": "cost_per_mql",
                       "locks": {k: locks[k] for k in ("budget", "target", "days")}, "must_use": locks["must_use"],
                       "unknown": {"part": "tldr-ai", "assumption": "price_per_placement", "how": "ask TLDR AI for its rate card"}}
    rel = "runs/%s/raw/06-strategy-balance-input.json" % os.path.basename(run)
    save(plan, root, rel)
    cmd = "cl-simulate %s --balance --runs 2000 --out %s" % (rel, rel.replace("-input", ""))
    hook = run_cmd([sys.executable, os.path.join(PLUGIN, "scripts", "guard_write.py"), "strategist"], root,
                   input=json.dumps({"tool_name": "Bash", "tool_input": {"command": cmd}, "cwd": root}))
    r = run_cmd([os.path.join(PLUGIN, "bin", "cl-simulate")] + cmd.split()[1:], root)
    assert r.returncode == 0, r.stderr
    return hook, load(root, rel.replace("-input", ""))


def record_balance(run, out):
    doc = load(run, "06-strategy.json")
    p = out["pick"]
    doc["data"]["balance"] = {"source": "raw/06-strategy-balance.json", "metric": out["metric"], "target": out["target"],
                              "target_set": out["target_set"], "chance": p["chance"], "target_at_70": p["target_at_70"],
                              "volume": p["volume"], "reaches": out["reaches"], "changes": out["changes"],
                              "blocked": out["blocked"], "choices": out["choices"]}
    save(doc, run, "06-strategy.json")
    return doc


def step8_at(root, run, target, kept):
    """Step 8 at the run's target: cl-simulate on the run's input, then the simulation and recommendation files."""
    name = os.path.basename(run)
    inp = load(run, "raw", "08-sim-input.json")
    inp["ceiling"]["cost_per_mql"] = target
    save(inp, run, "raw", "08-sim-input.json")
    r = run_cmd([os.path.join(PLUGIN, "bin", "cl-simulate"), "runs/%s/raw/08-sim-input.json" % name, "--runs", "2000",
                 "--out", "runs/%s/raw/08-sim-output.json" % name], root)
    assert r.returncode == 0, r.stderr
    out = {o["id"]: o for o in load(run, "raw", "08-sim-output.json")["options"]}
    sim = load(run, "08-simulation.json")
    sim["data"]["ceiling"]["value"] = target
    for o in sim["data"]["options"]:
        cc = ((out[o["id"]].get("parts") or {}).get("paid") or out[o["id"]])["ceiling_check"]["cost_per_mql"]
        o["prob_under_ceiling"], o["target_at_70"] = cc["prob_under_ceiling"], cc["target_at_70"]
    save(sim, run, "08-simulation.json")
    chosen = next(o for o in sim["data"]["options"] if o.get("chosen"))
    rec = load(run, "10-recommendation.json")
    rec["data"]["target_cost_per_mql"]["high"] = target
    rec["data"]["passes_ceiling"] = chosen["prob_under_ceiling"] >= 0.70
    rec["data"]["target_kept"] = ({"target": target, "chance": chosen["prob_under_ceiling"],
                                   "target_at_70": chosen["target_at_70"], "at": "checkpoint 2"} if kept else None)
    save(rec, run, "10-recommendation.json")
    return chosen


def project():
    if _DIR:
        return _DIR
    root = os.path.realpath(tempfile.mkdtemp(prefix="cl-fresh-balance-"))
    import atexit
    atexit.register(shutil.rmtree, root, True)
    r = run_cmd([sys.executable, os.path.join(PLUGIN, "scripts", "setup_project.py"), root], root)
    assert r.returncode == 0, r.stderr
    for name in (KEEP, TAKE):
        run, st = new_run(root, name)
        hook, out = strategist_balance(root, run, st)
        _DIR[name] = {"run": run, "hook": hook, "balance": out, "before": check_step.check(run, "06-strategy")[0]}
        record_balance(run, out)
        _DIR[name]["after"] = check_step.check(run, "06-strategy")[0]
        target = TIGHT if name == KEEP else next(c["value"] for c in out["choices"] if c["id"] == "target")
        _DIR[name]["target"] = target
        _DIR[name]["chosen"] = step8_at(root, run, target, kept=name == KEEP)
    r = run_cmd([sys.executable, os.path.join(PLUGIN, "dashboard", "v7-publish", "make.py")], root)
    assert r.returncode == 0, r.stdout + r.stderr
    _DIR["root"] = root
    return _DIR


def page_id(name):
    """The page's id for a run folder (lab_map.read_runs: n), as in ?run=<id>."""
    import lab_map
    return next(r["n"] for r in lab_map.read_runs(project()["root"]) if os.path.basename(str(r["folder"])) == name)


def front(name):
    rows = load(project()["root"], "dashboard", "data", "front.json")
    return next(r for r in rows if r["cl_run"] == page_id(name))


class FreshTightTarget(unittest.TestCase):
    def test_V79_the_strategist_balances_before_checkpoint_2(self):
        p = project()[KEEP]
        self.assertEqual(p["hook"].returncode, 0, p["hook"].stdout + p["hook"].stderr)  # the write hook allows it
        self.assertTrue(any("data.balance" in x for x in p["before"]), p["before"])      # check fails without it
        self.assertEqual([x for x in p["after"] if "balance" in x], [])                  # and passes with it

    def test_V82_V83_checkpoint_2_offers_at_most_three_choices(self):
        out = project()[KEEP]["balance"]
        self.assertFalse(out["reaches"])
        self.assertIsNotNone(out["blocked"], "€900 with a locked €20,000 can't reach 70%")
        ch = out["choices"]
        self.assertTrue(2 <= len(ch) <= 3, ch)
        self.assertTrue(ch[0]["recommended"])
        self.assertEqual(ch[-1]["id"], "keep")
        for c in ch[:-1]:  # every option but Keep reaches 70%
            if c["id"] == "test_unknown":
                self.assertIsNotNone(c["value"])
            else:
                self.assertGreaterEqual(c["chance"], 0.70, c)
        target = next(c for c in ch if c["id"] == "target")
        self.assertGreater(target["value"], TIGHT)

    def test_V83_a_kept_target_is_said_once_on_the_card(self):
        f = front(KEEP)
        self.assertEqual(f["target_kept"], "checkpoint 2")
        self.assertLess(f["prob_under_ceiling_pct"], 70)
        self.assertGreater(f["target_at_70"], TIGHT)

    def test_V78_the_taken_target_reaches_70(self):
        p = project()[TAKE]
        self.assertGreaterEqual(p["chosen"]["prob_under_ceiling"], 0.70)

    @unittest.skipUnless(os.path.exists(collide.CHROME), "needs Chrome")
    def test_V83_the_page_labels_only_the_kept_target(self):
        import browser
        d = project()
        url = "file://%s/dashboard/preview.html" % d["root"]
        ready = "!!document.querySelector('.v7-parts dt') && !document.querySelector('.cl-main.page-loading')"
        conf = ("[...document.querySelectorAll('.v7-parts dt')].filter(d=>d.textContent==='Confidence')"
                ".map(d=>d.nextElementSibling.textContent)[0]")
        b = browser.Browser(collide.CHROME)
        self.addCleanup(b.close)
        seen = {}
        for name in (KEEP, TAKE):
            t = b.tab(url + "?run=" + page_id(name), 1440, 900, ready)
            try:
                seen[name] = (t.ev(conf), t.ev("document.body.innerText + '\\n' + [...document.querySelectorAll('.v11-box')].map(e=>e.textContent).join('\\n')"))  # V196: the notes are in the Notes box
            finally:
                t.close()
        keep, page = seen[KEEP]
        pct = front(KEEP)["prob_under_ceiling_pct"]
        # V182 (owner, 2026-12-17): the card says the chance plainly; the 70% target goes in the card's Notes line, once
        self.assertEqual(keep, "%d%% chance of staying under €900 per MQL" % pct)
        self.assertEqual(page.count("For a 70% chance: €"), 1, "said once, in the Notes box")
        self.assertNotIn("Won't be hit", page)
        take, page = seen[TAKE]
        t = d[TAKE]["target"]
        self.assertRegex(take, r"^\d+% chance of staying under €" + format(int(t), ",") + " per MQL$")
        self.assertGreaterEqual(int(take.split("%")[0]), 70)
        self.assertNotIn("Won't be hit", page)
        self.assertNotIn("For a 70% chance", page)


if __name__ == "__main__":
    unittest.main()
