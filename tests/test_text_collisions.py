"""Fix L1: text never overlaps, and W2: the page never shows MISSING, unread or not measured.

A generic check over every visible text box (every pair), every example, every width from 360 to 1920 px in
40 px steps, with each pop-up open in turn (dashboard/v7-publish/collide.py, headless Chrome). A control page with
two text boxes drawn on top of each other and the word MISSING must fail, so the probe is known to see both.
Skipped without Chrome.
"""
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lab import PLUGIN, PROJECT, env  # noqa: E402

V7 = os.path.join(PLUGIN, "dashboard", "v7-publish")
sys.path.insert(0, V7)
import collide  # noqa: E402


@unittest.skipUnless(os.path.exists(collide.CHROME), "needs Chrome")
class TextCollisions(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        r = subprocess.run([sys.executable, os.path.join(V7, "make.py")], cwd=PROJECT, env=env(), capture_output=True, text=True)
        assert r.returncode == 0 or "Overlap test" in r.stdout + r.stderr, r.stdout + r.stderr
        cls.preview = os.path.join(PROJECT, "dashboard", "preview.html")
        cls.runs = collide.runs(open(cls.preview, encoding="utf-8").read())

    def test_L1_W2_no_text_overlaps_and_no_forbidden_words(self):
        self.assertEqual(len(self.runs), 3)  # V22: three examples
        self.assertEqual(len(collide.WIDTHS), 40)
        self.assertEqual((collide.WIDTHS[0], collide.WIDTHS[-1]), (360, 1920))
        fails = [m for r in self.runs for m in collide.check(self.preview, r)]
        self.assertEqual(fails, [], "\n".join(fails[:20]))

    def test_L1_the_probe_sees_overlaps_and_words(self):
        page = open(self.preview, encoding="utf-8").read().replace(
            "</body>", '<div style="position:absolute;left:20px;top:20px;font:20px sans-serif">Overlap one</div>'
                       '<div style="position:absolute;left:24px;top:24px;font:20px sans-serif">Overlap two MISSING</div></body>', 1)
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "control.html")
            with open(path, "w", encoding="utf-8") as f:
                f.write(page)
            fails = collide.check(path, self.runs[0], widths=[1440])
        self.assertTrue(any("overlaps" in m and "Overlap" in m for m in fails), fails)
        self.assertTrue(any("forbidden word" in m for m in fails), fails)


    def test_V13_the_probe_sees_clips_scrolls_margins_and_spills(self):
        bad = ('<style>#timeline{height:40px !important; overflow:visible !important}</style>'
               '<script>setTimeout(function(){'
               'document.getElementById("verdict").style.setProperty("margin-left","-30px","important");'
               'var k=document.getElementById("kpis"), c=document.createElement("div"); c.style.cssText="overflow:hidden;width:40px;white-space:nowrap";'
               'c.textContent="Clipped words that run on"; k.appendChild(c);'
               'var a=document.querySelector("#dlg-arch .v4-archwrap"), wd=document.createElement("div"); wd.style.width="3000px"; wd.textContent="wide"; a.appendChild(wd);'
               '},1200)</script></body>')
        page = open(self.preview, encoding="utf-8").read().replace("</body>", bad, 1)
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "control.html")
            with open(path, "w", encoding="utf-8") as f:
                f.write(page)
            fails = collide.check(path, self.runs[0], widths=[400])
        for what in ("clipped text", "sideways scroll", "outside the margin '#verdict", "spills"):
            self.assertTrue(any(what in m for m in fails), (what, fails))

    def test_V15_the_probe_sees_a_popup_off_template(self):
        bad = ('<style>#dlg-cp .v7-cp h3{color:rgb(153,153,153) !important} #dlg-cp .v7-cp h2{font-family:Arial,sans-serif !important}</style></body>')
        page = open(self.preview, encoding="utf-8").read().replace("</body>", bad, 1)
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "control.html")
            with open(path, "w", encoding="utf-8") as f:
                f.write(page)
            fails = collide.check(path, self.runs[0], widths=[1440])
        t = [m for m in fails if "pop-up template" in m and "checkpoint" in m]
        self.assertTrue(any("title is" in m for m in t), fails)
        self.assertTrue(any("section label" in m for m in t), fails)

    def test_V10_V12_layout_rules_in_place(self):
        import lab_map
        lab = lab_map.load(PLUGIN)
        self.assertEqual(len(lab["arch_cols"]), len(lab["columns"]))
        for i, c in enumerate(lab["arch_cols"]):
            self.assertIn('id="arch-ah-c%d"' % i, c)  # own marker ids
            self.assertNotRegex(c, r'viewBox="0 0 1200')
        page = open(os.path.join(V7, "index.html"), encoding="utf-8").read()
        self.assertIn("@container (max-width: 900px) { .arch-wide { display: none; } .arch-narrow { display: block; } }", page)
        self.assertIn("@container (max-width: 640px) { .v7-rec .v7-parts, .v7-rec .v7-parts.v8-extras { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr));", page)
        self.assertIn("@container (max-width: 380px) { .v7-rec .v7-parts, .v7-rec .v7-parts.v8-extras { grid-template-columns: minmax(0, 1fr); } }", page)
        self.assertNotIn("min-width: 860px", page)  # no sideways-scrolling Architecture


if __name__ == "__main__":
    unittest.main()
