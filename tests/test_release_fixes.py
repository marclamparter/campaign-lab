"""V50-V58: the 1.1.0 release fixes (rules.md, "Release 1.1.0 fixes"). Page checks need Chrome and are skipped without it."""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _lab  # noqa: E402
from _lab import REPO, PLUGIN, PROJECT  # noqa: E402
import check_step  # noqa: E402
import lab_map  # noqa: E402

V7 = os.path.join(PLUGIN, "dashboard", "v7-publish")
sys.path.insert(0, V7)
import collide  # noqa: E402

EXAMPLES = os.path.join(PLUGIN, "example")
PPLX = os.path.join(EXAMPLES, "runs", "example-perplexity-search-api")
LABEL = re.compile(r"^(Example|\d+) · \S.* \([a-z][a-z ]*, (quick|full)\)$")  # V50
# V58: the machine's user and host names and a home-folder path (split so this file does not match itself)
# V71: a claude.ai artifact link (the artifacts are private; their links never go in the public repository)
ARTIFACT_LINK = re.compile(r"claude\.ai/(?:[a-z]+/)*artifacts?/[A-Za-z0-9_-]+")
PRIVATE = re.compile("f" + r"ev\.io|(?<![A-Za-z0-9+/])f" + r"ev(?![A-Za-z0-9])|Macs-M" + "ac|Mac's M" + r"ac|/Users/[A-Za-z0-9._-]+")


def read(*p):
    with open(os.path.join(*p), encoding="utf-8") as f:
        return f.read()


def git(*a):
    return subprocess.run(["git"] + list(a), cwd=REPO, capture_output=True, text=True, errors="replace").stdout


def probe(extra, widths=(400,), run=None):
    """collide.check on the test project's page with extra HTML before </body>."""
    _lab.build()
    preview = os.path.join(PROJECT, "dashboard", "preview.html")
    page = read(preview).replace("</body>", extra + "</body>", 1)
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, "control.html")
        open(p, "w", encoding="utf-8").write(page)
        return collide.check(p, run or collide.runs(page)[0], widths=list(widths))


class Labels(unittest.TestCase):
    def test_V50_one_function_builds_every_label(self):
        runs = lab_map.read_runs(PROJECT)
        self.assertEqual(len(runs), 6)  # six examples from 1.2.9
        for r in runs:
            self.assertRegex(r["short_name"], LABEL, r)
        self.assertIn("Example · Perplexity Search API (lead gen, quick)", [r["short_name"] for r in runs])
        # an own run gets the same pattern with its number
        with tempfile.TemporaryDirectory() as root:
            shutil.copytree(os.path.join(EXAMPLES, "companies", "perplexity"), os.path.join(root, "companies", "perplexity"))
            st = json.loads(read(PPLX, "state.json"))
            st.pop("example")
            os.makedirs(os.path.join(root, "runs", "2027-01-01-mine"))
            json.dump(st, open(os.path.join(root, "runs", "2027-01-01-mine", "state.json"), "w"))
            mine = lab_map.read_runs(root)
            self.assertEqual([r["short_name"] for r in mine], ["1 · Perplexity Search API (lead gen, quick)"])
        # the page shows the label as built: nothing else adds a prefix
        self.assertIn("text: x.short_name }", read(V7, "app.js"))
        self.assertEqual(read(PLUGIN, "scripts", "lab_map.py").count('" · "') + read(V7, "app.js").count('" · " + x.short_name'), 0)


class Card(unittest.TestCase):
    def test_V53_card_lists_every_channel_of_the_chosen_option(self):
        _lab.build()
        d = os.path.join(PROJECT, "dashboard", "data")
        fronts = {r["cl_run"]: r for r in json.loads(read(d, "front.json"))}
        n = next(x["n"] for x in lab_map.read_runs(PROJECT) if x["folder"].endswith("perplexity-search-api"))
        self.assertEqual(fronts[n]["channels"], ["TLDR AI", "EthicalAds"])
        self.assertEqual(fronts[n]["formats"], ["Newsletter sponsorships (TLDR AI)"])  # says its channel
        for x in lab_map.read_runs(PROJECT):  # every example: one card channel for each part of the option
            sim = json.loads(read(PROJECT, x["folder"], "08-simulation.json"))["data"]
            och = next(o["channel"] for o in sim["options"] if o.get("chosen"))
            parts = [p.strip() for p in och.split("+")]
            card = fronts[x["n"]]["channels"]
            for p in parts:
                self.assertTrue(any(c == p or re.search(r"\b%s\b" % re.escape(c.split()[0]), p, re.I) for c in card), (p, card))
            self.assertLessEqual(len(card), len(parts))


