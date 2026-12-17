#!/usr/bin/env python3
"""Build the dashboard data files for one Campaign Lab run (plain code, standard library only).

Usage:
    python3 scripts/build_dashboard.py runs/<run> [--out DIR]

Reads the run's state.json, every NN-*.json summary, NN-*.evidence.json (schema 2), the markdown
reports, raw/08-sim-*.json (only where the summary lacks a value) and messages.json if present.
Writes normalised datasets to <run>/dashboard/ (or --out):

    front.json (the front page: header, KPI band, confirm list, final recommendation),
    rail.json (the eight steps of the front page's rail and their pop-ups), front_sens.json
    (top 3 assumptions), market_cpm.json (cost per MQL by channel from research), faq.json (the
    FAQ box under the final recommendation: one row per answer line, each naming the run files it
    came from; question 6 maps gaps to sources via reference/data-sources.md),
    story.json (the six story cards in the lab), competitors.json (proxy activity),
    run.json, steps.json, step_view.json, findings.json, sources.json, evidence.json,
    checkpoints.json, recommendation.json, sim_meta.json, sim_options.json,
    sim_sensitivity.json, sim_breakeven.json, sim_sweep.json, reports.json (report texts as
    rows), v3_options.json, v3_daily.json, v3_calendar.json (the v7 front page's options chart and
    day-by-day timeline), build_check.json, reports/<step>.md (plain copies), manifest.json

Every list dataset's rows carry a unique "key" (the dashboard finds table rows by it); datasets
with one record are one-row lists, since a record's fields cannot be marked.

Rules (dashboard-plan.md 1.2, dashboard-step1-proposal.md C10):
- Never invent a value. A value the files do not hold is null, and the object it sits in lists
  the field under "missing" with the reason. The template shows such fields as MISSING.
- A value worked out from other fields or other files is listed under "derived" with how.
- Old runs (no "schema" key) are read as schema 1 and never rewritten.
- The build validates as it reads (CLAUDE.md, Testing: code checks). Errors and warnings go to
  manifest.json; the exit code is 1 if there is any error, else 0.

The local preview (preview.html) is written by cl-dashboard (dashboard/v7-publish/make.py), from the one page.
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from datetime import datetime, timedelta, timezone

VERSION = "1.0"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the plugin

# The lab's shape (scripts/lab_map.py: agent files, the lab map in the campaign-lab skill, CLAUDE.md,
# playbook.md). Workflow cards: one per step, sub-steps with their own files inside, checkpoints as
# markers after a card or between parts. Step files the build expects (the coordinator-owned inputs
# merge has its file in raw/). Agent per step, used only when the step file lacks "agent".
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lab_map  # noqa: E402
import wording  # noqa: E402
import render  # noqa: E402
import timing  # noqa: E402
import check_step  # noqa: E402
import connect  # noqa: E402  (reads secrets.local.env only for the key scan; never prints a value)
LAB = lab_map.load()
CARDS, STEP_FILES, AGENTS = LAB["cards"], LAB["step_files"], LAB["agent_of"]

SCHEMA1 = "schema-1"
REF_RE = re.compile(r"\[((?:[A-Za-z]{1,3}\d+[a-z]?)(?:\s*,\s*[A-Za-z]{1,3}\d+[a-z]?)*)\]")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
LEGACY_COMPANY_RE = re.compile(r"^brand/([a-z0-9][a-z0-9-]*)-(brand|inputs)\.md$")
SPLIT_SHOWING_RE = re.compile(r"\s+\|\s+(?=(?:Second|Third|Fourth|Fifth) showing\b)")


# ---------------------------------------------------------------- helpers

class Build:
    """Collects errors, warnings and missing fields while the run is read."""

    def __init__(self, run_dir):
        self.run_dir = os.path.abspath(run_dir)
        self.project = os.path.dirname(os.path.dirname(self.run_dir))
        self.run_name = os.path.basename(self.run_dir)
        self.company = None
        self.errors = []
        self.warnings = []
        self.rendered = {}  # step -> report made by scripts/render.py (a step with no .md)

    def error(self, where, text):
        self.errors.append({"where": where, "text": text})

    def warn(self, where, text):
        self.warnings.append({"where": where, "text": text})

    def path(self, *parts):
        return os.path.join(self.run_dir, *parts)

    def load_json(self, rel, required=False):
        p = self.path(rel)
        if not os.path.exists(p):
            if required:
                self.error(rel, "file missing")
            return None
        try:
            with open(p, encoding="utf-8") as f:
                return json.load(f)
        except (ValueError, OSError) as e:
            self.error(rel, "not valid JSON: %s" % e)
            return None

    def read_text(self, p):
        try:
            with open(p, encoding="utf-8") as f:
                return f.read()
        except OSError:
            return None


def missing(obj, field, reason):
    obj.setdefault("missing", {})[field] = reason
    if field not in obj:
        obj[field] = None
    return obj


def missing3(obj, prefix, reason, mark=None):
    """A P10/P50/P90 triple that is not there: each flattened column is listed missing (or, with
    mark=absent, as not applicable)."""
    for q in ("p10", "p50", "p90"):
        (mark or missing)(obj, "%s_%s" % (prefix, q), reason)
    return obj


def derived(obj, field, how):
    obj.setdefault("derived", {})[field] = how
    return obj


def absent(obj, field, reason):
    """A feature that does not exist yet for this run (no messages.json, a field added in a later
    schema, reach in a growth run). Not a gap: the page shows "none", not MISSING, and it is not
    counted as missing (dashboard-plan.md 1.4, noise rule)."""
    obj.setdefault("absent", {})[field] = reason
    if field not in obj:
        obj[field] = None
    return obj


def pct(x):
    return None if x is None else round(float(x), 4)


def triple(d):
    """{p10, p50, p90} or None; accepts {low, typical, high} as written by schema-1 media plans."""
    if not isinstance(d, dict):
        return None
    if "p50" in d:
        return {"p10": d.get("p10"), "p50": d.get("p50"), "p90": d.get("p90")}
    if "typical" in d:
        return {"p10": d.get("low"), "p50": d.get("typical"), "p90": d.get("high")}
    return None


def flat3(row, prefix, d):
    t = triple(d)
    for q in ("p10", "p50", "p90"):
        row["%s_%s" % (prefix, q)] = None if t is None else t.get(q)
    return t is not None


def schema_of(doc):
    return (doc or {}).get("schema") or SCHEMA1


def is_schema2(doc):
    return schema_of(doc).startswith("campaign-lab/step@2")


def safe_url(u):
    return isinstance(u, str) and (u.startswith("https://") or u.startswith("http://"))


def option_number(label):
    m = re.match(r"\s*Option\s+(\d+)", label or "")
    return int(m.group(1)) if m else None


# ---------------------------------------------------------------- state

def read_state(b):
    st = b.load_json("state.json", required=True) or {}
    # The budget choice names its option as "option" (the skill's shape); "id" is read the same way.
    bc = st.get("budget_choice")
    if isinstance(bc, dict) and bc and not bc.get("option"):
        if bc.get("id"):
            st["budget_choice"] = dict(bc, option=bc["id"])
        else:
            b.warn("state.json", "budget_choice has neither \"option\" nor \"id\": the chosen option is unknown")
    schema = st.get("schema") or SCHEMA1
    run = {"run": st.get("run") or "runs/%s" % b.run_name, "name": st.get("name") or b.run_name,
           "state_schema": schema, "started": st.get("started"), "updated": st.get("updated"),
           "status": st.get("status"), "effort": st.get("effort"),
           "effort_reason": st.get("effort_reason"), "focus": st.get("focus"),
           "reused": st.get("reused"), "verify_rounds": st.get("verify_rounds")}
    for f in ("started", "updated", "status", "effort", "effort_reason", "focus"):
        if run[f] is None:
            missing(run, f, "not in state.json")
    if st.get("company"):
        run["company"], run["product"] = st["company"], st.get("product")
        if run["product"] is None:
            missing(run, "product", "not in state.json")
    else:
        # Written before company folders: the brand auditor's old path names the company.
        brand = ((b.load_json("05-brand.json") or {}).get("data") or {}).get("brand_file") or ""
        m = LEGACY_COMPANY_RE.match(brand)
        run["company"] = m.group(1) if m else None
        run["product"] = None
        if m:
            derived(run, "company", "state.json has no company (written before company folders): from "
                                    "05-brand.json data.brand_file %s" % brand)
        else:
            missing(run, "company", "state.json has no company and 05-brand.json names no brand file")
        absent(run, "product", "state.json has no product (written before company folders)")
    b.company = run["company"]
    if "mode" in st:
        run["mode"] = st["mode"]
        run["mode_reason"] = st.get("mode_reason")
    else:
        run["mode"] = "paid"
        run["mode_reason"] = None
        derived(run, "mode", "state.json has no mode (written before modes existed): read as paid "
                             "(output-format.md)")
        absent(run, "mode_reason", "state.json has no mode (written before modes existed)")
    if "waiting_at" in st:
        run["waiting_at"] = st["waiting_at"]
    elif st.get("status") == "waiting_for_user":
        missing(run, "waiting_at", "schema 1 state file: no waiting_at")
    else:
        run["waiting_at"] = None
        derived(run, "waiting_at", "schema 1 state file; run status is not waiting_for_user")
    for k in ("dashboard", "inbox"):
        if k in st:
            run[k] = st[k]
        else:
            absent(run, k, "schema 1 state file: no %s block yet" % k)
    run["budget_choice"] = st.get("budget_choice")
    run["reused_label"] = reused_label(st.get("reused"))
    return st, run


def reused_label(r):
    if not isinstance(r, dict):
        return None
    parts = []
    if r.get("watch"):
        parts.append("weekly watch %s" % r["watch"])
    if r.get("run"):
        parts.append("run %s" % r["run"])
    return ", ".join(parts) if parts else "nothing reused"


def step_state(st, key):
    s = (st.get("steps") or {}).get(key)
    if s is None:
        return None
    out = {"status": s.get("status"), "attempts": s.get("attempts"), "finished": s.get("finished"),
           "note": s.get("note") or ""}
    for f in ("output", "verdict", "stale"):
        if f in s:
            out[f] = s[f]
    return out


# ---------------------------------------------------------------- steps

def normalise_numbers(kn):
    rows = []
    if not isinstance(kn, dict):
        return rows
    meta = {"unit", "source", "type"}
    for name, spec in kn.items():
        if not isinstance(spec, dict):
            rows.append({"name": name, "value": spec, "unit": None, "source": None, "type": None,
                         "missing": {"unit": "not given", "source": "not given", "type": "not given"}})
            continue
        row = {"name": name, "unit": spec.get("unit"), "source": spec.get("source"),
               "type": spec.get("type")}
        rest = {k: v for k, v in spec.items() if k not in meta}
        if set(rest) == {"value"}:
            row["value"] = rest["value"]
        else:
            row["value"] = rest
        for f in ("source", "type"):
            if row[f] is None:
                missing(row, f, "not given in key_numbers")
        rows.append(row)
    return rows


def normalise_decisions(decs, schema2):
    rows = []
    for i, d in enumerate(decs or []):
        if isinstance(d, dict):
            row = {"id": d.get("id"), "decision": d.get("decision"), "why": d.get("why"),
                   "based_on": d.get("based_on") or [], "alternatives": d.get("alternatives") or []}
            if not row["why"]:
                missing(row, "why", "decision has no why")
            if row["id"] is None:
                missing(row, "id", "decision has no id")
        else:
            row = {"id": None, "decision": str(d), "why": None, "based_on": [], "alternatives": []}
            missing(row, "id", "schema 1: decisions have no ids")
            missing(row, "why", "schema 1: decision stored as plain text; any reason is inside the text")
        rows.append(row)
    return rows


def report_path(b, key, doc):
    """Project-relative path of the readable report, and how it was found."""
    rep = (doc or {}).get("report")
    if rep:
        return rep, None
    if key == "05-brand":
        local = os.path.join(b.run_dir, "05-brand.md")
        if os.path.exists(local):
            return "runs/%s/05-brand.md" % b.run_name, "schema 1: report path from file name"
        brand = "companies/%s/brand.md" % (b.company or "<company>")
        return brand, ("schema 1: no report field and no 05-brand.md; the brand auditor's readable "
                       "output is %s (current file, may have changed since the run)" % brand)
    return "runs/%s/%s.md" % (b.run_name, key), "schema 1: report path from file name"


def current_path(b, rel):
    """A path written before company folders (brand/<company>-brand.md, -inputs.md) mapped to
    companies/<company>/brand.md or inputs.md, when the old file is gone. (path, how or None)."""
    m = LEGACY_COMPANY_RE.match(rel or "")
    if not m or os.path.exists(os.path.join(b.project, rel)):
        return rel, None
    new = "companies/%s/%s.md" % m.groups()
    return new, "written before company folders as %s; now %s" % (rel, new)


def resolve_inside_project(b, rel):
    p = os.path.realpath(os.path.join(b.project, rel))
    root = os.path.realpath(b.project)
    if not (p == root or p.startswith(root + os.sep)):
        return None
    return p


def cited_refs(text):
    refs = []
    for m in REF_RE.finditer(text or ""):
        for r in m.group(1).split(","):
            refs.append(r.strip())
    return refs


def read_step(b, st, key):
    # A step this run's state.json never had, with no file either, came into the lab after the run; a step the
    # run skipped (e.g. SEO in a paid run) has no file either. Neither is an error.
    s0 = step_state(st, key)
    newer = (s0 is None or s0.get("status") == "skipped") and not os.path.exists(b.path("%s.json" % key))
    doc = b.load_json("%s.json" % key, required=not newer)
    schema2 = is_schema2(doc)
    if doc and doc.get("company") and b.company and doc["company"] != b.company:
        b.error(key, "step file is for company '%s', the run is for '%s'" % (doc["company"], b.company))
    row = {"step": key, "schema": schema_of(doc) if doc else None,
           "agent": (doc or {}).get("agent") or AGENTS.get(key),
           "written": (doc or {}).get("written"), "file_status": (doc or {}).get("status")}
    if doc is None:
        missing(row, "schema", "%s.json missing or unreadable" % key)
        doc = {}
    if not (doc or {}).get("agent"):
        derived(row, "agent", "not in file: agent named in CLAUDE.md")
    if row["written"] is None:
        missing(row, "written", "not in file")

    if "mode" in doc:
        row["mode"] = doc["mode"]
    else:
        row["mode"] = "paid"
        derived(row, "mode", "file has no mode (written before modes existed): read as paid "
                             "(output-format.md)")

    state = step_state(st, key)
    row["state"] = state
    if state is None:
        missing(row, "state", "step not in state.json")
    else:
        if "output" not in state:
            state["output"] = row["file_status"]
            derived(state, "output", "schema 1 state file: copied from the step file's status (C6)")
        if key == "07-verify" and "verdict" not in state:
            v = (doc.get("data") or {}).get("verdict")
            state["verdict"] = v
            if v is None:
                missing(state, "verdict", "no data.verdict in 07-verify.json")
            else:
                derived(state, "verdict", "schema 1 state file: copied from 07-verify.json data.verdict; "
                                          "see the note for whether it is still current")
        if "stale" not in state:
            absent(state, "stale", "schema 1 state file: no stale field; any later fix is only in the note")

    summary = doc.get("summary") or []
    row["summary"] = summary
    if doc.get("headline"):
        row["headline"] = doc["headline"]
    elif summary:
        row["headline"] = summary[0]
        derived(row, "headline", "schema 1: no headline; first summary bullet used (C10)")
    else:
        missing(row, "headline", "no headline and no summary")
    if row.get("headline") and len(row["headline"]) > 140:
        b.warn(key, "headline is %d characters (limit 140)" % len(row["headline"]))

    rep, how = report_path(b, key, doc)
    rep, moved = current_path(b, rep)
    how = "; ".join(h for h in (how, moved) if h) or None
    row["report"] = rep
    if how:
        derived(row, "report", how)
    rp = resolve_inside_project(b, rep)
    row["report_file"] = None
    if rp is None:
        b.error(key, "report path outside the project: %s" % rep)
    elif not os.path.exists(rp):
        if newer:
            absent(row, "report", "step added to the lab after this run")
        elif doc:  # from 1.2.0-dev.4 agents write no .md: the report is made from the JSON and its evidence
            ev = b.load_json(os.path.basename(doc.get("evidence") or "%s.evidence.json" % key))
            worded(b, "")  # loads the wording rows
            b.rendered[key] = render.render_step(doc, ev, b._wording)
            row["report"] = "runs/%s/%s.json" % (b.run_name, key)
            row["report_file"] = "reports/%s.md" % key
            derived(row, "report", "no %s: rendered from %s.json and its evidence file (scripts/render.py)" % (rep, key))
        else:
            b.error(key, "report missing: %s" % rep)
    else:
        row["report_file"] = "reports/%s.md" % key

    if "inputs" in doc:
        row["inputs"] = doc["inputs"]
    else:
        row["inputs"] = None
        if key in RESEARCH_STEPS:
            absent(row, "inputs", "wave-1/2 research step: builds on no later step; schema 1 has no "
                                  "inputs field")
        else:
            missing(row, "inputs", "schema 1: upstream steps not listed (cited in the report as [NN-step])")

    row["key_numbers"] = normalise_numbers(doc.get("key_numbers"))
    row["decisions"] = normalise_decisions(doc.get("decisions"), schema2)
    row["gaps"] = doc.get("gaps") or []
    row["gap_count"] = len(row["gaps"])
    row["sources_count"] = len(doc.get("sources") or [])
    row["more_in_md"] = bool(doc.get("more_in_md"))

    if "key_findings" in doc:
        row["key_findings"] = doc["key_findings"]
    else:
        row["key_findings"] = []
        missing(row, "key_findings", "schema 1 run: no finding IDs; findings only in the report")
    row["evidence"] = doc.get("evidence")
    if not schema2:
        missing(row, "evidence", "schema 1 run: no evidence file; quotes only in the reports")
    return row, doc


def read_inputs_merge(b, st):
    doc = b.load_json(os.path.join("raw", "inputs-merge.json"))
    row = {"step": "inputs-merge", "schema": None, "agent": "campaign-lab", "mode": None,
           "state": step_state(st, "inputs-merge"), "report": None, "report_file": None,
           "summary": [], "key_numbers": [], "decisions": [], "gaps": [], "gap_count": 0,
           "sources_count": 0, "key_findings": [], "inputs": ["04-market", "05-brand"]}
    derived(row, "inputs", "the merge reads 04-market.json and 05-brand.json (CLAUDE.md)")
    missing(row, "report", "coordinator step; no readable report")
    merge = (st.get("inputs_merge") or doc)
    if merge:
        s6, s7 = merge.get("section_6") or {}, merge.get("section_7") or {}
        row["headline"] = ("%s offers and %s cost rows added to the inputs file; %s skipped"
                           % (s6.get("added"), s7.get("added"),
                              (s6.get("skipped") or 0) + (s7.get("skipped") or 0)))
        derived(row, "headline", "built from inputs_merge counts in state.json")
        row["summary"] = list(merge.get("notes") or [])
        row["written"] = merge.get("date")
    else:
        missing(row, "headline", "no inputs-merge record")
        row["written"] = None
    if row["state"] is None:
        missing(row, "state", "step not in state.json")
    else:
        if "output" not in row["state"]:
            missing(row["state"], "output", "coordinator step has no step file status")
        if "stale" not in row["state"]:
            absent(row["state"], "stale", "schema 1 state file: no stale field")
    return row


# ---------------------------------------------------------------- sources, findings, evidence

def read_sources(b, key, doc):
    rows = []
    for s in doc.get("sources") or []:
        pub = s.get("published")
        row = {"step": key, "id": s.get("id"), "title": s.get("title"), "url": s.get("url"),
               "url_is_web": safe_url(s.get("url")), "published": pub, "accessed": s.get("accessed"),
               "undated": (not pub) or str(pub).lower() == "undated"}
        if s.get("internal"):  # an earlier run that does not ship: named as plain text, no link by design
            row["internal"] = True
            if row["url"] is None:
                absent(row, "url", "internal source (an earlier run that does not ship): no link by design")
        for f in ("id", "title", "url", "accessed"):
            if row[f] is None and f not in (row.get("absent") or {}):
                missing(row, f, "not given in sources")
                b.warn(key, "source %s has no %s" % (s.get("id"), f))
        rows.append(row)
    return rows


def read_evidence(b, key, doc, step_row):
    """Schema 2: findings from NN-step.evidence.json. Returns (findings, evidence rows)."""
    findings, ev_rows = [], []
    if not is_schema2(doc):
        return findings, ev_rows
    rel = os.path.basename(doc.get("evidence") or "%s.evidence.json" % key)
    ev = b.load_json(rel)
    if ev is None:
        b.error(key, "evidence file missing: %s" % rel)
        return findings, ev_rows
    src = {s.get("id"): s for s in doc.get("sources") or []}
    ids = set()
    for f in ev.get("findings") or []:
        fid = f.get("id")
        ids.add(fid)
        evidence = f.get("evidence") or []
        upstream = f.get("upstream") or []
        row = {"step": key, "id": fid, "text": f.get("text"), "label": f.get("label"),
               "section": f.get("section"), "sources": [e.get("source") for e in evidence],
               "upstream": upstream, "key": False,
               "has_quote": any(e.get("quote") for e in evidence),
               "snippet_unverified": any(e.get("snippet_unverified") for e in evidence)}
        if not evidence and not upstream:
            b.warn(key, "finding %s has no source and no upstream finding" % fid)
        findings.append(row)
        for e in evidence:
            s = src.get(e.get("source"))
            if s is None:
                b.warn(key, "finding %s cites unknown source %s" % (fid, e.get("source")))
            pub = (s or {}).get("published")
            er = {"step": key, "finding": fid, "claim": f.get("text"), "label": f.get("label"),
                  "source": e.get("source"), "title": (s or {}).get("title"),
                  "url": (s or {}).get("url"), "url_is_web": safe_url((s or {}).get("url")),
                  "published": pub, "accessed": (s or {}).get("accessed"),
                  "quote": e.get("quote"), "quote_by": e.get("quote_by"),
                  "snippet_unverified": bool(e.get("snippet_unverified")),
                  "undated": (not pub) or str(pub).lower() == "undated"}
            if not e.get("quote"):
                missing(er, "quote", "no quote given")
            ev_rows.append(er)
    keyset = set()
    for kf in step_row.get("key_findings") or []:
        keyset.add(kf.get("id"))
        if kf.get("id") not in ids:
            b.error(key, "key finding %s not in the evidence file" % kf.get("id"))
    for row in findings:
        row["key"] = row["id"] in keyset
    return findings, ev_rows


def unresolved_refs(doc, text):
    """Source IDs ([S3], [M2], [S2, S4]) cited in a report but missing from the step's own JSON
    sources list. An ID like "04-market S7" in the list counts for [S7]. Sorted, unique."""
    ids = {s.get("id") for s in (doc or {}).get("sources") or []}
    tails = {i.split()[-1] for i in ids if isinstance(i, str) and i.strip()}
    return sorted({r for r in cited_refs(text) if r not in ids and r not in tails
                   and re.match(r"^(S|M)\d+$", r)}, key=lambda r: (r[0], int(r[1:])))


def check_refs(b, key, doc, text):
    """Every [Sn]-style reference in the report should resolve to a source of that step."""
    unresolved = unresolved_refs(doc, text)
    if unresolved:
        b.warn(key, "report cites %d source ID(s) not in the step's sources: %s"
               % (len(unresolved), ", ".join(unresolved)))
    return unresolved


# ---------------------------------------------------------------- checkpoints

def budget_cp(st):
    """The checkpoint that picks the budget: 4 in runs before 1.2, 3 (copy and budget) from 1.2 on (V86)."""
    return "4" if "4" in (st.get("checkpoints") or {}) else "3"


def read_checkpoints(b, st):
    out = []
    cps = st.get("checkpoints") or {}
    for n in ("1", "2", "3", "4") if "4" in cps else ("1", "2", "3"):  # V86: runs from 1.2 have three checkpoints
        cp = cps.get(n)
        key = "checkpoint-%s" % n
        sstate = step_state(st, key)
        row = {"checkpoint": key, "n": int(n), "state": sstate, "showings": []}
        if cp is None:
            missing(row, "showings", "checkpoint not in state.json")
            row["status"] = None
            out.append(row)
            continue
        if "showings" in cp:
            row["status"] = cp.get("status")
            row["schema"] = "campaign-lab/state@2"
            for s in cp.get("showings") or []:
                ans = s.get("answer") or {}
                worded(b, "")  # V31: checkpoint text in the campaign type's words, never MISSING / unreadable / growth
                ctype = ((st.get("setup") or {}).get("campaign_type") or "growth").replace("_", " ").capitalize()
                sh = {"n": s.get("n"), "shown": s.get("shown"),
                      "summary": [wording.checkpoint_line(x, b._wording, ctype) if isinstance(x, str) else x
                                  for x in s.get("summary") or []],
                      "files": s.get("files") or [], "proposed": s.get("proposed") or [],
                      "decision": ans.get("decision"), "option": ans.get("option"),
                      "rating": ans.get("rating"), "notes": ans.get("notes"), "at": ans.get("at"),
                      "via": ans.get("via"), "message_id": ans.get("message_id"),
                      "outcome": s.get("outcome"), "logged": s.get("logged"),
                      # what changed after the answer: saved by runs from 1.1 on; older runs: none (never guessed)
                      "changed": s.get("changed")}
                if not ans:
                    missing(sh, "decision", "no answer yet")
                    missing(sh, "rating", "no answer yet")
                row["showings"].append(sh)
            last = row["showings"][-1] if row["showings"] else {}
            row["final"] = {"decision": last.get("decision"), "rating": last.get("rating"),
                            "date": last.get("at")}
        else:
            row["schema"] = SCHEMA1
            row["status"] = (sstate or {}).get("status")
            derived(row, "status", "schema 1: from the checkpoint step in state.json")
            row["final"] = {"decision": cp.get("decision"), "rating": cp.get("rating"),
                            "date": cp.get("date")}
            notes = cp.get("notes") or ""
            parts = SPLIT_SHOWING_RE.split(notes) if notes else [""]
            attempts = (sstate or {}).get("attempts") or 1
            for i, part in enumerate(parts, start=1):
                sh = {"n": i, "shown": None, "summary": [], "files": [], "proposed": [],
                      "decision": None, "option": None, "rating": None, "notes": part,
                      "at": None, "via": None, "message_id": None, "outcome": None,
                      "logged": cp.get("logged")}
                missing(sh, "shown", "schema 1: showing time not recorded")
                missing(sh, "summary", "schema 1: summary shown not recorded")
                missing(sh, "files", "schema 1: files shown not recorded")
                missing(sh, "proposed", "schema 1: options offered not recorded")
                missing(sh, "outcome", "schema 1: outcome not recorded")
                if len(parts) == 1:
                    sh["decision"] = cp.get("decision")
                    sh["rating"] = cp.get("rating")
                    sh["at"] = cp.get("date")
                    derived(sh, "at", "schema 1: checkpoint date (no time)")
                else:
                    missing(sh, "decision", "schema 1: one decision per checkpoint, kept as the "
                                            "checkpoint's final decision; this showing's own answer "
                                            "is only inside its notes")
                    missing(sh, "rating", "schema 1: one rating per checkpoint (final); see notes")
                    missing(sh, "at", "schema 1: one date per checkpoint")
                if len(parts) > 1:
                    derived(sh, "notes", "schema 1: notes string split where a later showing starts")
                row["showings"].append(sh)
            if attempts > len(parts):
                b.warn(key, "state says %d attempts but only %d showing(s) can be told apart"
                       % (attempts, len(parts)))
                missing(row, "showings_split", "%d attempts, notes not split by showing" % attempts)
        row["showing_count"] = len(row["showings"])
        out.append(row)
    return out


# ---------------------------------------------------------------- simulation

def read_simulation(b, st, sim, media, goal=None):
    data = (sim or {}).get("data") or {}
    media_opts = {o.get("id"): o for o in ((media or {}).get("data") or {}).get("options") or []}
    raw_out = b.load_json(os.path.join("raw", "08-sim-output.json")) if not is_schema2(sim) else None
    raw_opts = {o.get("id"): o for o in (raw_out or {}).get("options") or []}
    raw_in = b.load_json(os.path.join("raw", "08-sim-input.json")) if not is_schema2(sim) else None
    raw_in_opts = {o.get("id"): o for o in (raw_in or {}).get("options") or []}
    chosen_id = ((st.get("budget_choice") or {}).get("option"))

    meta = {"label": "simulated", "stamp": "Simulated with scripts/simulate.py, not a forecast. "
            "Ranges are P10/P50/P90 over the simulated runs.",
            "runs": data.get("runs"), "input": data.get("input"), "output": data.get("output"),
            "schema": schema_of(sim) if sim else None}
    if raw_out:
        m = raw_out.get("meta") or {}
        meta.update({"script_version": m.get("version"), "seed": m.get("seed"),
                     "generated": m.get("generated"), "currency": m.get("currency")})
        derived(meta, "script_version", "from raw/08-sim-output.json meta")
    if sim is None:
        missing(meta, "runs", "08-simulation.json missing")

    # Ceiling
    if "ceiling" in data:
        meta["ceiling"] = dict(data["ceiling"])
        v = meta["ceiling"].get("value")
        if isinstance(v, dict):  # a range {low, high}: the ceiling is its high end, the range is kept
            meta["ceiling"].update(value=v.get("high"), low=v.get("low"), high=v.get("high"))
            derived(meta["ceiling"], "value", "08-simulation.json gives the ceiling as a range: its high end")
    else:
        c = {"metric": "cost_per_mql", "value": None, "currency": "EUR", "status": None, "source": None}
        vals = {((o.get("ceiling_check") or {}).get("cost_per_mql") or {}).get("ceiling")
                for o in raw_opts.values()} - {None}
        if len(vals) == 1:
            c["value"] = vals.pop()
            derived(c, "value", "schema 1: ceiling used by the check in raw/08-sim-output.json")
        else:
            missing(c, "value", "schema 1: no ceiling in 08-simulation.json and none readable "
                                "from the raw output")
        mc = ((media or {}).get("data") or {}).get("ceiling") or {}
        if mc.get("status"):
            c["status"] = mc["status"]
            c["source"] = mc.get("source")
            derived(c, "status", "schema 1: from 08-media-plan.json data.ceiling")
            if mc.get("target_cost_per_mql"):
                c["target"] = mc["target_cost_per_mql"]
        else:
            missing(c, "status", "schema 1: not recorded")
        meta["ceiling"] = c
    ceiling = (meta["ceiling"] or {}).get("value")

    # Options and variants
    options = []
    for o in data.get("options") or []:
        oid = o.get("id")
        res = o.get("results") or {}
        row = {"option": oid, "variant": "main", "label": o.get("label"), "number": None,
               "channel": o.get("channel"), "chosen": o.get("chosen"), "budget": o.get("budget"),
               "days": o.get("days"), "can_stop": o.get("can_stop"),
               "prob_under_ceiling": pct(o.get("prob_under_ceiling")),
               "passes_ceiling_p50": o.get("passes_ceiling_p50"), "simulated": True}
        rawo = raw_opts.get(oid) or {}
        if row["label"] is None:
            name = (media_opts.get(oid) or {}).get("name")
            if name:
                row["label"] = name
                derived(row, "label", "schema 1: option name joined from 08-media-plan.json on id")
            else:
                missing(row, "label", "no label in 08-simulation.json or 08-media-plan.json")
        row["number"] = option_number(rawo.get("label")) or option_number(o.get("label"))
        if row["number"] is not None and o.get("label") is None:
            derived(row, "number", "from the option label in raw/08-sim-output.json")
        if row["channel"] is None:
            ch = rawo.get("channel")
            if ch:
                row["channel"] = ch
                derived(row, "channel", "schema 1: from raw/08-sim-output.json")
            else:
                missing(row, "channel", "not recorded")
        if row["chosen"] is None:
            if chosen_id:
                row["chosen"] = oid == chosen_id
                derived(row, "chosen", "schema 1: from state.json budget_choice.option")
            else:
                missing(row, "chosen", "no budget choice in state.json")
        spend = res.get("spend") or o.get("spend")
        if res.get("spend") is None and o.get("spend") is not None:
            derived(row, "spend", "schema 1: spend stored beside results")
        for metric, d in (("spend", spend), ("leads", res.get("leads")), ("cpl", res.get("cpl")),
                          ("mql", res.get("mql")), ("cost_per_mql", res.get("cost_per_mql")),
                          ("reach", res.get("reach"))):
            if not flat3(row, metric, d):
                if metric == "reach" and goal != "awareness":
                    missing3(row, metric, "growth run: reach is not a growth metric", absent)
                else:
                    missing3(row, metric, "not in the simulation results")
        if row["prob_under_ceiling"] is None:
            missing(row, "prob_under_ceiling", "not recorded")
        if o.get("undefined_cost_per_mql_share") is not None:
            row["undefined_cost_per_mql_share"] = o["undefined_cost_per_mql_share"]
        if o.get("ceiling_p50_incl_no_mql_runs") is not None:
            row["cost_per_mql_p50_incl_no_mql_runs"] = o["ceiling_p50_incl_no_mql_runs"]
        row["pipeline_view"] = o.get("pipeline_view")
        row["deal_breakeven"] = o.get("deal_breakeven")
        options.append(row)

        variants = list(o.get("variants") or [])
        if o.get("no_stop_rules"):
            v = dict(o["no_stop_rules"])
            v.setdefault("label", "without stop rules")
            v["_schema1"] = True
            variants.append(v)
        for v in variants:
            vr = {"option": oid, "variant": v.get("label"), "label": row["label"],
                  "number": row["number"], "channel": row["channel"], "chosen": row["chosen"],
                  "budget": row["budget"], "days": row["days"], "can_stop": False if v.get("_schema1") else None,
                  "prob_under_ceiling": pct(v.get("prob_under_ceiling")),
                  "passes_ceiling_p50": v.get("passes_ceiling_p50"), "simulated": True}
            if v.get("_schema1"):
                derived(vr, "variant", "schema 1: no_stop_rules block in 08-simulation.json")
                derived(vr, "can_stop", "variant runs without stop rules")
            vres = v.get("results") or v
            vspend = vres.get("spend")
            if vspend is None and v.get("_schema1"):
                nost = b.load_json(os.path.join("raw", "08-sim-output-nostop.json")) or {}
                for no in nost.get("options") or []:
                    if no.get("id") == oid:
                        vspend = (no.get("results") or {}).get("spend")
                        if vspend:
                            derived(vr, "spend", "from raw/08-sim-output-nostop.json")
            for metric, d in (("spend", vspend), ("leads", vres.get("leads")), ("cpl", vres.get("cpl")),
                              ("mql", vres.get("mql")), ("cost_per_mql", vres.get("cost_per_mql")),
                              ("reach", vres.get("reach"))):
                if not flat3(vr, metric, d):
                    if metric == "reach" and goal != "awareness":
                        missing3(vr, metric, "growth run: reach is not a growth metric", absent)
                    else:
                        missing3(vr, metric, "not recorded for this variant")
            if vr["can_stop"] is None:
                missing(vr, "can_stop", "not recorded for this variant")
            options.append(vr)

    if not options:
        b.error("08-simulation", "no simulated options")

    # Mixed runs: one basis for every number on the page, paid media (the simulator's "paid ... media only"
    # variant; anything it lacks from the raw output 08-simulation.json cites as extra_output). The paid +
    # organic total-cost figures stay on the main row as combined_* for the page's one small note.
    basis_sens = {}
    if st.get("mode") == "mixed":
        xpath = data.get("extra_output") or (data.get("extra_outputs") or [None])[0]
        extra = b.load_json(xpath) if xpath else None
        src = {o.get("id"): o for o in data.get("options") or []}
        raw_mixed = {o.get("id"): o for o in (b.load_json(os.path.join("raw", "08-sim-output.json")) or {}).get("options") or []}
        for row in [r for r in options if r["variant"] == "main"]:
            so = src.get(row["option"]) or {}
            if so.get("combined") and not so.get("parts"):  # V99 (runs from 1.2.0-dev.4): the top level is the paid part
                cb, og = so.get("combined") or {}, so.get("organic") or {}
                p50 = lambda blk, m: (((blk.get("results") or {}).get(m)) or {}).get("p50")
                row.update(combined_label=cb.get("label"), combined_cost_per_mql_p50=p50(cb, "cost_per_mql"),
                           combined_mql_p50=p50(cb, "mql"), combined_prob_under_ceiling=pct(cb.get("prob_under_ceiling")),
                           organic_label=og.get("label"), organic_mql_p50=p50(og, "mql"),
                           organic_cost_per_mql_p50=p50(og, "cost_per_mql"), basis="paid media", basis_option=None)
                derived(row, "basis", "08-simulation.json: the option's top-level figures are its paid part (V99)")
                derived(row, "combined_cost_per_mql_p50", "08-simulation.json option combined (paid + organic, total cost)")
                continue
            pv = [r for r in options if r["option"] == row["option"] and r["variant"] != "main"
                  and str(r["variant"]).lower().startswith("paid")]
            # else the option's own paid part (08-simulation.json parts.paid, raw/08-sim-output.json for the rest)
            pp = ((src.get(row["option"]) or {}).get("parts") or {}).get("paid") or {}
            rp = ((raw_mixed.get(row["option"]) or {}).get("parts") or {}).get("paid") or {}
            if pv:
                pv, part = pv[0], {}
            elif pp.get("results") or rp.get("results"):
                part, pv = rp, {"variant": "paid part"}
                for metric in ("spend", "leads", "cpl", "mql", "cost_per_mql"):
                    flat3(pv, metric, (pp.get("results") or rp.get("results") or {}).get(metric))
                pv["prob_under_ceiling"] = pct(pp.get("prob_under_ceiling") if pp.get("prob_under_ceiling") is not None
                                               else ((rp.get("ceiling_check") or {}).get("cost_per_mql") or {}).get("prob_under_ceiling"))
            else:
                continue
            xo = part or next((o for o in (extra or {}).get("options") or []
                               if o.get("id") == row["option"] or str(o.get("id")).startswith("%s-" % row["option"])), {})
            row["combined_cost_per_mql_p50"], row["combined_mql_p50"] = row.get("cost_per_mql_p50"), row.get("mql_p50")
            derived(row, "combined_cost_per_mql_p50", "08-simulation.json option results (paid + organic, total cost)")
            for metric in ("spend", "leads", "cpl", "mql", "cost_per_mql"):
                if pv.get("%s_p50" % metric) is not None:
                    for q in ("p10", "p50", "p90"):
                        row["%s_%s" % (metric, q)] = pv.get("%s_%s" % (metric, q))
                elif flat3(row, metric, (xo.get("results") or {}).get(metric)):
                    derived(row, metric + "_p50", "paid media: %s (%s)" % (xpath, xo.get("id")))
            pu = pv.get("prob_under_ceiling")
            if pu is None:
                pu = pct((((xo.get("ceiling_check") or {}).get("cost_per_mql")) or {}).get("prob_under_ceiling"))
                if pu is not None:
                    derived(row, "prob_under_ceiling", "paid media: ceiling check in %s" % xpath)
            row["prob_under_ceiling"] = pu
            if ceiling is not None and row.get("cost_per_mql_p50") is not None:
                row["passes_ceiling_p50"] = row["cost_per_mql_p50"] <= ceiling
            row["basis"] = "paid media"
            derived(row, "basis", "mixed run: main numbers from the variant %r" % pv["variant"])
            row["basis_option"] = None if part else xo.get("id")  # its day-by-day file is raw/09-daily-<basis_option>.json
            basis_sens[row["option"]] = ((xo.get("sensitivity") or {}).get("ranked") or [], (xo.get("sensitivity") or {}).get("target"))

    for r in options:
        r["ceiling"] = ceiling
        if ceiling is None:
            missing(r, "ceiling", "ceiling value not known")

    # Sensitivity
    sens = []
    if is_schema2(sim):
        for i, s in enumerate(data.get("sensitivity") or []):  # new runs: the chosen option's (the rest in data.detail)
            row = dict(s)
            row.setdefault("rank", None)
            sens.append(row)
        # mixed runs: "What would change" on the same paid-media basis as the main numbers
        for oid, (ranked, target) in basis_sens.items():
            if ranked:
                sens = [r for r in sens if r.get("option") != oid] + [
                    {"option": oid, "assumption": s.get("assumption"), "metric": target, "spearman": s.get("spearman"),
                     "swing_p50": s.get("swing_p50"), "p50_at_low": s.get("p50_at_low"),
                     "p50_at_high": s.get("p50_at_high"), "unit": (extra or {}).get("meta", {}).get("currency"),
                     "rank": i + 1, "basis": "paid media"} for i, s in enumerate(ranked)]
    else:
        for oid, ro in raw_opts.items():
            sv = ro.get("sensitivity") or {}
            for rank, s in enumerate(sv.get("ranked") or [], start=1):
                row = {"option": oid, "option_label": None, "assumption": s.get("assumption"),
                       "metric": sv.get("target"), "spearman": s.get("spearman"),
                       "swing_p50": s.get("swing_p50"), "p50_at_low": s.get("p50_at_low"),
                       "p50_at_high": s.get("p50_at_high"),
                       "unit": (raw_out.get("meta") or {}).get("currency"), "rank": rank}
                derived(row, "spearman", "schema 1: numbers from raw/08-sim-output.json "
                                         "(08-simulation.json holds only text)")
                for f in ("p50_at_low", "p50_at_high"):
                    if row[f] is None:
                        missing(row, f, "simulate.py v%s did not report it (added in v1.2)"
                                % ((raw_out.get("meta") or {}).get("version")))
                sens.append(row)
        if not sens and data.get("sensitivity"):
            b.warn("08-simulation", "sensitivity only as text; no raw output to read numbers from")
    labels = {r["option"]: r["label"] for r in options if r["variant"] == "main"}
    for row in sens:
        row["option_label"] = labels.get(row.get("option"))

    # Break-even
    brk = []
    if "breakeven" in data:
        brk = [dict(x) for x in data["breakeven"]]
    else:
        kn = ((sim or {}).get("key_numbers") or {}).get("breakeven_lead_to_mql_p50") or {}
        by_number = {r["number"]: r["option"] for r in options if r["variant"] == "main"}
        for k, v in kn.items():
            m = re.match(r"option(\d+)$", k)
            if not m:
                continue
            oid = by_number.get(int(m.group(1)))
            row = {"option": oid, "option_label": labels.get(oid), "assumption": "lead_to_mql",
                   "value": v, "unit": kn.get("unit"), "source": kn.get("source"),
                   "planned": None, "planned_low": None, "planned_high": None}
            derived(row, "option", "schema 1: key_numbers names %s; matched to the option numbered "
                                   "%s in raw/08-sim-output.json" % (k, m.group(1)))
            derived(row, "assumption", "schema 1: key_numbers breakeven_lead_to_mql_p50")
            plan = ((raw_in_opts.get(oid) or {}).get("assumptions") or {}).get("lead_to_mql") or {}
            if plan:
                row["planned_low"], row["planned_high"] = plan.get("low"), plan.get("high")
                derived(row, "planned_low", "range in raw/08-sim-input.json")
                missing(row, "planned", "input gives a range, not one planned rate")
            else:
                missing(row, "planned", "planned rate not found in raw/08-sim-input.json")
            if oid == "linkedin" and "linkedin_no_stop" in (data.get("breakeven_sweep_p50_cost_per_mql") or {}):
                row["note"] = ("schema 1: key_numbers names option 3 only; the sweep for option 3 "
                               "ran without stop rules")
            brk.append(row)

    # Sweep
    sweep = []
    sw = data.get("breakeven_sweep_p50_cost_per_mql") or {}
    rates = sw.get("rate") or []
    for name, vals in sw.items():
        if name == "rate" or not isinstance(vals, list):
            continue
        oid, variant = name, "main"
        if name.endswith("_no_stop"):
            oid, variant = name[: -len("_no_stop")], "without stop rules"
        for rate, val in zip(rates, vals):
            sweep.append({"option": oid, "variant": variant, "option_label": labels.get(oid),
                          "lead_to_mql": rate, "cost_per_mql_p50": val, "ceiling": ceiling})

    meta["downside"] = data.get("downside_p10_run")
    meta["ab_callable"] = data.get("ab_callable")
    meta["triggers"] = data.get("triggers") or []
    meta["pipeline_view"] = data.get("pipeline_view")
    if meta["downside"] is None:
        missing(meta, "downside", "no downside run recorded")
    return meta, options, sens, brk, sweep


# ---------------------------------------------------------------- recommendation

def read_recommendation(b, st, rec, options):
    d = (rec or {}).get("data") or {}
    bc = st.get("budget_choice") or {}
    out = {"goal": d.get("goal"), "option": d.get("option"), "option_id": bc.get("option"),
           "channel": d.get("channel"), "audience": d.get("audience"), "offer": d.get("offer"),
           "budget_total": (d.get("budget") or {}).get("total"),
           "budget_daily": (d.get("budget") or {}).get("daily"),
           "days": (d.get("budget") or {}).get("days"),
           "currency": (d.get("budget") or {}).get("currency"),
           "passes_ceiling": d.get("passes_ceiling"),
           "target_low": (d.get("target_cost_per_mql") or {}).get("low"),
           "target_high": (d.get("target_cost_per_mql") or {}).get("high"),
           "target_status": (d.get("target_cost_per_mql") or {}).get("status"),
           "conditions": bc.get("conditions"), "fallback": bc.get("fallback"),
           "to_confirm": d.get("to_confirm") or [], "stop_rules": d.get("stop_rules") or [],
           "top_sensitivities": d.get("top_sensitivities") or [],
           "learning_test_note": d.get("learning_test_note"),
           "headline": (rec or {}).get("headline") or ((rec or {}).get("summary") or [None])[0],
           "simulated": True}
    if not (rec or {}).get("headline"):
        derived(out, "headline", "schema 1: first summary bullet")
    exp = d.get("expected") or {}
    for metric, key in (("mql", "mqls"), ("cost_per_mql", "cost_per_mql")):
        if not flat3(out, metric, exp.get(key)):
            missing3(out, metric, "no expected %s in 10-recommendation.json" % key)
    chosen = [r for r in options if r.get("option") == bc.get("option") and r.get("variant") == "main"]
    # One simulation per page: the chart, the chance and every expected figure come from the chosen
    # option's row (its basis in a mixed run); a different expected range in 10-recommendation.json is
    # a warning, never shown beside it.
    if chosen:
        for metric in ("mql", "cost_per_mql"):
            sim3 = {q: chosen[0].get("%s_%s" % (metric, q)) for q in ("p10", "p50", "p90")}
            if sim3["p50"] is None:
                continue
            if out.get(metric + "_p50") is not None and out[metric + "_p50"] != sim3["p50"]:
                b.warn("10-recommendation", "expected %s P50 %s differs from the simulation's chosen option (%s); "
                       "the page shows the simulation's" % (metric, out[metric + "_p50"], sim3["p50"]))
            for q in ("p10", "p50", "p90"):
                out["%s_%s" % (metric, q)] = sim3[q]
                (out.get("missing") or {}).pop("%s_%s" % (metric, q), None)
            derived(out, metric + "_p50", "chosen option in sim_options (%s)" % (chosen[0].get("basis") or "results"))
    out["prob_under_ceiling"] = chosen[0]["prob_under_ceiling"] if chosen else None
    if chosen:
        derived(out, "prob_under_ceiling", "from the chosen option in sim_options")
    else:
        missing(out, "prob_under_ceiling", "chosen option not found in the simulation")
    for f in ("goal", "option", "channel", "audience", "offer", "budget_total", "days",
              "passes_ceiling"):
        if out[f] is None:
            missing(out, f, "not in 10-recommendation.json")
    if out["conditions"] is None:
        missing(out, "conditions", "no budget choice in state.json")
    if "mode" in d:
        out["mode"] = d["mode"]
    else:
        out["mode"] = "paid"
        derived(out, "mode", "file has no mode: read as paid (output-format.md)")
    return out


# ---------------------------------------------------------------- brand box (product positioning)

PRODUCT_NO_FIELD = "05-brand.json has no data.products (product sections added to the brand file 2026-11-21)"


def read_product_brand(run, docs):
    """The campaign product's positioning and USP from 05-brand.json data.products, for the
    brand audit box. The product is 06-strategy data.product, else the run's product (unless
    `all`), else the only product in the file."""
    brand = ((docs.get("05-brand") or {}).get("data")) or {}
    products = [p for p in brand.get("products") or [] if isinstance(p, dict)]
    out = {"product": None}
    chosen = ((docs.get("06-strategy") or {}).get("data") or {}).get("product")
    if isinstance(chosen, list):  # shortcut: a run for several flagships shows the first in the brand box
        chosen = chosen[0] if chosen else None
    if chosen:
        out["product"] = chosen
        derived(out, "product", "06-strategy.json data.product (the product the campaign is for)")
    elif run.get("product") and run["product"] not in ("all", "main"):
        out["product"] = run["product"]
        derived(out, "product", "the run's product in state.json")
    elif len(products) == 1:
        out["product"] = products[0].get("product")
        derived(out, "product", "the only product in 05-brand.json data.products")
    fields = ("name", "positioning", "usp", "usp_label", "proof_strength", "proof_note", "vs_competitors",
              "last_checked")
    if not products:
        if out["product"] is None:
            missing(out, "product", "no product in 06-strategy.json or state.json")
        for f in fields:
            missing(out, f, PRODUCT_NO_FIELD)
        return out
    if out["product"] is None:
        missing(out, "product", "06-strategy.json has no data.product and the run is for all products")
        for f in fields:
            missing(out, f, "campaign product not known")
        return out
    match = [p for p in products if p.get("product") == out["product"]]
    if not match:
        for f in fields:
            missing(out, f, "05-brand.json data.products has no section for '%s'" % out["product"])
        return out
    p = match[0]
    for f in fields:
        v = p.get(f)
        if f == "vs_competitors" and isinstance(v, dict):
            if v.get("status") == "pending":
                missing(out, f, "competitor line pending: the brand auditor finished before step 1")
                continue
            v = {"text": v.get("text"), "segment": v.get("segment"), "label": v.get("label") or "inferred",
                 "based_on": list(v.get("based_on") or [])}
        if v in (None, "", {}):
            missing(out, f, "not in 05-brand.json data.products[%s]" % out["product"])
        else:
            out[f] = v
    return out


# ---------------------------------------------------------------- story (front page)

RESEARCH_STEPS = LAB["research_steps"]
STORY_NO_FIELD = "%s has no %s (story field added to the output format 2026-11-21)"


def why_of(v):
    """A story "why" field: {"text", "based_on"} or plain text. Returns (text, based_on)."""
    if isinstance(v, dict):
        return v.get("text") or None, list(v.get("based_on") or [])
    return (v or None), []


def ev(step, label=None, view="steps"):
    return {"view": view, "step": step, "label": label or step}


def money(v, cur="EUR"):
    if v is None:
        return None
    return "%s %s" % (cur, "{:,}".format(v) if isinstance(v, int) else v)


BREAKEVEN_FORMULA = ("deals to break even = campaign cost ÷ (deal value × gross margin), rounded up; "
                     "deal value for one deal = campaign cost ÷ gross margin")
INPUT_NAMES = {"deal_value": "deal value", "gross_margin": "gross margin", "campaign_cost": "campaign cost"}


def span(rng, cur=None):
    """{low, high} as one figure when both ends match, else low–high."""
    lo, hi = [int(x) if isinstance(x, float) and x.is_integer() else x for x in (rng["low"], rng["high"])]
    f = (lambda v: money(v, cur)) if cur else str
    return f(lo) if lo == hi else "%s–%s" % (f(lo), f(hi).replace(cur + " ", "") if cur else f(hi))


def breakeven_line(r, chosen, cur):
    """One break-even line for the budget card (playbook §6, Ceiling item 6), from the chosen option's
    deal_breakeven in 08-simulation.json. Deal value and margin missing: MISSING plus the formula,
    never a number the simulation did not give."""
    db = (chosen or {}).get("deal_breakeven")
    r["breakeven_status"] = (db or {}).get("status") or "missing"
    if not db:
        missing(r, "breakeven", "no break-even view in this run's simulation (added 2026-11-21); "
                                "Connect HubSpot for your deal values (deal value and gross margin). Formula: " + BREAKEVEN_FORMULA)
        return
    if db.get("status") == "missing" or db.get("deals_to_break_even") in ("MISSING", "not found"):
        names = ", ".join(INPUT_NAMES.get(k, k) for k in db.get("missing_inputs") or []) or "inputs"
        missing(r, "breakeven", "Connect HubSpot for your deal values (%s, inputs file §9). Formula: %s" % (names, BREAKEVEN_FORMULA))
        return
    n, v = db["deals_to_break_even"], db["deal_value_for_one_deal"]
    cost = (db.get("campaign_cost") or {}).get("p50")
    r["breakeven"] = ("%s closed deal%s pay%s back %s (P50 cost; P90 cost and low ends of deal value and "
                      "margin give the high end). One deal pays it back from a deal value of %s, at %s "
                      "deal value and %s gross margin."
                      % (span(n), "" if n["high"] == 1 else "s", "s" if n["high"] == 1 else "",
                         money(cost, cur) if cost is not None else "the campaign cost", span(v, cur),
                         span(db["deal_value"], cur), span({k: "%d%%" % round(100 * db["gross_margin"][k])
                                                             for k in ("low", "high")})))
    derived(r, "breakeven", "08-simulation.json deal_breakeven of the chosen option (scripts/simulate.py); "
                            "deal value and gross margin from inputs file §9, status " + db["status"])


# ---------------------------------------------------------------- copy, any format

# A field value that only points elsewhere ("H2-H12, see md") is not copy.
COPY_POINTER_RE = re.compile(r"\bsee (?:the )?md\b|^\s*[A-Z]\d+\s*[-–]\s*[A-Z]\d+\b", re.I)
SECOND_SUFFIXES = ("_second", "_en")


def copy_label(key):
    """headline_1_pinned -> Headline 1 pinned; cta -> CTA"""
    s = key.replace("_", " ").strip()
    return re.sub(r"\bCta\b|\bcta\b", "CTA", s[:1].upper() + s[1:])


def copy_text(v):
    """A field's copy as text (a list is one line per item), or None."""
    if isinstance(v, list):
        v = "\n".join(str(x) for x in v if isinstance(x, (str, int, float)) and str(x).strip())
    if not isinstance(v, (str, int, float)) or not str(v).strip() or COPY_POINTER_RE.search(str(v)):
        return None
    return str(v)


