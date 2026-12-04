#!/usr/bin/env python3
"""A step's readable report, made from its summary JSON and its evidence file (plain code, standard library only).

From plugin 1.2.0-dev.4 on, agents write only NN-step.json and NN-step.evidence.json; this makes the Markdown report
people read (the dashboard's reports/<step>.md and the step pop-up's Full report). Worded by rules.md W1/W2
(scripts/wording.py): the word MISSING never shows.

Usage:  python3 scripts/render.py runs/<run> <step>     prints the report (for the coordinator to read)
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wording  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the plugin
TITLE_KEYS = ("name", "title", "option", "channel", "segment", "site", "id", "label", "metric", "step")
INLINE_MAX = 300


def words(key):
    """'why_same_buyer' -> 'Why same buyer'."""
    t = re.sub(r"[_-]+", " ", str(key)).strip()
    return t[:1].upper() + t[1:]


def scalar(v):
    return v is None or isinstance(v, (str, int, float, bool))


def show(v):
    if v is None:
        return "not given"
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, float):
        return ("%.2f" % v).rstrip("0").rstrip(".")
    if isinstance(v, int):
        return "{:,}".format(v) if abs(v) >= 10000 else str(v)
    return str(v).replace("\n", " ").replace("|", "/")


def inline(v):
    """Any value as one short line of text, never JSON."""
    if scalar(v):
        t = show(v)
    elif isinstance(v, dict):
        if set(v) >= {"low", "high"}:  # a range
            t = "%s–%s" % (show(v["low"]), show(v["high"]))
        else:
            t = "; ".join("%s: %s" % (words(k).lower(), inline(x)) for k, x in v.items() if x not in (None, "", [], {}))
    else:
        t = ", ".join(inline(x) for x in v)
    return t if len(t) <= INLINE_MAX else t[:INLINE_MAX - 1].rstrip() + "…"


def flat(v):
    """A value that fits one table cell: a scalar, a list of scalars or a range."""
    return scalar(v) or (isinstance(v, list) and all(scalar(y) for y in v)) or (isinstance(v, dict) and set(v) <= {"low", "high"})


def title_of(d):
    for k in TITLE_KEYS:
        if scalar(d.get(k)) and d.get(k) not in (None, ""):
            return k, show(d[k])
    return None, None


def block(v, depth=0):
    """A data value as Markdown lines: bullets, sub-bullets and small tables."""
    pad = "  " * depth
    if scalar(v):
        return [pad + show(v)]
    if isinstance(v, dict):
        out = []
        for k, x in v.items():
            if x in (None, "", [], {}):
                continue
            if scalar(x) or depth >= 1 or (isinstance(x, list) and all(scalar(i) for i in x)) or len(inline(x)) < 120:
                out.append("%s- **%s:** %s" % (pad, words(k), inline(x)))
            else:
                out.append("%s- **%s:**" % (pad, words(k)))
                out += block(x, depth + 1)
        return out
    if all(scalar(i) for i in v):
        return ["%s- %s" % (pad, show(i)) for i in v]
    dicts = [i for i in v if isinstance(i, dict)]
    cols = []
    for d in dicts:
        cols += [k for k in d if k not in cols]
    if depth == 0 and len(dicts) == len(v) and len(cols) <= 6 and all(flat(x) for d in dicts for x in d.values()):
        rows = ["| %s |" % " | ".join(words(c) for c in cols), "|%s|" % "|".join("---" for _ in cols)]
        rows += ["| %s |" % " | ".join(inline(d.get(c)) if d.get(c) is not None else "" for c in cols) for d in dicts]
        return rows
    out = []
    for i in v:
        if not isinstance(i, dict):
            out.append("%s- %s" % (pad, inline(i)))
            continue
        k, t = title_of(i)
        out.append("%s- **%s**" % (pad, t) if t else "%s- Item" % pad)
        out += ["%s  - **%s:** %s" % (pad, words(a), inline(b)) for a, b in i.items()
                if a != k and b not in (None, "", [], {})]
    return out


def quotes(f):
    out = []
    for e in f.get("evidence") or []:
        q = e.get("quote")
        who = e.get("quote_by") if e.get("quote_by") not in (None, "none") else None
        line = "  - [%s]" % e.get("source") if e.get("source") else "  -"
        if q:
            line += ' "%s"' % q + (" (%s)" % who if who else "")
        if e.get("snippet_unverified"):
            line += " (search snippet, not checked on the page)"
        out.append(line)
    if f.get("upstream"):
        out.append("  - Builds on: %s" % ", ".join(f["upstream"]))
    return out


def finding_lines(f):
    head = "- **%s** %s" % (f.get("id"), f.get("text") or "")
    if f.get("label"):
        head += " _(%s)_" % f["label"]
    return [head] + quotes(f)


def render_step(doc, evidence=None, rows=None):
    """The readable Markdown report of a step, from its JSON (doc) and its evidence file (evidence, may be None)."""
    doc, evidence = doc or {}, evidence or {}
    if rows is None:
        rows = wording.load_rows(ROOT)
    step = doc.get("step") or "step"
    out = ["# %s" % step, ""]
    meta = [("Step", step), ("Agent", doc.get("agent")), ("Date", (doc.get("written") or "")[:10] or None),
            ("Status", doc.get("status")), ("Mode", doc.get("mode"))]
    out += ["- **%s:** %s" % (k, v) for k, v in meta if v]
    if doc.get("headline"):
        out += ["", "**%s**" % doc["headline"]]

    if doc.get("summary"):
        out += ["", "## Summary", ""] + ["- %s" % inline(s) for s in doc["summary"]]

    ev = {f.get("id"): f for f in evidence.get("findings") or [] if isinstance(f, dict)}
    keys = [k for k in doc.get("key_findings") or [] if isinstance(k, dict)]
    if keys:
        out += ["", "## Key findings", ""]
        for k in keys:
            out += finding_lines(dict(ev.get(k.get("id")) or {}, **{x: y for x, y in k.items() if y}))
    rest = [f for fid, f in ev.items() if fid not in {k.get("id") for k in keys}]
    if rest:
        out += ["", "## More findings"]
        sections = []
        for f in rest:
            if f.get("section") not in sections:
                sections.append(f.get("section"))
        for s in sections:
            out += ["", "### %s" % s if s else "### Other", ""]
            for f in rest:
                if f.get("section") == s:
                    out += finding_lines(f)

    kn = doc.get("key_numbers") or {}
    if kn:
        out += ["", "## Key numbers", "", "| Number | Value | Type | Source |", "|---|---|---|---|"]
        for name, n in kn.items():
            if isinstance(n, dict):
                val = inline({"low": n["low"], "high": n["high"]}) if "low" in n and "high" in n else show(n.get("value"))
                val += (" " + show(n["unit"])) if n.get("unit") else ""
                out.append("| %s | %s | %s | %s |" % (words(name), val, show(n.get("type") or ""), show(n.get("source") or "")))
            else:
                out.append("| %s | %s |  |  |" % (words(name), inline(n)))

    decs = doc.get("decisions") or []
    if decs:
        out += ["", "## Decisions", ""]
        for d in decs:
            if not isinstance(d, dict):
                out.append("- %s" % inline(d))
                continue
            out.append("- **%s** %s" % (d.get("id") or "", d.get("decision") or ""))
            if d.get("why"):
                out.append("  - Why: %s" % d["why"])
            if d.get("based_on"):
                out.append("  - Based on: %s" % ", ".join(map(str, d["based_on"])))
            if d.get("alternatives"):
                out.append("  - Alternatives: %s" % inline(d["alternatives"]))

    data = doc.get("data") or {}
    if isinstance(data, dict) and data:
        out += ["", "## Details"]
        for k, v in data.items():
            if v in (None, "", [], {}):
                continue
            out += ["", "### %s" % words(k), ""] + block(v)

    if doc.get("gaps"):
        out += ["", "## Gaps", ""] + ["- %s" % inline(g) for g in doc["gaps"]]

    srcs = [s for s in doc.get("sources") or [] if isinstance(s, dict)]
    if srcs:
        out += ["", "## Sources", ""]
        for i, s in enumerate(srcs, 1):
            parts = ["[%s] %s" % (s.get("id"), s.get("title") or "untitled")]
            if s.get("url"):
                parts.append(s["url"])
            elif s.get("internal"):
                parts.append("earlier internal run")
            parts.append("published %s" % (s.get("published") or "undated"))
            if s.get("accessed"):
                parts.append("accessed %s" % s["accessed"])
            out.append("%d. %s" % (i, ", ".join(parts)))
    text = wording.reword("\n".join(out) + "\n", rows)
    # a reworded gap at the start of a bullet starts with a capital
    return re.sub(r"(?m)^(\s*- )(could not be read|public data only|not found)", lambda m: m.group(1) + m.group(2).capitalize(), text)


def load_step(run, step):
    """(doc, evidence) of <run>/<step>.json and its evidence file (None where a file is absent)."""
    doc = json.load(open(os.path.join(run, step + ".json"), encoding="utf-8"))
    ev = os.path.join(run, os.path.basename(doc.get("evidence") or step + ".evidence.json"))
    return doc, (json.load(open(ev, encoding="utf-8")) if os.path.exists(ev) else None)


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2:
        print(__doc__.strip().splitlines()[-1])
        return 2
    run, step = argv[0], argv[1].replace(".json", "")
    try:
        doc, ev = load_step(run, step)
    except (OSError, ValueError) as e:
        print("render: cannot read %s/%s.json (%s)" % (run, step, e))
        return 1
    sys.stdout.write(render_step(doc, ev))
    return 0


if __name__ == "__main__":
    sys.exit(main())
