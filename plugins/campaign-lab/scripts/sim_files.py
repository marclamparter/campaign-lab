#!/usr/bin/env python3
"""The simulation and monitor step files, written by code from cl-simulate (L6, rules.md V88; plain code, no AI).

Usage:  python3 scripts/sim_files.py runs/<run> --chosen <option id>      (bin: cl-simfiles)
        python3 scripts/sim_files.py runs/<run> --recommendation       (X3: draft 10-recommendation's numbers)

After the merged checkpoint 3 (copy and budget), the coordinator runs this once. It takes the media planner's
simulation input (raw/08-sim-input.json, every option it showed), runs cl-simulate's summary with and without stop
rules and the day-by-day mode for every option and part, and writes 08-simulation and 09-monitor (.json, .md,
.evidence.json) in the shape the dashboard and later steps read. The simulator and monitor agents did this before;
they only ever read cl-simulate's output, so the numbers are the same model's, now copied by code.
"""
import argparse
import datetime
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import simulate  # noqa: E402
from check_step import version  # noqa: E402
import plan_draft  # noqa: E402

FOCUS_FROM = (1, 2, 0, 4)  # V99-V100 and JSON only: runs made with plugin 1.2.0-dev.4 or later
QUALITY_FROM = (1, 2, 0, 8)  # V135-V139: the Cohere replay fixes
CODE_NUMBERS_FROM = (1, 2, 0, 7)  # E7, X3: labels from the mix, organic on its own line, the recommendation draft

RUNS = {"quick": 2000, "full": 5000}
METRIC = {"growth": "cost_per_mql", "awareness": "cost_per_new_visitor"}
RESULT_KEYS = ("spend", "impressions", "clicks", "ctr", "cpc", "leads", "cpl", "mql", "cost_per_mql", "reach",
               "frequency", "new_visitors", "cost_per_new_visitor", "total_cost", "visits", "hours_per_week")


def now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def load(*p):
    with open(os.path.join(*p), encoding="utf-8") as fh:
        return json.load(fh)


def save(obj, *p, indent=1):
    with open(os.path.join(*p), "w", encoding="utf-8") as fh:
        json.dump(obj, fh, indent=indent, ensure_ascii=False)


def write(text, *p):
    with open(os.path.join(*p), "w", encoding="utf-8") as fh:
        fh.write(text)


def money(v, cur="EUR"):
    if v is None:
        return "–"
    sym = {"EUR": "€", "USD": "$", "GBP": "£"}.get(cur, cur + " ")
    return "%s%s" % (sym, ("%.1f" % v) if abs(v) < 20 and round(v) != v else "{:,}".format(int(round(v))))


AMOUNT = re.compile(r"([A-Za-z][\w .&-]*?)\s*[$€£]\s?\d[\d,]*(?:\.\d+)?k?")


def key(t):
    return re.sub(r"[^a-z0-9]", "", str(t).lower())


def paid_parts(o):
    paid = o.get("paid") if o.get("kind") == "mixed" else o
    return (paid.get("mix") or [paid]) if isinstance(paid, dict) and (paid.get("mix") or paid.get("budget")) else []


def mix_label(label, o, cur):
    """E7: an option label that names amounts gets them from the mix, never as typed. Each 'Name $1,234' takes the
    budget of the part whose id or channel matches the name; a label whose names don't all match is rebuilt."""
    parts = paid_parts(o)
    if not AMOUNT.search(label or "") or not parts:
        return label
    by = {key(p.get(k)): p for p in parts for k in ("id", "channel") if p.get(k)}
    found = [(m, by.get(key(m.group(1).split("/")[-1].strip(" :,+")))) for m in AMOUNT.finditer(label)]
    if all(p for _, p in found):
        for m, p in reversed(found):
            name = m.group(1)
            label = label[:m.start()] + name + (" " if not name.endswith(" ") else "") + money(p["budget"], cur) + label[m.end():]
        return label
    head = label[:found[0][0].start()].rstrip(" :") or str(o.get("id"))
    return head + ": " + " / ".join("%s %s" % (p.get("id") or p.get("channel"), money(p["budget"], cur)) for p in parts)


def results_of(block):
    return {k: v for k, v in (block.get("results") or {}).items() if k in RESULT_KEYS}


def check_of(block, metric):
    return (block.get("ceiling_check") or {}).get(metric) or {}


def daily_name(oid):
    return "09-daily-%s.json" % oid.replace("/", "-")