def copy_fields(main, second=None):
    """Fields of one copy piece from a dict of main-language values and its second-market twin."""
    out, second = [], second or {}
    for k, v in (main or {}).items():
        if k.endswith(SECOND_SUFFIXES) or "char" in k or k in ("type", "id"):
            continue
        text = copy_text(v)
        if text is None:
            continue
        sv = second.get(k)
        if sv is None:
            sv = next((main.get(k + s) for s in SECOND_SUFFIXES if main.get(k + s) is not None), None)
        out.append({"label": copy_label(k), "main": text, "second": copy_text(sv)})
    return out


def seo_pieces(seo):
    """The SEO step's words people see (keywords, page titles, meta descriptions), when the copywriter has not
    written them into data.copy yet, and its backlink targets as their own section of the SEO pop-up."""
    lines = lambda rows, k: [r.get(k) for r in rows or [] if isinstance(r, dict) and r.get(k)]
    titled = lambda rows, k: ["%s: %s" % (r.get("page"), r.get(k)) if r.get("page") else r.get(k)
                              for r in rows or [] if isinstance(r, dict) and r.get(k)]
    out = []
    fields = [f for f in [
        {"label": "Keywords", "main": copy_text(lines(seo.get("keywords"), "keyword")), "second": None},
        {"label": "Page titles", "main": copy_text(titled(seo.get("page_titles"), "main")),
         "second": copy_text(titled(seo.get("page_titles"), "second"))},
        {"label": "Meta descriptions", "main": copy_text(titled(seo.get("meta_descriptions"), "main")),
         "second": copy_text(titled(seo.get("meta_descriptions"), "second"))}] if f["main"]]
    if fields:
        out.append({"id": "seo", "name": "SEO", "group": "seo", "fields": fields})
    links = [{"label": b.get("site"), "main": "How: %s. Why: %s" % (b.get("how") or "MISSING", b.get("why") or "MISSING"),
              "second": None} for b in seo.get("backlinks") or [] if isinstance(b, dict) and b.get("site")]
    if links:
        out.append({"id": "backlinks", "name": "Backlinks", "group": "seo", "fields": links})
    return out


