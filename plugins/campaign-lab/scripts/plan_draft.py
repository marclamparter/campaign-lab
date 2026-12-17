#!/usr/bin/env python3
"""Draft the simulation input from the strategy's balance (S3; rules.md V88): the media planner edits it, not types it.

Usage:  cl-plan <run> [--from raw/<balance output>.json] [--out raw/08-sim-input.json] [--force]
        cl-plan <run> --keep-sourced     (V136: the media planner's last command before its final simulation)

The balance output is 06-strategy.json data.balance.source (or --from: the challenger balance the user picked at
checkpoint 2); its input sits beside it (raw/06-strategy-balance-input.json for raw/06-strategy-balance.json,
raw/06a-challenge-balance-2.json for raw/06a-challenge-balance-2-out.json). The draft has three options from the
balance's pick: lean (80% of the budget), the pick, and stretch (125%, each channel held at its researched capacity),
the ceiling at the balance's target. The planner still owns the file: costs, capacity, stop rules, learning budgets and
the sources of the top 3 inputs are its edits (V88, V89, V114). An existing file is never overwritten without --force.

--keep-sourced (V136): an assumption the planner changed from the balance input without a source (its new source is
empty or an 'assumption' label, and no input check passed or re-sourced it) goes back to the balance input's value,
which carries the strategy's source; each is a soft flag (raw/08-sim-input.json "kept_sourced"), and the run goes on.
cl-simfiles applies it again before the final simulation, so it can't be skipped.
"""
import argparse
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import simulate  # noqa: E402

LEVELS = (("lean", 0.8, "Lean, 80% of the balanced split"), ("", 1.0, "Balanced split"),
          ("stretch", 1.25, "Stretch, 125% of the balanced split"))  # design choice (handover S3)


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def balance_input_of(run, src):
    for cand in (src.replace("-out.json", ".json"), src.replace(".json", "-input.json")):
        if cand != src and os.path.exists(os.path.join(run, cand)):
            return cand
    raise SystemExit("cl-plan: no balance input beside %s (looked for -input.json and without -out)" % src)


def draft(run, src=None):
    if not src:
        st = json.load(open(os.path.join(run, "06-strategy.json"), encoding="utf-8"))
        src = ((st.get("data") or {}).get("balance") or {}).get("source")
        if not src:
            raise SystemExit("cl-plan: 06-strategy.json has no data.balance.source; give --from raw/<balance output>.json")
    if os.path.exists(src) and not os.path.exists(os.path.join(run, src)):  # given from the project folder (runs/<run>/raw/...)
        src = os.path.relpath(os.path.abspath(src), os.path.abspath(run))
    out, raw = load(os.path.join(run, src)), load(os.path.join(run, balance_input_of(run, src)))
    b = raw.get("balance") or {}
    opt = next((o for o in raw["options"] if o.get("id") == b.get("option")), raw["options"][0])
    pick = out["pick"]
    base_shares, base_total, base_days = simulate._plan_of(opt)
    shares = {x["part"]: float(x["share"]) for x in pick["parts"]}
    day_f = float(pick["days"]) / base_days if base_days else 1.0
    cfg = {k: v for k, v in raw.items() if k not in ("balance", "options")}
    if out.get("target_set"):
        cfg["ceiling"] = dict(cfg.get("ceiling") or {}, **{out["metric"]: out["target_set"]})
    flags, options = [], []
    for suffix, f, label in LEVELS:
        o = simulate._shape(opt, shares, day_f, float(pick["budget"]) / base_total * f)
        o["id"] = "%s-%s" % (opt["id"], suffix) if suffix else opt["id"]
        o["label"] = label
        for i, p in enumerate(simulate._paid_parts(o)[1]):
            p["budget"] = round(float(p["budget"]))
            cap = (b.get("capacity") or {}).get(simulate._part_id(p, i))
            if isinstance(cap, dict) and cap.get("spend") is not None:
                most = simulate.lever(cap["spend"], "capacity") * int(p["days"]) / float(
                    simulate.lever(cap.get("days"), "capacity days", "high") or base_days)
                if p["budget"] > most + 0.5:
                    flags.append("%s %s: %s held at its capacity %d" % (o["id"], simulate._part_id(p, i), p["budget"], most))
                    p["budget"] = int(most)
        paid = simulate._paid_parts(o)[0]
        if paid.get("mix") and "budget" in paid:
            paid["budget"] = sum(p["budget"] for p in paid["mix"])
        options.append(o)
    cfg["options"] = options
    _label_unsourced(cfg["options"], "unknown (carried without a source from %s)" % balance_input_of(run, src))
    _unknown_wide(cfg)
    cfg["drafted_by"] = "cl-plan from %s (S3): the media planner edits and owns this file (V88)" % src
    cfg["drafted_from"] = src
    return cfg, flags


