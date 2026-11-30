"""Fix L1: text never overlaps, and W2: the page never shows MISSING, unread or not measured.

A generic check over every visible text box (every pair), both examples, every width from 360 to 1920 px in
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
        self.assertEqual(len(self.runs), 2)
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


if __name__ == "__main__":
    unittest.main()