def organic_summary(org):
    """One line for the Organic field: "12-month plan, 9.5–10 h/week: comparison guide, …; 2 SEO articles a month"
    (06-strategy.json data.organic). None when the strategy has no organic plan."""
    if not isinstance(org, dict):
        return None
    formats = []
    for a in org.get("accounts") or []:
        for x in (a.get("formats") or []) if isinstance(a, dict) else []:
            if x not in formats:
                formats.append(x)
    h = org.get("hours_per_week") or {}
    hours = ("%s–%s" % (h.get("low"), h.get("high")) if h.get("low") != h.get("high") else str(h.get("low"))) \
        if isinstance(h, dict) and h.get("low") is not None else None
    head = ", ".join(filter(None, ["%s-month plan" % org["months"] if org.get("months") else "Organic plan",
                                   hours and "%s h/week" % hours]))
    seo = (org.get("seo") or {}).get("articles_per_month")
    tail = "; %s SEO articles a month" % seo if seo else ""
    return head + (": " + ", ".join(formats) if formats else "") + tail if formats or tail or hours else None


def read_copy(c7, seo=None):
    """The run's copy for its format, as pieces of labelled lines (main language and second-market version).
    From 07-copy.json data.copy (the copywriter's standard place); for runs written before it, from the
    file's own variants, shared lines, keyword map, landing page and CTA options. Nothing is invented."""
    std = c7.get("copy")
    if isinstance(std, dict) and std.get("pieces"):
        pieces = [{"id": p.get("id"), "name": p.get("name") or p.get("id"), "group": p.get("group") or "ads",
                   "fields": [{"label": f.get("label"), "main": copy_text(f.get("main")), "second": copy_text(f.get("second"))}
                              for f in p.get("fields") or [] if copy_text(f.get("main"))]} for p in std["pieces"]]
        how, lead_id = "07-copy.json data.copy", std.get("lead")
    else:
        pieces, lead_id = [], None
        for v in c7.get("variants") or []:
            vid = v.get("id")
            pieces.append({"id": vid, "name": "Variant %s" % vid if re.match(r"^[A-Z]$", str(vid or "")) else vid,
                           "fields": copy_fields(v.get("fields"), v.get("fields_second") or v.get("fields_en"))})
        if c7.get("shared"):
            pieces.append({"id": "shared", "name": "Shared by all variants", "fields": copy_fields(c7["shared"])})
        km = c7.get("keyword_map") or []
        if km:
            pieces.append({"id": "keywords", "name": "Keywords", "fields": [
                {"label": g.get("ad_group") or "Keywords", "main": copy_text(g.get("keywords")), "second": None}
                for g in km if copy_text(g.get("keywords"))]})
        if c7.get("landing"):
            pieces.append({"id": "landing", "name": "Landing page", "fields": copy_fields(c7["landing"])})
        ctas = {k: v for k, v in c7.items() if k.startswith("cta_options")}
        if ctas:
            pieces.append({"id": "cta_options", "name": "CTA options", "fields": copy_fields(ctas)})
        how = "07-copy.json: variants, shared, keyword_map, landing and cta_options (no data.copy yet)"
    pieces = [dict(p, group=p.get("group") or "ads") for p in pieces if p["fields"]]
    if seo:  # the SEO step: its copy if the copywriter did not write it, and always its backlinks
        extra = seo_pieces(seo)
        if any(p["group"] == "seo" for p in pieces):
            extra = [p for p in extra if p["id"] == "backlinks"]
        pieces += extra

    def first_line(ps, prefer=None):
        for p in ([x for x in ps if x["id"] == prefer] or ps)[:1]:
            f = next((f for f in p["fields"] if f["label"].lower().startswith(("headline", "keyword"))), p["fields"][0])
            return {"piece": p["id"], "label": f["label"], "main": f["main"], "second": f["second"]}
        return None
    lead = first_line([p for p in pieces if p["group"] == "ads"], lead_id)
    # Copy beyond the ads (SEO, and any later kind): one Recommendation card field each, in the order listed.
    names, groups = LAB.get("copy_groups") or {}, []
    for g in [p["group"] for p in pieces if p["group"] != "ads"]:
        if g not in [x["key"] for x in groups]:
            mine = [p for p in pieces if p["group"] == g]
            groups.append({"key": g, "label": names.get(g) or g.replace("_", " ").capitalize(), "lead": first_line(mine),
                           "pieces": [p["id"] for p in mine]})
    return pieces, lead, how, groups


def build_story(b, st, docs, steps_by_key, rec, sim_options, sim_meta):
    """Six front-page cards (dashboard-plan.md 1.4): what we recommend, why, and evidence links.
    Every value comes from a run file; a value the run should have but does not is MISSING; a
    value assembled from other fields is listed under "derived" with how."""
    def data(key):
        return ((docs.get(key) or {}).get("data")) or {}

    story = data("10-recommendation").get("story") or {}
    rows = []

    # 1. Research: who we researched, 3 key findings, which research was partial.
    r = {"key": "research", "n": 1, "title": "Research",
         "evidence": [ev(k) for k in RESEARCH_STEPS] + [ev(None, "All sources", "evidence")]}
    who = []
    comps = [c.get("name") for c in data("01-competitors").get("competitors") or [] if c.get("name")]
    if comps:
        who.append("Competitors (%d): %s" % (len(comps), ", ".join(comps)))
    for key, what in (("04-market", "Market: demand, buyer language and channel costs"),
                      ("05-brand", "Brand: %s's own channels" % (b.company or "the company"))):
        if key in docs and docs[key]:
            who.append("%s (%s, %d sources)" % (what, key, len(docs[key].get("sources") or [])))
    if who:
        r["recommend"] = who
        derived(r, "recommend", "competitor names from 01-competitors.json data.competitors in rank "
                                "order; source counts from 04-market.json and 05-brand.json")
    else:
        missing(r, "recommend", "no competitor list and no market or brand file")
    findings = [f for f in (story.get("research") or {}).get("findings") or [] if f]
    r["based_on"] = []
    if findings:
        r["why"] = [why_of(f)[0] for f in findings]
        for f in findings:
            r["based_on"].extend(why_of(f)[1])
        if len(findings) != 3:
            b.warn("10-recommendation", "story.research.findings has %d findings (should be 3)" % len(findings))
    else:
        missing(r, "why", STORY_NO_FIELD % ("10-recommendation.json", "story.research.findings"))
    partial = []
    for k in RESEARCH_STEPS:
        s = steps_by_key.get(k) or {}
        out = (s.get("state") or {}).get("output") or s.get("file_status")
        if out in ("partial", "blocked"):
            note = re.sub(r"^(partial|blocked):\s*", "", (s.get("state") or {}).get("note") or "")
            partial.append("%s %s" % (k[:2], note) if note else k[:2])
    r["partial_count"] = len(partial)
    r["research_count"] = len(RESEARCH_STEPS)
    if (story.get("research") or {}).get("partial"):
        r["partial"] = story["research"]["partial"]
    else:
        r["partial"] = ("; ".join(partial) if partial else "none: every research step complete")
        derived(r, "partial", "steps whose output status is partial or blocked, with the coordinator's "
                              "note from state.json")
    rows.append(r)

    # 2. Messaging: message and audience, and why.
    s6 = data("06-strategy")
    r = {"key": "messaging", "n": 2, "title": "Messaging", "evidence": [ev("06-strategy")]}
    r["recommend"] = s6.get("message")
    if not r["recommend"]:
        missing(r, "recommend", "no message in 06-strategy.json")
    aud = s6.get("audience")
    if isinstance(aud, dict):
        parts = [aud.get("role"), aud.get("industry"), aud.get("company_size"),
                 ", ".join(aud.get("countries") or []) or None]
        r["audience"] = " · ".join(p for p in parts if p)
        derived(r, "audience", "06-strategy.json data.audience: role · industry · company size · countries")
    else:
        r["audience"] = aud
        if not aud:
            missing(r, "audience", "no audience in 06-strategy.json")
    r["why"], r["based_on"] = why_of(s6.get("message_why"))
    if not r["why"]:
        missing(r, "why", STORY_NO_FIELD % ("06-strategy.json", "message_why"))
    rows.append(r)

    # 3. Copy: the recommended ad (main language + second market version), why this hook and CTA.
    # Keys `main`/`second`; runs before company folders wrote `de`/`en`.
    c7 = data("07-copy")
    r = {"key": "copy", "n": 3, "title": "Copy", "evidence": [ev("07-copy"), ev("07-verify")]}
    sc = story.get("copy") or {}
    rc = sc.get("recommend") or {}
    r["based_on"] = list(sc.get("based_on") or [])
    if rc:
        de = rc.get("main") or rc.get("de") or {}
        en = rc.get("second") or rc.get("en") or {}
        langs = rc.get("languages") or ({"main": "de", "second": "en"} if "de" in rc else {})
        r["recommend"] = "%s%s" % (rc.get("piece") or "copy",
                                   " for option %s" % rc["for_option"] if rc.get("for_option") else "")
        r["ad"] = {"id": rc.get("piece"), "name": rc.get("piece"), "fields": copy_fields(de, en),
                   "headline": de.get("headline"), "headline_en": en.get("headline")}
        r["ad"]["languages"] = langs
        if not en and (langs.get("second") or "main" not in rc):
            missing(r["ad"], "headline_en", "no second market version in story.copy.recommend")
        elif not en:
            absent(r["ad"], "headline_en", "the inputs file names no second market language")
    else:
        missing(r, "recommend", "which copy runs with the chosen option: "
                                + STORY_NO_FIELD % ("10-recommendation.json", "story.copy.recommend"))
    pieces, lead, how, groups = read_copy(c7, data("06b-seo") or data("04-market").get("seo") or {})  # V90: SEO research in 04
    plan = organic_summary(data("06-strategy").get("organic"))
    if plan and not any(g["key"] == "organic" for g in groups):  # V59: an organic plan without organic copy still has its field
        groups.append({"key": "organic", "label": (LAB.get("copy_groups") or {}).get("organic") or "Organic", "lead": None, "pieces": []})
    for g in groups:  # V28: the Organic field is a summary of the organic plan, never a post draft's first line
        if g["key"] == "organic":
            g["lead"] = {"piece": None, "label": "Plan", "main": plan, "second": None} if plan else None
    r["variants"], r["lead"], r["groups"] = pieces, lead, groups  # every piece; the card's first line; SEO etc.
    no_copy = ((st.get("setup") or {}).get("copy") == "none")  # the user chose a run without copy at Setup
    r["no_copy"] = no_copy
    if pieces:
        derived(r, "variants", how)
    elif no_copy:
        absent(r, "variants", "Copy: not part of this run (chosen at Setup)")
    else:
        missing(r, "variants", "no copy in 07-copy.json")
        b.error("07-copy", "no copy: 07-copy.json has no data.copy and no copy fields the dashboard can show "
                           "(Copy is always shown unless Setup records copy: none)")
    if c7.get("test_variable") or c7.get("test_channel"):
        r["test"] = "%s A/B test on %s" % ((c7.get("test_variable") or "?").capitalize(),
                                          c7.get("test_channel") or "?")
        derived(r, "test", "07-copy.json data.test_variable and data.test_channel")
    hook, hb = why_of(c7.get("hook_why"))
    if hook:
        r["why"] = hook
        r["based_on"].extend(hb)
    elif c7.get("hypothesis"):
        r["why"] = c7["hypothesis"]
        derived(r, "why", "07-copy.json has no hook_why; data.hypothesis used: why two hooks are "
                          "tested, not why one hook was chosen")
    else:
        missing(r, "why", STORY_NO_FIELD % ("07-copy.json", "hook_why"))
    r["why_cta"], cb = why_of(c7.get("cta_why"))
    r["based_on"].extend(cb)
    if not r["why_cta"]:
        missing(r, "why_cta", STORY_NO_FIELD % ("07-copy.json", "cta_why"))
    rows.append(r)

    # 4. Channel: the channel, why, and the options it beat.
    r = {"key": "channel", "n": 4, "title": "Channel",
         "evidence": [ev("06-strategy"), ev("08-media-plan"), ev("08-simulation"),
                      ev(None, "Simulation", "simulation")]}
    r["recommend"] = rec.get("channel")
    if not r["recommend"]:
        missing(r, "recommend", "no channel in 10-recommendation.json")
    mains = [o for o in sim_options if o.get("variant") == "main"]
    chosen = [o for o in mains if o.get("chosen")]
    others = [o for o in mains if not o.get("chosen")]
    cur = (sim_meta.get("ceiling") or {}).get("currency") or rec.get("currency") or "EUR"
    cw, r["based_on"] = why_of(data("06-strategy").get("channel_why"))
    if chosen and chosen[0].get("cost_per_mql_p50") is not None:
        c = chosen[0]
        p50s = [o.get("cost_per_mql_p50") for o in mains if o.get("cost_per_mql_p50") is not None]
        rank = ("the lowest of the %d simulated options" % len(mains)
                if c["cost_per_mql_p50"] == min(p50s) else "not the lowest of the simulated options")
        r["why"] = ("Simulated P50 cost per MQL %s, %s; %s of runs under the %s ceiling."
                    % (money(c["cost_per_mql_p50"], cur), rank,
                       "%d%%" % round(100 * c["prob_under_ceiling"]) if c.get("prob_under_ceiling") is not None else "an unknown share",
                       money((sim_meta.get("ceiling") or {}).get("value"), cur) or "?"))
        derived(r, "why", ("first line: 06-strategy.json channel_why; " if cw else "") +
                          "simulation line compares the chosen option with the other options in "
                          "sim_options (08-simulation.json)")
        if cw:
            r["why"] = [cw, r["why"]]
    elif cw:
        r["why"] = cw
    else:
        missing(r, "why", "chosen option not found in the simulation and no channel_why in 06-strategy.json")
    beat = []
    for o in others:
        beat.append("%s: P50 cost per MQL %s, %s of runs under the ceiling"
                    % (o.get("label") or o.get("option"), money(o.get("cost_per_mql_p50"), cur) or "?",
                       "%d%%" % round(100 * o["prob_under_ceiling"]) if o.get("prob_under_ceiling") is not None else "?"))
    rejected = data("06-strategy").get("channels_rejected") or []
    for x in rejected:
        beat.append("Rejected at strategy: %s: %s" % (x.get("channel"), x.get("why_not")))
        r["based_on"].extend(x.get("based_on") or [])
    if not rejected and data("06-strategy").get("alternative"):
        beat.append("Rejected at strategy: " + data("06-strategy")["alternative"])
    r["beat"] = beat
    if beat:
        derived(r, "beat", "other simulated options (08-simulation.json) and 06-strategy.json " +
                           ("channels_rejected" if rejected else "data.alternative"))
    else:
        missing(r, "beat", "no other options recorded")
    rows.append(r)

    # 5. Budget and expected result.
    r = {"key": "budget", "n": 5, "title": "Budget and expected result",
         "evidence": [ev("08-media-plan"), ev("08-simulation"), ev(None, "Simulation", "simulation")]}
    for f in ("currency", "budget_total", "budget_daily", "days", "mql_p10", "mql_p50", "mql_p90",
              "cost_per_mql_p10", "cost_per_mql_p50", "cost_per_mql_p90", "prob_under_ceiling",
              "target_status"):
        r[f] = rec.get(f)
        if f in (rec.get("missing") or {}):
            missing(r, f, rec["missing"][f])
    if r["prob_under_ceiling"] is not None:
        r["prob_under_ceiling_pct"] = int(round(100 * r["prob_under_ceiling"]))
        derived(r, "prob_under_ceiling_pct", "share of simulated runs under the ceiling (%s), as a "
                                             "rounded percent" % r["prob_under_ceiling"])
    else:
        missing(r, "prob_under_ceiling_pct", "share under the ceiling not known")
    r["ceiling_value"] = (sim_meta.get("ceiling") or {}).get("value")
    if r["ceiling_value"] is None:
        missing(r, "ceiling_value", "ceiling value not known")
    r["recommend"] = rec.get("option")
    if not r["recommend"]:
        missing(r, "recommend", "no option in 10-recommendation.json")
    cp4 = ((st.get("checkpoints") or {}).get(budget_cp(st)) or {})
    if cp4.get("showings"):
        cp4 = ((cp4["showings"][-1] or {}).get("answer") or {})
    if cp4.get("decision"):
        r["why"] = "Chosen at checkpoint %s (rating %s): %s" % (budget_cp(st), cp4.get("rating"), cp4["decision"])
        derived(r, "why", "the budget checkpoint's answer in state.json")
    else:
        missing(r, "why", "no budget checkpoint answer in state.json")
    if rec.get("learning_test_note"):
        r["note"] = rec["learning_test_note"]
    breakeven_line(r, chosen[0] if chosen else None, cur)
    rows.append(r)

    # 6. Final recommendation.
    r = {"key": "final", "n": 6, "title": "Final recommendation",
         "evidence": [ev("10-recommendation"), ev("09-monitor")]}
    r["recommend"] = rec.get("headline")
    if "headline" in (rec.get("derived") or {}):
        derived(r, "recommend", rec["derived"]["headline"] + " of 10-recommendation.json")
    if not r["recommend"]:
        missing(r, "recommend", "no headline or summary in 10-recommendation.json")
    conds = rec.get("conditions") or []
    if conds:
        r["why"] = "Conditional on: %s.%s" % ("; ".join(conds),
                                             " Otherwise: %s." % rec["fallback"] if rec.get("fallback") else "")
        derived(r, "why", "budget_choice conditions and fallback in state.json")
    else:
        missing(r, "why", "no conditions recorded for the choice")
    r["confirm"] = rec.get("to_confirm") or []
    if not r["confirm"]:
        missing(r, "confirm", "no to_confirm list in 10-recommendation.json")
    r["assumptions"] = (rec.get("top_sensitivities") or [])[:3]
    if not r["assumptions"]:
        missing(r, "assumptions", "no top_sensitivities in 10-recommendation.json")
    rows.append(r)

    for row in rows:
        if not row["evidence"]:
            b.error("story", "card %s has no evidence link" % row["key"])
    return rows


# ---------------------------------------------------------------- front page (briefing)

# The rail: the run's steps from the lab map. Each names its name, the step files it summarises, the
# checkpoint that decided it (None: no checkpoint), the step the lab opens on, and the small chart its
# pop-up draws.
RAIL = LAB["rail"]
CURRENCY_SIGN = {"EUR": "€", "USD": "$", "GBP": "£"}
DETAIL_MAX = 3
CONFIRM_MAX = 5


def sym(v, cur):
    """A money figure as the front page writes it in a sentence: €5,200 (or CHF 5,200)."""
    if v is None:
        return None
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    num = "{:,}".format(v) if isinstance(v, (int, float)) else str(v)
    s = CURRENCY_SIGN.get(cur or "")
    return s + num if s else "%s %s" % (cur or "", num)


def inputs_tables(b):
    """Company name, product lines and the MQL definition's status from the company's inputs file
    (the current file: it may have changed since the run). {} when there is none."""
    if not b.company:
        return {}
    p = os.path.join(b.project, "companies", b.company, "inputs.md")
    if not os.path.exists(p):
        p = os.path.join(b.project, "brand", "%s-inputs.md" % b.company)
    text = b.read_text(p) if os.path.exists(p) else None
    if not text:
        return {}
    out = {"path": os.path.relpath(p, b.project), "products": {}}
    section = None
    for line in text.splitlines():
        if line.startswith("## "):
            section = line[3:].strip().lower()
            continue
        if not line.startswith("|") or set(line.replace("|", "").strip()) <= {"-", " ", ":"}:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if section == "company profile" and len(cells) >= 2:
            if cells[0].lower() == "company name":
                out["company_name"] = cells[1]
            elif re.match(r"^[a-z0-9][a-z0-9-]*$", cells[0]) and len(cells) >= 3 and cells[0] != "slug":
                out["products"][cells[0]] = cells[1]
        elif section and section.startswith("1.") and len(cells) >= 2 and cells[0].lower() != "value":
            out.setdefault("mql_status", cells[1])
            out.setdefault("mql_definition", cells[0])
    return out


def campaign_product(b, run, docs, inputs):
    """(slug, name, how). The run's product, else the strategist's, else the one product line
    whose name the strategy's headline or first summary bullet names."""
    s6 = docs.get("06-strategy") or {}
    names = inputs.get("products") or {}
    for p in ((docs.get("05-brand") or {}).get("data") or {}).get("products") or []:
        if isinstance(p, dict) and p.get("product") and p.get("name"):
            names.setdefault(p["product"], p["name"])
    if run.get("product") and run["product"] not in ("all", "main"):
        slug, how = run["product"], "the run's product in state.json"
    elif (s6.get("data") or {}).get("product"):
        slug, how = s6["data"]["product"], "06-strategy.json data.product"
        if isinstance(slug, list):  # shortcut: several flagships, the first one names the campaign product
            slug = slug[0] if slug else None
    else:
        text = " ".join(filter(None, [s6.get("headline"), (s6.get("summary") or [""])[0]]))
        hits = [k for k, n in names.items() if re.search(r"\b%s\b" % re.escape(n), text)]
        if len(hits) != 1:
            return None, None, None
        slug, how = hits[0], ("state.json has no product (written before company folders): the one "
                              "product line named in 06-strategy.json's first summary bullet")
    return slug, names.get(slug) or slug, how


MONEY_CTX = re.compile(r"cost per MQL|per MQL|cost per lead|\bCPL\b|\bspend|budget|price|ceiling|\bcap\b", re.I)
NOT_MONEY = (r"clicks|runs|MQLs?|days?|ads|matches|%|h\b|hours|followers|repos|subscribers|pageviews|views|K\b|k\b|"
             r"leads|impressions|keywords|posts|words|characters|chars|people|employees|seats|visits|visitors|deals|reached|reach")


def money_eur(t):
    """All money with €: "EUR 271" -> "€271", a range after a € figure gets € too, and in a line about
    money a bare amount of 100 or more becomes € (years, counts with a unit and dates stay as they are)."""
    t = re.sub(r"\bEUR\s?(?=\d)", "€", str(t))
    rng = lambda t: re.sub(r"(€[\d,.]+k?\s*\()(\d[\d,]*)([–-])(\d[\d,]*)\)", "\\1€\\2\\3€\\4)", t)
    t = rng(t)
    if "€" in t or re.search(r"cost per MQL|per MQL|cost per lead|\bCPL\b", t, re.I):  # a line about money
        def add(m):
            v = int(m.group(1).replace(",", ""))
            return m.group(0) if 1900 <= v <= 2100 else "€" + m.group(1)
        t = rng(re.sub(r"(?<![€$£\d.,:/#–-])(\d{3}(?:,\d{3})+|\d{3,})(?![\d–-]|[,.]\d|\s*/|\s*(?:%s)|(?:\s+[\w-]+){1,2}\s+(?:%s))" % (NOT_MONEY, NOT_MONEY), add, t))
    return t


def plain_line(t, sim_options, cur=None, f=None):
    """A result line in plain words: € not EUR, ranges with an en dash, option ids as their budget,
    simulation input names in words, finding IDs dropped."""
    t = re.sub(r"\bEUR\s?(?=\d)", "€", str(t))
    t = re.sub(r"(?<![\d-])(\d[\d,]*)-(\d[\d,]*)(?![\d-])", "\\1–\\2", t)  # ranges, not dates
    for o in sim_options:
        oid = o.get("option")
        if o.get("variant") == "main" and oid and "-" in oid and o.get("budget"):
            name = "the %s option" % sym(int(o["budget"]), cur or "EUR")  # V182: the run's own currency
            t = re.sub(r"\b(?:the )?option %s\b" % re.escape(oid), name, t)
            t = re.sub(r"\b%s\b" % re.escape(oid), name, t)
    t = re.sub(r"\b(click_to_lead|lead_to_mql|cpc)\b",
               lambda m: {"click_to_lead": "click-to-lead rate", "lead_to_mql": "lead-to-MQL rate",
                          "cpc": "cost per click"}[m.group(1)], t)
    t = re.sub(r"\b([a-z]+(?:_[a-z]+)+)\b", lambda m: m.group(1).replace("_", " "), t)
    t = re.sub(r"\s*\((?:[0-9]{2}[a-z]?-[FD]\d+[,; ]*)+\)", "", t)
    t = money_eur(t).strip()
    return in_run_currency(t, cur, f or {})