def _label_unsourced(node, label):
    """Q2/V104: a number the strategy's balance input carried without a source is labelled an assumption, not a stop."""
    if isinstance(node, dict):
        if ("low" in node or "value" in node) and "source" not in node and all(
                isinstance(node.get(k), (int, float)) for k in ("low", "high", "value") if k in node):
            node["source"] = label
        for v in node.values():
            _label_unsourced(v, label)
    elif isinstance(node, list):
        for v in node:
            _label_unsourced(v, label)


WIDE = 3.0  # V142: = check_step.WIDE


def _unknown_wide(node, part=None):
    """V142: an input with source 'unknown…' gets a range at least WIDE times wide around its middle (a rate stays at
    most 1), and the paid part that carries it runs as a probe."""
    if isinstance(node, list):
        for v in node:
            _unknown_wide(v, part)
        return
    if not isinstance(node, dict):
        return
    part = node if "budget" in node and ("channel" in node or "part" in node) else part
    for k, v in list(node.items()):  # "probe" may be added to this node
        if k != "assumptions" or not isinstance(v, dict):
            _unknown_wide(v, part)
            continue
        for spec in v.values():
            if not (isinstance(spec, dict) and str(spec.get("source") or "").lower().startswith("unknown")):
                continue
            lo, hi = (spec.pop("value"),) * 2 if "value" in spec else (spec.get("low"), spec.get("high"))
            if isinstance(lo, (int, float)) and isinstance(hi, (int, float)) and lo > 0 and hi < WIDE * lo:
                mid = (lo * hi) ** 0.5
                hi = mid * WIDE ** 0.5
                if lo <= 1 and hi > 1:  # a rate
                    hi = 1.0
                spec["low"], spec["high"] = int(hi / WIDE * 1e6) / 1e6, round(hi, 6)  # low rounded down: stays WIDE wide
                if spec.get("type") == "fixed":
                    spec.pop("type")
            if part is not None:
                part["probe"] = True


SOURCE_ID = re.compile(r"\bS\d+\b|\b\d{2}[a-z]?-F\d+\b|https?://|\bP\d+\b|inputs\.md|benchmarks/|connections|observed")


def _span(spec):
    if not isinstance(spec, dict):
        return None
    lo, hi = (spec.get("value"), spec.get("value")) if "value" in spec else (spec.get("low"), spec.get("high"))
    return (float(lo), float(hi)) if isinstance(lo, (int, float)) and isinstance(hi, (int, float)) else None


def _checked(d, name):
    """An input check passed or re-sourced this input (part.assumption or the bare assumption name)."""
    return any(isinstance(x, dict) and str(x.get("assumption")) in (name, name.split(".", 1)[-1])
               and (str(x.get("result")).lower() == "pass" or x.get("resourced")) for x in d.get("input_checks") or [])


def _sourced(spec):
    src = str((spec or {}).get("source") or "").strip()
    return bool(src) and not src.lower().startswith(("assumption", "missing")) and \
        (bool(SOURCE_ID.search(src)) or src.startswith("benchmark default"))  # V190: a labelled planning default