def channels(o):
    """The option's channel set (V100): its paid channels, and its organic channel."""
    kind = o.get("kind", "paid")
    paid = o.get("paid") if kind == "mixed" else o if kind == "paid" else None
    out = {str(p.get("channel") or p.get("id")) for p in (paid.get("mix") or [paid])} if isinstance(paid, dict) else set()
    org = o if kind == "organic" else o.get("organic") if kind == "mixed" else None
    if isinstance(org, dict):
        out.add("organic:" + str(org.get("channel") or "+".join(k for k in ("accounts", "seo", "backlinks") if org.get(k))))
    return out


def differs(a, b):
    """V100: two options differ only in channel set, total budget by 20% or more, or days by 25% or more."""
    def apart(x, y, by):
        if not x or not y:
            return x != y
        return abs(x - y) / min(x, y) >= by - 1e-9
    return (a["_channels"] != b["_channels"] or apart(a.get("budget"), b.get("budget"), 0.20)
            or apart(a.get("days") or 30 * (a.get("months") or 0), b.get("days") or 30 * (b.get("months") or 0), 0.25))


SLIM_RESULTS = ("spend", "total_cost", "clicks", "leads", "cpl", "mql", "cost_per_mql", "cost_per_mql_total", "reach",
                "new_visitors", "cost_per_new_visitor", "visits")
DETAIL = "raw/08-simulation-detail.json"
MON_DETAIL = "raw/09-monitor-detail.json"


def slim(run, options, triggers, sens, metric):
    """New runs keep 08-simulation.json to about 6 KB: the full rows, every trigger and sensitivity go to raw/; the step
    file keeps the figures the page reads (the chosen option's break-even, pipeline view, triggers and sensitivity)."""
    save({"options": options, "triggers": triggers, "sensitivity": sens}, run, *DETAIL.split("/"))
    lead = (metric, "mql", "new_visitors", "spend", "total_cost")
    out = []
    for r in options:
        r = json.loads(json.dumps(r))
        if not r["chosen"]:
            for k in ("deal_breakeven", "pipeline_view", "variants"):
                r.pop(k, None)
        r["results"] = {k: v for k, v in r["results"].items() if k in SLIM_RESULTS}
        if r.get("combined"):
            r.pop("parts", None)  # the same figures as the row (paid) and organic.results
        for b in r.get("variants", []) + list((r.get("parts") or {}).values()) + [r.get("combined") or {}, r.get("organic") or {}]:
            if isinstance(b.get("results"), dict):
                b["results"] = {k: v for k, v in b["results"].items() if k in lead}
        for k in ("leading_indicators", "keywords", "month_under_ceiling"):
            (r.get("organic") or {}).pop(k, None)
        out.append(r)
    return out


def slim_monitor(run, mon):
    """New runs: each option's full stop rules and A/B test go to raw/; 09-monitor.json keeps the shares and days."""
    save({"options": mon}, run, *MON_DETAIL.split("/"))
    out = []
    for m in mon:
        ab = m.get("ab")
        out.append(dict(m, stop_rules=[{k: r.get(k) for k in ("id", "rule", "action", "share_triggered")}
                                       for r in m.get("stop_rules") or []],
                        ab=ab and {"variable": ab.get("variable"), "share_winner_called": ab.get("share_winner_called"),
                                   "day_called_p50": (ab.get("day_called") or {}).get("p50")}))
    return out


def write_sim_md(run, options, summary, sens, metric, ceiling, cur, runs, seed):
    rows = "\n".join("| %s%s | %s | %s–%s | %s | %s |" % (
        r["label"], " (chosen)" if r["chosen"] else "", money((r["results"].get(metric) or {}).get("p50"), cur),
        money((r["results"].get(metric) or {}).get("p10"), cur), money((r["results"].get(metric) or {}).get("p90"), cur),
        "–" if r["prob_under_ceiling"] is None else "%d%%" % round(100 * r["prob_under_ceiling"]),
        money(r["target_at_70"], cur)) for r in options)
    write("# 08 Simulation\n\nStep 08-simulation · written by scripts/sim_files.py from cl-simulate · %s · complete\n\n"
          "## Summary\n\n%s\n\n## Options compared\n\n| Option | P50 | P10–P90 | Chance under %s | 70%% level |\n|---|---|---|---|---|\n%s\n\n"
          "## Sensitivity\n\n%s\n\n## Sources\n\n1. cl-simulate output, raw/08-sim-output.json (%d runs, seed %d)\n"
          % (now(), "\n".join("- " + s for s in summary), money(ceiling, cur), rows,
             "\n".join("- %s (%s): swing %s" % (s["assumption"], s["option"], s["swing_p50"]) for s in sens) or "- none",
             runs, seed), run, "08-simulation.md")


