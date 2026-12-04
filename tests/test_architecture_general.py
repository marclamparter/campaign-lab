"""V64: the Architecture shows the general system, never a run (rules.md, "Architecture is the system, never a run").
Every pop-up inside it is opened for every run: each reads the same for every run (so no company, product, finding or
answer of one), and none shows the markers of a run's findings or answers."""
import json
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

# the Architecture and every pop-up in it, opened the way a person opens them: [name, text]
OPEN_ALL = """(async function(){var sl=function(ms){return new Promise(function(r){setTimeout(r,ms)})},out=[];
var top=function(){return [].slice.call(document.querySelectorAll('dialog[open]')).pop()};
var close=function(){document.querySelectorAll('dialog[open]').forEach(function(d){d.close()})};
close();document.getElementById('open-arch').click();await sl(300);out.push(['architecture',top().innerText]);
var hits=[].slice.call(document.querySelectorAll('#dlg-arch [data-agent], #dlg-arch [data-skill], #dlg-arch [data-cp]'));
for(var i=0;i<hits.length;i++){var h=hits[i];h.dispatchEvent(new MouseEvent('click',{bubbles:true}));await sl(150);var d=top();
out.push([(h.getAttribute('data-agent')||h.getAttribute('data-skill')||'checkpoint '+h.getAttribute('data-cp')),d===document.getElementById('dlg-arch')?'':d.innerText]);
if(d!==document.getElementById('dlg-arch'))d.close()}
close();return out})()"""
# the run's own checkpoint row: the control that the check sees run data
RUN_CP = """(async function(){document.querySelectorAll('dialog[open]').forEach(function(d){d.close()});
document.querySelector('.cl-cp-row[data-cp="1"]').click();await new Promise(function(r){setTimeout(r,300)});
var t=document.getElementById('dlg-cp').innerText;document.getElementById('dlg-cp').close();return t})()"""
# V65: every agent's and skill's pop-up as rendered: its file link, GitHub link, front-matter table and body text
FILES = """(async function(){var sl=function(ms){return new Promise(function(r){setTimeout(r,ms)})},out=[];
var close=function(){document.querySelectorAll('dialog[open]').forEach(function(d){d.close()})};
close();document.getElementById('open-arch').click();await sl(300);
var hits=[].slice.call(document.querySelectorAll('#dlg-arch [data-agent], #dlg-arch .arch-chip[data-skill]')),seen={};
for(var i=0;i<hits.length;i++){var h=hits[i],k=h.getAttribute('data-agent')||h.getAttribute('data-skill');if(seen[k])continue;seen[k]=1;
h.dispatchEvent(new MouseEvent('click',{bubbles:true}));await sl(120);var d=[].slice.call(document.querySelectorAll('dialog[open]')).pop(),
q=function(s){return d.querySelector(s)};out.push({key:k,agent:!!h.getAttribute('data-agent'),file:q('.v7-f-bar code')&&q('.v7-f-bar code').textContent,
gh:q('.v7-f-gh')&&q('.v7-f-gh').href,head:q('.v7-fm')?q('.v7-fm').innerText:'',body:q('.v7-f-body').innerText,
scroll:getComputedStyle(d).overflowY});d.close()}
close();return out})()"""


def words(text, md=False):
    """The words a reader sees: in markdown (md) its syntax (list markers, link targets, table rules, emphasis) left out,
    code blocks as they are but for the fence's language tag (not shown, nor on GitHub)."""
    if not md:
        return re.findall(r"[a-z0-9]+", text.lower())
    out = []
    for i, part in enumerate(re.split(r"(?m)^[ \t]*(?:```|~~~)[\w+-]*[ \t]*$", text)):
        if i % 2 == 0:  # outside code
            part = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", part)
            part = re.sub(r"(?m)^\s*(?:\d+\.|[-*+])\s+", " ", part)
            part = re.sub(r"(?m)^\s*\|?[\s:|-]+\|[\s:|-]*$", " ", part)
        out += re.findall(r"[a-z0-9]+", part.lower())
    return out

MARKERS = ("found in", "your answer", "what changed", "not recorded in this run", "no answer saved", "did not run in this run")


def run_data(text):
    """The markers of a run's findings or answers a text shows."""
    return [m for m in MARKERS if m in text.lower()]


