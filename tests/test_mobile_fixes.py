"""V59-V62: the 1.1.1 mobile fixes (rules.md, "Mobile fixes (1.1.1)"). The page checks run in a real phone viewport
(Chrome's mobile emulation: device width, touch, scale 2) at 360-430 px; skipped without Chrome."""
import json
import os
import re
import sys
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _lab  # noqa: E402
from _lab import PLUGIN, PROJECT  # noqa: E402
import lab_map  # noqa: E402

V7 = os.path.join(PLUGIN, "dashboard", "v7-publish")
sys.path.insert(0, V7)
import collide  # noqa: E402

WIDTHS = (360, 375, 390, 414, 430)
HEIGHT = 740
ALWAYS = ["Channel", "Format", "Offer", "Copy", "Duration", "Total budget", "Expected", "Confidence"]

# the card's fields: each one's box, and the box of its label and value (its content)
CARD = """(function(){var c=document.querySelector('.v7-parts'),w=c.getBoundingClientRect().width;
return {w:w, fields:[].map.call(c.children,function(k){var r=k.getBoundingClientRect(),a=k.querySelector('dt').getBoundingClientRect(),
b=k.querySelector('dd').getBoundingClientRect();return {k:k.getAttribute('data-k'),l:r.left,t:r.top,w:r.width,h:r.height,content:b.bottom-a.top}})}})()"""
# every pop-up, opened the way a person opens it; for each: its box, its title's box and the viewport
POPUPS = """(async function(){var sl=function(ms){return new Promise(function(r){setTimeout(r,ms)})},out=[];
var close=function(){document.querySelectorAll('dialog[open]').forEach(function(d){d.close()})};
var click=function(q){var e=document.querySelector(q);if(!e)return false;e.dispatchEvent(new MouseEvent('click',{bubbles:true}));return true};
var m=function(name){var d=[].slice.call(document.querySelectorAll('dialog[open]')).pop();if(!d){out.push({name:name,missing:true});return}
var t=[].slice.call(d.querySelectorAll('.d-title,.cl-pop-t,h2')).filter(function(h){return h.getBoundingClientRect().height>4})[0],
r=d.getBoundingClientRect(),tr=t?t.getBoundingClientRect():null;
out.push({name:name,l:r.left,t:r.top,w:r.width,h:r.height,b:r.bottom,sh:d.scrollHeight,ch:d.clientHeight,title:tr&&[tr.top,tr.bottom],
title_text:t&&t.textContent.trim().slice(0,40),vh:innerHeight,text:d.innerText})};
var go=[['step',['.cl-step']],['architecture',['#open-arch']],['agent',['#open-arch','#dlg-arch [data-agent]']],
['skill',['#open-arch','#dlg-arch [data-skill]']],['checkpoint',['#open-arch','#dlg-arch [data-cp]']],['offer',['.v7-more[data-card="Offer"]']]];  // V196: Confirm is a small box now; the big card is a pop-up
for(var i=0;i<go.length;i++){close();await sl(100);var ok=true;for(var j=0;j<go[i][1].length;j++){ok=click(go[i][1][j])&&ok;await sl(350)}if(ok)m(go[i][0])}
close();return out})()"""

# V66: the Architecture and every pop-up in it: a pop-up wider than its box, an element past its right edge, or an element
# that scrolls sideways (scrollWidth over its width with overflow auto or scroll). An SVG counts by its own box: what its
# viewBox crops (the phone columns show parts of one picture) is not on screen
ARCH_OVERFLOW = """(async function(){var sl=function(ms){return new Promise(function(r){setTimeout(r,ms)})},problems=[],opened=[];
var close=function(){document.querySelectorAll('dialog[open]').forEach(function(d){d.close()})};
var check=function(name){var d=[].slice.call(document.querySelectorAll('dialog[open]')).pop();if(!d)return;opened.push(name);
if(d.scrollWidth>d.clientWidth+1)problems.push(name+': the pop-up scrolls sideways ('+d.scrollWidth+' > '+d.clientWidth+')');
var box=d.getBoundingClientRect();[].forEach.call(d.querySelectorAll('*'),function(e){var r=e.getBoundingClientRect();if(!r.width||e.ownerSVGElement)return;
var cs=getComputedStyle(e),tag=e.tagName.toLowerCase()+(e.className&&e.className.baseVal==null?'.'+String(e.className).split(' ')[0]:'');
if(r.right>box.right+1||r.left<box.left-1)problems.push(name+': '+tag+' reaches past the pop-up');
else if(/auto|scroll/.test(cs.overflowX)&&e.scrollWidth>e.clientWidth+1)problems.push(name+': '+tag+' scrolls sideways')})};
close();document.getElementById('open-arch').click();await sl(300);check('architecture');
var hits=[].slice.call(document.querySelectorAll('#dlg-arch [data-agent], #dlg-arch .arch-chip[data-skill], #dlg-arch [data-cp]')),seen={};
for(var i=0;i<hits.length;i++){var h=hits[i],k=h.getAttribute('data-agent')||h.getAttribute('data-skill')||'checkpoint '+h.getAttribute('data-cp');
if(seen[k])continue;seen[k]=1;h.dispatchEvent(new MouseEvent('click',{bubbles:true}));await sl(150);check(k);
var t=[].slice.call(document.querySelectorAll('dialog[open]')).pop();if(t&&t.id!=='dlg-arch')t.close()}
close();return {opened:opened,problems:problems.slice(0,40)}})()"""


