#!/usr/bin/env python3
"""Build the v7 dashboard's data for the example run and every own run (plain code, standard library only).

Usage:  python3 dashboard/v7-publish/make.py

Runs scripts/build_dashboard.py for each run in RUNS (from the lab map) into build/<n>/, then writes data/<dataset>.json:
every run's rows in one list, each row with a "cl_run" column saying whose it is (the page's Run
picker filters on it; runData in v4.js). Also writes preview.html: index.html with its scripts and
the data inlined and a stand-in for the Data type's `dash` helper (?run=N picks the run). build/,
data/ and preview.html hold company data and stay local (.gitignore).
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
# The runs the page shows (scripts/lab_map.py: schema-2 runs, numbered among all runs): value -> run folder.
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import lab_map  # noqa: E402
RUNS = {r["n"]: r["folder"] for r in lab_map.read_runs(ROOT)}


def main():
    page = open(os.path.join(HERE, "index.html"), encoding="utf-8").read()
    if not RUNS:
        raise SystemExit("no schema-2 runs in runs/ to show")

    runs = {}
    for n, run in RUNS.items():
        out = os.path.join(HERE, "build", n)
        r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build_dashboard.py"),
                            os.path.join(ROOT, run), "--out", out], capture_output=True, text=True)
        if r.returncode:
            raise SystemExit("build_dashboard.py failed for %s:\n%s%s" % (run, r.stdout, r.stderr))
        man = json.load(open(os.path.join(out, "manifest.json"), encoding="utf-8"))
        runs[n] = {f["dataset"]: json.load(open(os.path.join(out, f["path"]), encoding="utf-8"))
                   for f in man["files"] if f["dataset"]}
    names = sorted(next(iter(runs.values())))
    assert all(sorted(d) == names for d in runs.values()), "runs build different datasets"

    os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
    combined = {}
    for name in names:
        rows = []
        for n in RUNS:
            for r in runs[n][name] if isinstance(runs[n][name], list) else [runs[n][name]]:
                assert "cl_run" not in r
                rows.append(dict(r, cl_run=n))
        combined[name] = rows
        with open(os.path.join(HERE, "data", name + ".json"), "w", encoding="utf-8") as f:
            json.dump(rows, f, ensure_ascii=False)
    write_preview(page, combined)
    # The page writes no lab names itself: steps, agents, checkpoints, Setup and metrics come from the lab dataset.
    found = lab_map.hardcoded(lab_map.load(ROOT), HERE)
    if found:
        raise SystemExit("Page check failed: draw these from the lab dataset (scripts/lab_map.py):\n" + "\n".join(found))
    print("%d datasets for runs %s -> data/; preview.html" % (len(names), ", ".join(RUNS)))
    # Overlap test after every build: chart vs Recommendation card, all runs, 1440x900, 1440x700, 1000px.
    sys.path.insert(0, os.path.join(ROOT, "tests"))
    import test_dashboard_overlap as overlap
    if os.path.exists(overlap.CHROME):
        fails = overlap.check(os.path.join(HERE, "preview.html"))
        if fails:
            raise SystemExit("Overlap test failed:\n" + "\n".join(fails))
    else:
        print("Overlap test skipped: Chrome not found")


def write_preview(page, combined):
    """Local preview only: never uploaded."""
    def inline(m):
        return "<script>\n%s\n</script>" % open(os.path.join(HERE, m.group(1)), encoding="utf-8").read() \
            .replace("</script", "<\\/script")
    body = re.sub(r'<script src="([a-z0-9_-]+\.js)"></script>', inline, page)
    blob = json.dumps(combined, ensure_ascii=False).replace("</", "<\\/")
    shim = """<script>
window.dash = (function () {
  // Stand-in for the Data type's dash helper (preview only): data, onData, draw, params, setParams, setLink.
  var store = JSON.parse(document.getElementById('cl-preview-data').textContent);
  var params = { run: new URLSearchParams(location.search).get('run') || '%s' };
  var draws = {}, queued = false;
  function shown(el) { for (var n = el; n; n = n.parentElement) { if (n.hidden) return false; } return true; }
  function run(name) {
    var d = draws[name];
    document.querySelectorAll('[data-draw="' + name + '"]').forEach(function (el) {
      if (!shown(el)) return;
      if (typeof d === 'function') return d(el);
      if (!el.__made) el.__made = d.mount(el);
      d.update(el, el.__made);
    });
  }
  return {
    // Like the Data type: nested values inside rows arrive as JSON text.
    data: function (id) {
      if (!(id in store)) return {status: 'missing', data: []};
      return {status: 'ok', data: store[id].map(function (row) {
        var r = {};
        Object.keys(row).forEach(function (k) { var v = row[k]; r[k] = v !== null && typeof v === 'object' ? JSON.stringify(v) : v; });
        return r;
      })};
    },
    onData: function (fn) { fn(); },
    draw: function (name, fn) {
      if (fn) {
        draws[name] = fn;
        if (!queued) { queued = true; setTimeout(function () { queued = false; Object.keys(draws).forEach(run); }, 0); }
      } else if (draws[name]) { run(name); }
    },
    params: function () { return params; },
    setParams: function (p) { var q = new URLSearchParams(location.search); Object.keys(p).forEach(function (k) { q.set(k, p[k]); }); location.search = q.toString(); },
    setLink: function (name) { history.replaceState(null, '', location.search + '#' + name); },
    preview: true
  };
})();
</script>
"""
    shim = shim.replace("get('run') || '%s'", "get('run') || '%s'" % lab_map.default_run(lab_map.read_runs(ROOT)))  # the newest run, else the example
    doc = ("<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
           "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
           "<title>Campaign Lab v7 preview</title>"
           "<link href=\"https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400;6..72,500"
           "&family=Instrument+Sans:wght@400;500;600&display=swap\" rel=\"stylesheet\">"
           "<style>body{margin:0;background:#FAFBF9}</style></head><body>\n"
           "<script type=\"application/json\" id=\"cl-preview-data\">%s</script>\n%s"
           "<div id=\"dash-root\">\n%s\n</div>\n</body></html>\n" % (blob, shim, body))
    with open(os.path.join(HERE, "preview.html"), "w", encoding="utf-8") as f:
        f.write(doc)


if __name__ == "__main__":
    main()
