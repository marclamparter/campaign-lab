#!/usr/bin/env python3
"""Check one step's JSON after every agent pass (plain code, standard library only).

Usage:  python3 scripts/check_step.py runs/<run> <step>      e.g. ... 08-simulation  (or: checkpoint, verify-scope)
        python3 scripts/check_step.py --hook                  (PostToolUse hook: the tool call on stdin)

The /campaign-lab coordinator runs it after every pass of an agent: the first run, a rework, a resumed
step and a narrow fix. Exit 0: the file is valid (warnings, if any, are printed). Exit 1: it is not;
each problem is printed as a "FIX:" line, ready to send back to the agent to repair. Exit 2: usage.
"""
import json
import os
import re
import sys

STATUSES = ("complete", "partial", "blocked")
# Fix B8: campaign type drives the fields. An awareness run (goal "awareness": awareness and traffic types)
# has no MQL fields and no MQL gates; lead gen and conversion runs (goal "growth") keep them.
MQL_KEYS = {"target_cost_per_mql", "cost_per_mql", "cost_per_mql_total", "mqls", "mql", "min_mql", "max_cost_per_mql",
            "mql_definition"}
GATE_KEYS = {"gates", "gate", "stop_rules", "success", "success_criteria"}
NO_MQL_STEPS = ("06-strategy", "08-media-plan", "08-simulation", "09-monitor", "10-recommendation")


def mql_fields(node, path="data", in_gate=False):
    """Where an awareness step still carries MQL fields: key paths, and gate or stop-rule text naming MQLs."""
    out = []
    if isinstance(node, dict):
        for k, v in node.items():
            if k in MQL_KEYS:
                out.append("%s.%s" % (path, k))
            else:
                out += mql_fields(v, "%s.%s" % (path, k), in_gate or k in GATE_KEYS)
    elif isinstance(node, list):
        for i, v in enumerate(node):
            out += mql_fields(v, "%s[%d]" % (path, i), in_gate)
    elif in_gate and isinstance(node, str) and re.search(r"\bMQLs?\b", node):
        out.append("%s (an MQL gate or stop rule)" % path)
    return out


OFFER_FORMATS = ("guide", "checklist", "webinar", "tool", "template")


def offer_problems(o):
    """Fix C1: the copywriter drafts the content offer itself (07-copy.json data.offer)."""
    fix = "FIX: 07-copy.json data.offer "
    if not isinstance(o, dict):
        return [fix + "is missing: draft the content offer (title, format, outline, gated and why, form fields if gated, "
                      "where it lives, status) per agents/copywriter.md."]
    p = []
    if not isinstance(o.get("title"), str) or not o["title"].strip():
        p.append(fix + "needs a 'title'.")
    if o.get("format") not in OFFER_FORMATS:
        p.append(fix + "format must be one of %s." % ", ".join(OFFER_FORMATS))
    if not isinstance(o.get("outline"), list) or not o["outline"] or not all(isinstance(x, str) and x.strip() for x in o["outline"]):
        p.append(fix + "needs an 'outline': a list of the sections or steps.")
    if not isinstance(o.get("gated"), bool):
        p.append(fix + "needs 'gated': true or false.")
    if not isinstance(o.get("gated_why"), str) or not o["gated_why"].strip():
        p.append(fix + "needs 'gated_why': why it is gated or ungated.")
    if o.get("gated") is True and (not isinstance(o.get("form_fields"), list) or not o["form_fields"]):
        p.append(fix + "is gated: list its 'form_fields'.")
    if not isinstance(o.get("lives_at"), str) or not o["lives_at"].strip():
        p.append(fix + "needs 'lives_at': where the offer lives (page, URL or 'new landing page …').")
    if o.get("status") not in ("exists", "to create"):
        p.append(fix + "status must be 'exists' or 'to create'.")
    return p


COMPANY_CONSTANT = re.compile(r"privacy|consent|ad label|impressum|imprint", re.I)


