#!/usr/bin/env python3
"""Campaign Lab Monte Carlo simulation (plain code, no AI).

Usage:
    python3 scripts/simulate.py <input.json> --out <output.json> [--runs N] [--seed S]
    python3 scripts/simulate.py <input.json> --out <output.json> --daily <option-id>
    python3 scripts/simulate.py <input.json> --out <output.json> --balance
    python3 scripts/simulate.py <input.json> --out <output.json> --rebalance <changes.json | '{...}'>
    python3 scripts/simulate.py --summary <output.json>      (the short stdout summary again, no re-run)
    python3 scripts/simulate.py --limits                     (the input limits as plain text)

Summary mode (default) compares every option in the input: P10/P50/P90 for each
metric, ceiling check, stop rules, A/B callability, sensitivity and trigger points.
Daily mode (--daily) plays one option out day by day for the monitor: per-day
percentiles, representative P10/P50/P90 paths, A/B winner calls, fatigue and stop
rules.

Model, per run (vectorised over runs):
  - Every assumption is a {low, high} range read as the P10 and P90 of its
    distribution. Rates are Beta (fitted by moments), costs, deal value and A/B
    lift are log-normal (fitted exactly). One draw per run.
  - Each day: spend = budget / days (0 once a "pause" stop rule fires).
    Diminishing returns above saturation.daily_spend: effective spend =
    S * (spend / S) ** elasticity. Impressions ~ Poisson(effective spend / price
    per impression), clicks ~ Binomial(impressions, CTR x fatigue x lift),
    leads ~ Binomial(clicks, click-to-lead x lift), MQL ~ Binomial(leads,
    lead-to-MQL).
    Price per impression = CPM / 1000, or CPC x CTR for CPC buying, so in CPC mode
    fatigue (lower CTR) shows up as a rising effective cost per click.
  - Fatigue multiplies CTR: floor + (1 - floor) * 0.5 ** (x / half_life), where x
    is days live (basis "days") or average frequency above 1 (basis "frequency").
  - Growth: Campaign Lab measures up to the MQL. The main metric is cost per MQL
    (spend / MQL), checked against the target in the input's ceiling.
  - Optional pipeline view, only when the input gives all of mql_to_sql,
    sql_to_opp, win_rate and deal_value (use it only with real deal values):
    SQL, opportunities and deals are Binomial steps after the campaign.
    Pipeline value = opportunities x deal value (not revenue: B2B cycles run past
    the campaign). ROI on pipeline = (pipeline - spend) / spend.
  - Break-even view (every option, playbook §6 item 6; not ROI): deals to break
    even = ceil(campaign cost / (deal value x gross margin)); deal value for one
    deal to pay back = campaign cost / gross margin. Campaign cost is total_cost
    where the option has one (organic, mixed, team hours), else spend, at P50 and
    P90. Deal value and gross margin come from the input's "deal_breakeven" block
    (inputs file §9), each a value or {low, high} with type and source, or
    "MISSING". A missing value gives the formula and "MISSING", never a number.
    Range ends: low = P50 cost with the high deal value and margin, high = P90
    cost with the low ones.
  - Awareness: reach = audience * (1 - exp(-impressions / audience)),
    frequency = impressions / reach, new visitors = clicks x new-visitor share.
    Cost per new visitor = spend / new visitors per run; a ceiling key "cost_per_new_visitor"
    gives its P50 and prob_under_ceiling.

Channel mix: a paid option with "mix" (a list of paid parts, each with its own id, channel, budget, days
and assumptions, e.g. LinkedIn + sponsored articles) runs each part with its own budget and adds the parts
up per run: spend, impressions, clicks, leads and MQLs summed, rates and costs per result worked out
again. Each part's own results are under "mix". No synergy between channels is modelled. Daily mode
takes a part as "<option>/<part>".
A mixed option's "paid" block may itself be a channel mix ("paid": {"mix": [...]}): one or more paid channels
plus organic, reported per part and as one combined result (V39).
Staged launch: a part may have "start_day" (calendar day of the mix it starts on, default 1) and a
"gate" {"part": "<other part id>", "day": <calendar day>, "min_mql": n, "max_cost_per_mql": x}: the
part runs only in the runs where the other part has reached the gate by that day (cumulative MQLs and
cost per MQL); elsewhere it spends nothing. Its share of released runs is "released_share".

Channel mode (input key "mode", recorded as meta.channel_mode): "paid" (default),
"organic" or "mixed". Each option has a "kind": "paid" (the model above),
"organic" or "mixed" (a "paid" part and an "organic" part, reported separately and
combined). Paid mode allows only paid options, organic mode only organic ones, and
mixed mode needs at least one mixed option.

Organic model, per run and month (playbook §6a):
  - Cost is time: hours x hourly rate, plus tools and production per month.
    Hours per month = (sum of posts per week x hours per post + other hours per
    week) x 52/12 + articles per month x hours per article. Organic is never free.
  - Social, per account (company page or personal profile, modelled separately):
    impressions ~ Poisson(posts per week x 52/12 x impressions per post), clicks ~
    Binomial(impressions, click rate).
  - SEO, per keyword: visits ~ Poisson(volume x (CTR at target - CTR now) x
    ramp(month)). Only the gain over today's position counts. CTR by position is
    log-normal and comonotonic (one draw per run moves the whole curve), so a
    better position never gets a lower CTR. ramp(m) is a slow S-curve: logistic
    with its midpoint at ramp.mid_month (default 7) and steepness ramp.steepness
    (default 0.6), rescaled so ramp(0) = 0; it reaches about 77% at month 9 and 95%
    at month 12 with the defaults. No straight line.
  - Visits -> leads -> MQL as Binomial steps. Cost per MQL = total cost / MQL.
  - Downside scenario (required with SEO): the same runs with SEO clicks cut by
    downside.seo_click_loss (algorithm updates, AI answers) and, optionally, social
    reach cut by downside.social_reach_loss.
  - Horizon: 1-24 months; outside 6-12 is flagged, beyond 24 is refused.
  - A paid option may add team.hours_per_week; then total cost = spend + team
    hours x hourly rate and cost_per_mql_total is the figure to compare with
    organic. Organic and mixed results are always on that total-cost basis.

Only the Python standard library plus numpy.
"""
import argparse
import datetime
import json
import math
import os
import sys
import warnings
import zlib
from statistics import NormalDist

try:
    import numpy as np
except ImportError:  # pragma: no cover
    sys.exit("simulate.py needs numpy. Install it with: python3 -m pip install --user numpy")

VERSION = "1.5"
MIN_RUNS = 1000
DEFAULT_RUNS = 2000
DEFAULT_SEED = 42
BAR = 0.70  # V78: a plan must reach its key-metric target in at least 70% of runs (key-metric-targets.md)
Z90 = NormalDist().inv_cdf(0.9)  # P10/P90 sit 1.2816 sd from the median
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402
PROJECT_ROOT = paths.project()

RATE_KEYS = {"ctr", "click_to_lead", "lead_to_mql", "mql_to_sql", "sql_to_opp",
             "win_rate", "new_visitor_share"}
GROWTH_KEYS = ["click_to_lead", "lead_to_mql"]                       # up to the MQL: always needed
PIPELINE_KEYS = ["mql_to_sql", "sql_to_opp", "win_rate", "deal_value"]  # optional pipeline view
PIPELINE_METRICS = ["sql", "opportunities", "deals_eventually", "cost_per_sql",
                    "pipeline_value", "weighted_pipeline", "roi_pipeline"]
STOP_METRICS = {"spend", "impressions", "clicks", "leads", "mql", "ctr", "cpc", "cpl", "cost_per_mql",
                "frequency"}

ACTIONS = {
    ("ctr", "low"): "Below P10: the hook is weaker than planned. Switch to the stronger variant or a new hook.",
    ("cpc", "high"): "Above P90: clicks cost more than planned. Narrow keywords or audience, check relevance.",
    ("cpl", "high"): "Above P90: check landing page, form and lead tracking; if also above the ceiling, apply the stop rule.",
    ("leads", "low"): "Below P10: check tracking and landing page before touching budget.",
    ("leads", "high"): "Above P90: if Sales confirms lead quality, scale by at most 30%.",
    ("mql", "low"): "Below P10: leads are not qualifying. Check targeting, offer and form questions.",
    ("cost_per_mql", "high"): "Above P90: check lead quality and targeting; if also above the target "
                              "cost per MQL, apply the stop rule.",
    ("frequency", "high"): "Above P90: audience is saturating. Refresh creative or widen the audience.",
}

MODES = ("paid", "organic", "mixed")
KINDS = ("paid", "organic", "mixed")
WEEKS_PER_MONTH = 52 / 12
MAX_MONTHS = 24                # never forecast organic beyond 24 months
PLAN_MONTHS = (6, 12)          # the normal organic forecast window
ACCOUNT_TYPES = ("company_page", "personal")
PLATFORMS = ("linkedin", "x", "reddit")  # organic social: each account posts on one platform
# Paid buying: what each needs besides CTR. "flat": sponsored articles and newsletter placements, a fixed fee
# per placement; impressions come from the placement's reach, so a flat buy behaves like CPM at fee / reach.
BUYING = {"cpc": ["cpc"], "cpm": ["cpm"], "flat": ["price_per_placement", "impressions_per_placement"]}
INTENTS = ("product", "solution", "price", "informational")
BIG_JUMP = 4                   # moving more than 4 positions is flagged as unrealistic
RAMP_MID, RAMP_STEEP = 7.0, 0.6
ORG_ACTIONS = {
    ("seo_visits", "low"): "Below P10: rankings are slower than planned. Check indexing and the target "
                           "positions; don't add pages before the first ones move.",
    ("visits", "low"): "Below P10: check posting cadence and which accounts carry reach before adding hours.",
    ("mql", "low"): "Below P10: visits are not converting. Check intent of the pages and the offer on them.",
    ("cost_per_mql", "high"): "Above P90: hours are not paying back. Cut the lowest-yield format or "
                              "account, or move the hours to the channel with the lower cost per MQL.",
}


class InputError(Exception):
    pass


# ---------------------------------------------------------------- input ---

def parse_range(name, spec, warn, default_dist=None):
    """Turn {low, high, source, ...} into a normalised assumption dict."""
    if not isinstance(spec, dict):
        raise InputError(f"{name}: give a range {{\"low\", \"high\", \"source\"}}, not a single number.")
    if "value" in spec:
        low = high = float(spec["value"])
    else:
        try:
            low, high = float(spec["low"]), float(spec["high"])
        except KeyError:
            raise InputError(f"{name}: needs 'low' and 'high' (read as P10 and P90).")
    if low > high:
        raise InputError(f"{name}: low ({low}) is above high ({high}).")
    # market_factor adjusts a benchmark for the company's market.
    factor = float(spec.get("market_factor", 1.0))
    low, high = low * factor, high * factor
    dist = spec.get("dist") or default_dist or ("beta" if name in RATE_KEYS else "lognormal")
    if dist == "beta" and not (0 <= low and high <= 1):
        raise InputError(f"{name}: a rate must be between 0 and 1 (got {low}–{high}).")
    if dist == "lognormal" and low <= 0:
        raise InputError(f"{name}: must be above 0 (got {low}).")
    if dist not in ("beta", "lognormal"):
        raise InputError(f"{name}: dist must be 'beta' or 'lognormal'.")
    source = spec.get("source")
    if not source:
        warn.append(f"{name}: no source given - treated as an unsourced assumption.")
    if low == high and spec.get("type") not in ("observed", "fixed"):
        warn.append(f"{name}: single value {low} - no uncertainty modelled. Prefer a range.")
    if spec.get("us_based") and factor == 1.0:
        warn.append(f"{name}: US-based benchmark with no local-market adjustment (market_factor).")
    return {"name": name, "low": low, "high": high, "dist": dist,
            "source": source or "MISSING", "type": spec.get("type", "assumption"),
            "us_based": bool(spec.get("us_based", False)), "market_factor": factor}


def load_input(path):
    with open(path, encoding="utf-8") as fh:
        return prepare_input(json.load(fh))


def prepare_input(cfg):
    """Validate an input dict and prepare its options in place (load_input and the balance search)."""
    goal = cfg.get("goal")
    if goal not in ("growth", "awareness"):
        raise InputError("goal must be 'growth' or 'awareness'.")
    mode = cfg.setdefault("mode", "paid")
    if mode not in MODES:
        raise InputError(f"mode must be one of {', '.join(MODES)}.")
    options = cfg.get("options") or []
    if not 1 <= len(options) <= 3:
        raise InputError("give 1 to 3 options.")
    shared = cfg.get("assumptions", {})
    ids = set()
    for opt in options:
        oid = opt.get("id")
        if not oid or oid in ids:
            raise InputError("every option needs a unique 'id'.")
        ids.add(oid)
        kind = opt.setdefault("kind", "paid")
        if kind not in KINDS:
            raise InputError(f"{oid}: kind must be one of {', '.join(KINDS)}.")
        if mode != "mixed" and kind != mode:
            raise InputError(f"{oid}: a {mode} run takes only {mode} options (got kind '{kind}').")
        if kind == "paid" and opt.get("mix"):
            prepare_mix(opt, oid, cfg, shared, goal, mode != "paid")
        elif kind == "paid":
            prepare_paid(opt, cfg, shared, goal)
            opt["_total_basis"] = mode != "paid"
            if mode != "paid" and not opt.get("_team"):
                opt["_warnings"].append(NO_TEAM)
        elif kind == "organic":
            prepare_organic(opt, cfg, shared, goal)
        else:
            for part in ("paid", "organic"):
                if not isinstance(opt.get(part), dict):
                    raise InputError(f"{oid}: a mixed option needs a '{part}' block.")
                opt[part]["id"] = f"{oid}/{part}"
            if opt["paid"].get("mix"):  # V39: one or more paid channels plus organic, one combined result
                prepare_mix(opt["paid"], opt["paid"]["id"], cfg, shared, goal, True)
                opt["paid"]["_team"] = all(p.get("_team") for p in opt["paid"]["mix"])
            else:
                prepare_paid(opt["paid"], cfg, shared, goal)
            opt["paid"]["_total_basis"] = True
            prepare_organic(opt["organic"], cfg, shared, goal)
            opt["_warnings"] = ([f"paid: {w}" for w in opt["paid"]["_warnings"]]
                                + [f"organic: {w}" for w in opt["organic"]["_warnings"]]
                                + ["combined = paid + organic added up; no synergy between them is modelled "
                                   "(vendor claims of synergy are claims, not facts)."])
            if not opt["paid"].get("_team"):
                opt["_warnings"].insert(0, f"paid: {NO_TEAM}")
    if mode == "mixed" and not any(o["kind"] == "mixed" for o in options):
        raise InputError("a mixed run needs at least one option of kind 'mixed' (paid and organic together).")
    cfg["_deal_breakeven"] = parse_deal_inputs(cfg.get("deal_breakeven"))
    return cfg


# --------------------------------------------------------- break-even view ---

DEAL_FORMULA = {"gross_profit_per_deal": "deal value x gross margin",
                "deals_to_break_even": "campaign cost / (deal value x gross margin), rounded up to whole deals",
                "deal_value_for_one_deal": "campaign cost / gross margin"}
DEAL_NOTE = ("Break-even on gross profit, not revenue and not ROI: no win rate, no time to close, sales costs "
             "not counted. Deal value and gross margin are assumptions until the company confirms them.")
MISSING = "MISSING"


def parse_deal_inputs(block):
    """Deal value and gross margin for the break-even view: each {low, high} or {value}, or MISSING."""
    if block is None:
        block = {}
    if not isinstance(block, dict):
        raise InputError("deal_breakeven must be an object with 'deal_value' and 'gross_margin'.")
    out = {}
    for key in ("deal_value", "gross_margin"):
        spec = block.get(key, MISSING)
        if spec is None or spec == MISSING or (isinstance(spec, dict) and spec.get("value") == MISSING):
            out[key] = MISSING
            continue
        if not isinstance(spec, dict):
            raise InputError(f"deal_breakeven.{key}: give {{\"value\"}} or {{\"low\", \"high\"}} with type and "
                             f"source, or \"MISSING\" - never a bare number.")
        try:
            low, high = ((float(spec["value"]),) * 2 if "value" in spec
                         else (float(spec["low"]), float(spec["high"])))
        except (KeyError, TypeError, ValueError):
            raise InputError(f"deal_breakeven.{key}: needs 'value' or 'low' and 'high' as numbers.")
        if low > high:
            raise InputError(f"deal_breakeven.{key}: low ({low}) is above high ({high}).")
        if low <= 0 or (key == "gross_margin" and high > 1):
            raise InputError(f"deal_breakeven.{key}: " + ("a share above 0 and at most 1" if key == "gross_margin"
                                                          else "must be above 0") + f" (got {low}–{high}).")
        out[key] = {"low": low, "high": high, "type": spec.get("type", "assumption"),
                    "source": spec.get("source") or MISSING}
    return out


