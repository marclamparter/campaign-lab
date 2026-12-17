#!/usr/bin/env python3
"""Check one step's JSON after every agent pass (plain code, standard library only).

Usage:  python3 scripts/check_step.py runs/<run> <step> [done]  e.g. ... 08-simulation  (or: checkpoint, timing, files, verify-scope)
        python3 scripts/check_step.py --hook                  (Pre/PostToolUse hook: the tool call on stdin)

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


OFFER_FORMATS = ("guide", "checklist", "webinar", "tool", "template", "demo", "trial")  # V108: demo and trial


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
    want = [c.get("text") for c in copy_claims(run, copy)[0] if str(c.get("where", "")).startswith("offer")]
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
        for o in (d.get("options") or []) if version(st.get("plugin_version")) < SLIM_FROM else []:  # V128: by code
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


LEAN_FROM = (1, 2, 0, 2)  # V84-V92: the leaner flow, runs from 1.2.0-dev.2 on
COORDINATOR_STEPS = ("setup", "inputs-merge", "10-recommendation", "08-simulation", "09-monitor", "wrap-up")
TAG = re.compile(r"\{(P\d+|\d{2}[a-z]?-F\d+)\}")
RISK = re.compile(r"(?i)\b(best|leading|#1|number one|fastest|cheapest|only|unique|unbeatable|guaranteed?|free|"
                  r"world-class|unrivalled|unrivaled|revolutionary)\b")
ID = re.compile(r"^(P\d+|\d{2}[a-z]?-[FD]\d+|S\d+)$")


def norm(t):
    return re.sub(r"\s+", " ", str(t or "")).strip().lower()


def proof_points(run, st):
    """{P#: its line in the brand file} for the run's company (V85)."""
    project = os.path.dirname(os.path.dirname(os.path.abspath(run)))
    try:
        text = open(os.path.join(project, "companies", st.get("company") or "", "brand.md"), encoding="utf-8").read()
    except OSError:
        return {}
    out = {}
    for line in text.splitlines():  # the proof-point table: | P1 | product | claim | "quote" | sources | date | status |
        m = re.match(r"^\|\s*(P\d+)\s*\|", line)
        if m:
            out.setdefault(m.group(1), line)
    return out


def finding_text(run, fid):
    """A research finding's text and quotes, from its step's evidence file (V85, V84)."""
    step = fid.split("-")[0]
    import glob
    for p in glob.glob(os.path.join(run, step + "-*.evidence.json")):
        try:
            for f in json.load(open(p, encoding="utf-8")).get("findings") or []:
                if f.get("id") == fid:
                    return " ".join([str(f.get("text") or "")] + [str(e.get("quote") or "") for e in f.get("evidence") or []])
        except (OSError, ValueError):
            pass
    return None


def copy_texts(d):
    """Every line of working copy a reader sees: data.copy pieces (main and second) and the offer's title and outline."""
    out = []
    for piece in ((d.get("copy") or {}).get("pieces") or []):
        for f in piece.get("fields") or []:
            for k in ("main", "second"):
                if f.get(k):
                    out.append(("%s.%s.%s" % (piece.get("id"), f.get("label"), k), str(f[k])))
    o = d.get("offer") or {}
    if o.get("title"):
        out.append(("offer.title", str(o["title"])))
    for i, x in enumerate(o.get("outline") or []):
        out.append(("offer.outline[%d]" % i, str(x)))
    return out


SLIM_FROM = (1, 2, 0, 7)  # V121-V133: the leaner run (Cohere review), runs from 1.2.0-dev.7 on
POLARISE_FROM = (1, 2, 6, 0)  # V165-V172: the Polarise run fixes, runs from 1.2.6 on


def notes_run(st):
    return version((st or {}).get("plugin_version")) >= POLARISE_FROM


def proof_notes(d):
    """V168: (where, line, note) for every proof note beside a line of copy: a field's `proof` (its main line) and the
    offer's `proof` (its title and outline). A note is {"id": "P14" | "04-F3", "words": the source's words in the line}."""
    out = []
    for piece in ((d.get("copy") or {}).get("pieces") or []):
        for f in piece.get("fields") or [] if isinstance(piece, dict) else []:
            if isinstance(f, dict):
                for n in f.get("proof") or []:
                    out.append(("%s.%s.main" % (piece.get("id"), f.get("label")), str(f.get("main") or ""), n))
    o = d.get("offer") if isinstance(d.get("offer"), dict) else {}
    for n in o.get("proof") or []:
        out.append(("offer", " ".join([str(o.get("title") or "")] + [str(x) for x in o.get("outline") or []]), n))
    return out


def brand_quotes(run, st, lang):
    """V169: {P#: its quote in the copy language} from the brand file's `Quote (<lang>)` column; None without one."""
    project = os.path.dirname(os.path.dirname(os.path.abspath(run)))
    try:
        text = open(os.path.join(project, "companies", st.get("company") or "", "brand.md"), encoding="utf-8").read()
    except OSError:
        return None
    col, out = None, {}
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if col is None and cells and cells[0] == "ID":
            col = next((i for i, c in enumerate(cells) if re.fullmatch(r"(?i)quote \(%s\)" % re.escape(lang), c)), None)
            if col is None:
                return None
            continue
        if col is not None and re.fullmatch(r"P\d+", cells[0] if cells else ""):
            out.setdefault(cells[0], cells[col] if col < len(cells) else "")
    return out if col is not None else None


def copy_claims(run, d, st=None, pps=None):
    """(claims, problems): 07-copy.json data.claims, and from SLIM_FROM on the claims code builds from the tags (V127):
    for each {P7} / {04-F3} in a main-language line, the longest run of words right before it that is word for word in
    that source. A tag with no such words is a problem (the fact is paraphrased)."""
    claims = [c for c in d.get("claims") or [] if isinstance(c, dict)]
    if st is None:
        try:
            st = json.load(open(os.path.join(run, "state.json"), encoding="utf-8"))
        except (OSError, ValueError):
            st = {}
    if version(st.get("plugin_version")) < SLIM_FROM:
        return claims, []
    pps = proof_points(run, st) if pps is None else pps
    if notes_run(st):
        return note_claims(run, d, st, pps, claims)
    have, out = {(norm(c.get("text")), c.get("source")) for c in claims}, []
    for where, text in copy_texts(d):
        if not (where.endswith(".main") or where.startswith("offer")):
            continue
        start = 0
        for m in TAG.finditer(text):
            src, words = m.group(1), re.findall(r"\S+", text[start:m.start()])
            start = m.end()
            quote = pps.get(src) if src.startswith("P") else finding_text(run, src)
            if quote is None:  # reported by the code check: the claim cites a source that is not there
                claims.append({"text": " ".join(words[-3:]), "where": where, "source": src, "by": "code"})
                continue
            k = next((k for k in range(len(words), 0, -1)
                      if norm(" ".join(words[-k:]).strip(" .,;:!?\"'()")) in norm(quote)), 0)
            if not k:
                out.append("FIX: 07-copy.json %s: the words before {%s} are not word for word in %s: quote the source's "
                           "words, don't paraphrase (rules.md, V85, V127)." % (where, src, src))
                continue
            c = {"text": " ".join(words[-k:]).strip(" .,;:!?\"'()"), "where": where, "source": src, "by": "code"}
            if (norm(c["text"]), src) not in have:
                have.add((norm(c["text"]), src))
                claims.append(c)
    return claims, out


def note_claims(run, d, st, pps, claims):
    """V168 (runs from 1.2.6): claims come from the proof notes beside the lines, never from tags inside them. A note's
    words are in its line and word for word in its source; in a copy language other than English a proof point is
    quoted from the brand file's quote in that language (V169), so no English lands inside a German line."""
    out, have = [], {(norm(c.get("text")), c.get("source")) for c in claims}
    lang = str(d.get("language") or "en").lower()
    local = brand_quotes(run, st, lang) if lang != "en" else None
    for where, line, n in proof_notes(d):
        src, words = str((n or {}).get("id") or ""), str((n or {}).get("words") or "").strip()
        if not words or norm(words) not in norm(line):
            out.append("FIX: 07-copy.json %s: the proof note's words %r are not in the line: the note quotes the words "
                       "the line uses (rules-copy.md, V168)." % (where, words[:60]))
            continue
        if src.startswith("P") and lang != "en":
            quote = (local or {}).get(src)
            if not quote or quote.lower().startswith("none"):
                out.append("FIX: 07-copy.json %s cites %s, but brand.md has no %s quote for it: use a proof point or "
                           "finding with a %s quote, or say it without the fact (rules-copy.md, V168, V169)."
                           % (where, src, lang, lang))
                continue
        else:
            quote = pps.get(src) if src.startswith("P") else finding_text(run, src)
        if quote is None:
            claims.append({"text": words, "where": where, "source": src, "by": "code"})
            continue
        if norm(words) not in norm(quote):
            out.append("FIX: 07-copy.json %s: the words %r are not word for word in %s%s: quote the source's words, "
                       "don't paraphrase (rules.md, V85, V127)." % (where, words[:60], src, " (%s quote)" % lang if local else ""))
            continue
        if (norm(words), src) not in have:
            have.add((norm(words), src))
            claims.append({"text": words, "where": where, "source": src, "by": "code"})
    return claims, out


def copy_code_check(run, st, d):
    """V85: the code check of working copy. Every tag {P7} / {04-F3} exists and the claim's quoted words are in that
    source; no untagged number, superlative, 'free', 'guaranteed' or competitor name; V87: each verifier fix applied."""
    fix, p = "FIX: 07-copy.json ", []
    pps = proof_points(run, st)
    texts = copy_texts(d)
    if not texts:
        return [fix + "has no working copy in data.copy (rules.md, V85)."]
    claims, p = copy_claims(run, d, st, pps)
    for c in claims:
        src = str(c.get("source") or "")
        if not TAG.fullmatch("{%s}" % src):
            p.append(fix + "claim %r: source must be a proof point P# or a research finding NN-F# (rules.md, V85)." % c.get("text"))
            continue
        quote = pps.get(src) if src.startswith("P") else finding_text(run, src)
        if quote is None:
            p.append(fix + "claim %r cites %s, which is not in %s (rules.md, V85)."
                     % (c.get("text"), src, "the brand file" if src.startswith("P") else "its evidence file"))
        elif norm(c.get("text")) not in norm(quote):
            p.append(fix + "claim %r is not word for word in %s: quote the source's words, don't paraphrase (rules.md, V85)."
                     % (c.get("text"), src))
    names = set()
    try:
        names = {str(c.get("name")).strip() for c in json.load(open(os.path.join(run, "01-competitors.json"), encoding="utf-8"))
                 .get("data", {}).get("competitors") or [] if isinstance(c, dict) and c.get("name")}
    except (OSError, ValueError):
        pass
    notes = notes_run(st)
    for where, t in texts:
        for m in TAG.finditer(t):
            if notes:
                p.append(fix + "%s has the tag {%s} inside the line: put it in the field's proof note "
                         "({\"id\": \"%s\", \"words\": ...}) beside the line (rules-copy.md, V168)." % (where, m.group(1), m.group(1)))
            elif m.group(1) not in {c.get("source") for c in claims}:
                p.append(fix + "%s tags {%s} with no claim in data.claims (rules.md, V85)." % (where, m.group(1)))
        main = where.endswith(".main") or where.startswith("offer")
        rest = t
        for c in sorted(claims, key=lambda c: -len(str(c.get("text") or ""))):  # the tagged facts, cut out
            rest = re.sub(re.escape(str(c.get("text") or "")) + r"\s*\{%s\}" % re.escape(str(c.get("source"))), " ", rest, flags=re.I)
            if notes and (c.get("where") == where or (c.get("where") == "offer" and where.startswith("offer"))):
                rest = re.sub(re.escape(str(c.get("text") or "")), " ", rest, flags=re.I)  # V168: a noted fact
        rest = TAG.sub(" ", re.sub(r"\[(NEED|VISUAL)[^\]]*\]|https?://\S+", " ", rest))
        if main and re.search(r"\d", rest):
            p.append(fix + "%s has a number outside a tagged fact: %r (quote it from its source and tag it, or drop it; rules.md, V85)."
                     % (where, t[:80]))
        m = RISK.search(rest) if main else None
        if m:
            p.append(fix + "%s says %r outside a tagged fact: drop it or quote and tag its source (rules.md, V85)." % (where, m.group(0)))
        for n in names:
            if main and len(n) > 2 and re.search(r"\b%s\b" % re.escape(n), rest, re.I):
                p.append(fix + "%s names the competitor %r: a comparison needs a fair, tagged fact (rules.md, V85)." % (where, n))
    try:
        v = json.load(open(os.path.join(run, "07-verify.json"), encoding="utf-8")).get("data") or {}
    except (OSError, ValueError):
        v = {}
    blob = norm(" ".join(t for _, t in texts))
    for f in v.get("fixes") or []:
        if isinstance(f, dict) and f.get("replace") is not None and norm(f["replace"]) and norm(f["replace"]) not in blob:
            p.append(fix + "the verifier's fix for %s is not in the copy as written: apply %r word for word (rules.md, V87)."
                     % (f.get("where"), f.get("replace")))
        if isinstance(f, dict) and f.get("find") and norm(f["find"]) in blob and norm(f["find"]) not in norm(f.get("replace")):
            p.append(fix + "%s still has %r, which the verifier's fix replaces (rules.md, V87)." % (f.get("where"), f["find"]))
    return p


def cites_problems(run, st, d):
    """V84: message_why, channel_why and hook_why cite IDs that exist (finding, P#, own decision or source)."""
    p = []
    pps = proof_points(run, st)
    own = {x.get("id") for x in (d.get("_decisions") or [])}
    for k in ("message_why", "channel_why", "hook_why"):
        w = d.get(k)
        ids = (w or {}).get("based_on") if isinstance(w, dict) else None
        if not ids:
            p.append("FIX: 06-strategy.json data.%s needs based_on: the finding, proof point or decision IDs it rests on (rules.md, V84)." % k)
            continue
        for i in ids:
            i = str(i)
            ok = (i in pps) if i.startswith("P") else (i in own) if re.match(r"06-D\d+$", i) else \
                True if i.startswith("S") else finding_text(run, i) is not None
            if not ok:
                p.append("FIX: 06-strategy.json data.%s cites %s, which does not exist in this run (rules.md, V84)." % (k, i))
    if not isinstance(d.get("offer_gating"), dict) or "gated" not in d["offer_gating"]:
        p.append("FIX: 06-strategy.json needs data.offer_gating {gated, why, other}: asked at checkpoint 2 (rules.md, V86).")
    return p


def lean_problems(run, step, doc, st):
    """V84-V91 for runs from LEAN_FROM on."""
    d, p = doc.get("data") or {}, []
    if step == "06-strategy":
        p += cites_problems(run, st, dict(d, _decisions=doc.get("decisions") or []))
    if step == "06a-challenge" and version(st.get("plugin_version")) < SLIM_FROM and not (
            isinstance(d.get("reasoning"), list) and d["reasoning"]):
        p.append("FIX: 06a-challenge.json needs data.reasoning: each of message, message_why, channel_why, hook and "
                 "hook_why checked against what it cites (rules.md, V84).")
    if step == "07-copy":
        p += copy_code_check(run, st, d)
    if step == "07-verify" and d.get("verdict") == "rework":
        fails = [c for c in (d.get("claims") or []) + (d.get("rules") or []) if isinstance(c, dict) and c.get("result") == "fail"]
        if len(d.get("fixes") or []) < len(fails):
            p.append("FIX: 07-verify.json: every fail needs an exact fix {where, find, replace} in data.fixes (rules.md, V87).")
    if step == "08-media-plan" and st.get("mode") != "organic":
        ic = [x for x in d.get("input_checks") or [] if isinstance(x, dict) and x.get("assumption") and x.get("result")]
        if len(ic) < 3:
            p.append("FIX: 08-media-plan.json needs data.input_checks: the sources of the 3 inputs the result depends on "
                     "most, each with url, quote, accessed and result (rules.md, V89).")
    if step == "08-media-plan" and os.path.exists(os.path.join(run, "raw", "08-sim-input.json")):
        bare = unsourced(json.load(open(os.path.join(run, "raw", "08-sim-input.json"), encoding="utf-8")))
        if bare:
            p.append("FIX: raw/08-sim-input.json has numbers without a source: %s. Give each its source (a finding, "
                     "the inputs file, or 'unknown: <what is missing>' with a wide range, V142) (rules.md, V88)." % ", ".join(bare[:8]))
    if step in ("02-content", "03-ads") and not d.get("plan_implications"):
        p.append("FIX: %s.json needs data.plan_implications: 1-3 lines, what the findings change in the plan, each with "
                 "based_on (rules.md, V91)." % step)
    if step == "04-market" and st.get("mode") in ("organic", "mixed", "research") and not (d.get("seo") or {}).get("keywords"):
        p.append("FIX: 04-market.json needs data.seo (keywords with volumes, backlink targets) in an organic, mixed or "
                 "research-mode run (rules.md, V90).")
    return p


def unsourced(x, path=""):
    """V88: every number the simulation uses names its source: the paths of ranges or values without one."""
    out = []
    if isinstance(x, dict):
        if ("low" in x or "value" in x) and not str(x.get("source") or "").strip():
            out.append(path.lstrip("."))
        for k, v in x.items():
            if k not in ("source", "balance"):
                out += unsourced(v, path + "." + k)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            out += unsourced(v, "%s[%d]" % (path, i))
    return out


def timing_rows(st):
    """V92: minutes per step, the coordinator's work included, from the recorded passes."""
    rows = []
    for key, s in (st.get("steps") or {}).items():
        secs = sum(x.get("seconds") or 0 for x in (s or {}).get("passes") or [] if isinstance(x, dict))
        by = {x.get("by") or "agent" for x in (s or {}).get("passes") or [] if isinstance(x, dict)}
        if secs:
            rows.append((key, round(secs / 60.0, 1), "/".join(sorted(by))))
    return rows


def passes_problems(st):
    """V41: every step that has run lists its passes in state.json (steps.<step>.passes), each with started,
    ended, seconds and why; elapsed.machine_seconds is their sum (a parallel wave counted once)."""
    if version(st.get("plugin_version")) < PASSES_FROM:
        return []
    out = []
    lean = version(st.get("plugin_version")) >= LEAN_FROM  # V92: the coordinator's own work is timed too
    for key, s in (st.get("steps") or {}).items():
        if not isinstance(s, dict) or s.get("status") not in ("done", "blocked", "failed") or (
                not lean and (key.startswith("checkpoint") or key in ("setup", "inputs-merge", "wrap-up"))):
            continue
        ps = s.get("passes")
        if not isinstance(ps, list) or not ps:
            out.append("FIX: state.json steps.%s has no 'passes': record each %s as {started, ended, seconds, "
                       "why%s} (rules.md, %s)." % (key, "pass" if not (key.startswith("checkpoint") or key in COORDINATOR_STEPS)
                                                  else "piece of your own work", ", by" if lean else "", "V92" if lean else "V41"))
            continue
        for i, x in enumerate(ps):
            if not (isinstance(x, dict) and x.get("started") and x.get("ended") and isinstance(x.get("seconds"), (int, float))
                    and x.get("why") in PASS_WHY):
                out.append("FIX: state.json steps.%s.passes[%d] needs started, ended, seconds and why (one of %s) "
                           "(rules.md, V41)." % (key, i, ", ".join(PASS_WHY)))
    if lean and not isinstance((st.get("elapsed") or {}).get("coordinator_seconds"), (int, float)):
        out.append("FIX: state.json elapsed.coordinator_seconds is missing: the sum of your own timed work (rules.md, V92).")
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
                    out.append("FIX: checkpoint %s, showing %s says %r in %r: say the objective's name (Lead gen), "
                               "'From public <source> data. Connect <tool> for more depth.' or 'Not found: …' (rules.md, V31)."
                               % (n, s.get("n"), m.group(0), line))
    if focus(st):
        slim = setup_problems(st) + paid_result_problems(run, st) if version(st.get("plugin_version")) >= SLIM_FROM else []
        return out + timing_problems(run, st) + verify_problems(run, st) + mql_template_problems(run, st) + slim + stray_files(run)
    return out + passes_problems(st) + verify_problems(run, st)


TEMPLATE_MQL = "Campaign Lab template (example definition"


def mql_template_problems(run, st):
    """V112: a lead gen or conversion run never reaches checkpoint 1 with the template's MQL definition."""
    if (st.get("setup") or {}).get("goal") != "growth":
        return []
    project = os.path.dirname(os.path.dirname(os.path.abspath(run)))
    try:
        text = open(os.path.join(project, "companies", st.get("company") or "", "inputs.md"), encoding="utf-8").read()
    except OSError:
        return []
    sec = text.split("## 1.", 1)[-1].split("## 2.", 1)[0]
    if TEMPLATE_MQL in sec:
        return ["FIX: inputs §1 MQL definition is still the template: write the user's lead and MQL answer from "
                "Setup (rules.md, V112)."]
    return []


def timing_problems(run, st):
    """V93: run times come from timing.json, stamped by cl-time and its hooks; state.json holds no hand-typed times."""
    out = []
    try:
        t = json.load(open(os.path.join(run, "timing.json"), encoding="utf-8"))
    except (OSError, ValueError):
        return ["FIX: timing.json is missing: run `cl-time <run> begin` at Setup and `cl-time start/end` around every "
                "pass (rules.md, V93)."]
    if st.get("elapsed") or any(isinstance(s, dict) and s.get("passes") for s in (st.get("steps") or {}).values()):
        out.append("FIX: state.json holds hand-typed times (elapsed or passes): remove them; times are stamped by code "
                   "in timing.json (rules.md, V93).")
    timed = {p.get("step") for p in t.get("passes") or []}
    for key, s in (st.get("steps") or {}).items():
        if isinstance(s, dict) and s.get("status") == "done" and re.match(r"\d{2}[a-z]?-", key) and key not in timed \
                and key not in ("08-simulation", "09-monitor"):
            out.append("FIX: %s is done but timing.json has no pass for it: `cl-time <run> start/end %s` (rules.md, V93)."
                       % (key, key))
    return out


FOCUS_FROM = (1, 2, 0, 4)  # V93-V112: the focused, lean run (speed-and-quality.md), runs from 1.2.0-dev.4 on
PREWRITE_FROM = (1, 2, 0, 7)  # S5: runs from 1.2.0-dev.7 on check a step file before the write lands
# S5: hard problems a later file can still fix (the evidence, the balance and simulation outputs are written after the
# step file, which is written early: S1). Before the write they never deny; the check after the write still runs.
PREWRITE_SKIP = re.compile(r"key finding .* is not in the evidence file|\.evidence\.json is not valid JSON|"
                           r"needs data\.balance from|must name the script's output|needs 'simulated'|"
                           r"raw/08-sim-input\.json has numbers|has no source \(|is unknown, so|has an unknown input|moved from checkpoint 2")
SIZE_KB = (8, 16)  # V96: a step JSON of about 6 KB; a flag over 8 KB, a stop over 16 KB
CHECKS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "reference", "checks.json")