def in_run_currency(t, cur, f):
    """V194: a step line says money in the run's currency. In a USD run a euro figure is converted with the run's own
    recorded EUR/USD rate and keeps its original beside it ("≈$500–973 / €467–908"); the run's own budget written in
    euros is the budget (its symbol only). No rate: left as written."""
    if cur != "USD" or "€" not in t:
        return t
    rate, budget = f.get("fx_eur_usd"), f.get("budget_total")

    def num(s):
        return float(s.replace(",", ""))

    def conv(m):
        a, b = m.group(1), m.group(2)
        if budget is not None and not b and abs(num(a) - float(budget)) < 0.5:
            return "$" + a
        if not rate:
            return m.group(0)
        fmt = lambda v: ("%.1f" % (num(v) * rate)) if num(v) * rate < 20 else "{:,}".format(int(round(num(v) * rate)))  # D5
        return "≈$%s%s / %s" % (fmt(a), "–" + fmt(b) if b else "", m.group(0))
    return re.sub(r"€\s?(\d[\d,]*(?:\.\d+)?)(?:\s?–\s?(\d[\d,]*(?:\.\d+)?))?", conv, t)


# A line about the lab's own files or gaps, not a suggestion for the campaign (Suggest never shows one).
INTERNAL_NOTE = re.compile(r"\.json\b|\braw/|\bMISSING\b|\bNot found:|\bCould not be read:|\bnot produced\b|\bfile\b|\bscript\b|\bgap\b", re.I)
STALE = re.compile(r"\bpending\b|\bnot ready\b|\boption not found\b|\bstep not ready\b", re.I)


def rail_visual(step_file, data, view, f, cur):
    """One small visual for a pop-up that has no chart of its own, from the step's real numbers only:
    bars where the step counts something, else a row of 2-3 key figures. None when nothing is there."""
    return step_visual(step_file, data, f, cur) or figures_visual(view)


def rule_label(r):
    """A stop rule in plain words: the agent's label, else the strategy rule it approximates, else its id."""
    if r.get("label"):
        return money_eur(str(r["label"]))
    m = re.search(r"approx\.? of (?:the )?(?:strategy'?s? )?([^;)]+)", str(r.get("rule") or ""))
    if m:
        t = money_eur(m.group(1).strip())
        return t[:1].upper() + t[1:]
    t = str(r.get("rule") or "").split(" (")[0].replace("-", " ").replace("_", " ").strip()
    return re.sub(r"\bmql\b", "MQL", t[:1].upper() + t[1:])


def step_visual(step_file, data, f, cur):
    if step_file == "07-verify":
        c = data.get("counts") or {}
        rows = [{"label": k.capitalize(), "value": c[k]} for k in ("pass", "fail", "unknown") if isinstance(c.get(k), (int, float))]
        return {"kind": "bars", "title": "Claims checked", "rows": rows} if rows else None
    if step_file == "06b-seo":
        n = {}
        for k in data.get("keywords") or []:
            if isinstance(k, dict) and k.get("page"):
                n[k["page"]] = n.get(k["page"], 0) + 1
        rows = [{"label": p[:1].upper() + p[1:], "value": v} for p, v in sorted(n.items(), key=lambda x: -x[1])]
        return {"kind": "bars", "title": "Keywords per page", "rows": rows} if rows else None
    if step_file == "01-competitors":
        n = {}
        for c in data.get("competitors") or []:
            if isinstance(c, dict) and c.get("segment"):
                n[c["segment"]] = n.get(c["segment"], 0) + 1
        rows = [{"label": s, "value": v} for s, v in n.items()]
        return {"kind": "bars", "title": "Competitors per segment", "rows": rows} if rows else None
    if step_file == "09-monitor":
        opts = data.get("options") or []
        o = next((x for x in opts if x.get("id") == f.get("option_id")), opts[0] if opts else {})
        rows = [{"label": rule_label(r), "value": round(100 * r["share"]), "text": "%d%%" % round(100 * r["share"])}
                for r in o.get("stop_rules") or [] if isinstance(r, dict) and isinstance(r.get("share"), (int, float))]
        return {"kind": "bars", "title": "Stop rules: share of runs where each fires", "rows": rows} if rows else None
    if step_file == "10-recommendation":
        aw = f.get("goal") == "awareness"
        items = [("Budget", sym(f["budget_total"], cur) if f.get("budget_total") is not None else None)] + (
            [("Reach (P50)", "{:,}".format(f["reach_p50"]) if f.get("reach_p50") is not None else None),
             ("New visitors (P50)", "{:,}".format(f["new_visitors_p50"]) if f.get("new_visitors_p50") is not None else None)] if aw else
            [("MQLs (P50)", "{:,}".format(int(round(f["mql_p50"]))) if f.get("mql_p50") is not None else None),
             ("Cost per MQL (P50)", sym(f["cost_per_mql_p50"], cur) if f.get("cost_per_mql_p50") is not None else None),
             ("Chance under ceiling", "%s%%" % f["prob_under_ceiling_pct"] if f.get("prob_under_ceiling_pct") is not None else None)])
        items = [{"label": a, "value": v} for a, v in items if v is not None]
        return {"kind": "figures", "items": items} if len(items) >= 2 else None
    if step_file == "06-strategy" and f.get("budget_total") is not None:
        items = [("Test budget", sym(f["budget_total"], cur)), ("Live days", f.get("days")),
                 ("Ceiling per MQL", sym(f["ceiling_value"], cur) if f.get("ceiling_value") is not None else None)]
        return {"kind": "figures", "items": [{"label": a, "value": str(b)} for a, b in items if b is not None]}
    return None


CASE = {}  # lower-case word -> the run's own casing (TLDR, AI), filled per build from 06-strategy channels


def recase(label):
    return re.sub(r"[A-Za-z]+", lambda m: CASE.get(m.group(0).lower(), m.group(0)), label)


def figures_visual(view):
    nums = [k for k in (view or {}).get("key_numbers") or [] if isinstance(k, dict) and isinstance(k.get("value"), (int, float))]
    if nums:
        return {"kind": "figures", "items": [{"label": recase(str(k["name"]).replace("_", " ").capitalize()),
                                              "value": "{:,}".format(k["value"])} for k in nums[:3]]}
    items = [("Findings", len((view or {}).get("key_findings") or [])), ("Decisions", len((view or {}).get("decisions") or [])),
             ("Sources", (view or {}).get("sources_count"))]
    items = [{"label": a, "value": str(b)} for a, b in items if isinstance(b, int) and b > 0]
    return {"kind": "figures", "items": items} if items else None


def key_results(texts, sim_options, f, first=(), found=None):
    """3-5 plain lines from the step's headline, findings and summary, without near-duplicates (same
    words, two shared figures or a shared date, two shared rates). In a mixed run a line about cost
    per MQL may quote only the paid-media figures (and the ceiling, target and budgets)."""
    mains = [o for o in sim_options if o.get("variant") == "main"]
    allowed = None
    if any(o.get("basis") for o in mains):
        allowed = {v for o in mains for v in (o.get("cost_per_mql_p10"), o.get("cost_per_mql_p50"),
                                                  o.get("cost_per_mql_p90"), o.get("budget"))}
        allowed |= {f.get(k) for k in ("ceiling_value", "target_low", "target_high", "budget_total")}
        allowed = {int(round(v)) for v in allowed if isinstance(v, (int, float))}
    stop = {"the", "and", "for", "with", "per", "its", "are", "not", "but", "from", "this", "that"}
    out, seen = [], []
    def sig(t):
        w = {x for x in re.findall(r"[a-z]+", t.lower()) if x not in stop and len(x) > 2}
        n = {x.replace(",", "") for x in re.findall(r"\d[\d,]*", t) if int(x.replace(",", "")) >= 100}
        n |= {"d:" + x for x in re.findall(r"\d{4}-\d{2}-\d{2}", t)}
        return w, n, set(re.findall(r"[a-z]+-to-[a-z]+", t.lower()))
    if found:
        seen.append(sig(plain_line(found, sim_options, f.get("currency"), f)))  # never repeat the Found line
    for i, t in enumerate(list(first) + list(texts)):
        lead = i < len(first)  # lines built from the data: always kept
        t = plain_line(t, sim_options, f.get("currency"), f)
        if re.search(r"\b[A-Z]{1,2}\d{1,2}\b\s+\d+(?:/\d+)?", t) or (not lead and STALE.search(t)):
            continue  # field codes such as "D1 86/86"; stale "pending / not ready" lines
        if not lead and allowed is not None and (
                re.search(r"\bblended\b|\bcombined\b|total cost|rank correlation", t, re.I) or
                (re.search(r"MQL|P50|cost", t) and any(int(x.replace(",", "")) not in allowed
                                                        for x in re.findall(r"€(\d[\d,]*)", t)))):
            continue  # another basis than the page's paid-media numbers
        w, n, c = sig(t)
        if not lead and any(len(w & x) / max(1, len(w | x)) >= 0.35 or len(n & m) + len({y for y in n & m if y.startswith("d:")}) >= 2
                            or len(c & k) >= 2 for x, m, k in seen):
            continue
        seen.append((w, n, c))
        out.append(t[:1].upper() + t[1:])
        if len(out) == 5:
            break
    return out


def assumption_label(name, names="", lead="lead"):
    """lead_to_mql -> Lead-to-MQL rate, cpc -> Cost per click (a simulation input's name in words).
    names: text holding the run's channel names, so a part keeps its real casing (V26: tldr-ai -> TLDR AI);
    lead: the run's word for a lead (V25: sign-up)."""
    if "." in name:  # a part's input, e.g. paid.cpc or linkedin-uk.click_to_lead -> "Cost per click (paid)"
        part, name = name.split(".", 1)
        known = {"linkedin": "LinkedIn", "google": "Google", "uk": "UK", "us": "US", "eu": "EU", "seo": "SEO", "pr": "PR",
                 "ai": "AI", "b2b": "B2B", "dach": "DACH", "api": "API"}  # V173: an acronym part stays an acronym ("PR", not "Pr")
        words = " ".join(known.get(w, w) for w in re.split(r"[-_ ]+", part) if w)
        real = re.search(r"(?<!\w)%s(?!\w)" % re.escape(words).replace(r"\ ", r"[\s_-]+"), names or "", re.I)
        words = real.group(0) if real else words[:1].upper() + words[1:]
        return "%s (%s)" % (assumption_label(name, lead=lead), words)
    words = {"cpc": "cost per click", "ctr": "click-through rate", "cpm": "cost per 1,000 impressions",
             "cpl": "cost per lead"}.get(name)
    if words is None:
        words = re.sub(r"\bmql\b", "MQL", name.replace("_to_", "-to-").replace("_", " "))
        if "-to-" in words:
            words += " rate"
    words = re.sub(r"\blead\b", lead, words)
    return words[0].upper() + words[1:]


def definitions(text):
    """{"lead": ..., "mql": ...} from a definition line ("Lead = an API sign-up (…). MQL = a sign-up that buys credits.")."""
    out = {}
    for k, w in (("lead", "lead"), ("mql", "MQL")):
        m = re.search(r"\b%s\s*(?:=|is)\s+(.+?)(?:\.\s|\.?$|;)" % w, text or "", re.I)
        if m:
            out[k] = m.group(1).strip()
    return out


def lead_word(definition):
    """The run's word for a lead: the head noun of its definition ("an API sign-up (an account …)" -> "sign-up").
    shortcut: the last word before any bracket or clause; upgrade if a definition puts its noun first ("sign-up by …")."""
    d = re.split(r"\s+(?:that|who|which|with|by|from)\b|[(,]", definition or "")[0].strip()
    return (d.split() or ["lead"])[-1].lower()


def checkpoint_answer(st, n):
    """The last answer at checkpoint n: (decision, rating), or (None, None)."""
    cp = (st.get("checkpoints") or {}).get(n) or {}
    if cp.get("showings"):
        ans = (cp["showings"][-1] or {}).get("answer") or {}
        return ans.get("decision"), ans.get("rating")
    return cp.get("decision"), cp.get("rating")


AW_HOW = "10-recommendation.json expected reach and new visitors, and the budget (awareness)"


def fallback_option(fallback, mains):
    """The simulated option the budget choice falls back to, named by its id or 'option N'."""
    if not fallback:
        return None
    text = str(fallback).lower()
    for o in mains:
        if o.get("chosen"):
            continue
        if o.get("option") and re.match(r"\s*%s\b" % re.escape(str(o["option"]).lower()), text):
            return o
    m = re.search(r"option\s+(\d+)", text)
    if m:
        for o in mains:
            if o.get("number") == int(m.group(1)) and not o.get("chosen"):
                return o
    return None


def key_metrics(main, setup, word="lead"):
    """V76: "Reach", "New visitors", "Frequency" ...: a label each (first letter capital, the run's lead word), a combined
    label split ("Reach and new visitors" is two), and each metric once whatever its case."""
    out, seen = [], set()
    for m in list(main) + list(setup):
        for part in re.split(r"\s+and\s+", str(m).strip()):  # main or Setup's: a combined label is split either way
            if word != "lead":
                part = re.sub(r"\b([Ll])eads?\b", lambda x: (word.capitalize() if x.group(1) == "L" else word) + ("s" if x.group(0).endswith("s") else ""), part)
            label = part[:1].upper() + part[1:]
            if label and label.lower() not in seen:
                seen.add(label.lower())
                out.append(label)
    return out


FORMAT_CHANNEL = [  # V173: a format belongs to the channel that sells it, never to whichever channel sits at its index
    (r"thought leader|sponsored content|lead gen form|conversation ad|inmail", "LinkedIn"),
    (r"press release|wire", "pressetext"), (r"responsive search|search ad", "Google"),
]


def name_re(c):
    """V178: a channel's name as a word, or its singular ("Newsletters" names "Newsletter sends", "EthicalAds" itself)."""
    alt = [re.escape(c)] + ([re.escape(c[:-1])] if len(c) > 4 and c.lower().endswith("s") else [])
    return r"\b(?:%s)\b" % "|".join(alt)


def paired_formats(channels, formats, strategy, base):
    """V173: each format named with its own channel. Start from the plan's order (one format per simulated part, V160);
    a format that names a channel, or a kind only one channel sells (FORMAT_CHANNEL), takes that channel; then a plan
    channel no format names joins the format the strategy's own text puts it with ("t3n sponsored post"), so a
    channel never loses its format to its neighbour's."""
    if not channels or not formats:
        return None
    out = []
    for m, own in zip(formats, base):
        sure = [c for c in channels if re.search(name_re(c), m, re.I)] or \
               [c for pat, ch in FORMAT_CHANNEL if re.search(pat, m, re.I) for c in channels if c.lower() == ch.lower()]
        out.append(list(sure or own))
    text = " ".join(str(strategy.get(k) or "") for k in ("channel", "format"))
    named = {c for o in out for c in o}
    for c in [c for c in channels if c not in named]:
        for i, m in enumerate(formats):
            kind = re.escape(m.split()[0].rstrip("s").lower())
            if re.search(r"sponsor|article|advertorial", m, re.I):
                kind = r"(?:%s|advertorial|sponsored|article)" % kind
            if re.search(r"\b%s\b[^,;.]{0,40}\b%s|\b%s[^,;.]{0,40}\b%s\b" % (re.escape(c), kind, kind, re.escape(c)), text, re.I):
                out[i].append(c)
                break
    return ["%s (%s)" % (m, ", ".join(o)) for m, o in zip(formats, out) if o]  # a format the chosen option doesn't run is left out


# V174: the visitor-to-MQL default (playbook §6, "MQLs on an awareness run"): visitor to lead 1.1-1.9% (First Page Sage,
# B2B conversion rates, 2025) times lead to MQL 19-41% (First Page Sage, lead-to-MQL by channel, 2025-08-01)
MQL_DEFAULT = {"click_to_lead": {"low": 0.011, "high": 0.019, "source": "playbook default: First Page Sage B2B conversion rates, 2025"},
               "lead_to_mql": {"low": 0.19, "high": 0.41, "source": "playbook default: First Page Sage lead-to-MQL by channel, 2025-08-01"}}


DEFAULT_FREQUENCY = (1.2, 2.0)  # V175: impressions per person when a run simulated impressions but no reach (labelled)


def reach_estimate(f, raw_opt):
    """V175: an awareness run never leaves reach or frequency "—" when the simulation can say something. Reach = the
    chosen option's paid channels' simulated reach added up (cl-simulate: LinkedIn from budget / CPM, a sponsored article
    from its views per placement, PR from placements x reach per placement, each a range); overlap between channels is
    not removed, so it is labelled an estimate. Frequency = impressions / reach. With impressions but no reach, reach =
    impressions / DEFAULT_FREQUENCY (labelled). Nothing to go on: left as it is (the page shows "—")."""
    paid = ((raw_opt.get("parts") or {}).get("paid") or raw_opt) if raw_opt else {}
    mix = [m.get("results") or {} for m in paid.get("mix") or []] or [paid.get("results") or {}]
    def tot(key):
        vals = [(r.get(key) or {}) for r in mix if isinstance(r.get(key), dict)]
        return {q: sum(v.get(q) or 0 for v in vals) for q in ("p10", "p50", "p90")} if vals else None
    reach, imp = tot("reach"), tot("impressions")
    basis = None
    if f.get("reach_p50") is None and reach and reach["p50"]:
        for q in reach:
            f["reach_" + q] = int(round(reach[q]))
        basis = "Estimate: each paid channel's simulated reach added up (%d channels; overlap between them not removed)" % len(mix)
    elif f.get("reach_p50") is None and imp and imp["p50"]:
        lo, hi = DEFAULT_FREQUENCY
        f["reach_p10"], f["reach_p50"], f["reach_p90"] = int(imp["p10"] / hi), int(imp["p50"] / ((lo + hi) / 2)), int(imp["p90"] / lo)
        basis = "Estimate: simulated impressions / a default frequency of %s–%s (no reach in the simulation)" % (lo, hi)
    if basis:
        f["reach_basis"] = basis
        derived(f, "reach", basis)
    if "frequency" in [str(k).lower() for k in f.get("key_metrics") or []] and imp and f.get("reach_p50"):
        fq = sorted(imp[q] / f["reach_" + q] for q in ("p10", "p50", "p90") if f.get("reach_" + q))
        if len(fq) == 3:
            f["frequency_p10"], f["frequency_p50"], f["frequency_p90"] = [round(x, 2) for x in (fq[0], imp["p50"] / f["reach_p50"], fq[2])]
            f["frequency_basis"] = "Estimate: simulated impressions / " + ("the estimated reach" if basis else "simulated reach")
            derived(f, "frequency", f["frequency_basis"])


PICKUP_DEFAULT = (1, 4)  # V176: dated earned items per press release when the PR plan gives no figure (labelled)


def pr_placements(b, raw_opt):
    """V178: (low, high) PR placements the chosen option buys: its PR part's budget / price per placement, from
    raw/08-sim-input.json; None without a PR part with a price."""
    cfg = b.load_json(os.path.join("raw", "08-sim-input.json")) or {}
    opt = next((o for o in cfg.get("options") or [] if o.get("id") == (raw_opt or {}).get("id")), None) or {}
    for m in ((opt.get("paid") or {}).get("mix") or []):
        price = (m.get("assumptions") or {}).get("price_per_placement") or {}
        if re.search(r"(?i)\bpr\b|press", "%s %s" % (m.get("id"), m.get("channel"))) and isinstance(m.get("budget"), (int, float)) \
                and isinstance(price.get("low"), (int, float)) and price.get("low") > 0:
            hi = price.get("high") if isinstance(price.get("high"), (int, float)) and price["high"] > 0 else price["low"]
            return (m["budget"] / hi, m["budget"] / price["low"])
    return None


def sov_estimate(f, content, strategy, placements=None):
    """V176: share of voice, estimated: the research baseline (02-content.json data.share_of_voice.counts: dated earned
    items per company over its window) plus the PR plan's likely earned items (06-strategy.json data.pr_plan: releases x
    pickup per release, the plan's figure else PICKUP_DEFAULT), while rivals keep their pace for the campaign's days.
    P10 on the low pickup, P90 on the high; labelled. No baseline: nothing (the page shows a dash)."""
    sov = content.get("share_of_voice") if isinstance(content.get("share_of_voice"), dict) else {}
    counts = {k: v for k, v in (sov.get("counts") or {}).items() if isinstance(v, (int, float))}
    name = str(f.get("company_name") or f.get("company") or "").lower()
    if not counts:  # V182: no share_of_voice block: each company's own earned_items_12m in 02-content's competitor rows
        for x in content.get("competitors") or []:
            if isinstance(x, dict) and isinstance(x.get("earned_items_12m"), (int, float)):
                own_row = x.get("segment") == "own" or "(own)" in str(x.get("name"))
                counts[name if own_row else str(x.get("name"))] = x["earned_items_12m"]
    own = next((v for k, v in counts.items() if k.lower() == name), None)
    total = sum(counts.values())
    if own is None or not total:
        return
    pr = strategy.get("pr_plan") if isinstance(strategy.get("pr_plan"), dict) else {}
    releases = pr.get("releases") if isinstance(pr.get("releases"), (int, float)) else 0
    rel_lo = rel_hi = releases
    if not releases and placements:  # V178: no release count in the PR plan: the placements the PR budget buys
        rel_lo, rel_hi = placements
        releases = round((rel_lo + rel_hi) / 2.0, 1)
    pk = pr.get("pickup_per_release") if isinstance(pr.get("pickup_per_release"), dict) else {}
    lo, hi = (pk.get("low"), pk.get("high")) if isinstance(pk.get("low"), (int, float)) else PICKUP_DEFAULT
    days = f.get("days") if isinstance(f.get("days"), (int, float)) else 0
    rivals = (total - own) * days / 365.0  # the rivals' usual pace over the campaign (the baseline is 12 months)
    def share(add):
        return round(100.0 * (own + add) / (total + add + rivals))
    f["share_of_voice_p10"], f["share_of_voice_p50"], f["share_of_voice_p90"] = (
        share(rel_lo * lo), share(releases * (lo + hi) / 2.0), share(rel_hi * hi))
    f["share_of_voice_baseline"] = round(100.0 * own / total)
    f["share_of_voice_basis"] = ("Estimate: baseline %d of %d dated earned items (%d%%, 02-content) plus %s release%s x %s–%s earned items each (%s), "
                                 "rivals at their usual pace for %d days" % (own, total, f["share_of_voice_baseline"],
                                 ("%g" % releases) if rel_lo == rel_hi else "%g–%g" % (round(rel_lo, 1), round(rel_hi, 1)),
                                 "" if releases == 1 and rel_lo == rel_hi else "s", lo, hi, "the PR plan" if pk else "default", days)
                                 + ("" if pr.get("releases") else "; releases from the PR budget / price per placement" if placements else ""))
    derived(f, "share_of_voice", f["share_of_voice_basis"])


RESULTS_SCHEMA = "campaign-lab/results@1"
OBJECTIVE_METRICS = {  # V182: the metrics each objective is built for, in the order the page shows them
    "awareness": [("reach", "count"), ("new visitors", "count"), ("cost per new visitor", "money"), ("share of voice", "percent")],
    "growth": [("mqls", "count"), ("cost per mql", "money"), ("leads", "count"), ("cost per lead", "money")],
}
OTHER_GOAL = {"awareness": r"\b(mqls?|leads?|cost per (mql|lead))\b",
              "growth": r"\b(reach|frequency|share of voice|new visitors|impressions)\b"}


def results_doc(f, sim_options):
    """V182: the run's one results file: every chosen metric with its P10/P50/P90 or a labelled estimate, its unit and
    currency, where the page shows it ("main", or "more" for an estimate of the other objective's metric), and a plain
    confidence sentence. The page's key-metric cells read only this. Built from the run's saved files, so old runs get it."""
    aw = f.get("goal") == "awareness"
    cur = f.get("currency") or "EUR"
    o = next((x for x in sim_options if x.get("chosen") and x.get("variant") == "main"), {}) or {}
    src = {"leads": ("leads", o), "cost per lead": ("cpl", o), "mqls": ("mql", f), "cost per mql": ("cost_per_mql", f)}
    word = str(f.get("lead_word") or "lead").lower()  # V25: the run's own word for a lead ("sign-ups")
    named = {"leads": word + "s", "cost per lead": "cost per " + word}
    src.update({named["leads"]: src["leads"], named["cost per lead"]: src["cost per lead"]})

    def row(key, unit, place="main"):
        slug, base = src.get(key, (re.sub(r"[^a-z0-9]+", "_", key), f))
        vals = [base.get("%s_%s" % (slug, q)) for q in ("p10", "p50", "p90")]
        basis = f.get(slug + "_basis") if base is f else None
        own = re.sub(r"[^a-z0-9]+", "_", key)
        if vals[1] is None and own != slug:  # an estimate under the metric's own name (V174: mqls_p50 on an awareness run)
            slug, base = own, f
            vals, basis = [f.get("%s_%s" % (own, q)) for q in ("p10", "p50", "p90")], f.get(own + "_basis")
        status = "none" if vals[1] is None else "estimate" if basis else "simulated"
        r = {"key": key, "unit": unit, "currency": cur if unit == "money" else None, "p10": vals[0], "p50": vals[1],
             "p90": vals[2], "status": status, "basis": basis, "place": place}
        if status == "none":
            r["p10"] = r["p90"] = None
            r["basis"] = "no range in this run"
        return r

    def unit_of(key):
        return ("money" if key.startswith("cost") else "decimal" if key == "frequency"
                else "percent" if "share" in key else "count")
    rows, seen = [], set()
    for key, unit in OBJECTIVE_METRICS["awareness" if aw else "growth"]:
        key = named.get(key, key)
        if key == "share of voice" and f.get("share_of_voice_p50") is None and \
                "share of voice" not in [str(k).lower() for k in f.get("key_metrics") or []]:
            continue
        rows.append(row(key, unit))
        seen.add(key)
    for k in f.get("key_metrics") or []:
        key = str(k).lower()
        if key in seen:
            continue
        seen.add(key)
        r = row(key, unit_of(key))
        built = (aw and "mql" in key and (f.get("offer_detail") or {}).get("gated")) or \
                (key == "share of voice" and re.search(r"(?i)\bPR\b", str(f.get("campaign_focus") or "")))  # V182: PR-led runs show it up front
        if r["status"] == "estimate" and re.search(OTHER_GOAL["awareness" if aw else "growth"], key) and not built:
            r["place"] = "more"
        rows.append(r)
    pct, ceiling = f.get("prob_under_ceiling_pct"), f.get("ceiling_value")
    per = f.get("max_cost_per") or "MQL"
    if pct is not None and ceiling is not None:
        conf = "%d%% chance of staying under %s per %s" % (pct, sym(ceiling, cur), per)
    elif aw and f.get("new_visitors_p10") is not None:
        conf = "Likely %s to %s new visitors" % ("{:,}".format(round(f["new_visitors_p10"])), "{:,}".format(round(f["new_visitors_p90"])))
    else:
        conf = None
    return {"schema": RESULTS_SCHEMA, "currency": cur, "metrics": rows, "chance_pct": pct, "ceiling": ceiling,
            "per": per, "confidence": conf}


