"""V68: the front page's Inputs follow the page's own design system, like Simulation and Recommendation: the shared
tokens for label size, secondary text size and column gap, and an even column grid (equal widths, equal gaps).
Also V69's small graphics (region tags, a mini timeline, cost against the cap) and the front-page words V68 set: the tagline, the rail title, and Inputs before the steps on phones."""
import os
import re
import sys
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _lab  # noqa: E402
from _lab import PLUGIN, PROJECT  # noqa: E402

V7 = os.path.join(PLUGIN, "dashboard", "v7-publish")
sys.path.insert(0, V7)
import collide  # noqa: E402

PAGE = open(os.path.join(V7, "index.html"), encoding="utf-8").read()
TAG = "Simulate your campaign before you spend."


def rule(selector):
    """The declarations of the first CSS rule with exactly this selector."""
    found = re.findall(r"(?m)^\s*" + re.escape(selector) + r" \{([^}]*)\}", PAGE)
    assert found, selector
    return found[0]  # the base rule (later ones are breakpoints)


class Tokens(unittest.TestCase):
    def test_V68_inputs_use_the_shared_tokens(self):
        for t in ("--cl-fs-label:", "--cl-fs-2:", "--cl-col-gap:"):
            self.assertIn(t, PAGE)
        self.assertIn("var(--cl-col-gap)", rule(".cl-page .cl-front .v4-inputs"))
        self.assertIn("repeat(6, minmax(0, 1fr))", rule(".cl-page .cl-front .v4-inputs"))  # even columns
        self.assertIn("var(--cl-fs-label)", rule(".cl-page .cl-front .v4-f > span"))
        self.assertIn("var(--cl-fs-2)", rule(".cl-page .cl-front .v4-f :is(input, select)"))
        # the same tokens in the sections it must match
        self.assertIn("var(--cl-fs-label)", rule(".v6-cell .k"))
        self.assertIn("var(--cl-fs-label)", rule(".v7-parts dt"))
        self.assertIn("var(--cl-col-gap)", rule(".v6-row"))

    def test_V68_words(self):
        self.assertIn('<h2 class="cl-who-h">Simulation steps</h2>', PAGE)
        self.assertIn('<p class="v7-tag">%s</p>' % TAG, PAGE)
        self.assertNotIn("The run, step by step", PAGE)


PROBE = """(function(){var q=function(x){return document.querySelector(x)},fs=function(e){return getComputedStyle(e).fontSize};
var f=[].filter.call(document.querySelectorAll('.v4-inputs .v4-f'),function(e){return e.offsetParent!==null}).map(function(e){return e.getBoundingClientRect()});
var top=f.filter(function(r){return Math.abs(r.top-f[0].top)<2});
var gaps=top.slice(1).map(function(r,i){return Math.round(r.left-top[i].right)}),widths=top.map(function(r){return Math.round(r.width)});
return {label:fs(q('.v4-f > span')),value:fs(q('.v4-f input')),run:fs(q('#run-pick')),dt:fs(q('.v7-parts dt')),k:fs(q('.v6-cell .k')),
 gaps:gaps,widths:widths,cols:top.length,border:getComputedStyle(q('.v4-f')).borderTopWidth,
 inputsY:q('.v4-inputs').getBoundingClientRect().top,railY:q('.cl-who-h').getBoundingClientRect().top,
 sw:document.documentElement.scrollWidth,iw:innerWidth,
 tags:[].map.call(document.querySelectorAll('.w-region .v8-tags span'),function(e){return e.textContent}),regionText:q('.w-region input').value,
 days:q('.v8-time em').textContent,line:!!q('.v8-time .v8-line'),gEm:fs(q('.v8-time em')),
 fill:q('.v8-cap b').getBoundingClientRect().width,tick:q('.v8-cap s').offsetLeft,cap:q('.v8-cap .v8-tags span').textContent}})()"""