def check_table():
    return json.load(open(CHECKS, encoding="utf-8"))["checks"]


def classify(msg):
    """V104: the entry of reference/checks.json a FIX message falls under (hard stops; soft flags); unknown = hard."""
    for c in check_table():
        if re.search(c["match"], msg):
            return c
    return {"id": "unknown", "level": "hard", "plain": "A check failed. It is fixed before going on."}


def focus(st):
    return version((st or {}).get("plugin_version")) >= FOCUS_FROM


def roles(text):
    return {w for w in re.findall(r"[a-z]{4,}", str(text).lower())} - {"with", "from", "that", "leader", "leaders",
                                                                         "head", "director", "manager", "team", "teams"}


def focus_problems(run, step, doc, st, kb=None):
    """V96-V112: size, audience coverage, channels, funnels, copy pieces, key findings in evidence."""
    d, p = doc.get("data") or {}, []
    kb = os.path.getsize(os.path.join(run, step + ".json")) / 1024.0 if kb is None else kb
    if (st or {}).get("example"):  # V148: a frozen example passed this in its own run; its shipped copy (example
        kb = 0                     # paths, plain wording) is never resized. Users' runs are checked as before.
    if kb > SIZE_KB[1]:
        p.append("FIX: %s.json is %d KB: keep it about 6 KB, only what the next step reads; long lists and detail go "
                 "to the evidence file (rules.md, V96)." % (step, kb))
    elif kb > SIZE_KB[0]:
        p.append("FIX: %s.json is %d KB: aim for about 6 KB (rules.md, V96)." % (step, kb))
    ev = os.path.join(run, step + ".evidence.json")
    if os.path.exists(ev):
        try:
            ids = {f.get("id") for f in json.load(open(ev, encoding="utf-8")).get("findings") or [] if isinstance(f, dict)}
            for kf in doc.get("key_findings") or []:
                if isinstance(kf, dict) and kf.get("id") and ids and kf["id"] not in ids:
                    p.append("FIX: %s.json key finding %s is not in the evidence file: add it there with its "
                             "source (rules.md, V105)." % (step, kf["id"]))
        except (OSError, ValueError):
            pass
    part = os.path.join(run, "raw", "04-market-channels.json")
    if step == "04-market" and version(st.get("plugin_version")) >= SLIM_FROM and os.path.exists(part) and \
            (not d.get("channels") or os.path.getmtime(part) > os.path.getmtime(os.path.join(run, "04-market.json"))):
        joined = join_market(run)  # V186: code joins the two briefs (the agents skipped it twice); never a stop
        if joined:
            p.append("flag: 04-market.json joined by code with raw/04-market-channels.json (%s) (rules.md, V186)." % joined)
            d = (_load(run, "04-market.json").get("data") or {})
        elif not d.get("channels"):  # code could not join (no file on disk, or a dashboard build): the agent's own join
            p.append("FIX: 04-market.json has no data.channels, but the channels brief wrote raw/04-market-channels.json: "
                     "copy its data into 04-market.json and its findings into 04-market.evidence.json, unchanged (rules.md, V125).")
    elif step == "04-market" and version(st.get("plugin_version")) < WIDE_FROM:  # V141 replaces it
        kinds = {str(c.get("type") or c.get("kind") or "").lower() for c in d.get("channels") or [] if isinstance(c, dict)}
        kinds.discard("")
        if len(kinds) < 6:
            p.append("FIX: 04-market.json has %d channel types scored: score search, social, video, communities, "
                     "newsletters, review sites and niche publishers for the audience (rules.md, V106)." % len(kinds))
    if step == "06-strategy":
        if len(d.get("funnels") or []) < 2:
            p.append("FIX: 06-strategy.json needs data.funnels: at least two funnel shapes (gated demo, open page then "
                     "request, self-serve trial) balanced side by side (rules.md, V108).")
        aud = (d.get("audience") or {}).get("role") if isinstance(d.get("audience"), dict) else d.get("audience")
        try:
            m = json.load(open(os.path.join(run, "04-market.json"), encoding="utf-8")).get("data") or {}
            heard = roles(json.dumps(m.get("buyer_language") or m.get("audiences") or ""))
        except (OSError, ValueError):
            heard = None
        if aud and heard is not None and not (roles(aud) & heard):
            p.append("FIX: 06-strategy.json targets %r, but the research has no buyer voice for that role: the "
                     "coordinator starts a narrow market-researcher pass (rules.md, V107)." % str(aud)[:60])
    if step == "07-copy":
        try:
            want = [str(x) for x in (json.load(open(os.path.join(run, "06-strategy.json"), encoding="utf-8"))
                                     .get("data") or {}).get("copy_pieces") or []]
        except (OSError, ValueError):
            want = []
        have = {str(x.get("id")) for x in ((d.get("copy") or {}).get("pieces") or []) if isinstance(x, dict)}
        for w in want:
            if w not in have:
                p.append("FIX: 07-copy.json: %r is not a drafted piece: draft it, with [NEED: …] where a fact is "
                         "missing (rules.md, V110)." % w)
    if step == "08-media-plan":
        for x in d.get("input_checks") or []:
            if isinstance(x, dict) and str(x.get("result")).lower() in ("fail", "failed") and not x.get("resourced"):
                p.append("FIX: 08-media-plan.json input check %r failed and needs a 'resourced' value and a new "
                         "simulation (rules.md, V114)." % x.get("assumption"))
    return p