NOTE_MARKERS = re.compile(r"\[NEED|\b[\w./-]+\.(?:md|json)\b|§|script limit|\(pick\)|\bMISSING\b", re.I)


def plain_note(s, limit=110):
    """V182: one Notes item in plain English: no file names, section refs, [NEED …] markers or internal phrases; the
    first clause only, at most `limit` characters, cut on a word."""
    s = re.sub(r"\s*\([^)]*(?:\.md|\.json|§|script limit|\bpick\b)[^)]*\)", "", str(s))
    s = re.sub(r"\[NEED[^\]]*\]?", "", s)
    s = re.sub(r"\b[\w./-]+\.(?:md|json)\b|§\s*\d*", "", s)
    s = re.sub(r"\s+", " ", s.split(";")[0]).strip(" ,.;:-")
    if len(s) > limit:
        s = s[:limit].rsplit(" ", 1)[0].rstrip(" ,.;:-") + "…"
    return s[:1].upper() + s[1:] if s else s


def card_note(f, rec_data):
    """V182: the Notes items under the front card, plain English, most useful first: the upside (unverified), the cost
    per result for a 70% chance, the reference target, then the gaps. The page shows three; the rest sit behind "more"."""
    cur = f.get("currency") or "EUR"
    per = f.get("max_cost_per") or "MQL"
    items = []
    up = rec_data.get("upside") if isinstance(rec_data.get("upside"), dict) else {}
    if up.get("result"):
        u = plain_note(up["result"], 90)
        items.append("Upside, not verified: " + u[:1].lower() + u[1:])
    pct, t70 = f.get("prob_under_ceiling_pct"), f.get("target_at_70")
    if pct is not None and pct < 70 and t70 is not None:
        items.append("For a 70%% chance: %s per %s" % (sym(t70, cur), per))
    ref = rec_data.get("reference_target") if isinstance(rec_data.get("reference_target"), dict) else {}
    if isinstance(ref.get("cost_per_mql"), (int, float)) and isinstance(ref.get("chance"), (int, float)):
        items.append("At a %s target: %d%% chance" % (sym(ref["cost_per_mql"], cur), round(100 * ref["chance"])))
    for g in rec_data.get("gaps") or []:
        g = plain_note(g)
        if g and not g.lower().startswith("from public"):  # W1 connect lines live on the step cards
            items.append(g)
    return items or None


def estimated_metrics(doc, f):
    """V178: a recommendation metric the page estimates (reach, frequency, share of voice, MQLs, cost per MQL) is never
    shown as "not simulated yet" or "not in this run's simulation output" in the report: its row gets the page's estimate
    and basis. A copy of the doc (the run file is never rewritten); the doc itself when nothing changes."""
    rows = ((doc.get("data") or {}).get("metrics") or [])
    out, hit = [], False
    for r in rows:
        slug = re.sub(r"[^a-z0-9]+", "_", str((r or {}).get("name") or "").lower()) if isinstance(r, dict) else ""
        slug = {"mqls": "mqls"}.get(slug, slug)
        basis, p50 = f.get(slug + "_basis"), f.get(slug + "_p50")
        if basis and p50 is not None and re.search(r"(?i)not simulated|not in this run", str(r.get("value"))):
            unit = "%" if slug == "share_of_voice" else ""
            fmt = lambda v: ("%.1f" % v if slug == "frequency" else "{:,}".format(int(round(v)))) + unit
            r = dict(r, value="%s / %s / %s (P10/P50/P90), %s" % (fmt(f[slug + "_p10"]), fmt(p50), fmt(f[slug + "_p90"]),
                                                                  basis[0].lower() + basis[1:]), simulated="estimate")
            hit = True
        out.append(r)
    if not hit:
        return doc
    return dict(doc, data=dict(doc["data"], metrics=out))


def mql_estimate(f, plan, budget):
    """V174: an awareness run whose owner chose MQLs (or cost per MQL) gets them estimated, never "not simulated": new
    visitors x click-to-lead x lead-to-MQL, from 08-media-plan.json data.visitor_to_mql (the run's research) else the
    playbook default, labelled. P10 uses the low rates on P10 visitors, P90 the high rates on P90 visitors, P50 the mid
    rates on P50 visitors. Written to the key-metric slugs (mqls_*, cost_per_mql_*) with their basis."""
    km = [str(k).lower() for k in f.get("key_metrics") or []]
    want = [k for k in ("mqls", "cost per mql") if k in km]
    if not want or f.get("new_visitors_p50") is None:
        return
    vm = plan.get("visitor_to_mql") if isinstance(plan.get("visitor_to_mql"), dict) else {}
    rates, srcs = {}, []
    for k in ("click_to_lead", "lead_to_mql"):
        r = vm.get(k) if isinstance(vm.get(k), dict) and isinstance(vm[k].get("low"), (int, float)) else MQL_DEFAULT[k]
        rates[k] = (r["low"], (r["low"] + r["high"]) / 2, r.get("high", r["low"]))
        pct = lambda v: ("%.1f" % (100 * v)).rstrip("0").rstrip(".")
        srcs.append(("%s %s–%s%%" % ({"click_to_lead": "visitor-to-lead", "lead_to_mql": "lead-to-MQL"}[k], pct(r["low"]), pct(r.get("high", r["low"]))),
                     r.get("source") or r.get("label") or "assumption"))
    basis = "Estimate: new visitors × %s (%s)" % (" × ".join(a for a, _ in srcs), "; ".join(dict.fromkeys(b for _, b in srcs)))
    qs = {"p10": (f.get("new_visitors_p10"), 0), "p50": (f.get("new_visitors_p50"), 1), "p90": (f.get("new_visitors_p90"), 2)}
    mq = {q: (nv * rates["click_to_lead"][i] * rates["lead_to_mql"][i] if nv is not None else None) for q, (nv, i) in qs.items()}
    if "mqls" in want:
        for q, v in mq.items():
            f["mqls_" + q] = round(v, 1) if v is not None else None
        f["mqls_basis"] = basis
        derived(f, "mqls", basis)
    if "cost per mql" in want and budget:
        for q, other in (("p10", "p90"), ("p50", "p50"), ("p90", "p10")):
            f["cost_per_mql_" + q] = round(budget / mq[other]) if mq.get(other) else None
        f["cost_per_mql_basis"] = basis + "; cost = budget / MQLs"
        derived(f, "cost_per_mql", f["cost_per_mql_basis"])