def run_files(run, chosen, runs=None, seed=simulate.DEFAULT_SEED):
    st = load(run, "state.json")
    new = version(st.get("plugin_version")) >= FOCUS_FROM
    coded = version(st.get("plugin_version")) >= CODE_NUMBERS_FROM
    goal = (st.get("setup") or {}).get("goal") or load(run, "raw", "08-sim-input.json").get("goal")
    runs = runs or st.get("sim_runs") or (st.get("setup") or {}).get("sim_runs") or RUNS.get(st.get("effort"), 2000)
    rel = os.path.relpath(run, os.path.dirname(os.path.dirname(os.path.abspath(run))))
    inp = os.path.join(run, "raw", "08-sim-input.json")
    if version(st.get("plugin_version")) >= QUALITY_FROM:  # V136: no unsourced change reaches the final simulation
        for k in plan_draft.unsourced_changes(run, fix=True):
            print("flag: %s changed with no source: kept the balance input's sourced value (rules.md, V136)" % k)
    cfg = load(inp)
    if chosen not in [o.get("id") for o in cfg.get("options") or []]:
        raise SystemExit("sim_files: option %r is not in raw/08-sim-input.json" % chosen)
    metric = METRIC.get(goal, "cost_per_mql")
    out = simulate.run(inp, runs=runs, seed=seed)
    save(out, run, "raw", "08-sim-output.json")
    nostop = dict(cfg, options=[dict(o, stop_rules=[]) for o in cfg["options"]])  # the same runs without stop rules
    for o in nostop["options"]:
        for p in o.get("mix") or (o.get("paid") or {}).get("mix") or []:
            p["stop_rules"] = []
        if isinstance(o.get("paid"), dict):
            o["paid"]["stop_rules"] = []
    save(nostop, run, "raw", "08-sim-input-nostop.json")
    free = {o["id"]: o for o in simulate.run(os.path.join(run, "raw", "08-sim-input-nostop.json"), runs=runs, seed=seed)["options"]}
    daily = {}
    for o in cfg["options"]:
        kind = o.get("kind", "paid")
        paid = o.get("paid") if kind == "mixed" else o
        if kind == "organic" or not isinstance(paid, dict):
            continue
        ids = [o["id"]] + ["%s/%s" % (o["id"], p.get("id") or i + 1)
                           for i, p in enumerate(paid.get("mix") or []) if kind == "paid"]
        for oid in ids:
            d = simulate.run(inp, runs=runs, seed=seed, daily=oid)
            save(d, run, "raw", daily_name(oid))
            daily[oid] = (d["option"], "raw/" + daily_name(oid))
    mp = load(run, "08-media-plan.json")
    labels = {o.get("id"): o for o in (mp.get("data") or {}).get("options") or []}
    ceiling = (out.get("ceiling") or {}).get(metric)
    ceil_src = ((mp.get("data") or {}).get("ceiling") or {})
    options, sens, triggers, findings = [], [], [], []

    def finding(fid, text, section, quote):
        findings.append({"id": fid, "text": text, "label": "simulated",
                         "evidence": [{"source": "S1", "quote": quote, "quote_by": "none", "snippet_unverified": False}],
                         "upstream": [], "section": section})

    for o in out["options"]:
        basis = (o.get("parts") or {}).get("paid") if o.get("kind") == "mixed" else o
        cc = check_of(o, metric)  # the option's own (mixed: combined); the paid part's chance is under parts.paid
        fo = fb = free.get(o["id"]) or {}
        label = (labels.get(o["id"]) or {}).get("name") or o.get("label") or o["id"]
        if coded:
            label = mix_label(label, next(c for c in cfg["options"] if c.get("id") == o["id"]), cfg.get("currency", "EUR"))
        row = {"id": o["id"], "label": label,
               "channel": o.get("channel") or " + ".join(str(p.get("channel") or p.get("id")) for p in paid_parts(
                   next(c for c in cfg["options"] if c.get("id") == o["id"]))),  # a cl-plan option names no channel itself
               "chosen": o["id"] == chosen, "kind": o.get("kind"),
               "budget": o.get("budget") or (basis or {}).get("budget"), "days": o.get("days") or (basis or {}).get("days"),
               "can_stop": bool((basis or {}).get("stop_rules")), "results": results_of(o),
               "prob_under_ceiling": cc.get("prob_under_ceiling"), "target_at_70": cc.get("target_at_70"),
               "passes_ceiling_p50": cc.get("passes_p50"), "pipeline_view": o.get("pipeline_view"),
               "deal_breakeven": o.get("deal_breakeven"), "months": (o.get("horizon") or {}).get("organic_months") or o.get("months"),
               "variants": [{"label": "without stop rules", "results": results_of(fb or {}),
                             "prob_under_ceiling": check_of(fb or {}, metric).get("prob_under_ceiling")}]}
        if o.get("downside"):
            row["variants"].append({"label": "downside: " + str(o["downside"].get("label") or "organic downside"),
                                    "results": results_of(o["downside"]),
                                    "prob_under_ceiling": check_of(o["downside"], metric).get("prob_under_ceiling")})
        if o.get("kind") == "mixed":
            row["parts"] = {k: {"results": results_of(v), "prob_under_ceiling": check_of(v, metric).get("prob_under_ceiling")}
                            for k, v in o["parts"].items()}
            org = o["parts"]["organic"]
            row["organic"] = {k: org.get(k) for k in ("hours", "month_under_ceiling", "leading_indicators", "keywords")}
            if new:  # V99: the paid part's result is THE result; combined and organic are labelled forecasts
                pc, oc, n = check_of(basis, metric), check_of(org, metric), row["months"]
                row["combined"] = {"label": "Paid + organic combined, organic forecast over %s months, not confirmed" % n,
                                   "results": row["results"], "prob_under_ceiling": row["prob_under_ceiling"],
                                   "target_at_70": row["target_at_70"]}
                row["organic"].update(label="Organic forecast, %s months, not confirmed" % n, results=results_of(org),
                                      prob_under_ceiling=oc.get("prob_under_ceiling"), target_at_70=oc.get("target_at_70"))
                fpaid = (fb.get("parts") or {}).get("paid") or {}
                row.update(results=results_of(basis), prob_under_ceiling=pc.get("prob_under_ceiling"),
                           target_at_70=pc.get("target_at_70"), passes_ceiling_p50=pc.get("passes_p50"))
                row["variants"][0].update(results=results_of(fpaid),
                                          prob_under_ceiling=check_of(fpaid, metric).get("prob_under_ceiling"))
        row["_channels"] = channels(next(c for c in cfg["options"] if c.get("id") == o["id"]))
        options.append(row)
        for r in ((o.get("sensitivity") or {}).get("ranked") or [])[:3]:
            sens.append({"option": o["id"], "assumption": r["assumption"], "metric": (o.get("sensitivity") or {}).get("target"),
                         "spearman": r["spearman"], "swing_p50": r["swing_p50"], "p50_at_low": r["p50_at_low"],
                         "p50_at_high": r["p50_at_high"], "unit": cfg.get("currency", "EUR") if "cost" in str((o.get("sensitivity") or {}).get("target")) else "count"})
        for t in o.get("triggers") or []:
            triggers.append({"if": t.get("if") or t.get("when") or str(t), "then": t.get("then") or t.get("action") or "",
                             "_o": o["id"]})
    flags = []
    if new:  # V100: options that don't differ are one option; the chosen one (or the first) is kept
        kept = []
        for r in sorted(options, key=lambda r: not r["chosen"]):
            twin = next((k for k in kept if not differs(k, r)), None)
            if twin is None:
                kept.append(r)
                continue
            flags.append("Options %s and %s differ by less than 20%% in budget and 25%% in days, on the same channels; "
                         "showing one (%s)." % (twin["id"], r["id"], twin["id"]))
        options = [r for r in options if r in kept]
        ids = {r["id"] for r in options}
        sens = [x for x in sens if x["option"] in ids]
        triggers = [t for t in triggers if t["_o"] in ids]
    for r in options:
        r.pop("_channels")
    for t in triggers if not new else []:
        t.pop("_o")
    pick = next(r for r in options if r["chosen"])
    cur = cfg.get("currency", "EUR")
    res = pick["results"]
    main = res.get(metric) or {}
    vol_key = "mql" if goal == "growth" else "new_visitors"
    vol = res.get(vol_key) or {}
    chance = pick["prob_under_ceiling"]
    finding("08s-F1", "%s: %s per %s at P50 (%s–%s, P10–P90); about %s %s at P50."
            % (pick["label"] + ((" (paid part, %s days)" % pick.get("days") if coded else " (paid part)") if new and pick.get("combined")
                                else " (%s days)" % pick.get("days") if coded and pick.get("days") else ""),
               money(main.get("p50"), cur), "MQL" if goal == "growth" else "new visitor",
               money(main.get("p10"), cur), money(main.get("p90"), cur),
               "{:,}".format(int(round(vol["p50"]))) if coded and vol.get("p50") is not None else vol.get("p50"),
               "MQLs" if goal == "growth" else "new visitors"), "Options compared", metric)
    if chance is not None and ceiling is not None:
        finding("08s-F2", "%d%% chance to stay under %s; the 70%% level is %s."
                % (round(100 * chance), money(ceiling, cur), money(pick["target_at_70"], cur)), "Ceiling check", "prob_under_ceiling")
    for i, s in enumerate([x for x in sens if x["option"] == chosen][:3]):
        finding("08s-F%d" % (3 + i), "%s moves the P50 by %s between its low and high decile." % (s["assumption"], s["swing_p50"]),
                "Sensitivity", "sensitivity")
    ev = daily.get(chosen, (None, None))[0] or {}
    part_events = ev.get("part_events") or [dict(id=chosen, **{k: ev.get(k) for k in ("stop_rules", "fatigue", "ab")})]
    ab = next((p["ab"] for p in part_events if p.get("ab")), None)
    ab_callable = ({"answer": (ab.get("share_winner_called") or 0) >= 0.5, "needed_per_variant": ab.get("needed_per_variant"),
                    "expected_per_variant": ab.get("trials_per_variant"), "unit": ab.get("unit"),
                    "day_called_p50": (ab.get("day_called") or {}).get("p50"), "winner_called_share": ab.get("share_winner_called")}
                   if ab else {"answer": False, "needed_per_variant": None, "expected_per_variant": None, "unit": None,
                               "day_called_p50": None, "winner_called_share": None})
    data = {"runs": runs, "input": "raw/08-sim-input.json", "output": "raw/08-sim-output.json",
            "ceiling": {"metric": metric, "value": ceiling, "currency": cur, "status": ceil_src.get("status", "assumption"),
                        "source": ceil_src.get("source") or "06-strategy.json data.balance"},
            "options": options, "sensitivity": sens, "breakeven": [], "ab_callable": ab_callable, "triggers": triggers,
            "written_by": "scripts/sim_files.py (L6): cl-simulate output copied by code"}
    if new:
        every = [{("option" if k == "_o" else k): v for k, v in t.items()} for t in triggers]
        data.update(options=slim(run, options, every, sens, metric), flags=flags, detail=DETAIL,
                    sensitivity=[x for x in sens if x["option"] == chosen],
                    triggers=[{k: v for k, v in t.items() if k != "option"} for t in every if t["option"] == chosen])
    base = {"schema": "campaign-lab/step@2", "run": rel, "company": st.get("company"), "product": st.get("product"),
            "mode": st.get("mode") or "paid", "written": now(), "status": "complete", "decisions": [], "gaps": [],
            "sources": [{"id": "S1", "title": "cl-simulate output (%d runs, seed %d)" % (runs, seed), "url": None,
                         "internal": True, "published": None, "accessed": datetime.date.today().isoformat()}]}
    summary = [f["text"] for f in findings[:4]]
    org = (pick.get("organic") or {}).get("results") or {}
    if coded and (org.get(vol_key) or {}).get("p50") is not None:  # E7, V99: organic on its own line, after the paid result
        ov, om = org[vol_key], org.get(metric) or {}
        summary = summary[:1] + ["Organic: %s-month forecast, not confirmed: about %s %s at P50 (%s–%s), %s per %s."
                                 % (pick.get("months"), "{:,}".format(int(round(ov["p50"]))), "MQLs" if goal == "growth" else "new visitors",
                                    "{:,}".format(int(round(ov.get("p10") or 0))), "{:,}".format(int(round(ov.get("p90") or 0))),
                                    money(om.get("p50"), cur), "MQL" if goal == "growth" else "new visitor")] + summary[1:3]
    sim_doc = dict(base, step="08-simulation", agent="campaign-lab", inputs=["08-media-plan", "06-strategy"],
                   headline=findings[1]["text"][:140] if len(findings) > 1 else findings[0]["text"][:140],
                   **({} if new else {"report": rel + "/08-simulation.md"}),  # new runs: JSON only, the page renders it
                   evidence=rel + "/08-simulation.evidence.json", summary=summary,
                   key_findings=[{k: f[k] for k in ("id", "text", "label")} for f in findings],
                   key_numbers={metric: dict(main, type="simulated", source="raw/08-sim-output.json")}, data=data)
    save(sim_doc, run, "08-simulation.json", indent=None if new else 1)  # new runs: one line, about 6 KB
    save({"schema": "campaign-lab/evidence@1", "step": "08-simulation", "run": rel, "written": now(), "findings": findings,
          "decisions": []}, run, "08-simulation.evidence.json")
    if not new:
        write_sim_md(run, options, summary, sens, metric, ceiling, cur, runs, seed)
    # 09-monitor: the day-by-day play-out of every option, events of the chosen one first
    mon, mf, actions = [], [], []
    shown = {r["id"] for r in options}
    for oid, (rep, path) in daily.items():
        if "/" in oid or oid not in shown:
            continue
        evs = rep.get("part_events") or [dict(id=oid, **{k: rep.get(k) for k in ("stop_rules", "fatigue", "ab")})]
        acts, fat = [], []  # each {"day", "action"}; fatigue as {"day", "signal", "action"} (the page's markers)
        for p in evs:
            for r in p.get("stop_rules") or []:
                if (r.get("share_triggered") or 0) > 0:
                    day = int((r.get("trigger_day") or {}).get("p50") or 0)
                    acts.append({"day": day, "action": "Day %d (P50): %s triggers in %d%% of runs: %s (%s)."
                                 % (day, r["id"], round(100 * r["share_triggered"]), r.get("action"), p["id"])})
            for band in (p.get("fatigue") or {}).get("bands") or []:
                if band.get("day") and (band.get("share_runs") or 0) > 0:
                    day = int(band["day"]["p50"])
                    sig = "%s: CTR multiplier below %s, P50 day %d; reached in %d%% of runs" % (
                        p["id"], band.get("ctr_multiplier_below"), day, round(100 * band["share_runs"]))
                    fat.append({"day": day, "signal": sig, "action": band["meaning"]})
                    acts.append({"day": day, "action": "Day %d (P50): %s (%s)." % (day, band["meaning"], sig)})
            if p.get("ab") and (p["ab"].get("day_called") or {}).get("p50"):
                day = int(p["ab"]["day_called"]["p50"])
                acts.append({"day": day, "action": "Day %d (P50): the A/B test on %s can be called (%d%% of runs)." % (
                    day, p["ab"].get("variable"), round(100 * (p["ab"].get("share_winner_called") or 0)))})
        acts.sort(key=lambda a: a["day"])
        fat.sort(key=lambda a: a["day"])
        mon.append({"id": oid, "kind": "paid", "daily_file": path,
                    "parts_daily_files": {k: v[1] for k, v in daily.items() if k.startswith(oid + "/")},
                    "stop_rules": [r for p in evs for r in p.get("stop_rules") or []], "fatigue": fat,
                    "ab": next((p["ab"] for p in evs if p.get("ab")), None),
                    "actions": acts or [{"day": None, "action": "No stop rule, fatigue or A/B event in the simulated days."}]})
        if oid == chosen:
            actions = [a["action"] for a in acts]
    # the chosen option's findings, one of each kind, so the page's key results don't repeat one line
    cm = next(m for m in mon if m["id"] == chosen) if any(m["id"] == chosen for m in mon) else {}
    lines = [actions[0]] if actions else ["No stop rule, fatigue or A/B event in the simulated days for %s." % chosen]
    fired = sorted([r for r in cm.get("stop_rules") or [] if (r.get("share_triggered") or 0) > 0],
                   key=lambda r: -r["share_triggered"])
    if fired:
        lines.append("Stop rules: %d of %d can fire; most often %s, in %d%% of runs." % (
            len(fired), len(cm["stop_rules"]), fired[0]["id"], round(100 * fired[0]["share_triggered"])))
    if cm.get("ab"):
        a = cm["ab"]
        lines.append("A/B test on the %s: sample reached in %d%% of runs, winner called in %d%%%s." % (
            a.get("variable"), round(100 * (a.get("share_sample_reached") or 0)), round(100 * (a.get("share_winner_called") or 0)),
            ", typically by day %d" % a["day_called"]["p50"] if (a.get("day_called") or {}).get("p50") else ""))
    if cm.get("fatigue"):
        lines.append("Creative fatigue: %s from day %d." % (cm["fatigue"][0]["action"], cm["fatigue"][0]["day"]))
    last = ((daily.get(chosen) or ({}, None))[0].get("per_day") or [{}])[-1]
    vk = "new_visitors" if goal == "awareness" else "mql"
    if (last.get(vk) or {}).get("p50") is not None:
        n = lambda v: "{:,}".format(int(round(v)))
        lines.append("By day %s: about %s %s at P50 (%s–%s)." % (last.get("day"), n(last[vk]["p50"]),
                     "MQLs" if vk == "mql" else "new visitors", n(last[vk]["p10"]), n(last[vk]["p90"])))
    for i, a in enumerate(lines[:6]):
        mf.append({"id": "09-F%d" % (i + 1), "text": a, "label": "simulated",
                   "evidence": [{"source": "S1", "quote": "per_day", "quote_by": "none", "snippet_unverified": False}],
                   "upstream": ["08s-F1"], "section": "Chosen option: day by day"})
    mon_doc = dict(base, step="09-monitor", agent="campaign-lab", inputs=["08-simulation"],
                   headline=mf[0]["text"][:140], **({} if new else {"report": rel + "/09-monitor.md"}), evidence=rel + "/09-monitor.evidence.json",
                   summary=[f["text"] for f in mf[:4]], key_findings=[{k: f[k] for k in ("id", "text", "label")} for f in mf],
                   key_numbers={},
                   data={"chosen": chosen, "runs": runs, "daily_files": {k: v[1] for k, v in daily.items()},
                         "options": slim_monitor(run, mon) if new else mon,
                         "written_by": "scripts/sim_files.py (L6): cl-simulate --daily copied by code",
                         **({"detail": MON_DETAIL} if new else {})})
    save(mon_doc, run, "09-monitor.json", indent=None if new else 1)
    save({"schema": "campaign-lab/evidence@1", "step": "09-monitor", "run": rel, "written": now(), "findings": mf,
          "decisions": []}, run, "09-monitor.evidence.json")
    if not new:
        write("# 09 Monitor (simulated)\n\nStep 09-monitor · written by scripts/sim_files.py from cl-simulate --daily · %s · complete\n\n"
              "## Summary\n\n%s\n\n## Day by day, every option\n\n%s\n\n## Sources\n\n1. cl-simulate --daily, raw/09-daily-*.json\n"
              % (now(), "\n".join("- " + f["text"] for f in mf),
                 "\n".join("### %s\n\n%s\n" % (m["id"], "\n".join("- " + a["action"] for a in m["actions"])) for m in mon)),
              run, "09-monitor.md")
    return sim_doc, mon_doc


