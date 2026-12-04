"""The v7 console in both dashboard modes (lab map "dashboard": {"mode": ...}), in headless Chrome.

Plugin mode: the console only copies /campaign-lab:run; Enter, the arrow, the copy icon and "Run in Claude Code"
never open the Setup demo or the how-to dialog. App mode: unchanged, the console opens the Setup questions and
"Run in Claude Code" opens the how-to dialog. Builds the test project's dashboard with cl-dashboard first.
Skipped without Chrome.
"""
import os
import re
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'plugins', 'campaign-lab', 'dashboard', 'v7-publish'))
import browser  # noqa: E402

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _lab  # noqa: E402
from _lab import PLUGIN, PROJECT, env  # noqa: E402
from test_dashboard_overlap import CHROME  # noqa: E402

STATE = """(function(){
 var co=document.getElementById('co'), t=document.querySelector('.co-title'), d=document.getElementById('dlg-howto');
 var q=function(x){return document.querySelector(x)}, shown=function(x){var e=q(x);return !!e&&!e.hidden};
 return {open: co.classList.contains('open'), title: t ? t.textContent : '', dialog: !!(d && d.open),
   note: document.querySelector('.co-note').textContent, copy_shown: !document.getElementById('co-copy').hidden,
   top: document.getElementById('open-howto').textContent, pre: q('#co-q .co-run') ? q('#co-q .co-run').innerText : '',
   prog: q('.co-prog') ? q('.co-prog').textContent : '', chip: q('.co-chip') ? q('.co-chip').textContent : '',
   endprev: shown('#co-endprev'), submit: shown('#co-submit'), endp: shown('#co-endp') ? q('#co-endp p').textContent : '',
   endcopy: shown('#co-endcopy'), other_input: !!q('#co-q .co-other input'), wait: q('#co-wait').textContent};
})()"""
# P2 (as the artifact's page check): each drawing runs under a MutationObserver; a change outside its element is a stray write
# (a class or attribute on an element around it, e.g. its field's state, is its own: the artifact's check passes those)
WATCH = """<script>(function(){var d=window.dash.draw, out=window.__stray=[];
window.dash.draw=function(name,fn){ if(!fn) return d(name); return d(name,function(el){
 var mo=new MutationObserver(function(){}); mo.observe(document,{subtree:true,childList:true,attributes:true,characterData:true});
 try{ return fn.apply(this,arguments); } finally { mo.takeRecords().forEach(function(r){
  var t=r.target.nodeType===1?r.target:r.target.parentElement; if(t&&t!==el&&!el.contains(t)&&!(r.type==='attributes'&&t.contains(el))) out.push(name+' wrote '+(t.id||t.className||t.tagName)+' ('+r.type+(r.attributeName?' '+r.attributeName:'')+')');});
  mo.disconnect(); } });};
var od=window.dash.onData; window.dash.onData=function(fn){ return od(function(){  // the page runs onData in its drawing pass: text written there counts
 var mo=new MutationObserver(function(){}); mo.observe(document,{subtree:true,childList:true,characterData:true});
 try{ return fn.apply(this,arguments); } finally { mo.takeRecords().forEach(function(r){
  var t=r.target.nodeType===1?r.target:r.target.parentElement; out.push('onData wrote '+(t&&(t.id||t.className||t.tagName))+' ('+r.type+')');}); mo.disconnect(); } }); };
})();</script>
"""
# V73: every step is an action and the condition that says it has happened; the test waits for the condition, never a time
READY = "!!document.querySelector('.cl-cp-row') && !document.querySelector('.cl-main.page-loading') && !!document.getElementById('co-form')"
COPIED = "/Copied|copy it/.test(document.querySelector('.co-note').textContent)"
OPEN = "document.getElementById('co').classList.contains('open')"
SUBMIT = ("document.getElementById('co-form').requestSubmit();", COPIED + " && " + OPEN)
CLICK = ("document.getElementById('open-howto').click();", COPIED + " && " + OPEN)
RUN = ("document.getElementById('co-start').click();", OPEN + " && !!document.querySelector('#co-q .co-run')")
NEXT = ("document.getElementById('co-next').click();", "document.querySelector('#co-q .co-chip').textContent !== 'Install'")


