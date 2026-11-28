"""Overlap test for the v7 front page: the day-by-day chart must never draw over the Recommendation card.

Opens dashboard/v7-publish/preview.html in headless Chrome for every run in its Run picker (the lab dataset's runs) at each size
in SIZES and compares the chart's bottom edge with the card's top edge. Also puts the page in a frame
that keeps growing to fit it, 40px taller than the page like the claude.ai viewer: the chart must settle
between 150 and 280px and the page height must stop changing. Prints only failures.
Runs after every build (make.py calls check()); also: python3 -m unittest tests.test_dashboard_overlap
Skipped when preview.html or Chrome is missing.
"""
import json
import os
import signal
import re
import subprocess
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREVIEW = os.path.join(ROOT, "dashboard", "v7-publish", "preview.html")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SIZES = [(1440, 900), (1440, 700), (1000, 900)]
TIMEOUT = 60  # seconds per page load; a hung Chrome is killed and reported as a failure

PROBE = r"""<script>setTimeout(function(){
 function box(q){var e=document.querySelector(q);return e&&e.getBoundingClientRect();}
 var tl=box('.v6-timeline .v3-tl'),rec=box('.v6-rec');
 var bottoms=[].slice.call(document.querySelectorAll('.v6-timeline svg')).map(function(e){return e.getBoundingClientRect().bottom;});
 var chart=Math.max.apply(null,[tl?tl.bottom:0].concat(bottoms));
 var p=document.createElement('pre');p.id='cl-overlap';
 p.textContent=JSON.stringify({found:!!(tl&&rec),overlap:rec?Math.round(Math.max(0,chart-rec.top)):null});
 document.body.appendChild(p);
},1500)</script></body>"""


def runs(page):
    """Run numbers from the preview's lab dataset (the Run picker's options are drawn from it)."""
    blob = re.search(r'<script type="application/json" id="cl-preview-data">(.*?)</script>', page, re.S).group(1)
    lab = json.loads(blob.replace("<\\/", "</"))["lab"][0]
    return [r["n"] for r in lab["runs"]]


def chrome(cmd):
    """Chrome's stdout, or None on timeout; a hung Chrome is closed with all its helpers."""
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, start_new_session=True)
    try:
        return p.communicate(timeout=TIMEOUT)[0]
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL)
        p.communicate()
        return None


GROW = """<html><body style="margin:0"><iframe id="f" src="%s" style="width:1440px;height:700px;border:0"></iframe>
<script>var f=document.getElementById('f'),hs=[];f.onload=function(){var n=0,t=setInterval(function(){
 var d=f.contentDocument;if(!d){hs.push(null);}else{
 f.style.height=(d.body.scrollHeight+40)+'px';var e=d.querySelector('.v6-timeline .v3-tl');
 hs.push([e?Math.round(e.getBoundingClientRect().height):-1,d.body.scrollHeight]);}
 if(++n>=30){clearInterval(t);var p=document.createElement('pre');p.id='cl-grow';p.textContent=JSON.stringify(hs);document.body.appendChild(p);}
},150);};</script></body></html>"""


def grow(tmp, preview, run):
    """Growing frame: returns a failure message, or None if chart and page heights settle."""
    path = os.path.join(tmp, "grow-%s.html" % run)
    with open(path, "w", encoding="utf-8") as f:
        f.write(GROW % ("file://%s?run=%s" % (preview, run)))
    dom = chrome([CHROME, "--headless=new", "--disable-gpu", "--allow-file-access-from-files", "--window-size=1440,700",
                  "--virtual-time-budget=10000", "--dump-dom", "file://" + path])
    if dom is None:
        return "run %s in a growing frame: Chrome timed out after %ds" % (run, TIMEOUT)
    m = re.search(r'<pre id="cl-grow">(.*?)</pre>', dom)
    hs = json.loads(m.group(1)) if m else []
    if not hs or None in hs:
        return "run %s in a growing frame: could not read the framed page" % run
    tail = hs[-10:]  # last 1.5 s
    chart, page = [c for c, _ in tail], [p for _, p in tail]
    if len(set(chart)) > 1 or len(set(page)) > 1:
        return "run %s in a growing frame: still growing, chart %d->%dpx, page %d->%dpx" % (run, chart[0], chart[-1], page[0], page[-1])
    if not 150 <= chart[-1] <= 280:
        return "run %s in a growing frame: chart settled at %dpx, outside 150-280px" % (run, chart[-1])
    return None


def measure(path, run, w, h):
    """Returns a failure message, or None if the chart stays clear of the card."""
    cmd = [CHROME, "--headless=new", "--disable-gpu", "--window-size=%d,%d" % (w, h),
           "--virtual-time-budget=5000", "--dump-dom", "file://%s?run=%s" % (path, run)]
    dom = chrome(cmd)
    if dom is None:
        return "run %s at %dx%d: Chrome timed out after %ds" % (run, w, h, TIMEOUT)
    m = re.search(r'<pre id="cl-overlap">(.*?)</pre>', dom)
    if not m:
        return "run %s at %dx%d: page did not report (no probe output)" % (run, w, h)
    d = json.loads(m.group(1).replace("&quot;", '"'))
    if not d["found"]:
        return "run %s at %dx%d: chart or Recommendation card not found" % (run, w, h)
    if d["overlap"]:
        return "run %s at %dx%d: chart draws %dpx over the Recommendation card" % (run, w, h, d["overlap"])
    return None


def check(preview=PREVIEW):
    """All runs x SIZES; returns the list of failure messages (empty = pass)."""
    page = open(preview, encoding="utf-8").read()
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "overlap.html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(page.replace("</body>", PROBE, 1))
        jobs = [(r, w, h) for (w, h) in SIZES for r in runs(page)]
        with ThreadPoolExecutor(max_workers=4) as pool:
            fails = list(pool.map(lambda j: measure(path, *j), jobs))
            fails += pool.map(lambda r: grow(tmp, os.path.abspath(preview), r), runs(page))
        return [m for m in fails if m]


@unittest.skipUnless(os.path.exists(PREVIEW) and os.path.exists(CHROME), "needs preview.html (make.py) and Chrome")
class Overlap(unittest.TestCase):
    def test_runs_picker_parses(self):
        self.assertTrue(runs(open(PREVIEW, encoding="utf-8").read()))

    def test_no_overlap(self):
        fails = check()
        self.assertEqual(fails, [], "\n".join(fails))


if __name__ == "__main__":
    fails = check()
    print("\n".join(fails) if fails else "overlap test: OK")
    raise SystemExit(1 if fails else 0)