class Verifier(unittest.TestCase):
    def run_with(self, verdict_file, verdict_state, stale=None, version="1.1.0"):
        d = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, d, True)
        json.dump({"data": {"verdict": verdict_file}}, open(os.path.join(d, "07-verify.json"), "w"))
        st = {"plugin_version": version, "steps": {"07-verify": {"status": "done", "verdict": verdict_state, "stale": stale}}}
        return check_step.verify_problems(d, st)

    def test_V54_verifier_file_and_state_agree(self):
        self.assertEqual(self.run_with("ready", "ready"), [])
        self.assertTrue(self.run_with("rework", "ready"))
        self.assertTrue(self.run_with("ready", "ready", stale={"since": "x", "reason": "coordinator check"}))
        self.assertEqual(self.run_with("rework", "ready", version="1.1.0-dev.5"), [])  # older runs keep their shape
        st = json.loads(read(PPLX, "state.json"))
        self.assertEqual(st["steps"]["07-verify"]["verdict"], json.loads(read(PPLX, "07-verify.json"))["data"]["verdict"])
        self.assertIsNone(st["steps"]["07-verify"]["stale"])
        self.assertIn("**Except `07-verify` (V54):**", read(PLUGIN, "skills", "run", "SKILL.md"))


class Example(unittest.TestCase):
    def test_V57_quick_perplexity_run_is_the_example(self):
        st = json.loads(read(PPLX, "state.json"))
        self.assertEqual((st["effort"], st["example"]), ("quick", True))
        self.assertTrue(os.path.exists(os.path.join(PPLX, "06a-challenge.json")))
        self.assertEqual(json.loads(read(PPLX, "06a-challenge.json"))["data"]["verdict"], "contradicts")
        for dirpath, _, files in os.walk(EXAMPLES):
            for f in files:
                t = read(dirpath, f)
                self.assertNotRegex(t, r"/Users/|campaign-lab-work|perplexity-run", os.path.join(dirpath, f))


class Privacy(unittest.TestCase):
    def test_V58_identity_and_no_private_names(self):
        self.assertEqual(git("config", "user.name").strip(), "Marcelo Lamparter")
        self.assertRegex(git("config", "user.email").strip(), r"^\d+\+marclamparter@users\.noreply\.github\.com$")
        shipped = set(git("ls-files").split("\n")) | set(git("ls-files", "--others", "--exclude-standard").split("\n"))
        bad = []
        for f in sorted(p for p in shipped if p and os.path.isfile(os.path.join(REPO, p))):
            with open(os.path.join(REPO, f), "rb") as fh:
                m = PRIVATE.search(fh.read().decode("utf-8", "replace"))
            if m:
                bad.append("%s: %r" % (f, m.group(0)))
            with open(os.path.join(REPO, f), "rb") as fh:
                m = ARTIFACT_LINK.search(fh.read().decode("utf-8", "replace"))
            if m:
                bad.append("%s: artifact link %r" % (f, m.group(0)))
        # V65: the agent and skill files the Architecture previews are scanned themselves (their text reaches the page)
        sources = [os.path.relpath(p, REPO) for p in glob.glob(os.path.join(REPO, "plugins", "campaign-lab", "agents", "*.md")) +
                   glob.glob(os.path.join(REPO, "plugins", "campaign-lab", "skills", "*", "SKILL.md"))]
        self.assertGreater(len(sources), 20)
        self.assertEqual([f for f in sources if f not in shipped], [])
        refs = ["main"] + git("tag", "-l", "campaign-lab--*").split()
        log = git("log", *refs, "-p", "--format=%an %ae %cn %ce %B")
        bad += ["history: %r" % m.group(0) for m in PRIVATE.finditer(log)][:5]
        self.assertEqual(bad, [])
        self.assertTrue(PRIVATE.search("/Users/" + "someone/x") and PRIVATE.search("f" + "ev.iomarketing"))  # control
        self.assertFalse(PRIVATE.search('assertNotIn(b"/Users/", data)'))  # the bare word is no path
        for link in ("https://claude" + ".ai/artifact/AbC123", "claude" + ".ai/code/artifact/0f1e-2d", "claude" + ".ai/public/artifacts/x9"):
            self.assertTrue(ARTIFACT_LINK.search(link), link)  # control: every shape of artifact link
        self.assertFalse(ARTIFACT_LINK.search("claude" + ".ai/code"))


