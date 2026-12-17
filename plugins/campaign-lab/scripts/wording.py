"""Gap wording (rules.md, W1), shared by the dashboard builder and the step-file check (plain code, standard library only).

A gap about a source that is not connected reads "From public <data> data. Connect <tool> for more depth.":
never "unread", "not measured" or "missing". A real failure (a 403, a timeout, a blocked page) is left as written,
which says what failed. The sources and their public stand-ins come from reference/data-sources.md.
"""
import re

PREFIX = re.compile(r"^\s*(MISSING:\s*|\[NEED:[^\]]*?:\s*|Not measured:\s*)", re.I)
# A real failure: say so plainly, as the step wrote it.
FAILURE = re.compile(r"\b40\d\b|\b429\b|\b5\d\d\b|time-?out|block|refus|error|fail|returned|not ready|paywall|"
                     r"redirect|could not|couldn't|cannot|js shell|client-side render|not re-read|not readable", re.I)
OLD_WORDS = re.compile(r"\b(unread|not measured|missing)\b", re.I)


def parse(text):
    """Rows of data-sources.md: [{gap, re, tool, public}] (public None for "—")."""
    rows = []
    for line in text.splitlines():
        if not line.startswith("|") or set(line.replace("|", "").strip()) <= {"-", " ", ":"}:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 5 or cells[0].lower() == "gap":
            continue
        words = [w.strip() for w in cells[1].split(";") if w.strip()]
        if not words:
            continue
        tool = re.sub(r"\s*\(.*?\)", "", cells[2].split(";")[0]).strip()
        rows.append({"gap": cells[0], "tool": tool, "public": None if cells[4] in ("—", "-", "") else cells[4],
                     "re": re.compile("|".join(r"\b" + re.escape(w) for w in words), re.I)})
    return rows


def phrase(line, rows):
    """The line as the page shows it: the connect wording for a source that is not connected, else unchanged."""
    if not isinstance(line, str) or FAILURE.search(line):
        return line
    if not (PREFIX.match(line) or OLD_WORDS.search(line)):
        return line
    row = next((r for r in rows if r["public"] and r["re"].search(line)), None)
    if not row:
        return line
    return row["public"] if row["public"].startswith("Connect") else "From public %s data. Connect %s for more depth." % (row["public"], row["tool"])


CLAUSE = re.compile(r"(\s*\|\s*|;\s+)")  # table cells and clauses
SENTENCE = re.compile(r"((?<=[.!?])\s+)")
GAP_LINE = re.compile(r"^(\s*(?:[-*]\s+|\d+\.\s+)?)((?:MISSING:|\[NEED:).*)$")
INLINE_OLD = re.compile(r"\s*\b(?:were |was |are |is |stays |remains? )?(?:not measured|unread)\b", re.I)
INLINE_MISSING = re.compile(r"\s*\b(?:were |was |are |is |stays |remains? )?missing\b(?!:)", re.I)


def gap(text, rows):
    """A whole gap line (MISSING: / [NEED: / Not measured:) as the page says it (W2: the word MISSING never shows)."""
    w = phrase(text, rows)
    if w != text and not FAILURE.search(text):
        return w
    body = re.sub(r"\s*\b(?:were |was |are |is )?(?:not measured|unread)\b", "", PREFIX.sub("", text), flags=re.I).strip()
    return ("Could not be read: " if FAILURE.search(text) else "Not found: ") + body


def clause(c, rows, failed=False):
    """One clause or table cell, worded by the W1 rule; failed: its table row names a failure in another cell."""
    if not re.search(r"\b(unread|not measured|missing)\b", c, re.I):
        return c
    old_c = c
    m = re.match(r"(\s*)((?:MISSING:|\[NEED:).*)$", c, re.S)
    if m:
        return m.group(1) + gap(m.group(2), rows)
    deal = next((r["public"] for r in rows if r["public"] and r["public"].startswith("Connect") and r["re"].search(c)), None)
    if deal and "MISSING" in c:  # no public stand-in: say what to connect
        return re.sub(r"\s*\b(?:stays |is |are |remains? )?MISSING\b", ": " + deal[0].lower() + deal[1:-1], c, count=1).replace("MISSING", "not found")
    if failed or FAILURE.search(c):  # a real failure, said plainly
        c = re.sub(r"\b(?:were |was |are |is )?MISSING\b", "could not be read", c)
        c = re.sub(r"\b(?:were |was |are |is )?(?:not measured|unread)\b", "could not be read", c, flags=re.I)
        return re.sub(r"^(\W*)could", r"\1Could", c) if re.match(r"\W*Not measured", old_c) else c
    if c.strip().lower() in ("not measured", "unread"):
        return c.replace(c.strip(), "public data only")
    if c.strip() == "MISSING":
        return c.replace("MISSING", "not found")
    def sub(m):  # "X not measured" -> "X: public data only"; at the clause start or after a label: no extra colon
        before = c[:m.start()].rstrip()
        if not before or before[-1] == "(" or (before[-1] == "*" and not before.rstrip("*").endswith(":")):
            return "public data only"  # clause start, "(" or an opening "**"
        return " public data only" if before[-1] in ":,*" else ": public data only"
    c = INLINE_OLD.sub(sub, c)
    if any(r["public"] and not r["public"].startswith("Connect") and r["re"].search(c) for r in rows):  # a public stand-in exists
        c = INLINE_MISSING.sub(sub, c)
    c = re.sub(r"\bMISSING\b", "not found", c)  # W2: never the word MISSING
    c = re.sub(r"^(\W*)Missing\s+(?=[a-z])", r"\1No ", c)  # W2: "Missing prices or audience data: ..." -> "No prices ..."
    return c