@unittest.skipUnless(os.path.exists(collide.CHROME), "needs Chrome")
class Page(unittest.TestCase):
    def test_V68_inputs_on_an_even_grid(self):
        import browser
        _lab.build()
        b = browser.Browser(collide.CHROME)
        self.addCleanup(b.close)
        for w, cols in ((1440, 6), (390, 2)):
            t = b.send("Target.createTarget", {"url": "about:blank", "newWindow": True, "width": w, "height": 900})["targetId"]
            s = b.send("Target.attachToTarget", {"targetId": t, "flatten": True})["sessionId"]
            b.send("Emulation.setDeviceMetricsOverride", {"width": w, "height": 900, "deviceScaleFactor": 1, "mobile": w < 600}, s)
            b.send("Page.navigate", {"url": "file://%s/dashboard/preview.html" % PROJECT}, s)
            ev = lambda e: b.send("Runtime.evaluate", {"expression": e, "returnByValue": True}, s)["result"].get("value")
            for _ in range(80):
                if ev("!!document.querySelector('.v7-parts dt') && !document.querySelector('.cl-main.page-loading')"):
                    break
                time.sleep(.25)
            got = ev(PROBE)
            with self.subTest(width=w):
                self.assertEqual(got["cols"], cols, got)
                self.assertTrue(max(got["gaps"]) - min(got["gaps"]) <= 1, got)  # equal gaps
                self.assertTrue(max(got["widths"]) - min(got["widths"]) <= 1, got)  # equal columns
                self.assertEqual(got["label"], got["dt"])  # the same label size as Recommendation and Simulation
                self.assertEqual(got["label"], got["k"])
                self.assertEqual((got["value"], got["run"]), ("13px", "13px"))  # the secondary text size
                self.assertEqual(got["border"], "0px")  # a summary, not form fields
                self.assertLessEqual(got["sw"], got["iw"])
                # V69: the small graphics: region as tags, a mini timeline, the expected cost against the cap
                self.assertEqual(got["tags"], ["US", "UK"])
                self.assertTrue(got["regionText"].startswith("US first, then UK"), got)  # the full text stays
                self.assertEqual(got["days"], "70 days")
                self.assertTrue(got["line"])
                self.assertEqual(got["gEm"], got["label"])  # the graphics' words on the label token
                self.assertEqual(got["cap"], "P50 €341")
                self.assertLess(got["fill"], got["tick"])  # €341 sits under the €450 cap
                if w < 600:
                    self.assertLess(got["inputsY"], got["railY"])  # on phones, Inputs come first
            b.send("Target.closeTarget", {"targetId": t})


# V75: each visible Inputs field: its value, whether it is cut off, "+N more", and its drop-down (full text, shown or not)
FIELDS = r"""[...document.querySelectorAll('.cl-front .v4-inputs .v4-f')].filter(b=>b.offsetParent!==null).map((b,i)=>{
 var el=b.querySelector('input, select, .v4-val'), p=b.querySelector('.v9-full'), r=b.getBoundingClientRect();
 var full=!el?'':el.tagName==='SELECT'?el.selectedOptions[0].textContent:el.tagName==='INPUT'?el.value:el.textContent;
 return {i:i, field:b.querySelector('span').textContent.trim(), full:full, x:r.left+r.width/2, y:r.top+Math.min(r.height/2,12),
  cut:!!el&&(el.scrollWidth>el.clientWidth+1||el.scrollHeight>el.clientHeight+1), more:!!b.querySelector('.v10-more'),
  tags:[...b.querySelectorAll('.v4-val > span:not(.v9-full)')].map(e=>e.textContent), pop:p?p.textContent:null,
  tagfield:!!b.querySelector('.v4-val.v8-tags'), btn:(b.querySelector('.v10-more')||{}).textContent||'',
  items:p?[...p.children].map(e=>e.textContent):[],
  mx:(b.querySelector('.v10-more')||b).getBoundingClientRect().left+4, my:(b.querySelector('.v10-more')||b).getBoundingClientRect().top+4}})"""
SHOWN = "(function(){var b=[...document.querySelectorAll('.cl-front .v4-inputs .v4-f')].filter(b=>b.offsetParent!==null)[%d],p=b.querySelector('.v9-full');return !!p&&getComputedStyle(p).display!=='none'})()"


