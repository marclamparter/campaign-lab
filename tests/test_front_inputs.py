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
TAG = "Simulate your campaign before you spend, to choose the best strategy and budget."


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
 tags:[].map.call(document.querySelectorAll('.v8-tags span'),function(e){return e.textContent}),regionText:q('.w-region input').value,
 days:q('.v8-time em').textContent,line:!!q('.v8-time .v8-line'),gEm:fs(q('.v8-time em')),
 fill:q('.v8-cap b').getBoundingClientRect().width,tick:q('.v8-cap s').offsetLeft,cap:q('.v8-cap em').textContent}})()"""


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


if __name__ == "__main__":
    unittest.main()