@unittest.skipUnless(os.path.exists(CHROME), "needs Chrome")
class ConsoleModes(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        r = _lab.build(layout=True)  # the full build: the layout checks must pass
        assert r.returncode == 0, r.stdout + r.stderr
        cls.page = open(os.path.join(PROJECT, "dashboard", "preview.html"), encoding="utf-8").read()
        cls.tmp = tempfile.mkdtemp()
        cls.b = browser.Browser(CHROME)

    @classmethod
    def tearDownClass(cls):
        cls.b.close()

    def variant(self, mode, preview=True, watch=False):
        page = self.page
        if watch:
            i = page.index("</script>", page.index("window.dash = (function")) + len("</script>\n")
            page = page[:i] + WATCH + page[i:]
        if not preview:  # V4: the fallback setting, preview_popup false
            page, n = re.subn(r'"preview_popup": true', '"preview_popup": false', page)  # every run's lab row: the page may open on any run (V77)
            self.assertGreaterEqual(n, 1)
        if mode == "app":
            page, n = re.subn(r'"dashboard": \{"mode": "plugin"', '"dashboard": {"mode": "app"', page)  # every run's lab row: the page may open on any run (V77)
            self.assertGreaterEqual(n, 1)
        path = os.path.join(self.tmp, "%s-%s-%s.html" % (mode, preview, watch))
        with open(path, "w", encoding="utf-8") as f:
            f.write(page)
        return "file://" + path

    def probe(self, mode, *steps, preview=True, width=1440):
        t = self.b.tab(self.variant(mode, preview), width, 900, READY)
        try:
            for js, until in steps:
                t.ev(js)
                t.wait(until)
            return t.ev(STATE)
        finally:
            t.close()

    LABEL = "Start a run: paste this in Claude Code. Below, the questions it asks.\n/campaign-lab:run"

    def test_V1_plugin_mode_copies_and_opens_the_preview(self):
        for action in (SUBMIT, CLICK):
            # V67: the preview opens on the install steps; "Already installed -> Next" leads to the questions
            r = self.probe("plugin", action, NEXT)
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
        last = ("CO.last(); CO.pick(1);", "!!document.querySelector('#co-q .co-other input')")
        r = self.probe("plugin", SUBMIT, last)
        self.assertEqual(r["chip"], "Checkpoint 3")  # V86: copy and budget, the last checkpoint
        self.assertTrue(r["other_input"], "Other can be typed in at a checkpoint")
        self.assertTrue(r["endprev"] and not r["submit"], r)  # last button: End preview
        r = self.probe("plugin", SUBMIT, ("CO.last(); document.getElementById('co-endprev').click();",
                                          "!document.getElementById('co-endp').hidden"))
        self.assertFalse(r["open"], r)
        self.assertEqual(r["endp"], "That's the preview. Paste /campaign-lab:run in Claude Code to start a real run.")
        self.assertTrue(r["endcopy"], r)
        r = self.probe("plugin", SUBMIT, ("CO.minimise();", "document.getElementById('co-wait').textContent === 'Preview · Open'"))
        self.assertEqual(r["wait"], "Preview · Open")

    def test_V4_preview_off_only_copies(self):
        for js, _ in (SUBMIT, CLICK):
            r = self.probe("plugin", (js, COPIED), preview=False)
            self.assertFalse(r["open"], r)  # 1.0.3 behaviour
            self.assertFalse(r["dialog"], r)
            self.assertTrue(r["copy_shown"], r)
            self.assertRegex(r["note"], r"Copied, paste it in Claude Code|Select /campaign-lab:run and copy it")

    def test_V5_phone_width(self):
        """At 400px wide nothing scrolls sideways: the page, the open preview, an agent's pop-up."""
        arch = ("document.getElementById('open-arch').click();", "!!document.querySelector('#dlg-arch[open] [data-agent=\"strategist\"]')")
        agent = ("document.querySelector('[data-agent=\"strategist\"]').dispatchEvent(new MouseEvent('click',{bubbles:true}));",
                 "document.getElementById('dlg-agent').open")
        for name, steps in (("page", ()), ("preview", (SUBMIT,)), ("agent", (arch, agent))):
            t = self.b.tab(self.variant("plugin"), 400, 860, READY)
            try:
                for js, until in steps:
                    t.ev(js)
                    t.wait(until)
                t.wait("document.fonts.status === 'loaded'")
                self.assertLessEqual(t.ev("document.documentElement.scrollWidth"), 400, name)
            finally:
                t.close()

    def test_P2_drawings_write_only_inside_their_element(self):
        """The artifact's check failed with stray_write at co-next: the console drawing set its buttons. Every drawing,
        through the install steps, Next, Back, the questions, the end, Run and the Architecture, writes only inside itself."""
        install = ("document.getElementById('co-install').click();", OPEN + " && document.querySelector('#co-q .co-chip').textContent === 'Install'")
        back = ("document.getElementById('co-back').click();", "document.querySelector('#co-q .co-chip').textContent === 'Install'")
        end = ("CO.last(); CO.pick(1); document.getElementById('co-endprev').click();", "!document.getElementById('co-endp').hidden")
        arch = ("document.getElementById('open-arch').click();", "!!document.querySelector('#dlg-arch[open] [data-agent]')")
        for mode, steps in (("plugin", (install, NEXT, back, NEXT, end, RUN, arch)), ("app", ((SUBMIT[0], OPEN),))):
            t = self.b.tab(self.variant(mode, watch=True), 1440, 900, READY)
            try:
                for js, until in steps:
                    t.ev(js)
                    t.wait(until)
                self.assertEqual(t.ev("window.__stray"), [], mode)
            finally:
                t.close()

    def test_plugin_mode_note(self):
        r = self.probe("plugin")  # V67: the note is kept, hidden while the console is collapsed (test_install_steps)
        self.assertEqual(r["note"], "During a run, Claude Code pauses at checkpoints. Reply Approve or type your changes.")

    def test_app_mode_unchanged(self):
        r = self.probe("app", (SUBMIT[0], OPEN))
        self.assertTrue(r["open"], r)
        self.assertTrue(r["title"].startswith("Setup 1/"), r)
        self.assertFalse(r["copy_shown"], r)
        self.assertEqual(r["note"], "At checkpoints, type your changes under Other")  # app mode: unchanged
        r = self.probe("app", (CLICK[0], "document.getElementById('dlg-howto').open"))
        self.assertTrue(r["dialog"], r)
        self.assertEqual(r["top"], "Run in Claude Code")


class WaitsNotTimes(unittest.TestCase):
    def test_V73_console_test_waits_on_conditions(self):
        src = open(os.path.abspath(__file__), encoding="utf-8").read().split("class WaitsNotTimes")[0]
        for timed in ("setTimeout(", "virtual-time-budget", "time.sleep", "await sl("):
            self.assertNotIn(timed, src)


if __name__ == "__main__":
    unittest.main()