def whole_deals(cost, profit):
    if cost <= 0:
        return 0
    return max(1, math.ceil(cost / profit - 1e-9))


def deal_breakeven(cfg, summary):
    """The break-even view for one summarised option (plain arithmetic on P50 and P90 cost)."""
    d = cfg["_deal_breakeven"]
    dv, gm = d["deal_value"], d["gross_margin"]
    res = summary.get("results") or {}
    basis = "total_cost" if "total_cost" in res else "spend"
    c = res.get(basis) or {}
    cost = {"p50": c.get("p50"), "p90": c.get("p90")}
    missing = [k for k in ("deal_value", "gross_margin") if d[k] == MISSING]
    if missing:
        status = "missing"
    elif all(x["type"] in ("confirmed", "observed") for x in (dv, gm)):
        status = "confirmed"
    else:
        status = "assumption"
    out = {"status": status, "missing_inputs": missing, "formula": DEAL_FORMULA, "note": DEAL_NOTE,
           "cost_basis": basis, "campaign_cost": cost, "deal_value": dv, "gross_margin": gm,
           "gross_profit_per_deal": MISSING, "deals_exact": MISSING, "deals_to_break_even": MISSING,
           "deal_value_for_one_deal": MISSING}
    if cost["p50"] is None or cost["p90"] is None:
        out["missing_inputs"] = missing + ["campaign_cost"]
        return out
    if gm != MISSING:
        out["deal_value_for_one_deal"] = {"low": rnd(cost["p50"] / gm["high"]), "high": rnd(cost["p90"] / gm["low"])}
    if not missing:
        best, worst = dv["high"] * gm["high"], dv["low"] * gm["low"]
        out["gross_profit_per_deal"] = {"low": rnd(worst), "high": rnd(best)}
        out["deals_exact"] = {"low": rnd(cost["p50"] / best), "high": rnd(cost["p90"] / worst)}
        out["deals_to_break_even"] = {"low": whole_deals(cost["p50"], best), "high": whole_deals(cost["p90"], worst)}
    return out


NO_TEAM = ("no team hours: total cost counts media spend only, so paid looks cheaper than organic, "
           "which counts its hours.")


def hourly_rate_of(opt, cfg, warn, oid):
    spec = opt.get("hourly_rate") or cfg.get("hourly_rate")
    if not spec:
        raise InputError(f"{oid}: needs 'hourly_rate' (top level or in the option), from section 8 of companies/<company>/inputs.md.")
    return parse_range("hourly_rate", spec, warn, default_dist="lognormal")


def prepare_paid(opt, cfg, shared, goal):
    warn = []
    oid = opt["id"]
    for key in ("budget", "days"):
        if not isinstance(opt.get(key), (int, float)) or opt[key] <= 0:
            raise InputError(f"{oid}: '{key}' must be a positive number.")
    opt["days"] = int(opt["days"])
    opt.setdefault("buying", "cpc")
    if opt["buying"] not in BUYING:
        raise InputError(f"{oid}: buying must be one of {', '.join(BUYING)}.")
    merged = dict(shared)
    merged.update(opt.get("assumptions", {}))
    need = ["ctr"] + BUYING[opt["buying"]] + (GROWTH_KEYS if goal == "growth" else [])
    missing = [k for k in need if k not in merged]
    if missing:
        raise InputError(f"{oid}: missing assumptions for a {goal} run: {', '.join(missing)}.")
    given = [k for k in PIPELINE_KEYS if k in merged]
    opt["_pipeline"] = goal == "growth" and len(given) == len(PIPELINE_KEYS)
    if goal == "growth" and given and not opt["_pipeline"]:
        raise InputError(f"{oid}: the optional pipeline view needs all of {', '.join(PIPELINE_KEYS)} "
                         f"(missing: {', '.join(k for k in PIPELINE_KEYS if k not in merged)}). "
                         f"Give all four or none.")
    if opt["_pipeline"]:
        need = need + PIPELINE_KEYS
        dv = merged["deal_value"]
        if not isinstance(dv, dict) or dv.get("type") not in ("observed", "confirmed"):
            warn.append("pipeline view uses a deal value not confirmed by the company: "
                        "show it as an optional extra view only.")
    opt["_assumptions"] = {k: parse_range(k, v, warn) for k, v in merged.items()
                           if k in need or k in RATE_KEYS}
    if goal == "awareness":
        if not opt.get("audience_size"):
            raise InputError(f"{oid}: awareness needs 'audience_size' to model reach.")
        if "new_visitor_share" not in opt["_assumptions"]:
            warn.append("new_visitor_share missing: new visitors = all clicks (upper bound).")
    fat = opt.get("fatigue")
    if fat:
        if fat.get("basis", "days") not in ("days", "frequency"):
            raise InputError(f"{oid}: fatigue.basis must be 'days' or 'frequency'.")
        if fat.get("basis") == "frequency" and not opt.get("audience_size"):
            raise InputError(f"{oid}: frequency-based fatigue needs 'audience_size'.")
        if not fat.get("half_life") or fat["half_life"] <= 0:
            raise InputError(f"{oid}: fatigue.half_life must be above 0.")
    else:
        warn.append("no fatigue input: CTR stays flat (optimistic for runs over ~3 weeks).")
    if not opt.get("saturation"):
        warn.append("no saturation input: no diminishing returns modelled.")
    for rule in opt.get("stop_rules", []):
        if rule.get("metric") not in STOP_METRICS or rule.get("op") not in (">", "<"):
            raise InputError(f"{oid}: stop rule {rule.get('id')} needs metric in "
                             f"{sorted(STOP_METRICS)} and op '>' or '<'.")
    ab = opt.get("ab")
    if ab:
        if ab.get("metric", "ctr") not in ("ctr", "click_to_lead"):
            raise InputError(f"{oid}: ab.metric must be 'ctr' or 'click_to_lead'.")
        if ab.get("metric") == "click_to_lead" and "click_to_lead" not in opt["_assumptions"]:
            raise InputError(f"{oid}: ab.metric click_to_lead needs a click_to_lead assumption.")
        opt["_lift"] = parse_range("ab_lift_B", ab.get("lift_b", {"value": 1.0, "type": "fixed",
                                                                   "source": "no lift assumed"}),
                                   warn, default_dist="lognormal")
    team = opt.get("team")
    if team:
        if "hours_per_week" not in team:
            raise InputError(f"{oid}: team needs 'hours_per_week' (a range).")
        opt["_team"] = {"hours_per_week": parse_range("team.hours_per_week", team["hours_per_week"], warn,
                                                      default_dist="lognormal"),
                        "hourly_rate": hourly_rate_of(team, cfg, warn, oid)}
    opt["_warnings"] = warn


def opt_range(name, spec, warn, dist):
    """A range that may be left out or set to zero (tools, production, other hours)."""
    if spec is None:
        return None
    if isinstance(spec, dict) and spec.get("value") == 0:
        return None
    return parse_range(name, spec, warn, default_dist=dist)


def prepare_organic(opt, cfg, shared, goal):
    warn = []
    oid = opt["id"]
    months = opt.get("months")
    if not isinstance(months, (int, float)) or months < 1:
        raise InputError(f"{oid}: 'months' must be a positive whole number.")
    months = opt["months"] = int(months)
    if months > MAX_MONTHS:
        raise InputError(f"{oid}: organic forecasts stop at {MAX_MONTHS} months (got {months}).")
    if not PLAN_MONTHS[0] <= months <= PLAN_MONTHS[1]:
        warn.append(f"horizon {months} months is outside the usual 6-12 month organic forecast: "
                    f"say why in the report.")
    g = {"months": months, "hourly_rate": hourly_rate_of(opt, cfg, warn, oid)}
    merged = {k: v for k, v in shared.items() if k in ("click_to_lead", "lead_to_mql", "returning_share")}
    merged.update(opt.get("assumptions", {}))
    need = GROWTH_KEYS if goal == "growth" else []
    missing = [k for k in need if k not in merged]
    if missing:
        raise InputError(f"{oid}: missing organic assumptions for a {goal} run: {', '.join(missing)}.")
    g["assumptions"] = {k: parse_range(k, v, warn, default_dist="beta") for k, v in merged.items()
                        if k in ("click_to_lead", "lead_to_mql", "returning_share")}
    if "returning_share" not in g["assumptions"]:
        warn.append("returning_share missing: returning visitors not reported.")
    costs = opt.get("costs", {})
    g["tools"] = opt_range("costs.tools_per_month", costs.get("tools_per_month"), warn, "lognormal")
    g["production"] = opt_range("costs.production_per_month", costs.get("production_per_month"), warn,
                                "lognormal")
    if not g["tools"] and not g["production"]:
        warn.append("no tools or production cost: organic cost counts time only.")
    g["other_hours"] = opt_range("other_hours_per_week", opt.get("other_hours_per_week"), warn, "lognormal")
    g["capacity"] = opt.get("capacity_hours_per_week", cfg.get("capacity_hours_per_week"))
    if g["capacity"] is None:
        warn.append("no capacity_hours_per_week: hours are not checked against what the team has.")

    g["accounts"] = []
    for acc in opt.get("accounts", []):
        aid = acc.get("id")
        if not aid:
            raise InputError(f"{oid}: every account needs an 'id'.")
        if acc.get("type") not in ACCOUNT_TYPES:
            raise InputError(f"{oid}: account {aid} type must be one of {', '.join(ACCOUNT_TYPES)}.")
        ppw = acc.get("posts_per_week")
        if not isinstance(ppw, (int, float)) or ppw <= 0:
            raise InputError(f"{oid}: account {aid} needs 'posts_per_week' above 0.")
        for key in ("hours_per_post", "impressions_per_post", "click_rate"):
            if key not in acc:
                raise InputError(f"{oid}: account {aid} needs '{key}' (a range).")
        if acc.get("platform", "linkedin") not in PLATFORMS:
            raise InputError(f"{oid}: account {aid} platform must be one of {', '.join(PLATFORMS)}.")
        g["accounts"].append({
            "id": aid, "type": acc["type"], "platform": acc.get("platform", "linkedin"), "role": acc.get("role", ""),
            "posts_per_week": float(ppw),
            "hours_per_post": parse_range(f"{aid}.hours_per_post", acc["hours_per_post"], warn, "lognormal"),
            "impressions_per_post": parse_range(f"{aid}.impressions_per_post", acc["impressions_per_post"], warn,
                                                "lognormal"),
            "click_rate": parse_range(f"{aid}.click_rate", acc["click_rate"], warn, "beta"),
            "engagement_rate": opt_range(f"{aid}.engagement_rate", acc.get("engagement_rate"), warn, "beta")})

    seo = opt.get("seo")
    g["seo"] = None
    if seo:
        g["seo"] = prepare_seo(seo, oid, warn)
    g["backlinks"] = prepare_backlinks(opt.get("backlinks"), oid, warn) if opt.get("backlinks") else None
    if not g["accounts"] and not g["seo"] and not g["backlinks"]:
        raise InputError(f"{oid}: an organic option needs 'accounts' (social), 'seo', 'backlinks', or more than one.")

    down = opt.get("downside") or {}
    g["downside"] = {"seo_click_loss": opt_range("downside.seo_click_loss", down.get("seo_click_loss"), warn,
                                                 "beta"),
                     "social_reach_loss": opt_range("downside.social_reach_loss", down.get("social_reach_loss"),
                                                    warn, "beta"),
                     "source": down.get("source", "MISSING")}
    if g["seo"] and not g["downside"]["seo_click_loss"]:
        raise InputError(f"{oid}: SEO needs downside.seo_click_loss (algorithm updates and AI answers can cut "
                         f"clicks at the same ranking).")
    if g["accounts"] and not g["downside"]["social_reach_loss"]:
        warn.append("no downside.social_reach_loss: the downside scenario keeps social reach unchanged.")
    opt["_org"] = g
    opt["_warnings"] = warn


def prepare_backlinks(bl, oid, warn):
    """Backlinks as a channel: links placed per month (outreach hours and/or a fee per link), each live link
    sending referral visits every month after it goes live."""
    b = {"links_per_month": float(bl.get("links_per_month", 0))}
    if b["links_per_month"] <= 0:
        raise InputError(f"{oid}: backlinks.links_per_month must be above 0.")
    if "referral_visits_per_link" not in bl:
        raise InputError(f"{oid}: backlinks needs 'referral_visits_per_link' (visits per live link per month, a range).")
    b["visits_per_link"] = parse_range("backlinks.referral_visits_per_link", bl["referral_visits_per_link"], warn, "lognormal")
    b["hours_per_link"] = opt_range("backlinks.hours_per_link", bl.get("hours_per_link"), warn, "lognormal")
    b["cost_per_link"] = opt_range("backlinks.cost_per_link", bl.get("cost_per_link"), warn, "lognormal")
    if not b["hours_per_link"] and not b["cost_per_link"]:
        raise InputError(f"{oid}: backlinks needs hours_per_link, cost_per_link, or both (links are never free).")
    return b


def prepare_seo(seo, oid, warn):
    s = {"articles_per_month": float(seo.get("articles_per_month", 0))}
    if s["articles_per_month"] < 0:
        raise InputError(f"{oid}: seo.articles_per_month must be 0 or more.")
    s["hours_per_article"] = opt_range("seo.hours_per_article", seo.get("hours_per_article"), warn, "lognormal")
    if s["articles_per_month"] > 0 and not s["hours_per_article"]:
        raise InputError(f"{oid}: seo.hours_per_article is needed when articles_per_month is above 0.")
    ramp = seo.get("ramp", {})
    if ramp.get("shape", "s-curve") != "s-curve":
        raise InputError(f"{oid}: seo.ramp.shape must be 's-curve' (SEO grows slowly; no straight line).")
    s["ramp_mid"] = parse_range("seo.ramp_mid_month", ramp.get("mid_month", {"value": RAMP_MID, "type": "fixed",
                                                                          "source": "default"}),
                                warn, default_dist="lognormal")
    s["ramp_steep"] = float(ramp.get("steepness", RAMP_STEEP))
    if s["ramp_mid"]["low"] < 6:
        warn.append("seo.ramp.mid_month below 6: faster than the 9-12 months meaningful SEO growth usually takes.")
    table = seo.get("ctr_by_position") or {}
    if not table:
        raise InputError(f"{oid}: seo needs 'ctr_by_position' (sourced CTR ranges per position).")
    s["ctr"] = {int(p): parse_range(f"seo.ctr_pos_{p}", v, warn, "lognormal") for p, v in table.items()}
    keywords = seo.get("keywords") or []
    if not keywords:
        raise InputError(f"{oid}: seo needs at least one keyword.")
    s["keywords"] = []
    for kw in keywords:
        term = kw.get("term")
        if not term:
            raise InputError(f"{oid}: every keyword needs a 'term'.")
        if kw.get("intent") not in INTENTS:
            raise InputError(f"{oid}: keyword '{term}' intent must be one of {', '.join(INTENTS)}.")
        tgt, now = kw.get("position_target"), kw.get("position_now")
        if tgt not in s["ctr"]:
            raise InputError(f"{oid}: keyword '{term}' target position {tgt} is not in ctr_by_position.")
        if now is not None and now in s["ctr"] and now <= tgt:
            warn.append(f"keyword '{term}': target {tgt} is not better than today's {now}: no gain counted.")
        if now is not None and now not in s["ctr"]:
            warn.append(f"keyword '{term}': today's position {now} is outside ctr_by_position: "
                        f"today's CTR counted as 0.")
        if now is not None and now - tgt > BIG_JUMP:
            warn.append(f"keyword '{term}': {now} -> {tgt} is a big jump; moves of up to {BIG_JUMP} positions "
                        f"are realistic, bigger ones are not.")
        if now is None and tgt < 5:
            warn.append(f"keyword '{term}': a new page into position {tgt} is ambitious; plan for 5-10 first.")
        s["keywords"].append({
            "term": term, "intent": kw["intent"], "position_now": now, "position_target": tgt,
            "volume": parse_range(f"seo.volume[{term}]", kw.get("volume"), warn, "lognormal"),
            "click_to_lead": opt_range(f"seo.click_to_lead[{term}]", kw.get("click_to_lead"), warn, "beta")})
    vol = [(k["intent"], math.sqrt(k["volume"]["low"] * k["volume"]["high"])) for k in s["keywords"]]
    info = sum(v for i, v in vol if i == "informational")
    if info > 0.5 * sum(v for _, v in vol):
        warn.append("most planned search volume is informational: intent beats volume; prioritise searches for "
                    "products, solutions and prices.")
    if s["articles_per_month"] == 0:
        warn.append("seo.articles_per_month is 0: rankings are assumed to move with no new content.")
    return s


