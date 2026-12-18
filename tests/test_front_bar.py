"""V196 on the front page, every example: the install bar sits right under the Recommendation, frosted, no gap above the
Recommendation, the two header buttons match, each pill holds only its own content, copy cards carry no internal piece name."""
import re
import time
import unittest

import test_popups as P

tearDownModule = P.tearDownModule


@unittest.skipUnless(P.os.path.exists(P.collide.CHROME), "needs Chrome")
class FrontBar(unittest.TestCase):
    setUpClass = classmethod(P.Popups.setUpClass.__func__)
    tearDownClass = classmethod(P.Popups.tearDownClass.__func__)
    load = P.Popups.load

    def test_V196_install_bar_sits_under_the_recommendation(self):
        """The bar is part of the page, right under the Recommendation, and scrolls with it. Its panel opens upward over
        the page on wide screens and in place on narrow ones. The chart section never stretches in a tall window."""
        at = """(function(){var r=s=>document.querySelector(s).getBoundingClientRect(),c=r('#co .co-card'),v=r('#verdict');
          return {under:c.top-v.bottom,bottom:c.bottom+scrollY,top:c.top,seen:c.top>=0&&c.bottom<=innerHeight,page:document.documentElement.scrollHeight}})()"""
        for w, h in ((1440, 900), (1440, 1300), (1920, 1400), (390, 844)):
            for run in self.runs:
                t = self.load(run, w, h)
                gap = t.ev("document.querySelector('#verdict').getBoundingClientRect().top-document.querySelector('#timeline .v3-tl').getBoundingClientRect().bottom")
                top = t.ev(at)
                t.ev("scrollTo(0, 1e6)")
                time.sleep(.1)
                end = t.ev(at)
                t.ev("document.getElementById('co-install').click()")
                time.sleep(.3)
                opened = t.ev(at)
                wide = t.ev("document.documentElement.scrollWidth")
                t.close()
                with self.subTest(run=run, size=(w, h)):
                    self.assertLessEqual(gap, 16, "a gap between the chart and the Recommendation")
                    self.assertTrue(0 < top["under"] <= 30, top)
                    self.assertAlmostEqual(top["bottom"], end["bottom"], delta=1, msg="the bar moves with the window")
                    self.assertTrue(end["seen"], end)
                    self.assertLessEqual(wide, w)
                    if w > 1180:
                        self.assertEqual(opened["page"], end["page"], "opening the panel changed the page height")
                        self.assertAlmostEqual(opened["bottom"], end["bottom"], delta=1)
                        self.assertTrue(opened["seen"], "the open panel reaches past the window")
                    else:
                        self.assertGreater(opened["under"], 0, "the open panel covers the Recommendation")

    def test_V196_frosted_console_and_matching_header_buttons(self):
        look = "(function(s){var c=getComputedStyle(document.querySelector(s));return [c.backgroundColor,c.borderTopColor,c.borderTopWidth,c.borderRadius,c.color,c.fontWeight,c.fontSize,c.boxShadow]})"
        glass = "(function(){var c=getComputedStyle(document.querySelector('#co .co-card'));return [c.backdropFilter, +(/\\/ ([\\d.]+)\\)/.exec(c.backgroundColor)||[0,1])[1]]})()"
        for w in (1440, 390):
            t = self.load(self.runs[0], w, 900)
            self.addCleanup(t.close)
            with self.subTest(width=w):
                self.assertEqual(t.ev(look + "('#open-arch')"), t.ev(look + "('#open-howto')"))
                blur, bar = t.ev(glass)
                self.assertIn("blur(", blur)
                t.ev("document.getElementById('co-install').click()")
                time.sleep(.4)
                panel = t.ev(glass)[1]
                self.assertLess(bar, panel)
                self.assertTrue(.88 <= panel < 1, "the open panel is only barely see-through")

    def test_V196_a_resize_closes_an_open_box(self):
        t = self.load(self.runs[0], 1440, 900)
        self.addCleanup(t.close)
        count = "document.querySelectorAll('.v11-pw.open').length"
        t.ev("document.getElementById('open-confirm').click()")
        self.assertEqual(t.ev(count), 1)
        self.b.send("Emulation.setDeviceMetricsOverride", {"width": 440, "height": 900, "deviceScaleFactor": 1, "mobile": False}, t.s)
        time.sleep(.5)
        self.assertEqual(t.ev(count), 0)
        self.assertLessEqual(t.ev("document.documentElement.scrollWidth"), 441)

    def test_V196_each_pill_holds_only_its_own_content(self):
        read = "(function(){var o={};document.querySelectorAll('.v6-more .v11-pw').forEach(function(w){o[w.querySelector('.v6-pill').textContent]=[...w.querySelectorAll('.v11-box > div')].map(e=>e.textContent)});o.objective=[...document.querySelectorAll('[data-draw=v10-objective] > span')].map(e=>e.textContent);return o})()"
        for run in self.runs:
            t = self.load(run, 1440, 900)
            d = t.ev(read)
            t.close()
            with self.subTest(run=run):
                self.assertTrue(d["Only if"] and d["Confirm"])
                self.assertFalse([x for x in d["Only if"] if re.match(r"(?i)main forecast|blended|tighter|upside|gaps?\b", x)], "forecast notes under Only if")
                self.assertFalse(set(d["Only if"]) & set(d["Notes"]))
                self.assertFalse([x for x in d["Confirm"] if re.search(r"(?i)\bbash\b|\bcl-|time (?:budget|cap)|ad library|not fetched|ideas bank|\d\d[a-z]?-F\d|connect (?:an?|the|google) ", x)], "the run's own tool gaps under Confirm")
                self.assertFalse([x for x in d["objective"] if re.search(r"(?i)research decides", x)])

    def test_V196_no_internal_piece_name_on_copy_cards(self):
        for run in self.runs:
            t = self.load(run, 1440, 900)
            t.ev("[...document.querySelectorAll('.cl-step')].find(e=>/Copywriter/.test(e.textContent)).click()")
            time.sleep(.4)
            tags = t.ev("[...document.querySelectorAll('.d-ad .tag')].map(e=>e.textContent.split(' \u00b7 ')[0])")
            cards = t.ev("document.querySelectorAll('.d-ad').length")
            t.close()
            with self.subTest(run=run):
                self.assertGreater(cards, 0)
                self.assertFalse([x for x in tags if re.match(r"[a-z0-9]+(?:[-_][a-zA-Z0-9]+)*$", x)], tags)


if __name__ == "__main__":
    unittest.main()
