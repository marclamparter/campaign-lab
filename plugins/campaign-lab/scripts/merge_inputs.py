#!/usr/bin/env python3
"""Merge wave-1 research rows into companies/<company>/inputs.md (run by the /campaign-lab coordinator).

    python3 scripts/merge_inputs.py runs/<date>-<company>-<name> [--company <slug>] [--date YYYY-MM-DD] [--dry-run]

The company comes from --company, else <run>/state.json -> company, else (runs written before company
folders) the old `brand/<company>-brand.md` path in 05-brand.json -> data.brand_file. If the step files
name a company (`company` in their JSON) it must match. companies/_template/ is never merged into.

- Section 6 (existing offers) from <run>/05-brand.json -> data.offers (brand auditor).
- Section 7 (typical cost per MQL) from <run>/04-market.json -> data.cost_per_mql (market researcher).

Rules:
- Only sections 6 and 7, the change log and the "Last updated" line are touched. Sections 1-5 never.
- A table row containing the word "confirmed" is never changed. Agent text can't create one:
  "confirmed" in agent data is written as "unconfirmed".
- Section 6: same link (or same offer name if no link) -> row updated; new -> appended. If the brand
  audit is `complete`, unconfirmed offers it no longer lists are marked `not found <date>`.
- Section 7: same channel + region + source -> row updated; new -> appended; older rows stay.
- A missing or `blocked` JSON file skips its section and says so.
- Running it twice on the same run changes nothing the second time.

Prints a JSON summary on stdout. Exit 0 on success, 2 on a usage or file error.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402
ROOT = paths.project()
COMPANIES = os.path.join(ROOT, "companies")
SLUG = re.compile(r"^[a-z0-9][a-z0-9-]*$")
LEGACY_BRAND = re.compile(r"^brand/([a-z0-9][a-z0-9-]*)-brand\.md$")
CONFIRMED = re.compile(r"(?<!not )\bconfirmed\b", re.IGNORECASE)
URL = re.compile(r"https?://[^\s|)\]]+")
CELL_SPLIT = re.compile(r"(?<!\\)\|")
SYMBOL = {"EUR": "€", "USD": "$", "GBP": "£"}


def fail(msg):
    print(f"merge_inputs: {msg}", file=sys.stderr)
    sys.exit(2)


# ---------- table helpers ----------

def section_bounds(lines, prefix):
    """(start, end) line indexes of the section whose heading starts with `prefix`."""
    start = next((i for i, l in enumerate(lines) if l.startswith(prefix)), None)
    if start is None:
        fail(f"section '{prefix}' not found in the inputs file")
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return start, end


def table_rows(lines, start, end):
    """Indexes of the header line and the data rows of the first table in a section."""
    idx = [i for i in range(start, end) if lines[i].startswith("|")]
    if len(idx) < 2:
        fail(f"no table in section at line {start + 1}")
    first = idx[0]
    block = []
    for i in range(first, end):  # contiguous table only
        if not lines[i].startswith("|"):
            break
        block.append(i)
    return block[0], block[2:]


def cells(line):
    parts = CELL_SPLIT.split(line.strip())
    return [p.strip() for p in parts[1:-1]]


def clean(value, from_agent=True):
    text = "" if value is None else str(value)
    text = " ".join(text.split()).replace("|", "\\|")
    if from_agent:
        text = CONFIRMED.sub("unconfirmed", text)
    return text


def row(values):
    return "| " + " | ".join(values) + " |"


def norm_url(text):
    m = URL.search(text or "")
    u = (m.group(0) if m else (text or "")).strip().lower().rstrip("/")
    u = re.sub(r"^https?://", "", u)
    return re.sub(r"^www\.", "", u)


def num(x):
    if x is None:
        return "?"
    x = float(x)
    return f"{x:,.0f}" if x == int(x) or x >= 100 else f"{x:,.2f}"


def money(rng, currency):
    lo, hi = (rng or {}).get("low"), (rng or {}).get("high")
    if lo is None and hi is None:
        return "MISSING"
    sym = SYMBOL.get((currency or "").upper())
    body = f"{num(lo)}–{num(hi)}"
    return f"{sym}{body}" if sym else f"{body} {clean(currency) or '?'}"


def rate(rng):
    lo, hi = (rng or {}).get("low"), (rng or {}).get("high")
    if lo is None and hi is None:
        return "MISSING"
    pct = lambda v: "?" if v is None else f"{float(v) * 100 if float(v) <= 1 else float(v):g}%"
    return f"{pct(lo)}–{pct(hi)}"


def source_cell(item, sources, run_rel, file_name):
    sid = (item.get("sources") or [None])[0]
    url = sources.get(sid, {}).get("url") if sid else None
    ref = f"{run_rel}/{file_name}" + (f" {sid}" if sid else "")
    return clean(f"{url} ({ref})" if url else ref)


# ---------- loading ----------

def load(run_dir, name):
    path = os.path.join(run_dir, name)
    if not os.path.exists(path):
        return None, f"{name} missing: section skipped"
    try:
        with open(path, encoding="utf-8") as fh:
            doc = json.load(fh)
    except (OSError, json.JSONDecodeError) as e:
        return None, f"{name} unreadable ({e}): section skipped"
    if doc.get("status") == "blocked":
        return None, f"{name} is blocked: section skipped"
    return doc, None


# ---------- merges ----------

def merge_offers(lines, doc, run_rel, today):
    stats = {"added": 0, "updated": 0, "not_found": 0, "kept_confirmed": 0, "skipped": 0}
    start, end = section_bounds(lines, "## 6.")
    _, row_idx = table_rows(lines, start, end)
    sources = {s.get("id"): s for s in doc.get("sources", [])}
    complete = doc.get("status") == "complete"

    def key_of(link, offer):  # RV2: link and offer name together, never the link alone (offers can share a pricing page)
        name = re.sub(r"\s+", " ", (offer or "").replace("\\|", "|")).strip().lower()
        return (norm_url(link), name)

    existing = {}
    for i in row_idx:
        c = cells(lines[i])
        if len(c) >= 4:
            existing[key_of(c[3], c[0])] = i

    seen, new_rows = set(), []
    for item in (doc.get("data") or {}).get("offers") or []:
        if not (item.get("link") or item.get("offer")):
            stats["skipped"] += 1
            continue
        k = key_of(item.get("link"), item.get("offer"))
        if k in seen:
            stats["skipped"] += 1
            continue
        seen.add(k)
        gated = {True: "yes", False: "no"}.get(item.get("gated"), "unknown")
        text = row([clean(item.get("offer")), clean(item.get("type")), clean(item.get("product")),
                    clean(item.get("link")), gated, clean(item.get("last_seen") or today),
                    clean(item.get("status") or "current"),
                    source_cell(item, sources, run_rel, "05-brand.json")])
        if k in existing:
            i = existing[k]
            if CONFIRMED.search(lines[i]):
                stats["kept_confirmed"] += 1
            elif lines[i] != text:
                lines[i] = text
                stats["updated"] += 1
        else:
            new_rows.append(text)
            stats["added"] += 1

    if complete:
        for k, i in existing.items():
            if k in seen or CONFIRMED.search(lines[i]):
                continue
            c = cells(lines[i])
            if len(c) >= 7 and not c[6].lower().startswith("not found"):
                c[6] = f"not found {today}"
                lines[i] = row(c)
                stats["not_found"] += 1

    insert_rows(lines, start, end, new_rows)
    return stats


def merge_costs(lines, doc, run_rel, today):
    stats = {"added": 0, "updated": 0, "kept_confirmed": 0, "skipped": 0}
    start, end = section_bounds(lines, "## 7.")
    _, row_idx = table_rows(lines, start, end)
    sources = {s.get("id"): s for s in doc.get("sources", [])}

    def key_of(channel, region, source):
        return ((channel or "").strip().lower(), (region or "").strip().lower(), norm_url(source))

    existing = {}
    for i in row_idx:
        c = cells(lines[i])
        if len(c) >= 7:
            existing[key_of(c[0], c[4], c[6])] = i

    seen, new_rows = set(), []
    for item in (doc.get("data") or {}).get("cost_per_mql") or []:
        if not item.get("channel"):
            stats["skipped"] += 1
            continue
        src = source_cell(item, sources, run_rel, "04-market.json")
        k = key_of(clean(item.get("channel")), clean(item.get("region")), src)
        if k in seen:
            stats["skipped"] += 1
            continue
        seen.add(k)
        cur = item.get("currency")
        text = row([clean(item.get("channel")), money(item, cur), money(item.get("cpl"), cur),
                    rate(item.get("lead_to_mql")), clean(item.get("region")) or "?",
                    clean(item.get("basis")) or "?", src, clean(item.get("date") or "undated")])
        if k in existing:
            i = existing[k]
            if CONFIRMED.search(lines[i]):
                stats["kept_confirmed"] += 1
            elif lines[i] != text:
                lines[i] = text
                stats["updated"] += 1
        else:
            new_rows.append(text)
            stats["added"] += 1

    insert_rows(lines, start, end, new_rows)
    return stats


def insert_rows(lines, start, end, new_rows):
    if not new_rows:
        return
    header, row_idx = table_rows(lines, start, end)
    at = (row_idx[-1] if row_idx else header + 1) + 1
    lines[at:at] = new_rows


def log_change(lines, today, section, what):
    start, end = section_bounds(lines, "## Change log")
    insert_rows(lines, start, end, [row([today, section, clean(what, False), "coordinator (merge_inputs.py)"])])


def changed(stats):
    return any(stats.get(k) for k in ("added", "updated", "not_found"))


def summary_text(stats, name):
    parts = [f"{stats[k]} {k.replace('_', ' ')}" for k in ("added", "updated", "not_found", "kept_confirmed")
             if stats.get(k)]
    return f"Merged {name}: " + ", ".join(parts)


def read_json(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, json.JSONDecodeError):
        return None


def company_of(run_dir, given):
    """(company, how) for a run: --company, state.json, or the legacy brand path."""
    if given:
        return given, "--company"
    st = read_json(os.path.join(run_dir, "state.json")) or {}
    if st.get("company"):
        return st["company"], "state.json"
    brand = read_json(os.path.join(run_dir, "05-brand.json")) or {}
    m = LEGACY_BRAND.match(str((brand.get("data") or {}).get("brand_file") or ""))
    if m:
        return m.group(1), "legacy brand path in 05-brand.json"
    fail("no company: give --company, or set company in the run's state.json")


def check_company(run_dir, company):
    for name in ("04-market.json", "05-brand.json"):
        doc = read_json(os.path.join(run_dir, name)) or {}
        named = doc.get("company")
        if named and named != company:
            fail(f"{name} is for company '{named}', not '{company}'")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("run_dir")
    ap.add_argument("--date", default=dt.date.today().isoformat())
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--company", help="company slug (default: from the run's state.json)")
    ap.add_argument("--inputs", help="inputs file (tests only; default companies/<company>/inputs.md)")
    a = ap.parse_args()

    run_dir = os.path.realpath(os.path.join(ROOT, a.run_dir))
    runs = os.path.join(ROOT, "runs") + os.sep
    if not run_dir.startswith(runs) or not os.path.isdir(run_dir):
        fail(f"run folder must be an existing folder under runs/: '{a.run_dir}'")
    run_rel = os.path.relpath(run_dir, ROOT)

    company, company_how = company_of(run_dir, a.company)
    if not SLUG.match(company or ""):
        fail(f"company must be a lowercase slug (letters, digits, hyphens), not a template: '{company}'")
    check_company(run_dir, company)
    if a.inputs:
        inputs = os.path.realpath(os.path.join(ROOT, a.inputs))
        if not inputs.startswith(ROOT + os.sep):
            fail("--inputs must be inside the project")
    else:
        inputs = os.path.join(COMPANIES, company, "inputs.md")
        if not os.path.exists(inputs):
            fail(f"no inputs file for company '{company}': create companies/{company}/ from companies/_template/")

    with open(inputs, encoding="utf-8") as fh:
        original = fh.read()
    lines = original.split("\n")
    result = {"run": run_rel, "company": company, "company_from": company_how,
              "inputs": os.path.relpath(inputs, ROOT), "date": a.date, "dry_run": a.dry_run, "notes": []}

    brand, note = load(run_dir, "05-brand.json")
    if note:
        result["notes"].append(note)
    else:
        result["section_6"] = merge_offers(lines, brand, run_rel, a.date)
        if brand.get("status") != "complete":
            result["notes"].append("05-brand.json not complete: no offers marked 'not found'")

    market, note = load(run_dir, "04-market.json")
    goal = ((read_json(os.path.join(run_dir, "state.json")) or {}).get("setup") or {}).get("goal")
    if note:
        result["notes"].append(note)
    elif goal == "awareness":  # fix B8: an awareness run brings no cost-per-MQL rows into the inputs file
        result["notes"].append("awareness run: section 7 (cost per MQL by channel) left alone")
    else:
        result["section_7"] = merge_costs(lines, market, run_rel, a.date)

    for sec, name, file_name in (("section_6", "6", "05-brand.json"), ("section_7", "7", "04-market.json")):
        if sec in result and changed(result[sec]):
            log_change(lines, a.date, name, summary_text(result[sec], f"{run_rel}/{file_name}"))

    text = "\n".join(lines)
    if text != original:
        text = re.sub(r"(?m)^Last updated: .*$", f"Last updated: {a.date} (merge from {run_rel})", text, count=1)
    result["changed"] = text != original
    if result["changed"] and not a.dry_run:
        tmp = inputs + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            fh.write(text)
        os.replace(tmp, inputs)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
