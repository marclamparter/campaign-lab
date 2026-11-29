"""The v7 console in both dashboard modes (lab map "dashboard": {"mode": ...}), in headless Chrome.

Plugin mode: the console only copies /campaign-lab:run; Enter, the arrow, the copy icon and "Run in Claude Code"
never open the Setup demo or the how-to dialog. App mode: unchanged, the console opens the Setup questions and
"Run in Claude Code" opens the how-to dialog. Builds the test project's dashboard with cl-dashboard first.
Skipped without Chrome.
"""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lab import PLUGIN, PROJECT, env  # noqa: E402
from test_dashboard_overlap import CHROME  # noqa: E402

PROBE = """<script>setTimeout(function(){ %s }, 1500);
setTimeout(function(){
 var co=document.getElementById('co'), t=document.querySelector('.co-title'), d=document.getElementById('dlg-howto');
 var p=document.createElement('pre'); p.id='cl-probe';
 p.textContent=JSON.stringify({open: co.classList.contains('open'), title: t ? t.textContent : '', dialog: !!(d && d.open),
   note: document.querySelector('.co-note').textContent, copy_shown: !document.getElementById('co-copy').hidden,
   top: document.getElementById('open-howto').textContent});
 document.body.appendChild(p);
}, 2500)</script></body>"""
SUBMIT = "document.getElementById('co-form').requestSubmit();"
CLICK = "document.getElementById('open-howto').click();"


@unittest.skipUnless(os.path.exists(CHROME), "needs Chrome")
class ConsoleModes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        r = subprocess.run([sys.executable, os.path.join(PLUGIN, "dashboard", "v7-publish", "make.py")],
                           cwd=PROJECT, env=env(), capture_output=True, text=True)
        assert r.returncode == 0, r.stdout + r.stderr
        cls.page = open(os.path.join(PROJECT, "dashboard", "preview.html"), encoding="utf-8").read()
        cls.tmp = tempfile.mkdtemp()

    def probe(self, mode, action):
        page = self.page
        if mode == "app":
            page, n = re.subn(r'"dashboard": \{"mode": "plugin"', '"dashboard": {"mode": "app"', page, count=1)
            self.assertEqual(n, 1)
        path = os.path.join(self.tmp, "%s-%d.html" % (mode, len(action)))
        with open(path, "w", encoding="utf-8") as f:
            f.write(page.replace("</body>", PROBE % action, 1))
        out = subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--window-size=1440,900", "--virtual-time-budget=6000",
                              "--dump-dom", "file://" + path], capture_output=True, text=True, timeout=90).stdout
        m = re.search(r'<pre id="cl-probe">(.*?)</pre>', out, re.S)
        self.assertTrue(m, "probe did not run")
        return json.loads(m.group(1).replace("&quot;", '"').replace("&amp;", "&"))

    def test_plugin_mode_only_copies(self):
        for action in (SUBMIT, CLICK):
            r = self.probe("plugin", action)
            self.assertFalse(r["open"], r)
            self.assertFalse(r["dialog"], r)
            self.assertTrue(r["copy_shown"], r)
            self.assertRegex(r["note"], r"Copied, paste it in Claude Code|Select /campaign-lab:run and copy it")
        self.assertRegex(r["top"], r"Copied, paste it in Claude Code|Select /campaign-lab:run and copy it")

    def test_plugin_mode_note_has_install(self):
        r = self.probe("plugin", "")
        self.assertEqual(r["note"], "Needs the plugin: Install · During a run, Claude Code pauses at checkpoints. "
                                    "To change something, choose Other and type it.")

    def test_app_mode_unchanged(self):
        r = self.probe("app", SUBMIT)
        self.assertTrue(r["open"], r)
        self.assertTrue(r["title"].startswith("Setup 1/"), r)
        self.assertFalse(r["copy_shown"], r)
        self.assertEqual(r["note"], "At checkpoints, type your changes under Other")  # app mode: unchanged
        r = self.probe("app", CLICK)
        self.assertTrue(r["dialog"], r)
        self.assertEqual(r["top"], "Run in Claude Code")


if __name__ == "__main__":
    unittest.main()
