#!/usr/bin/env python3
"""Build the published benchmark pages (GitHub Pages, next to the demo), each with a "Download CSV" button (V193).

  docs/benchmarks/index.html + defaults.csv   the plugin's planning defaults (plugins/campaign-lab/reference/
                                              benchmark-defaults.json), one row per metric, US and DACH
  docs/benchmarks/review.html + review.csv    the verified review table (docs/benchmarks/review.json): every row
                                              re-opened and matched to its page, each with its source link

Rebuilt from those two data files on every release (tools/build_demo.py calls it). Standard library only.
"""
import csv
import html
import io
import json
import os

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULTS = os.path.join(REPO, "plugins", "campaign-lab", "reference", "benchmark-defaults.json")
REVIEW = os.path.join(REPO, "docs", "benchmarks", "review.json")
OUT = os.path.join(REPO, "docs", "benchmarks")

STYLE = """
body{margin:0;background:#FAFBF9;color:#1C2B26;font:14px/1.5 "Instrument Sans",system-ui,sans-serif}
main{max-width:1240px;margin:0 auto;padding:32px 28px 56px}
h1{font:400 30px/1.2 Newsreader,Georgia,serif;margin:0 0 6px}
h2{font:500 19px/1.3 Newsreader,Georgia,serif;margin:28px 0 8px}
p.sub{color:#66766F;margin:0 0 16px;max-width:95ch}
nav{display:flex;gap:16px;flex-wrap:wrap;align-items:center;margin:0 0 18px;font-size:13px}
nav a{color:#2E6B57}
a.dl{display:inline-block;font-weight:600;color:#fff;background:#2E6B57;border-radius:8px;padding:6px 14px;text-decoration:none}
a.dl:focus-visible,nav a:focus-visible{outline:2px solid #2E6B57;outline-offset:2px}
.wrap{overflow-x:auto;background:#fff;border:1px solid #DDE3DC;border-radius:10px}
table{border-collapse:collapse;width:100%;font-size:12.5px}
th{text-align:left;font-size:11.5px;font-weight:600;color:#66766F;padding:8px 10px;border-bottom:1px solid #DDE3DC;background:#F2F5F1;position:sticky;top:0}
td{padding:7px 10px;border-bottom:1px solid #E6EBE5;vertical-align:top}
tr.grp td{background:#F7F9F6;font-weight:600}
.weak{display:inline-block;font-size:11px;font-weight:600;color:#A3611A;border:1px solid #E3C9A6;border-radius:99px;padding:0 6px;margin-left:4px}
.gap{color:#66766F;font-style:italic}
.tier{font-weight:600}
"""


def page(title, sub, nav, body):
    return ("<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
            "<title>%s</title><style>%s</style></head><body><main><h1>%s</h1><p class=\"sub\">%s</p><nav>%s</nav>%s</main></body></html>\n"
            % (html.escape(title), STYLE, html.escape(title), sub, nav, body))


