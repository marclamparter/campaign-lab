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
    return "From public %s data. Connect %s for more depth." % (row["public"], row["tool"]) if row else line


if __name__ == "__main__":  # self-check
    T = """| Gap | Matches | Would close it | Status | Public data |
|---|---|---|---|---|
| Search | search volume; keyword | Google Ads Keyword Planner API; Semrush | not connected | Google search |
| Deals | deal value | HubSpot API (deals) | not connected | — |"""
    R = parse(T)
    assert phrase("MISSING: keyword search volumes (04-F4)", R) == \
        "From public Google search data. Connect Google Ads Keyword Planner API for more depth."
    assert phrase("MISSING: keyword volumes; the tool page returned 404", R).startswith("MISSING")  # a failure stays
    assert phrase("MISSING: deal value and gross margin", R) == "MISSING: deal value and gross margin"  # no public stand-in
    assert phrase("Reach 12,000", R) == "Reach 12,000"
    print("ok")