QUESTIONS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "reference", "questions.json")
OVER_TARGET = 1.5  # V131: a channel over 1.5x the target per result is flagged at checkpoint 2 (design choice)


def setup_problems(st):
    """V121: every Setup question in questions.json is in state.json setup_answers before checkpoint 1 (a topic the
    arguments settled is recorded with "(from the arguments)"); the lead question only where its goal applies."""
    goal = (st.get("setup") or {}).get("goal")
    want = [x["topic"] for s in json.load(open(QUESTIONS, encoding="utf-8"))["setup"] for x in s
            if x.get("topic") and not (x.get("only") and x["only"] != goal and not (notes_run(st) and x.get("also_when_metric")
                                                                                   and mqls_chosen(st)))
            and not (x["topic"] == "campaign focus" and version(st.get("plugin_version")) < WIDE_FROM)]  # V144 from dev.11
    have = {a.get("topic") for a in st.get("setup_answers") or [] if isinstance(a, dict) and str(a.get("answer") or "").strip()}
    miss = [w for i, w in enumerate(want) if w not in have and w not in want[:i]]
    p = ["FIX: Setup did not record %s in setup_answers: ask %s word for word from questions.json (a topic the "
         "arguments settled: answer '<value> (from the arguments)') before checkpoint 1 (rules.md, V121)."
         % (", ".join(miss), "it" if len(miss) == 1 else "them")] if miss else []
    return p + share_of_voice_problems(st)