STEP_FILES = re.compile(r"^\d{2}[a-z]?-[a-z0-9-]+\.json$")


def rule_line(part, r, cur):
    thr = r.get("threshold")
    thr = money(thr, cur) if any(w in str(r.get("metric")) for w in ("cost", "cpl", "cpc", "cpm", "spend")) else thr
    return "%s %s if %s %s %s from day %s%s" % (str(r.get("action") or "pause").capitalize(), part, r.get("metric"), r.get("op"),
                                              thr, r.get("after_day"), " for %s days" % r["for_days"] if (r.get("for_days") or 1) > 1 else "")


def draft_recommendation(run):
    """X3: 10-recommendation.json's numbers drafted by code from the step files; the coordinator writes only the story
    (headline and summary may be edited). Fields the coordinator wrote are kept; the code-owned ones are replaced."""
    st = load(run, "state.json")
    sim = load(run, "08-simulation.json")
    d = sim.get("data") or {}
    pick = next(o for o in d.get("options") or [] if o.get("chosen"))
    cfg = load(run, "raw", "08-sim-input.json")
    cur = cfg.get("currency") or (d.get("ceiling") or {}).get("currency") or "EUR"
    goal = (st.get("setup") or {}).get("goal") or cfg.get("goal")
    metric, vol = METRIC.get(goal, "cost_per_mql"), "mql" if goal != "awareness" else "new_visitors"
    res = pick.get("results") or {}
    pct = lambda b: {k: (b or {}).get(k) for k in ("p10", "p50", "p90")}
    bc = st.get("budget_choice") or {}
    total = bc.get("total") or pick.get("budget")
    days = bc.get("days") or pick.get("days")
    opt = next(o for o in cfg["options"] if o.get("id") == pick["id"])
    parts = paid_parts(opt)
    try:
        mp = (load(run, "08-media-plan.json").get("data") or {})
    except OSError:
        mp = {}
    try:
        acts = next((m.get("actions") or [] for m in load(run, *MON_DETAIL.split("/")).get("options") or []
                     if m.get("id") == pick["id"]), [])
    except OSError:
        acts = []
    to_confirm = []
    for f in sorted(os.listdir(run)):
        if STEP_FILES.match(f) and not f.startswith("10-"):
            for g in (load(run, f).get("gaps") or [])[:2]:  # shortcut: two gaps per file keeps the file near 6 KB
                line = "%s: %s" % (f[:-5], str(g)[:160])
                if line not in to_confirm:
                    to_confirm.append(line)
    data = {"goal": goal, "company": st.get("company"), "product": st.get("product"), "mode": st.get("mode") or "paid",
            "option": pick["id"],
            "channel": mp.get("channel") if isinstance(mp.get("channel"), str) else " + ".join(
                str(p.get("id") or p.get("channel")) for p in parts),
            "budget": {"total": total, "daily": bc.get("daily") or (round(total / days) if total and days else None),
                       "days": days, "currency": cur},
            "expected": {("mqls" if vol == "mql" else vol): pct(res.get(vol)), metric: pct(res.get(metric))},
            "passes_ceiling": pick.get("passes_ceiling_p50"),
            "deal_breakeven": pick.get("deal_breakeven"),
            "top_sensitivities": ["%s (P50 %s moves %s to %s across its low-high decile)" % (
                x["assumption"], x.get("metric"), money(x["p50_at_low"], cur) if x.get("unit") not in (None, "count") else x["p50_at_low"],
                money(x["p50_at_high"], cur) if x.get("unit") not in (None, "count") else x["p50_at_high"]) for x in d.get("sensitivity") or []][:3],
            "stop_rules": [rule_line(p.get("id") or p.get("channel"), r, cur) for p in parts for r in p.get("stop_rules") or []],
            "trigger_points": [a["action"] for a in acts if a.get("day") and " 0% of runs" not in a["action"]][:6],
            "to_confirm": to_confirm,
            "drafted_by": "scripts/sim_files.py --recommendation (X3): numbers from the step files"}
    chance = pick.get("prob_under_ceiling")
    ceiling = (d.get("ceiling") or {}).get("value")
    headline = "Run the %s %s (%s days): %s about %s %s at P50." % (
        money(total, cur), pick["label"].split(":")[0], days,
        "%d%% chance under %s per %s," % (round(100 * chance), money(ceiling, cur), "MQL" if vol == "mql" else "new visitor")
        if chance is not None and ceiling else "", "{:,}".format(int(round((res.get(vol) or {}).get("p50") or 0))),
        "MQLs" if vol == "mql" else "new visitors")
    rel = sim.get("run")
    try:
        doc = load(run, "10-recommendation.json")
    except (OSError, ValueError):
        doc = {"schema": "campaign-lab/step@2", "step": "10-recommendation", "agent": "campaign-lab", "run": rel,
               "company": st.get("company"), "product": st.get("product"), "mode": st.get("mode") or "paid",
               "status": "complete", "headline": headline[:140], "evidence": rel + "/10-recommendation.evidence.json",
               "inputs": ["06-strategy", "07-copy", "08-media-plan", "08-simulation", "09-monitor"],
               "summary": [], "key_findings": [], "decisions": [], "gaps": [], "data": {}}
    doc["written"] = now()
    doc["key_numbers"] = {metric: dict(pct(res.get(metric)), type="simulated", source="08-simulation.json"),
                          ("mqls" if vol == "mql" else vol): dict(pct(res.get(vol)), type="simulated", source="08-simulation.json")}
    doc["data"] = dict(doc.get("data") or {}, **data)
    save(doc, run, "10-recommendation.json")
    return doc


