#!/usr/bin/env python3
"""Draft the simulation input from the strategy's balance (S3; rules.md V88): the media planner edits it, not types it.

Usage:  cl-plan <run> [--from raw/<balance output>.json] [--out raw/08-sim-input.json] [--force]

The balance output is 06-strategy.json data.balance.source (or --from: the challenger balance the user picked at
checkpoint 2); its input sits beside it (raw/06-strategy-balance-input.json for raw/06-strategy-balance.json,
raw/06a-challenge-balance-2.json for raw/06a-challenge-balance-2-out.json). The draft has three options from the
balance's pick: lean (80% of the budget), the pick, and stretch (125%, each channel held at its researched capacity),
the ceiling at the balance's target. The planner still owns the file: costs, capacity, stop rules, learning budgets and
the sources of the top 3 inputs are its edits (V88, V89, V114). An existing file is never overwritten without --force.
"""
import argparse
import json
import os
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
    cfg["drafted_by"] = "cl-plan from %s (S3): the media planner edits and owns this file (V88)" % src
    return cfg, flags


def main(argv=None):
    ap = argparse.ArgumentParser(description="Draft raw/08-sim-input.json from the strategy's balance (S3).")
    ap.add_argument("run")
    ap.add_argument("--from", dest="src", help="the balance output to start from (default 06-strategy.json data.balance.source)")
    ap.add_argument("--out", default=os.path.join("raw", "08-sim-input.json"))
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args(argv)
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
