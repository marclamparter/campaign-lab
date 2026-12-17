#!/usr/bin/env python3
"""The coordinator's state writes, done by code (S6, E4; rules.md V93): no typed times, no typed versions.

Usage:  cl-state <run> setup
        cl-state <run> step <step> [--status done|blocked|failed|skipped] [--note "..."]
        cl-state <run> checkpoint <n> shown [--json '{"summary": [...], "files": [...], "proposed": [...]}']
        cl-state <run> checkpoint <n> answered [--json '{"option": ..., "decision": ..., "notes": ...}'] [--budget <option id>]

setup       writes the Setup answers (state.setup, setup_answers) into companies/<company>/inputs.md: §1 lead and MQL,
            §2 or §2b max cost, §3 budget, §4 product, §5 markets, with status `given by the user at Setup, <date>` and
            a change-log row keeping the old value; a confirmed row is never changed; a second run changes nothing.
step        writes state.steps.<step>: status, attempts (its passes in timing.json), finished, output (the step
            file's own status), verdict (07-verify), note; and plugin_version from the plugin's plugin.json.
checkpoint  stamps a showing: `shown` appends it, `answered` records the answer. Times come from timing.json (the
            k-th question wait after Setup is the k-th showing) or the clock, never from the caller; --budget writes
            budget_choice from 08-media-plan.json with the same time.
"""
import argparse
import datetime
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import merge_inputs as mi  # noqa: E402
import paths  # noqa: E402
import timing  # noqa: E402


def load(*p):
    with open(os.path.join(*p), encoding="utf-8") as fh:
        return json.load(fh)


def save_state(run, st):
    st["updated"] = datetime.date.today().isoformat()
    tmp = os.path.join(run, "state.json.tmp")
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(st, fh, indent=1, ensure_ascii=False)
    os.replace(tmp, os.path.join(run, "state.json"))


def plugin_version():
    root = os.environ.get("CLAUDE_PLUGIN_ROOT") or paths.PLUGIN
    return load(root, ".claude-plugin", "plugin.json")["version"]


# ---------- setup -> inputs.md ----------

def answer(st, topic, contains=""):
    return next((a.get("answer") for a in st.get("setup_answers") or []
                 if a.get("topic") == topic and contains.lower() in str(a.get("question", "")).lower()), None)


def symbol(st):
    cur = str((st.get("setup") or {}).get("budget", {}).get("currency") or answer(st, "currency") or answer(st, "budget", "currency") or "")
    return next((s for s in ("$", "€", "£") if s in cur), {"USD": "$", "GBP": "£"}.get(cur.upper()[:3], "€"))


def research(v):
    return v is None or "research" in str(v).lower()


def setup_rows(st, day):
    """(section heading, row starts with, value, label) for every Setup answer the inputs file holds."""
    s, sym = st.get("setup") or {}, symbol(st)
    decides = "research decides (Setup, %s)" % day
    num = lambda v: "%s%s" % (sym, "{:,}".format(int(float(v)))) if re.fullmatch(r"[\d.]+", str(v)) else str(v)
    rows = []
    b = s.get("budget") or {}
    mc = b.get("max_cost") or {}
    if s.get("goal") == "growth":
        lead = answer(st, "lead")
        if lead:
            rows.append(("## 1.", None, decides if research(lead) else lead, "§1 MQL definition"))
        if mc:
            rows.append(("## 2.", None, decides if research(mc.get("value")) else "%s per %s (the most we pay)" % (
                num(mc["value"]), "MQL" if mc.get("per") == "mql" else mc.get("per")), "§2 Target cost per MQL"))
    elif mc:
        rows.append(("## 2b.", "Max cost per", decides if research(mc.get("value")) else "%s per %s" % (
            num(mc["value"]), str(mc.get("per")).replace("_", " ")), "§2b Max cost"))
    if b:
        rows.append(("## 3.", None, decides if research(b.get("total")) else "%s per test campaign" % num(b["total"]),
                     "§3 Test budget range"))
    prod = st.get("product")
    if prod:
        name = answer(st, "product") or prod
        rows.append(("## 4.", None, {"all": "all product lines", "main": "main product(s), found by research"}.get(prod, name),
                     "§4 Product focus"))
    reg = s.get("region") or {}
    if reg:
        where = decides if reg.get("choice") == "research" else "International" if reg.get("choice") == "international" \
            else reg.get("value")
        if where:
            rows.append(("## 5.", "Markets:", "Markets: " + where, "§5 Markets"))
    return rows


