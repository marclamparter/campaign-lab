"""V44: the fast suite runs the same checks (rules.md). The shared Chrome returns what a Chrome per check returns,
the page needs no network for its fonts, and the commit and release commands are set up."""
import os
import re
import sys
import tempfile
import unittest

import _lab  # noqa: E402
from _lab import REPO, PLUGIN, PROJECT  # noqa: E402

DASH = os.path.join(PLUGIN, "dashboard", "v7-publish")
sys.path.insert(0, DASH)
import overlap  # noqa: E402

PAGE = """<html><body><p id="t"></p><script>setTimeout(function(){document.getElementById('t').textContent=
innerWidth+'x'+innerHeight+' '+outerWidth+'x'+outerHeight+' '+screen.width+'x'+screen.height+' '+
(document.hasFocus()?'focus':'blur')},3000)</script></body></html>"""


def read(*p):
    with open(os.path.join(*p), encoding="utf-8") as f:
        return f.read()


class Speed(unittest.TestCase):
    @unittest.skipUnless(os.path.exists(overlap.CHROME), "needs Chrome")
    def test_V44_shared_chrome_matches_a_chrome_per_check(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = os.path.join(tmp, "t.html")
            open(p, "w").write(PAGE)
            cmd = [overlap.CHROME, "--headless=new", "--window-size=640,480", "--virtual-time-budget=5000", "--dump-dom", "file://" + p]
            shared = overlap.chrome(cmd)
            os.environ["CL_CHROME_PER_CHECK"] = "1"
            try:
                own = overlap.chrome(cmd)
            finally:
                del os.environ["CL_CHROME_PER_CHECK"]
        text = lambda dom: re.search(r'<p id="t">(.*?)</p>', dom).group(1)
        self.assertEqual(text(shared).split()[0], "640x393")  # the window's viewport, after the 3 s timer (virtual time)
        self.assertEqual(text(shared), text(own))  # viewport and focus as with a Chrome per check
        import browser
        self.assertIsNotNone(browser._shared)  # the load ran in this process's one shared Chrome

    def test_V44_fonts_are_local(self):
        _lab.build()
        page = read(PROJECT, "dashboard", "preview.html")
        self.assertNotIn("fonts.googleapis", page)
        self.assertEqual(len(re.findall(r"@font-face \{[^}]*url\(data:font/woff2;base64,", page)), 4)
        fonts = os.path.join(DASH, "fonts")
        for f in ("Newsreader-latin.woff2", "InstrumentSans-latin.woff2", "OFL-newsreader.txt", "OFL-instrumentsans.txt"):
            self.assertTrue(os.path.exists(os.path.join(fonts, f)), f)

    def test_V44_commands(self):
        ini = read(REPO, "pytest.ini")
        self.assertIn("-n auto --dist loadfile", ini)
        self.assertIn(".testmondata", read(REPO, ".gitignore"))
        for tool in ("pytest-xdist", "pytest-testmon"):
            self.assertIn(tool, read(REPO, "requirements-dev.txt"))
        sys.path.insert(0, os.path.join(REPO, "tools"))
        import test_affected
        self.assertIn("guard_write", test_affected.tokens("plugins/campaign-lab/scripts/guard_write.py"))
        self.assertIn("v7-publish", test_affected.tokens("plugins/campaign-lab/dashboard/v7-publish/v4.js"))
        self.assertNotIn("scripts", test_affected.tokens("plugins/campaign-lab/scripts/guard_write.py"))
        self.assertIn(os.path.join(REPO, "tests", "test_guard_write.py"),
                      test_affected.named_tests(["plugins/campaign-lab/scripts/guard_write.py"]))
        claude = read(REPO, "CLAUDE.md")
        self.assertIn("python3 tools/test_affected.py", claude)
        self.assertIn("python3 -m pytest", claude)


if __name__ == "__main__":
    unittest.main()
