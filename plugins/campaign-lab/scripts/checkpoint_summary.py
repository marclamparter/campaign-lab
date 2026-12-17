#!/usr/bin/env python3
"""The checkpoint summary lines, built from the step files and timing.json (S6): the coordinator pastes them.

Usage:  cl-checkpoint <run> <1|2|3>

1  the research facts (each research step's headline and status), the campaign type's key metrics, the MQL proposal
   (04-market data.mql_proposal) when research was to decide it, machine time against the target, the files.
2  one line per option: the plan's balance, each challenger option's balance and the other funnels: channel mix,
   budget and days, P50 cost per result, the 70% level and the chance, and the volume; the challenger's verdict.
3  the paid result for the window first (V99, E7), organic on its own line ("12-month forecast, not confirmed"),
   one line per budget option, the copy's code-check flags and the verifier's verdict.
"""
import re
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import simulate  # noqa: E402
import timing  # noqa: E402

RESEARCH = (("01-competitors", "Competitors"), ("02-content", "Content"), ("03-ads", "Ads"), ("04-market", "Market"),
            ("05-brand", "Brand"))


ESTIMATED = re.compile(r"(?i)share of voice|\bMQLs?\b|reach|frequency")  # V178: the dashboard estimates these (V174-V176)

def load(run, name):
    try:
        with open(os.path.join(run, name), encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return None


import run_state  # noqa: E402
CODE = {"$": "USD", "€": "EUR", "£": "GBP"}


def ctx(run):
    st = load(run, "state.json") or {}
    goal = (st.get("setup") or {}).get("goal") or "growth"
    cur = ((load(run, "raw/08-sim-input.json") or {}).get("currency") or (st.get("budget_choice") or {}).get("currency")
           or (st.get("fx") or {}).get("base") or CODE.get(run_state.symbol(st), "EUR"))
    words = ("MQLs", "MQL") if goal != "awareness" else ("new visitors", "new visitor")
    return st, goal, cur, words


def n(v):
    return "–" if v is None else "{:,}".format(int(round(v)))


def time_line(run):
    r = timing.report(run)
    if not r:
        return "Machine time: not recorded (no timing.json)"
    return "Machine time: %s of %s min (%s run)" % (n(r["machine_seconds"] / 60.0), r["target_minutes"], r["effort"])


def mix(parts, cur):
    return " + ".join("%s %s (%d%%)%s" % (x["part"], simulate.money(x["budget"], cur), round(100 * x["share"]),
                                          ", under the floor" if x.get("under_floor") else "") for x in parts)


def balance_line(name, out, cur, words):
    p = out["pick"]
    return "%s: %s · %s over %s days · P50 %s per %s, 70%% level %s, %d%% chance under %s, about %s %s" % (
        name, mix(p["parts"], cur), simulate.money(p["budget"], cur), p["days"], simulate.money(p["p50"], cur), words[1],
        simulate.money(p["target_at_70"], cur), round(100 * p["chance"]), simulate.money(out.get("target_set") or out["target"], cur),
        n(p.get("volume")), words[0])


def cp1(run, st, goal, cur, words):
    lines, files = [], []
    for step, label in RESEARCH:
        d = load(run, step + ".json")
        if d:
            files.append(step + ".json")
            lines.append("%s: %s%s" % (label, d.get("headline"), "" if d.get("status") == "complete" else " (%s)" % d.get("status")))
    ms = (st.get("setup") or {}).get("metrics") or []
    lines.append("Key metrics: " + (", ".join(m["name"] + ("" if m.get("simulated", True) else " (estimated)" if ESTIMATED.search(str(m["name"])) else " (not simulated yet)")
                                               for m in ms) or "not set at Setup"))
    prop = ((load(run, "04-market.json") or {}).get("data") or {}).get("mql_proposal")
    if isinstance(prop, dict):
        lines.append("MQL proposal to approve: %s (%s)" % (prop.get("definition"), prop.get("why")))
    elif goal == "growth" and any(a.get("topic") == "lead" and "research" in str(a.get("answer")).lower()
                                  for a in st.get("setup_answers") or []):
        lines.append("MQL definition: research was to decide, and 04-market has no proposal yet")
    return lines, files


def cp2(run, st, goal, cur, words):
    lines, files = [], ["06-strategy.json"]
    sd = (load(run, "06-strategy.json") or {}).get("data") or {}
    src = (sd.get("balance") or {}).get("source")
    plan = load(run, src) if src else None
    gating = sd.get("offer_gating") or {}
    if plan:
        lines.append(balance_line("Plan (%s)" % ("gated" if gating.get("gated") else "open" if gating else "funnel as planned"),
                                  plan, cur, words))
    ch = (load(run, "06a-challenge.json") or {}).get("data")
    if ch:
        files.append("06a-challenge.json")
        for o in ch.get("options") or []:
            out = load(run, str(o.get("balance_input", "")).replace(".json", "-out.json"))
            name = "%s, %s (changes %s)" % (o.get("id"), o.get("name"), ", ".join(o.get("changes") or []))
            lines.append(balance_line(name, out, cur, words) if out and out.get("pick") else name + ": no balance run yet")
        lines.append("Challenger: %s, %d contradictions" % (ch.get("verdict"), len(ch.get("contradictions") or [])))
    for f in sd.get("funnels") or []:
        if f.get("source") != src and f.get("volume"):
            lines.append("Funnel %s (%s, %s): %d%% chance, about %s %s, P50 %s per %s" % (
                f.get("shape"), f.get("offer"), f.get("status"), round(100 * (f.get("chance") or 0)), n(f.get("volume")),
                words[0], simulate.money(f.get("cost_per_result_p50") or 0, cur), words[1]))
    return lines, files


def sim_output(run):
    """The simulation of raw/08-sim-input.json: a saved output newer than the input, else a fresh run."""
    inp = os.path.join(run, "raw", "08-sim-input.json")
    for name in ("08-sim-output.json", "08-media-plan-sim.json"):
        f = os.path.join(run, "raw", name)
        if os.path.exists(f) and os.path.getmtime(f) >= os.path.getmtime(inp):
            return load(run, os.path.join("raw", name))
    return simulate.run(inp, runs=simulate.DEFAULT_RUNS)


def rng(b):
    return "%s (P10–P90 %s–%s)" % (n(b.get("p50")), n(b.get("p10")), n(b.get("p90")))


def cp3(run, st, goal, cur, words):
    lines, files = [], ["07-copy.json", "07-verify.json", "08-media-plan.json"]
    metric, vol = ("cost_per_mql", "mql") if goal != "awareness" else ("cost_per_new_visitor", "new_visitors")
    cfg = load(run, "raw/08-sim-input.json") or {}
    out = sim_output(run)
    mp = (load(run, "08-media-plan.json") or {}).get("data") or {}
    ids = [o["id"] for o in out["options"]]
    pick = (st.get("budget_choice") or {}).get("option") or next(
        (o.get("id") for o in mp.get("options") or [] if o.get("recommended")), ids[len(ids) // 2] if ids else None)
    rows = []
    for o in out["options"]:
        paid = (o.get("parts") or {}).get("paid") if o.get("kind") == "mixed" else o
        res, cc = (paid or {}).get("results") or {}, ((paid or {}).get("ceiling_check") or {}).get(metric) or {}
        c = next(x for x in cfg.get("options") or [] if x.get("id") == o["id"])
        parts = simulate._paid_parts(c)[1]
        days = max((int(p.get("days") or 0) for p in parts), default=0)
        chance = "" if cc.get("prob_under_ceiling") is None else ", %d%% chance under %s" % (
            round(100 * cc["prob_under_ceiling"]), simulate.money(cc.get("ceiling"), cur))
        if o["id"] == pick:
            lines.append("Paid result, %s days (option %s): about %s %s at P50 (%s–%s), %s per %s (P10–P90 %s–%s)%s" % (
                days, o["id"], n(res[vol]["p50"]), words[0], n(res[vol]["p10"]), n(res[vol]["p90"]),
                simulate.money(res[metric]["p50"], cur), words[1], simulate.money(res[metric]["p10"], cur),
                simulate.money(res[metric]["p90"], cur), chance))
            org = ((o.get("parts") or {}).get("organic") or {}).get("results") or {}
            if org.get(vol):
                lines.append("Organic: %s-month forecast, not confirmed: about %s %s at P50 (%s–%s)" % (
                    (o.get("horizon") or {}).get("organic_months"), n(org[vol]["p50"]), words[0], n(org[vol]["p10"]), n(org[vol]["p90"])))
        rows.append("Option %s%s: %s · %s over %s days · P50 %s per %s%s, about %s %s" % (
            o["id"], " (pick)" if o["id"] == pick else "",
            " + ".join("%s %s" % (simulate._part_id(p, i), simulate.money(p["budget"], cur)) for i, p in enumerate(parts)),
            simulate.money(sum(float(p["budget"]) for p in parts), cur), days, simulate.money(res[metric]["p50"], cur), words[1],
            chance, n(res[vol]["p50"]), words[0]))
    lines += rows
    import check_step
    mv = check_step.moved(run, goal)  # V143: the numbers that moved since checkpoint 2, with the media plan's one-line why
    if mv:
        fmt = lambda w, v: simulate.money(v, cur) if w in ("budget", metric) else n(v)
        lines.append("Changed since checkpoint 2: %s. Why: %s" % (
            "; ".join("%s %s → %s" % ({vol: words[0], metric: "cost per " + words[1]}.get(w, w), fmt(w, a), fmt(w, b))
                      for w, a, b in mv), mp.get("changed_why") or "not given yet"))
    up = mp.get("upside") if isinstance(mp.get("upside"), dict) else {}
    if up.get("result"):  # V183: an unverified figure is shown beside the plan, never planned on
        lines.append("Upside, unverified (not planned on): %s. Source: %s" % (up["result"], up.get("source") or "not given"))
    probes = [simulate._part_id(p, i) for c in cfg.get("options") or [] if c.get("id") == pick
              for i, p in enumerate(simulate._paid_parts(c)[1]) if p.get("probe")]
    if probes:
        lines.append("Probes (an input is unknown, so the result is a test, not a forecast): " + ", ".join(probes))
    try:
        hard, warn = check_step.check(run, "07-copy")
        flags = [w.split("\n")[0][6:] for w in warn if w.startswith("flag: ")]
        lines.append("Copy check: %d to fix, %d flags%s" % (len(hard), len(flags), (": " + "; ".join(f[:90] for f in flags[:2])) if flags else ""))
    except Exception as e:  # the summary still prints if the check can't run
        lines.append("Copy check: could not run (%s)" % e)
    v = load(run, "07-verify.json") or {}
    if v:
        lines.append("Verifier: %s. %s" % ((v.get("data") or {}).get("verdict"), v.get("headline")))
    checks = mp.get("input_checks") or []
    if checks:
        lines.append("Source checks of the top 3 inputs: " + "; ".join("%s %s" % (c.get("assumption"), c.get("result")) for c in checks[:3]))
    return lines, files


def summary(run, cp):
    st, goal, cur, words = ctx(run)
    lines, files = {"1": cp1, "2": cp2, "3": cp3}[str(cp)](run, st, goal, cur, words)
    return lines + [time_line(run), "Files: " + ", ".join(f for f in files if os.path.exists(os.path.join(run, f)))]


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2 or argv[1] not in ("1", "2", "3"):
        print("usage: cl-checkpoint <run> <1|2|3>", file=sys.stderr)
        return 2
    print("\n".join(summary(*argv)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