def reword(text, rows):
    """A whole text (a Markdown report, a JSON string value) worded by the W1 rule, line by line, clause by clause.
    Running it twice changes nothing more (tests/test_v1_fixes.py checks every shipped file is already worded)."""
    out = []
    for line in text.split("\n"):
        m = GAP_LINE.match(line)
        if m and "|" not in m.group(2):
            out.append(m.group(1) + gap(m.group(2), rows))
            continue
        if line.lstrip().startswith("|"):  # a table row: the failure reason may sit in another cell
            parts = [line]
        else:  # prose: a failure named anywhere in the sentence covers its clauses
            parts = SENTENCE.split(line)
        done = []
        for k, sent in enumerate(parts):
            if k % 2:
                done.append(sent)
                continue
            failed = bool(FAILURE.search(sent))
            new = "".join(p if i % 2 else clause(p, rows, failed) for i, p in enumerate(CLAUSE.split(sent)))
            if new != sent and len(parts) > 1 and k:  # a sentence that now starts with a lower-case phrase
                new = re.sub(r"^(\s*)(not found|public data only|could not be read)", lambda m: m.group(1) + m.group(2)[0].upper() + m.group(2)[1:], new)
            done.append(new)
        out.append("".join(done))
    return "\n".join(out)


def is_file_view(x):
    """V65: an agent's or skill's file as the Architecture previews it: shown exactly as written, never reworded."""
    return isinstance(x, dict) and "github" in x and "body" in x


def without_file_views(x):
    """A data value with its file previews left out: the text the page writes itself (W1, W2)."""
    if isinstance(x, dict):
        return {k: without_file_views(v) for k, v in x.items() if not is_file_view(v)}
    if isinstance(x, list):
        return [without_file_views(v) for v in x if not is_file_view(v)]
    return x


def reword_file(path, rows):
    """The file's text worded by W1: a Markdown or text file line by line, a JSON file string value by string value
    (edited in place, so its layout stays as it is). Returns the new text; the caller decides whether to write it."""
    import json
    raw = open(path, encoding="utf-8").read()
    if not path.endswith(".json"):
        return reword(raw, rows)
    new, seen = raw, set()

    def walk(x):
        if is_file_view(x):
            return
        if isinstance(x, dict):
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
        elif isinstance(x, str) and x not in seen:
            seen.add(x)
            w = reword(x, rows)
            if w != x:
                nonlocal new
                for enc in (json.dumps(x, ensure_ascii=False), json.dumps(x)):
                    if enc in new:
                        new = new.replace(enc, json.dumps(w, ensure_ascii=False))
                        break
    walk(json.loads(raw))
    json.loads(new)  # still valid JSON
    return new


# V31: checkpoint text (what the coordinator shows and saves at a checkpoint) never says MISSING, "couldn't be read",
# "unreadable" or the internal goal label "growth": the campaign type's name and the connect wording instead.
CHECKPOINT_BAD = re.compile(r"\bMISSING\b|could(?:n['\u2019]t| not) be read|\bunread(?:able)?\b|\bgrowth\b", re.I)
NOT_READ = re.compile(r"\s*\b(?:is |are |was |were )?(?:unread(?:able)?|could(?:n['\u2019]t| not) be read)\b", re.I)


def checkpoint_line(line, rows, type_label):
    """A checkpoint summary line as it may be shown: worded by W1/W2, a gap that is not a failure code said as
    public data, and the goal label as the campaign type's name (Lead gen), never "growth"."""
    line = reword(line, rows)
    line = NOT_READ.sub(lambda m: ": public data only" if not line[:m.start()].rstrip().endswith((":", "(")) else " public data only", line)
    line = re.sub(r"\b(goal:?\s+)growth\b", lambda m: m.group(1) + type_label, line, flags=re.I)
    return re.sub(r"\bgrowth\b", type_label.lower(), line, flags=re.I)


