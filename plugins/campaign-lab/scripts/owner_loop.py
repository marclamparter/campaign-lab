"""V192: the owner learning loop. Each of the owner's runs proposes new sourced figures and lessons; nothing changes
until the owner approves them into the next release.

Off by default. On only when the project holds `.claude/campaign-lab-owner.json` with {"learning_loop": true}; a public
user's project has no such file and sees nothing. When on, cl-dashboard --open (the wrap-up's last step, after the
dashboard opens) appends the newest run's sourced figures and lessons to `candidates/figures.md` and
`candidates/lessons.md` in the project, each line once, and prints one line. It never edits the defaults, the rules or
the run, never asks anything and never fails the wrap-up. Standard library only.
"""
import json
import os
import re

SETTING = os.path.join(".claude", "campaign-lab-owner.json")
URL = re.compile(r"https?://[^\s\"')\]]+")


def enabled(project):
    try:
        return bool(json.load(open(os.path.join(project, SETTING), encoding="utf-8")).get("learning_loop"))
    except (OSError, ValueError, AttributeError):
        return False


def _load(*p):
    try:
        return json.load(open(os.path.join(*p), encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def figures(run, name):
    """Sourced cost and rate figures the run found: market channel rows and passed or re-sourced input checks with a
    URL. Each a plain line: metric, value, where, source, date, run."""
    out = []
    m = (_load(run, "04-market.json").get("data") or {})
    for c in m.get("channels") or []:
        if not isinstance(c, dict):
            continue
        cpr = c.get("cost_per_result") if isinstance(c.get("cost_per_result"), dict) else {}
        src = json.dumps(cpr.get("source") or c.get("source") or "")
        url = URL.search(src)
        if url and (cpr.get("low") is not None or cpr.get("value") is not None):
            val = cpr.get("value") if cpr.get("value") is not None else "%s-%s" % (cpr.get("low"), cpr.get("high"))
            out.append("%s, cost per result %s %s (%s) | %s | %s" % (c.get("name") or c.get("channel"), val,
                       cpr.get("currency") or "", cpr.get("label") or "", url.group(0), name))
    mp = (_load(run, "08-media-plan.json").get("data") or {})
    for x in mp.get("input_checks") or []:
        if isinstance(x, dict) and x.get("url") and str(x.get("result")).lower() in ("pass", "passed", "resourced") \
                or (isinstance(x, dict) and x.get("url") and x.get("resourced")):
            out.append("%s: %s | %s | accessed %s | %s" % (x.get("assumption"), str(x.get("quote") or "")[:120],
                       x.get("url"), x.get("accessed") or "?", name))
    return out


def lessons(project, name):
    """The lessons and proposed rule changes learnings.md holds for this run."""
    try:
        text = open(os.path.join(project, "learnings.md"), encoding="utf-8").read()
    except OSError:
        return []
    out, cur = [], None
    for line in text.splitlines():
        if line.startswith("## "):
            cur = line if name in line else None
            continue
        if cur and (re.match(r"- (General rule|Proposed rule changes)", line) or "Lesson:" in cur and line.startswith("- What should")):
            out.append("%s | %s" % (cur[3:].strip(), line[2:].strip()))
    return out


def append(path, lines, head):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    have = open(path, encoding="utf-8").read() if os.path.exists(path) else head
    new = [l for l in lines if l not in have]
    if new:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(have.rstrip("\n") + "\n" + "".join("- %s\n" % l for l in new))
    return len(new)


def run(project, run_dir):
    """One line for the chat, or None when the loop is off. Never raises."""
    if not enabled(project):
        return None
    try:
        name = os.path.basename(os.path.normpath(run_dir))
        cand = os.path.join(project, "candidates")
        nf = append(os.path.join(cand, "figures.md"), figures(run_dir, name),
                    "# Figure candidates\n\nNew sourced figures from the owner's runs, for the owner to approve into the "
                    "planning defaults in a release. Nothing here is used by a run.\n")
        nl = append(os.path.join(cand, "lessons.md"), lessons(project, name),
                    "# Lesson candidates\n\nLessons and proposed rule changes from the owner's runs, for the owner to "
                    "approve into a release. Nothing here changes a rule.\n")
        return "Owner learning loop: %d figure%s and %d lesson%s saved as candidates in candidates/ (nothing else changed)." % (
            nf, "" if nf == 1 else "s", nl, "" if nl == 1 else "s")
    except Exception as e:  # never fails the wrap-up
        return "Owner learning loop: nothing saved (%s)." % str(e)[:80]