def mqls_chosen(st):
    """V174: the owner chose MQLs (or cost per MQL) as a key metric."""
    return any(re.search(r"\bMQLs?\b", str(m.get("name") if isinstance(m, dict) else m), re.I)
               for m in ((st.get("setup") or {}).get("metrics") or []) if not isinstance((st.get("setup") or {}).get("metrics"), str))


def pr_run(st):
    """V171: an Awareness objective, or a PR focus or style (e.g. "PR led")."""
    s = st.get("setup") or {}
    return s.get("goal") == "awareness" or bool(re.search(r"\bPR\b|press|earned media",
                                                         "%s %s" % (s.get("campaign_focus") or "", s.get("campaign_style") or "")))


def share_of_voice_problems(st):
    """V171: an awareness or PR run offers share of voice as a key metric by default (estimated): it is in
    setup.metrics, or the key metrics answer says the owner dropped it."""
    if not notes_run(st) or not pr_run(st):
        return []
    s = st.get("setup") or {}
    named = any("share of voice" in str(m.get("name") if isinstance(m, dict) else m).lower() for m in s.get("metrics") or [])
    said = any(a.get("topic") == "key metrics" and "share of voice" in str(a.get("answer")).lower()
               for a in st.get("setup_answers") or [] if isinstance(a, dict))
    if named or said or s.get("metrics") == "research":
        return []
    return ["FIX: Setup did not offer share of voice: an awareness or PR run has it in \"Use these\" by default, "
            "estimated (setup.metrics, simulated: false; rules-setup.md, V171)."]


PAID_LINE = re.compile(r"Paid result, .*?\(option ([^)]+)\): about ([\d,]+) MQLs at P50")


def paid_result_problems(run, st):
    """V132 (E7, V99): checkpoint 3 shows the chosen option's paid MQL P50 for the window (cl-checkpoint's 'Paid result'
    line), and it is the chosen paid P50 in 08-simulation.json."""
    if (st.get("setup") or {}).get("goal") != "growth" or not os.path.exists(os.path.join(run, "08-simulation.json")):
        return []
    shows = ((st.get("checkpoints") or {}).get("3") or {}).get("showings") or []
    if not shows:
        return []
    try:
        opts = (json.load(open(os.path.join(run, "08-simulation.json"), encoding="utf-8")).get("data") or {}).get("options") or []
    except (OSError, ValueError):
        return []
    chosen = next((o for o in opts if isinstance(o, dict) and o.get("chosen")), None)
    sim = (((chosen or {}).get("results") or {}).get("mql") or {}).get("p50")
    if sim is None:
        return []
    m = next((PAID_LINE.search(str(x)) for x in shows[-1].get("summary") or [] if PAID_LINE.search(str(x))), None)
    if not m:
        return ["FIX: checkpoint 3 showed no paid result line for the window: paste `cl-checkpoint <run> 3`'s lines as "
                "printed, never reworded (rules.md, V99, V132, V156)."]
    shown = int(m.group(2).replace(",", ""))
    if m.group(1) != chosen.get("id") or abs(shown - sim) > 1:
        return ["FIX: checkpoint 3 showed about %d MQLs at P50 (option %s), but 08-simulation.json has %s for the chosen "
                "option %s: show the new paid result again (`cl-checkpoint <run> 3`) before the simulation (rules.md, V99, V132)."
                % (shown, m.group(1), sim, chosen.get("id"))]
    return []