@unittest.skipUnless(os.path.exists(collide.CHROME), "needs Chrome")
class Phone(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import browser
        _lab.build()
        cls.preview = os.path.join(PROJECT, "dashboard", "preview.html")
        cls.runs = collide.runs(open(cls.preview, encoding="utf-8").read())
        cls.b = browser.Browser(collide.CHROME)

    @classmethod
    def tearDownClass(cls):
        cls.b.close()

    def page(self, run, extra=""):
        """A phone tab on the run's page; returns ev(js) and width(w)."""
        b = self.b
        ctx = b.send("Target.createBrowserContext")["browserContextId"]
        t = b.send("Target.createTarget", {"url": "about:blank", "newWindow": True, "browserContextId": ctx,
                                           "width": WIDTHS[0], "height": HEIGHT})["targetId"]
        s = b.send("Target.attachToTarget", {"targetId": t, "flatten": True})["sessionId"]
        self.addCleanup(lambda: (b.send("Target.closeTarget", {"targetId": t}), b.send("Target.disposeBrowserContext", {"browserContextId": ctx})))

        def width(w):
            b.send("Emulation.setDeviceMetricsOverride", {"width": w, "height": HEIGHT, "deviceScaleFactor": 2, "mobile": True}, s)
            time.sleep(.4)
        width(WIDTHS[0])
        b.send("Emulation.setTouchEmulationEnabled", {"enabled": True}, s)
        url = "file://%s?run=%s" % (self.preview, run)
        if extra:
            path = os.path.join(PROJECT, "dashboard", "phone-control.html")
            open(path, "w", encoding="utf-8").write(open(self.preview, encoding="utf-8").read().replace("</body>", extra + "</body>", 1))
            self.addCleanup(os.remove, path)
            url = "file://%s?run=%s" % (path, run)
        b.send("Page.navigate", {"url": url}, s)
        ev = lambda e: b.send("Runtime.evaluate", {"expression": e, "returnByValue": True, "awaitPromise": True}, s)["result"].get("value")
        for _ in range(80):
            if ev("!!document.querySelector('.v7-parts dt') && !document.querySelector('.cl-main.page-loading')"):
                break
            time.sleep(.25)
        return ev, width

    def card_problems(self, card, want):
        out, keys = [], [f["k"] for f in card["fields"]]
        for k in want:
            if k not in keys:
                out.append("no %s field" % k)
        for f in card["fields"]:
            if f["w"] < card["w"] * 0.45:
                out.append("%s is %d px wide in a %d px card" % (f["k"], f["w"], card["w"]))
            if f["h"] > f["content"] + 3:  # sized to its content: no stretched cell
                out.append("%s is %d px high for %d px of content" % (f["k"], f["h"], f["content"]))
        rows = sorted(card["fields"], key=lambda f: (round(f["t"]), f["l"]))
        for a, b in zip(rows, rows[1:]):  # no empty gap between one row and the next
            if b["t"] - (a["t"] + a["h"]) > 20 and round(b["t"]) != round(a["t"]):
                out.append("%d px gap between %s and %s" % (b["t"] - a["t"] - a["h"], a["k"], b["k"]))
        return out

    def test_V59_every_card_field_shows_on_a_phone(self):
        for run in self.runs:
            ev, width = self.page(run)
            front = next(r for r in json.load(open(os.path.join(PROJECT, "dashboard", "data", "front.json"))) if r["cl_run"] == run)
            want = ALWAYS + (["SEO", "Organic"] if front.get("mode") in ("mixed", "organic") else []) + \
                (["Scale budget"] if front.get("scale_high") else [])
            for w in WIDTHS:
                width(w)
                with self.subTest(run=run, width=w):
                    self.assertEqual(self.card_problems(ev(CARD), want), [])

    def test_V59_the_check_sees_a_broken_card(self):
        ev, width = self.page(self.runs[-1], "<style>#v7-parts > div:last-child { grid-column: span 2 !important; }</style>")
        width(390)
        problems = self.card_problems(ev(CARD), ALWAYS)
        self.assertTrue(any("px wide" in p for p in problems), problems)  # the old empty 0 px column

    def test_V60_every_popup_in_the_step_container_top_visible(self):
        for run in self.runs:
            ev, width = self.page(run)
            for w in (WIDTHS[0], WIDTHS[-1]):
                width(w)
                pops = ev(POPUPS)
                with self.subTest(run=run, width=w):
                    self.assertEqual([p["name"] for p in pops if p.get("missing")], [])
                    step = pops[0]
                    for p in pops:
                        self.assertEqual((round(p["l"]), round(p["t"]), round(p["w"])), (round(step["l"]), round(step["t"]), round(step["w"])), p["name"])
                        self.assertGreaterEqual(p["t"], 0, p["name"])
                        self.assertLessEqual(p["b"], p["vh"] + 0.5, p["name"])  # scrolls inside, never past the screen
                        self.assertTrue(p["title"] and p["title"][0] >= p["t"] and p["title"][1] <= p["vh"], (p["name"], p["title"]))
                        self.assertLessEqual(p["h"], p["sh"] + 1, p["name"])  # no stretched empty area below a short pop-up
                        # V62 (agent roles, never "growth") is checked on the roles below; the agent and skill pop-ups
                        # preview their files exactly as written (V65)
        css = open(os.path.join(V7, "index.html"), encoding="utf-8").read()
        self.assertIn("max-height: calc(100dvh - var(--dlg-top) - var(--dlg-bottom))", css)
        self.assertIn("env(safe-area-inset-top", css)

    def test_V66_no_sideways_overflow_in_any_architecture_popup(self):
        """V66: at 360-430 px the Architecture and every pop-up in it (each agent, skill, checkpoint and Setup) fit their
        width: the pop-up never scrolls sideways and no element inside reaches past it or scrolls sideways itself."""
        ev, width = self.page(self.runs[0])
        for w in WIDTHS:
            width(w)
            out = ev(ARCH_OVERFLOW)
            with self.subTest(width=w):
                self.assertGreater(len(out["opened"]), 20)
                self.assertEqual(out["problems"], [])

    def test_V66_the_check_sees_overflow(self):
        ev, width = self.page(self.runs[0], "<style>.v7-fm table { width: 900px !important; table-layout: auto !important; }</style>")
        width(390)
        self.assertTrue(any("scrolls sideways" in p for p in ev(ARCH_OVERFLOW)["problems"]))


class Texts(unittest.TestCase):
    def test_V61_market_found_follows_the_metric(self):
        _lab.build()
        rail = json.load(open(os.path.join(PROJECT, "dashboard", "data", "rail.json")))
        found = {r["cl_run"]: r.get("found") for r in rail if r.get("lab") == "04-market"}
        n = next(x["n"] for x in lab_map.read_runs(PROJECT) if x["folder"].endswith("perplexity-search-api"))
        self.assertEqual(found[n], "Cost per sign-up from $18–29 (In-IDE ads)")
        for run, f in found.items():
            self.assertLessEqual(str(f).count("("), 1, (run, f))  # no double brackets

    def test_V62_agent_roles_name_campaign_types(self):
        for a in lab_map.load(PLUGIN)["agents"]:
            self.assertNotRegex(a.get("role") or "", r"(?i)\bgrowth\b", a["name"])
        self.assertIn("Lead gen, Awareness, Traffic or Conversion", open(os.path.join(PLUGIN, "agents", "strategist.md"), encoding="utf-8").read())


if __name__ == "__main__":
    unittest.main()