# ------------------------------------------------------------- sampling ---

def sample(a, rng, n):
    lo, hi = a["low"], a["high"]
    if lo == hi:
        return np.full(n, lo, dtype=float)
    if a["dist"] == "lognormal":
        mu = (math.log(lo) + math.log(hi)) / 2
        sigma = (math.log(hi) - math.log(lo)) / (2 * Z90)
        return rng.lognormal(mu, sigma, n)
    m = (lo + hi) / 2
    var = ((hi - lo) / (2 * Z90)) ** 2
    k = max(m * (1 - m) / var - 1, 2.0)  # concentration; floor keeps the shape sane
    return rng.beta(m * k, (1 - m) * k, n)


def saturate(spend, sat):
    if not sat:
        return spend
    s0 = float(sat["daily_spend"])
    e = float(sat.get("elasticity", 0.5))
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(spend <= s0, spend, s0 * (spend / s0) ** e)


def reach_of(impr, audience):
    return audience * (1 - np.exp(-impr / audience))


def fatigue_mult(fat, day, cum_impr, audience):
    if not fat:
        return 1.0
    floor = float(fat.get("floor", 0.5))
    if fat.get("basis", "days") == "days":
        x = day / float(fat["half_life"])
    else:
        r = reach_of(cum_impr, audience)
        with np.errstate(divide="ignore", invalid="ignore"):
            freq = np.where(r > 0, cum_impr / r, 1.0)
        x = np.maximum(freq - 1, 0) / float(fat["half_life"])
    return floor + (1 - floor) * 0.5 ** x


def div(a, b):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(b > 0, a / np.where(b > 0, b, 1), np.nan)


# --------------------------------------------------------------- engine ---

def simulate_option(opt, goal, runs, seed):
    rng = np.random.default_rng([seed, zlib.crc32(opt["id"].encode())])
    A = opt["_assumptions"]
    S = {k: sample(a, rng, runs) for k, a in A.items()}
    days = opt["days"]
    daily = float(opt["budget"]) / days
    audience = float(opt.get("audience_size") or 0)
    fat = opt.get("fatigue")
    ab = opt.get("ab")
    metric = (ab or {}).get("metric", "ctr")
    split = float((ab or {}).get("split", 0.5)) if ab else 1.0
    lift = sample(opt["_lift"], rng, runs) if ab else np.ones(runs)
    if ab:
        S["ab_lift_B"] = lift
    ctr = S["ctr"]
    cvr = S.get("click_to_lead", np.zeros(runs))
    l2m = S.get("lead_to_mql")
    # price per impression: CPC x CTR, CPM / 1000, or a flat fee per placement over the placement's impressions
    price = (S["cpc"] * ctr if opt["buying"] == "cpc" else S["cpm"] / 1000.0 if opt["buying"] == "cpm"
             else S["price_per_placement"] / S["impressions_per_placement"])

    shape = (runs, days)
    rec = {k: np.zeros(shape) for k in ("spend", "impr", "clicks", "leads", "mql", "fatigue")}
    abrec = {k: np.zeros(shape) for k in ("tA", "sA", "tB", "sB")}
    cum = {k: np.zeros(runs) for k in ("spend", "impr", "clicks", "leads", "mql")}
    cab = {k: np.zeros(runs) for k in ("tA", "sA", "tB", "sB")}
    active = np.ones(runs, dtype=bool)
    rules = opt.get("stop_rules", [])
    streak = [np.zeros(runs, dtype=int) for _ in rules]
    fired = [np.full(runs, -1, dtype=int) for _ in rules]

    for d in range(days):
        spend = np.where(active, daily, 0.0)
        eff = saturate(spend, opt.get("saturation"))
        f = fatigue_mult(fat, d, cum["impr"], audience) * np.ones(runs)
        impr = rng.poisson(eff / price)
        iA = rng.binomial(impr, split)
        iB = impr - iA
        cA = rng.binomial(iA, np.clip(ctr * f, 0, 1))
        cB = rng.binomial(iB, np.clip(ctr * f * (lift if metric == "ctr" else 1), 0, 1))
        lA = rng.binomial(cA, np.clip(cvr, 0, 1))
        lB = rng.binomial(cB, np.clip(cvr * (lift if metric == "click_to_lead" else 1), 0, 1))
        clicks, leads = cA + cB, lA + lB
        mql = rng.binomial(leads, np.clip(l2m, 0, 1)) if l2m is not None else np.zeros(runs)

        cum["spend"] += spend
        cum["impr"] += impr
        cum["clicks"] += clicks
        cum["leads"] += leads
        cum["mql"] += mql
        trials = (iA, iB) if metric == "ctr" else (cA, cB)
        succ = (cA, cB) if metric == "ctr" else (lA, lB)
        cab["tA"] += trials[0]
        cab["tB"] += trials[1]
        cab["sA"] += succ[0]
        cab["sB"] += succ[1]
        for k, v in (("spend", cum["spend"]), ("impr", cum["impr"]), ("clicks", cum["clicks"]),
                     ("leads", cum["leads"]), ("mql", cum["mql"]), ("fatigue", f)):
            rec[k][:, d] = v
        for k in abrec:
            abrec[k][:, d] = cab[k]

        # stop rules on cumulative values at the end of the day (they act from tomorrow)
        if rules:
            vals = live_metrics(cum, audience)
            for i, rule in enumerate(rules):
                v = vals[rule["metric"]]
                hit = (v > rule["threshold"]) if rule["op"] == ">" else (v < rule["threshold"])
                hit = hit & ((d + 1) >= int(rule.get("after_day", 1))) & active
                streak[i] = np.where(hit, streak[i] + 1, 0)
                new = (streak[i] >= int(rule.get("for_days", 1))) & (fired[i] < 0)
                fired[i] = np.where(new, d + 1, fired[i])
                if rule.get("action", "pause") == "pause":
                    active &= ~new

    tot = {"spend": cum["spend"], "impressions": cum["impr"], "clicks": cum["clicks"]}
    tot["ctr"] = div(cum["clicks"], cum["impr"])
    tot["cpc"] = div(cum["spend"], cum["clicks"])
    tot["cpm"] = div(cum["spend"] * 1000, cum["impr"])
    if audience:
        tot["reach"] = reach_of(cum["impr"], audience)
        tot["frequency"] = div(cum["impr"], tot["reach"])
    if goal == "awareness":
        nv = S.get("new_visitor_share")
        tot["new_visitors"] = rng.binomial(cum["clicks"].astype(np.int64), nv) if nv is not None else cum["clicks"]
        tot["cost_per_new_visitor"] = div(cum["spend"], tot["new_visitors"])  # per run, so P50 and the ceiling chance are real
    if "click_to_lead" in S:
        tot["leads"] = cum["leads"]
        tot["cpl"] = div(cum["spend"], cum["leads"])
    if goal == "growth":
        tot["mql"] = cum["mql"]
        tot["cost_per_mql"] = div(cum["spend"], cum["mql"])
    if opt.get("_pipeline"):
        sql = rng.binomial(cum["mql"].astype(np.int64), S["mql_to_sql"])
        opp = rng.binomial(sql, S["sql_to_opp"])
        deals = rng.binomial(opp, S["win_rate"])
        pipeline = opp * S["deal_value"]
        tot.update({"sql": sql, "opportunities": opp, "deals_eventually": deals,
                    "cost_per_sql": div(cum["spend"], sql),
                    "pipeline_value": pipeline,
                    "weighted_pipeline": pipeline * S["win_rate"],
                    "roi_pipeline": div(pipeline - cum["spend"], cum["spend"])})
    team = opt.get("_team")
    if team:  # drawn after the day loop, so the paid results don't change when a team block is added
        S["team.hours_per_week"] = sample(team["hours_per_week"], rng, runs)
        S["hourly_rate"] = sample(team["hourly_rate"], rng, runs)
        tot["team_hours"] = S["team.hours_per_week"] * days / 7
        tot["team_cost"] = tot["team_hours"] * S["hourly_rate"]
    if team or opt.get("_total_basis"):
        tot["total_cost"] = cum["spend"] + tot.get("team_cost", 0)
        if goal == "growth":
            tot["cost_per_mql_total"] = div(tot["total_cost"], cum["mql"])
    return {"S": S, "tot": tot, "rec": rec, "ab": abrec, "fired": fired, "lift": lift,
            "ctr": ctr, "cvr": cvr}


def live_metrics(cum, audience):
    v = {"spend": cum["spend"], "impressions": cum["impr"], "clicks": cum["clicks"], "leads": cum["leads"],
         "mql": cum["mql"],
         "ctr": np.nan_to_num(div(cum["clicks"], cum["impr"]), nan=0.0)}
    with np.errstate(divide="ignore", invalid="ignore"):
        v["cpc"] = np.where(cum["clicks"] > 0, cum["spend"] / np.maximum(cum["clicks"], 1), np.inf)
        v["cpl"] = np.where(cum["leads"] > 0, cum["spend"] / np.maximum(cum["leads"], 1), np.inf)
        v["cost_per_mql"] = np.where(cum["mql"] > 0, cum["spend"] / np.maximum(cum["mql"], 1), np.inf)
    if audience:
        v["frequency"] = np.nan_to_num(div(cum["impr"], reach_of(cum["impr"], audience)), nan=0.0)
    else:
        v["frequency"] = np.zeros_like(cum["spend"])
    return v


# -------------------------------------------------------------- organic ---

def ramp(month, mid=RAMP_MID, steep=RAMP_STEEP):
    """Slow S-curve from 0 at month 0 towards 1. Share of the target-position gain reached by `month`."""
    def logistic(x):
        return 1 / (1 + np.exp(-steep * (x - mid)))
    return (logistic(month) - logistic(0)) / (1 - logistic(0))


def ctr_curve(table, z):
    """Comonotonic log-normal CTR per position: one normal draw z per run moves the whole curve."""
    out = {}
    for pos, a in table.items():
        if a["low"] == a["high"]:
            out[pos] = np.full_like(z, a["low"])
            continue
        mu = (math.log(a["low"]) + math.log(a["high"])) / 2
        sigma = (math.log(a["high"]) - math.log(a["low"])) / (2 * Z90)
        out[pos] = np.clip(np.exp(mu + sigma * z), 0, 1)
    return out


def simulate_organic(opt, goal, runs, seed, downside=False):
    """One organic plan, month by month. Base and downside use the same seed, so they are paired runs."""
    g = opt["_org"]
    rng = np.random.default_rng([seed, zlib.crc32(opt["id"].encode())])
    S = {}

    def draw(name, a):
        S[name] = sample(a, rng, runs)
        return S[name]

    months = g["months"]
    A = g["assumptions"]
    rate = draw("hourly_rate", g["hourly_rate"])
    cvr = draw("click_to_lead", A["click_to_lead"]) if "click_to_lead" in A else np.zeros(runs)
    l2m = draw("lead_to_mql", A["lead_to_mql"]) if "lead_to_mql" in A else None
    ret = draw("returning_share", A["returning_share"]) if "returning_share" in A else None
    fixed = np.zeros(runs)
    for key in ("tools", "production"):
        if g[key]:
            fixed = fixed + draw(g[key]["name"], g[key])

    weekly = draw("other_hours_per_week", g["other_hours"]) if g["other_hours"] else np.zeros(runs)
    social = []
    for acc in g["accounts"]:
        hp = draw(acc["hours_per_post"]["name"], acc["hours_per_post"])
        ip = draw(acc["impressions_per_post"]["name"], acc["impressions_per_post"])
        cr = draw(acc["click_rate"]["name"], acc["click_rate"])
        er = draw(acc["engagement_rate"]["name"], acc["engagement_rate"]) if acc["engagement_rate"] else None
        weekly = weekly + acc["posts_per_week"] * hp
        social.append((acc, ip, cr, er))
    monthly_hours = weekly * WEEKS_PER_MONTH

    seo, keywords = g["seo"], []
    if seo:
        if seo["hours_per_article"]:
            monthly_hours = monthly_hours + seo["articles_per_month"] * draw(seo["hours_per_article"]["name"],
                                                                             seo["hours_per_article"])
        mid = draw("seo.ramp_mid_month", seo["ramp_mid"])
        S["seo.ctr_level"] = rng.standard_normal(runs)
        ctr = ctr_curve(seo["ctr"], S["seo.ctr_level"])
        for kw in seo["keywords"]:
            vol = draw(kw["volume"]["name"], kw["volume"])
            now = ctr.get(kw["position_now"], np.zeros(runs)) if kw["position_now"] is not None else np.zeros(runs)
            gain = np.maximum(ctr[kw["position_target"]] - now, 0)
            kcvr = draw(kw["click_to_lead"]["name"], kw["click_to_lead"]) if kw["click_to_lead"] else cvr
            keywords.append((kw, vol * gain, kcvr))

    bl = g.get("backlinks")
    if bl:
        if bl["hours_per_link"]:
            monthly_hours = monthly_hours + bl["links_per_month"] * draw(bl["hours_per_link"]["name"], bl["hours_per_link"])
        if bl["cost_per_link"]:
            fixed = fixed + bl["links_per_month"] * draw(bl["cost_per_link"]["name"], bl["cost_per_link"])
        vpl = draw(bl["visits_per_link"]["name"], bl["visits_per_link"])

    # Losses are always drawn, so base and downside share every random number; only the downside applies them.
    d = g["downside"]
    seo_keep, soc_keep = np.ones(runs), np.ones(runs)
    if d["seo_click_loss"]:
        loss = sample(d["seo_click_loss"], rng, runs)
        seo_keep = 1 - loss if downside else seo_keep
    if d["social_reach_loss"]:
        loss = sample(d["social_reach_loss"], rng, runs)
        soc_keep = 1 - loss if downside else soc_keep
    month_cost = monthly_hours * rate + fixed

    rec = {k: np.zeros((runs, months)) for k in ("cost", "impr", "eng", "social_clicks", "seo_visits",
                                                 "link_visits", "leads", "mql")}
    kw_visits = np.zeros((runs, len(keywords)))
    for m in range(months):
        impr = np.zeros(runs)
        clicks = np.zeros(runs, dtype=np.int64)
        eng = np.zeros(runs, dtype=np.int64)
        for acc, ip, cr, er in social:
            i = rng.poisson(acc["posts_per_week"] * WEEKS_PER_MONTH * ip * soc_keep)
            impr = impr + i
            clicks = clicks + rng.binomial(i, np.clip(cr, 0, 1))
            if er is not None:
                eng = eng + rng.binomial(i, np.clip(er, 0, 1))
        leads = rng.binomial(clicks, np.clip(cvr, 0, 1))
        seo_v = np.zeros(runs, dtype=np.int64)
        if seo:
            r = ramp(m + 1, mid, seo["ramp_steep"])
            for j, (kw, full, kcvr) in enumerate(keywords):
                v = rng.poisson(full * r * seo_keep)
                kw_visits[:, j] += v
                seo_v = seo_v + v
                leads = leads + rng.binomial(v, np.clip(kcvr, 0, 1))
        link_v = np.zeros(runs, dtype=np.int64)
        if bl:  # links placed so far, each sending its referral visits this month
            link_v = rng.poisson(bl["links_per_month"] * (m + 1) * vpl)
            leads = leads + rng.binomial(link_v, np.clip(cvr, 0, 1))
        mql = rng.binomial(leads, np.clip(l2m, 0, 1)) if l2m is not None else np.zeros(runs)
        for k, v in (("cost", month_cost), ("impr", impr), ("eng", eng), ("social_clicks", clicks),
                     ("seo_visits", seo_v), ("link_visits", link_v), ("leads", leads), ("mql", mql)):
            rec[k][:, m] = v

    cum = {k: v.cumsum(axis=1) for k, v in rec.items()}
    tot = {"hours": monthly_hours * months, "hours_per_week": monthly_hours / WEEKS_PER_MONTH,
           "time_cost": monthly_hours * rate * months, "tools_production_cost": fixed * months,
           "total_cost": cum["cost"][:, -1], "impressions": cum["impr"][:, -1],
           "social_clicks": cum["social_clicks"][:, -1], "seo_visits": cum["seo_visits"][:, -1]}
    if bl:
        tot["backlink_visits"] = cum["link_visits"][:, -1]
    tot["visits"] = tot["social_clicks"] + tot["seo_visits"] + cum["link_visits"][:, -1]
    if any(er is not None for *_, er in social):
        tot["engagements"] = cum["eng"][:, -1]
    if ret is not None:
        tot["returning_visitors"] = rng.binomial(tot["visits"].astype(np.int64), np.clip(ret, 0, 1))
    if "click_to_lead" in A:
        tot["leads"] = cum["leads"][:, -1]
        tot["cpl"] = div(tot["total_cost"], tot["leads"])
    if goal == "growth":
        tot["mql"] = cum["mql"][:, -1]
        tot["cost_per_mql"] = div(tot["total_cost"], tot["mql"])
        tot["cost_per_mql_total"] = tot["cost_per_mql"]
    return {"S": S, "tot": tot, "rec": rec, "cum": cum, "kw_visits": kw_visits,
            "keywords": [(kw, full) for kw, full, _ in keywords]}


