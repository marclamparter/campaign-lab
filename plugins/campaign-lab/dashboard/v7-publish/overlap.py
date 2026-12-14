"""Overlap test for the v7 front page: the day-by-day chart must never draw over the Recommendation card.

Opens the project's dashboard/preview.html in headless Chrome for every run in its Run picker (the lab dataset's runs) at each size
in SIZES (and at 400px, fix V8: phone) and compares the chart's bottom edge with the card's top edge. Also puts the page in a frame
that keeps growing to fit it, 40px taller than the page like the claude.ai viewer: the chart must settle
between 150 and 280px and the page height must stop changing. Prints only failures.
Runs after every build (make.py calls check()); tests/test_dashboard_overlap.py runs it as a test.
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

PREVIEW = os.path.join(os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()), "dashboard", "preview.html")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SIZES = [(1440, 900), (1456, 835), (1440, 700), (1000, 900)]  # 1456x835: fix D4 (a laptop Chrome window)
TIMEOUT = 60  # seconds per page load; a hung Chrome is killed and reported as a failure

# Fix D11: from the first visible frame on, nothing may move. Records Chrome's layout-shift entries and the page
# height, chart height and card position every 40 ms once the page is shown (the page-loading class is gone).
WATCH = r"""<script>window.__cls=[];window.__hs=[];try{new PerformanceObserver(function(l){l.getEntries().forEach(function(e){window.__cls.push(+e.value.toFixed(4));});}).observe({type:'layout-shift',buffered:true});}catch(e){}
(function tick(){var b=document.body,m=document.querySelector('.cl-main');if(b&&m&&!m.classList.contains('page-loading')){var tl=document.querySelector('.v6-timeline .v3-tl'),rec=document.querySelector('.v6-rec');window.__hs.push([b.scrollHeight,tl?Math.round(tl.getBoundingClientRect().height):-1,rec?Math.round(rec.getBoundingClientRect().top+window.scrollY):-1]);}setTimeout(tick,40);})();</script>"""

PROBE = r"""<script>setTimeout(function(){
 function box(q){var e=document.querySelector(q);return e&&e.getBoundingClientRect();}
 var tl=box('.v6-timeline .v3-tl'),rec=box('.v6-rec');
 var bottoms=[].slice.call(document.querySelectorAll('.v6-timeline svg')).map(function(e){return e.getBoundingClientRect().bottom;});
 var chart=Math.max.apply(null,[tl?tl.bottom:0].concat(bottoms));
 var p=document.createElement('pre');p.id='cl-overlap';
 var lab=[].slice.call(document.querySelectorAll('[data-draw="v3-options"] svg text')).filter(function(t){return t.textContent.trim();}).map(function(t){return t.getBoundingClientRect();});
 var clash=0;for(var i=0;i<lab.length;i++)for(var j=i+1;j<lab.length;j++){var a=lab[i],b=lab[j];if(a.left<b.right-1&&b.left<a.right-1&&a.top<b.bottom-1&&b.top<a.bottom-1)clash++;}
 var txt=document.body.innerText,mql=(txt.match(/[^\n]{0,40}\bMQLs?\b[^\n]{0,40}/g)||[]).slice(0,5);
 var zero=(txt.match(/[^\n]{0,30}\babout 0\b[^\n]{0,30}/g)||[]).slice(0,3);
 var km=[].slice.call(document.querySelectorAll('[data-draw="v7-metrics"] .v6-cell .k')).map(function(e){return e.textContent.trim();});
 var hs=window.__hs||[],moved=hs.filter(function(r,i){return i&&r.join()!==hs[i-1].join();}).length;
 p.textContent=JSON.stringify({found:!!(tl&&rec),overlap:rec?Math.round(Math.max(0,chart-rec.top)):null,label_clash:clash,mql:mql,km:km,zero:zero,
   shift:(window.__cls||[]).reduce(function(a,v){return a+v;},0),moved:moved,frames:hs.length});
 document.body.appendChild(p);
},4500)</script></body>"""  # after the page shows (fonts, at most about 2 s) and has had time to move


def store(page):
    blob = re.search(r'<script type="application/json" id="cl-preview-data">(.*?)</script>', page, re.S).group(1)
    return json.loads(blob.replace("<\\/", "</"))


def runs(page):
    """Run numbers from the preview's lab dataset (the Run picker's options are drawn from it)."""
    return [r["n"] for r in store(page)["lab"][0]["runs"]]


def awareness_runs(page):
    """Awareness runs whose owner did not choose MQLs as a key metric: their page may never show "MQL" (D7, V165)."""
    return {r.get("cl_run") for r in store(page).get("front") or [] if r.get("goal") == "awareness"
            and not any(re.search(r"\bMQLs?\b", str(k), re.I) for k in r.get("key_metrics") or [])}


def key_metrics(page):
    """V165: run -> the key metrics its owner chose (front data); each needs a cell in the KPI grid."""
    return {r.get("cl_run"): list(r.get("key_metrics") or []) for r in store(page).get("front") or []}


def chrome(cmd, tries=2, timeout=None):
    """Chrome's stdout, or None if it timed out on every try. A hung Chrome is closed with all its helpers and the
    load is tried once more: a stalled browser (e.g. a slow font fetch holding its virtual clock) is a fault of the
    machine running the check, not of the page. A --dump-dom load runs as a tab of this process's one shared Chrome
    (browser.py); CL_CHROME_PER_CHECK=1 starts a Chrome per check as before."""
    import browser
    for _ in range(tries):
        out = browser.dump(cmd, timeout or TIMEOUT)
        if out is False:
            break  # not a --dump-dom load, or shared Chrome switched off: start Chrome below
        if out is not None:
            return out
    else:
        return None
    for _ in range(tries):
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, start_new_session=True)
        try:
            return p.communicate(timeout=timeout or TIMEOUT)[0]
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


PHONE = """<html><body style="margin:0"><iframe id="f" src="%s" style="width:400px;height:800px;border:0"></iframe>
<script>setTimeout(function(){var d=document.getElementById('f').contentDocument,r=function(s){var e=d.querySelector(s);
 if(!e)return null;var b=e.getBoundingClientRect();return [Math.round(b.left),Math.round(b.top),Math.round(b.right),Math.round(b.bottom)]};
 var p=document.createElement('pre');p.id='cl-phone';p.textContent=JSON.stringify({h1:r('.v4-h1'),arch:r('#open-arch'),run:r('#open-howto'),
 rail:r('#rail'),width:d.documentElement.scrollWidth});document.body.appendChild(p)},3500)</script></body></html>"""
GAP = 10  # px: the buttons never touch what is above or below them


def phone(tmp, preview, run):
    """Fix V8: at 400x800 the two buttons are on the first screen, under the title, above the step rail, with clear gaps."""
    path = os.path.join(tmp, "phone-%s.html" % run)
    with open(path, "w", encoding="utf-8") as f:
        f.write(PHONE % ("file://%s?run=%s" % (preview, run)))
    dom = chrome([CHROME, "--headless=new", "--disable-gpu", "--allow-file-access-from-files", "--window-size=500,800",
                  "--virtual-time-budget=8000", "--dump-dom", "file://" + path])
    if dom is None:
        return "run %s at 400px: Chrome timed out after %ds" % (run, TIMEOUT)
    m = re.search(r'<pre id="cl-phone">(.*?)</pre>', dom)
    d = json.loads(m.group(1).replace("&quot;", '"')) if m else {}
    if not all(d.get(k) for k in ("h1", "arch", "run", "rail")):
        return "run %s at 400px: title, buttons or step rail not found" % run
    h1, a, b, rail = d["h1"], d["arch"], d["run"], d["rail"]
    top, bottom = min(a[1], b[1]), max(a[3], b[3])
    if bottom > 800:
        return "run %s at 400px: the buttons are below the first screen (bottom %dpx)" % (run, bottom)
    if top - h1[3] < GAP or rail[1] - bottom < GAP:
        return "run %s at 400px: the buttons are squeezed (%dpx under the title, %dpx above the step rail)" % (run, top - h1[3], rail[1] - bottom)
    if not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1]):
        return "run %s at 400px: the two buttons overlap" % run
    if d["width"] > 400:
        return "run %s at 400px: the page scrolls sideways (%dpx wide)" % (run, d["width"])
    return None


def measure(path, run, w, h, awareness=False, wanted=()):
    """Returns a failure message, or None if the chart stays clear of the card."""
    cmd = [CHROME, "--headless=new", "--disable-gpu", "--window-size=%d,%d" % (w, h),
           "--virtual-time-budget=8000", "--dump-dom", "file://%s?run=%s" % (path, run)]
    dom = chrome(cmd)
    if dom is None:
        return "run %s at %dx%d: Chrome timed out twice after %ds" % (run, w, h, TIMEOUT)
    m = re.search(r'<pre id="cl-overlap">(.*?)</pre>', dom)
    if not m:
        return "run %s at %dx%d: page did not report (no probe output)" % (run, w, h)
    d = json.loads(m.group(1).replace("&quot;", '"'))
    if not d["found"]:
        return "run %s at %dx%d: chart or Recommendation card not found" % (run, w, h)
    if d["overlap"]:
        return "run %s at %dx%d: chart draws %dpx over the Recommendation card" % (run, w, h, d["overlap"])
    if d.get("shift") or d.get("moved"):
        return "run %s at %dx%d: the layout shifts after load (layout shift %s, %s size changes)" % (run, w, h, d.get("shift"), d.get("moved"))
    if not d.get("frames"):
        return "run %s at %dx%d: the page never showed (still page-loading)" % (run, w, h)
    if d.get("label_clash"):
        return "run %s at %dx%d: %d option-chart labels overlap each other" % (run, w, h, d["label_clash"])
    if awareness and d.get("mql"):
        return "run %s at %dx%d: an awareness page shows MQL: %s" % (run, w, h, " | ".join(d["mql"]))
    return None


def guideline(path, run, wanted, w=1440, h=900):
    """V165, V173 (a guideline, not a build check): what the page misses of the run's Setup choices and results: a
    chosen key metric with no cell, or "about 0" where a value is missing. Only the release test calls it, on the
    shipped examples (tests/test_polarise_fixes.py); nothing blocks a run or a build."""
    cmd = [CHROME, "--headless=new", "--disable-gpu", "--window-size=%d,%d" % (w, h),
           "--virtual-time-budget=8000", "--dump-dom", "file://%s?run=%s" % (path, run)]
    dom = chrome(cmd)
    m = re.search(r'<pre id="cl-overlap">(.*?)</pre>', dom or "")
    if not m:
        return ["run %s: page did not report" % run]
    d = json.loads(m.group(1).replace("&quot;", '"'))
    out = ["run %s: key metric chosen but not shown: %s" % (run, k) for k in wanted
           if k.lower() not in {x.lower() for x in d.get("km") or []}]
    return out + ["run %s: the page says \"about 0\": %s" % (run, z) for z in d.get("zero") or []]


def check(preview=PREVIEW):
    """All runs x SIZES; returns the list of failure messages (empty = pass)."""
    page = open(preview, encoding="utf-8").read()
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "overlap.html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(page.replace("<head>", "<head>" + WATCH, 1).replace("</body>", PROBE, 1))
        aw, km = awareness_runs(page), key_metrics(page)
        jobs = [(r, w, h, r in aw, km.get(r) or ()) for (w, h) in SIZES for r in runs(page)]
        with ThreadPoolExecutor(max_workers=4) as pool:
            fails = list(pool.map(lambda j: measure(path, *j), jobs))
            fails += pool.map(lambda r: grow(tmp, os.path.abspath(preview), r), runs(page))
            fails += pool.map(lambda r: phone(tmp, os.path.abspath(preview), r), runs(page))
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