def build_front(b, st, run, docs, steps_by_key, rec, story, sim_meta, sim_options, sim_sens, sim_brk,
                sim_sweep, competitors):
    """The front page (briefing, dashboard/mockups/c-briefing-v2.html): one `front` row with the
    header, the KPI band, the confirm list and the final recommendation; one `rail` row per step
    with its found / suggest / decided lines and pop-up; `front_sens` (the top 3 assumptions) and
    `market_cpm` (cost per MQL by channel from research). Every line is built here from the run
    files, for any company; what the run lacks is MISSING with its reason."""
    def data(key):
        return ((docs.get(key) or {}).get("data")) or {}
    sto = {r["key"]: r for r in story}
    inputs = inputs_tables(b)
    mains = [o for o in sim_options if o.get("variant") == "main"]
    chosen = ([o for o in mains if o.get("chosen")] or [None])[0]
    ceiling = (sim_meta.get("ceiling") or {}).get("value")
    cur = (sim_meta.get("ceiling") or {}).get("currency") or rec.get("currency") or "EUR"
    bc = st.get("budget_choice") or {}

    f = {"key": "front", "currency": cur}
    fx = ((docs.get("04-market") or {}).get("data") or {}).get("fx")  # V194: the run's own recorded rate, for euro figures in a USD run
    f["fx_eur_usd"] = fx.get("rate") if isinstance(fx, dict) and fx.get("pair") == "EUR/USD" and isinstance(fx.get("rate"), (int, float)) else None

    # Header: company, product, goal, scope line.
    f["company"] = run.get("company")
    f["example"] = bool(st.get("example"))  # the shipped example run: the console offers it as "Example: <company>"
    if inputs.get("company_name"):
        f["company_name"] = inputs["company_name"]
        derived(f, "company_name", "Company name in %s (the current file)" % inputs["path"])
    elif f["company"]:
        f["company_name"] = f["company"]
        derived(f, "company_name", "no company name in the inputs file: the company folder's name")
    else:
        missing(f, "company_name", "the run names no company")
    slug, name, how = campaign_product(b, run, docs, inputs)
    checked = ((st.get("setup") or {}).get("product_check") or {}).get("name")
    if name and checked and str(checked).lower() == str(name).lower() and checked != name:  # V173: "Drive, Rise", not "drive, rise"
        name, how = checked, how + "; its case from state.json setup.product_check.name"
    f["product"], f["product_name"] = slug, name
    if name:
        derived(f, "product_name", how + ("; name from %s" % inputs["path"] if inputs.get("path") else ""))
    else:
        missing(f, "product_name", "no product in state.json or 06-strategy.json, and the strategy names "
                                   "no single product line")
    f["goal"] = rec.get("goal")
    if not f["goal"]:
        missing(f, "goal", "no goal in 10-recommendation.json")
    ct = str((st.get("setup") or {}).get("campaign_type") or "")  # Setup's type ("lead_gen"), shown instead of the goal
    f["campaign_type"] = ct.replace("_", " ").capitalize() if ct else None
    if ct:
        derived(f, "campaign_type", "state.json setup.campaign_type, as the type's name")
    else:
        absent(f, "campaign_type", "no campaign type at Setup (run before Setup screens): the goal is shown")
    focus = str((st.get("setup") or {}).get("campaign_focus") or "")  # V144: level 2, optional
    f["campaign_focus"] = ("Focus: " + ("research decides" if focus.lower() == "research" else focus)
                           if focus and focus.lower() != "none" else None)  # V160: "Lead gen · Focus: research decides"
    if f["campaign_focus"]:
        derived(f, "campaign_focus", "state.json setup.campaign_focus (Setup's optional second level)")
    f["mode"] = run.get("mode")
    if "mode" in (run.get("derived") or {}):
        derived(f, "mode", run["derived"]["mode"])
    f["runs"] = sim_meta.get("runs")
    if f["runs"] is None:
        missing(f, "runs", "08-simulation.json has no runs count")
    assumptions = []
    if rec.get("target_status") and str(rec["target_status"]).startswith("assumption") \
            and rec.get("target_low") is not None:
        assumptions.append("target %s–%s per MQL" % (sym(rec["target_low"], cur),
                                                     sym(rec["target_high"], cur).lstrip("€$£")))
    if str(inputs.get("mql_status") or "").startswith("assumption"):
        assumptions.insert(0, "MQL definition")
    for a in data("06-strategy").get("assumptions") or []:
        if isinstance(a, dict) and str(a.get("source") or "").startswith("assumption"):
            m = re.search(r"_(eur|usd|gbp|chf)$", a.get("name") or "")
            acur = m.group(1).upper() if m else None
            words = re.sub(r"_(eur|usd|gbp|chf)$", "", a.get("name") or "").replace("_", " ")
            v = a.get("value") or {}
            if isinstance(v, dict) and v.get("low") is not None:
                lo, hi = v["low"], v.get("high")
                lo_s = sym(lo, acur) if acur else str(lo)
                hi_s = (sym(hi, acur).lstrip("€$£") if acur else str(hi)) if hi is not None else None
                words += " %s" % (lo_s if lo == hi or hi is None else "%s–%s" % (lo_s, hi_s))
            assumptions.append(words)
    f["assumptions"] = assumptions
    derived(f, "assumptions", "values marked assumption: target cost per MQL (10-recommendation.json), "
                              "MQL definition (inputs file §1) and 06-strategy.json data.assumptions "
                              "whose source is an assumption")
    for k in ("started", "updated", "status"):
        f[k] = run.get(k)
        if f[k] is None:
            missing(f, k, "not in state.json")

    # KPI band.
    f["option"] = (chosen or {}).get("label") or bc.get("name") or rec.get("option")
    if f["option"] is None:
        missing(f, "option", "no chosen option in the simulation or state.json")
    f["option_id"] = rec.get("option_id")
    # C3: the copywriter's content offer (07-copy.json data.offer), shown in the Recommendation card and Copy pop-up;
    # runs before 1.1 have none, and the page then shows only the offer's name.
    o = ((docs.get("07-copy") or {}).get("data") or {}).get("offer")
    f["offer_detail"] = o if isinstance(o, dict) and o.get("title") else None
    # Setup as answered: per question from runs that save setup_answers (1.1 on); older runs only kept the settings
    f["setup_answers"] = st.get("setup_answers")
    for k in ("channel", "audience", "offer", "budget_total", "budget_daily", "days", "mql_p10", "mql_p50",
              "mql_p90", "cost_per_mql_p10", "cost_per_mql_p50", "cost_per_mql_p90", "target_low",
              "target_high", "target_status"):
        f[k] = rec.get(k)
        if f[k] is None:
            missing(f, k, (rec.get("missing") or {}).get(k) or "not in 10-recommendation.json")
    # Channels and formats: only the strategist's fixed fields, never guessed from the channel text.
    for k in ("channels", "formats"):
        v = data("06-strategy").get(k)
        if isinstance(v, list) and v and all(isinstance(x, str) and x.strip() for x in v):
            f[k] = v
            derived(f, k, "06-strategy.json data.%s" % k)
        else:
            f[k] = None
            missing(f, k, "06-strategy.json has no data.%s (a list of one or more names)" % k)
    # Fix D3 / V53: the card lists every channel the chosen simulated option runs ("TLDR AI newsletter + EthicalAds"),
    # each under the strategist's name and format where the strategy has it (first word), else the option's own name.
    sim_chosen = next((o for o in data("08-simulation").get("options") or [] if o.get("chosen")), None) or {}
    och = str(sim_chosen.get("channel") or "")
    if och and f.get("channels"):  # a strategy without channels keeps "not in this run" (never guessed)
        sch, sfm, names, fmts = f.get("channels") or [], f.get("formats") or [], [], []
        for part in [p for p in re.split(r"\s*\+\s*", och) if p.strip()]:
            hit = [i for i, c in enumerate(sch) if re.search(name_re(c.split()[0]), part, re.I)]
            i = next((i for i in hit if sch[i] not in names), hit[0] if hit else None)  # V178: a channel not yet named first
            name = sch[i] if i is not None else part.strip()
            if name not in names:
                names.append(name)
                if i is not None and i < len(sfm):
                    fmts.append((sfm[i], name))
        # a channel the strategy names no format for: each format says its channel, so none reads as the other's
        f["channels"] = names
        f["formats"] = ["%s (%s)" % (m, c) for m, c in fmts] or None  # V160: every format names its own channel
        parts = [p.strip() for p in re.split(r"\s*\+\s*", och) if p.strip()]
        if sfm and len(sfm) == len(parts):  # V160: one format per simulated part, in the plan's order
            base = [[c for c in sch if re.search(re.escape(c), part, re.I)] or [part] for part in parts]
        else:  # the strategy's own index pairing, for the formats it has
            base = [[c for m2, c in fmts if m2 == m] for m in sfm]
        # V173: then each format takes its own channel where that is certain
        f["formats"] = (paired_formats(names, sfm, data("06-strategy"), base)
                        or f["formats"]) if sfm else f["formats"]
        derived(f, "channels", "08-simulation.json options[chosen].channel (%s), named as in 06-strategy.json data.channels" % och)
    # Where the budget and the max cost came from (header "Budget" note): Setup (state.json setup.budget),
    # the budget choice at checkpoint 4, or the inputs file (the simulation's ceiling source).
    sb = ((st.get("setup") or {}).get("budget") or {})
    tot, mc = sb.get("total"), (sb.get("max_cost") or {}).get("value")
    f["budget_source"] = ("research" if tot == "research" else "you" if tot is not None
                          else "you" if bc.get("total") is not None else "inputs file")
    f["max_cost_source"] = ("research" if mc == "research" else "you" if mc is not None
                            else "inputs file" if "inputs" in str((sim_meta.get("ceiling") or {}).get("source") or "")
                            else "research")
    f["max_cost_per"] = {"cost_per_mql": "MQL", "cost_per_new_visitor": "new visitor", "cost_per_click": "click",
                         "cost_per_demo": "demo"}.get((sim_meta.get("ceiling") or {}).get("metric"), "MQL")
    derived(f, "budget_source", "state.json setup.budget.total, else budget_choice.total (checkpoint 4), else the inputs file")
    derived(f, "max_cost_source", "state.json setup.budget.max_cost, else the simulation ceiling's source")
    # Run time (V93): machine time from <run>/timing.json (scripts/timing.py; waits for the user never count).
    # A run without timing.json shows nothing.
    tr = timing.report(b.run_dir) if os.path.exists(timing.path(b.run_dir)) else None
    if tr:
        f["machine_minutes"], f["target_minutes"], f["time_effort"] = round(tr["machine_seconds"] / 60), tr["target_minutes"], tr["effort"]
        derived(f, "machine_minutes", "timing.json via scripts/timing.py report(): the run's clock minus waits for the user")
    # Region to market in (state.json setup.region, Setup screen 3); an older run without it hides the field.
    # Shown once: Setup's answer "(you)", else the countries research settled on (06-strategy audience) "(research)".
    rg = (st.get("setup") or {}).get("region") or {}
    aud6 = data("06-strategy").get("audience")
    countries = ", ".join(aud6.get("countries") or []) if isinstance(aud6, dict) else ""
    f["region"] = rg.get("value") or ("International" if rg.get("choice") == "international" else None)
    f["region_source"] = "you" if f["region"] else None
    if f["region"] and rg.get("note"):  # the user's own words about the region (e.g. which holidays), one field
        f["region"] = "%s · %s" % (f["region"], rg["note"])
        derived(f, "region", "state.json setup.region value and note")
    if not f["region"] and countries:
        f["region"], f["region_source"] = countries, "research"
        derived(f, "region", "06-strategy.json data.audience.countries (Setup left it to research)")
    if not f["region"]:
        absent(f, "region", "no Setup region and no countries in 06-strategy.json")
    # Audience without the region (the Region field shows it): role · industry · company size.
    if isinstance(aud6, dict):
        f["audience_short"] = " · ".join(str(aud6[k]) for k in ("role", "industry", "company_size") if aud6.get(k)) or None
        derived(f, "audience_short", "06-strategy.json data.audience without countries")
    # Setup's key metrics (state.json setup.metrics), for the header's "+N more"
    sm = [m.get("name") for m in (st.get("setup") or {}).get("metrics") or [] if isinstance(m, dict) and m.get("name")]
    f["metrics"] = sm or None
    if not sm:
        absent(f, "metrics", "no Setup metrics in state.json (run before Setup screen 3)")
    # What the user added at Setup that fits no Inputs field (state.json setup.custom): one Custom field.
    cu = (st.get("setup") or {}).get("custom") or []
    # Custom holds only what fits no other field: a budget or cap note goes to the Budget field instead.
    fits_budget = lambda c: isinstance(c, dict) and re.search(r"budget|\bcap\b", "%s %s" % (c.get("label"), c.get("text")), re.I)
    f["budget_note"] = "; ".join(c.get("text") for c in (cu if isinstance(cu, list) else []) if fits_budget(c)) or None
    cu = [c for c in (cu if isinstance(cu, list) else [cu]) if not fits_budget(c)]
    # V24: lead and MQL definitions go with the key metric, never in Custom (inputs §1 first: it holds the latest).
    is_def = lambda c: re.search(r"\b(lead|MQL)\b[^.]*=|defin", "%s %s" % (c.get("label"), c.get("text")) if isinstance(c, dict) else str(c), re.I)
    defs = definitions(inputs.get("mql_definition") or " ".join(
        str(c.get("text") if isinstance(c, dict) else c) for c in cu if is_def(c)))
    cu = [c for c in cu if not is_def(c)]
    if f.get("goal") == "awareness":  # B8: an awareness run has no lead or MQL fields
        defs = {}
    f["definitions"] = defs or None
    f["lead_word"] = lead_word(defs.get("lead"))
    if f["lead_word"] != "lead" and f.get("metrics"):  # V25: labels follow the run's own definitions
        f["metrics"] = [re.sub(r"\bleads?\b", lambda m: f["lead_word"] + ("s" if m.group(0).endswith("s") else ""), m) for m in f["metrics"]]
    if not defs:
        absent(f, "definitions", "no lead or MQL definition in inputs §1 or Setup")
    # V76: the key metrics as one clean list: the main metric(s) for the goal first (lab map), then Setup's, each once
    main = (LAB.get("main_metric") or {}).get("awareness" if f.get("goal") == "awareness" else "growth") or []
    f["key_metrics"] = key_metrics(main if isinstance(main, list) else [main], f.get("metrics") or [], f["lead_word"]) or None
    derived(f, "key_metrics", "lab map main_metric for the goal, then state.json setup.metrics, each once")
    f["custom"] = [("%s: %s" % (c.get("label"), c.get("text")) if c.get("label") else c.get("text")) if isinstance(c, dict)
                   else str(c) for c in (cu if isinstance(cu, list) else [cu])
                   if (c.get("text") if isinstance(c, dict) else str(c).strip())] or None
    if not f["custom"]:
        absent(f, "custom", "nothing added at Setup beyond the Inputs fields")
    # Connections (scripts/connect.py status at the run's start): what is connected, and what fell back to
    # public research. Statuses only: raw/connections.json never holds a key.
    cj = b.load_json(os.path.join("raw", "connections.json")) or {}
    f["connected"] = ["%s: %s" % (c.get("name"), "connected" if c.get("ok") else
                                  "key missing, public research" if c.get("ok") is False else "Claude connector")
                      for c in cj.get("sources") or [] if c.get("name")] + \
                     ["%s (results out): %s" % (c.get("name"), "ready" if c.get("ok") else "key missing")
                      for c in cj.get("outputs") or [] if c.get("name")] or None
    if not f["connected"]:
        absent(f, "connected", "no connections for this run: public research only")
    excluded = [c for c in (cj.get("channels") or {}).get("exclude") or [] if c]
    used = (data("06-strategy").get("channels") or []) + [s.get("channel") for s in data("08-media-plan").get("channel_split") or []]
    for c in excluded:
        if any(str(u).lower() == str(c).lower() for u in used if u):
            b.error("06-strategy", "channel %s is excluded in connections.md but the run uses it" % c)
    # Channel mix (e.g. LinkedIn + sponsored articles): the media planner's budget split and sponsored sites.
    mp = data("08-media-plan")
    split = [s for s in mp.get("channel_split") or [] if isinstance(s, dict) and s.get("channel")]
    sites = [s for s in mp.get("sponsored_sites") or [] if isinstance(s, dict) and s.get("site")]
    f["channel_mix"] = {"split": split, "sites": sites} if (len(split) > 1 or sites) else None
    if f["channel_mix"] is None:
        absent(f, "channel_mix", "one channel: no budget split or sponsored sites in 08-media-plan.json")
    floor = (data("08-media-plan").get("floor") or {}).get("min_conversions")
    if f.get("goal") == "awareness":  # fix D1: an awareness page has no MQL floor
        floor = None
        f["mql_floor"] = None
        absent(f, "mql_floor", "awareness run: no MQL floor")
    else:
        f["mql_floor"] = floor
        if floor is None:
            missing(f, "mql_floor", "08-media-plan.json has no data.floor.min_conversions")
    # 3-month scale budget (media planner, playbook §6): released only if the test passes its gates.
    totals = [s.get("total") for s in (mp.get("scale_budget") or {}).get("scenarios") or []
              if isinstance(s, dict) and isinstance(s.get("total"), (int, float))]
    f["scale_low"], f["scale_high"] = (min(totals), max(totals)) if totals else (None, None)
    f["scale_months"] = (mp.get("scale_budget") or {}).get("months") if totals else None
    if not totals:
        absent(f, "scale_low", "no data.scale_budget.scenarios in 08-media-plan.json")
    f["below_floor"] = (f["mql_p50"] < floor) if (floor is not None and f["mql_p50"] is not None) else None
    pu = (chosen or {}).get("prob_under_ceiling")
    f["prob_under_ceiling_pct"] = int(round(100 * pu)) if pu is not None else None
    if pu is None:
        missing(f, "prob_under_ceiling_pct", "share of runs under the ceiling not in the simulation")
    else:
        derived(f, "prob_under_ceiling_pct", "chosen option's share of simulated runs under the ceiling "
                                             "(%s), as a rounded percent" % pu)
    f["ceiling_value"] = ceiling
    if ceiling is None:
        missing(f, "ceiling_value", "ceiling value not known")
    # V78, V83: the chosen option's 70% level (cl-simulate's ceiling_check: a mixed run's paid part, as the chance),
    # and whose target it is: a target the owner gave at Setup or kept at a checkpoint is said once, on the card.
    metric = "cost_per_new_visitor" if f.get("goal") == "awareness" else "cost_per_mql"
    raw_opt = next((o for o in (b.load_json(os.path.join("raw", "08-sim-output.json")) or {}).get("options") or []
                    if o.get("id") == (chosen or {}).get("option")), {})
    cc = ((((raw_opt.get("parts") or {}).get("paid") or raw_opt).get("ceiling_check") or {}).get(metric) or {})
    f["target_at_70"] = cc.get("target_at_70")
    if f["target_at_70"] is None:
        absent(f, "target_at_70", "raw/08-sim-output.json gives no 70% level for the chosen option")
    else:
        derived(f, "target_at_70", "raw/08-sim-output.json options[%s] ceiling_check.%s.target_at_70" % (raw_opt.get("id"), metric))
    kept = data("10-recommendation").get("target_kept")
    owner = ((st.get("setup") or {}).get("budget") or {}).get("max_cost") or {}
    f["target_kept"] = (kept.get("at") or "kept") if isinstance(kept, dict) else (
        "set at Setup" if isinstance(owner.get("value"), (int, float)) else None)
    if f["target_kept"] is None:
        absent(f, "target_kept", "the target was set by the run (V81), not kept by the owner")
    else:
        derived(f, "target_kept", "10-recommendation.json data.target_kept, else state.json setup.budget.max_cost")
    f["range_max"] = max([o.get("cost_per_mql_p90") or 0 for o in mains] + [ceiling or 0,
                         rec.get("target_high") or 0]) or None
    derived(f, "range_max", "largest P90 cost per MQL of the simulated options: the axis end of the "
                            "range bars and the options chart")
    # Awareness: reach and new visitors (10-recommendation.json expected); cost per new visitor =
    # the fixed spend / new visitors (P10 cost from P90 visitors).
    if f["goal"] == "awareness":
        exp = data("10-recommendation").get("expected") or {}
        for m in ("reach", "new_visitors"):
            t = triple(exp.get(m)) or {}
            for q in ("p10", "p50", "p90"):
                f["%s_%s" % (m, q)] = t.get(q)
                if t.get(q) is None:
                    missing(f, "%s_%s" % (m, q), "no expected %s in 10-recommendation.json" % m)
        spend = f["budget_total"]
        simc = triple(((next((o for o in data("08-simulation").get("options") or [] if o.get("chosen")), None) or {})
                       .get("results") or {}).get("cost_per_new_visitor")) or {}
        for q, qv in (("p10", "p90"), ("p50", "p50"), ("p90", "p10")):
            nv = f.get("new_visitors_" + qv)
            if simc.get(q) is not None:  # cl-simulate 1.5: simulated per run (fix B9)
                f["cost_per_new_visitor_" + q] = round(float(simc[q]), 2)
            else:
                f["cost_per_new_visitor_" + q] = round(spend / nv, 2) if spend and nv else None
            if f["cost_per_new_visitor_" + q] is None:
                missing(f, "cost_per_new_visitor_" + q, "no budget or new visitors")
        derived(f, "cost_per_new_visitor", "08-simulation.json results.cost_per_new_visitor of the chosen option "
                                           "(simulated), else budget / expected new visitors")
        reach_estimate(f, raw_opt)
        sov_estimate(f, data("02-content"), data("06-strategy"), pr_placements(b, raw_opt))
        mql_estimate(f, data("08-media-plan"), f.get("budget_total"))
    elif "share of voice" in [str(k).lower() for k in f.get("key_metrics") or []]:  # V182: chosen on a growth run too
        sov_estimate(f, data("02-content"), data("06-strategy"))
    # Lead-to-MQL rate where the chosen option's P50 cost per MQL crosses the ceiling, interpolated
    # between the two sweep points either side of it (08-simulation.json data.lead_to_mql_sweep).
    f["lead_to_mql_breakeven"] = None
    sw = sorted([r for r in data("08-simulation").get("lead_to_mql_sweep") or []
                 if chosen and r.get("option") == chosen.get("option")
                 and r.get("lead_to_mql") is not None and r.get("p50_cost_per_mql") is not None],
                key=lambda r: r["lead_to_mql"])
    for a, z in zip(sw, sw[1:]):
        if ceiling is not None and a["p50_cost_per_mql"] > ceiling >= z["p50_cost_per_mql"]:
            f["lead_to_mql_breakeven"] = round(a["lead_to_mql"] + (a["p50_cost_per_mql"] - ceiling) /
                                               (a["p50_cost_per_mql"] - z["p50_cost_per_mql"]) *
                                               (z["lead_to_mql"] - a["lead_to_mql"]), 2)
            derived(f, "lead_to_mql_breakeven", "08-simulation.json lead_to_mql_sweep, chosen option, "
                                                "interpolated where P50 cost per MQL crosses the ceiling")
    if f["lead_to_mql_breakeven"] is None:
        absent(f, "lead_to_mql_breakeven", "no lead-to-MQL sweep crossing the ceiling in 08-simulation.json")

    # Confirm before spending.
    conf = rec.get("to_confirm") or []
    f["confirm"] = conf[:CONFIRM_MAX]
    f["confirm_more"] = max(0, len(conf) - CONFIRM_MAX)
    if not conf:
        missing(f, "confirm", "no to_confirm list in 10-recommendation.json")
    else:
        derived(f, "confirm", "first %d items of 10-recommendation.json data.to_confirm, in its order"
                % CONFIRM_MAX)

    # Final recommendation.
    f["verdict"] = sto["final"].get("recommend")
    if f["verdict"] is None:
        missing(f, "verdict", (sto["final"].get("missing") or {}).get("recommend") or "no recommendation")
    elif "recommend" in (sto["final"].get("derived") or {}):
        derived(f, "verdict", sto["final"]["derived"]["recommend"])
    f["conditions"] = bc.get("conditions") or data("10-recommendation").get("conditions") or []
    if not f["conditions"]:
        missing(f, "conditions", "no conditions in state.json budget_choice or 10-recommendation.json")
    elif not bc.get("conditions"):
        f["conditions_from"] = "10-recommendation.json data.conditions" + (
            " (%s)" % data("10-recommendation")["conditions_from"] if data("10-recommendation").get("conditions_from") else "")
        derived(f, "conditions", f["conditions_from"])
    f["breakeven"] = sto["budget"].get("breakeven")
    f["breakeven_status"] = sto["budget"].get("breakeven_status")
    f["breakeven_label"] = "confirmed" if f["breakeven_status"] == "confirmed" else "assumption"
    if f["breakeven"] is None:
        missing(f, "breakeven", sto["budget"]["missing"]["breakeven"])
    fb = fallback_option(bc.get("fallback"), mains)
    fb_how = "state.json budget_choice.fallback (%s), matched to the simulated option" % bc.get("fallback")
    if not fb and not bc.get("fallback"):
        # No fallback at the budget choice: the first alternative of the recommendation's decisions.
        alts = [a for d in (docs.get("10-recommendation") or {}).get("decisions") or []
                for a in (d.get("alternatives") or []) if isinstance(a, str)]
        fb = fallback_option(alts[0], mains) if alts else None
        if fb:
            fb_how = "first alternative in 10-recommendation.json decisions (%s), matched to the simulated option" \
                % alts[0]
    if fb:
        f["fallback"] = fb.get("label")
        f["fallback_budget"], f["fallback_days"] = fb.get("budget"), fb.get("days")
        f["fallback_cost_per_mql_p50"] = fb.get("cost_per_mql_p50")
        f["fallback_prob_pct"] = (int(round(100 * fb["prob_under_ceiling"]))
                                  if fb.get("prob_under_ceiling") is not None else None)
        derived(f, "fallback", fb_how)
        if f["goal"] == "awareness":
            res = next((o.get("results") or {} for o in data("08-simulation").get("options") or []
                        if o.get("id") == fb.get("option")), {})
            nv, sp = (res.get("new_visitors") or {}).get("p50"), (res.get("spend") or {}).get("p50")
            f["fallback_reach_p50"] = (res.get("reach") or {}).get("p50")
            f["fallback_new_visitors_p50"] = nv
            f["fallback_cost_per_new_visitor_p50"] = int(round(sp / nv)) if sp and nv else None
            for k in ("fallback_reach_p50", "fallback_new_visitors_p50", "fallback_cost_per_new_visitor_p50"):
                if f[k] is None:
                    missing(f, k, "not in 08-simulation.json for the fallback option")
    elif bc.get("fallback"):
        f["fallback"] = bc["fallback"]
        for k in ("fallback_budget", "fallback_days", "fallback_cost_per_mql_p50", "fallback_prob_pct"):
            missing(f, k, "the fallback in state.json matches no simulated option")
    else:
        absent(f, "fallback", "no fallback named at the budget choice")
        for k in ("fallback_budget", "fallback_days", "fallback_cost_per_mql_p50", "fallback_prob_pct"):
            absent(f, k, "no fallback named at the budget choice")
    rs = sto["research"]
    f["partial_count"], f["research_count"] = rs.get("partial_count"), rs.get("research_count")
    f["partial"] = rs.get("partial")
    if "partial" in (rs.get("derived") or {}):
        derived(f, "partial", rs["derived"]["partial"])
    f["schema_note"] = run.get("schema_note")
    if f["schema_note"] is None:
        absent(f, "schema_note", "schema 2 run: nothing written before the current format")
    f["messages_open"] = None
    if (run.get("absent") or {}).get("messages"):
        absent(f, "messages_open", run["absent"]["messages"])
    else:
        f["messages_open"] = sum(c.get("open", 0) for c in (run.get("messages") or {}).values())

    # Top 3 assumptions by swing in P50 cost per MQL: the chosen option's, then the fallback's
    # for assumptions not yet shown.
    sens = []
    order = [o for o in (chosen, fb) if o]
    for o in order:
        rows = sorted([r for r in sim_sens if r.get("option") == o.get("option")
                       and r.get("swing_p50") is not None],
                      key=lambda r: -abs(r["swing_p50"]))
        for r in rows:
            if len(sens) < 3 and r.get("assumption") not in {s["assumption"] for s in sens}:
                sens.append({"key": "%s:%s" % (r["option"], r["assumption"]), "option": r["option"],
                             "option_label": r.get("option_label"),
                             "role": "chosen" if o is chosen else "fallback",
                             "assumption": r["assumption"],
                             "label": assumption_label(r["assumption"], "%s %s" % (f.get("channel"), r.get("option_label")), f.get("lead_word") or "lead"),
                             "swing": abs(r["swing_p50"]), "unit": r.get("unit") or cur})
    sens.sort(key=lambda r: -r["swing"])
    if not sens:
        missing(f, "sensitivity", "no numeric sensitivity for the chosen option in this run")

    # Cost per MQL by channel from market research (the market pop-up).
    market = []
    for i, c in enumerate(data("04-market").get("cost_per_mql") or []):
        if not isinstance(c, dict) or c.get("low") is None:
            continue
        market.append({"key": "%d:%s" % (i, c.get("channel")), "channel": c.get("channel"),
                       "low": c.get("low"), "high": c.get("high") if c.get("high") is not None else c["low"],
                       "currency": c.get("currency"), "region": c.get("region"), "basis": c.get("basis"),
                       "date": c.get("date"), "sources": c.get("sources") or [], "unit": c.get("unit")})

    # The rail.
    rail = []
    for spec in RAIL:
        if spec.get("modes") and (f.get("mode") or "paid") not in spec["modes"] + ["research"]:
            continue  # e.g. the SEO step in a paid run: it does not run there
        if spec["lab"] not in (st.get("steps") or {}) and not docs.get(spec["lab"]):
            continue  # a step added after this run was made (e.g. the challenger, V49): not part of this run
        key = spec["key"]
        r = {"key": key, "name": spec["name"], "chart": spec["chart"], "lab": spec["lab"],
             "files": [{"step": k, "sources": (steps_by_key.get(k) or {}).get("sources_count")}
                       for k in spec["files"]]}
        if spec["checkpoint"]:
            dec, rating = checkpoint_answer(st, spec["checkpoint"])
            r["decided_by"] = "Checkpoint %s" % spec["checkpoint"]
            r["rating"], r["decision"] = rating, dec
            if dec is None:
                missing(r, "decision", "no answer at checkpoint %s in state.json" % spec["checkpoint"])
            if rating is None:  # since skill 1.5 checkpoints take no rating; the run has one optional rating
                absent(r, "rating", "checkpoints are not rated; the run's one rating is in state.json rating")
        else:
            r["decided_by"] = "Automatic"
            r["rating"] = None
            absent(r, "rating", "no checkpoint for this step")
            agent = (steps_by_key.get(spec["lab"]) or {}).get("agent") or AGENTS.get(spec["lab"])
            r["decision"] = "%s, no checkpoint" % agent
            derived(r, "decision", "no checkpoint decides this step: the agent that wrote %s" % spec["lab"])
        found, suggest, how_f, how_s, why_f, why_s = None, None, None, None, None, None
        step_file = spec["lab"]  # what a step says comes from its step file (one agent, one step)

        if step_file == "01-competitors":
            comps = data("01-competitors").get("competitors") or []
            if comps:
                found = "%d competitors" % len(comps)
                how_f = "count of 01-competitors.json data.competitors"
            gaps = data("01-competitors").get("gaps_openings") or []
            if gaps:
                suggest, how_s = gaps[0], "first gap or opening in 01-competitors.json"
            why_f, why_s = "no competitors in 01-competitors.json", "no gap or opening recorded"
        elif step_file == "02-content":
            top = sorted([c for c in competitors if c.get("score") is not None], key=lambda c: -c["score"])
            if top:
                found = "Most active %s (%s)" % (top[0]["name"], top[0]["score"])
                how_f = "top activity score in 02-content.json"
            gaps = data("02-content").get("content_gaps") or []
            if gaps:
                suggest, how_s = gaps[0], "first content gap in 02-content.json"
            why_f, why_s = "no activity scores in 02-content.json", "no content gap recorded"
            r["chart_rows"] = len(top)
        elif step_file == "04-market":
            rows = sorted([m for m in market if m["currency"] == cur], key=lambda m: m["low"]) or \
                sorted(market, key=lambda m: m["low"])
            if rows:
                m = rows[0]
                # V61: the label is the row's own unit (cost per sign-up, per lead, per MQL), said once: a channel's
                # "(cost per …)" bracket is dropped, so no double brackets
                unit = re.sub(r"^(cost )?per\s+", "", str(m.get("unit") or "MQL"), flags=re.I).strip() or "MQL"
                chan = re.sub(r"\s*\((?:cost )?per [^)]*\)\s*$", "", str(m["channel"]), flags=re.I)
                chan = re.sub(r"\s*\(([^)]*)\)", r", \1", chan)  # "Google Search (non-brand)": no bracket inside the bracket
                found = "Cost per %s from %s–%s (%s)" % (unit, sym(m["low"], m["currency"]),
                                                        sym(m["high"], m["currency"]).lstrip("€$£"), chan)
                how_f = "lowest range in 04-market.json data.cost_per_mql (%s figures first)" % cur
            within = [m["channel"] for m in market if m["currency"] == cur and ceiling is not None
                      and m["low"] <= ceiling]
            if within:
                suggest = "Within the %s ceiling at the low end: %s" % (sym(ceiling, cur), ", ".join(within))
                how_s = ("channels in 04-market.json data.cost_per_mql whose low end is at or under the "
                         "ceiling; only %s figures are compared" % cur)
            chans = [c for c in data("04-market").get("channels") or [] if isinstance(c, dict) and isinstance(c.get("fit"), (int, float))]
            if found is None and chans:  # rail-found: an awareness run has no cost per MQL; the channels it scored
                best = max(chans, key=lambda c: c["fit"])
                found = "%d channels scored; best fit %s (%s of 5)" % (len(chans), best.get("channel") or best.get("name"), best["fit"])
                how_f = "04-market.json data.channels: count and the highest fit"
            why_f = "no cost per MQL or scored channel in 04-market.json"
            why_s = "no channel in %s at or under the ceiling, or no ceiling" % cur
            r["chart_rows"] = len(market)
        elif step_file == "05-brand":
            d5 = data("05-brand")
            # V161: the brand file's proof-point table (P1, P2 …) is the count, as the copy check reads it (V85);
            # else 05-brand.json's own list (proof_points, or proof_points_top in runs that keep the full list in brand.md)
            pps = len(check_step.proof_points(b.run_dir, st)) or len(d5.get("proof_points") or d5.get("proof_points_top") or [])
            if pps or d5.get("proof_points") is not None or d5.get("offers") is not None:
                found = "%d proof points, %d offers" % (pps, len(d5.get("offers") or []))
                how_f = "proof points in the company's brand.md table (else 05-brand.json), offers in 05-brand.json"
            pb = (steps_by_key.get("05-brand") or {}).get("product_brand") or {}
            if pb.get("positioning"):
                suggest, how_s = pb["positioning"], "the campaign product's positioning in 05-brand.json"
            elif d5.get("positioning"):
                suggest = d5["positioning"]
                how_s = ("brand-level positioning in 05-brand.json; the product section is missing: %s"
                         % (pb.get("missing") or {}).get("positioning", ""))
            why_f, why_s = "no proof points or offers in 05-brand.json", "no positioning in 05-brand.json"
            r["product"] = {k: pb.get(k) for k in ("name", "positioning", "usp", "usp_label",
                                                     "proof_strength", "proof_note")}
            r["product"]["missing"] = {k: v for k, v in (pb.get("missing") or {}).items()
                                       if k in ("name", "positioning", "usp", "proof_strength")}
        elif step_file == "06-strategy":
            s6 = docs.get("06-strategy") or {}
            found = s6.get("headline") or (s6.get("summary") or [None])[0]
            how_f = "06-strategy.json headline" if s6.get("headline") else "06-strategy.json first summary bullet"
            suggest, how_s = data("06-strategy").get("message"), "06-strategy.json data.message"
            why_f, why_s = "no headline or summary in 06-strategy.json", "no message in 06-strategy.json"
        elif step_file == "06a-challenge":  # V45/V48: the verdict, then the first bolder option
            ch = data("06a-challenge")
            cons, opts = ch.get("contradictions") or [], ch.get("options") or []
            if ch.get("verdict") == "follows":
                found, how_f = ch.get("follows_line"), "06a-challenge.json follows_line"
                suggest, how_s = "Keep the plan", "verdict follows: no bolder options"
            elif ch.get("verdict") == "contradicts":
                found = "%d choice%s the research doesn't back" % (len(cons), "" if len(cons) == 1 else "s")
                how_f = "count of 06a-challenge.json contradictions"
                if opts:
                    suggest = "Bolder 1: %s" % opts[0].get("name")
                    how_s = "06a-challenge.json options[0].name"
            why_f, why_s = "no verdict in 06a-challenge.json", "no bolder option in 06a-challenge.json"
        elif step_file == "07-verify":
            v = data("07-verify")
            cnt = v.get("counts") or {}
            final = ((steps_by_key.get("07-verify") or {}).get("state") or {}).get("verdict")
            if final and v.get("verdict") and final != v["verdict"]:
                # V27: a coordinator check changed the verdict after the last verify file; its counts are stale
                found = "Verdict: %s (after the coordinator's check; last verify round said %s)" % (final, v["verdict"])
                how_f = "state.json steps.07-verify.verdict (final), 07-verify.json data.verdict (stale)"
                stale = ((steps_by_key.get("07-verify") or {}).get("state") or {}).get("stale") or {}
                suggest = stale.get("reason") if isinstance(stale, dict) else None
                how_s = "state.json steps.07-verify.stale.reason"
                why_f, why_s = "no verdict", "no reason recorded for the verdict change"
            elif v.get("verdict"):
                found = "Verdict: %s" % v["verdict"]
                if cnt:
                    found += "; %s pass, %s fail, %s unknown" % (cnt.get("pass", 0), cnt.get("fail", 0),
                                                               cnt.get("unknown", 0))
                how_f = "07-verify.json data.verdict and data.counts"
            if not suggest:
                s7 = docs.get("07-verify") or {}
                suggest = (s7.get("summary") or [None])[0]
                how_s = "07-verify.json first summary line"
                why_f, why_s = "no verdict in 07-verify.json", "no summary in 07-verify.json"
        elif step_file == "07-copy":
            c7 = data("07-copy")
            sc = sto["copy"]
            pieces = sc.get("variants") or []
            if pieces:
                found = "%d copy pieces" % len(pieces)
                how_f = "count of the pieces of copy in 07-copy.json"
            r["groups"] = sc.get("groups") or []
            if sc.get("recommend"):
                suggest, how_s = "Run %s" % sc["recommend"], "10-recommendation.json story.copy.recommend"
            elif c7.get("test_variable"):
                suggest = "Test the %s: A against B on %s" % (c7["test_variable"], c7.get("test_channel") or "?")
                how_s = "07-copy.json data.test_variable and data.test_channel"
            why_f, why_s = "no copy in 07-copy.json", "no copy recommendation or A/B test in the run"
            langs = sc.get("ad", {}).get("languages") if sc.get("ad") else None
            if not langs:
                main_l = c7.get("language")
                second = [x for x in (c7.get("languages") or []) if not str(x).startswith(main_l or "\0")]
                langs = {"main": main_l, "second": (str(second[0]).split()[0] if second else None)}
            r["languages"] = langs
            r["ads"] = ([dict(sc["ad"], recommended=True)] if sc.get("ad") else []) + \
                [dict(v, recommended=False) for v in sc.get("variants") or []]
            if not r["ads"]:
                missing(r, "ads", "no copy in 07-copy.json")
            if not (langs or {}).get("second"):
                absent(r, "languages", "the run names no second market language")
        elif step_file == "08-simulation":
            if chosen and chosen.get("cost_per_mql_p50") is not None:
                p50s = [o["cost_per_mql_p50"] for o in mains if o.get("cost_per_mql_p50") is not None]
                found = "%s per MQL, %s of %d options" % (
                    sym(chosen["cost_per_mql_p50"], cur),
                    "lowest" if chosen["cost_per_mql_p50"] == min(p50s) else "not the lowest", len(mains))
                how_f = "chosen option's P50 cost per MQL against the other options in 08-simulation.json"
            elif f.get("new_visitors_p50") is not None:  # rail-found: reach only when it was simulated
                found = ("%s reached, " % "{:,}".format(f["reach_p50"]) if f.get("reach_p50") is not None else "") + \
                    "{:,} new visitors (P50)".format(f["new_visitors_p50"]) + \
                    (" at %s each" % sym(int(round(f["cost_per_new_visitor_p50"])), cur) if f.get("cost_per_new_visitor_p50") is not None else "")
                how_f = AW_HOW
            suggest, how_s = rec.get("channel"), "10-recommendation.json data.channel"
            why_f, why_s = "chosen option not in the simulation", "no channel in 10-recommendation.json"
        elif step_file == "08-media-plan":
            if rec.get("budget_total") is not None and rec.get("mql_p50") is not None:
                found = "%s buys about %s MQLs (P50)" % (sym(rec["budget_total"], rec.get("currency") or cur),
                                                         rec["mql_p50"])
                how_f = "10-recommendation.json budget and expected MQLs"
            elif rec.get("budget_total") is not None and f.get("new_visitors_p50") is not None:
                found = "%s buys about %s new visitors (P50)" % (sym(rec["budget_total"], rec.get("currency") or cur),
                                                                 f["new_visitors_p50"])
                how_f = AW_HOW
            if rec.get("budget_total") is not None and rec.get("days") is not None:
                suggest = "%s over %s days" % (sym(rec["budget_total"], rec.get("currency") or cur), rec["days"])
                how_s = "10-recommendation.json data.budget"
            why_f = why_s = "no budget or expected MQLs in 10-recommendation.json"
        elif step_file == "10-recommendation":
            if f["prob_under_ceiling_pct"] is not None and ceiling is not None:
                found = "%d%% chance to stay under %s" % (f["prob_under_ceiling_pct"], sym(ceiling, cur))
                how_f = "chosen option's share of simulated runs under the ceiling"
            elif f.get("cost_per_new_visitor_p50") is not None:
                found = "%s per new visitor (P50), %s–%s" % (sym(f["cost_per_new_visitor_p50"], cur),
                                                             sym(f["cost_per_new_visitor_p10"], cur),
                                                             f["cost_per_new_visitor_p90"])
                how_f = AW_HOW
            if f["option"]:
                suggest = "Run %s" % f["option"] + ("; fallback %s" % f["fallback"] if fb else "")
                how_s = "chosen option, and the fallback in state.json budget_choice"
            why_f, why_s = "share under the ceiling not known", "no chosen option"
        else:  # a step with no summary of its own: its file's headline and first summary line
            d = docs.get(step_file) or {}
            lines = [x for x in [d.get("headline")] + list(d.get("summary") or []) if x]
            found = lines[0] if lines else None
            suggest = lines[1] if len(lines) > 1 else None
            how_f = how_s = "headline and first summary line of %s.json" % step_file
            why_f = "no headline or summary in %s.json" % step_file
            why_s = "no second summary line in %s.json" % step_file
        if step_file == "09-monitor":  # Found on the page's basis: the paid-media play-out when the run has one
            base = next((o for o in sim_options if o.get("chosen") and o.get("variant") == "main" and o.get("basis_option")), None)
            daily = b.load_json(os.path.join("raw", "09-daily-%s.json" % base["basis_option"])) if base else None
            last = (((daily or {}).get("option") or {}).get("per_day") or [None])[-1]
            if last and (last.get("mql") or {}).get("p50") is not None and (last.get("cost_per_mql") or {}).get("p50") is not None:
                found = "Day %d: about %s MQLs at %s per MQL (paid media)" % (last["day"], int(round(last["mql"]["p50"])),
                                                                                sym(last["cost_per_mql"]["p50"], cur))
                how_f = "last day of raw/09-daily-%s.json (the paid-media play-out)" % base["basis_option"]
            d9 = docs.get(step_file) or {}
            # Suggest: what the campaign manager does, from the chosen option's actions; never an internal note
            chosen9 = next((o for o in (d9.get("data") or {}).get("options") or [] if isinstance(o, dict) and o.get("chosen")), {})
            acts = [a for a in chosen9.get("actions") or [] if isinstance(a, dict) and a.get("action")
                    and not INTERNAL_NOTE.search(a["action"]) and "no decision" not in a["action"].lower()]
            pick = [l for l in key_results(list(d9.get("summary") or []), sim_options, f, found=found)
                    if not INTERNAL_NOTE.search(l)]
            if acts:
                suggest = "Day %s: %s" % (acts[0]["day"], acts[0]["action"]) if acts[0].get("day") else acts[0]["action"]
                how_s = "first manager action of the chosen option in 09-monitor.json data.options[].actions"
            elif pick:
                suggest, how_s = pick[0], "first summary line of 09-monitor.json on the page's basis"
        if not suggest:  # never a bare MISSING: the step's own summary line that is not already the Found line
            d = docs.get(step_file) or {}
            lines = [x for x in list(d.get("summary") or []) + [d.get("headline")] if isinstance(x, str) and x and x != found
                     and not INTERNAL_NOTE.search(x)]
            if lines:
                suggest, how_s = lines[0], "%s; first summary line of %s.json instead" % (why_s, step_file)
        if f.get("goal") == "awareness":  # fix D7: an awareness page names no MQL; use the step's next line that doesn't
            d = docs.get(step_file) or {}
            alt = [x for x in [d.get("headline")] + list(d.get("summary") or []) + [k.get("text") for k in d.get("key_findings") or []
                   if isinstance(k, dict)] if isinstance(x, str) and x and not MQL_WORD.search(x) and not INTERNAL_NOTE.search(x)]
            if isinstance(found, str) and MQL_WORD.search(found):
                found, how_f = (alt[0] if alt else None), "%s.json: first line without MQL (awareness run)" % step_file
            if isinstance(suggest, str) and MQL_WORD.search(suggest):
                rest = [x for x in alt if x != found]
                suggest, how_s = (rest[0] if rest else None), "%s.json: next line without MQL (awareness run)" % step_file
        r["found"] = plain_line(found, sim_options, f.get("currency"), f) if isinstance(found, str) else found  # text only; a structured value stays as it is
        r["suggest"] = plain_line(suggest, sim_options, f.get("currency"), f) if isinstance(suggest, str) else suggest
        if found:
            derived(r, "found", how_f)
        else:
            missing(r, "found", why_f)
        if suggest:
            derived(r, "suggest", how_s)
        else:
            missing(r, "suggest", why_s)

        # Pop-up detail: the step files' gaps (first few), the budget conditions or the stop rules.
        if step_file == "10-recommendation":
            items = rec.get("stop_rules") or []
            r["detail_label"] = "stop rules"
        elif step_file == "08-media-plan":
            items = list(f["conditions"])
            note = (data("08-media-plan").get("floor") or {}).get("note")
            items += [note] if note else []
            r["detail_label"] = "conditions"
        else:
            items = []
            for k in spec["files"]:
                items.extend((docs.get(k) or {}).get("gaps") or [])
            r["detail_label"] = "gaps"
        # all of them (the pop-up holds everything), MISSING lines at the end
        items = list(dict.fromkeys(worded(b, x) for x in items))  # W1; two gaps can read the same once worded
        r["detail"] = [x for x in items if not str(x).startswith("MISSING")] + [x for x in items if str(x).startswith("MISSING")]
        r["detail_more"] = 0
        # What the run lacks for this step's story card, said in the pop-up.
        notes = []
        if spec["story"] and spec["story"] != "research":
            for fld, why in (sto[spec["story"]].get("missing") or {}).items():
                notes.append(why)
        if step_file == "01-competitors" and "why" in (sto["research"].get("missing") or {}):
            notes.append("the three key research findings: " + sto["research"]["missing"]["why"])
        r["notes"] = sorted(set(notes), key=notes.index)
        # Everything the step found: its files' summary lines and key findings (the pop-up lists them all).
        res = []
        for k in spec["files"]:
            d = docs.get(k) or {}
            res += [x for x in d.get("summary") or [] if isinstance(x, str)]
            res += [x.get("text") for x in d.get("key_findings") or [] if isinstance(x, dict) and x.get("text")]
        r["results"] = sorted(set(res), key=res.index)
        heads = [(docs.get(k) or {}).get("headline") for k in spec["files"]]
        kf = [x.get("text") for k in spec["files"] for x in (docs.get(k) or {}).get("key_findings") or []
              if isinstance(x, dict) and x.get("text")]
        sm = [x for k in spec["files"] for x in (docs.get(k) or {}).get("summary") or [] if isinstance(x, str)]
        first = []
        if step_file == "08-simulation":  # the options and the biggest lever, on the page's basis
            mains = sorted([o for o in sim_options if o.get("variant") == "main" and o.get("cost_per_mql_p50") is not None],
                           key=lambda o: not o.get("chosen"))
            for o in mains:
                first.append("%s%s: about %s MQLs at %s per MQL (%s–%s)%s." % (
                    "Chosen, " if o.get("chosen") else "", "the %s option" % sym(o["budget"], cur) if o.get("budget") else o.get("label"),
                    o.get("mql_p50"), sym(o["cost_per_mql_p50"], cur), sym(o["cost_per_mql_p10"], cur), sym(o["cost_per_mql_p90"], cur),
                    ", %d%% of runs under the %s ceiling" % (round(100 * o["prob_under_ceiling"]), sym(ceiling, cur))
                    if o.get("prob_under_ceiling") is not None and ceiling is not None else ""))
            if sens:
                first.append("Biggest lever: %s, moving cost per MQL by about %s." % (sens[0]["label"].lower().replace("(linkedin", "(LinkedIn").replace("(google", "(Google"), sym(sens[0]["swing"], cur)))
        r["key_results"] = list(dict.fromkeys(worded(b, x) for x in key_results([h for h in heads if h] + kf + sm, sim_options, f, first, found)))
        has = {"competitors": any(c.get("score") is not None for c in competitors or []), "market": bool(market),
               "options": any(o.get("variant") == "main" and (o.get("cost_per_mql_p50") is not None or o.get("reach_p50") is not None)
                              for o in sim_options),
               "floor": f.get("mql_floor") is not None and f.get("mql_p50") is not None, "sweep": bool(sim_sweep),
               "product": bool((r.get("product") or {}).get("positioning")), "copy": True}
        if r["chart"] and not has.get(r["chart"], True):  # no chart data: a row of key figures instead
            derived(r, "chart", "no data for the %s chart in this run: key figures shown instead" % r["chart"])
            r["chart"] = None
        r["visual"] = None if r["chart"] else rail_visual(step_file, data(step_file), steps_by_key.get(step_file), f, cur)
        derived(r, "key_results", "headline, key findings and summary of the step's files: plain words, "
                                  "no duplicates, 3-5 lines; in mixed runs only paid-media cost figures")
        rail.append(r)

    # Pop-up rule (CLAUDE.md, Dashboard placement rules): every step's results live in a pop-up. A step
    # file no rail step shows (e.g. the inputs merge) goes into the final recommendation's pop-up; a pop-up
    # without key results or a Found line fails the build.
    shown = {x["step"] for r in rail for x in r["files"]}
    has = lambda v: any((v or {}).get(k) for k in ("headline", "summary", "key_findings", "decisions"))
    extra = [k for k, v in steps_by_key.items() if k not in shown and has(v)]  # a skipped step has nothing to show
    if extra and rail:
        rail[-1]["extra_steps"] = extra
        derived(rail[-1], "extra_steps", "step files no other pop-up shows")
    for r in rail:
        if not r.get("key_results"):
            b.error(r["files"][0]["step"] if r["files"] else "rail", "pop-up %s has no key results" % r["key"])
        if not r.get("found") and not (r.get("missing") or {}).get("found"):
            b.error(r["files"][0]["step"] if r["files"] else "rail", "pop-up %s has no Found line" % r["key"])
    return [f], rail, sens, market