# ------------------------------------------------------------ reporting ---

def rnd(x):
    if x is None or (isinstance(x, float) and (math.isnan(x) or math.isinf(x))):
        return None
    x = float(x)
    if abs(x) >= 100:
        return round(x)
    if abs(x) >= 1:
        return round(x, 2)
    return float(f"{x:.4g}")


def pct(arr):
    a = np.asarray(arr, dtype=float)
    ok = np.isfinite(a)
    out = {"p10": None, "p50": None, "p90": None}
    if ok.any():
        p = np.percentile(a[ok], [10, 50, 90])
        out = {"p10": rnd(p[0]), "p50": rnd(p[1]), "p90": rnd(p[2])}
    if (~ok).any():
        out["undefined_share"] = rnd((~ok).mean())  # e.g. no SQL at all, so no cost per SQL
    return out


def target_metric(goal, tot):
    if goal == "growth":
        return "cost_per_mql"
    return "new_visitors" if "new_visitors" in tot else "visits"


def sensitivity(goal, sim):
    name = target_metric(goal, sim["tot"])
    y = np.asarray(sim["tot"][name], dtype=float)
    ok = np.isfinite(y)  # runs with no MQL have no cost per MQL
    y = y[ok]
    ry = np.argsort(np.argsort(y))
    out = []
    for k, x in sim["S"].items():
        if np.all(x == x[0]) or ok.sum() < 10:
            continue
        x = x[ok]
        rx = np.argsort(np.argsort(x))
        rho = float(np.corrcoef(rx, ry)[0, 1])
        lo, hi = np.percentile(x, [10, 90])
        p50_lo, p50_hi = float(np.median(y[x <= lo])), float(np.median(y[x >= hi]))
        swing = p50_hi - p50_lo
        out.append({"assumption": k, "spearman": round(rho, 3),
                    "swing_p50": rnd(swing),
                    "p50_at_low": rnd(p50_lo), "p50_at_high": rnd(p50_hi),
                    "effect": f"{name} P50 moves by {rnd(swing)} between the low and high decile of {k}"})
    out.sort(key=lambda r: -abs(r["spearman"]))
    return {"target": name, "ranked": out}


def ab_analysis(opt, sim):
    ab = opt.get("ab")
    if not ab:
        return None
    runs, days = sim["ab"]["tA"].shape
    metric = ab.get("metric", "ctr")
    alpha = 1 - float(ab.get("confidence", 0.95))
    power = float(ab.get("power", 0.8))
    mde = float(ab.get("mde", 0.2))
    min_days = int(ab.get("min_days", 7))
    min_succ = int(ab.get("min_successes", 30))
    base = float(np.median(sim["ctr"] if metric == "ctr" else sim["cvr"]))
    p1, p2 = base, min(base * (1 + mde), 0.999)
    za = NormalDist().inv_cdf(1 - alpha / 2)
    zb = NormalDist().inv_cdf(power)
    n_needed = math.ceil((za + zb) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p2 - p1) ** 2)

    tA, sA, tB, sB = (sim["ab"][k] for k in ("tA", "sA", "tB", "sB"))
    dayno = np.arange(1, days + 1)[None, :]
    ready = (tA >= n_needed) & (tB >= n_needed) & (sA >= min_succ) & (sB >= min_succ) & (dayno >= min_days)
    has = ready.any(axis=1)
    first = np.where(has, ready.argmax(axis=1), -1)
    # Two looks at most (first day the sample is reached, then the last day), each at alpha/2.
    zcrit = NormalDist().inv_cdf(1 - alpha / 4)

    def ztest(idx):
        r = np.arange(runs)
        a_t, a_s, b_t, b_s = tA[r, idx], sA[r, idx], tB[r, idx], sB[r, idx]
        pa, pb = div(a_s, a_t), div(b_s, b_t)
        pp = div(a_s + b_s, a_t + b_t)
        se = np.sqrt(pp * (1 - pp) * (div(1, a_t) + div(1, b_t)))
        z = div(pb - pa, se)
        return np.nan_to_num(z, nan=0.0)

    z1 = ztest(np.maximum(first, 0))
    zl = ztest(np.full(runs, days - 1))
    sig1 = has & (np.abs(z1) > zcrit)
    sigl = has & ~sig1 & (np.abs(zl) > zcrit)
    called = sig1 | sigl
    zc = np.where(sig1, z1, zl)
    winner = np.where(~called, "none", np.where(zc > 0, "B", "A"))
    day_called = np.where(sig1, first + 1, np.where(sigl, days, -1))
    true_b = sim["lift"] > 1
    true_none = sim["lift"] == 1
    correct = called & ~true_none & ((winner == "B") == true_b)
    vol = tA[:, -1]
    share_called = float(called.mean())
    return {
        "variable": ab.get("variable", "hook"), "metric": metric, "split": ab.get("split", 0.5),
        "baseline_rate_p50": rnd(base), "mde_relative": mde, "confidence": 1 - alpha, "power": power,
        "needed_per_variant": n_needed,
        "trials_per_variant": pct(vol),
        "unit": "impressions" if metric == "ctr" else "clicks",
        "share_sample_reached": rnd(has.mean()),
        "share_winner_called": rnd(share_called),
        "share_called_correctly": rnd(correct.sum() / called.sum()) if called.any() else None,
        "day_called": pct(day_called[called]) if called.any() else None,
        "callable": bool(has.mean() >= 0.5),
        "rule": (f"Winner only when each variant has {n_needed} {('impressions' if metric == 'ctr' else 'clicks')}, "
                 f"{min_succ}+ successes and {min_days}+ days; two looks at most (sample reached, last day), "
                 f"each at alpha/2."),
        "_per_run": {"winner": winner, "day": day_called},
    }


def stop_rule_summary(opt, sim):
    out = []
    for rule, fired in zip(opt.get("stop_rules", []), sim["fired"]):
        hit = fired > 0
        out.append({"id": rule.get("id"), "rule": f"{rule['metric']} {rule['op']} {rule['threshold']}"
                    f" for {rule.get('for_days', 1)} day(s) from day {rule.get('after_day', 1)}",
                    "action": rule.get("action", "pause"),
                    "share_triggered": rnd(hit.mean()),
                    "trigger_day": pct(fired[hit]) if hit.any() else None})
    return out


def fatigue_summary(opt, sim):
    fat = opt.get("fatigue")
    if not fat:
        return None
    f = sim["rec"]["fatigue"]
    out = {"basis": fat.get("basis", "days"), "half_life": fat["half_life"], "floor": fat.get("floor", 0.5),
           "source": fat.get("source", "MISSING"), "bands": []}
    for level, label in ((float(fat.get("warn_at", 0.85)), "warn: CTR down, prepare new creative"),
                         (float(fat.get("refresh_at", 0.7)), "refresh creative or widen audience now")):
        below = f < level
        hit = below.any(axis=1)
        day = np.where(hit, below.argmax(axis=1) + 1, -1)
        out["bands"].append({"ctr_multiplier_below": level, "meaning": label, "share_runs": rnd(hit.mean()),
                             "day": pct(day[hit]) if hit.any() else None})
    out["final_ctr_multiplier"] = pct(f[:, -1])
    return out