@unittest.skipUnless(os.path.exists(collide.CHROME), "needs Chrome")
class FullValues(unittest.TestCase):
    def test_V75_V76_V77_every_input_shows_its_whole_value(self):
        """Desktop and phone, every example run: Key metric lists every metric, wrapping (never "+N more"); a field whose
        value is cut off, or that holds a "+N more" tag (V195), opens its full text on hover and on tap."""
        import browser
        _lab.build()
        url = "file://%s/dashboard/preview.html" % PROJECT
        ready = "!!document.querySelector('.v7-parts dt') && !document.querySelector('.cl-main.page-loading')"
        settled = "document.fonts.ready.then(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>r(true)))))"
        b = browser.Browser(collide.CHROME)
        self.addCleanup(b.close)
        t = b.tab(url, 1440, 900, ready)
        runs = t.ev("[...document.querySelectorAll('#run-pick option')].map(o=>o.value)")
        t.close()
        self.assertGreaterEqual(len(runs), 3)
        for w in (1440, 390):
            for run in runs:
                t = b.tab(url + "?run=" + run, w, 900, ready)
                try:
                    t.ev(settled)
                    fields = t.ev(FIELDS)
                    self.assertTrue(any(f["field"] == "Key metric" for f in fields))
                    tags = t.ev("[...document.querySelectorAll('.cl-front .w-metric .v8-tags span')].map(e=>e.textContent)")
                    with self.subTest(width=w, run=run, check="key metrics"):  # V76: tags, each once, main metric first
                        self.assertTrue(tags, tags)
                        self.assertEqual(len({x.lower() for x in tags}), len(tags), tags)
                        self.assertFalse([x for x in tags if " and " in x], tags)  # a combined label is split
                    if w == 1440:  # V195: tags never make Inputs taller than in 1.2.9 (152 px at 1440): the page never moves down
                        self.assertLessEqual(t.ev("Math.round(document.querySelector('.v4-inputs').getBoundingClientRect().height)"), 152, run)  # 1.2.9's height
                        rows = t.ev("new Set([...document.querySelectorAll('.cl-front .v4-inputs .v4-f')].filter(b=>b.offsetParent).map(b=>Math.round(b.getBoundingClientRect().top))).size")
                        self.assertEqual(rows, 2, run)  # V76: Inputs fit in two rows
                        slot = t.ev("(function(){var q=function(s){return document.querySelector('.cl-front .v4-inputs '+s).getBoundingClientRect()},a=q('.w-aud'),b=q('.w-budget');return [Math.round(a.top-b.top),Math.round(a.left-b.right)]})()")
                        self.assertTrue(slot[0] == 0 and 0 <= slot[1] < 60, (run, "Audience is not the slot right of Budget", slot))  # V76
                    for f in fields:
                        with self.subTest(width=w, run=run, field=f["field"]):
                            if f["tagfield"] and (f["tags"] or f["btn"]):  # V195: at least one visible tag, never only "+N more"
                                self.assertTrue(f["tags"] or not re.match(r"^\+\d+ more$", f["btn"]), f)
                            if f["field"] == "Key metric":
                                self.assertFalse(f["more"], f)  # V76: every key metric shows, wrapping
                                self.assertFalse(f["cut"], f)  # all of it in the field
                                self.assertNotIn("+", f["full"])
                            if f["field"].startswith("Budget"):  # V77: the whole budget, wrapping, never cut
                                self.assertFalse(f["cut"], f)
                                self.assertFalse(f["full"].endswith(("…", "...")), f)
                                self.assertEqual(t.ev("getComputedStyle(document.querySelector('.cl-front .w-budget .v4-val')).fontSize"), "13px")  # not shrunk
                            if not (f["cut"] or f["more"]):
                                continue
                            if f["more"]:  # V195: the pill opens the 1.2.9 drop-down with only the hidden text, never a visible tag again
                                self.assertTrue(f["pop"], f)
                                for tag in f["tags"]:
                                    self.assertFalse(tag.endswith(("…", "...")), f)
                                    self.assertNotIn(tag, f["items"], f)
                                self.assertFalse([i for i in f["items"] if re.match(r"^[^:]{1,40}:\s", i) and f["btn"] and i.startswith(f["btn"])], f)
                            else:
                                self.assertEqual(f["pop"], f["full"], f)  # the drop-down holds the whole value
                            self.assertFalse(t.ev(SHOWN % f["i"]))
                            mouse = lambda kind, **k: b.send("Input.dispatchMouseEvent", dict(type=kind, x=f["x"], y=f["y"], **k), t.s)
                            mouse("mouseMoved")  # hover
                            t.wait(SHOWN % f["i"], 5)
                            b.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 1, "y": 1}, t.s)
                            t.ev("document.querySelectorAll('.v9-open').forEach(e=>e.classList.remove('v9-open'))")
                            t.wait("!(%s)" % (SHOWN % f["i"]), 5)
                            tap = (lambda kind, **k: b.send("Input.dispatchMouseEvent", dict(type=kind, x=f["mx"], y=f["my"], **k), t.s)) if f["more"] else mouse
                            for kind in ("mousePressed", "mouseReleased"):  # tap: a real press, so a label also clicks its input
                                tap(kind, button="left", clickCount=1)
                            b.send("Input.dispatchMouseEvent", {"type": "mouseMoved", "x": 1, "y": 1}, t.s)  # no hover left: the tap alone holds it open
                            t.wait(SHOWN % f["i"], 5)
                            box = t.ev("(function(){var p=[...document.querySelectorAll('.cl-front .v4-inputs .v4-f')].filter(b=>b.offsetParent!==null)[%d].querySelector('.v9-full').getBoundingClientRect();return [p.left,p.right,innerWidth]})()" % f["i"])
                            self.assertTrue(box[0] >= 0 and box[1] <= box[2], ("drop-down outside the page", box))  # V76
                            t.ev("document.body.click()")
                finally:
                    t.close()


if __name__ == "__main__":
    unittest.main()