# ---------------------------------------------------------------- FAQ (front page, under the verdict)

DATA_SOURCES = os.path.join("reference", "data-sources.md")
FAQ = [
    ("why_option", "Why this option?"),
    ("why_not_others", "Why not the other options?"),
    ("why_not_channel", "Why not another channel?"),
    ("why_mql", "Why MQLs and not ROI?"),
    ("fallback", "What if the plan falls through?"),
    ("reliability", "What would make the result more reliable?"),
]
FAQ_MAX = 6
# A research gap that says a channel could not be measured, and why (CLAUDE.md, Research rules:
# blocked platforms are recorded as not measured).
NOT_MEASURED_RE = re.compile(r"block|\b40[34]\b|\b429\b|not reachable|consent redirect|js shell|not measured|"
                             r"not checked", re.I)
GAP_RE = re.compile(r"^\s*(MISSING:|\[NEED\b|From public .* data\. Connect|Connect \S+ for your|Could not be read:|Not found:)", re.I)
NEED_OWNER_RE = re.compile(r"^\s*\[NEED:\s*([^:\]]+?)\s*(?::|\]\s*\S)")
# Step prefixes as in output-format.md (IDs).
STEP_PREFIX = {"07-verify": "07v", "08-media-plan": "08m", "08-simulation": "08s"}
FAQ_RULE_MQL = ("Campaign Lab measures up to the marketing qualified lead (MQL): a growth campaign is judged on "
                "cost per MQL against the target in the company's inputs file. Pipeline value and ROI are an "
                "optional view, used only when the company has confirmed real deal values, because a B2B sales "
                "cycle is longer than the campaign.")
FAQ_RULE_ROI = ("To show ROI: confirmed deal value and gross margin (inputs file §9) for the break-even view, "
                "plus win rates from MQL to SQL, opportunity and deal for the pipeline view.")


def channel_slug(c):
    return re.sub(r"[^a-z0-9]+", "-", str(c).lower()).strip("-")


def plan_names(label, channels):
    """V182: an option label names channels as the plan does ("TLDR AI $12,500 + Reddit $7,500"), never by their ids
    ("tldr-ai $12,500 / reddit $7,500")."""
    hit = False
    for c in sorted([c for c in channels or [] if isinstance(c, str)], key=len, reverse=True):
        slug = channel_slug(c)
        if slug and slug != c and re.search(r"(?<![\w-])%s(?![\w-])" % re.escape(slug), label):
            label, hit = re.sub(r"(?<![\w-])%s(?![\w-])" % re.escape(slug), c, label), True
    return re.sub(r"\s/\s", " + ", label) if hit else label


def build_front_v3(b, docs, f, rail, story, sim_options, front_sens):
    """The v7 front page's own datasets: v3_options (cost per MQL, or per new visitor for awareness,
    by option), v3_daily (spend and MQLs added up day by day, the chosen option's
    raw/09-daily-<id>.json) and v3_calendar (06-strategy.json timing.phases, 09-monitor.json fatigue
    days). Also writes the strategist's channels and formats ("LinkedIn · Single image ads") as the
    chosen option's label wherever the page shows it."""
    def data(key):
        return ((docs.get(key) or {}).get("data")) or {}
    aw = f.get("goal") == "awareness"
    opts = []
    raw_ceil = {r.get("id"): r.get("ceiling_check") or {}
                for r in ((b.load_json(os.path.join("raw", "08-sim-output.json")) or {}).get("options") or []) if isinstance(r, dict)}
    for o in data("08-simulation").get("options") or []:
        res = o.get("results") or {}
        if aw:
            nv, sp = res.get("new_visitors") or {}, (res.get("spend") or {}).get("p50")
            c = res.get("cost_per_new_visitor") or {q: round(sp / nv[p], 2) if sp and nv.get(p) else None
                                                    for q, p in (("p10", "p90"), ("p50", "p50"), ("p90", "p10"))}
        else:
            c = res.get("cost_per_mql") or {}
        base = next((r for r in sim_options if r.get("option") == o.get("id") and r.get("variant") == "main"
                     and r.get("basis")), None)  # mixed runs: the same paid-media basis as the key metrics
        if base and not aw:
            c = {q: base.get("cost_per_mql_" + q) for q in ("p10", "p50", "p90")}
            o = dict(o, prob_under_ceiling=base.get("prob_under_ceiling"))
        label = o.get("label") or o["id"]
        label = re.sub(r"^%s:\s*" % re.escape(str(o["id"])), "", label) or label  # V182: "bolder-2-lean: tldr-ai ..." drops its id
        label = plan_names(label, data("06-strategy").get("channels"))
        # "EUR 5,200 LinkedIn lead gen" reads "LinkedIn lead gen €5,200"
        short = re.sub(r"^(?:EUR|€)\s?([\d,.]+)\s+(.+)$", r"\2 €\1", re.split(r",\s| \(", label)[0].strip())
        if re.match(r"(?i)^same (budget|mix|channels?)$", short) and o.get("budget") is not None:  # V182: never a bare "Same budget"
            short = "%s over %s days" % (sym(o["budget"], f.get("currency")), o.get("days")) if o.get("days") else \
                    "%s, %s" % (sym(o["budget"], f.get("currency")), short.lower())
        row = {"key": o["id"], "short": short, "label": label, "chosen": bool(o.get("chosen")),
               "p10": c.get("p10"), "p50": c.get("p50"), "p90": c.get("p90"),
               "under_pct": int(round(100 * o["prob_under_ceiling"])) if o.get("prob_under_ceiling") is not None else None,
               "can_stop": o.get("can_stop"), "days": o.get("days"), "budget": o.get("budget")}
        if row["under_pct"] is None:  # fix D9: the chance comes from cl-simulate's own ceiling check
            cc = raw_ceil.get(o.get("id")) or {}
            pu = (cc.get("cost_per_new_visitor" if aw else "cost_per_mql") or {}).get("prob_under_ceiling")
            if pu is not None:
                row["under_pct"] = int(round(100 * pu))
                derived(row, "under_pct", "raw/08-sim-output.json options[%s].ceiling_check" % o.get("id"))
            else:
                b.error("08-simulation", "option %s has no chance under the ceiling (08-simulation.json prob_under_ceiling "
                                        "or raw/08-sim-output.json ceiling_check): the options chart would show '· –'" % o.get("id"))
        if aw:
            row["new_visitors_p50"] = (res.get("new_visitors") or {}).get("p50")
            row["reach_p50"] = (res.get("reach") or {}).get("p50")
        opts.append(row)
    # Fix D10: an option cheaper than the pick at P50 needs the recommendation's reason, or the build fails.
    pick = next((r for r in opts if r["chosen"]), None)
    whys = {str(x.get("option")): x.get("why") for x in data("10-recommendation").get("cheaper_options") or []
            if isinstance(x, dict) and x.get("why")}
    for r in opts:
        if pick and r is not pick and r.get("p50") is not None and pick.get("p50") is not None and r["p50"] < pick["p50"]:
            if not whys.get(str(r["key"])):
                b.error("10-recommendation", "option %s (P50 %s) is cheaper than the pick %s (P50 %s): add "
                        "data.cheaper_options [{\"option\": \"%s\", \"why\": \"...\"}] saying why the pick still wins"
                        % (r["key"], r["p50"], pick["key"], pick["p50"], r["key"]))
            else:
                r["why_not_picked"] = whys[str(r["key"])]
    shorts = [r["short"] for r in opts]
    for r in opts:  # two options with the same name: add the budget
        if shorts.count(r["short"]) > 1 and r["budget"] is not None:
            r["short"] = "%s %s" % (r["short"], sym(r["budget"], f.get("currency")))
    if not opts:
        b.warn("08-simulation", "no options for the options chart")

    chosen = next((o for o in data("08-simulation").get("options") or [] if o.get("chosen")), None)
    days, cal = [], []
    base = next((r for r in sim_options if chosen and r.get("option") == chosen["id"] and r.get("variant") == "main"
                 and r.get("basis_option")), None)  # mixed runs: the paid-media play-out, if the run has it
    raw = b.load_json(os.path.join("raw", "09-daily-%s.json" % base["basis_option"])) if base else None
    if base and raw is None:
        b.warn("09-monitor", "paid-media day-by-day file raw/09-daily-%s.json is missing: the day-by-day chart shows "
                             "the chosen option's own play-out (raw/09-daily-%s.json), not the paid-media basis of the "
                             "key metrics. Run simulate.py --daily %s to add it." % (base["basis_option"], chosen["id"], base["basis_option"]))
    if raw is None:
        raw = b.load_json(os.path.join("raw", "09-daily-%s.json" % chosen["id"])) if chosen else None
    for p in ((raw or {}).get("option") or {}).get("per_day") or []:
        row = {"key": str(p["day"]), "day": p["day"]}
        for q in ("p10", "p50", "p90"):
            row["spend_" + q] = (p.get("spend") or {}).get(q)
            if "mql" in p and not aw:  # fix D1: an awareness page draws no MQL panel
                row["mql_" + q] = p["mql"].get(q)
            if aw and "new_visitors" in p:  # fix D8: awareness draws new visitors where lead gen draws MQLs
                row["new_visitors_" + q] = p["new_visitors"].get(q)
        days.append(row)
    if not days:
        b.warn("09-monitor", "no raw/09-daily-<chosen option>.json: the day-by-day chart is empty")
    tm = data("06-strategy").get("timing") or {}
    ph = tm.get("phases") or []
    no_phases = not ph and tm.get("start") and chosen and chosen.get("days")
    if no_phases:  # one phase from timing.start for the live days; a pause written only as text is not drawn
        end = datetime.strptime(tm["start"], "%Y-%m-%d") + timedelta(chosen["days"] - 1)
        ph = [{"start": tm["start"], "end": end.strftime("%Y-%m-%d")}]
    if ph and ph[0].get("start") and ph[-1].get("end"):
        d = lambda s: datetime.strptime(s, "%Y-%m-%d")
        c = {"key": "calendar", "start": ph[0]["start"], "end": ph[-1]["end"],
             "phase1_days": (d(ph[0]["end"]) - d(ph[0]["start"])).days + 1,
             "from": "06-strategy.json timing.%s; 09-monitor.json fatigue; raw/09-daily-%s.json"
                     % ("start and the live days" if no_phases else "phases", chosen["id"])}
        if len(ph) > 1:
            c["pause_from"] = (d(ph[0]["end"]) + timedelta(1)).strftime("%Y-%m-%d")
            c["pause_to"] = (d(ph[1]["start"]) - timedelta(1)).strftime("%Y-%m-%d")
            c["restart"] = ph[1]["start"]
        mon = next((o for o in data("09-monitor").get("options") or [] if chosen and o.get("id") == chosen["id"]), {})
        c["markers"] = [{"day": x["day"], "text": "Fatigue warning: " + str(x.get("action") or "").split(";")[0]}
                        for x in mon.get("fatigue") or []
                        if isinstance(x.get("day"), int) and x["day"] < (chosen.get("days") or 0)][:1]
        if no_phases:
            missing(c, "pause_from", "06-strategy.json has no timing.phases: one phase from timing.start for "
                                     "the live days; any pause in timing.why is not drawn")
        cal.append(c)
    else:
        b.warn("06-strategy", "no timing.phases: the day-by-day chart has no calendar")

    # Channel and format: only the strategist's fields (front.channels / front.formats).
    if f.get("channels"):
        label = " + ".join(f["channels"]) + (" · " + " + ".join(f["formats"]) if f.get("formats") else "")
        for r in rail:
            if r.get("key") == "channel":
                r["suggest"] = label
                derived(r, "suggest", "06-strategy.json data.channels and data.formats")
            m = re.match(r"^(Option [^,]+), .+?, (\S+ over \d+ days)$", str(r.get("decision") or ""))
            if r.get("key") == "budget" and m:  # checkpoint 4 answer with the option named by its channel fields
                derived(r, "decision", "checkpoint 4 answer (%s), option named from 06-strategy.json data.channels and data.formats"
                        % r["decision"])
                r["decision"] = "%s, %s, %s" % (m.group(1), label, m.group(2))
            if r.get("key") == "final" and r.get("suggest"):
                r["suggest"] = "Run %s" % label + ("; fallback %s" % f["fallback"] if f.get("fallback") else "")
                derived(r, "suggest", "06-strategy.json data.channels and data.formats, and the fallback")
        for r in story:
            if r.get("key") == "channel":
                r["recommend"] = label
        for r in opts:
            if r["chosen"]:
                r["short"] = label
        for r in sim_options:
            if r.get("chosen") and r.get("variant") == "main":
                r["label"] = label
        for r in front_sens:
            if r.get("option") == f.get("option_id"):
                r["option_label"] = label
    return opts, days, cal


def worded(b, line):
    """A gap as the page shows it (rules.md, W1: scripts/wording.py): the connect wording for a source that is not connected."""
    if not hasattr(b, "_wording"):
        p = os.path.join(b.project, DATA_SOURCES)
        p = p if os.path.exists(p) else os.path.join(ROOT, DATA_SOURCES)
        b._wording = wording.parse(b.read_text(p) or "") if os.path.exists(p) else []
    return wording.phrase(line, b._wording)


def font_faces():
    """The page's two fonts as @font-face rules with the font files inlined (dashboard/v7-publish/fonts/), so a
    preview needs no network: tests load it many times, and a font fetch held the headless clock."""
    import base64
    d = os.path.join(ROOT, "dashboard", "v7-publish", "fonts")
    css = open(os.path.join(d, "fonts.css"), encoding="utf-8").read()
    return re.sub(r"url\(([\w.-]+\.woff2)\)", lambda m: "url(data:font/woff2;base64,%s)" % base64.b64encode(
        open(os.path.join(d, m.group(1)), "rb").read()).decode("ascii"), css)


COPY_TAG = re.compile(r"\s?\{(?:P\d+|\d{2}[a-z]?-F\d+)\}")  # V85: the copy's fact tags, stripped on the page


def scrub(b, value):
    """Every string value (never a key) worded by W1/W2, through worded()'s rows; copy fact tags removed (V85)."""
    if isinstance(value, dict):
        if wording.is_file_view(value):  # V65: an agent's or skill's file, shown exactly as written
            return value
        return {k: scrub(b, v) for k, v in value.items()}
    if isinstance(value, list):
        return [scrub(b, v) for v in value]
    if isinstance(value, str) and "{" in value:
        value = COPY_TAG.sub("", value)
    if isinstance(value, str) and re.search(r"\bMISSING\b|\bunread\b|\bnot measured\b", value, re.I):
        worded(b, "")  # loads the rows
        return wording.reword(value, b._wording)
    return value


def read_data_sources(b):
    """Rows of reference/data-sources.md: [{gap, matches (compiled), sources, status}]."""
    p = os.path.join(b.project, DATA_SOURCES)
    text = b.read_text(p) if os.path.exists(p) else None
    if not text:
        p = os.path.join(ROOT, DATA_SOURCES)
        text = b.read_text(p) if os.path.exists(p) else None
    if not text:
        b.warn("faq", "%s not found: gaps cannot be matched to data sources" % DATA_SOURCES)
        return []
    rows = []
    for line in text.splitlines():
        if not line.startswith("|") or set(line.replace("|", "").strip()) <= {"-", " ", ":"}:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4 or cells[0].lower() == "gap":
            continue
        words = [w.strip() for w in cells[1].split(";") if w.strip()]
        if not words:
            continue
        rows.append({"gap": cells[0], "sources": cells[2], "status": cells[3],
                     "re": re.compile("|".join(r"\b" + re.escape(w) for w in words), re.I)})
    return rows


MQL_WORD = re.compile(r"\bMQLs?\b")


def short(text, n=110):
    text = re.sub(r"\s+", " ", str(text)).strip()
    return text if len(text) <= n else text[: n - 1].rstrip(" ,;:") + "…"