def constants_problems(verify):
    """RV3: a [NEED] the company must supply (privacy URL, consent text, ad label) never makes the verdict rework."""
    if verify.get("verdict") != "rework":
        return []
    fails = [x for x in (verify.get("claims") or []) + (verify.get("rules") or []) if isinstance(x, dict) and x.get("result") == "fail"]
    def company(x):
        t = " ".join(str(x.get(k) or "") for k in ("text", "rule", "reason", "note", "fix"))
        return "[NEED" in t and COMPANY_CONSTANT.search(t)
    if fails and all(company(x) for x in fails):
        return ["FIX: 07-verify.json verdict is 'rework' only for company constants (privacy URL, consent text, ad label): "
                "list them in to_confirm and set the verdict to 'ready' (rules.md, RV3)."]
    return []


def offer_trace_problems(run, verify):
    """Fix C2: the verifier checks the offer's claims like the copy's (claims whose 'where' starts with 'offer')."""
    try:
        copy = json.load(open(os.path.join(run, "07-copy.json"), encoding="utf-8")).get("data") or {}
    except (OSError, ValueError):
        return []
    want = [c.get("text") for c in copy.get("claims") or [] if isinstance(c, dict) and str(c.get("where", "")).startswith("offer")]
    done = {c.get("text") for c in verify.get("claims") or [] if isinstance(c, dict)}
    return ["FIX: 07-verify.json data.claims: trace the offer claim %r (07-copy.json, %s) like the copy's." % (t, "offer")
            for t in want if t not in done]


CHECKS_FROM = (1, 1, 0, 3)  # V23, V33, V36-V38 apply to runs made with plugin 1.1.0-dev.3 or later


def version(v):
    """'1.1.0-dev.3' -> (1, 1, 0, 3); a release '1.1.0' -> (1, 1, 0, inf)."""
    m = re.match(r"(\d+)\.(\d+)\.(\d+)(?:-dev\.(\d+))?", str(v or ""))
    return (int(m.group(1)), int(m.group(2)), int(m.group(3)), int(m.group(4)) if m.group(4) else float("inf")) if m else (0,)


EURO = re.compile(r"€\s?\d|\bEUR\b")
DOLLAR = re.compile(r"\$\s?\d|\bUSD\b")


def fx_problems(step, doc, st):
    """V23: a step that mixes € and $ needs the run's one dated rate, read from the rate page itself:
    state.json fx (or, for 04-market which sets it, its own data.fx) with rate, date, a source URL and the quote."""
    text = json.dumps([doc.get("headline"), doc.get("summary"), doc.get("data")], ensure_ascii=False)
    if not (EURO.search(text) and DOLLAR.search(text)):
        return []
    fx = st.get("fx") or ((doc.get("data") or {}).get("fx") if step == "04-market" else None)
    if not isinstance(fx, dict):
        return ["FIX: %s.json mixes € and $ but the run has no exchange rate: set one dated rate (state.json fx, from "
                "04-market.json data.fx) and convert with it (rules.md, V23)." % step]
    rate = str(fx.get("rate") or "")
    if not (rate and fx.get("date") and str(fx.get("source", "")).startswith("http")
            and rate.replace(".", "") in re.sub(r"[.,\s]", "", str(fx.get("quote") or ""))):
        return ["FIX: the run's exchange rate needs rate, date, the rate page's URL as source and the rate as the page "
                "shows it in quote, read from the page itself, not a summary (rules.md, V23)."]
    return []