def slim_problems(run, step, doc, st):
    """V125-V132 for runs from SLIM_FROM on: the MQL proposal (E2), channels over target (E3), the copy's shape (S7),
    the paid result at checkpoint 3 (E7)."""
    d, p = doc.get("data") or {}, []
    goal = (st.get("setup") or {}).get("goal")
    if step == "04-market" and goal == "growth" and any(
            a.get("topic") == "lead" and "research" in str(a.get("answer")).lower()
            for a in st.get("setup_answers") or [] if isinstance(a, dict)):
        prop = d.get("mql_proposal")
        if not (isinstance(prop, dict) and str(prop.get("definition") or "").strip()):
            p.append("FIX: 04-market.json needs data.mql_proposal {definition, why, based_on}: Setup left what counts as "
                     "an MQL to research, and checkpoint 1 shows it to approve (rules.md, V112, V125).")
    if step == "06-strategy":
        b = d.get("balance") if isinstance(d.get("balance"), dict) else {}
        try:
            out = json.load(open(os.path.join(run, str(b.get("source") or "")), encoding="utf-8"))
        except (OSError, ValueError):
            out = {}
        target = b.get("target") or out.get("target_set") or out.get("target")
        for part in ((out.get("pick") or {}).get("parts") or []) if isinstance(target, (int, float)) and target > 0 else []:
            n = part.get("results_p50")
            if isinstance(n, (int, float)) and n > 0 and part.get("budget"):
                cpr = float(part["budget"]) / n
                if cpr > OVER_TARGET * target:
                    p.append("FIX: 06-strategy.json: %s costs about %d per result at P50 at its share, over %.1f times the "
                             "target %d: drop it or keep it as a probe (rules.md, V98, V131)."
                             % (part.get("channel") or part.get("part"), round(cpr), OVER_TARGET, round(target)))
    if step == "07-copy":
        for piece in ((d.get("copy") or {}).get("pieces") or []):
            if not isinstance(piece, dict) or piece.get("group") == "seo":
                continue
            fields = [f for f in piece.get("fields") or [] if isinstance(f, dict)]
            lines = lambda f: len(str(f.get("main") or "").strip().split("\n")) if str(f.get("main") or "").strip() else 0
            if piece.get("id") == "landing":
                big = len(fields) > 5 or any(lines(f) > 2 for f in fields if not re.search(r"(?i)form", str(f.get("label"))))
            else:
                body = [f for f in fields if re.search(r"(?i)body|text|description", str(f.get("label")))]
                big = len(fields) > 4 or any(lines(f) > 2 for f in body)
            if big:
                p.append("FIX: 07-copy.json piece %r is longer than a mock-up: a headline, one alternate, at most 2 body "
                         "lines and a call to action (the landing page: 5 fields) (rules.md, V127)." % piece.get("id"))
    if step == "08-simulation":
        p += paid_result_problems(run, st)
    return p


WIDE_FROM = (1, 2, 0, 11)  # V141-V143: the 1.2.0 release fixes from the Harvey run, runs from 1.2.0-dev.11 on
KINDS = ("search", "social", "video", "community", "review-site", "podcast", "newsletter", "event")
KIND_ALIAS = {"communities": "community", "forum": "community", "forums": "community", "reviews": "review-site",
              "events": "event", "trade-show": "event", "conference": "event", "webinar": "event"}
WIDE = 3.0  # V142: an unknown range's high is at least 3 times its low (design choice)
MOVED = 0.10  # V143: a result or cost per result that moves more than 10% from checkpoint 2 needs a why (design choice)
SOURCE_ID = re.compile(r"\bS\d+\b|\b\d{2}[a-z]?-F\d+\b|https?://|\bP\d+\b|inputs\.md|benchmarks/|connections|observed")  # = plan_draft's


def kind(t):
    t = str(t or "").lower().strip().replace(" ", "-").replace("_", "-")
    t = KIND_ALIAS.get(t, t)
    return t[:-1] if t.endswith("s") and t[:-1] in KINDS else t


def kinds_problems(d, name):
    """V141: the channels pass scores every kind of channel for the audience in its one pass (no 'look wider' pass)."""
    have = {kind(c.get("type") or c.get("kind")) for c in d.get("channels") or [] if isinstance(c, dict)}
    miss = [k for k in KINDS if k not in have]
    return ["FIX: %s scores no %s channel: score every kind in this pass (search, social, video, community, "
            "review-site, podcast, newsletter, event); thin data lowers the confidence, never the fit, and a kind with "
            "no audience is a row with fit 1 and why (rules.md, V141)." % (name, ", ".join(miss))] if miss else []


WRITE_FIXES = True  # code's own fixes (V177 widening, V186 join) write to the run; a dashboard build turns this off


def join_market(run):
    """V186: copy raw/04-market-channels.json's data keys into 04-market.json's data and its findings into
    04-market.evidence.json (new ids only), unchanged. Returns what was joined, or None."""
    try:
        part = _load(run, "raw", "04-market-channels.json")
        main_p = os.path.join(run, "04-market.json")
        main = json.load(open(main_p, encoding="utf-8"))
    except (OSError, ValueError):
        return None
    pd = part.get("data") if isinstance(part.get("data"), dict) else {}
    if not pd or not isinstance(main, dict) or not WRITE_FIXES:
        return None
    main.setdefault("data", {}).update(pd)
    with open(main_p, "w", encoding="utf-8") as fh:
        json.dump(main, fh, indent=1, ensure_ascii=False)
    added = 0
    ev_p = os.path.join(run, "04-market.evidence.json")
    if part.get("findings") and os.path.exists(ev_p):
        try:
            ev = json.load(open(ev_p, encoding="utf-8"))
            have = {f.get("id") for f in ev.get("findings") or [] if isinstance(f, dict)}
            new = [f for f in part["findings"] if isinstance(f, dict) and f.get("id") not in have]
            if new:
                ev.setdefault("findings", []).extend(new)
                added = len(new)
                with open(ev_p, "w", encoding="utf-8") as fh:
                    json.dump(ev, fh, indent=1, ensure_ascii=False)
        except (OSError, ValueError):
            pass
    return "%s; %d finding%s" % (", ".join(sorted(pd)), added, "" if added == 1 else "s")


def unknown_problems(cfg, name, path=None):
    """V142: a forecast input with no source is never a typed default: source 'unknown: <what is missing>', a range at
    least WIDE times wide, and the paid part that carries it runs as a probe ("probe": true). V177: a narrower unknown
    range is widened here, around its middle, and labelled; the file at `path` is written back. Never a stop."""
    p, widened = [], []

    def walk(x, path, part):
        if isinstance(x, dict):
            part = (path, x) if "budget" in x and ("channel" in x or "part" in x) else part
            for k, v in x.items():
                if k == "assumptions" and isinstance(v, dict):
                    for a, spec in v.items():
                        if isinstance(spec, dict) and ("low" in spec or "value" in spec):
                            check(path + ".assumptions." + a, spec, part)
                else:
                    walk(v, path + "." + k, part)
        elif isinstance(x, list):
            for i, v in enumerate(x):
                walk(v, "%s[%d]" % (path, i), part)

    def check(where, spec, part):
        src = str(spec.get("source") or "")
        if SOURCE_ID.search(src) or src.startswith("benchmark default"):  # V190: a labelled planning default is sourced
            return
        where = where.lstrip(".")
        if not src.lower().startswith("unknown"):
            p.append("FIX: %s %s has no source (%r): mark it 'unknown: <what is missing>', never a typed default "
                     "(rules.md, V142)." % (name, where, src[:50]))
            return
        lo, hi = (spec.get("value"), spec.get("value")) if "value" in spec else (spec.get("low"), spec.get("high"))
        if isinstance(lo, (int, float)) and isinstance(hi, (int, float)) and lo > 0 and hi < WIDE * lo:
            mid = (lo * hi) ** 0.5  # the geometric middle: the widened range keeps its centre on a log scale
            nlo, nhi = mid / WIDE ** 0.5, mid * WIDE ** 0.5
            if hi <= 1 < nhi:  # a rate never goes past 100%
                nlo, nhi = min(nlo, 1.0 / WIDE), 1.0
            if isinstance(lo, int) and isinstance(hi, int) and nlo >= 10:
                nlo, nhi = int(round(nlo)), int(round(nhi))
            spec.pop("value", None)
            spec.update(low=nlo, high=nhi, typed=[lo, hi])
            spec["source"] = src + " (range widened by code to %gx around its middle, was %g-%g; V177)" % (WIDE, lo, hi)
            widened.append(where)
        if part and not part[1].get("probe"):
            p.append("FIX: %s %s has an unknown input (%s): set \"probe\": true on it, so it runs as a probe "
                     "(rules.md, V142)." % (name, part[0].lstrip("."), where.rsplit(".", 1)[-1]))

    walk(cfg, "", None)
    if widened and path and WRITE_FIXES:
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(cfg, fh, indent=1, ensure_ascii=False)
    return p