def build_faq(b, st, docs, rec, front, sim_meta, sim_options):
    """The FAQ box under the final recommendation: one row per answer line, each with `from` (the
    run files and fields it was built from). A line the run cannot fill is a row with text null and
    the reason under missing. Fixed words are generic, so it works for any company."""
    def data(key):
        return ((docs.get(key) or {}).get("data")) or {}
    f = front
    cur = f.get("currency") or "EUR"
    mains = [o for o in sim_options if o.get("variant") == "main"]
    chosen = ([o for o in mains if o.get("chosen")] or [None])[0]
    bc = st.get("budget_choice") or {}
    ceiling = f.get("ceiling_value")
    c_status = (sim_meta.get("ceiling") or {}).get("status")
    lines = {k: [] for k, _ in FAQ}

    def add(q, text, sources):
        lines[q].append({"text": text, "from": sources})

    def gap_line(q, reason):
        lines[q].append({"text": None, "missing": {"text": reason}})

    def m(v):
        return sym(v, cur)

    def pct_of(o):
        return "%d%%" % round(100 * o["prob_under_ceiling"]) if o.get("prob_under_ceiling") is not None else None

    # 1. Why this option?
    q = "why_option"
    if chosen is None or f.get("option") is None:
        gap_line(q, "no chosen option in 08-simulation.json or state.json budget_choice")
    else:
        bits = [f["option"]]
        if f.get("channel"):
            bits.append(" on %s" % f["channel"])
        if f.get("budget_total") is not None and f.get("days") is not None:
            bits.append(": %s over %s days" % (m(f["budget_total"]), f["days"]))
        add(q, "".join(bits) + ".", ["08-simulation.json options (chosen)", "10-recommendation.json data.channel",
                                     "10-recommendation.json data.budget"])
        if f.get("cost_per_mql_p50") is not None and ceiling is not None:
            add(q, "Simulated cost per MQL %s / %s / %s (P10 / P50 / P90) against a %s ceiling%s."
                % (m(f["cost_per_mql_p10"]), m(f["cost_per_mql_p50"]), m(f["cost_per_mql_p90"]), m(ceiling),
                   " (%s)" % c_status if c_status else ""),
                ["10-recommendation.json data.expected.cost_per_mql", "08-simulation ceiling"])
        else:
            gap_line(q, "expected cost per MQL or ceiling not in the run")
        p50s = [o["cost_per_mql_p50"] for o in mains if o.get("cost_per_mql_p50") is not None]
        if pct_of(chosen) and chosen.get("cost_per_mql_p50") is not None:
            add(q, "%s of simulated runs stay under the ceiling; its P50 cost per MQL is %s of the %d simulated "
                   "options." % (pct_of(chosen), "the lowest" if chosen["cost_per_mql_p50"] == min(p50s)
                                 else "not the lowest", len(mains)),
                ["08-simulation.json options: prob_under_ceiling and cost_per_mql P50"])
        else:
            gap_line(q, "share of runs under the ceiling not in 08-simulation.json")
        dec, rating = checkpoint_answer(st, budget_cp(st))
        if dec:
            add(q, "Chosen at checkpoint %s%s: %s." % (budget_cp(st), " (rating %s/5)" % rating if rating is not None else "",
                                                      str(dec).rstrip(".")),
                ["state.json checkpoints.%s" % budget_cp(st)])
        else:
            gap_line(q, "no answer at the budget checkpoint in state.json")
        if f.get("below_floor"):
            add(q, "About %s MQLs at P50 is below the %s-MQL floor: a learning test, not proof."
                % (f["mql_p50"], f["mql_floor"]),
                ["10-recommendation.json data.expected.mqls", "08-media-plan.json data.floor"])

    # 2. Why not the other options?
    q = "why_not_others"
    others = [o for o in mains if not o.get("chosen")]
    fb_label = f.get("fallback")
    if not mains:
        gap_line(q, "no simulated options in 08-simulation.json")
    elif not others:
        gap_line(q, "only one option in 08-simulation.json (the media plan should offer 2–3)")
    for o in others:
        name = o.get("label") or o.get("option")
        head = name + (", %s over %s days" % (m(o.get("budget")), o.get("days")) if o.get("budget") is not None else "")
        if o.get("cost_per_mql_p50") is None:
            add(q, "%s: no simulated cost per MQL." % head, ["08-simulation.json options[%s]" % o.get("option")])
            continue
        txt = "%s: P50 %s per MQL (P10–P90 %s–%s)" % (head, m(o["cost_per_mql_p50"]), m(o.get("cost_per_mql_p10")),
                                                     m(o.get("cost_per_mql_p90")).lstrip("€$£"))
        if pct_of(o):
            txt += ", %s of runs under the ceiling" % pct_of(o)
        if o.get("mql_p50") is not None:
            txt += ", %s MQLs at P50" % o["mql_p50"]
        if chosen and chosen.get("cost_per_mql_p50") is not None:
            d = o["cost_per_mql_p50"] - chosen["cost_per_mql_p50"]
            txt += "; P50 %s %s the chosen option" % (m(abs(d)), "above" if d > 0 else "below") if d else \
                "; same P50 as the chosen option"
        txt += "." + (" Kept as the fallback." if fb_label and fb_label == o.get("label") else "")
        add(q, txt, ["08-simulation.json options[%s]" % o.get("option")])

    # 3. Why not another channel?
    q = "why_not_channel"
    rejected = data("06-strategy").get("channels_rejected") or []
    for i, x in enumerate(rejected):
        if isinstance(x, dict) and x.get("channel"):
            add(q, "%s: %s" % (x["channel"], x.get("why_not") or "no reason given"),
                ["06-strategy.json data.channels_rejected[%d]" % i])
    if not rejected:
        alt = data("06-strategy").get("alternative")
        if alt:
            add(q, alt, ["06-strategy.json data.alternative (schema 1 run: no channels_rejected)"])
        else:
            gap_line(q, STORY_NO_FIELD % ("06-strategy.json", "channels_rejected"))
    not_measured = []
    for k in RESEARCH_STEPS:
        for i, g in enumerate((docs.get(k) or {}).get("gaps") or []):
            w = worded(b, g) if isinstance(g, str) else g
            if isinstance(g, str) and (w != g or NOT_MEASURED_RE.search(g)):  # W1: connect wording, or the failure as written
                line = w.rstrip(".") if w != g else "Could not read: " + re.sub(r"^\s*MISSING:\s*", "", g).rstrip(".")
                if line not in [x for x, _ in not_measured]:
                    not_measured.append((line, "%s.json gaps[%d]" % (k, i)))
    for text, src in not_measured[:FAQ_MAX]:
        add(q, short(text, 160) + ".", [src])
    if len(not_measured) > FAQ_MAX:
        extra = len(not_measured) - FAQ_MAX
        add(q, "%d more research gap%s: see the research steps in the lab."
            % (extra, "" if extra == 1 else "s"), ["%s.json gaps" % k for k in RESEARCH_STEPS])

    # 4. Why MQLs and not ROI?
    q = "why_mql"
    add(q, FAQ_RULE_MQL, ["rules.md, Purpose and Simulation rules"])
    pv = sim_meta.get("pipeline_view")
    if isinstance(pv, str) and pv.strip():
        add(q, "Pipeline view in this run: %s." % pv.strip().rstrip("."), ["08-simulation.json data.pipeline_view"])
    elif isinstance(pv, dict) and pv:
        add(q, "Pipeline view in this run: %s." % short(fmt_obj(pv), 160), ["08-simulation.json data.pipeline_view"])
    else:
        gap_line(q, "08-simulation.json does not say whether the pipeline view was shown")
    if f.get("breakeven"):
        add(q, "Break-even (%s): %s" % (f.get("breakeven_label") or "assumption", f["breakeven"]),
            ["08-simulation.json deal_breakeven (chosen option)"])
    else:
        gap_line(q, (f.get("missing") or {}).get("breakeven") or "no break-even view in this run")
    db = (chosen or {}).get("deal_breakeven") or {}
    status = db.get("status")
    if status == "confirmed":
        add(q, FAQ_RULE_ROI + " Deal value and gross margin are confirmed for this run.",
            ["rules.md, Simulation rules", "08-simulation.json deal_breakeven.status"])
    elif status == "assumption":
        add(q, FAQ_RULE_ROI + " In this run deal value and gross margin are assumptions until the company "
                              "confirms them.", ["rules.md, Simulation rules", "08-simulation.json deal_breakeven.status"])
    else:
        add(q, FAQ_RULE_ROI, ["rules.md, Simulation rules"])
        names = ", ".join(INPUT_NAMES.get(k, k) for k in db.get("missing_inputs") or []) or "deal value, gross margin"
        gap_line(q, "%s (inputs file §9) not in this run" % names)

    # 5. What if the plan falls through?
    q = "fallback"
    if f.get("conditions"):
        add(q, "The plan holds only if: %s." % "; ".join(f["conditions"]), ["state.json budget_choice.conditions"])
    else:
        gap_line(q, "no conditions in state.json budget_choice")
    if "fallback" in (f.get("absent") or {}):
        add(q, "No fallback was named at the budget choice.", ["state.json budget_choice.fallback"])
    elif f.get("fallback_cost_per_mql_p50") is not None:
        add(q, "Otherwise run %s: %s over %s days, P50 %s per MQL, %s%% of runs under the ceiling."
            % (f["fallback"], m(f["fallback_budget"]), f["fallback_days"], m(f["fallback_cost_per_mql_p50"]),
               f["fallback_prob_pct"]),
            ["state.json budget_choice.fallback", "08-simulation.json options"])
    elif f.get("fallback"):
        add(q, "Otherwise: %s." % f["fallback"], ["state.json budget_choice.fallback"])
        gap_line(q, "the fallback in state.json matches no simulated option, so its numbers are not known")
    triggers = [t for t in sim_meta.get("triggers") or [] if isinstance(t, dict)]
    for i, t in enumerate(triggers[:FAQ_MAX]):
        add(q, "If %s, then %s." % (str(t.get("if")).rstrip("."), str(t.get("then")).rstrip(".")),
            ["08-simulation.json data.triggers[%d]" % i])
    if len(triggers) > FAQ_MAX:
        add(q, "%d more trigger points in the lab (Simulation)." % (len(triggers) - FAQ_MAX),
            ["08-simulation.json data.triggers"])
    if not triggers:
        gap_line(q, "no trigger points in 08-simulation.json")

    # 6. What would make the result more reliable?
    q = "reliability"
    table = read_data_sources(b)
    gaps, notes = [], []
    for k in STEP_FILES:
        for i, g in enumerate((docs.get(k) or {}).get("gaps") or []):
            if not isinstance(g, str):
                continue
            (gaps if GAP_RE.match(g) else notes).append((k, i, g))
    groups, owners, unmapped = [], {}, []
    for row in table:
        hits = [(k, i, g) for k, i, g in gaps if row["re"].search(g)]
        if hits:
            groups.append((row, hits))
    matched = {(k, i) for _, hits in groups for k, i, _ in hits}
    for k, i, g in gaps:
        if (k, i) in matched:
            continue
        mo = NEED_OWNER_RE.match(g)
        if mo and len(mo.group(1).split()) <= 3:
            owners.setdefault(mo.group(1), []).append((k, i, g))
        else:
            unmapped.append((k, i, g))

    def steps_of(hits):
        keys = sorted({STEP_PREFIX.get(k, k[:2]) for k, _, _ in hits})
        return ("step " if len(keys) == 1 else "steps ") + ", ".join(keys)

    def refs(hits):
        return ["%s.json gaps[%d]" % (k, i) for k, i, _ in hits]

    def example(g):
        return short(re.sub(r"^\s*(MISSING:\s*|\[NEED:\s*)", "", g).rstrip("]."), 90)

    if not gaps:
        if docs and any(d for d in docs.values()):
            add(q, "No gaps recorded in this run's step files.",
                ["%s.json gaps" % k for k in STEP_FILES])
    for row, hits in groups:
        add(q, "%s: %d gap%s (%s), e.g. “%s”. Would close it: %s (%s)."
            % (row["gap"], len(hits), "" if len(hits) == 1 else "s", steps_of(hits), example(hits[0][2]),
               row["sources"], row["status"]),
            refs(hits) + [DATA_SOURCES])
    for owner, hits in owners.items():
        add(q, "To confirm with %s: %d item%s (%s), e.g. “%s”. Closed by a written answer from "
               "them, not by a data source." % (owner, len(hits), "" if len(hits) == 1 else "s", steps_of(hits),
                                                example(hits[0][2])),
            refs(hits))
    if unmapped:
        add(q, "%d other gap%s with no data source mapped yet (%s), e.g. “%s”. Add a row to %s "
               "when a source exists." % (len(unmapped), "" if len(unmapped) == 1 else "s", steps_of(unmapped),
                                          example(unmapped[0][2]), DATA_SOURCES),
            refs(unmapped) + [DATA_SOURCES])
    if notes:
        add(q, "%d further note%s on method and data quality in the steps' gaps: see the lab."
            % (len(notes), "" if len(notes) == 1 else "s"), refs(notes))

    rows = []
    for n, (q, question) in enumerate(FAQ, start=1):
        for i, ln in enumerate(lines[q], start=1):
            r = {"key": "%s:%d" % (q, i), "q": q, "n": n, "question": question, "line": i, "text": ln["text"],
                 "from": ln.get("from") or []}
            if ln.get("missing"):
                missing(r, "text", ln["missing"]["text"])
            else:
                derived(r, "text", "built from " + "; ".join(r["from"]))
            rows.append(r)
        if not lines[q]:
            rows.append(missing({"key": "%s:1" % q, "q": q, "n": n, "question": question, "line": 1,
                                 "from": []}, "text", "nothing in the run answers this question"))
    return rows


def fmt_obj(d):
    return ", ".join("%s: %s" % (k, v) for k, v in d.items())


def read_competitors(b, docs):
    """Competitor reference activity from 02-content (proxy: reach and clicks are not public)."""
    ranks = {c.get("name"): c.get("rank") for c in
             ((docs.get("01-competitors") or {}).get("data") or {}).get("competitors") or []}
    rows = []
    for c in ((docs.get("02-content") or {}).get("data") or {}).get("competitors") or []:
        chans = []
        for ch in c.get("channels") or []:
            if ch.get("volume_per_month") is None:
                chans.append("%s: no data" % ch.get("channel"))  # W1: never "not measured"
            else:
                chans.append("%s: %s pieces/month, quality %s%s%s" % (
                    ch.get("channel"), ch.get("volume_per_month"), ch.get("quality"),
                    ", spike" if ch.get("spike") else "",
                    (" (" + ", ".join(ch.get("top_topics") or []) + ")") if ch.get("top_topics") else ""))
        rows.append({"key": c.get("name"), "name": c.get("name"), "rank": ranks.get(c.get("name")),
                     "score": c.get("score"), "channels": chans, "label": "proxy",
                     "sources": sorted({s for ch in c.get("channels") or [] for s in ch.get("sources") or []})})
    return rows


# ---------------------------------------------------------------- messages

def read_messages(b):
    doc = b.load_json("messages.json")
    if doc is None:
        return None
    counts = {}
    for m in doc.get("messages") or []:
        c = counts.setdefault(m.get("step") or "run", {"open": 0, "in_progress": 0, "answered": 0,
                                                       "applied": 0, "withdrawn": 0})
        s = m.get("status")
        if s in c:
            c[s] += 1
    return counts


# ---------------------------------------------------------------- cards

def worst_status(statuses):
    order = ["failed", "blocked", "running", "waiting", "pending", "stopped", "skipped", "done"]
    present = [s for s in statuses if s]
    if not present:
        return None
    for s in order:
        if s in present:
            return s
    return present[0]


def build_cards(steps_by_key, checkpoints, rec, msg_counts):
    cps = {c["checkpoint"]: c for c in checkpoints}
    cards = []
    for c in CARDS:
        parts = []
        for key in c["parts"]:
            if key.startswith("checkpoint-"):
                cp = cps.get(key) or {}
                parts.append({"kind": "checkpoint", "key": key,
                              "status": (cp.get("state") or {}).get("status"),
                              "decision": (cp.get("final") or {}).get("decision"),
                              "rating": (cp.get("final") or {}).get("rating"),
                              "showings": cp.get("showing_count")})
                continue
            s = steps_by_key.get(key) or {}
            st = s.get("state") or {}
            parts.append({"kind": "step", "key": key, "agent": s.get("agent"),
                          "status": st.get("status"), "output": st.get("output"),
                          "verdict": st.get("verdict"), "stale": st.get("stale"),
                          "attempts": st.get("attempts"), "finished": st.get("finished"),
                          "note": st.get("note"), "headline": s.get("headline"),
                          "gap_count": s.get("gap_count"), "mode": s.get("mode")})
        main = steps_by_key.get(c["parts"][0] if not c["parts"][0].startswith("checkpoint")
                                else c["parts"][1]) or {}
        mstate = main.get("state") or {}
        card = {"n": c["n"], "id": c["id"], "name": c["name"], "step": main.get("step"),
                "agent": main.get("agent"),
                "agents": [p["agent"] for p in parts if p["kind"] == "step" and p.get("agent")],
                "status": worst_status([p["status"] for p in parts]),
                "output": mstate.get("output"), "attempts": mstate.get("attempts"),
                "mode": main.get("mode"), "headline": main.get("headline"),
                "gap_count": sum(p.get("gap_count") or 0 for p in parts if p["kind"] == "step"),
                "checkpoint_after": c.get("checkpoint_after"), "parts": parts}
        derived(card, "status", "worst status among the card's parts (state.json)")
        if c["n"] == 8:
            # The simulation, not the media plan, carries the card's main result.
            sim = steps_by_key.get("08-simulation") or {}
            card["headline"] = sim.get("headline")
            card["step"] = "08-simulation"
            card["output"] = (sim.get("state") or {}).get("output")
        if msg_counts is None:
            card["open_messages"] = None
            absent(card, "open_messages", "no messages.json in the run yet (inbox not built)")
        else:
            card["open_messages"] = sum((msg_counts.get(p["key"]) or {}).get("open", 0) for p in parts)
        if card["headline"] is None:
            missing(card, "headline", "step has no headline or summary")
        if c["n"] == 10 and rec:
            card["recommendation"] = rec
        cards.append(card)
    return cards


# ---------------------------------------------------------------- personal-data check

# Key shapes no dashboard file may hold, besides the values in secrets.local.env.
KEY_PATTERNS = [("an API key (sk-...)", r"\bsk-[A-Za-z0-9_-]{16,}"), ("a Slack token", r"\bxox[abpr]-[A-Za-z0-9-]{10,}"),
                ("an AWS key", r"\bAKIA[0-9A-Z]{16}\b"), ("a Google API key", r"\bAIza[0-9A-Za-z_-]{35}\b"),
                ("a Slack webhook URL", r"https://hooks\.slack\.com/services/\S+"),
                ("a webhook.site URL", r"https://webhook\.site/[0-9a-f-]{36}"), ("a bearer token", r"\bBearer\s+[A-Za-z0-9._-]{20,}")]


def key_leaks(text):
    """What in the text looks like a key: names only (the key's name in secrets.local.env, or its shape)."""
    found = [name for name, v in connect.load_secrets().items() if len(v) >= 8 and v in text]
    found += [what for what, pat in KEY_PATTERNS if re.search(pat, text)]
    return found


def scan_personal(b, rel, text):
    hits = sorted(set(EMAIL_RE.findall(text or "")))
    if hits:
        b.warn(rel, "possible personal data (email address) in output: %d hit(s)" % len(hits))


# ---------------------------------------------------------------- main build

def collect_missing(obj, where, out):
    if isinstance(obj, dict):
        for f, why in (obj.get("missing") or {}).items():
            out.append({"where": where, "field": f, "reason": why})
        for k, v in obj.items():
            if k in ("missing", "derived"):
                continue
            if isinstance(v, (dict, list)):
                collect_missing(v, "%s.%s" % (where, k), out)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            sub = where
            if isinstance(v, dict):
                tag = v.get("id") or v.get("step") or v.get("checkpoint") or v.get("key") or v.get("option")
                sub = "%s[%s]" % (where, tag if tag is not None else i)
                if v.get("variant") not in (None, "main"):
                    sub += "(%s)" % v["variant"]
            collect_missing(v, sub, out)


RUN_REF = re.compile(r"\bruns/([A-Za-z0-9][\w.-]*)")


def missing_run_refs(b):
    """Every 'runs/<folder>' this run's files name must be a folder in runs/: a reference to a run
    that does not ship is written as plain text ("earlier internal run"), never as a path."""
    bad = {}
    for root, dirs, files in os.walk(b.run_dir):
        dirs[:] = [d for d in dirs if d != "dashboard"]  # the build's own output
        for name in files:
            if not name.endswith((".json", ".md")):
                continue
            path = os.path.join(root, name)
            with open(path, encoding="utf-8", errors="replace") as f:
                text = f.read()
            for run in {r.rstrip(".-") for r in RUN_REF.findall(text)}:  # "... runs/x." ends a sentence
                if not os.path.isdir(os.path.join(b.project, "runs", run)):
                    bad.setdefault(run, []).append(os.path.relpath(path, b.run_dir))
    return bad


RENDER_FROM = (1, 2, 0, 4)  # runs from 1.2.0-dev.4 on: agents write no .md, scripts/render.py makes it


def precheck(b, st):
    """Before building: every finished step's JSON and readable report must exist (check_step.py's file
    checks; the rest of each file is checked while building)."""
    if st.get("schema") != "campaign-lab/state@2":
        return  # older runs keep their own shape and are read as they are
    done = [k for k in STEP_FILES if ((st.get("steps") or {}).get(k) or {}).get("status") == "done"]
    need_report = check_step.version(st.get("plugin_version")) < RENDER_FROM  # newer runs: the builder renders it
    was, check_step.WRITE_FIXES = check_step.WRITE_FIXES, False  # V186: a build only reads the run, never fixes it
    try:
        fixes = [p for k in done for p in check_step.check(b.run_dir, k, need_report=need_report)[0] if "is missing" in p]
    finally:
        check_step.WRITE_FIXES = was
    fixes += ["%s names runs/%s, which is not in runs/: write it as plain text, not a path" % (", ".join(sorted(f)[:3]), r)
              for r, f in sorted(missing_run_refs(b).items())]
    if fixes:
        raise SystemExit("not built: step files are missing:\n" + "\n".join(fixes))


def build(run_dir, out_dir=None):
    b = Build(run_dir)
    if not os.path.isdir(b.run_dir):
        raise SystemExit("not a folder: %s" % run_dir)
    out_dir = os.path.abspath(out_dir or b.path("dashboard"))
    st, run = read_state(b)
    precheck(b, st)

    steps, docs, sources, findings, evidence = [], {}, [], [], []
    for key in STEP_FILES:
        row, doc = read_step(b, st, key)
        docs[key] = doc
        steps.append(row)
        sources.extend(read_sources(b, key, doc))
        f, e = read_evidence(b, key, doc, row)
        findings.extend(f)
        evidence.extend(e)
    steps.insert(STEP_FILES.index("05-brand") + 1, read_inputs_merge(b, st))
    steps_by_key = {s["step"]: s for s in steps}
    steps_by_key["05-brand"]["product_brand"] = read_product_brand(run, docs)
    CASE.clear()  # V26: channel names keep their real casing in labels made from snake_case names
    for name in ((docs.get("06-strategy") or {}).get("data") or {}).get("channels") or []:
        for w in str(name).split():
            if w != w.lower() and w != w.capitalize():
                CASE[w.lower()] = w

    # Reports: copy, check references, scan for personal data.
    reports = {}
    for s in steps:
        if not s.get("report_file"):
            continue
        text = b.rendered.get(s["step"]) or b.read_text(resolve_inside_project(b, s["report"]))
        reports[s["step"]] = text
        s["unresolved_refs"] = check_refs(b, s["step"], docs.get(s["step"]) or {}, text)
        scan_personal(b, s["report"], text)
    for key, doc in docs.items():
        scan_personal(b, "%s.json" % key, json.dumps(doc, ensure_ascii=False))
    scan_personal(b, "state.json", json.dumps(st, ensure_ascii=False))

    checkpoints = read_checkpoints(b, st)
    goal = (((docs.get("10-recommendation") or {}).get("data") or {}).get("goal")
            or ((docs.get("06-strategy") or {}).get("data") or {}).get("goal"))
    sim_meta, sim_options, sim_sens, sim_brk, sim_sweep = read_simulation(
        b, st, docs.get("08-simulation"), docs.get("08-media-plan"), goal)
    rec = read_recommendation(b, st, docs.get("10-recommendation"), sim_options)
    msg_counts = read_messages(b)
    cards = build_cards(steps_by_key, checkpoints, rec, msg_counts)
    story = build_story(b, st, docs, steps_by_key, rec, sim_options, sim_meta)
    competitors = read_competitors(b, docs)
    run["schema1_run"] = not any(is_schema2(d) for d in docs.values() if d)
    if run["schema1_run"]:
        run["schema_note"] = ("schema 1 run: fields added in schema 2 (finding IDs, quotes, decision "
                              "reasons, checkpoint showings) are MISSING or derived; the files are "
                              "never rewritten")
    if msg_counts is None:
        absent(run, "messages", "no messages.json in the run yet (inbox not built)")
    else:
        run["messages"] = msg_counts
    front, rail, front_sens, market_cpm = build_front(
        b, st, run, docs, steps_by_key, rec, story, sim_meta, sim_options, sim_sens, sim_brk, sim_sweep,
        competitors)
    if reports.get("10-recommendation") and b.rendered.get("10-recommendation"):  # V178: the report says what the page shows
        fixed = estimated_metrics(docs.get("10-recommendation") or {}, front[0])
        if fixed is not docs.get("10-recommendation"):
            ev = b.load_json(os.path.basename(fixed.get("evidence") or "10-recommendation.evidence.json"))
            reports["10-recommendation"] = render.render_step(fixed, ev, b._wording)
    own = b.load_json("10-results.json")  # V182: the final step's file; old runs: built here from their saved files
    front[0]["results"] = own if isinstance(own, dict) and own.get("schema") == RESULTS_SCHEMA else results_doc(front[0], sim_options)
    rdoc = docs.get("10-recommendation") or {}
    front[0]["card_notes"] = card_note(front[0], dict(rdoc.get("data") or {}, gaps=rdoc.get("gaps")))
    v3_options, v3_daily, v3_calendar = build_front_v3(b, docs, front[0], rail, story, sim_options, front_sens)
    faq = build_faq(b, st, docs, rec, front[0], sim_meta, sim_options)

    # Row keys: the dashboard marks a table once and finds each row by its "key" (Data type,
    # "Tables"); a record's fields cannot be marked, so one-record datasets are one-row lists.
    for r in sources:
        r["key"] = "%s:%s" % (r["step"], r["id"])
    for r in findings:
        r["key"] = r["id"]
    for r in evidence:
        r["key"] = "%s:%s" % (r["finding"], r["source"])
    for r in sim_options:
        r["key"] = "%s:%s" % (r["option"], r["variant"])
    for r in sim_sens:
        r["key"] = "%s:%s" % (r.get("option"), r.get("assumption"))
    for r in sim_brk:
        r["key"] = "%s:%s" % (r.get("option"), r.get("assumption"))
    for r in sim_sweep:
        r["key"] = "%s:%s:%s" % (r["option"], r["variant"], r["lead_to_mql"])
    for r in steps:
        r["key"] = r["step"]
    for r in checkpoints:
        r["key"] = r["checkpoint"]
        fin = r.get("final") or {}
        r["decision"], r["rating"], r["date"] = fin.get("decision"), fin.get("rating"), fin.get("date")
    rec["key"] = rec.get("option_id") or "recommendation"
    c = sim_meta.get("ceiling") or {}
    sim_meta.update({"key": "simulation", "ceiling_value": c.get("value"),
                     "ceiling_currency": c.get("currency"), "ceiling_status": c.get("status")})
    reports_rows = [{"key": k, "step": k, "report": steps_by_key[k]["report"], "text": t}
                    for k, t in reports.items()]

    datasets = {
        "run": run, "steps": cards, "step_view": steps, "findings": findings, "sources": sources,
        "evidence": evidence, "checkpoints": checkpoints, "recommendation": [rec],
        "sim_meta": [sim_meta], "sim_options": sim_options, "sim_sensitivity": sim_sens,
        "sim_breakeven": sim_brk, "sim_sweep": sim_sweep, "reports": reports_rows,
        "story": story, "competitors": competitors,
        "front": front, "rail": rail, "front_sens": front_sens, "market_cpm": market_cpm,
        "faq": faq, "v3_options": v3_options, "v3_daily": v3_daily, "v3_calendar": v3_calendar,
        "lab": lab_map.dataset(LAB),
    }

    # Write
    if os.path.isdir(out_dir):
        shutil.rmtree(out_dir)
    os.makedirs(os.path.join(out_dir, "reports"))
    files = []

    def emit(rel, text, dataset_id, fmt):
        p = os.path.join(out_dir, rel)
        with open(p, "w", encoding="utf-8") as f:
            f.write(text)
        data = text.encode("utf-8")
        files.append({"path": rel, "dataset": dataset_id, "format": fmt, "bytes": len(data),
                      "sha256": hashlib.sha256(data).hexdigest()})

    missing_list = []
    for name, value in datasets.items():
        collect_missing(value, name, missing_list)
    datasets["build_check"] = [{
        "key": "build", "errors": len(b.errors), "warnings": len(b.warnings),
        "missing": len(missing_list), "sources": len(sources),
        "sources_undated": sum(1 for s in sources if s["undated"]),
        "issues": [dict(level="error", **e) for e in b.errors] +
                  [dict(level="warning", **w) for w in b.warnings]}]

    # W1/W2: every text the page shows is worded by scripts/wording.py (never MISSING, unread or not measured).
    datasets = {name: scrub(b, value) for name, value in datasets.items()}
    # No key may reach a dashboard file: stop before anything is written (the value is never printed).
    leaks = key_leaks(json.dumps(datasets, ensure_ascii=False) + "".join(reports.values()))
    if leaks:
        raise SystemExit("build stopped, nothing written: the run's files hold %s. Remove it from the run files; "
                         "keys belong only in secrets.local.env." % ", ".join(sorted(set(leaks))))
    for name, value in datasets.items():
        emit("%s.json" % name, json.dumps(value, ensure_ascii=False, indent=1, sort_keys=False) + "\n",
             name, "json")
    for key, text in reports.items():
        # Plain copies for reading on disk; the page reads the "reports" dataset.
        emit("reports/%s.md" % key, text, None, "text")
    hasher = hashlib.sha256()
    for f in sorted(files, key=lambda x: x["path"]):
        hasher.update(("%s %s\n" % (f["path"], f["sha256"])).encode())
    manifest = {
        "schema": "campaign-lab/dashboard@1", "builder": "scripts/build_dashboard.py",
        "builder_version": VERSION, "run": run["run"], "run_status": run.get("status"),
        "state_schema": run["state_schema"],
        "step_schemas": {k: schema_of(d) if d else None for k, d in docs.items()},
        "built": datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds"),
        "files": files, "manifest_hash": hasher.hexdigest(),
        "validation": {"ok": not b.errors, "errors": b.errors, "warnings": b.warnings},
        "missing_count": len(missing_list), "missing": missing_list,
    }
    with open(os.path.join(out_dir, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
        f.write("\n")
    return manifest


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("run", help="run folder, e.g. runs/example-claude-design")
    ap.add_argument("--out", help="output folder (default: <run>/dashboard)")
    a = ap.parse_args(argv)
    m = build(a.run, a.out)
    v = m["validation"]
    print("build_dashboard.py v%s · %s · %d files · %d missing fields · %d errors · %d warnings"
          % (VERSION, m["run"], len(m["files"]), m["missing_count"], len(v["errors"]),
             len(v["warnings"])))
    for e in v["errors"]:
        print("ERROR   %s: %s" % (e["where"], e["text"]))
    for w in v["warnings"]:
        print("warning %s: %s" % (w["where"], w["text"]))
    return 0 if v["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