def new_run_problems(run, step, doc, st):
    """Checks for runs from CHECKS_FROM on (older runs and the shipped examples keep their shape)."""
    d, p = doc.get("data") or {}, fx_problems(step, doc, st)
    if step == "04-market":
        for i, row in enumerate(d.get("cost_per_mql") or []):
            if isinstance(row, dict) and not row.get("unit"):
                p.append("FIX: 04-market.json data.cost_per_mql[%d] (%s) needs 'unit' (per MQL, per lead, per sign-up, "
                         "per click, as the source says) and 'source_definition' (rules.md, V38)." % (i, row.get("channel")))
    if step == "06-strategy":
        big = [c for c in d.get("channels") or [] if re.search(r"google|linkedin", str(c), re.I)]
        why = d.get("channel_why") if isinstance(d.get("channel_why"), dict) else {}
        if big and not str(why.get("vs_cheaper") or "").strip():
            p.append("FIX: 06-strategy.json picks %s: say in channel_why.vs_cheaper why it beats each cheaper channel "
                     "the research found, with their cost per result (rules.md, V33)." % ", ".join(big))
    if step == "08-media-plan" and st.get("mode") != "organic":
        if not isinstance(d.get("learning"), list) or not d["learning"]:
            p.append("FIX: 08-media-plan.json needs data.learning: each paid channel's learning budget (min_budget, days, "
                     "source), used in the split (rules.md, V36).")
        for o in d.get("options") or []:
            sim = o.get("simulated") if isinstance(o, dict) else None
            if not (isinstance(sim, dict) and sim.get("p50") is not None):
                p.append("FIX: 08-media-plan.json option %r needs 'simulated' (P10/P50/P90 and chance under the ceiling "
                         "from cl-simulate, with and without stop rules) before checkpoint 4 (rules.md, V37)."
                         % (o.get("id") if isinstance(o, dict) else o))
    return p


BALANCE_FROM = (1, 2, 0, 1)  # V79: runs from 1.2.0-dev.1 on balance the plan before checkpoint 2


def balance_problems(run, d):
    """V79, V82: 06-strategy.json carries the balance from cl-simulate --balance; under 70% only when the owner's
    locks rule it out (data.balance.blocked)."""
    b = d.get("balance")
    if not isinstance(b, dict) or not isinstance(b.get("chance"), (int, float)):
        return ["FIX: 06-strategy.json needs data.balance from `cl-simulate <input> --balance --out "
                "raw/06-strategy-balance.json`: chance, target, target_set, changes, choices, source (rules.md, V79)."]
    p = []
    src = str(b.get("source") or "")
    if not src or not os.path.exists(os.path.join(run, src)):
        p.append("FIX: 06-strategy.json data.balance.source must name the script's output in the run folder "
                 "(raw/06-strategy-balance.json) (rules.md, V79).")
    if b["chance"] < 0.70 and not b.get("blocked"):
        p.append("FIX: 06-strategy.json plan reaches its target with %d%%: adopt the balance's pick, or record "
                 "data.balance.blocked when the owner's locks rule 70%% out (rules.md, V79, V82)." % round(100 * b["chance"]))
    if len(b.get("choices") or []) > 3:
        p.append("FIX: 06-strategy.json data.balance.choices: at most 3 (rules.md, V83).")
    return p


PASSES_FROM = (1, 1, 0, 4)  # V41: runs from 1.1.0-dev.4 on record every agent pass with its time
PASS_WHY = ("first", "rework", "checkpoint", "retry", "narrow", "rename")


def passes_problems(st):
    """V41: every step that has run lists its passes in state.json (steps.<step>.passes), each with started,
    ended, seconds and why; elapsed.machine_seconds is their sum (a parallel wave counted once)."""
    if version(st.get("plugin_version")) < PASSES_FROM:
        return []
    out = []
    for key, s in (st.get("steps") or {}).items():
        if not isinstance(s, dict) or key.startswith("checkpoint") or key in ("setup", "inputs-merge", "wrap-up") \
                or s.get("status") not in ("done", "blocked", "failed"):
            continue
        ps = s.get("passes")
        if not isinstance(ps, list) or not ps:
            out.append("FIX: state.json steps.%s has no 'passes': record each agent pass as {started, ended, seconds, "
                       "why} (rules.md, V41)." % key)
            continue
        for i, x in enumerate(ps):
            if not (isinstance(x, dict) and x.get("started") and x.get("ended") and isinstance(x.get("seconds"), (int, float))
                    and x.get("why") in PASS_WHY):
                out.append("FIX: state.json steps.%s.passes[%d] needs started, ended, seconds and why (one of %s) "
                           "(rules.md, V41)." % (key, i, ", ".join(PASS_WHY)))
    return out