def is_machine(path):
    """V42: a machine file (what a script reads or writes: simulator inputs and outputs, day-by-day play-outs,
    connections, merge records) is never reworded. In a run these are the files in raw/ other than a step's round
    archive (raw/07-copy-r0.md …), which people read."""
    import os
    parts = path.replace(os.sep, "/").split("/")
    return "raw" in parts[:-1] and not re.match(r"^\d\d[a-z]?-[a-z]+-r\d+\.", parts[-1])


def load_rows(plugin):
    import os
    return parse(open(os.path.join(plugin, "reference", "data-sources.md"), encoding="utf-8").read())


if __name__ == "__main__" and len(__import__("sys").argv) > 1:  # python3 wording.py <file>...: reword the files in place
    import os
    import sys
    ROWS = load_rows(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    changed = 0
    for f in sys.argv[1:]:
        if is_machine(f):  # V42: only text people read
            continue
        new = reword_file(f, ROWS)
        if new != open(f, encoding="utf-8").read():
            open(f, "w", encoding="utf-8").write(new)
            changed += 1
    print("%d of %d files reworded" % (changed, len(sys.argv) - 1))
elif __name__ == "__main__":  # self-check
    T = """| Gap | Matches | Would close it | Status | Public data |
|---|---|---|---|---|
| Search | search volume; keyword | Google Ads Keyword Planner API; Semrush | not connected | Google search |
| Deals | deal value | HubSpot API (deals) | not connected | Connect HubSpot for your deal values. |"""
    R = parse(T)
    assert phrase("MISSING: keyword search volumes (04-F4)", R) == \
        "From public Google search data. Connect Google Ads Keyword Planner API for more depth."
    assert phrase("MISSING: keyword volumes; the tool page returned 404", R).startswith("MISSING")  # a failure stays
    assert phrase("MISSING: deal value and gross margin", R) == "Connect HubSpot for your deal values."
    assert phrase("Reach 12,000", R) == "Reach 12,000"
    assert reword("| term | de | not measured | autocomplete |", R) == "| term | de | public data only | autocomplete |"
    assert reword("Keyword volumes are MISSING; titles fine.", R) == "Keyword volumes: public data only; titles fine."
    assert reword("Deal value MISSING.", R) == "Deal value: connect HubSpot for your deal values."
    assert reword("Reddit not measured (blocked).", R) == "Reddit could not be read (blocked)."
    assert reword("| Reddit | not measured | blocked for agents |", R) == "| Reddit | could not be read | blocked for agents |"
    assert reword("limited by search volume (MISSING), not rivals", R) == "limited by search volume (public data only), not rivals"
    assert reword("- **Shared:** not measured", R) == "- **Shared:** public data only"
    assert reword("Keyword demand: **MISSING** for all", R) == "Keyword demand: **public data only** for all"
    assert reword("channels it could not reach are not measured", R) == "channels it could not reach could not be read"
    assert reword("- MISSING: Reddit not measured (blocked for agents).", R) == "- Could not be read: Reddit (blocked for agents)."
    assert reword("- MISSING: US advertising law (inputs §5)", R) == "- Not found: US advertising law (inputs §5)"
    assert reword("MISSING", R) == "not found"
    assert reword("Hover a line. MISSING where the run lacks it.", R) == "Hover a line. Not found where the run lacks it."
    assert reword("Owned is fine; not measured.", R) == "Owned is fine; public data only."
    assert reword("Newsroom returns 403; not measured.", R) == "Newsroom returns 403; could not be read."
    assert reword("- Not measured: X, Reddit (blocked).", R) == "- Could not be read: X, Reddit (blocked)."
    assert reword("Keyword volumes (placeholders, MISSING in research)", R) == "Keyword volumes (placeholders, public data only in research)"
    assert reword("- MISSING: keyword search volumes", R) == "- From public Google search data. Connect Google Ads Keyword Planner API for more depth."
    assert checkpoint_line("Only You.com runs ads; LinkedIn ad data unreadable", R, "Lead gen") == "Only You.com runs ads; LinkedIn ad data: public data only"
    assert checkpoint_line("Goal growth; audience US developers", R, "Lead gen") == "Goal Lead gen; audience US developers"
    assert not CHECKPOINT_BAD.search(checkpoint_line("Reddit couldn't be read, MISSING volumes, growth run", R, "Lead gen"))
    for t in ("Keyword volumes are MISSING; titles fine.", "| a | not measured |", "Reddit not measured (blocked)."):
        assert reword(reword(t, R), R) == reword(t, R)
    assert is_machine("runs/r/raw/08-sim-input.json") and is_machine("runs/r/raw/09-daily-A.json")
    assert not is_machine("runs/r/raw/07-copy-r0.md") and not is_machine("runs/r/08-simulation.json")
    print("ok")