def write_results(run):
    """V182: the final step writes the run's one results file (10-results.json, schema campaign-lab/results@1) by code:
    every chosen metric with its range or labelled estimate, unit, currency and a confidence sentence, as the dashboard
    shows it. Never stops the run: on any error it says so in one line and the dashboard builds the file itself."""
    import shutil
    import tempfile
    tmp = tempfile.mkdtemp()
    try:
        import build_dashboard
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            build_dashboard.build(run, os.path.join(tmp, "d"))
        front = json.load(open(os.path.join(tmp, "d", "front.json"), encoding="utf-8"))[0]
        res = front.get("results")
        if not isinstance(res, dict):
            raise ValueError("no results in the build")
        save(res, run, "10-results.json")
        return "10-results written: " + (res.get("confidence") or "%d metrics" % len(res.get("metrics") or []))
    except (Exception, SystemExit) as e:  # never a stop (V104): the dashboard builds the results itself
        return "10-results not written (%s); the dashboard builds it from the run's files" % str(e)[:120]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Write 08-simulation and 09-monitor from cl-simulate (L6).")
    ap.add_argument("run")
    ap.add_argument("--chosen")
    ap.add_argument("--runs", type=int)
    ap.add_argument("--recommendation", action="store_true",
                    help="draft 10-recommendation.json's numbers from the step files (X3); the story stays yours")
    a = ap.parse_args(argv)
    if a.recommendation:
        doc = draft_recommendation(a.run)
        print("10-recommendation drafted: " + doc["headline"])
        print("write the story: headline, summary, data.story (the numbers are filled)")
        print(write_results(a.run))
        return 0
    if not a.chosen:
        ap.error("--chosen is required (or --recommendation)")
    sim_doc, mon_doc = run_files(a.run, a.chosen, a.runs)
    print("08-simulation: " + sim_doc["headline"])
    print("09-monitor: " + mon_doc["headline"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
