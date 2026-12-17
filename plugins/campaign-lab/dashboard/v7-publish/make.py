#!/usr/bin/env python3
"""Build the v7 dashboard's data for the example run and every own run (plain code, standard library only).

Usage:  cl-dashboard          (in a Campaign Lab project; writes to <project>/dashboard/)

Runs scripts/build_dashboard.py for each run in the project's runs/ (from the lab map) into build/<n>/, then writes data/<dataset>.json:
every run's rows in one list, each row with a "cl_run" column saying whose it is (the page's Run
picker filters on it; runData in v4.js). Also writes preview.html: index.html with its scripts and
the data inlined and a stand-in for the Data type's `dash` helper (?run=N picks the run). All of it goes
to the project's dashboard/ folder (company data: git-ignored there), never into the plugin.
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))  # the plugin
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, HERE)
import lab_map  # noqa: E402
import build_dashboard  # noqa: E402
import paths  # noqa: E402
PROJECT = paths.project()
OUT = os.path.join(PROJECT, "dashboard")
# The runs the page shows (scripts/lab_map.py: schema-2 runs, numbered among all runs): value -> run folder.
RUNS = {r["n"]: r["folder"] for r in lab_map.read_runs(PROJECT)}


OPENED = "Your dashboard is open in your browser."


def open_page(path):
    """V163: the page in the default browser (macOS open, Linux xdg-open, Windows start); False when that fails."""
    cmd = {"darwin": ["open", path], "win32": ["cmd", "/c", "start", "", path]}.get(sys.platform, ["xdg-open", path])
    try:
        return subprocess.run(cmd, capture_output=True, timeout=20).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def open_lines(path):
    """The wrap-up's lines (pasted as printed, V156): the clickable link, and the one line when the browser opened."""
    link = "file://" + os.path.abspath(path)
    return ["Dashboard: " + link] + ([OPENED] if open_page(path) else [])


def fail(reason, built=True):
    """V165: a failed build or check never fails silently: the reason, and the page's path (built or not), then exit 1.
    With --open a built page still opens, so the owner can look at it."""
    page = os.path.join(OUT, "preview.html")
    lines = ["Dashboard check failed: " + reason.rstrip()]
    if built and os.path.exists(page):
        lines += ["The page was built anyway: file://" + os.path.abspath(page)]
        if "--open" in sys.argv[1:]:
            lines += open_lines(page)[1:]
    else:
        lines += ["No page was built for this check. The folder it writes to: " + OUT]
    print("\n".join(lines), flush=True)
    raise SystemExit(1)


def main():
    page = open(os.path.join(HERE, "index.html"), encoding="utf-8").read()
    if not RUNS:
        fail("no schema-2 runs in %s to show (run /campaign-lab:setup for the example)" % os.path.join(PROJECT, "runs"), built=False)

    runs = {}
    for n, run in RUNS.items():
        out = os.path.join(OUT, "build", n)
        r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "build_dashboard.py"),
                            os.path.join(PROJECT, run), "--out", out], capture_output=True, text=True,
                           env=dict(os.environ, CLAUDE_PROJECT_DIR=PROJECT))
        if r.returncode:
            fail("build_dashboard.py failed for %s:\n%s%s" % (run, r.stdout[-3000:], r.stderr[-3000:]), built=False)
        man = json.load(open(os.path.join(out, "manifest.json"), encoding="utf-8"))
        runs[n] = {f["dataset"]: json.load(open(os.path.join(out, f["path"]), encoding="utf-8"))
                   for f in man["files"] if f["dataset"]}
    names = sorted(next(iter(runs.values())))
    odd = [n for n, d in runs.items() if sorted(d) != names]
    if odd:
        fail("runs build different datasets: %s" % ", ".join(odd), built=False)

    os.makedirs(os.path.join(OUT, "data"), exist_ok=True)
    combined = {}
    for name in names:
        rows = []
        for n in RUNS:
            for r in runs[n][name] if isinstance(runs[n][name], list) else [runs[n][name]]:
                assert "cl_run" not in r
                rows.append(dict(r, cl_run=n))
        combined[name] = rows
        with open(os.path.join(OUT, "data", name + ".json"), "w", encoding="utf-8") as f:
            json.dump(rows, f, ensure_ascii=False)
    write_preview(page, combined)
    # The page writes no lab names itself: steps, agents, checkpoints, Setup and metrics come from the lab dataset.
    found = lab_map.hardcoded(lab_map.load(ROOT), HERE)
    if found:
        fail("page check: draw these from the lab dataset (scripts/lab_map.py):\n" + "\n".join(found))
    print("%d datasets for runs %s -> %s" % (len(names), ", ".join(RUNS), os.path.join(OUT, "preview.html")))
    # Overlap test after every build: chart vs Recommendation card, all runs, 1440x900, 1440x700, 1000px.
    import overlap
    if os.environ.get("CL_SKIP_LAYOUT_CHECKS"):  # tests that measure the page themselves; never for a real build
        print("Overlap test skipped: CL_SKIP_LAYOUT_CHECKS is set")
    elif os.path.exists(overlap.CHROME):
        fails = overlap.check(os.path.join(OUT, "preview.html"))
        if fails:
            fail("overlap test:\n" + "\n".join(fails))
    else:
        print("Overlap test skipped: Chrome not found")
    if "--open" in sys.argv[1:]:  # V163: the wrap-up opens it
        print("\n".join(open_lines(os.path.join(OUT, "preview.html"))))
        import owner_loop  # V192: off unless the project holds the owner's setting; one line, never a stop
        newest = RUNS.get(lab_map.default_run([{"n": n} for n in RUNS if not str(n).startswith("example")])) if RUNS else None
        line = owner_loop.run(PROJECT, os.path.join(PROJECT, newest)) if newest else None
        if line:
            print(line)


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
    shim = shim.replace("get('run') || '%s'", "get('run') || '%s'" % lab_map.default_run(lab_map.read_runs(PROJECT)))  # the newest run, else the example
    doc = ("<!doctype html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
           "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
           "<title>Campaign Lab v7 preview</title>"
           "<style>%s\nbody{margin:0;background:#FAFBF9}</style></head><body>\n"
           "<script type=\"application/json\" id=\"cl-preview-data\">%s</script>\n%s"
           "<div id=\"dash-root\">\n%s\n</div>\n</body></html>\n" % (build_dashboard.font_faces(), blob, shim, body))
    with open(os.path.join(OUT, "preview.html"), "w", encoding="utf-8") as f:
        f.write(doc)


if __name__ == "__main__":
    main()