@unittest.skipUnless(os.path.exists(collide.CHROME), "needs Chrome")
class ArchitectureIsGeneral(unittest.TestCase):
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

    def page(self, run):
        b = self.b
        ctx = b.send("Target.createBrowserContext")["browserContextId"]
        t = b.send("Target.createTarget", {"url": "about:blank", "newWindow": True, "browserContextId": ctx, "width": 1280, "height": 900})["targetId"]
        s = b.send("Target.attachToTarget", {"targetId": t, "flatten": True})["sessionId"]
        self.addCleanup(lambda: (b.send("Target.closeTarget", {"targetId": t}), b.send("Target.disposeBrowserContext", {"browserContextId": ctx})))
        b.send("Page.navigate", {"url": "file://%s?run=%s" % (self.preview, run)}, s)
        ev = lambda e: b.send("Runtime.evaluate", {"expression": e, "returnByValue": True, "awaitPromise": True}, s)["result"].get("value")
        for _ in range(80):
            if ev("!!document.querySelector('#dlg-arch [data-agent]') && !!document.querySelector('.cl-cp-row') && !document.querySelector('.cl-main.page-loading')"):
                break
            time.sleep(.25)
        return ev

    def test_V64_no_run_data_in_the_architecture(self):
        first = None
        for run in self.runs:
            ev = self.page(run)
            pops = ev(OPEN_ALL)
            kinds = {n.split(" ")[0] for n, _ in pops}
            self.assertTrue({"architecture", "checkpoint", "ads-analyst"} <= kinds, kinds)
            for name, text in pops:
                with self.subTest(run=run, popup=name):
                    self.assertTrue(text.strip(), "did not open")
                    if name == "architecture" or name.startswith("checkpoint"):  # agent and skill pop-ups are their files (V65)
                        self.assertEqual(run_data(text), [])
            with self.subTest(run=run, check="the same for every run"):
                if first is None:
                    first = pops
                else:
                    self.assertEqual([p for p in pops if p not in first], [])
            cp1 = dict(pops)["checkpoint 1"].lower()
            for part in ("what it reviews", "the question", "options", "approve:", "other:"):
                self.assertIn(part, cp1)
            with self.subTest(run=run, control="the run's checkpoint row"):
                self.assertIn("your answer", run_data(ev(RUN_CP)))  # the check sees run data where it belongs
        self.assertGreater(len(self.runs), 1)

    def test_V65_agent_and_skill_popups_are_their_files(self):
        import lab_map
        ev = self.page(self.runs[0])
        pops = ev(FILES)
        self.assertGreaterEqual(sum(p["agent"] for p in pops), 10)  # every agent (10 since V88, V90)
        for p in pops:
            with self.subTest(popup=p["key"]):
                self.assertEqual(p["scroll"], "auto")  # scrolls inside the pop-up
                if p["key"].startswith("marketing:"):  # a separate plugin: no file here, its GitHub page
                    self.assertEqual(p["gh"], lab_map.MARKETING_GITHUB % p["key"].split(":", 1)[1])
                    continue
                rel = ("agents/%s.md" % p["key"]) if p["agent"] else ("skills/%s/SKILL.md" % p["key"])
                self.assertEqual((p["file"], p["gh"]), (rel, lab_map.GITHUB + rel))
                head, body = lab_map.front_matter(open(os.path.join(PLUGIN, rel), encoding="utf-8").read())
                self.assertTrue(head and body.strip())
                self.assertEqual(words(p["body"]), words(body, md=True))  # the whole text, nothing hidden or added
                # the table: every key and value of the front matter, nothing else (a nested table puts its keys first)
                self.assertEqual(sorted(words(p["head"])), sorted(words(json.dumps(head, ensure_ascii=False))), rel)

    def test_V65_front_matter_like_github(self):
        import lab_map
        head, body = lab_map.front_matter('---\nname: x\ndescription: "A b"\nskills:\n  - one\n  - two\nmetadata:\n  version: 1\n---\n# T\n')
        self.assertEqual(head, [["name", "x"], ["description", "A b"], ["skills", ["one", "two"]], ["metadata", [["version", "1"]]]])
        self.assertEqual(body, "# T\n")


if __name__ == "__main__":
    unittest.main()