VERIFY_FROM = (1, 1, 0, 6)  # V54: from 1.1.0 on, the verifier file and the run state agree


def verify_problems(run, st):
    """V54: 07-verify.json and state.json agree: steps.07-verify.verdict is the file's data.verdict, and a fix confirmed
    after the verifier's last pass is written into 07-verify.json (claims, counts, verdict), never left as a stale note."""
    s = (st.get("steps") or {}).get("07-verify") or {}
    if version(st.get("plugin_version")) < VERIFY_FROM or s.get("status") != "done":
        return []
    try:
        d = json.load(open(os.path.join(run, "07-verify.json"), encoding="utf-8")).get("data") or {}
    except (OSError, ValueError):
        return ["FIX: 07-verify.json could not be opened; the step is done in state.json (rules.md, V54)."]
    out = []
    if s.get("verdict") != d.get("verdict"):
        out.append("FIX: state.json steps.07-verify.verdict is %r, 07-verify.json data.verdict is %r: update 07-verify.json "
                   "(the claims you checked, counts, verdict), not a note (rules.md, V54)." % (s.get("verdict"), d.get("verdict")))
    if s.get("stale"):
        out.append("FIX: state.json steps.07-verify has a stale note: write the check into 07-verify.json and clear "
                   "'stale' (rules.md, V54).")
    return out


def verify_scope(run):
    """V40: what a rework verifier round checks again. Claims (07-copy.json data.claims) whose text is new since the
    last round's copy (raw/07-copy-r<k>.json) or that the last verify did not pass are rechecked; the rest carry
    over with their last result. Returns {"round", "recheck": [texts], "carry": [{text, result, source}]}."""
    import glob

    def load(p):
        try:
            return json.load(open(p, encoding="utf-8")).get("data") or {}
        except (OSError, ValueError):
            return {}
    rounds = sorted(glob.glob(os.path.join(run, "raw", "07-copy-r*.json")),
                    key=lambda p: int(re.search(r"-r(\d+)\.json$", p).group(1)) if re.search(r"-r(\d+)\.json$", p) else -1)
    rounds = [p for p in rounds if re.search(r"-r\d+\.json$", p)]
    now = [c.get("text") for c in load(os.path.join(run, "07-copy.json")).get("claims") or [] if isinstance(c, dict)]
    if not rounds:
        return {"round": 0, "recheck": now, "carry": []}
    k = int(re.search(r"-r(\d+)\.json$", rounds[-1]).group(1))
    before = {c.get("text") for c in load(rounds[-1]).get("claims") or [] if isinstance(c, dict)}
    last = {c.get("text"): c for c in load(os.path.join(run, "raw", "07-verify-r%d.json" % k)).get("claims") or []
            if isinstance(c, dict)}
    recheck, carry = [], []
    for t in now:
        old = last.get(t)
        if t in before and old and old.get("result") == "pass":
            carry.append({"text": t, "result": "pass", "source": old.get("source")})
        else:
            recheck.append(t)
    return {"round": k + 1, "recheck": recheck, "carry": carry}