def write_setup(run, st):
    project = os.path.dirname(os.path.dirname(os.path.abspath(run)))
    path = os.path.join(project, "companies", st.get("company") or "", "inputs.md")
    if not st.get("company") or not os.path.exists(path):
        raise SystemExit("cl-state: no inputs file for company %r (%s)" % (st.get("company"), path))
    day = str((st.get("setup") or {}).get("at") or datetime.date.today().isoformat())[:10]
    status = "given by the user at Setup, %s" % day
    with open(path, encoding="utf-8") as fh:
        original = fh.read()
    lines, done = original.split("\n"), []
    for head, starts, value, label in setup_rows(st, day):
        start, end = mi.section_bounds(lines, head)
        _, idx = mi.table_rows(lines, start, end)
        i = next((i for i in idx if not starts or mi.cells(lines[i])[0].startswith(starts)), None)
        if i is None:
            continue
        c = mi.cells(lines[i])
        vcol = 1 if head == "## 2b." else 0
        if mi.CONFIRMED.search(lines[i]) or c[vcol] == mi.clean(value, False) or not (
                c[vcol + 1].startswith(("assumption", "given by the user at Setup")) or "MISSING" in c[vcol]):
            continue  # a value set later (checkpoint 1) or confirmed is never taken back
        old = c[vcol]
        c[vcol], c[vcol + 1], c[-1] = mi.clean(value, False), status, "Setup, %s" % day
        lines[i] = mi.row(c)
        cs, ce = mi.section_bounds(lines, "## Change log")
        mi.insert_rows(lines, cs, ce, [mi.row([day, label, mi.clean('Old value: "%s" → %s' % (old[:120], value), False),
                                               "coordinator (cl-state setup)"])])
        done.append(label)
    prod = st.get("product")
    if prod and prod not in ("all", "main"):  # a product not in the Products table is added as an assumption
        hi = next((i for i, l in enumerate(lines) if l.startswith("| Slug |")), None)
        if hi is not None:
            j = hi + 2
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            if not any(mi.cells(lines[k])[0] == prod for k in range(hi + 2, j)):
                rows = [mi.row([prod, mi.clean(answer(st, "product") or prod, False), "MISSING", "MISSING", "MISSING",
                                "assumption — confirm with the company", "Setup, %s" % day])]
                if hi + 2 < j and mi.cells(lines[hi + 2])[0] == "MISSING":
                    lines[hi + 2:hi + 3] = rows
                else:
                    lines[j:j] = rows
                done.append("Products table: %s" % prod)
    text = "\n".join(lines)
    if text != original:
        text = re.sub(r"(?m)^Last updated: .*$", "Last updated: %s (Setup, %s)" % (day, st.get("run")), text, count=1)
        tmp = path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            fh.write(text)
        os.replace(tmp, path)
    return done


# ---------- step ----------

def write_step(run, st, step, status, note):
    t = timing.load(run) or {}
    tries = sum(1 for p in t.get("passes") or [] if p.get("step") == step)
    old = (st.setdefault("steps", {}).get(step) or {})
    try:
        doc = load(run, step + ".json")
    except (OSError, ValueError):
        doc = {}
    st["steps"][step] = {"status": status, "attempts": tries or max(1, old.get("attempts") or 0),
                         "finished": datetime.date.today().isoformat() if status in ("done", "blocked", "failed") else None,
                         "note": note if note is not None else old.get("note", ""),
                         "output": doc.get("status") or ("complete" if status == "done" else None),
                         "verdict": (doc.get("data") or {}).get("verdict") if step == "07-verify" else old.get("verdict"),
                         "stale": old.get("stale")}
    return st["steps"][step]


# ---------- checkpoints ----------

def question_waits(run):
    """The question waits after Setup (Setup ends when the first pass starts), in order."""
    t = timing.load(run) or {}
    first = min((p["started"] for p in t.get("passes") or []), default=None)
    if not first:
        return []
    when = lambda x: datetime.datetime.fromisoformat(x)
    return [w for w in t.get("waits") or [] if w.get("what") == "question" and when(w["started"]) >= when(first)]