@unittest.skipUnless(os.path.exists(collide.CHROME), "needs Chrome")
class Page(unittest.TestCase):
    def test_V51_run_arrow_inside_its_box(self):
        self.assertIn(".v4-f.w-run select { cursor: pointer; box-sizing: border-box;", read(V7, "index.html"))
        fails = probe("<style>.v4-f.w-run select { box-sizing: content-box !important; }</style>")
        self.assertTrue(any("outside its box" in m and "clipped text" in m for m in fails), fails)

    def test_V52_touching_chart_labels_fail(self):
        fails = probe('<svg id="t52" width="200" height="20" style="position:absolute;left:30px;top:900px">'
                      '<text x="10" y="14" font-size="10.5">22 Mar</text><text id="t52b" y="14" font-size="10.5">28 Mar</text></svg>'
                      '<script>setTimeout(function(){var a=document.querySelector("#t52 text").getBBox();'
                      'document.getElementById("t52b").setAttribute("x", a.x + a.width + 0.5)}, 500)</script>', widths=[1000])
        self.assertTrue(any("'22 Mar' overlaps '28 Mar'" in m for m in fails), fails)
        self.assertIn("V52", read(V7, "v4.js"))

    def test_V55_architecture_text_inside_its_card(self):
        self.assertTrue(all(len(l) * 6.1 <= 268 for l in lab_map.wrap("Checks the plan against its own research, proposes bolder options " * 3, 268)))
        svg = lab_map.load(PLUGIN)["arch_svg"]
        self.assertIn(">bolder options</text>", svg)  # the challenger's summary on two lines
        fails = probe('<script>setTimeout(function(){var r=document.querySelector("#dlg-arch rect[data-agent]"),s=r.ownerSVGElement,'
                      't=document.createElementNS("http://www.w3.org/2000/svg","text");t.setAttribute("x",+r.getAttribute("x")+14);'
                      't.setAttribute("y",+r.getAttribute("y")+50);t.setAttribute("font-size","11.5");'
                      't.textContent="A description far too long for the card it sits on, running past its right edge";s.appendChild(t)},1500)</script>',
                      widths=[1440])
        self.assertTrue(any("out of its card" in m for m in fails), fails)

    def test_V56_no_focus_ring_after_a_mouse_close(self):
        import browser
        _lab.build()
        b = browser.Browser(collide.CHROME)
        self.addCleanup(b.close)
        ctx = b.send("Target.createBrowserContext")["browserContextId"]
        t = b.send("Target.createTarget", {"url": "about:blank", "newWindow": True, "browserContextId": ctx, "width": 1400, "height": 1000})
        s = b.send("Target.attachToTarget", {"targetId": t["targetId"], "flatten": True})["sessionId"]
        b.send("Page.navigate", {"url": "file://" + os.path.join(PROJECT, "dashboard", "preview.html")}, s)
        ev = lambda e: b.send("Runtime.evaluate", {"expression": e, "returnByValue": True}, s)["result"].get("value")
        for _ in range(60):
            if ev("!!document.querySelector('.cl-step') && !document.querySelector('.cl-main.page-loading')"):
                break
            time.sleep(.25)

        def click(js):  # a real mouse click on the element the expression returns
            r = ev("(function(){var e=%s;e.scrollIntoView({block:'center'});var b=e.getBoundingClientRect();return [b.left+b.width/2,b.top+b.height/2]})()" % js)
            for typ in ("mousePressed", "mouseReleased"):
                b.send("Input.dispatchMouseEvent", {"type": typ, "x": r[0], "y": r[1], "button": "left", "clickCount": 1}, s)
            time.sleep(.5)
        close = "[].slice.call(document.querySelectorAll('dialog[open]')).pop().querySelector('.cl-close')"
        ring = "(function(){var a=document.activeElement;return [a.tagName, getComputedStyle(a).outlineStyle]})()"
        for card in ("document.querySelector('.cl-step')", "document.querySelector('.cl-cp-row[data-cp=\"1\"]')", "document.getElementById('open-arch')"):
            click(card)
            click(close)
            self.assertEqual(ev(ring)[1], "none", card)
        click("document.getElementById('open-arch')")
        click("document.querySelector('#dlg-arch rect[data-agent]')")
        click(close)  # the agent pop-up returns to its Architecture card (an SVG rect)
        self.assertEqual(ev(ring), ["rect", "none"])
        b.send("Input.dispatchKeyEvent", {"type": "keyDown", "key": "Tab", "code": "Tab", "windowsVirtualKeyCode": 9}, s)
        b.send("Input.dispatchKeyEvent", {"type": "keyUp", "key": "Tab", "code": "Tab", "windowsVirtualKeyCode": 9}, s)
        time.sleep(.3)
        self.assertTrue(ev("document.activeElement.matches(':focus-visible') && getComputedStyle(document.activeElement).outlineStyle !== 'none'"))


if __name__ == "__main__":
    unittest.main()