def challenge_problems(d):
    """V45/V48: 06a-challenge.json. 'follows': one line, no options. 'contradicts': 1-2 contradictions with finding
    IDs and 1-2 bolder options, each saying what it changes and with a cost per result from the research."""
    fix = "FIX: 06a-challenge.json "
    v = d.get("verdict")
    if v not in ("follows", "contradicts"):
        return [fix + "data.verdict must be 'follows' or 'contradicts'."]
    opts = d.get("options") or []
    if v == "follows":
        p = [] if str(d.get("follows_line") or "").strip() and "\n" not in d["follows_line"] else \
            [fix + "verdict 'follows' needs follows_line: one line, why the plan already follows the evidence."]
        return p + ([fix + "verdict 'follows' adds no options (rules.md, V48)."] if opts or d.get("contradictions") else [])
    p = []
    cons = d.get("contradictions") or []
    if not cons or not all(isinstance(c, dict) and c.get("based_on") for c in cons):
        p.append(fix + "verdict 'contradicts' needs contradictions, each with the finding IDs it rests on (based_on).")
    if not 1 <= len(opts) <= 2:
        p.append(fix + "verdict 'contradicts' needs 1 or 2 bolder options (rules.md, V45).")
    for i, o in enumerate(opts):
        o = o if isinstance(o, dict) else {}
        if o.get("id") != "bolder-%d" % (i + 1):
            p.append(fix + "options[%d].id must be 'bolder-%d'." % (i, i + 1))
        if not set(o.get("changes") or []) & {"channels", "offer", "hook"}:
            p.append(fix + "options[%d] must change channels, offer or hook ('changes')." % i)
        c = o.get("cost_per_result") or {}
        if c.get("low") is None or not c.get("unit") or not c.get("based_on"):
            p.append(fix + "options[%d] needs cost_per_result with low, high, unit and the finding IDs (based_on)." % i)
    return p


