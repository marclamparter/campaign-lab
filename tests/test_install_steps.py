"""V67: install first in the console (rules.md, "Install first (console)"). The README's quick start is the one source of
the commands; the lab map's dashboard.install must say the same, and the page must show them, each with its own copy
button, on the preview pop-up's install screen; collapsed, the console is only Install and Run."""
import json
import os
import re
import sys
import time
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _lab  # noqa: E402
from _lab import REPO, PLUGIN, PROJECT  # noqa: E402
import lab_map  # noqa: E402

V7 = os.path.join(PLUGIN, "dashboard", "v7-publish")
sys.path.insert(0, V7)
import collide  # noqa: E402


def readme_steps():
    """The quick start's numbered steps in the README: (command, the rest of the line)."""
    text = open(os.path.join(REPO, "README.md"), encoding="utf-8").read()
    block = re.search(r"^> \*\*Quick start\*\*.*?(?=^[^>]|\Z)", text, re.M | re.S).group(0)
    return [(m.group(1), m.group(2)) for m in re.finditer(r"^> \d+\. `([^`]+)`(.*)$", block, re.M)]


class Source(unittest.TestCase):
    def test_V67_lab_map_steps_are_the_readme_quick_start(self):
        steps = lab_map.load(PLUGIN)["dashboard"]["install"]
        readme = readme_steps()
        self.assertEqual(len(steps), 3)
        self.assertEqual([s["cmd"] for s in steps if s.get("cmd")], [c for c, _ in readme])  # word for word, in order (V162: the new-session step has no command)
        for s, (_, rest) in zip(steps, readme):  # "then restart Claude Code" where the README says it
            if s.get("then"):
                self.assertIn(s["then"], rest)
        self.assertEqual(steps[-1]["cmd"], "/campaign-lab:run")
        self.assertNotIn("Needs the plugin", open(os.path.join(V7, "v7.js"), encoding="utf-8").read())

    def test_V162_install_text_never_says_restart(self):
        d = lab_map.load(PLUGIN)["dashboard"]
        text = json.dumps(d["install"]) + d.get("install_alt", "")
        block = re.search(r"^> \*\*Quick start\*\*.*?(?=^[^>]|\Z)", open(os.path.join(REPO, "README.md"), encoding="utf-8").read(), re.M | re.S).group(0)
        v7 = open(os.path.join(V7, "v7.js"), encoding="utf-8").read()
        hint = re.search(r'class="co-hint">([^<]*)<', v7).group(1)
        for where, t in (("lab map", text), ("README quick start", block), ("console subtitle", hint)):
            self.assertNotRegex(t, r"(?i)restart", where)
        self.assertEqual([s["label"] for s in d["install"]][1], "Start a new session")
        self.assertEqual(hint, "Paste this into Claude Code. Already installed? Next shows the questions a run asks.")
        self.assertTrue(d["install_alt"].startswith("Or in Terminal: /plugin marketplace add"))


# the collapsed console, then where Install and Run open the pop-up, and where Next and Back lead
PAGE = """(async function(){var sl=function(ms){return new Promise(function(r){setTimeout(r,ms)})};
var q=function(x){return document.querySelector(x)},vis=function(e){return !!e&&getComputedStyle(e).display!=='none'&&e.offsetParent!==null};
var steps=function(){return [].map.call(document.querySelectorAll('#co-q .co-step'),function(li){return {n:li.querySelector('.co-n').textContent,
cmd:li.querySelector('code')?li.querySelector('code').textContent:null,copy:li.querySelector('[data-cmd]')?li.querySelector('[data-cmd]').getAttribute('data-cmd'):null}})};
var bar=[].map.call(document.querySelectorAll('#co .co-bar button'),function(b){var c=getComputedStyle(b),h=getComputedStyle(b,'::after');
return {text:b.textContent,cls:b.className,bg:c.backgroundColor,border:c.borderTopWidth,line:c.borderTopColor,cursor:c.cursor,size:c.fontSize}});
var pills=[].map.call(document.querySelectorAll('.v6-more .v6-pill'),function(b){var c=getComputedStyle(b);return {bg:c.backgroundColor,border:c.borderTopWidth,line:c.borderTopColor,weight:c.fontWeight}});
var shown=[].filter.call(document.querySelectorAll('#co *'),function(e){return !e.children.length&&e.textContent.trim()&&vis(e)}).map(function(e){return e.textContent.trim()});
var co=q('#co').getBoundingClientRect(),sw=document.documentElement.scrollWidth;
q('#co-install').click();await sl(300);
var li=q('#co-q .co-step'),calm={border:getComputedStyle(li).borderTopWidth,numBg:getComputedStyle(li.querySelector('.co-n')).backgroundColor};
var pop=steps(),next=q('#co-next').textContent,barOpen=vis(q('#co .co-bar'));
q('#co-next').click();await sl(200);var after=q('#co-q .co-chip').textContent;
q('#co-back').click();await sl(200);var back=q('#co-q .co-chip').textContent;
q('#co-min').click();await sl(200);q('#co-start').click();await sl(300);
var run={chip:q('#co-q .co-chip').textContent,cmd:q('#co-q .co-run code').textContent,copy:q('#co-q .co-run [data-cmd]').getAttribute('data-cmd'),steps:steps().length};
return {pills:pills,coW:co.width,iw:innerWidth,calm:calm,bar:bar,shown:shown,inView:co.left>=0&&co.right<=innerWidth&&sw<=innerWidth,pop:pop,next:next,barOpen:barOpen,after:after,back:back,run:run}})()"""