def write_checkpoint(run, st, n, what, extra, budget):
    cps = st.setdefault("checkpoints", {})
    cp = cps.setdefault(str(n), {"status": "pending", "showings": []})
    shows = cp.setdefault("showings", [])
    before = sum(len((c or {}).get("showings") or []) for k, c in cps.items() if k.isdigit() and int(k) < int(n))
    if what == "shown":
        shows.append(dict(extra, n=len(shows) + 1))
    elif not shows:
        shows.append({"n": 1})
    s = shows[-1]
    waits = question_waits(run)
    w = waits[before + len(shows) - 1] if before + len(shows) - 1 < len(waits) else None
    if what == "shown":
        s["shown"] = w["started"] if w else timing.now()
        cp["status"], st["status"], st["waiting_at"] = "waiting", "waiting_for_user", "checkpoint-%s" % n
        return s
    if w:
        s["shown"] = w["started"]
    s["answer"] = dict(s.get("answer") or {}, **extra)
    s["answer"]["at"] = w["ended"] if w else timing.now()  # never a typed time (E4)
    cp["status"], st["status"], st["waiting_at"] = "done", "running", None
    if budget:
        mp = load(run, "08-media-plan.json").get("data") or {}
        o = next((o for o in mp.get("options") or [] if o.get("id") == budget), None)
        if not o:
            raise SystemExit("cl-state: option %r is not in 08-media-plan.json" % budget)
        try:
            cur = load(run, "raw", "08-sim-input.json").get("currency") or "EUR"
        except (OSError, ValueError):
            cur = "EUR"
        st["budget_choice"] = {"option": budget, "total": o.get("total"), "daily": o.get("daily"), "days": o.get("days"),
                               "currency": cur}
    if str(n) == "3" and isinstance(st.get("budget_choice"), dict):
        st["budget_choice"]["at"] = s["answer"]["at"]
    return s


def currency_default(region, own=None):
    """V189: Setup's currency default follows the region answered on screen 1 (questions.json, the currency question's
    default_by_region: US -> USD, UK -> GBP, DACH -> EUR ...); a region it doesn't name keeps the company's own currency,
    else EUR. Returns (default, the other option offered)."""
    qs = json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "reference",
                                     "questions.json"), encoding="utf-8"))
    table = next((x.get("default_by_region") or {} for scr in qs["setup"] for x in scr if x.get("topic") == "currency"), {})
    r = str(region or "").strip().lower()
    hit = next((v for k, v in sorted(table.items(), key=lambda kv: -len(kv[0]))
                if r == k.lower() or re.search(r"\b%s\b" % re.escape(k.lower()), r)), None)
    d = hit or own or "EUR"
    return d, ("EUR" if d != "EUR" else "USD")


def main(argv=None):
    ap = argparse.ArgumentParser(description="Write the run's state by code (S6, E4).")
    ap.add_argument("run")
    ap.add_argument("what", choices=("setup", "step", "checkpoint"))
    ap.add_argument("args", nargs="*")
    ap.add_argument("--note")
    ap.add_argument("--status", default="done", choices=("pending", "running", "done", "blocked", "failed", "skipped"))
    ap.add_argument("--json", "--answer-json", dest="json", default="{}")
    ap.add_argument("--budget", help="checkpoint 3: the budget option picked (writes budget_choice)")
    a = ap.parse_args(argv)
    st = load(a.run, "state.json")
    if not st.get("version_stamped"):  # V149: the run keeps the version it was made on; a resume on a newer one is noted
        st["plugin_version"], st["version_stamped"] = plugin_version(), True
    elif st.get("plugin_version") != plugin_version():
        st["resumed_on"] = plugin_version()
    if a.what == "setup":
        import check_step  # V152: a Setup question not yet asked stops here, before research, not at checkpoint 1
        missing = check_step.setup_problems(st)
        if missing:
            print("\n".join(missing))
            return 1
        done = write_setup(a.run, st)
        print("inputs.md: " + (", ".join(done) if done else "nothing to change"))
    elif a.what == "step":
        if len(a.args) != 1:
            ap.error("step needs the step key, e.g. 04-market")
        print(json.dumps({a.args[0]: write_step(a.run, st, a.args[0], a.status, a.note)}, ensure_ascii=False))
    else:
        if len(a.args) != 2 or a.args[1] not in ("shown", "answered") or not a.args[0].isdigit():
            ap.error("checkpoint needs <n> shown|answered")
        extra = json.loads(a.json)
        extra.pop("at", None)
        extra.pop("shown", None)
        s = write_checkpoint(a.run, st, a.args[0], a.args[1], extra, a.budget)
        print("checkpoint %s, showing %s: shown %s%s" % (a.args[0], s.get("n"), s.get("shown"),
                                                       ", answered %s" % s["answer"]["at"] if s.get("answer") else ""))
    save_state(a.run, st)
    return 0


if __name__ == "__main__":
    sys.exit(main())