def mixed_bases(cfg, name):
    """V191: one option never mixes lead bases (platform-counted vs CRM-counted); a soft flag names it, never a stop."""
    out = []
    for o in (cfg or {}).get("options") or []:
        text = json.dumps(o).lower()
        if "platform-counted" in text and "crm-counted" in text:
            out.append("flag: %s option %s mixes platform-counted and CRM-counted leads: plan each part on one basis "
                       "(rules-plan.md, V191)." % (name, o.get("id")))
    return out


def moved(run, goal=None):
    """V143: (what, at checkpoint 2, now) for the chosen plan's budget, result and cost per result that moved more than
    MOVED between the balance picked at checkpoint 2 (raw/08-sim-input.json drafted_from) and the media plan's
    simulation (raw/08-sim-output.json)."""
    cfg = _load(run, "raw", "08-sim-input.json")
    pick = _load(run, cfg["drafted_from"]).get("pick") if cfg.get("drafted_from") else None
    out = _load(run, "raw", "08-sim-output.json")
    if not pick or not out.get("options"):
        return []
    metric, vol = ("cost_per_mql", "mql") if goal != "awareness" else ("cost_per_new_visitor", "new_visitors")
    o = next((x for x in out["options"] if not re.search(r"-(lean|stretch)$", str(x.get("id")))), None)
    paid = ((o or {}).get("parts") or {}).get("paid") if (o or {}).get("kind") == "mixed" else o
    res = (paid or {}).get("results") or {}
    c = next((x for x in cfg.get("options") or [] if x.get("id") == (o or {}).get("id")), {})
    parts = (c.get("paid") or c).get("mix") or [c.get("paid") or c]
    budget = sum(float(x.get("budget") or 0) for x in parts if isinstance(x, dict))
    rows = [("budget", pick.get("budget"), budget or None), (vol, pick.get("volume"), (res.get(vol) or {}).get("p50")),
            (metric, pick.get("p50"), (res.get(metric) or {}).get("p50"))]
    return [(w, a, b) for w, a, b in rows
            if isinstance(a, (int, float)) and isinstance(b, (int, float)) and a and abs(b - a) / abs(a) > MOVED]


NO_DATA = re.compile(r"(?i)\bunpriced\b|\bno (?:public |known |listed |verified )?(?:price|pricing|rate card|cost|"
                     r"audience|reach|readership|traffic|media data)\b|\b(?:price|pricing|audience|reach|readership)s? "
                     r"(?:is |are )?(?:unverified|unknown|not public|missing|not found)\b")


def polarise_problems(run, step, doc, st):
    """V167-V171 for runs from 1.2.6 on (the Polarise run, 2026-12-14)."""
    d, p = doc.get("data") or {}, []
    if step == "06-strategy":
        why_nots = [("channel_mix.weighed", str(w.get("why_not") or "")) for w in ((d.get("channel_mix") or {})
                    .get("weighed") or [] if isinstance(d.get("channel_mix"), dict) else []) if isinstance(w, dict)]
        why_nots += [("channels_rejected", "%s: %s" % (r.get("channel"), r.get("why_not")) if isinstance(r, dict) else str(r))
                     for r in d.get("channels_rejected") or []]
        for where, why in why_nots:
            m = NO_DATA.search(why)
            if m:
                p.append("FIX: 06-strategy.json %s leaves a channel out for %r: missing price or audience data never "
                         "drops a channel; keep it with a labelled estimate and its basis (rules-decisions.md, V167)."
                         % (where, m.group(0)))
        blob = json.dumps(d, ensure_ascii=False).lower()
        for c in (_load(run, "04-market.json").get("data") or {}).get("channels") or []:
            if not isinstance(c, dict) or not isinstance(c.get("fit"), (int, float)) or c["fit"] < 3:
                continue
            name = str(c.get("name") or c.get("channel") or "")
            parts = [x.strip().lower() for x in re.split(r"[,;/()]| and ", name) if len(x.strip()) >= 3]
            heads = [h for h in (re.split(r"[\s.]", x)[0] for x in parts) if len(h) >= 4]  # "heise online", "Golem.de"
            if parts and not any(x in blob for x in parts + heads):
                p.append("FIX: 06-strategy.json never names %s (fit %s in 04-market.json): every relevant channel, big "
                         "outlets included, is in the plan, an option, the PR plan or channels_rejected with a reason "
                         "(rules-decisions.md, V167)." % (name, c["fit"]))
        bf = d.get("budget_flag") if isinstance(d.get("budget_flag"), dict) else {}
        locked = ((st.get("setup") or {}).get("locks") or {}).get("budget") == "fixed"
        big = d.get("bigger_option")
        if bf.get("small") and not locked and not (isinstance(big, dict) and (
                isinstance(big.get("budget"), (int, float)) and str(big.get("adds") or "").strip()
                or str(big.get("none") or "").strip())):
            p.append("FIX: 06-strategy.json flags the budget as small but shows no bigger option: add data.bigger_option "
                     "{budget, adds, why, based_on} with its cost, or {none: why more would not serve the goal}; the "
                     "budget is a guide (rules-decisions.md, V167).")
    if step == "05-brand":
        lang = str(d.get("copy_language") or "").lower()
        if not lang:
            p.append("FIX: 05-brand.json needs data.copy_language: the copy language of the run's markets (inputs "
                     "section 5), e.g. \"de\" (rules-research.md, V169).")
        elif lang != "en":
            q = brand_quotes(run, st, lang)
            if q is None:
                p.append("FIX: brand.md's proof-point table needs a \"Quote (%s)\" column: each proof point's words in "
                         "%s from the company's own page, or \"none: <why>\" (rules-research.md, V169)." % (lang, lang))
            else:
                empty = sorted((k for k, v in q.items() if not v.strip()), key=lambda k: int(k[1:]))
                if empty:
                    p.append("FIX: brand.md: %s %s no %s quote: write the words from the company's %s page, or "
                             "\"none: <why>\" (rules-research.md, V169)." % (", ".join(empty), "has" if len(empty) == 1 else "have", lang, lang))
    return p


def wide_problems(run, step, doc, st):
    """V141-V143 for runs from WIDE_FROM on."""
    d, p = doc.get("data") or {}, []
    if step == "04-market":
        p += kinds_problems(d, "04-market.json")
    if step == "06-strategy":
        src = str((d.get("balance") or {}).get("source") or "")
        for cand in (src.replace("-out.json", ".json"), src.replace(".json", "-input.json")):
            if cand != src and os.path.exists(os.path.join(run, cand)):
                p += unknown_problems(_load(run, cand), cand, os.path.join(run, cand))
                break
    if step == "06a-challenge":  # V183: widen narrow unknown ranges in each bolder option's balance input; never a stop
        import glob
        for cand in sorted(glob.glob(os.path.join(run, "raw", "06a-challenge-balance-*.json"))):
            if not cand.endswith("-out.json"):
                try:
                    unknown_problems(_load(run, os.path.relpath(cand, run)), os.path.relpath(cand, run), cand)
                except (OSError, ValueError):
                    pass
    if step == "06-strategy":
        ev = os.path.join(run, "06-strategy.evidence.json")
        text = json.dumps(doc) + (open(ev, encoding="utf-8").read() if os.path.exists(ev) else "")
        if not re.search(r"(?i)learnings|playbook", text):
            p.append("FIX: 06-strategy.json cites neither learnings.md nor the playbook: name the entries the plan "
                     "follows or avoids in decisions (rules.md, V147).")
    if step == "08-media-plan" and st.get("mode") != "organic":
        p += unknown_problems(_load(run, "raw", "08-sim-input.json"), "raw/08-sim-input.json",
                              os.path.join(run, "raw", "08-sim-input.json"))
        p += mixed_bases(_load(run, "raw", "08-sim-input.json"), "raw/08-sim-input.json")
        mv = moved(run, (st.get("setup") or {}).get("goal"))
        if mv and not str(d.get("changed_why") or "").strip():
            p.append("FIX: 08-media-plan.json: %s moved from checkpoint 2: add data.changed_why, one line on why "
                     "(rules.md, V143)." % "; ".join("%s %s -> %s" % (w, round(a), round(b)) for w, a, b in mv))
    return p