def to_csv(header, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    return buf.getvalue()


def esc(x):
    return html.escape(str(x if x is not None else ""))


def cell(r):
    if r.get("gap"):
        return '<span class="gap">%s</span>' % esc(r["default"])
    return esc(r["default"]) + ('<span class="weak">weak</span>' if r.get("weak") else "")


def named(x):
    n = x.get("sources_named") or 0
    return esc(x["tier_source"]) + ("" if x.get("gap") or not n else ' <span class="gap">(%d source%s)</span>' % (n, "" if n == 1 else "s"))


def defaults_page(d):
    header = ["Group", "Metric", "US default", "US range", "US tier and source", "US sources named", "US weak",
              "DACH default", "DACH range", "DACH tier and source", "DACH sources named", "DACH weak"]
    rows, body, group = [], [], None
    for r in d["rows"]:
        if r["group"] != group:
            group = r["group"]
            body.append('<tr class="grp"><td colspan="7">%s</td></tr>' % esc(group))
        us, de = r["us"], r["dach"]
        body.append("<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % (
            esc(r["metric"]), cell(us), esc(us["range"]), named(us), cell(de), esc(de["range"]), named(de)))
        rows.append([r["group"], r["metric"], us["default"], us["range"], us["tier_source"], us["sources_named"], "yes" if us["weak"] else "no",
                     de["default"], de["range"], de["tier_source"], de["sources_named"], "yes" if de["weak"] else "no"])
    table = ('<div class="wrap"><table><thead><tr><th>Metric</th><th>US default</th><th>US range</th><th>US tier, source</th>'
             '<th>DACH default</th><th>DACH range</th><th>DACH tier, source</th></tr></thead><tbody>%s</tbody></table></div>' % "".join(body))
    sub = ("One planning default per key metric, US and DACH, that Campaign Lab runs start from; a run's own research always wins. "
           "Tier: A survey with a sample, B CRM-based, C platform or rate card, D vendor. <b>Weak</b> marks a D or W figure: shown, never "
           "stated as fact, and planned with a wide range. GAP: no usable figure. Checked %s." % esc(d.get("checked")))
    nav = ('<a class="dl" href="defaults.csv" download>Download CSV</a><a href="review.html">Full verified review table</a>'
           '<a href="../demo/">Campaign Lab demo</a>')
    return page("Campaign Lab planning defaults", sub, nav, table), to_csv(header, rows)


def review_page(d):
    header = ["Section", "Metric", "Value", "Segment", "Source", "URL", "Date", "Strength", "Verified"]
    rows, body, sect = [], [], None
    for r in d["rows"]:
        if r["section"] != sect:
            sect = r["section"]
            body.append('<tr class="grp"><td colspan="7">%s</td></tr>' % esc(sect))
        weak = '<span class="weak">weak</span>' if "W" in str(r["strength"]).split() or str(r["strength"]).strip().startswith("D") else ""
        body.append('<tr><td>%s</td><td>%s</td><td>%s</td><td><a href="%s" rel="noopener" target="_blank">%s</a></td><td>%s</td>'
                    '<td><span class="tier">%s</span>%s</td><td>%s</td></tr>' % (
                        esc(r["metric"]), esc(r["value"]), esc(r["segment"]), esc(r["url"]), esc(r["source"]), esc(r["date"]),
                        esc(r["strength"]), weak, esc(r["verified"])))
        rows.append([r["section"], r["metric"], r["value"], r["segment"], r["source"], r["url"], r["date"], r["strength"], r["verified"]])
    table = ('<div class="wrap"><table><thead><tr><th>Metric</th><th>Value</th><th>Segment</th><th>Source</th><th>Date</th>'
             '<th>Strength</th><th>Verified</th></tr></thead><tbody>%s</tbody></table></div>' % "".join(body))
    sub = ("Every benchmark row that was re-opened on %s and matched its page (<i>yes</i>) or was corrected to match it (<i>fixed</i>), "
           "%d rows, each with its source link. Rows that could not be re-opened, were withdrawn or blocked are left out. Never read by "
           "a run: runs start from the planning defaults." % (esc(d.get("checked")), len(d["rows"])))
    nav = ('<a class="dl" href="review.csv" download>Download CSV</a><a href="index.html">Planning defaults</a>'
           '<a href="../demo/">Campaign Lab demo</a>')
    return page("Campaign Lab benchmarks: verified review table", sub, nav, table), to_csv(header, rows)


def build():
    os.makedirs(OUT, exist_ok=True)
    d = json.load(open(DEFAULTS, encoding="utf-8"))
    rv = json.load(open(REVIEW, encoding="utf-8"))
    rv["rows"] = [r for r in rv["rows"] if r.get("verified") in ("yes", "fixed") and str(r.get("url") or "").startswith("http")]
    written = {}
    for name, (h, c) in (("index", defaults_page(d)), ("review", review_page(rv))):
        written[name + ".html"] = h
        written[("defaults" if name == "index" else "review") + ".csv"] = c
    for f, text in written.items():
        with open(os.path.join(OUT, f), "w", encoding="utf-8") as fh:
            fh.write(text)
    return written


if __name__ == "__main__":
    w = build()
    print("docs/benchmarks/: %s rebuilt" % ", ".join(sorted(w)))