def unsourced_changes(run, fix=False):
    """V136: ["<option>/<part>.<assumption>"] changed from the balance input with no source; fix=True puts the balance
    input's value back and records the names in raw/08-sim-input.json "kept_sourced"."""
    path = os.path.join(run, "raw", "08-sim-input.json")
    cfg = load(path)
    src = cfg.get("drafted_from") or (re.search(r"cl-plan from (\S+)", str(cfg.get("drafted_by") or "")) or [None, None])[1]
    try:
        if not src:
            src = load(os.path.join(run, "06-strategy.json"))["data"]["balance"]["source"]
        raw = load(os.path.join(run, balance_input_of(run, src)))
    except (OSError, ValueError, KeyError, TypeError, SystemExit):
        return []
    try:
        mp = load(os.path.join(run, "08-media-plan.json")).get("data") or {}
    except (OSError, ValueError):
        mp = {}
    b = raw.get("balance") or {}
    base = next((o for o in raw.get("options") or [] if o.get("id") == b.get("option")), (raw.get("options") or [None])[0])
    before = {simulate._part_id(p, i): p.get("assumptions") or {} for i, p in enumerate(simulate._paid_parts(base or {})[1])}
    before["assumptions"] = raw.get("assumptions") or {}  # the shared ones
    out = []
    blocks = [("assumptions", cfg.get("assumptions") or {}, "")]
    for o in cfg.get("options") or []:
        blocks += [(simulate._part_id(p, i), p.get("assumptions") or {}, o.get("id"))
                   for i, p in enumerate(simulate._paid_parts(o)[1])]
    for part, have, oid in blocks:
        for name, spec in list(have.items()):
            old = (before.get(part) or {}).get(name)
            a, o = _span(spec), _span(old)
            if a is None or o is None or all(abs(x - y) <= 1e-9 * max(1.0, abs(y)) for x, y in zip(a, o)):
                continue
            key = "%s.%s" % (part, name)
            if _sourced(spec) or _checked(mp, key) or str(spec.get("source") or "").lower().startswith("unknown"):
                continue  # V142: an unknown input is widened by code, not a typed change
            out.append("%s/%s" % (oid, key) if oid else key)
            if fix:
                have[name] = json.loads(json.dumps(old))
    if fix and out:
        cfg["kept_sourced"] = sorted(set(cfg.get("kept_sourced") or []) | set(out))
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(cfg, fh, indent=1, ensure_ascii=False)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="Draft raw/08-sim-input.json from the strategy's balance (S3).")
    ap.add_argument("run")
    ap.add_argument("--from", dest="src", help="the balance output to start from (default 06-strategy.json data.balance.source)")
    ap.add_argument("--out", default=os.path.join("raw", "08-sim-input.json"))
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--keep-sourced", action="store_true",
                    help="put back the balance input's value of every changed input with no source (V136)")
    a = ap.parse_args(argv)
    if a.keep_sourced:
        kept = unsourced_changes(a.run, fix=True)
        for k in kept:
            print("flag: %s changed with no source: kept the balance input's sourced value (rules.md, V136)" % k)
        print("ok: every changed input has a source" if not kept else "written: raw/08-sim-input.json (%d kept)" % len(kept))
        return 0
    path = os.path.join(a.run, a.out)
    if os.path.exists(path) and not a.force:
        raise SystemExit("cl-plan: %s exists (the planner's file); --force to replace it" % a.out)
    cfg, flags = draft(a.run, a.src)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(cfg, fh, indent=1, ensure_ascii=False)
    try:
        simulate.load_input(path)
    except simulate.InputError as e:
        print("flag: the draft does not run yet: %s" % e)
    cur = cfg.get("currency", "EUR")
    for o in cfg["options"]:
        print("%s: %s" % (o["id"], " / ".join("%s %s" % (simulate._part_id(p, i), simulate.money(p["budget"], cur))
                                            for i, p in enumerate(simulate._paid_parts(o)[1]))))
    for f in flags:
        print("flag: " + f)
    print("written: %s (edit costs, stop rules, learning budgets, top-3 sources; V88, V89)" % a.out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
