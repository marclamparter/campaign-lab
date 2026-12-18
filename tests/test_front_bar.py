"""V196 on the front page, every example: the install bar floats at the bottom of the window, no gap above the
Recommendation, each pill holds only its own content, copy cards carry no internal piece name."""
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

    def test_V196_install_bar_floats_and_no_gap_above_the_recommendation(self):
        """The bar sits at the bottom of the window wherever the page is scrolled; its panel opens in view, over the
        page. The chart section never stretches in a tall window (Supabase showed it)."""
        bar = "(function(){var r=document.querySelector('#co .co-card').getBoundingClientRect();return [r.top>=0&&r.bottom<=innerHeight, innerHeight-r.bottom, document.documentElement.scrollHeight]})()"
        for w, h in ((1440, 900), (1440, 1300), (1920, 1400), (390, 844)):
            for run in self.runs:
                t = self.load(run, w, h)
                gap = t.ev("document.querySelector('#verdict').getBoundingClientRect().top-document.querySelector('#timeline .v3-tl').getBoundingClientRect().bottom")
                got = []
                for y in ("0", "document.documentElement.scrollHeight/2", "document.documentElement.scrollHeight"):
                    t.ev("scrollTo(0, %s)" % y)
                    time.sleep(.1)
                    got.append(t.ev(bar))
                t.ev("scrollTo(0,0);document.getElementById('co-install').click()")
                time.sleep(.3)
                opened = t.ev(bar)
                end = t.ev("(function(){scrollTo(0,1e6);var c=document.querySelector('.v6-more').getBoundingClientRect(),o=document.getElementById('co').getBoundingClientRect();return o.top-c.bottom})()")
                t.close()
                with self.subTest(run=run, size=(w, h)):
                    self.assertLessEqual(gap, 16, "a gap between the chart and the Recommendation")
                    for seen, below, _ in got:
                        self.assertTrue(seen and below <= 24, got)
                    self.assertTrue(opened[0], "the open panel reaches past the window")
                    self.assertEqual(opened[2], got[0][2], "opening the panel changed the page height")
                    self.assertGreaterEqual(end, 0, "at the page end the bar covers the Recommendation")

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