QUALITY_FROM = (1, 2, 0, 8)  # V135-V139: the Cohere replay fixes (2026-12-06), runs from 1.2.0-dev.8 on
COST_MOVE = 1.5  # V137: the larger cost per result over the smaller (design choice: "moves more than 50%")


def _load(run, *p):
    try:
        return json.load(open(os.path.join(run, *p), encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def cost_move_problems(run, d, st):
    """V137: a channel whose cost per result moves more than 50% between the strategy balance and the media plan
    simulation, with no passed or re-sourced input check for that channel."""
    cfg = _load(run, "raw", "08-sim-input.json")
    src = cfg.get("drafted_from") or ((_load(run, "06-strategy.json").get("data") or {}).get("balance") or {}).get("source")
    bal, sim = _load(run, str(src or "")), _load(run, "raw", "08-media-plan-sim.json")
    if not bal.get("pick") or not sim.get("options"):
        return []
    before = {x.get("part"): float(x["budget"]) / x["results_p50"] for x in bal["pick"].get("parts") or []
              if x.get("budget") and isinstance(x.get("results_p50"), (int, float)) and x["results_p50"] > 0}
    rec = next((o.get("id") for o in d.get("options") or [] if isinstance(o, dict) and o.get("recommended")), None)
    opt = next((o for o in sim["options"] if o.get("id") == rec), None) or \
        next((o for o in sim["options"] if not str(o.get("id")).endswith(("-lean", "-stretch"))), sim["options"][0])
    block = (opt.get("parts") or {}).get("paid") if opt.get("kind") == "mixed" else opt
    metric = "cost_per_mql" if (st.get("setup") or {}).get("goal", "growth") == "growth" else "cost_per_new_visitor"
    p = []
    for m in (block or {}).get("mix") or []:
        part = str(m.get("id")).rsplit("/", 1)[-1]
        now_ = (((m.get("results") or {}).get(metric) or {}).get("p50"))
        was = before.get(part)
        if not isinstance(now_, (int, float)) or not was or now_ <= 0:
            continue
        checked = any(isinstance(x, dict) and str(x.get("assumption") or "").startswith(part + ".") and
                      (str(x.get("result")).lower() == "pass" or x.get("resourced")) for x in d.get("input_checks") or [])
        if max(now_, was) / min(now_, was) > COST_MOVE and not checked:
            p.append("FIX: 08-media-plan.json: %s's cost per result moves from %d (strategy balance) to %d (media plan "
                     "simulation), over 50%%, with no passed input check for %s: re-source its inputs or say why in the "
                     "option's why (rules.md, V137)." % (part, round(was), round(now_), part))
    return p


def quality_problems(run, step, doc, st):
    """V136-V138 for runs from QUALITY_FROM on; every one a soft flag."""
    d, p = doc.get("data") or {}, []
    if step in ("08-media-plan", "08-simulation") and st.get("mode") != "organic" and \
            os.path.exists(os.path.join(run, "raw", "08-sim-input.json")):
        import plan_draft
        for k in plan_draft.unsourced_changes(run):
            p.append("FIX: raw/08-sim-input.json: %s was changed from the balance input with no source: run `cl-plan "
                     "<run> --keep-sourced` to keep the sourced value (rules.md, V136)." % k)
        for k in _load(run, "raw", "08-sim-input.json").get("kept_sourced") or []:
            p.append("FIX: raw/08-sim-input.json: %s kept the balance input's sourced value; the change had no "
                     "source (rules.md, V136)." % k)
    if step == "08-media-plan" and st.get("mode") != "organic":
        p += cost_move_problems(run, d, st)
    if step == "07-copy" and ((_load(run, "06-strategy.json").get("data") or {}).get("proof_points")):
        for piece in ((d.get("copy") or {}).get("pieces") or []):
            if not isinstance(piece, dict) or piece.get("group") == "seo":
                continue
            fields = [f for f in piece.get("fields") or [] if isinstance(f, dict)]
            body = any(re.search(r"(?i)body|text|description", str(f.get("label"))) and str(f.get("main") or "").strip()
                       for f in fields)
            if body and not any(TAG.search(str(f.get("main") or "")) or f.get("proof") for f in fields):
                p.append("FIX: 07-copy.json piece %r cites no proof point, though the strategy lists some: tag one that "
                         "fits, {P#} or a finding (rules.md, V138)." % piece.get("id"))
    if step == "07-copy":
        pts = (_load(run, "06-strategy.json").get("data") or {}).get("proof_points") or []
        used = set(TAG.findall(json.dumps(d.get("copy") or {}))) | {str((n or {}).get("id")) for _, _, n in proof_notes(d)}
        if len(pts) >= 2 and len(used) == 1:
            p.append("FIX: 07-copy.json uses only one proof point (%s) of the %d the strategy lists: spread them where "
                     "they fit (rules.md, V140)." % (next(iter(used)), len(pts)))
    if step == "06-strategy":
        text = json.dumps(doc)
        for f in sorted(os.listdir(run)):
            m = re.match(r"(0[1-5])-[a-z-]+\.json$", f)
            seen = r"\b%s-F\d+" % m.group(1) + (r"|\bP\d+\b" if m and m.group(1) == "05" else "") if m else ""
            if m and not re.search(seen, text):  # brand's proof points (P#) count as reading it
                p.append("FIX: 06-strategy.json cites no finding from %s: read it and use what changes a decision "
                         "(rules.md, V140)." % f)
    return p


ALLOWED_RUN_FILES = [r"state\.json", r"timing\.json", r"messages\.json", r"\d{2}[a-z]?-[a-z0-9-]+(\.evidence)?\.json",
                     r"raw/\d{2}[a-z]?-[a-z0-9-]+\.(json|csv)", r"raw/coord-[a-z0-9-]+\.json", r"raw/connections\.json",
                     r"heartbeat\.log", r"dashboard/.+"]  # V178: cl-build's output; the dashboard reads it, never stray


def stray_files(run):
    """V111: every file a run holds is on the allowed list; anything else (a .md copy, a scratch or .tmp file, a new
    file type) is flagged. Old runs (before FOCUS_FROM) are not checked."""
    out = []
    for dirpath, _, files in os.walk(run):
        for f in files:
            rel = os.path.relpath(os.path.join(dirpath, f), run).replace(os.sep, "/")
            if not any(re.fullmatch(a, rel) for a in ALLOWED_RUN_FILES):
                out.append("FIX: %s is not on the allowed list of run files (rules.md, V111)." % rel)
    return out


def split(problems, st):
    """V104: (hard, soft) for a focused run; every problem stays hard for older runs."""
    if not focus(st):
        return problems, []
    hard, soft = [], []
    for msg in problems:
        c = classify(msg)
        (hard if c["level"] == "hard" else soft).append((msg, c["plain"]) if c["level"] == "soft" else msg)
    return hard, soft


def check(run, step, need_report=False, text=None):
    """(problems, warnings) for <run>/<step>.json. need_report: a missing readable report is a problem
    (the coordinator and the dashboard build), not a warning (the write hook, where the report may come next).
    text: the content that would land, checked in place of the file (S5, before the write)."""
    problems, warnings = [], []
    path = os.path.join(run, step + ".json")
    if text is None and not os.path.exists(path):
        return ["FIX: %s.json is missing: write it (format per reference/output-format.md in the plugin)." % step], warnings
    try:
        doc = json.load(open(path, encoding="utf-8")) if text is None else json.loads(text)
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
    if goal == "awareness" and step in NO_MQL_STEPS and isinstance(doc.get("data"), dict) and not (notes_run(st) and mqls_chosen(st)):
        for where in mql_fields(doc["data"]):
            problems.append("FIX: %s.json %s: an awareness run has no MQL fields or MQL gates; remove it "
                            "(the ceiling is per new visitor or per click; say the path to MQLs in words)." % (step, where))
    if st.get("plugin_version") and isinstance(doc.get("data"), dict):  # runs from 1.1 on (older runs and the examples have none)
        if step == "07-copy":
            problems += offer_problems(doc["data"].get("offer"))
            why = ((doc["data"].get("offer") or {}) if isinstance(doc["data"].get("offer"), dict) else {}).get("gated_why")
            if version(st["plugin_version"]) >= QUALITY_FROM and isinstance(why, str) and re.search(r"\d", why):
                problems.append("FIX: 07-copy.json data.offer gated_why names numbers: say why in words; checkpoint 2 "
                                "shows the funnel numbers from code (V138).")
        if step == "07-verify":
            problems += offer_trace_problems(run, doc["data"])
            problems += constants_problems(doc["data"])
        if step == "06a-challenge":
            problems += challenge_problems(doc["data"])
        if version(st["plugin_version"]) >= CHECKS_FROM:
            problems += new_run_problems(run, step, doc, st)
        if step == "06-strategy" and version(st["plugin_version"]) >= BALANCE_FROM:
            problems += balance_problems(run, doc["data"])
        if version(st["plugin_version"]) >= LEAN_FROM:
            problems += lean_problems(run, step, doc, st)
        if focus(st):
            problems += focus_problems(run, step, doc, st, None if text is None else len(text.encode("utf-8")) / 1024.0)
        if version(st["plugin_version"]) >= SLIM_FROM:
            problems += slim_problems(run, step, doc, st)
        if version(st["plugin_version"]) >= QUALITY_FROM:
            problems += quality_problems(run, step, doc, st)
        if version(st["plugin_version"]) >= WIDE_FROM:
            problems += wide_problems(run, step, doc, st)
        if notes_run(st):
            problems += polarise_problems(run, step, doc, st)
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
    if not any(os.path.exists(p) for p in here) and not focus(st):  # V96: the page renders the report from the JSON
        msg = "the readable report %s is missing" % (rep or step + ".md")
        (problems.append("FIX: %s: write it." % msg) if need_report else warnings.append(msg))
    hard, soft = split(problems, st)  # V104: a soft flag is never a stop
    return hard, warnings + ["flag: %s\n  -> %s" % (m[5:] if m.startswith("FIX: ") else m, p) for m, p in soft]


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
    if path.replace(os.sep, "/").endswith("/raw/04-market-channels.json"):
        return channels_hook(call, path)
    m = STEP_FILE.search(path.replace(os.sep, "/"))
    if not m:
        return 0
    if call.get("hook_event_name") == "PreToolUse":
        return prewrite(call, path, m.group(1))
    problems, warnings = check(os.path.dirname(path), m.group(1))
    problems += [w for w in warnings if "KB: aim for" in w]  # V104: soft flags never send an agent back, size aside
    if problems:
        sys.stderr.write("check_step.py: %s is not valid yet. Fix it now:\n%s\n" % (m.group(1), "\n".join(problems)))
        return 2
    return 0


def channels_hook(call, path):
    """V141: the channels brief's file (full runs) is checked for every kind of channel before and after its write."""
    if not os.path.isabs(path):
        path = os.path.join(os.environ.get("CLAUDE_PROJECT_DIR") or call.get("cwd") or os.getcwd(), path)
    st = _load(os.path.dirname(os.path.dirname(path)), "state.json")
    if version(st.get("plugin_version")) < WIDE_FROM:
        return 0
    pre = call.get("hook_event_name") == "PreToolUse"
    try:
        doc = json.loads(would_land(call, path) or "{}") if pre else json.load(open(path, encoding="utf-8"))
    except (OSError, ValueError):
        return 0
    problems = kinds_problems((doc.get("data") or {}) if isinstance(doc, dict) else {}, "raw/04-market-channels.json")
    if problems:
        sys.stderr.write("check_step.py: raw/04-market-channels.json %s:\n%s\n"
                         % ("was not written. Fix this and write it again" if pre else "is not valid yet. Fix it now",
                            "\n".join(problems)))
        return 2
    return 0


def would_land(call, path):
    """The file's text after this Write, Edit or MultiEdit; None when the tool would fail anyway."""
    args = call.get("tool_input") or {}
    if call.get("tool_name") == "Write":
        return args.get("content")
    try:
        text = open(path, encoding="utf-8").read()
    except OSError:
        return None
    for e in args.get("edits") or [args]:
        old, new = e.get("old_string"), e.get("new_string")
        if not old or old not in text or new is None:
            return None
        text = text.replace(old, new) if e.get("replace_all") else text.replace(old, new, 1)
    return text


def prewrite(call, path, step):
    """S5: PreToolUse on a run's step file: the hard checks run on the content that would land, so a broken file never
    lands and is rewritten. Only hard problems deny (exit 2; a failing hook with exit 1 does not block: probe); soft flags
    pass to the checkpoint. Runs from PREWRITE_FROM on."""
    if path.endswith(".evidence.json"):
        return 0
    if not os.path.isabs(path):
        path = os.path.join(os.environ.get("CLAUDE_PROJECT_DIR") or call.get("cwd") or os.getcwd(), path)
    run = os.path.dirname(path)
    try:
        st = json.load(open(os.path.join(run, "state.json"), encoding="utf-8"))
    except (OSError, ValueError):
        return 0
    if version(st.get("plugin_version")) < PREWRITE_FROM:
        return 0
    text = would_land(call, path)
    if text is None:
        return 0
    hard = [p for p in check(run, step, text=text)[0] if not PREWRITE_SKIP.search(p)]
    if hard:
        sys.stderr.write("check_step.py: %s.json was not written. Fix these and write it again:\n%s\n" % (step, "\n".join(hard)))
        return 2
    return 0


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if argv == ["--hook"]:
        return hook(sys.stdin.read())
    done = argv[2:] == ["done"]  # V95: after a turn limit, is anything missing at all?
    argv = argv[:2] if done else argv
    if len(argv) != 2:
        print(__doc__.strip().splitlines()[2])  # the usage line
        return 2
    if argv[1] == "verify-scope":  # V40: what the next verifier round rechecks (JSON for its brief)
        print(json.dumps(verify_scope(argv[0]), ensure_ascii=False, indent=1))
        return 0
    if argv[1] == "files":  # V111: every file the run holds is on the allowed list
        out = stray_files(argv[0])
        print("\n".join(out) if out else "ok: every file is on the allowed list")
        return 0
    if argv[1] == "timing" and os.path.exists(os.path.join(argv[0], "timing.json")):  # V93: from the clock
        import timing
        return timing.cmd(argv[0], "report", [])
    if argv[1] == "timing":  # V92: minutes per step, coordinator included
        try:
            st = json.load(open(os.path.join(argv[0], "state.json"), encoding="utf-8"))
        except (OSError, ValueError) as e:
            print("FIX: state.json could not be opened (%s)." % e)
            return 1
        rows = timing_rows(st)
        for key, mins, by in rows:
            print("%-20s %6.1f min  %s" % (key, mins, by))
        print("%-20s %6.1f min" % ("total", sum(r[1] for r in rows)))
        return 0
    if argv[1] == "checkpoint":
        problems, warnings = checkpoint_problems(argv[0]), []
    else:
        problems, warnings = check(argv[0], argv[1], need_report=True)
    try:
        st = json.load(open(os.path.join(argv[0], "state.json"), encoding="utf-8"))
    except (OSError, ValueError):
        st = {}
    problems, soft = split(problems, st)  # checkpoint text; a step's own check already split them
    for w in warnings:
        print(w if w.startswith("flag: ") else "warning: " + w)  # V104, V113: a flag, with one plain line
    for msg, plain in soft:
        print("flag: %s\n  -> %s" % (msg[5:] if msg.startswith("FIX: ") else msg, plain))
    if problems:
        print("\n".join(problems))
        return 1
    if done:
        print("done: %s passes its check; no retry needed (rules.md, V95)." % argv[1])
        return 0
    print("ok: %s" % ("checkpoint text" if argv[1] == "checkpoint" else argv[1] + ".json"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