def checkpoint_problems(run):
    """V31: the checkpoint text saved in state.json (each showing's summary) is in plain words: never MISSING,
    "couldn't be read", "unreadable" or "growth". Run as `cl-check-step <run> checkpoint` before asking."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import wording
    try:
        st = json.load(open(os.path.join(run, "state.json"), encoding="utf-8"))
    except (OSError, ValueError) as e:
        return ["FIX: state.json could not be opened (%s)." % e]
    out = []
    for n, cp in sorted((st.get("checkpoints") or {}).items()):
        for s in (cp or {}).get("showings") or []:
            for line in s.get("summary") or []:
                m = wording.CHECKPOINT_BAD.search(str(line))
                if m:
                    out.append("FIX: checkpoint %s, showing %s says %r in %r: say the campaign type's name (Lead gen), "
                               "'From public <source> data. Connect <tool> for more depth.' or 'Not found: …' (rules.md, V31)."
                               % (n, s.get("n"), m.group(0), line))
    return out + passes_problems(st) + verify_problems(run, st)


def check(run, step, need_report=False):
    """(problems, warnings) for <run>/<step>.json. need_report: a missing readable report is a problem
    (the coordinator and the dashboard build), not a warning (the write hook, where the report may come next)."""
    problems, warnings = [], []
    path = os.path.join(run, step + ".json")
    if not os.path.exists(path):
        return ["FIX: %s.json is missing: write it (format per reference/output-format.md in the plugin)." % step], warnings
    try:
        doc = json.load(open(path, encoding="utf-8"))
    except ValueError as e:
        return ["FIX: %s.json is not valid JSON (%s): repair the structure, change no values." % (step, e)], warnings
    if not isinstance(doc, dict):
        return ["FIX: %s.json must be one JSON object." % step], warnings
    for key, kind in (("schema", str), ("step", str), ("agent", str), ("company", str), ("product", str),
                      ("status", str), ("headline", str), ("summary", list), ("data", dict)):
        if not isinstance(doc.get(key), kind):
            problems.append("FIX: %s.json needs %r as a %s." % (step, key, kind.__name__))
    if isinstance(doc.get("step"), str) and doc["step"] != step:
        problems.append("FIX: %s.json says step %r; it must be %r." % (step, doc["step"], step))
    if isinstance(doc.get("headline"), str) and len(doc["headline"]) > 140:
        problems.append("FIX: %s.json headline is %d characters; one sentence of at most 140, a result, not a fix log."
                        % (step, len(doc["headline"])))
    if isinstance(doc.get("status"), str) and doc["status"] not in STATUSES:
        problems.append("FIX: %s.json status %r must be one of %s." % (step, doc["status"], ", ".join(STATUSES)))
    try:
        st = json.load(open(os.path.join(run, "state.json"), encoding="utf-8"))
    except (OSError, ValueError):
        st = {}
    for key in ("company", "product"):
        if st.get(key) and isinstance(doc.get(key), str) and doc[key] != st[key]:
            problems.append("FIX: %s.json %s is %r; the run's is %r." % (step, key, doc[key], st[key]))
    goal = (st.get("setup") or {}).get("goal")
    if goal == "awareness" and step in NO_MQL_STEPS and isinstance(doc.get("data"), dict):
        for where in mql_fields(doc["data"]):
            problems.append("FIX: %s.json %s: an awareness run has no MQL fields or MQL gates; remove it "
                            "(the ceiling is per new visitor or per click; say the path to MQLs in words)." % (step, where))
    if st.get("plugin_version") and isinstance(doc.get("data"), dict):  # runs from 1.1 on (older runs and the examples have none)
        if step == "07-copy":
            problems += offer_problems(doc["data"].get("offer"))
        if step == "07-verify":
            problems += offer_trace_problems(run, doc["data"])
            problems += constants_problems(doc["data"])
        if step == "06a-challenge":
            problems += challenge_problems(doc["data"])
        if version(st["plugin_version"]) >= CHECKS_FROM:
            problems += new_run_problems(run, step, doc, st)
        if step == "06-strategy" and version(st["plugin_version"]) >= BALANCE_FROM:
            problems += balance_problems(run, doc["data"])
    ev = os.path.join(run, step + ".evidence.json")
    if os.path.exists(ev):
        try:
            json.load(open(ev, encoding="utf-8"))
        except ValueError as e:
            problems.append("FIX: %s.evidence.json is not valid JSON (%s): repair the structure, change no values." % (step, e))
    else:
        warnings.append("%s.evidence.json is missing" % step)
    rep = doc.get("report") if isinstance(doc.get("report"), str) else None
    project = os.path.dirname(os.path.dirname(os.path.abspath(run)))  # report paths are relative to the project
    here = [os.path.join(run, step + ".md")] + ([os.path.join(project, rep), os.path.join(run, os.path.basename(rep))]
                                                 if rep else [])
    if not any(os.path.exists(p) for p in here):
        msg = "the readable report %s is missing" % (rep or step + ".md")
        (problems.append("FIX: %s: write it." % msg) if need_report else warnings.append(msg))
    return problems, warnings


STEP_FILE = re.compile(r"(?:^|/)runs/[^/]+/(\d{2}[a-z]?-[a-z0-9-]+?)(?:\.evidence)?\.json$")


def hook(stdin):
    """PostToolUse hook (project settings): after a Write or Edit of a run's step file
    (runs/<run>/NN-step.json or .evidence.json, not state.json or raw/), check that step. A problem
    exits 2 with the FIX lines on stderr, which go back to the agent that wrote the file."""
    try:
        call = json.loads(stdin or "{}")
    except ValueError:
        return 0
    path = ((call.get("tool_input") or {}).get("file_path") or (call.get("tool_response") or {}).get("filePath") or "")
    m = STEP_FILE.search(path.replace(os.sep, "/"))
    if not m:
        return 0
    problems, _ = check(os.path.dirname(path), m.group(1))
    if problems:
        sys.stderr.write("check_step.py: %s is not valid yet. Fix it now:\n%s\n" % (m.group(1), "\n".join(problems)))
        return 2
    return 0


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv == ["--hook"]:
        return hook(sys.stdin.read())
    if len(argv) != 2:
        print(__doc__.strip().splitlines()[2])  # the usage line
        return 2
    if argv[1] == "verify-scope":  # V40: what the next verifier round rechecks (JSON for its brief)
        print(json.dumps(verify_scope(argv[0]), ensure_ascii=False, indent=1))
        return 0
    if argv[1] == "checkpoint":
        problems, warnings = checkpoint_problems(argv[0]), []
    else:
        problems, warnings = check(argv[0], argv[1], need_report=True)
    for w in warnings:
        print("warning: " + w)
    if problems:
        print("\n".join(problems))
        return 1
    print("ok: %s" % ("checkpoint text" if argv[1] == "checkpoint" else argv[1] + ".json"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
