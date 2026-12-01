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

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'plugins', 'campaign-lab', 'dashboard', 'v7-publish'))
import overlap  # noqa: E402  (its chrome() retries a hung browser once)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _lab  # noqa: E402
from _lab import PLUGIN, PROJECT, env  # noqa: E402
from test_dashboard_overlap import CHROME  # noqa: E402

PROBE = """<script>setTimeout(function(){ %s }, 1500);
setTimeout(function(){
 var co=document.getElementById('co'), t=document.querySelector('.co-title'), d=document.getElementById('dlg-howto');
 var p=document.createElement('pre'); p.id='cl-probe';
 var q=function(x){return document.querySelector(x)}, shown=function(x){var e=q(x);return !!e&&!e.hidden};
 p.textContent=JSON.stringify({open: co.classList.contains('open'), title: t ? t.textContent : '', dialog: !!(d && d.open),
   note: document.querySelector('.co-note').textContent, copy_shown: !document.getElementById('co-copy').hidden,
   top: document.getElementById('open-howto').textContent, pre: q('#co-q .co-run') ? q('#co-q .co-run').innerText : '',
   prog: q('.co-prog') ? q('.co-prog').textContent : '', chip: q('.co-chip') ? q('.co-chip').textContent : '',
   endprev: shown('#co-endprev'), submit: shown('#co-submit'), endp: shown('#co-endp') ? q('#co-endp p').textContent : '',
   endcopy: shown('#co-endcopy'), other_input: !!q('#co-q .co-other input'), wait: q('#co-wait').textContent});
 document.body.appendChild(p);
}, 2500)</script></body>"""
SUBMIT = "document.getElementById('co-form').requestSubmit();"
CLICK = "document.getElementById('open-howto').click();"
RUN = "document.getElementById('co-start').click();"


