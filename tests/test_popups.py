"""V196: one pop-up system on the front page, checked on every example the page holds, opened by a real click.

Big card: every Recommendation "more" (Channel, Offer, a value cut at its line limit; Copy, SEO and Organic open the
step card with only that copy). Small box: Only if, Fallback, Break-even, Confirm, Notes, and the Inputs "+N more".
Every pop-up sits on top of everything (the console bar too), inside the window (above its trigger when there is no
room below), and opening it never moves the page. Values stop at 3 lines; tags never wrap to two lines; the options rows
line up with "What would change the answer"; pop-up text is for people (no file names, proof IDs, "[NEED")."""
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

tearDownModule = _lab.clean
READY = "!!document.querySelector('.v7-parts dt') && !document.querySelector('.cl-main.page-loading')"
POS = "[document.querySelector('.cl-rail').getBoundingClientRect().top, document.querySelector('#verdict').getBoundingClientRect().top, scrollY]"
OPEN = """(function(){var d=document.querySelector('dialog[open]');if(d){var r=d.getBoundingClientRect();return {dialog:d.id,text:d.innerText,inWindow:r.top>=0&&r.bottom<=innerHeight+1}}
  var p=document.querySelector('.v11-pw.open > .v11-box, .v4-f.v9-open > .v9-full');if(!p)return null;var r=p.getBoundingClientRect();
  var pts=[[r.left+4,r.top+4],[r.right-4,r.top+4],[r.left+4,r.bottom-4],[r.right-4,r.bottom-4],[r.left+r.width/2,r.top+r.height/2]];
  return {onTop:pts.every(function(q){var e=document.elementFromPoint(q[0],q[1]);return !!e&&p.contains(e)}),
          inWindow:r.top>=0&&r.bottom<=innerHeight&&r.left>=0&&r.right<=innerWidth,text:p.innerText}})()"""
LAYOUT = """(function(){var o=[...document.querySelectorAll('[data-draw=v3-options] .cl-kv')].map(e=>Math.round(e.getBoundingClientRect().top)),
  s=[...document.querySelectorAll('[data-draw=v3-sens] .cl-kv')].map(e=>Math.round(e.getBoundingClientRect().top));
  var lines=[...document.querySelectorAll('.v7-parts dd > span')].map(function(e){var lh=parseFloat(getComputedStyle(e).lineHeight)||19;
    return [e.closest('[data-k]').dataset.k,Math.round(e.getBoundingClientRect().height/lh)]});
  var fat=[...document.querySelectorAll('.v4-inputs .v8-tags > span')].filter(e=>e.offsetParent&&e.getBoundingClientRect().height>24).map(e=>e.textContent);
  return {o:o,s:s,lines:lines,fat:fat,notesColumn:!!document.querySelector('.v7-parts [data-k=Notes]')}})()"""
INTERNAL = re.compile(r"\[NEED|\(P(?!10\b|50\b|90\b)\d{1,3}\)|\b\d\d[a-z]?-[a-z]+(?:-[a-z]+)*(?:\.json|\.md)\b|\b0 sources\b|§\s*\d"
                      r"|\bnone over none\b|\bnone%|(?:Un)?[Gg]ated because (?:Un)?gated|Evidence:")
PILLS = ("Only if", "Fallback", "Break-even", "Confirm", "Notes")


