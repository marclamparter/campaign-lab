"""V190: planning defaults for the simulator's inputs a run left unknown (reference/benchmark-defaults.json).

Run research always wins: only an input whose source starts with "unknown" is filled, and its source then says
"benchmark default" with the tier, region and sources, and "weak" for a tier-D or W figure. A default never makes a
forecast narrower than its source supports: a single value, a weak figure or a narrow range is widened to WIDE times
on its cautious side (a cost higher, a rate lower), and where sources disagree the range reaches the cautious end (V191).
An unknown range the owner kept at a checkpoint is never replaced. Money is filled only when
the run's currency is the source's (the defaults keep the source's currency). Runs made before FROM are never filled.
Standard library only.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULTS = os.path.join(os.path.dirname(HERE), "reference", "benchmark-defaults.json")
FROM = (1, 2, 10)
WIDE = 3.0  # the same width V177 gives an unknown range
CHANNEL = {  # a fill's channel name -> the words a simulator part's channel, id or label must contain
    "google": r"\bgoogle", "linkedin": r"linked\s?in", "linkedin lead gen": r"linked\s?in.*lead\s?gen|lead\s?gen\s?form",
    "meta": r"\bmeta\b|facebook|instagram", "reddit": r"reddit", "x": r"^x$|\bx ads\b|\bx\.com\b|twitter",
    "developer ad network": r"ethicalads|developer native|carbon ads", "*": r".",
}
COST = {"cpc", "cpm", "price_per_placement"}
OWNER = re.compile(r"(?i)\bowner\b|\bkept\b|checkpoint")  # an unknown range the owner kept at a checkpoint is never replaced  # the cautious end is the high end; for rates it is the low end


def load():
    return json.load(open(DEFAULTS, encoding="utf-8"))


def region_key(region):
    """'us', 'dach' or None, from a Setup region answer (text or {'value': ...})."""
    r = str((region or {}).get("value") if isinstance(region, dict) else region or "").lower()
    if re.search(r"\b(us|usa|united states|north america)\b", r):
        return "us"
    if re.search(r"\b(dach|germany|deutschland|austria|switzerland)\b", r):
        return "dach"
    return None


def widened(fill):
    """The fill's range for the simulator: the source's own range, widened to WIDE around its middle when it is a single
    value, weak or narrower, and reaching a disagreeing source's cautious end. Never narrower than the source."""
    lo, hi = float(fill["low"]), float(fill["high"])
    for c in fill.get("conflict") or []:  # sources disagree: carry both, reach the cautious end
        if fill["key"] in COST:
            hi = max(hi, float(c["high"]))
        else:
            lo = min(lo, float(c["low"]))
    if hi < WIDE * lo:  # widen on the cautious side only: a cost reaches higher, a rate lower; the source's end stays
        if fill["key"] in COST:
            hi = lo * WIDE
        else:
            lo = hi / WIDE
    return round(lo, 6), round(min(hi, 1.0) if fill["unit"] == "rate" else hi, 6)


def label(fill, region):
    strength = "weak" if fill.get("weak") or fill.get("tier") == "D" else "tier %s" % fill.get("tier")
    basis = ", %s-counted leads" % fill["basis"] if fill.get("basis") else ""
    both = "; sources disagree, range reaches the cautious end (%s)" % "; ".join(c["source"] for c in fill["conflict"]) \
        if fill.get("conflict") else ""
    return "benchmark default (%s): %s, %s, %s%s%s (V190)" % (strength, fill["metric"], region.upper(), fill["source"], basis, both)


def match(fills, region, currency, part_name, key):
    for f in fills:
        if f["region"] != region or f["key"] != key:
            continue
        if f["unit"] != "rate" and f["unit"] != currency:
            continue
        if re.search(CHANNEL.get(f["channel"], r"(?!)"), part_name, re.I):
            return f
    return None


def fill(cfg, region, currency, defaults=None):
    """Fill cfg's unknown inputs in place; returns [(where, key, label)] for each filled one."""
    reg = region_key(region)
    if not reg or not isinstance(cfg, dict):
        return []
    fills = sorted((defaults or load())["fills"], key=lambda f: -len(f["channel"]) if f["channel"] != "*" else 0)
    done = []

    def walk(x, path, name):
        if isinstance(x, dict):
            if any(k in x for k in ("channel", "part", "id", "label")) and ("budget" in x or "buying" in x or "assumptions" in x):
                name = " ".join(str(x.get(k) or "") for k in ("channel", "part", "id", "label"))
            for k, v in x.items():
                if k == "assumptions" and isinstance(v, dict):
                    for a, spec in v.items():
                        src = str((spec or {}).get("source") or "") if isinstance(spec, dict) else ""
                        if src.lower().startswith("unknown") and not OWNER.search(src):  # an owner's choice is run research
                            f = match(fills, reg, currency, name or "", a)
                            if f:
                                lo, hi = widened(f)
                                spec.pop("value", None)
                                spec.update(low=lo, high=hi, source=label(f, reg), was=spec.get("source"))
                                done.append((path + ".assumptions." + a, a, spec["source"]))
                else:
                    walk(v, path + "." + k, name)
        elif isinstance(x, list):
            for i, v in enumerate(x):
                walk(v, "%s[%d]" % (path, i), name)

    walk(cfg, "", "")
    return done


def version(v):
    return tuple(int(x) for x in re.findall(r"\d+", str(v or "0"))[:3]) or (0,)


def fill_file(path):
    """The run's own input file, filled in place when the run is from FROM on; returns the filled list. Never raises."""
    try:
        run = os.path.dirname(os.path.dirname(os.path.abspath(path)))
        st = json.load(open(os.path.join(run, "state.json"), encoding="utf-8"))
        if version(st.get("plugin_version")) < FROM:
            return []
        setup = st.get("setup") or {}
        cfg = json.load(open(path, encoding="utf-8"))
        done = fill(cfg, setup.get("region"), setup.get("currency") or "EUR")
        if done:
            with open(path, "w", encoding="utf-8") as fh:
                json.dump(cfg, fh, indent=1, ensure_ascii=False)
        return done
    except (OSError, ValueError, KeyError, TypeError):
        return []