@unittest.skipUnless(os.path.exists(CHROME), "needs Chrome")
class ConsoleModes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        r = _lab.build(layout=True)  # the full build: the layout checks must pass
        assert r.returncode == 0, r.stdout + r.stderr
        cls.page = open(os.path.join(PROJECT, "dashboard", "preview.html"), encoding="utf-8").read()
        cls.tmp = tempfile.mkdtemp()

    def probe(self, mode, action, preview=True):
        page = self.page
        if not preview:  # V4: the fallback setting, preview_popup false
            page, n = re.subn(r'"preview_popup": true', '"preview_popup": false', page, count=1)
            self.assertEqual(n, 1)
        if mode == "app":
            page, n = re.subn(r'"dashboard": \{"mode": "plugin"', '"dashboard": {"mode": "app"', page, count=1)
            self.assertEqual(n, 1)
        path = os.path.join(self.tmp, "%s-%d-%s.html" % (mode, len(action), preview))
        with open(path, "w", encoding="utf-8") as f:
            f.write(page.replace("</body>", PROBE % action, 1))
        out = (overlap.chrome([CHROME, "--headless=new", "--disable-gpu", "--window-size=1440,900", "--virtual-time-budget=6000",
                              "--dump-dom", "file://" + path]) or '')
        m = re.search(r'<pre id="cl-probe">(.*?)</pre>', out, re.S)
        self.assertTrue(m, "probe did not run")
        return json.loads(m.group(1).replace("&quot;", '"').replace("&amp;", "&"))

    LABEL = "Start a run: paste this in Claude Code. Below, the questions it asks.\n/campaign-lab:run"

    def test_V1_plugin_mode_copies_and_opens_the_preview(self):
        for action in (SUBMIT, CLICK):
            # V67: the preview opens on the install steps; "Already installed -> Next" leads to the questions
            r = self.probe("plugin", action + " setTimeout(function(){ document.getElementById('co-next').click(); }, 200);")
            self.assertTrue(r["open"], r)  # the preview pop-up, not the how-to dialog
            self.assertFalse(r["dialog"], r)
            self.assertTrue(r["copy_shown"], r)
            self.assertRegex(r["note"], r"Copied, paste it in Claude Code|Select /campaign-lab:run and copy it")
            self.assertEqual(r["pre"], self.LABEL)
            self.assertRegex(r["prog"], r"^1 of \d+$")  # one counter only
            self.assertFalse(r["title"].startswith("Setup "), r)
        self.assertRegex(r["top"], r"Copied, paste it in Claude Code|Select /campaign-lab:run and copy it")
        r = self.probe("plugin", RUN)  # V67: Run opens straight on the run part, nothing copied until asked
        self.assertTrue(r["open"] and r["pre"] == self.LABEL, r)
        self.assertRegex(r["prog"], r"^1 of \d+$")

    def test_V1_preview_checkpoints_other_and_end(self):
        r = self.probe("plugin", SUBMIT + " setTimeout(function(){ CO.last(); CO.pick(1); }, 200);")
        self.assertEqual(r["chip"], "Checkpoint 4")
        self.assertTrue(r["other_input"], "Other can be typed in at a checkpoint")
        self.assertTrue(r["endprev"] and not r["submit"], r)  # last button: End preview
        r = self.probe("plugin", SUBMIT + " setTimeout(function(){ CO.last(); document.getElementById('co-endprev').click(); }, 200);")
        self.assertFalse(r["open"], r)
        self.assertEqual(r["endp"], "That's the preview. Paste /campaign-lab:run in Claude Code to start a real run.")
        self.assertTrue(r["endcopy"], r)
        r = self.probe("plugin", SUBMIT + " setTimeout(function(){ CO.minimise(); }, 200);")
        self.assertEqual(r["wait"], "Preview · Open")

    def test_V4_preview_off_only_copies(self):
        for action in (SUBMIT, CLICK):
            r = self.probe("plugin", action, preview=False)
            self.assertFalse(r["open"], r)  # 1.0.3 behaviour
            self.assertFalse(r["dialog"], r)
            self.assertTrue(r["copy_shown"], r)
            self.assertRegex(r["note"], r"Copied, paste it in Claude Code|Select /campaign-lab:run and copy it")

    def test_V5_phone_width(self):
        """At 400px (in a frame: headless Chrome windows are at least 500px) nothing scrolls sideways."""
        open_agent = "document.getElementById('open-arch').click(); setTimeout(function(){ document.querySelector('[data-agent=\"strategist\"]').dispatchEvent(new MouseEvent('click',{bubbles:true})); }, 200);"
        for name, action in (("page", ""), ("preview", SUBMIT), ("agent", open_agent)):
            inner = os.path.join(self.tmp, "phone-%s.html" % name)
            with open(inner, "w", encoding="utf-8") as f:
                f.write(self.page.replace("</body>", "<script>setTimeout(function(){ %s }, 1500);</script></body>" % action, 1))
            outer = os.path.join(self.tmp, "frame-%s.html" % name)
            with open(outer, "w", encoding="utf-8") as f:
                f.write('<!doctype html><body><iframe id="f" src="%s" style="width:400px;height:860px;border:0"></iframe><script>'
                        'setTimeout(function(){var p=document.createElement("pre");p.id="w";p.textContent='
                        'document.getElementById("f").contentDocument.documentElement.scrollWidth;document.body.appendChild(p)},3000)'
                        '</script></body>' % os.path.basename(inner))
            out = (overlap.chrome([CHROME, "--headless=new", "--disable-gpu", "--allow-file-access-from-files", "--window-size=500,900",
                                  "--virtual-time-budget=6000", "--dump-dom", "file://" + outer]) or '')
            m = re.search(r'<pre id="w">(\d+)</pre>', out)
            self.assertTrue(m, "probe did not run")
            self.assertLessEqual(int(m.group(1)), 400, name)

    def test_plugin_mode_note(self):
        r = self.probe("plugin", "")  # V67: the note is kept, hidden while the console is collapsed (test_install_steps)
        self.assertEqual(r["note"], "During a run, Claude Code pauses at checkpoints. Reply Approve or type your changes.")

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