@unittest.skipUnless(os.path.exists(collide.CHROME), "needs Chrome")
class Popups(unittest.TestCase):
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

    def load(self, run, w, h):
        t = self.b.tab("file://%s?run=%s" % (self.preview, run), w, h, READY)
        time.sleep(1.2)
        return t

    def click(self, t, js):
        t.ev("(%s).scrollIntoView({block:'nearest'})" % js)
        time.sleep(.2)
        x, y = t.ev("(function(){var r=(%s).getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()" % js)
        before = t.ev(POS)
        for kind in ("mousePressed", "mouseReleased"):
            self.b.send("Input.dispatchMouseEvent", {"type": kind, "x": x, "y": y, "button": "left", "clickCount": 1}, t.s)
        time.sleep(.4)
        return before == t.ev(POS), t.ev(OPEN)

    def test_V196_layout(self):
        """Rows line up, values stop at 3 lines, no two-line tag, no Notes column, at 1440 x 900."""
        for run in self.runs:
            t = self.load(run, 1440, 900)
            d = t.ev(LAYOUT)
            t.close()
            with self.subTest(run=run):
                for a, b in zip(d["o"], d["s"]):
                    self.assertLessEqual(abs(a - b), 1, "options rows not level with the sensitivity rows: %s vs %s" % (d["o"], d["s"]))
                self.assertFalse([k for k, n in d["lines"] if n > 3], d["lines"])
                self.assertEqual(d["fat"], [], "a tag wraps to two lines")
                self.assertFalse(d["notesColumn"], "Notes is a pill, not a card column")

    def test_V196_every_popup_on_top_in_view_and_still(self):
        for w, h in ((1440, 900), (390, 844)):
            for run in self.runs:
                pill = lambda x: "[...document.querySelectorAll('.v6-more .v6-pill')].find(e=>e.textContent.trim()==='%s'&&e.offsetParent)" % x
                cases = [(x, pill(x), True) for x in PILLS]
                cases += [("more %d" % i, "[...document.querySelectorAll('.v7-more')].filter(e=>e.offsetParent)[%d]" % i, True) for i in range(8)]
                cases += [("+N more", "[...document.querySelectorAll('.v4-inputs .v10-more')].filter(e=>e.offsetParent)[0]", False)]
                t = self.load(run, w, h)  # one page per run and size; each pop-up is closed before the next opens
                for name, js, bottom in cases:
                    if not t.ev("!!(%s)" % js):
                        continue
                    t.ev("scrollTo(0, %s)" % ("document.documentElement.scrollHeight" if bottom else "0"))
                    time.sleep(.2)
                    still, box = self.click(t, js)
                    t.ev("document.querySelectorAll('dialog[open]').forEach(d=>d.close());document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}))")
                    self.assertIsNone(t.ev(OPEN), "%s %s stayed open" % (run, name))
                    with self.subTest(run=run, popup=name, width=w):
                        self.assertTrue(still, "opening it moved the page")
                        self.assertTrue(box, "nothing opened")
                        if not box.get("dialog"):
                            self.assertTrue(box["onTop"], "something covers it")
                            self.assertTrue(box["inWindow"], "it reaches past the window")
                        self.assertFalse(INTERNAL.findall(box["text"]), box["text"][:300])
                        if name == "Fallback":
                            self.assertNotIn("none", box["text"].replace("No fallback in this run", ""))
                t.close()

    def test_V196_step_card_text_is_for_people(self):
        for run in self.runs:
            for step in ("Copywriter", "Market researcher", "Strategist"):
                t = self.load(run, 1440, 900)
                js = "[...document.querySelectorAll('.cl-step')].find(e=>e.textContent.indexOf(%r)>=0)" % step
                if not t.ev("!!(%s)" % js):
                    t.close()
                    continue
                still, box = self.click(t, js)
                t.close()
                with self.subTest(run=run, step=step):
                    self.assertTrue(box and box.get("dialog") == "step-dialog", box)
                    self.assertFalse(INTERNAL.findall(box["text"]), INTERNAL.findall(box["text"])[:5])

    def test_V196_page_rules(self):
        page = open(os.path.join(V7, "index.html"), encoding="utf-8").read()
        self.assertFalse(re.findall(r"(?<![-\w])popover", page))  # no browser popover: every pop-up is the big card or the small box
        self.assertIn('id="dlg-more"', page)
        self.assertNotIn('id="dlg-confirm"', page)
        self.assertNotIn("Evidence: ", page)
        self.assertIn(".v11-box { display: none; position: absolute; top: calc(100% + 6px); left: -1px; z-index: 1000;", page)


if __name__ == "__main__":
    unittest.main()