def trigger_points(goal, opt, sim):
    days = opt["days"]
    rec = sim["rec"]
    checks = sorted({d for d in (7, 14, days // 2, days) if 1 <= d <= days})
    series = {"ctr": (div(rec["clicks"], rec["impr"]), "low"),
              "cpc": (div(rec["spend"], rec["clicks"]), "high")}
    if "click_to_lead" in sim["S"]:
        series["leads"] = (rec["leads"], "low")
        series["cpl"] = (div(rec["spend"], rec["leads"]), "high")
    if "lead_to_mql" in sim["S"]:
        series["mql"] = (rec["mql"], "low")
        series["cost_per_mql"] = (div(rec["spend"], rec["mql"]), "high")
    out = []
    for d in checks:
        for m, (arr, side) in series.items():
            p = pct(arr[:, d - 1])
            edge = p["p10"] if side == "low" else p["p90"]
            if edge is None:
                continue
            op = "<" if side == "low" else ">"
            out.append({"day": d, "metric": f"cumulative {m}", "expected": p,
                        "if": f"{m} {op} {edge} by day {d}", "then": ACTIONS[(m, side)]})
    if "click_to_lead" in sim["S"] and checks:
        d = checks[min(1, len(checks) - 1)]
        p = pct(rec["leads"][:, d - 1])
        if p["p90"] is not None:
            out.append({"day": d, "metric": "cumulative leads", "expected": p,
                        "if": f"leads > {p['p90']} by day {d}", "then": ACTIONS[("leads", "high")]})
    return out


def ceiling_check(opt, cfg, tot):
    ceil = dict(cfg.get("ceiling", {}))
    ceil.update(opt.get("ceiling", {}))
    out = {}
    for k, limit in ceil.items():
        if k not in tot:
            continue
        a = np.asarray(tot[k], dtype=float)
        a = np.where(np.isfinite(a), a, np.inf)  # no SQL at all counts as failing the ceiling
        p50 = float(np.median(a))
        out[k] = {"ceiling": limit, "p50": rnd(p50), "passes_p50": bool(p50 <= limit),
                  "prob_under_ceiling": rnd((a <= limit).mean()),
                  # V78: the level the metric stays under in 70% of runs (the bar a plan must reach)
                  "target_at_70": rnd(float(np.quantile(a, BAR)))}
    return out


def assumptions_table(opt):
    rows = [{k: v for k, v in a.items()} for a in opt["_assumptions"].values()]
    if opt.get("_lift"):
        rows.append(dict(opt["_lift"]))
    for extra in ("saturation", "fatigue"):
        if opt.get(extra):
            rows.append({"name": extra, "model_input": opt[extra], "source": opt[extra].get("source", "MISSING"),
                         "type": "assumption"})
    return rows


ORDER = ["spend", "impressions", "clicks", "ctr", "cpc", "cpm", "reach", "frequency", "new_visitors",
         "cost_per_new_visitor", "leads", "cpl", "mql", "cost_per_mql", "team_hours", "team_cost", "total_cost", "cost_per_mql_total"]
ORG_ORDER = ["hours", "hours_per_week", "time_cost", "tools_production_cost", "total_cost", "impressions",
             "social_clicks", "seo_visits", "backlink_visits", "visits", "leads", "cpl", "mql", "cost_per_mql", "cost_per_mql_total"]
LEADING = ["impressions", "engagements", "visits", "returning_visitors"]
MIXED_ORDER = ["spend", "total_cost", "visits", "leads", "cpl", "mql", "cost_per_mql", "cost_per_mql_total"]
PIPELINE_NOTE = ("Optional view: SQL, opportunities and pipeline value modelled past the MQL. "
                 "Pipeline value is not revenue. Use only with real deal values from the company.")


def summarise_option(opt, cfg, sim):
    goal = cfg["goal"]
    tot = sim["tot"]
    ab = ab_analysis(opt, sim)
    if ab:
        ab.pop("_per_run")
    return {
        "id": opt["id"], "kind": "paid", "label": opt.get("label", ""), "channel": opt.get("channel", ""),
        "buying": opt["buying"], "budget": opt["budget"], "days": opt["days"],
        "daily_budget": rnd(opt["budget"] / opt["days"]),
        "main_metric": target_metric(goal, tot),
        "results": {k: pct(tot[k]) for k in ORDER if k in tot},
        "pipeline_view": ({"note": PIPELINE_NOTE, "results": {k: pct(tot[k]) for k in PIPELINE_METRICS}}
                          if opt.get("_pipeline") else None),
        "ceiling_check": ceiling_check(opt, cfg, tot),
        "stop_rules": stop_rule_summary(opt, sim),
        "fatigue": fatigue_summary(opt, sim),
        "ab": ab,
        "sensitivity": sensitivity(goal, sim),
        "triggers": trigger_points(goal, opt, sim),
        "assumptions": assumptions_table(opt),
        "warnings": opt["_warnings"],
    }


ORG_NOTE = ("Organic cost is time (hours x hourly rate) plus tools and production: never free. "
            "Cost per MQL here is on the total-cost basis; compare paid on cost_per_mql_total.")
LEADING_NOTE = "Leading indicators, not MQLs: use them only where MQLs can't be measured yet."


def org_triggers(goal, opt, sim):
    months = opt["_org"]["months"]
    cum = sim["cum"]
    checks = sorted({m for m in (3, 6, 9, 12, months) if 1 <= m <= months})
    series = {"visits": (cum["social_clicks"] + cum["seo_visits"], "low")}
    if opt["_org"]["seo"]:
        series["seo_visits"] = (cum["seo_visits"], "low")
    if goal == "growth":
        series["mql"] = (cum["mql"], "low")
        series["cost_per_mql"] = (div(cum["cost"], cum["mql"]), "high")
    out = []
    for m in checks:
        for k, (arr, side) in series.items():
            p = pct(arr[:, m - 1])
            edge = p["p10"] if side == "low" else p["p90"]
            if edge is None:
                continue
            op = "<" if side == "low" else ">"
            out.append({"month": m, "metric": f"cumulative {k}", "expected": p,
                        "if": f"{k} {op} {edge} by month {m}", "then": ORG_ACTIONS[(k, side)]})
    return out


def month_under_ceiling(cum, limit):
    """First month in which cumulative cost per MQL is at or under the ceiling (-1 = never)."""
    cpm = div(cum["cost"], cum["mql"])
    ok = np.nan_to_num(cpm, nan=np.inf) <= limit
    hit = ok.any(axis=1)
    first = np.where(hit, ok.argmax(axis=1) + 1, -1)
    return {"ceiling": limit, "share_ever_under": rnd(hit.mean()),
            "month": pct(first[hit]) if hit.any() else None}


def org_assumptions_table(opt):
    g = opt["_org"]
    rows = [g["hourly_rate"]] + list(g["assumptions"].values())
    rows += [g[k] for k in ("tools", "production", "other_hours") if g[k]]
    for acc in g["accounts"]:
        rows += [dict(acc[k], account_type=acc["type"], platform=acc["platform"]) for k in
                 ("hours_per_post", "impressions_per_post", "click_rate", "engagement_rate") if acc[k]]
    if g["seo"]:
        s = g["seo"]
        rows += [s["ramp_mid"]] + list(s["ctr"].values())
        rows += [r for r in (s["hours_per_article"],) if r]
        for kw in s["keywords"]:
            rows += [dict(kw["volume"], intent=kw["intent"])] + ([kw["click_to_lead"]] if kw["click_to_lead"] else [])
    if g.get("backlinks"):
        rows += [r for r in (g["backlinks"][k] for k in ("visits_per_link", "hours_per_link", "cost_per_link")) if r]
    rows += [dict(r, scenario="downside") for r in (g["downside"]["seo_click_loss"],
                                                     g["downside"]["social_reach_loss"]) if r]
    return [dict(r) for r in rows]


def summarise_organic(opt, cfg, sim, down):
    goal = cfg["goal"]
    g = opt["_org"]
    tot = sim["tot"]
    months = g["months"]
    per_month = []
    for m in range(months):
        row = {"month": m + 1,
               "visits": pct(sim["rec"]["social_clicks"][:, m] + sim["rec"]["seo_visits"][:, m] + sim["rec"]["link_visits"][:, m]),
               "cum_cost": pct(sim["cum"]["cost"][:, m])}
        if g["seo"]:
            row["seo_visits"] = pct(sim["rec"]["seo_visits"][:, m])
            row["seo_ramp_p50"] = rnd(float(np.median(ramp(m + 1, sim["S"]["seo.ramp_mid_month"],
                                                           g["seo"]["ramp_steep"]))))
        if g.get("backlinks"):
            row["backlink_visits"] = pct(sim["rec"]["link_visits"][:, m])
        if goal == "growth":
            row["mql"] = pct(sim["rec"]["mql"][:, m])
            row["cum_mql"] = pct(sim["cum"]["mql"][:, m])
            row["cum_cost_per_mql"] = pct(div(sim["cum"]["cost"][:, m], sim["cum"]["mql"][:, m]))
        per_month.append(row)
    hours = {"per_week": pct(tot["hours_per_week"]), "capacity_per_week": g["capacity"]}
    if g["capacity"] is not None:
        hours["share_over_capacity"] = rnd((tot["hours_per_week"] > g["capacity"]).mean())
        if hours["share_over_capacity"] > 0.5:
            opt["_warnings"].append(f"the plan needs more than the {g['capacity']} hours per week available in "
                                    f"most runs: cut cadence or add people.")
    by_type, by_platform = {}, {}
    for acc in g["accounts"]:
        by_type.setdefault(acc["type"], []).append(acc["id"])
        by_platform.setdefault(acc["platform"], []).append(acc["id"])
    keywords = []
    if g["seo"]:
        total = sim["kw_visits"].sum(axis=1)
        for j, (kw, full) in enumerate(sim["keywords"]):
            keywords.append({"term": kw["term"], "intent": kw["intent"], "position_now": kw["position_now"],
                             "position_target": kw["position_target"],
                             "visits_per_month_at_full_ramp": pct(full),
                             "visits_total": pct(sim["kw_visits"][:, j]),
                             "share_of_seo_visits_p50": rnd(float(np.median(div(sim["kw_visits"][:, j], total))))})
    ceil = ceiling_check(opt, cfg, tot)
    dkeys = ["total_cost", "seo_visits", "visits", "leads", "mql", "cost_per_mql"]
    downside = {"label": "downside: algorithm updates or AI answers cut clicks at the same ranking",
                "source": g["downside"]["source"],
                "results": {k: pct(down["tot"][k]) for k in dkeys if k in down["tot"]},
                "ceiling_check": ceiling_check(opt, cfg, down["tot"])}
    out = {
        "id": opt["id"], "kind": "organic", "label": opt.get("label", ""), "channel": opt.get("channel", ""),
        "months": months, "main_metric": target_metric(goal, tot), "note": ORG_NOTE,
        "results": {k: pct(tot[k]) for k in ORG_ORDER if k in tot},
        "leading_indicators": {"note": LEADING_NOTE, **{k: pct(tot[k]) for k in LEADING if k in tot}},
        "per_month": per_month, "hours": hours, "accounts_by_type": by_type, "accounts_by_platform": by_platform,
        "keywords": keywords,
        "pipeline_view": None, "ceiling_check": ceil, "downside": downside,
        "sensitivity": sensitivity(goal, sim), "triggers": org_triggers(goal, opt, sim),
        "assumptions": org_assumptions_table(opt), "warnings": opt["_warnings"],
    }
    lim = dict(cfg.get("ceiling", {}), **opt.get("ceiling", {})).get("cost_per_mql")
    if goal == "growth" and lim:
        out["month_under_ceiling"] = month_under_ceiling(sim["cum"], lim)
    return out


def combine(goal, paid, org):
    """Per-run sum of a paid part and an organic part (independent random streams)."""
    p, o = paid["tot"], org["tot"]
    tot = {"spend": p["spend"], "total_cost": p["total_cost"] + o["total_cost"],
           "visits": p["clicks"] + o["visits"]}
    if "leads" in p and "leads" in o:
        tot["leads"] = p["leads"] + o["leads"]
        tot["cpl"] = div(tot["total_cost"], tot["leads"])
    if goal == "growth":
        tot["mql"] = p["mql"] + o["mql"]
        tot["cost_per_mql"] = div(tot["total_cost"], tot["mql"])
        tot["cost_per_mql_total"] = tot["cost_per_mql"]
    S = {f"paid.{k}": v for k, v in paid["S"].items()}
    S.update({f"organic.{k}": v for k, v in org["S"].items()})
    return {"S": S, "tot": tot}


MIX_SUM = ("spend", "impressions", "clicks", "new_visitors", "leads", "mql", "team_hours", "team_cost", "total_cost")


def combine_paid(goal, sims, ids):
    """Per-run sum of the paid parts of a channel mix (independent random streams)."""
    tot = {k: sum(s["tot"][k] for s in sims) for k in MIX_SUM if all(k in s["tot"] for s in sims)}
    tot["ctr"] = div(tot["clicks"], tot["impressions"])
    tot["cpc"] = div(tot["spend"], tot["clicks"])
    tot["cpm"] = div(tot["spend"] * 1000, tot["impressions"])
    if "leads" in tot:
        tot["cpl"] = div(tot["spend"], tot["leads"])
    if "new_visitors" in tot:
        tot["cost_per_new_visitor"] = div(tot["spend"], tot["new_visitors"])
    if goal == "growth":
        tot["cost_per_mql"] = div(tot["spend"], tot["mql"])
        if "total_cost" in tot:
            tot["cost_per_mql_total"] = div(tot["total_cost"], tot["mql"])
    S = {f"{i}.{k}": v for i, s in zip(ids, sims) for k, v in s["S"].items()}
    return {"S": S, "tot": tot}


RATIO_KEYS = ("ctr", "cpc", "cpm", "cpl", "cost_per_new_visitor", "cost_per_mql", "cost_per_mql_total", "frequency", "reach")


def apply_gates(parts, sims):
    """Zero a gated part in the runs where its gating part missed the gate (it never launches there)."""
    by_id = {p["id"]: s for p, s in zip(parts, sims)}
    for part, s in zip(parts, sims):
        other = part.get("_gate_part")
        if other is None:
            continue
        gate, rec = part["gate"], by_id[other["id"]]["rec"]
        d = min(gate["day"] - other["start_day"], rec["spend"].shape[1] - 1)
        mql, spend = rec["mql"][:, d], rec["spend"][:, d]
        ok = np.ones(mql.shape, dtype=bool)
        if "min_mql" in gate:
            ok &= mql >= float(gate["min_mql"])
        if "max_cost_per_mql" in gate:
            ok &= np.nan_to_num(div(spend, mql), nan=np.inf) <= float(gate["max_cost_per_mql"])
        for k, v in s["tot"].items():
            s["tot"][k] = np.where(ok, v, np.nan if k in RATIO_KEYS else 0)
        for k in ("spend", "impr", "clicks", "leads", "mql"):
            s["rec"][k] = np.where(ok[:, None], s["rec"][k], 0)
        s["released"] = ok
    return sims


def prepare_mix(opt, oid, cfg, shared, goal, total_basis):
    """A channel mix: one or more paid parts (one part = a single-channel option, V97), each with its own budget, days, start day and optional gate."""
    parts = opt["mix"]
    if not isinstance(parts, list) or not parts or not all(isinstance(p, dict) for p in parts):
        raise InputError(f"{oid}: 'mix' needs a list of paid parts (one part is a single-channel option).")
    for i, part in enumerate(parts):
        part["id"] = f"{oid}/{part.get('id') or i + 1}"
        part["kind"] = "paid"
        prepare_paid(part, cfg, shared, goal)
        part["_total_basis"] = total_basis
        start = part.setdefault("start_day", 1)
        if not isinstance(start, int) or start < 1:
            raise InputError(f"{part['id']}: start_day must be a whole number from 1.")
    short = {p["id"].rsplit("/", 1)[1]: p for p in parts}
    for part in parts:
        gate = part.get("gate")
        if gate is None:
            continue
        other = short.get(str(gate.get("part")))
        if other is None or other is part:
            raise InputError(f"{part['id']}: gate.part must name another part of the mix.")
        if not isinstance(gate.get("day"), int) or not other["start_day"] <= gate["day"] < part["start_day"]:
            raise InputError(f"{part['id']}: gate.day must be a day the gating part runs, before this part starts.")
        if "min_mql" not in gate and "max_cost_per_mql" not in gate:
            raise InputError(f"{part['id']}: a gate needs min_mql and/or max_cost_per_mql.")
        part["_gate_part"] = other
    opt["budget"] = sum(float(p["budget"]) for p in parts)
    opt["days"] = max(p["start_day"] - 1 + int(p["days"]) for p in parts)
    opt.setdefault("channel", " + ".join(p.get("channel", "") for p in parts))
    opt["_warnings"] = ([f"{p['id']}: {w}" for p in parts for w in p["_warnings"]]
                        + ["combined = the channels added up per run; no synergy between them is modelled."])


def simulate_mix(opt, goal, runs, seed):
    """The parts of a channel mix, gated, and their per-run sum."""
    sims = apply_gates(opt["mix"], [simulate_option(p, goal, runs, seed) for p in opt["mix"]])
    return sims, combine_paid(goal, sims, [p["id"].rsplit("/", 1)[1] for p in opt["mix"]])


def summarise_mix(opt, cfg, runs, seed):
    goal, parts = cfg["goal"], opt["mix"]
    sims, both = simulate_mix(opt, goal, runs, seed)
    tot = both["tot"]
    return {
        "id": opt["id"], "kind": "paid", "label": opt.get("label", ""), "channel": opt.get("channel", ""),
        "buying": "mix", "budget": opt["budget"], "days": opt["days"], "daily_budget": rnd(opt["budget"] / opt["days"]),
        "main_metric": target_metric(goal, tot),
        "results": {k: pct(tot[k]) for k in ORDER if k in tot},
        "note": "Channel mix: each channel runs with its own budget and assumptions; results are added up per run. "
                "No synergy between channels is modelled.",
        "mix": [dict(summarise_option(p, cfg, s), share=rnd(float(p["budget"]) / opt["budget"]),
                     start_day=p["start_day"],
                     **({"gate": p["gate"], "released_share": rnd(float(s["released"].mean()))} if "released" in s else {}))
                for p, s in zip(parts, sims)],
        "pipeline_view": None,
        "ceiling_check": ceiling_check(opt, cfg, tot),
        "stop_rules": [], "fatigue": None, "ab": None,
        "sensitivity": sensitivity(goal, both),
        "triggers": [],
        "assumptions": [dict(a, part=p["id"]) for p in parts for a in assumptions_table(p)],
        "warnings": opt["_warnings"],
    }


def summarise_mixed(opt, cfg, runs, seed):
    goal = cfg["goal"]
    psim = simulate_mix(opt["paid"], goal, runs, seed)[1] if opt["paid"].get("mix") else simulate_option(opt["paid"], goal, runs, seed)
    osim = simulate_organic(opt["organic"], goal, runs, seed)
    odown = simulate_organic(opt["organic"], goal, runs, seed, downside=True)
    both, both_down = combine(goal, psim, osim), combine(goal, psim, odown)
    paid_s = summarise_mix(opt["paid"], cfg, runs, seed) if opt["paid"].get("mix") else summarise_option(opt["paid"], cfg, psim)
    org_s = summarise_organic(opt["organic"], cfg, osim, odown)
    share = {}
    if goal == "growth":
        share["organic_share_of_mql_p50"] = rnd(float(np.nanmedian(div(osim["tot"]["mql"], both["tot"]["mql"]))))
    share["organic_share_of_cost_p50"] = rnd(float(np.median(div(osim["tot"]["total_cost"],
                                                                 both["tot"]["total_cost"]))))
    return {
        "id": opt["id"], "kind": "mixed", "label": opt.get("label", ""), "channel": opt.get("channel", ""),
        "main_metric": target_metric(goal, both["tot"]),
        "horizon": {"paid_days": opt["paid"]["days"], "organic_months": opt["organic"]["_org"]["months"]},
        "note": ("Combined = paid part + organic part, added up per run, on the total-cost basis. "
                 "No synergy is modelled. The paid part runs its days; the organic part its months."),
        "results": {k: pct(both["tot"][k]) for k in MIXED_ORDER if k in both["tot"]},
        "shares": share,
        "parts": {"paid": paid_s, "organic": org_s},
        "pipeline_view": None,
        "ceiling_check": ceiling_check(opt, cfg, both["tot"]),
        "downside": {"label": "downside: organic part in its downside scenario, paid part unchanged",
                     "results": {k: pct(both_down["tot"][k]) for k in MIXED_ORDER if k in both_down["tot"]},
                     "ceiling_check": ceiling_check(opt, cfg, both_down["tot"])},
        "sensitivity": sensitivity(goal, both),
        "warnings": opt["_warnings"],
    }


def summarise_any(opt, cfg, runs, seed):
    if opt["kind"] == "paid" and opt.get("mix"):
        s = summarise_mix(opt, cfg, runs, seed)
    elif opt["kind"] == "paid":
        s = summarise_option(opt, cfg, simulate_option(opt, cfg["goal"], runs, seed))
    elif opt["kind"] == "organic":
        sim = simulate_organic(opt, cfg["goal"], runs, seed)
        s = summarise_organic(opt, cfg, sim, simulate_organic(opt, cfg["goal"], runs, seed, downside=True))
    else:
        s = summarise_mixed(opt, cfg, runs, seed)
    s["deal_breakeven"] = deal_breakeven(cfg, s)
    return s


def comparison(goal, summaries, pipeline=False, mode="paid"):
    if pipeline:
        keys = ["sql", "cost_per_sql", "opportunities", "pipeline_value", "roi_pipeline"]
    elif mode != "paid" and goal == "growth":
        keys = ["total_cost", "leads", "cpl", "mql", "cost_per_mql_total"]
    elif mode != "paid":
        keys = ["total_cost", "impressions", "visits", "clicks", "new_visitors"]
    elif goal == "growth":
        keys = ["spend", "clicks", "leads", "cpl", "mql", "cost_per_mql"]
    else:
        keys = ["spend", "impressions", "reach", "frequency", "clicks", "new_visitors", "cpm"]
    rows = []
    for k in keys:
        row = {"metric": k}
        for s in summaries:
            res = (s["pipeline_view"] or {}).get("results", {}) if pipeline else s["results"]
            row[s["id"]] = res.get(k)
        if any(row[s["id"]] for s in summaries):
            rows.append(row)
    return rows


def new_visitors_by_day(sim):
    """Cumulative new visitors per run and day: clicks so far x the run's new-visitor share (its expected
    value; the summary draws the final count Binomially, so day N is within rounding of it). None when
    the option has no new-visitor share (growth runs)."""
    share = sim["S"].get("new_visitor_share")
    if share is None:
        return None
    return np.round(sim["rec"]["clicks"] * np.asarray(share, dtype=float).reshape(-1, 1))


def daily_report(opt, cfg, sim):
    rec = sim["rec"]
    runs, days = rec["spend"].shape
    cpl = div(rec["spend"], rec["leads"])
    cpm_ql = div(rec["spend"], rec["mql"])
    has_mql = "lead_to_mql" in sim["S"]
    ctr = div(rec["clicks"], rec["impr"])
    cpc = div(rec["spend"], rec["clicks"])
    nvd = new_visitors_by_day(sim)
    per_day = []
    for d in range(days):
        row = {"day": d + 1}
        if nvd is not None:
            row["new_visitors"] = pct(nvd[:, d])
        for k, arr in (("spend", rec["spend"]), ("impressions", rec["impr"]), ("clicks", rec["clicks"]),
                       ("leads", rec["leads"]), ("mql", rec["mql"]), ("ctr", ctr), ("cpc", cpc), ("cpl", cpl),
                       ("cost_per_mql", cpm_ql), ("fatigue", rec["fatigue"])):
            if k in ("leads", "cpl") and "click_to_lead" not in sim["S"]:
                continue
            if k in ("mql", "cost_per_mql") and not has_mql:
                continue
            row[k] = pct(arr[:, d])
        per_day.append(row)

    ab = ab_analysis(opt, sim)
    per_run = ab.pop("_per_run") if ab else None
    if ab:
        called_by = []
        for d in range(1, days + 1):
            called_by.append(rnd(((per_run["day"] > 0) & (per_run["day"] <= d)).mean()))
        ab["share_called_by_day"] = called_by

    if has_mql:
        key, ranked_by = rec["mql"][:, -1], "total MQL"
    elif "click_to_lead" in sim["S"]:
        key, ranked_by = rec["leads"][:, -1], "total leads"
    else:
        key, ranked_by = rec["clicks"][:, -1], "total clicks"
    order = np.argsort(key, kind="stable")
    paths = {}
    rules = opt.get("stop_rules", [])
    fat = opt.get("fatigue") or {}
    for name, q in (("p10", 0.1), ("p50", 0.5), ("p90", 0.9)):
        r = int(order[int(q * (runs - 1))])
        log = []
        warned = refreshed = False
        prev = {"spend": 0, "impr": 0, "clicks": 0, "leads": 0, "mql": 0}
        for d in range(days):
            ev = []
            for rule, fired in zip(rules, sim["fired"]):
                if fired[r] == d + 1:
                    ev.append(f"stop rule {rule.get('id')} fired ({rule.get('action', 'pause')})")
            fv = rec["fatigue"][r, d]
            if fat and not warned and fv < float(fat.get("warn_at", 0.85)):
                warned = True
                ev.append("fatigue warn: prepare new creative")
            if fat and not refreshed and fv < float(fat.get("refresh_at", 0.7)):
                refreshed = True
                ev.append("fatigue: refresh creative now")
            if per_run is not None and per_run["day"][r] == d + 1:
                ev.append(f"A/B winner called: {per_run['winner'][r]}")
            cur = {k: rec[k][r, d] for k in prev}
            log.append({"day": d + 1, "spend": rnd(cur["spend"] - prev["spend"]),
                        "impressions": int(cur["impr"] - prev["impr"]), "clicks": int(cur["clicks"] - prev["clicks"]),
                        "leads": int(cur["leads"] - prev["leads"]), "mql": int(cur["mql"] - prev["mql"]),
                        "cum_spend": rnd(cur["spend"]), "cum_leads": int(cur["leads"]),
                        "cum_mql": int(cur["mql"]),
                        "cum_ctr": rnd(cur["clicks"] / cur["impr"]) if cur["impr"] else None,
                        "cum_cpl": rnd(cur["spend"] / cur["leads"]) if cur["leads"] else None,
                        "cum_cost_per_mql": rnd(cur["spend"] / cur["mql"]) if cur["mql"] else None,
                        "fatigue": rnd(fv), "events": ev})
            prev = cur
        paths[name] = {"run": r, "ranked_by": ranked_by,
                       "ab_winner": per_run["winner"][r] if per_run is not None else None, "days": log}
    return {"id": opt["id"], "days": days, "per_day": per_day, "paths": paths, "ab": ab,
            "stop_rules": stop_rule_summary(opt, sim), "fatigue": fatigue_summary(opt, sim),
            "warnings": opt["_warnings"]}


def daily_report_mix(opt, sims):
    """Day by day for a channel mix: cumulative spend, clicks, leads and MQLs added up per run over the
    parts (the same runs and seed as the summary, so day N's totals match its results). One part's
    events (A/B, stop rules, fatigue) stay in its own '<option>/<part>' play-out."""
    keys = [k for k in ("spend", "impr", "clicks", "leads", "mql") if all(k in s["rec"] for s in sims)]
    days = opt["days"]

    def on_calendar(part, arr):  # cumulative: 0 before the part starts, held at its total after it ends
        before = part["start_day"] - 1
        return np.pad(arr, ((0, 0), (before, days - before - arr.shape[1])), mode="edge") * \
            (np.arange(days) >= before)[None, :]
    rec = {k: sum(on_calendar(p, s["rec"][k]) for p, s in zip(opt["mix"], sims)) for k in keys}
    nvs = [new_visitors_by_day(s) for s in sims]
    if all(v is not None for v in nvs):  # awareness mix: new visitors added up over the parts
        rec["new_visitors"] = sum(on_calendar(p, v) for p, v in zip(opt["mix"], nvs))
        keys = keys + ["new_visitors"]
    days = rec["spend"].shape[1]
    names = {"impr": "impressions"}
    per_day = []
    for d in range(days):
        row = {"day": d + 1}
        for k in keys:
            row[names.get(k, k)] = pct(rec[k][:, d])
        if "leads" in rec:
            row["cpl"] = pct(div(rec["spend"][:, d], rec["leads"][:, d]))
        if "mql" in rec:
            row["cost_per_mql"] = pct(div(rec["spend"][:, d], rec["mql"][:, d]))
        per_day.append(row)
    return {"id": opt["id"], "days": days, "per_day": per_day, "parts": [p["id"] for p in opt["mix"]],
            "note": "Channel mix: the parts added up per run, day by day on the mix's calendar (a part counts "
                    "from its start_day; a gated part only in released runs). Each part's own play-out "
                    "(A/B, stop rules, fatigue) is in '<option>/<part>', on its own days.",
            "start_days": {p["id"]: p["start_day"] for p in opt["mix"]},
            "warnings": opt.get("_warnings", [])}


# ------------------------------------------------------------------ cli ---

# ------------------------------------------------------------------ balance ---
# V79-V82 (docs/research/plan-balancing.md): before checkpoint 2 the plan's levers (channel shares, duration,
# budget, target) are balanced so the plan reaches its key-metric target in at least 70% of runs. Owner locks hold,
# and no channel spends above its researched capacity (search or inventory volume).

SHARE_STEP = 0.05                    # design choice (plan-balancing.md): 5-point share steps
DAY_FACTORS = (0.75, 1.0, 1.25, 1.5)  # design choice: duration x0.75 to x1.5, within the research limits
BUDGET_FACTORS = (1.0, 0.9, 0.75, 0.6, 0.5)  # spend less than the cap, never more (a budget lock is a cap)
LOOSEN_BUDGET = (1.25, 1.5, 2.0)


def round_up_target(x):
    """V81: a target the run sets is rounded up, so the chance stays at or above 70%: the next 1 under 100,
    the next 10 under 1,000, the next 50 above (owner's decision, plan-balancing.md question 5)."""
    step = _target_step(x)
    return int(math.ceil(x / step - 1e-9) * step)


def _target_step(x):
    return 1 if x < 100 else 10 if x < 1000 else 50


def target_reaching(ev, r):
    """The rounded-up 70% level of plan r, one step higher while its own chance is still under 70%
    (results come in whole units, so many runs can sit exactly on the level)."""
    t = float(round_up_target(r["target_at_70"]))
    for _ in range(20):
        x = ev(r["shares"], r["day_f"], r["budget_f"], t)
        if x["chance"] >= BAR:
            return t, x
        t += _target_step(t)
    return t, x


def _paid_parts(opt):
    """The paid parts whose budget the balance moves: a mix's parts, or the one paid block."""
    paid = opt.get("paid") if opt.get("kind") == "mixed" else opt
    if not isinstance(paid, dict):
        return None, []
    return paid, (paid.get("mix") if paid.get("mix") else [paid])


def _part_id(p, i):
    return str(p.get("id") or p.get("channel") or i + 1)


def _shape(opt, shares, day_f, budget_f):
    """A copy of the raw option with paid shares, duration and budget changed. shares: {part id: share}."""
    o = json.loads(json.dumps(opt))
    paid, parts = _paid_parts(o)
    if not parts:
        return o
    total = sum(float(p["budget"]) for p in parts) * budget_f
    keep = []
    for i, p in enumerate(parts):
        sh = shares.get(_part_id(p, i), 0.0)
        if sh <= 1e-9:
            continue
        p["budget"] = round(total * sh, 2)
        p["days"] = max(1, int(round(int(p["days"]) * day_f)))
        if p.get("start_day", 1) > 1:
            p["start_day"] = 1 + int(round((p["start_day"] - 1) * day_f))
        if isinstance(p.get("gate"), dict) and isinstance(p["gate"].get("day"), int):
            p["gate"]["day"] = max(1, min(p["start_day"] - 1, int(round(p["gate"]["day"] * day_f))))
        keep.append(p)
    ids = {str(p.get("id")) for p in keep}
    for p in keep:
        if isinstance(p.get("gate"), dict) and str(p["gate"].get("part")) not in ids:
            p.pop("gate")  # the gating channel was dropped
    if paid.get("mix"):
        if len(keep) == 1:
            one = keep[0]
            for k in ("mix", "budget", "days"):
                paid.pop(k, None)
            one.pop("start_day", None)
            one.pop("gate", None)
            paid.update({k: v for k, v in one.items() if k != "id"})
        else:
            paid["mix"] = keep
            paid.pop("budget", None)
            paid.pop("days", None)
    return o


def _plan_of(opt):
    paid, parts = _paid_parts(opt)
    total = sum(float(p["budget"]) for p in parts) or 1.0
    return {_part_id(p, i): float(p["budget"]) / total for i, p in enumerate(parts)}, total, \
        max((int(p.get("start_day", 1)) - 1 + int(p["days"]) for p in parts), default=None)


def _share_vectors(base, must_use):
    """The plan's shares, and each part's share moved in 5-point steps (the others keep their ratio)."""
    ids, out = list(base), [dict(base)]
    if len(ids) < 2:
        return out
    for i in ids:
        rest = sum(v for k, v in base.items() if k != i)
        lo = SHARE_STEP if i in must_use else 0.0
        for n in range(int(round(lo / SHARE_STEP)), int(round(1 / SHARE_STEP))):
            s = n * SHARE_STEP
            v = {k: (s if k == i else (1 - s) * (base[k] / rest if rest else 1 / (len(ids) - 1))) for k in ids}
            if any(v[k] <= 1e-9 for k in must_use if k in v):
                continue
            if sum(1 for x in v.values() if x > 1e-9) == 0:
                continue
            out.append(v)
    seen, uniq = set(), []
    for v in out:
        key = tuple(round(v[k], 3) for k in ids)
        if key not in seen:
            seen.add(key)
            uniq.append(v)
    return uniq


def _within_capacity(shares, total, days, base_days, base_shares, capacity):
    """V80: each channel's spend at or under its researched capacity, scaled by duration; a channel with no
    researched capacity stays at or under the strategist's share (plan-balancing.md, condition 1)."""
    for k, sh in shares.items():
        cap = capacity.get(k)
        if isinstance(cap, dict) and cap.get("spend") is not None:
            if total * sh > cap["spend"] * days / float(cap.get("days") or base_days) + 0.5:
                return False
        elif sh > base_shares.get(k, 0) + 1e-6:
            return False
    return True


DEFAULT_FLOOR = 15  # V98: results a channel needs before it can be judged


def lever(v, name, end="low"):
    """V97: a balance lever number may be a range {low, high}; the balance uses the cautious end."""
    if isinstance(v, dict) and "low" in v and "high" in v:
        try:
            lo, hi = float(v["low"]), float(v["high"])
        except (TypeError, ValueError):
            raise InputError(f"{name}: low and high must be numbers.")
        if lo > hi:
            raise InputError(f"{name}: low ({lo}) is above high ({hi}).")
        return lo if end == "low" else hi
    if v is None or (isinstance(v, (int, float)) and not isinstance(v, bool)):
        return v
    raise InputError(f"{name}: give a number or {{\"low\", \"high\"}}.")


def balance_input(path):
    with open(path, encoding="utf-8") as fh:
        raw = json.load(fh)
    b = raw.get("balance")
    if not isinstance(b, dict):
        raise InputError("--balance needs a 'balance' block (option, metric, locks, capacity; see the "
                         "campaign-simulation skill).")
    opts = raw.get("options") or []
    opt = next((o for o in opts if o.get("id") == b.get("option")), opts[0] if opts else None)
    if not opt:
        raise InputError("give the option to balance.")
    metric = b.get("metric") or ("cost_per_mql" if raw.get("goal") == "growth" else "cost_per_new_visitor")
    target = (raw.get("ceiling") or {}).get(metric)
    if not isinstance(target, (int, float)):
        raise InputError(f"ceiling.{metric} must be the target (the owner's, or research's starting figure).")
    locks = b.get("locks") or {}
    for k in ("budget", "target", "days"):
        if k not in locks:
            raise InputError(f"balance.locks.{k} must be given (true when Setup gave a number).")
    # V97: numbers or {low, high}: capacity spend and days.max at the low end, capacity days and days.min at the high
    cap = {}
    for k, c in (b.get("capacity") or {}).items():
        if not isinstance(c, dict):
            raise InputError(f"balance.capacity.{k}: give {{\"spend\", \"days\", \"source\"}}.")
        c = dict(c, spend=lever(c.get("spend"), f"balance.capacity.{k}.spend"),
                 days=lever(c.get("days"), f"balance.capacity.{k}.days", "high"))
        if isinstance((b["capacity"][k]).get("spend"), dict):
            c["_range"] = {e: float(b["capacity"][k]["spend"][e]) for e in ("low", "high")}
        cap[k] = c
    lim = b.get("days") or {}
    floor = (raw.get("floor") or {}).get("min_conversions", (b.get("floor") or {}).get("min_conversions"))
    b = dict(b, capacity=cap, days=dict(lim, min=lever(lim.get("min"), "balance.days.min", "high"),
                                        max=lever(lim.get("max"), "balance.days.max")),
             _floor=lever(floor, "floor.min_conversions", "high") if floor is not None else DEFAULT_FLOOR)
    return raw, opt, b, metric, float(target), locks


class Balancer:
    def __init__(self, raw, opt, metric, runs, seed):
        self.raw, self.opt, self.metric, self.runs, self.seed = raw, opt, metric, runs, seed
        self.n = 0

    def evaluate(self, o, target):
        """Simulate one shaped option; chance at the target, the 70% level, P50 and volume."""
        cfg = json.loads(json.dumps({k: v for k, v in self.raw.items() if k != "balance"}))
        cfg["options"] = [json.loads(json.dumps(o))]
        cfg["ceiling"] = dict(cfg.get("ceiling") or {}, **{self.metric: target})
        cfg = prepare_input(cfg)
        self.n += 1
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            s = summarise_any(cfg["options"][0], cfg, self.runs, self.seed)
        part = (s.get("parts") or {}).get("paid") or s  # a mixed option is judged on its paid part, as the card is
        cc = (part.get("ceiling_check") or {}).get(self.metric) or (s.get("ceiling_check") or {}).get(self.metric)
        if not cc:
            raise InputError(f"the simulation gives no {self.metric} for option {o.get('id')}.")
        vol_key = "mql" if self.metric.endswith("mql") else "new_visitors" if "visitor" in self.metric else "clicks"
        vol = ((part.get("results") or {}).get(vol_key) or {}).get("p50")
        return {"chance": cc["prob_under_ceiling"], "target_at_70": cc["target_at_70"], "p50": cc["p50"],
                "volume": vol, "volume_metric": vol_key,
                "part_volumes": [((r.get("results") or {}).get(vol_key) or {}).get("p50") for r in part.get("mix") or [part]]}


def _describe(opt, shares, day_f, budget_f, base_total, base_days, capacity, plan=None, floor=DEFAULT_FLOOR):
    parts = []
    _, ps = _paid_parts(opt)
    for i, p in enumerate(ps):
        k = _part_id(p, i)
        if shares.get(k, 0) <= 1e-9:
            continue
        row = {"part": k, "channel": p.get("channel"), "share": rnd(shares[k]),
               "budget": round(base_total * budget_f * shares[k])}
        if plan and k in (plan.get("part_volume") or {}):  # V98: what the channel buys at this share
            v = plan["part_volume"][k]
            row.update(results_p50=v, results_metric=plan["volume_metric"],
                       under_floor=v is None or v < floor)
        cap = capacity.get(k)
        if isinstance(cap, dict) and cap.get("spend") is not None:
            scale = base_days * day_f / float(cap.get("days") or base_days)
            row["capacity"] = round(cap["spend"] * scale)
            row["capacity_source"] = cap.get("source") or "MISSING"
            if cap.get("_range"):  # V97: a researched range; the balance capped with its low end
                row["capacity_range"] = {"low": round(cap["_range"]["low"] * scale),
                                         "high": round(cap["_range"]["high"] * scale)}
        else:
            row["capacity"] = None
            row["capacity_source"] = "none researched: held at the plan's share"
        parts.append(row)
    return {"budget": round(base_total * budget_f), "days": int(round(base_days * day_f)) if base_days else None,
            "parts": parts}


def run_balance(input_path, runs=DEFAULT_RUNS, seed=DEFAULT_SEED, option=None, at_target=None):
    """V79; V135: with more than one option in the input, every other option (a funnel shape) is balanced too, at the
    plan's final target with the target held, and out["funnels"] has one row per option. option/at_target: that pass."""
    raw, opt, b, metric, target, locks = balance_input(input_path)
    if option is not None:
        opt = next(o for o in raw["options"] if o.get("id") == option)
    if at_target is not None:  # the same target as the plan, so the funnels compare side by side
        target, locks = float(at_target), dict(locks, target=True)
    bal = Balancer(raw, opt, metric, runs, seed)
    capacity = b.get("capacity") or {}
    must_use = [str(x) for x in b.get("must_use") or []]
    base_shares, base_total, base_days = _plan_of(opt)
    part_ids = [_part_id(p, i) for i, p in enumerate(_paid_parts(opt)[1])]
    floor = b["_floor"]
    lim = b.get("days") or {}
    day_fs = [1.0] if locks["days"] or not base_days else [
        f for f in DAY_FACTORS if (lim.get("min") or 0) <= base_days * f <= (lim.get("max") or 1e9)] or [1.0]
    budget_fs = [1.0] if locks["budget"] == "fixed" else list(BUDGET_FACTORS)
    shares_all = _share_vectors(base_shares, must_use) if base_days else [base_shares]
    if not base_days:  # organic only: nothing to move but the target
        day_fs, budget_fs = [1.0], [1.0]
    plans = {}

    def ok(sh, df, bf):
        return _within_capacity(sh, base_total * bf, base_days * df, base_days, base_shares, capacity) if base_days else True

    def ev(sh, df, bf, t=target):
        key = (tuple(round(sh[k], 3) for k in sorted(sh)), df, bf, t)
        if key not in plans:
            r = bal.evaluate(_shape(opt, sh, df, bf), t)
            r["part_volume"] = dict(zip([k for k in part_ids if sh.get(k, 0) > 1e-9], r.pop("part_volumes")))
            r.update(shares=sh, day_f=df, budget_f=bf, target=t,
                     dist=sum(abs(sh.get(k, 0) - base_shares[k]) for k in base_shares) + abs(df - 1) + abs(bf - 1))
            plans[key] = r
        return plans[key]

    start = ev(base_shares, 1.0, 1.0)
    # Stage 1: shares x duration at the full budget; stage 2: the best of them at lower budgets.
    stage1 = [ev(sh, df, 1.0) for sh in shares_all for df in day_fs if ok(sh, df, 1.0)]
    best = sorted(stage1, key=lambda r: -r["chance"])[:5] + sorted(stage1, key=lambda r: -(r["volume"] or 0))[:3]
    for r in best:
        for bf in budget_fs[1:]:
            if ok(r["shares"], r["day_f"], bf):
                ev(r["shares"], r["day_f"], bf)
    tried = [r for r in plans.values() if r["target"] == target and ok(r["shares"], r["day_f"], r["budget_f"])]
    reach = [r for r in tried if r["chance"] >= BAR]
    def most(rs):  # V79: the most results at P50; within 2% or one result (noise) the plan nearest the strategist's
        top = max(r["volume"] or 0 for r in rs)
        return sorted([r for r in rs if (r["volume"] or 0) >= top - max(0.02 * top, 1)], key=lambda r: r["dist"])[0]
    out = {"metric": metric, "bar": BAR, "target": target, "locks": locks, "must_use": must_use,
           "start": dict(_describe(opt, base_shares, 1.0, 1.0, base_total, base_days, capacity, start, floor),
                         **{k: start[k] for k in ("chance", "target_at_70", "p50", "volume", "volume_metric")}),
           "plans_tried": bal.n, "runs": runs, "seed": seed}
    if reach:
        pick, blocked = most(reach), None
    elif not locks["target"]:
        pick, blocked = most(tried), None
    else:  # the locks rule out 70%: the plan with the most results stays the plan; the best chance is reported
        pick, blocked = most(tried), sorted(tried, key=lambda r: (-r["chance"], r["dist"]))[0]
    final_target = target
    if not locks["target"]:  # V81: the run's target is the chosen plan's 70% level, rounded up
        final_target, pick = target_reaching(ev, pick)
    out["pick"] = dict(_describe(opt, pick["shares"], pick["day_f"], pick["budget_f"], base_total, base_days, capacity,
                                 pick, floor),
                       **{k: pick[k] for k in ("chance", "target_at_70", "p50", "volume", "volume_metric")})
    out["target_set"] = final_target if not locks["target"] else None
    out["reaches"] = pick["chance"] >= BAR
    out["changes"] = _changes(out["start"], out["pick"], target, final_target)
    out["blocked"] = _loosen(bal, opt, pick, blocked, target, locks, b, base_days, ev, ok) if blocked else None
    out["alternatives"] = []
    if not blocked and pick["day_f"] != 1.0:  # the plan at its planned duration, for "keep N days"
        same = [r for r in tried if r["day_f"] == 1.0]
        if same:
            alt = sorted(same, key=lambda r: (-r["chance"], r["dist"]))[0] if locks["target"] else most(same)
            t, alt = (target, alt) if locks["target"] else target_reaching(ev, alt)
            if alt["chance"] >= BAR:
                out["alternatives"].append(dict(
                    _describe(opt, alt["shares"], 1.0, alt["budget_f"], base_total, base_days, capacity, alt, floor),
                    kind="keep_days", target=t, **{k: alt[k] for k in ("chance", "target_at_70", "volume")}))
    out["choices"] = _choices(out)
    out["floor"] = floor
    out["flags"] = floor_flags(out, raw.get("currency", "EUR"))
    if option is None and len(raw.get("options") or []) > 1:
        judged = out["target_set"] or target
        out["funnels"] = [funnel_row(opt, out, judged)] + [
            funnel_row(o, run_balance(input_path, runs, seed, o.get("id"), judged), judged)
            for o in raw["options"] if o is not opt]
    return out


def funnel_row(opt, r, target):
    """V135: one funnel's row for 06-strategy.json data.funnels, as the balance gives it."""
    p = r["pick"]
    return {"id": opt.get("id"), "label": opt.get("label"), "target": target, "chance": p["chance"],
            "volume": p["volume"], "volume_metric": p["volume_metric"], "cost_per_result_p50": p["p50"],
            "budget": p["budget"], "days": p["days"], "reaches": p["chance"] >= BAR}


RESULT_WORDS = {"mql": "MQLs", "new_visitors": "new visitors", "clicks": "clicks"}


def money(v, cur="EUR"):
    return "%s%s" % ({"EUR": "€", "USD": "$", "GBP": "£"}.get(cur, cur + " "), "{:,}".format(int(round(v))))


def floor_flags(out, cur):
    """V98: a plain line for each channel of the pick and the alternatives that buys fewer results than the floor."""
    lines = []
    for name, plan in [("", out["pick"])] + [(f"{a.get('kind', 'alternative')} plan: ", a) for a in out["alternatives"]]:
        for p in plan["parts"]:
            if p.get("under_floor"):
                n = "no" if p["results_p50"] is None else f"about {round(p['results_p50'])}"
                lines.append(f"{name}{p['channel'] or p['part']}: {round(100 * p['share'])}% ({money(p['budget'], cur)}) "
                             f"buys {n} {RESULT_WORDS.get(p['results_metric'], p['results_metric'])}; under the "
                             f"{out['floor']:g} needed to judge it. Drop it or keep it as a probe.")
    return lines


def _changes(start, pick, target, final_target):
    ch = []
    a = {p["part"]: p for p in start["parts"]}
    b = {p["part"]: p for p in pick["parts"]}
    for k in list(a) + [k for k in b if k not in a]:
        sa, sb = (a.get(k) or {}).get("share", 0), (b.get(k) or {}).get("share", 0)
        if abs((sa or 0) - (sb or 0)) >= 0.01:
            ch.append({"lever": "share", "part": k, "from": sa, "to": sb,
                       "capacity": (b.get(k) or {}).get("capacity"),
                       "source": (b.get(k) or a.get(k) or {}).get("capacity_source")})
    if start["days"] != pick["days"]:
        ch.append({"lever": "days", "from": start["days"], "to": pick["days"]})
    if start["budget"] != pick["budget"]:
        ch.append({"lever": "budget", "from": start["budget"], "to": pick["budget"]})
    if final_target != target:
        ch.append({"lever": "target", "from": target, "to": final_target,
                   "chance_before": start["chance"]})
    return ch


def _loosen(bal, opt, plan, best, target, locks, b, base_days, ev, ok):
    """V82: the owner's locks rule out 70%: per lock, the smallest change to the plan that reaches it."""
    sh, df, bf = plan["shares"], plan["day_f"], plan["budget_f"]
    out = {"best_chance": best["chance"], "best_p50": best["p50"], "best_volume": best["volume"],
           "best_budget": round(_plan_of(opt)[1] * best["budget_f"]),
           "best_days": int(round(_plan_of(opt)[2] * best["day_f"])), "loosen": []}
    best = plan
    t70, r = target_reaching(ev, best)
    out["loosen"].append({"lock": "target", "value": t70, "chance": r["chance"],
                          "target_at_70": best["target_at_70"]})
    if locks["budget"] and base_days:
        hit = None
        for f in LOOSEN_BUDGET:
            if ok(sh, df, bf * f):
                r = ev(sh, df, bf * f)
                if r["chance"] >= BAR:
                    hit = {"lock": "budget", "value": round(_plan_of(opt)[1] * bf * f), "chance": r["chance"]}
                    break
        out["loosen"].append(hit or {"lock": "budget", "value": None,
                                     "note": "no budget does: more budget raises the cost per result"})
    if locks["days"] and base_days:
        hit = None
        for f in DAY_FACTORS:
            if f != 1.0 and ok(sh, f, bf):
                r = ev(sh, f, bf)
                if r["chance"] >= BAR:
                    hit = {"lock": "days", "value": int(round(base_days * f)), "chance": r["chance"]}
                    break
        out["loosen"].append(hit or {"lock": "days", "value": None, "note": "no duration does"})
    u = b.get("unknown")
    if isinstance(u, dict):
        out["unknown"] = _unknown(bal, opt, sh, df, bf, target, u)
    return out


def _unknown(bal, opt, sh, df, bf, target, u):
    """The value the biggest unknown must come in at for the plan to reach 70% at the target."""
    o = _shape(opt, sh, df, bf)
    _, parts = _paid_parts(o)
    part = next((p for i, p in enumerate(parts) if _part_id(p, i) == str(u.get("part"))), None)
    name = u.get("assumption")
    spec = ((part or {}).get("assumptions") or {}).get(name)
    if not isinstance(spec, dict) or "low" not in spec:
        return {"assumption": name, "part": u.get("part"), "value": None,
                "note": "the unknown is not a {low, high} assumption of a part in the plan"}
    lo, hi = float(spec["low"]), float(spec["high"])
    xs = [lo * (hi / lo) ** (i / 8.0) for i in range(9)] if lo > 0 else [lo + (hi - lo) * i / 8.0 for i in range(9)]
    pts = []
    for x in xs:
        spec2 = dict(spec, value=x, type="fixed")
        spec2.pop("low", None)
        spec2.pop("high", None)
        part["assumptions"][name] = spec2
        r = bal.evaluate(o, target)
        pts.append({"value": rnd(x), "chance": r["chance"]})
    part["assumptions"][name] = spec
    down = pts[0]["chance"] >= pts[-1]["chance"]  # a cost: the lower the value, the better
    edge = None
    for a, c in zip(pts, pts[1:]):
        if (a["chance"] >= BAR) != (c["chance"] >= BAR):
            w = (a["chance"] - BAR) / ((a["chance"] - c["chance"]) or 1e-9)
            edge = a["value"] + w * (c["value"] - a["value"])
            break
    if edge is None and all(p["chance"] >= BAR for p in pts):
        edge = hi if down else lo
    value = None if edge is None else (math.floor(edge / 100) * 100 if down and edge >= 1000 else
                                       math.ceil(edge / 100) * 100 if edge >= 1000 else rnd(edge))
    return {"assumption": name, "part": u.get("part"), "range": [lo, hi], "source": u.get("source") or spec.get("source"),
            "how": u.get("how"), "direction": "at or below" if down else "at or above", "value": value, "points": pts}


def _choices(out):
    """V83: checkpoint 2 offers at most 3 choices, the recommended one first; options that reach 70%, plus
    'keep my target' when the owner's locks rule it out."""
    if not out["blocked"]:
        ch = [{"id": "approve", "recommended": True, "chance": out["pick"]["chance"]}]
        for a in out["alternatives"][:1]:
            ch.append({"id": "keep_days", "days": a["days"], "target": a["target"], "chance": a["chance"],
                       "volume": a["volume"]})
        return ch
    bl, ch = out["blocked"], []
    u = bl.get("unknown") or {}
    if u.get("value") is not None:
        ch.append({"id": "test_unknown", "assumption": u["assumption"], "value": u["value"],
                   "direction": u["direction"], "how": u.get("how")})
    for l in bl["loosen"]:
        if l.get("value") is not None and l.get("chance", 0) >= BAR and len(ch) < 2:
            ch.append(dict(l, id=l["lock"]))
    ch.append({"id": "keep", "target": out["target"], "chance": out["pick"]["chance"]})
    ch[0]["recommended"] = True
    return ch[:3]


def safe_out(path):
    full = os.path.realpath(path)
    if not full.endswith(".json"):
        raise InputError("--out must be a .json file.")
    if not full.startswith(PROJECT_ROOT + os.sep):
        raise InputError(f"--out must be inside the project folder ({PROJECT_ROOT}).")
    return full


def run(input_path, runs=DEFAULT_RUNS, seed=DEFAULT_SEED, daily=None):
    if runs < MIN_RUNS:
        raise InputError(f"--runs must be at least {MIN_RUNS}.")
    cfg = load_input(input_path)
    meta = {"script": "scripts/simulate.py", "version": VERSION, "runs": runs, "seed": seed,
            "input": input_path, "goal": cfg["goal"], "generated": datetime.date.today().isoformat(),
            "currency": cfg.get("currency", "EUR"), "channel_mode": cfg["mode"], "label": "simulated",
            "notes": ["Ranges are P10/P50/P90 over the simulated runs, not forecasts.",
                      "Every assumption is listed with its source and stays an assumption until confirmed."]}
    if cfg["goal"] == "growth":
        meta["notes"].insert(1, "Growth is measured up to the MQL: cost per MQL is the main metric.")
    if any(o.get("_pipeline") for o in cfg["options"]):
        meta["notes"].append("Pipeline view (optional): pipeline value = opportunities x deal value; "
                             "it is not revenue.")
    if cfg["mode"] != "paid":
        meta["notes"].append(ORG_NOTE)
    if not daily:
        meta["notes"].append("Break-even view: " + DEAL_NOTE)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        if daily:
            opts = [o for o in cfg["options"] if o["id"] == daily] + \
                [p for o in cfg["options"] for p in (o.get("mix") or (o.get("paid") or {}).get("mix") or []) if p["id"] == daily]
            if not opts:
                raise InputError(f"no option with id '{daily}'.")
            opt = opts[0]
            if opt["kind"] == "mixed":
                meta["notes"].append("Daily mode plays out the paid part of a mixed option only; the organic "
                                     "part is in per_month of the summary output.")
                opt = opt["paid"]
            if opt.get("mix"):  # the whole mix: each part's day-by-day totals added up per run, as in the summary
                sims = apply_gates(opt["mix"], [simulate_option(p, cfg["goal"], runs, seed) for p in opt["mix"]])
                rep = daily_report_mix(opt, sims)
                # L6: each part's events in the same file: stop-rule trigger days, the fatigue days, the A/B call day
                rep["part_events"] = [{"id": p["id"], **{k: v for k, v in daily_report(p, cfg, s).items()
                                                        if k in ("stop_rules", "fatigue", "ab")}}
                                      for p, s in zip(opt["mix"], sims)]
                return {"meta": dict(meta, mode="daily"), "option": rep}
            if opt.get("kind") == "organic":
                raise InputError(f"'{daily}' is organic: there is no day-by-day mode; use per_month in the "
                                 f"summary output.")
            sim = simulate_option(opt, cfg["goal"], runs, seed)
            return {"meta": dict(meta, mode="daily"), "option": daily_report(opt, cfg, sim)}
        summaries = [summarise_any(o, cfg, runs, seed) for o in cfg["options"]]
    out = {"meta": dict(meta, mode="summary"), "ceiling": cfg.get("ceiling", {}),
           "comparison": comparison(cfg["goal"], summaries, mode=cfg["mode"])}
    if any(s["pipeline_view"] for s in summaries):
        out["pipeline_comparison"] = comparison(cfg["goal"], summaries, pipeline=True)
    out["options"] = summaries
    return out


def fmt(p):
    if not p or p.get("p50") is None:
        return "n/a"
    return f"{p['p50']} ({p['p10']}–{p['p90']})"


def print_summary(result):
    m = result["meta"]
    if m["mode"] == "daily":
        print(f"simulate.py v{m['version']} · {m['mode']} · goal {m['goal']} · {m['runs']} runs · seed {m['seed']}")
        o = result["option"]
        print(f"option {o['id']}: {o['days']} days")
        if "parts" in o:  # a channel mix: totals on the last day
            last = o["per_day"][-1]
            print(f"  parts {', '.join(o['parts'])}: day {last['day']} spend {fmt(last.get('spend'))}, "
                  f"MQL {fmt(last.get('mql'))}, cost per MQL {fmt(last.get('cost_per_mql'))}")
        for name, path in o.get("paths", {}).items():
            last = path["days"][-1]
            print(f"  {name} path: {last['cum_leads']} leads, CPL {last['cum_cpl']}, {last['cum_mql']} MQL, "
                  f"cost per MQL {last['cum_cost_per_mql']}, A/B {path['ab_winner']}")
        return
    print("\n".join(summary_lines(result)))


def p3(p):
    """'P50 412 (P10 300 – P90 650)', or n/a."""
    if not p or p.get("p50") is None:
        return "n/a"
    return f"P50 {p['p50']} (P10 {p['p10']} – P90 {p['p90']})"


def _keys(goal, res):
    """The main metric (a cost per result) and the result it counts."""
    if goal == "growth":
        return "cost_per_mql", "mql"
    vol = next(k for k in ("new_visitors", "visits", "clicks") if k in res or k == "clicks")
    return ("cost_per_new_visitor" if "cost_per_new_visitor" in res else vol), vol


def _block_lines(b, goal, ceiling):
    res = b.get("results") or {}
    metric, vol = _keys(goal, res)
    cc = (b.get("ceiling_check") or {}).get(metric) or {}
    chance = "" if cc.get("prob_under_ceiling") is None else \
        f" · chance under {ceiling.get(metric)}: {round(100 * cc['prob_under_ceiling'])}% · target_at_70 {cc['target_at_70']}"
    spend = (res.get("spend") or res.get("total_cost") or {}).get("p50")
    out = [f"  {metric}: {p3(res.get(metric))}{chance}",
           f"  {vol}: {p3(res.get(vol))} · spend P50 {spend}"]
    top = ((b.get("sensitivity") or {}).get("ranked") or [])[:3]
    if top:
        out.append("  top sensitivities: " + ", ".join(f"{t['assumption']} ({t['spearman']})" for t in top))
    for m in b.get("mix") or []:
        r = m.get("results") or {}
        out.append(f"  channel {m['id'].rsplit('/', 1)[-1]}: {vol} P50 {(r.get(vol) or {}).get('p50')}, "
                   f"{metric} P50 {(r.get(metric) or {}).get('p50')}")
    return out


def summary_lines(result):
    """X5: the short stdout summary an agent reads instead of the raw output (also --summary <out.json>)."""
    m, ceiling = result["meta"], result.get("ceiling") or {}
    lines = [f"simulate.py v{m['version']} · summary · goal {m['goal']} · {m['runs']} runs · seed {m['seed']}"]
    for o in result["options"]:
        paid = (o.get("parts") or {}).get("paid") if o.get("kind") == "mixed" else o
        size = (f"budget {paid.get('budget')}, {paid.get('days')} days" if paid and paid.get("budget") is not None
                else f"{(o.get('horizon') or {}).get('organic_months') or o.get('months')} months")
        lines.append(f"[{o['id']}] {o.get('label') or o.get('channel') or ''} · {o.get('kind')} · {size}")
        if o.get("kind") == "mixed":
            lines.append("  paid part (the result):")
        lines += _block_lines(paid or o, m["goal"], ceiling)
        if o.get("kind") == "mixed":
            metric, vol = _keys(m["goal"], o.get("results") or {})
            cc = (o.get("ceiling_check") or {}).get(metric) or {}
            lines.append(f"  combined paid + organic (organic forecast, {o['horizon']['organic_months']} months, not "
                         f"confirmed): {metric} {p3(o['results'].get(metric))}, {vol} P50 "
                         f"{(o['results'].get(vol) or {}).get('p50')}, chance {cc.get('prob_under_ceiling')}")
    n = sum(len(o.get("warnings") or []) for o in result["options"])
    if n:
        lines.append(f"{n} warnings: options[].warnings in the output file")
    return lines


def balance_lines(r):
    p = r["pick"]
    out = [f"balance: {r['plans_tried']} plans, {r['runs']} runs each · target {r['metric']} {r['target']}",
           f"  start: {round(100 * r['start']['chance'])}% at {r['target']}, 70% level {r['start']['target_at_70']}",
           f"  pick:  {round(100 * p['chance'])}% at {r['target_set'] or r['target']}, {p['volume']} {p['volume_metric']}, "
           f"budget {p['budget']}, {p['days']} days, " + ", ".join(f"{x['part']} {round(100 * x['share'])}%" for x in p["parts"])]
    for x in p["parts"]:
        rng = x.get("capacity_range")
        out.append(f"    {x['part']}: {round(100 * x['share'])}%, {x['budget']}, {x.get('results_metric', 'results')} P50 "
                   f"{x.get('results_p50')}" + (f", capacity {rng['low']}–{rng['high']} (capped at {rng['low']})" if rng else ""))
    for c in r["changes"]:
        out.append(f"  change: {c['lever']} {c.get('part', '')} {c['from']} -> {c['to']}")
    if r["blocked"]:
        out.append(f"  blocked: best {round(100 * r['blocked']['best_chance'])}% inside the locks")
    out += [f"  flag: {f}" for f in r.get("flags") or []]
    out.append("  choices: " + ", ".join(c["id"] for c in r["choices"]))
    for f in r.get("funnels") or []:  # V135: copy these rows into data.funnels
        out.append(f"  funnel {f['id']}: {round(100 * f['chance'])}% at {f['target']}, {f['volume']} {f['volume_metric']}, "
                   f"cost per result P50 {f['cost_per_result_p50']}, budget {f['budget']}, {f['days']} days")
    return out


def print_balance(r):
    print("\n".join(balance_lines(r)))


def _part_cost(results, goal):
    v = ((results or {}).get("cost_per_mql" if goal == "growth" else "cost_per_new_visitor") or {}).get("p50")
    return float(v) if isinstance(v, (int, float)) and math.isfinite(v) else float("inf")


def rebalance(input_path, changes, runs=DEFAULT_RUNS, seed=DEFAULT_SEED):
    """S2: a checkpoint-3 budget move by code. changes: {"option", "fixed": {part: amount}, "caps": {part: amount},
    "locks": [part], "rest": "cost_per_result" (cheapest part first, up to its cap) | "share" (by current budget),
    "total": amount (default: the option's total), "stop_rules": {part: [rule]} (added)}. The input file is rewritten
    with the new split and the option is simulated again; returns (output, the move)."""
    with open(input_path, encoding="utf-8") as fh:
        raw = json.load(fh)
    opts = raw.get("options") or []
    opt = next((o for o in opts if o.get("id") == changes.get("option")), opts[0] if len(opts) == 1 else None)
    if not opt:
        raise InputError("--rebalance: name the option to change (\"option\").")
    paid, parts = _paid_parts(opt)
    ids = [_part_id(p, i) for i, p in enumerate(parts)]
    fixed = {str(k): float(v) for k, v in (changes.get("fixed") or {}).items()}
    caps = {str(k): float(v) for k, v in (changes.get("caps") or {}).items()}
    locks = {str(k) for k in changes.get("locks") or []}
    for k in list(fixed) + list(caps) + list(locks) + list(changes.get("stop_rules") or {}):
        if k not in ids:
            raise InputError(f"--rebalance: no part {k!r} in option {opt['id']!r} (parts: {', '.join(ids)}).")
    before = {k: float(p["budget"]) for k, p in zip(ids, parts)}
    total = float(changes.get("total") or sum(before.values()))
    new = dict(before, **fixed)
    move = [k for k in ids if k not in fixed and k not in locks]
    for k in move:
        new[k] = min(new[k], caps.get(k, float("inf")))
    costs = {}
    if changes.get("rest", "cost_per_result") == "cost_per_result":
        cfg = load_input(input_path)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            out = summarise_any(next(o for o in cfg["options"] if o["id"] == opt["id"]), cfg, runs, seed)
        mix = ((out.get("parts") or {}).get("paid") or out).get("mix") or []
        costs = {str(m["id"]).rsplit("/", 1)[-1]: _part_cost(m.get("results"), raw.get("goal")) for m in mix}
        move.sort(key=lambda k: costs.get(k, float("inf")))
    else:
        base = sum(new[k] for k in move) or 1.0
        free = total - sum(new.values())
        for k in move:
            new[k] += free * new[k] / base
    free = total - sum(new.values())
    for k in (move if free > 0 else reversed(move)):  # more money: cheapest first; less: dearest first
        step = min(caps.get(k, float("inf")) - new[k], free) if free > 0 else -min(new[k], -free)
        new[k] += step
        free -= step
    new = {k: round(v) for k, v in new.items()}
    keep = []
    for k, p in zip(ids, parts):
        if new[k] <= 0:
            continue
        p["budget"] = new[k]
        have = {r.get("id") for r in p.get("stop_rules") or []}
        p["stop_rules"] = (p.get("stop_rules") or []) + [r for r in (changes.get("stop_rules") or {}).get(k, [])
                                                         if r.get("id") not in have]
        keep.append(p)
    if paid.get("mix"):
        paid["mix"] = keep
        if "budget" in paid:
            paid["budget"] = sum(new.values())
    with open(input_path, "w", encoding="utf-8") as fh:
        json.dump(raw, fh, indent=1, ensure_ascii=False)
    moved = {"option": opt["id"], "before": {k: round(v) for k, v in before.items()}, "after": new,
             "unspent": round(free) if free > 0.5 else 0,
             "cost_per_result_p50": {k: (None if v == float("inf") else rnd(v)) for k, v in costs.items()}}
    result = run(input_path, runs, seed)
    result["rebalance"] = moved
    return result, moved


def rebalance_lines(m, cur="EUR"):
    out = [f"rebalance {m['option']}: " + " / ".join(f"{k} {money(m['before'][k], cur)} -> {money(v, cur)}"
                                                     for k, v in m["after"].items())]
    if m["unspent"]:
        out.append(f"  flag: {money(m['unspent'], cur)} left unspent: every part is at its cap")
    return out


LIMITS = """cl-simulate input limits
- options: 1 to 3 per input, each with a unique id. goal: growth or awareness. mode: paid (default), organic or mixed;
  a paid run takes only paid options, an organic run only organic ones, a mixed run at least one mixed option.
- every assumption: {"low", "high", "source"} (P10 and P90); {"value"} only for something observed.
- paid option, required: id, budget (> 0), days (> 0), buying (cpc, cpm or flat), assumptions ctr and the cost key
  (cpc; cpm; flat: price_per_placement and impressions_per_placement); growth adds click_to_lead and lead_to_mql;
  awareness adds audience_size.
- single channel: a plain paid block, or a "mix" with one part; both run.
- channel mix: "mix": [paid parts], each with its own id, channel, buying, budget, days and assumptions.
- organic option, required: id, months (1-24), hourly_rate (top level or option), and accounts, seo or backlinks;
  seo needs downside.seo_click_loss.
- mixed option, required: id, a "paid" block (plain or mix) and an "organic" block.
- ceiling.<metric>: the target, a number (cost_per_mql for growth, cost_per_new_visitor for awareness).
- balance block (--balance): option, locks {budget, target, days} (all three), capacity per part id
  {spend, days, source}, must_use, days {min, max}, unknown {part, assumption, how}, floor {min_conversions}
  (default 15). capacity.spend, capacity.days, days.min, days.max and floor.min_conversions take a number or
  {"low", "high"}: the balance uses the cautious end (capacity spend and days.max low; capacity days, days.min and
  the floor high) and reports the capacity range. With 2-3 options (funnel shapes), every option is balanced at the
  plan's final target and the output's "funnels" has one row each (chance, volume, cost per result P50; V135).
"""


def main(argv=None):
    ap = argparse.ArgumentParser(description="Campaign Lab Monte Carlo simulation.")
    ap.add_argument("input", nargs="?")
    ap.add_argument("--out")
    ap.add_argument("--runs", type=int, default=DEFAULT_RUNS)
    ap.add_argument("--seed", type=int, default=DEFAULT_SEED)
    ap.add_argument("--daily", metavar="OPTION_ID")
    ap.add_argument("--balance", action="store_true",
                    help="balance the plan's levers to reach the target with a 70%% chance (V79)")
    ap.add_argument("--rebalance", metavar="CHANGES",
                    help="a checkpoint-3 budget move: a JSON file or inline JSON (fixed, caps, locks, rest); rewrites the input (S2)")
    ap.add_argument("--summary", metavar="OUT_JSON", help="print the short summary of an existing output file")
    ap.add_argument("--limits", action="store_true", help="print the input limits as plain text")
    a = ap.parse_args(argv)
    if a.limits:
        print(LIMITS, end="")
        return 0
    try:
        if a.summary:
            with open(a.summary, encoding="utf-8") as fh:
                result = json.load(fh)
            print_balance(result) if "pick" in result else print_summary(result)
            return 0
        if not a.input or not a.out:
            raise InputError("give the input file and --out (or --summary <out.json>, or --limits).")
        out = safe_out(a.out)
        if a.runs < MIN_RUNS:
            raise InputError(f"--runs must be at least {MIN_RUNS}.")
        moved = None
        import benchmarks  # V190: a run's unknown inputs get the labelled planning default first (runs from 1.2.10)
        filled = benchmarks.fill_file(a.input)
        if filled:
            print("benchmark defaults filled %d unknown input%s (labelled \"benchmark default\"; run research always wins): %s"
                  % (len(filled), "" if len(filled) == 1 else "s", ", ".join(sorted({k for _, k, _ in filled}))))
        if a.rebalance:
            spec = a.rebalance.strip()
            changes = json.loads(spec) if spec.startswith("{") else json.load(open(spec, encoding="utf-8"))
            result, moved = rebalance(a.input, changes, a.runs, a.seed)
        else:
            result = run_balance(a.input, a.runs, a.seed) if a.balance else run(a.input, a.runs, a.seed, a.daily)
    except (InputError, OSError, json.JSONDecodeError) as e:
        print(f"simulate.py: input error: {e}", file=sys.stderr)
        return 2
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(result, fh, indent=1, ensure_ascii=False)
    print_balance(result) if a.balance else print_summary(result)
    if moved:
        print("\n".join(rebalance_lines(moved, result["meta"].get("currency", "EUR"))))
        print(f"input rewritten: {os.path.relpath(a.input, PROJECT_ROOT)}")
    print(f"written: {os.path.relpath(out, PROJECT_ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