@unittest.skipUnless(os.path.exists(collide.CHROME), "needs Chrome")
class Page(unittest.TestCase):
    def test_V67_console_is_install_and_run(self):
        import browser
        _lab.build()
        steps = lab_map.load(PLUGIN)["dashboard"]["install"]
        first_chip = lab_map.load(PLUGIN)["setup"][0][0]["chip"]
        b = browser.Browser(collide.CHROME)
        self.addCleanup(b.close)
        for w in (1440, 390):
            t = b.send("Target.createTarget", {"url": "about:blank", "newWindow": True, "width": w, "height": 900})["targetId"]
            s = b.send("Target.attachToTarget", {"targetId": t, "flatten": True})["sessionId"]
            b.send("Emulation.setDeviceMetricsOverride", {"width": w, "height": 900, "deviceScaleFactor": 1, "mobile": w < 600}, s)
            b.send("Page.navigate", {"url": "file://%s/dashboard/preview.html" % os.path.join(PROJECT)}, s)
            ev = lambda e: b.send("Runtime.evaluate", {"expression": e, "returnByValue": True, "awaitPromise": True}, s)["result"].get("value")
            for _ in range(80):
                if ev("!!document.querySelector('#co-start') && !document.querySelector('.cl-main.page-loading')"):
                    break
                time.sleep(.25)
            got = ev(PAGE)
            with self.subTest(width=w):
                want = [{"n": "%d." % (i + 1), "cmd": x.get("cmd"), "copy": x.get("cmd")} for i, x in enumerate(steps)]  # V162: the new-session step has none
                # V70 collapsed: a calm full-width bar, "/ install first, then run", the two words with hairline outlines, no fill
                words = ["/", "install", "first, then", "run"]
                self.assertEqual([x["text"] for x in got["bar"]], ["install", "run"])
                for x in got["bar"]:
                    self.assertEqual((x["cls"], x["bg"], x["border"], x["cursor"], x["size"]),
                                     ("co-link", "rgba(0, 0, 0, 0)", "1px", "pointer", "12.5px"))
                self.assertEqual(got["shown"], words)  # and nothing else: no run command, no note
                self.assertGreaterEqual(got["coW"], min(900, .85 * got["iw"]))  # full width, not a floating pill
                for x in got["pills"]:  # the recommendation's pills: a hairline, no fill (V196: the console's outline is lighter still)
                    self.assertEqual((x["bg"], x["border"], x["weight"]), ("rgba(0, 0, 0, 0)", "1px", "400"))
                self.assertTrue(got["inView"], got)
                self.assertEqual(got["pop"], want)  # Install: the three steps, each with its own copy button
                self.assertEqual(got["next"], "Already installed → Next")
                self.assertEqual(got["calm"], {"border": "0px", "numBg": "rgba(0, 0, 0, 0)"})  # plain "1." numbers, no cards
                self.assertFalse(got["barOpen"])  # the buttons step aside while the pop-up is open
                self.assertEqual((got["after"], got["back"]), (first_chip, "Install"))
                self.assertEqual(got["run"], {"chip": first_chip, "cmd": steps[-1]["cmd"], "copy": steps[-1]["cmd"], "steps": 0})  # Run: the command, then the questions
            b.send("Target.closeTarget", {"targetId": t})


if __name__ == "__main__":
    unittest.main()
