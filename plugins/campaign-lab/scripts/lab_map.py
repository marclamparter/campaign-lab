#!/usr/bin/env python3
"""The lab map: everything the dashboard shows about the lab itself, read from the project files
(plain code, standard library only). Nothing about steps, agents, checkpoints or Setup is typed here.

Sources:
In the plugin:
  agents/*.md                       frontmatter: name, model and the one-line `lab:` field
  skills/run/SKILL.md               the ```json lab-map block, "### Checkpoint N: name" headings
  reference/questions.json          the Setup screens (every question the user is asked, word for word)
  reference/rules.md                "### Phase N — Name" headings
  reference/playbook.md             §2a: campaign types table and the full metric list
  reference/effort-levels.md        simulation runs and time limits per run size
In the project:
  runs/*/state.json                 the runs the dashboard shows (schema 2), with dashboard.short_name

Usage: python3 scripts/lab_map.py [project-root]   prints the lab map as JSON (checks it on the way).
build_dashboard.py imports load() and writes it as the `lab` dataset.
"""
import glob
import json
import os
import re
import sys
from datetime import datetime
from html import escape

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402
ROOT = paths.PLUGIN
LAB_FIELDS = {"step": int, "phase": int, "outputs": list, "summary": str}


def fail(msg):
    raise SystemExit("lab map: " + msg)


def read(root, rel):
    with open(os.path.join(root, rel), encoding="utf-8") as f:
        return f.read()


# ---------------------------------------------------------------- sources

def display(slug):
    """competitor-scout -> Competitor scout"""
    s = slug.replace("-", " ")
    return s[:1].upper() + s[1:]


def read_agents(root):
    agents = []
    for path in sorted(glob.glob(os.path.join(root, "agents", "*.md"))):
        text = open(path, encoding="utf-8").read()
        m = re.match(r"---\n(.*?)\n---", text, re.S)
        if not m:
            fail("%s has no frontmatter" % os.path.basename(path))
        head = {k: v.strip() for k, v in re.findall(r"^([a-z_]+):[ \t]*(.*)$", m.group(1), re.M)}
        name = head.get("name") or fail("%s has no name" % os.path.basename(path))
        if "lab" not in head:
            fail("agent %s has no lab: line in its frontmatter" % name)
        try:
            lab = json.loads(head["lab"])
        except ValueError as e:
            fail("agent %s: lab: is not valid JSON (%s)" % (name, e))
        for k, t in LAB_FIELDS.items():
            if not isinstance(lab.get(k), t) or (t is list and not lab[k]) or (t is str and not lab[k].strip()):
                fail("agent %s: lab.%s is missing or not a %s" % (name, k, t.__name__))
        agents.append(dict(lab, name=name, label=lab.get("label") or display(name), model=display(head.get("model") or "") or None,
                           **backend(text, m.group(1), head, lab)))
    if not agents:
        fail("no agent files in agents/")
    agents.sort(key=lambda a: (a["step"], a["outputs"][0]))
    return agents


def backend(text, front, head, lab):
    """What the Architecture pop-up shows for an agent, read from its file only: role, reads, writes, skills, tools, turn limit."""
    role = re.split(r"\s+Use only when", (head.get("description") or "").strip('"'))[0].strip()
    turns = re.search(r"^maxTurns:\s*(\d+)", front, re.M)
    inputs = re.search(r"^## Inputs\n(.*?)(?=^## |\Z)", text, re.M | re.S)
    reads = []
    for f in re.findall(r"(\d\d[a-z]?-[a-z0-9-]+|connections)\.(?:json|md)", inputs.group(1) if inputs else ""):
        if f not in reads and f not in lab["outputs"]:
            reads.append(f)
    tools, chrome = [], 0
    for t in [x.strip() for x in (head.get("tools") or "").split(",") if x.strip()]:
        if t.startswith("mcp__claude-in-chrome__"):
            chrome += 1
        else:
            tools.append(t)
    if chrome:
        tools.append("Chrome (%d tools)" % chrome)
    sk = re.search(r"^skills:\n((?:  - .*\n?)*)", front, re.M)
    skills = re.findall(r"^  - (\S+)$", sk.group(1), re.M) if sk else []
    return {"role": role, "reads": reads, "writes": lab["outputs"], "skills": skills, "tools": tools,
            "max_turns": int(turns.group(1)) if turns else None}


def read_block(skill):
    m = re.search(r"```json lab-map\n(.*?)\n```", skill, re.S)
    if not m:
        fail("no ```json lab-map block in the campaign-lab SKILL.md")
    try:
        return json.loads(m.group(1))
    except ValueError as e:
        fail("the lab-map block in SKILL.md is not valid JSON (%s)" % e)


def read_checkpoints(skill):
    cps = [{"n": int(n), "name": name.strip(), "short": name.split()[0].capitalize()}
           for n, name in re.findall(r"^### Checkpoint (\d+): (.+)$", skill, re.M)]
    return cps or fail("no '### Checkpoint N: name' headings in SKILL.md")


def read_phases(claude):
    ph = [{"n": int(n), "name": name} for n, name in re.findall(r"^### Phase (\d+) — (\S+)", claude, re.M)]
    return ph or fail("no '### Phase N — Name' headings in reference/rules.md")


def section(text, heading):
    m = re.search(r"^## %s.*?$(.*?)(?=^## |\Z)" % re.escape(heading), text, re.M | re.S)
    return m.group(1) if m else fail("no '## %s' section" % heading)


def split_list(s):
    return [x.strip() for x in s.split(",") if x.strip()]


def read_metrics(playbook):
    """§2a: types (name, goal, suggested, more) and the metric groups (name, metrics with simulated flag)."""
    sec = section(playbook, "2a.")
    types = []
    for row in re.findall(r"^\|(.+)\|$", sec, re.M):
        cells = [c.strip() for c in row.split("|")]
        if len(cells) != 4 or cells[0] in ("Campaign type",) or set(cells[0]) <= set("-"):
            continue
        types.append({"name": cells[0], "goal": cells[1], "suggested": split_list(cells[2]), "more": split_list(cells[3])})
    groups = []
    for g, rest in re.findall(r"^- \*\*([A-Za-z ]+):?\*\*:?\s*(?:\([^)]*\):\s*)?(.+?)\.?$", sec, re.M):
        items = [re.sub(r"\s*\([^)]*\)", "", x).strip() for x in re.split(r",(?![^(]*\))", rest)]
        groups.append({"name": g.strip(), "metrics": [{"name": x.rstrip("*"), "simulated": not x.endswith("*")} for x in items if x]})
    if not types or not groups:
        fail("playbook §2a: no campaign types table or no metric list")
    return types, groups


def read_effort(effort):
    runs = dict((k.split()[0].lower(), v) for k, v in re.findall(r"^\| (Quick run|Full run) \| ([\d,]+) \|", effort, re.M))
    mins = dict((k.split()[0].lower(), int(v)) for k, v in re.findall(r"^\| (Quick run|Full run) \| (?:at most|target) (\d+) minutes", effort, re.M))
    if set(runs) != {"quick", "full"} or set(mins) != {"quick", "full"}:
        fail("effort-levels.md: no simulation runs or time limits for quick and full runs")
    return runs, mins


def read_runs(root):
    """Schema-2 runs: the shipped examples first (state.json "example": true; n "example", then "example-2" …),
    then the user's own runs, numbered from 1 by their place among the user's runs (oldest first)."""
    examples, out, i = [], [], 0
    for path in sorted(glob.glob(os.path.join(root, "runs", "*", "state.json"))):
        try:
            st = json.load(open(path, encoding="utf-8"))
        except ValueError:
            continue
        if str(os.path.basename(os.path.dirname(path))).endswith("-watch"):
            continue
        if not st.get("example"):
            i += 1  # every own run counts, so a run keeps its number when older ones are not shown
        if not st.get("schema"):
            continue
        folder = os.path.relpath(os.path.dirname(path), root)
        name = (st.get("dashboard") or {}).get("short_name") or st.get("name") or folder
        n = ("example" if not examples else "example-%d" % (len(examples) + 1)) if st.get("example") else str(i)
        (examples if st.get("example") else out).append({"n": n, "folder": folder, "short_name": name})
    return examples + out


def default_run(runs):
    """The run the page opens on: the newest own run, else the example (never a run that isn't there)."""
    own = [r for r in runs if not str(r["n"]).startswith("example")]
    return (own or runs or [{"n": None}])[-1 if own else 0]["n"]


# ---------------------------------------------------------------- derived tables

def checkpoint_after(col, key):
    """The checkpoint that decides an item: the next checkpoint below it in its Architecture column,
    passing over agents that run alongside it (the same wave or loop) and scripts; None if another
    step comes first."""
    items = col["items"]
    i = next(i for i, x in enumerate(items) if x["key"] == key)
    me = items[i]
    for x in items[i + 1:]:
        if x["kind"] == "checkpoint":
            return str(x["n"])
        if x["kind"] in ("script", "subscript"):
            continue
        if x["kind"] == "agent" and ((me.get("wave") and x.get("wave")) or (me.get("loop") and x.get("loop") == me.get("loop"))):
            continue
        return None
    return None


def derive(agents, block, cols):
    flow = block.get("flow") or []
    items = {f["key"]: f for f in flow}
    owner = {o: a for a in agents for o in a["outputs"]}
    coord = [f for f in flow if f["kind"] == "coordinator" and f.get("step") is not None]
    for f in flow:
        if f["after"] != "end" and f["after"] not in owner and f["after"] not in items:
            fail("flow item %s is after %s, which no agent or flow item has" % (f["key"], f["after"]))

    step_files = [o for a in agents for o in sorted(a["outputs"])] + [f["key"] for f in coord]
    agent_of = {o: a["name"] for o, a in owner.items()}
    agent_of.update({f["key"]: "campaign-lab" for f in flow if f["kind"] == "script" or f in coord})
    research = sorted(o for a in agents if a["phase"] == 1 for o in a["outputs"])

    # Workflow cards: one per step number, its files plus the flow items placed after them.
    cards, by_step = [], {}
    for a in agents:
        by_step.setdefault(a["step"], []).append(a)
    for f in coord:
        by_step.setdefault(f["step"], []).append(f)
    for n in sorted(by_step):
        own = by_step[n]
        names = [x.get("card") for x in own if x.get("card")]
        labels = [x.get("label") or x["name"] for x in own]
        low = lambda l: l if l[1:2].isupper() else l[:1].lower() + l[1:]  # "SEO specialist" keeps its capitals
        name = names[0] if names else " and ".join([labels[0]] + [low(l) for l in labels[1:]])
        parts = sorted(o for x in own for o in (x["outputs"] if "outputs" in x else [x["key"]]))
        for f in flow:  # block order: an item after an item lands after it
            if f["kind"] in ("script", "checkpoint") and f["after"] in parts:
                i = parts.index(f["after"]) + 1
                while i < len(parts) and parts[i] in items and items[parts[i]]["after"] == f["after"]:
                    i += 1
                parts.insert(i, f["key"])
        card = {"n": n, "id": "%02d" % n, "name": name, "parts": parts}
        if parts[-1] in items and items[parts[-1]]["kind"] == "checkpoint":
            card["checkpoint_after"] = parts.pop()
        cards.append(card)

    # Rail: every agent is a step (in step order), then the coordinator's steps that have a step file.
    # The lab map adds per step the chart its pop-up draws and the story card it feeds.
    opts = block.get("rail") or {}
    col_of = {x["key"]: c for c in cols for x in c["items"]}
    rail = []
    for x in [dict(a, key=a["outputs"][0]) for a in agents] + [dict(f, outputs=[f["key"]]) for f in coord]:
        key = (x.get("rail") or [None])[0] if x.get("kind") == "coordinator" else x["name"]
        key = key or x["key"]
        o = opts.get(key) or {}
        rail.append({"key": key, "name": x.get("rail_name") or x.get("label") or x["name"],
                     "checkpoint": checkpoint_after(col_of[x["key"]], x["key"]) if x["key"] in col_of else None,
                     "lab": x["outputs"][0], "chart": o.get("chart"), "story": o.get("story"), "modes": x.get("modes"),
                     "files": sorted(x["outputs"])})
    return {"step_files": step_files, "agent_of": agent_of, "research_steps": research, "cards": cards, "rail": rail}


def columns(agents, block, phases):
    """Architecture: one column per phase, items in order (agents, wave labels, flow items)."""
    flow = block.get("flow") or []
    items = {f["key"]: f for f in flow}
    owner = {o: a for a in agents for o in a["outputs"]}

    def phase_of(f):
        if f.get("phase"):
            return f["phase"]
        a = f["after"]
        return owner[a]["phase"] if a in owner else phase_of(items[a])

    cols = []
    for ph in phases:
        mine = sorted([a for a in agents if a["phase"] == ph["n"]], key=lambda a: (a.get("wave") or 0, a["step"], a["outputs"][0]))
        col = [dict(a, kind="agent", key=a["outputs"][0]) for a in mine]
        last_wave = max([i for i, a in enumerate(col) if a.get("wave")], default=None)
        for f in [f for f in flow if f["after"] != "end"] + [f for f in flow if f["after"] == "end"]:
            if phase_of(f) != ph["n"]:
                continue
            if f["after"] == "end":
                col.append(dict(f))
                continue
            i = next(i for i, x in enumerate(col) if x["key"] == f["after"] or f["after"] in x.get("outputs", []))
            if col[i].get("wave"):
                i = last_wave  # after a parallel wave: after all waves
            i += 1
            while i < len(col) and col[i].get("anchor") == f["after"]:
                i += 1
            col.insert(i, dict(f, anchor=f["after"]))
        cols.append({"phase": ph, "items": col})
    return cols


# ---------------------------------------------------------------- Architecture picture

SANS = "Instrument Sans, -apple-system, Helvetica Neue, Arial, sans-serif"
SERIF = "Newsreader, Georgia, serif"
CAPS = 'style="font-variant: all-small-caps; letter-spacing: .09em"'


def num(v):
    return repr(v) if isinstance(v, float) else str(v)


def text(x, y, s, size, fill, weight="400", anchor="start", family=SANS, extra="", raw=False):
    return ('<text x="%s" y="%s" font-family="%s" font-size="%s" fill="%s" font-weight="%s" text-anchor="%s"%s>%s</text>'
            % (num(x), num(y), family, size, fill, weight, anchor, " " + extra if extra else " ", s if raw else escape(s, False)))


def arrow(cx, y1, y2):
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#66766F" stroke-width="1" marker-end="url(#arch-ah)"/>' % (num(cx), y1, num(cx), y2)


def svg(lab):
    """The Architecture picture: same layout and style as the hand-drawn v7 one, drawn from the lab map."""
    A, block = lab["architecture"], lab["block"]
    fill = lambda s: s.format(**lab["placeholders"])
    out = ['<rect width="1200" height="{H}" fill="#FAFBF9"/>',
           text(40, 56, A["title"], 30, "#1C2B26", family=SERIF, extra='letter-spacing="-.2"').replace(' >', '>'),
           text(40, 82, A["subtitle"], 13, "#66766F"),
           '<rect x="40" y="108" width="1120" height="52" rx="3" fill="#FFFFFF" stroke="#2E6B57"/>',
           text(56, 131, "Coordinator", 11, "#2E6B57", "600", extra=CAPS),
           text(150, 131, A["coordinator"], 13.5, "#1C2B26", "600"),
           text(56, 149, A["coordinator_summary"], 11.5, "#66766F"),
           '<rect x="40" y="176" width="1120" height="44" rx="3" fill="#D9E8DF"/>',
           '<rect x="40" y="176" width="3" height="44" fill="#2E6B57"/>',
           text(56, 205, "0", 22, "#2E6B57", family=SERIF),
           text(76, 203.5, A["setup"], 13, "#1F4D3D", "600"),
           text(130, 203, lab["setup_summary"], 11.5, "#1F4D3D"),
           text(1144, 203.5, A["you_decide"], 12.5, "#1F4D3D", "600", "end"),
           '<g transform="translate(0 60)">']
    cps = {c["n"]: c for c in lab["checkpoints"]}
    W, cols = 340, lab["columns"]
    for ci, col in enumerate(cols):  # phase headings first
        x = 40 + 390 * ci
        out += [text(x, 206, str(col["phase"]["n"]), 22, "#2E6B57", family=SERIF),
                text(x + 20, 206, col["phase"]["name"], 22, "#1C2B26", family=SERIF),
                '<line x1="%d" y1="218" x2="%d" y2="218" stroke="#DDE3DC"/>' % (x, x + W)]
    bottoms, links = [], []
    for ci, col in enumerate(cols):
        x = 40 + 390 * ci
        y, prev, first_mid, last_mid, wave, loop = 218, None, None, None, None, None
        held, loop_mids = [], []  # inside a loop, its arrows are drawn after its last box, with the rework line

        def end_loop():
            nonlocal y, prev, held, loop_mids
            lp = block["loops"][loop]
            out.extend(held)
            if len(loop_mids) > 1:
                right, a, z = x + 296, loop_mids[0], loop_mids[-1]
                mid = (a + z) // 2 if (a + z) % 2 == 0 else (a + z) / 2.0
                out.append('<path d="M%d,%d H%d V%d H%d" fill="none" stroke="#2E6B57" stroke-width="1" stroke-dasharray="3 3" marker-end="url(#arch-ahg)"/>'
                           % (right, z, right + 26, a, right))
                out.append(text(right + 38, mid, lp["back"], 11, "#2E6B57", "500", "middle",
                                extra='transform="rotate(90 %d %s)"' % (right + 38, num(mid))).replace('" >', '">'))
            out.append(text(x, y + 22, lp["note"], 11.5, "#66766F"))
            y, prev, held, loop_mids = y + 22, "note", [], []

        for it in col["items"]:
            k, in_loop = it["kind"], it.get("loop")
            if loop and in_loop != loop:
                end_loop()
            label = None  # a new wave or loop starts with a small grey label, no arrow
            if it.get("wave") and it["wave"] != wave:
                label = block["waves"][str(it["wave"])]
            if in_loop and in_loop != loop:
                label = block["loops"][in_loop]["label"]
            arrow_at = None
            if label:
                base = 240 if prev is None else y + (30 if prev == "agent" else 34)
                out.append(text(x, base, label, 11.5, "#66766F", "500"))
                top = base + 10
            elif prev is None:
                top = 250
            elif k == "subscript":
                top = y + 8
            elif prev == "agent" and wave and it.get("wave") == wave:
                top = y + 8  # same wave: side by side in time, no arrow
            elif prev == "note":
                top, arrow_at = y + 28, y + 13
            elif prev == "subscript":
                top, arrow_at = y + 16, y + 3
            elif in_loop and in_loop == loop:
                top, arrow_at = y + 32, y + 3
            else:
                top, arrow_at = y + 24, y + 3
            w = 296 if in_loop else W
            cx = x + w / 2.0
            if arrow_at is not None:
                (held if in_loop and in_loop == loop else out).append(arrow(x + W / 2.0 if prev == "note" else cx, arrow_at, top - 3))
            h = {"agent": 58, "coordinator": 58, "script": 38, "subscript": 50, "checkpoint": 44}.get(k) or \
                fail("flow item %s has an unknown kind %s" % (it.get("key"), k))
            if k in ("agent", "coordinator"):
                out.append('<rect x="%d" y="%d" width="%d" height="58" rx="3" fill="#FFFFFF" stroke="%s"/>'
                           % (x, top, w, "#CFDAD3" if k == "agent" else "#2E6B57"))
                out.append(text(x + 14, top + 17, "Agent" if k == "agent" else "Coordinator", 11, "#2E6B57", "600", extra=CAPS))
                if k == "agent" and it.get("model"):
                    out.append(text(x + w - 14, top + 17, it["model"], 11, "#66766F", anchor="end"))
                out.append(text(x + 14, top + 35, it.get("label") or it["name"], 13.5, "#1C2B26", "600"))
                out.append(text(x + 14, top + 50, fill(it["summary"]), 11.5, "#66766F"))
                if k == "agent":  # a click opens the agent's back end (v7.js, "v7-agent")
                    out.append('<rect x="%d" y="%d" width="%d" height="58" fill="transparent" data-agent="%s" role="button" tabindex="0" '
                               'aria-label="%s: back end" style="cursor:pointer"/>' % (x, top, w, escape(it["name"]), escape(it.get("label") or it["name"])))
            elif k == "script":
                out.append('<rect x="%d" y="%d" width="%d" height="38" rx="3" fill="none" stroke="#66766F" stroke-dasharray="3 3"/>' % (x, top, w))
                out.append(text(x + 14, top + 23.0, "Script", 11, "#66766F", "600", extra=CAPS))
                out.append(text(x + 66, top + 23.5, it["name"], 12.5, "#1C2B26", "600"))
            elif k == "subscript":
                out.append('<path d="M%d,%d V%d H%d" fill="none" stroke="#DDE3DC" stroke-width="1"/>' % (x + 14, y, top + 25, x + 28))
                out.append('<rect x="%d" y="%d" width="%d" height="50" rx="3" fill="none" stroke="#66766F" stroke-dasharray="3 3"/>' % (x + 28, top, W - 28))
                out.append(text(x + 42, top + 19.0, "Script", 11, "#66766F", "600", extra=CAPS))
                out.append(text(x + 94, top + 19.5, it["name"], 12.5, "#1C2B26", "600"))
                out.append(text(x + 42, top + 39.0, fill(it.get("summary") or ""), 11.5, "#66766F"))
            else:
                c = cps.get(it["n"]) or fail("flow names checkpoint %s, which has no heading in SKILL.md" % it["n"])
                out.append('<rect x="%d" y="%d" width="%d" height="44" rx="3" fill="#D9E8DF"/>' % (x, top, w))
                out.append('<rect x="%d" y="%d" width="3" height="44" fill="#2E6B57"/>' % (x, top))
                out.append(text(x + 16, top + 26.5, "Checkpoint %d · %s" % (c["n"], c["short"]), 13, "#1F4D3D", "600"))
                out.append(text(x + w - 16, top + 26.5, A["you_decide"], 12.5, "#1F4D3D", "600", "end"))
            if first_mid is None:
                first_mid = top + 29
            last_mid = top + h // 2
            if in_loop:
                loop_mids.append(top + 29)
            y = top + h
            details = it.get("details") or []
            for di, d in enumerate(details):  # lines under a box, e.g. the wrap-up's files
                dy = top + h + 24 + 18 * di
                if any(p.startswith("**") for p in d):
                    spans = "".join('<tspan font-weight="600">%s</tspan>' % escape(p.strip("*"), False) if p.startswith("**")
                                    else '<tspan fill="#66766F">%s</tspan>' % escape(p, False) for p in d)
                    out.append('<text x="%d" y="%d" font-family="%s" font-size="12.5" fill="#1C2B26">%s</text>' % (x + 14, dy, SANS, spans))
                else:
                    out.append(text(x + 14, dy, "".join(d), 11.5, "#66766F"))
            if details:
                out.append('<line x1="%s" y1="%d" x2="%s" y2="%d" stroke="#DDE3DC"/>' % (num(cx), y + 3, num(cx), y + 10))
                y = top + h + 24 + 18 * (len(details) - 1)
            wave = it.get("wave") if k == "agent" else None
            loop = in_loop
            prev = k
        if loop:
            end_loop()
        bottoms.append(y)
        links.append((x, last_mid, first_mid))
    for (x, mid, _), (_, _, nxt) in zip(links, links[1:]):
        out.append('<path d="M%d,%s H%d V%d H%d" fill="none" stroke="#66766F" stroke-width="1" marker-end="url(#arch-ah)"/>'
                   % (x + W, num(mid), x + W + 25, nxt, x + W + 47))
    foot = max(bottoms) + 26
    t = lab["time_limits"]
    out += ['<line x1="40" y1="%d" x2="1160" y2="%d" stroke="#DDE3DC"/>' % (foot, foot),
            text(40, foot + 24, A["models"], 12, "#1C2B26"),
            text(40, foot + 42, fill(A["source"]), 10.5, "#66766F"),
            text(1160, foot + 24, A["time_label"], 12, "#66766F", anchor="end"),
            text(1160, foot + 42, "quick run %d min, full run %d min" % (t["quick"], t["full"]), 12.5, "#1C2B26", "600", "end"),
            "</g>"]
    H = 60 + foot + 42 + 16
    # V10: on a narrow screen the columns stack; each column is this same picture cropped to the column
    lab["_arch_crops"] = [(40 + 390 * ci - 1, 238, W + 2, bottoms[ci] + 60 - 238 + 14) for ci in range(len(cols))]  # tight: no arrow stubs
    head = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 %d" width="1200" height="%d" role="img" aria-label="%s">\n<defs>\n'
            '<marker id="arch-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M1,1.5 L9,5 L1,8.5" fill="none" stroke="#66766F" stroke-width="1.4"/></marker>\n'
            '<marker id="arch-ahg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M1,1.5 L9,5 L1,8.5" fill="none" stroke="#2E6B57" stroke-width="1.4"/></marker>\n'
            '</defs>\n' % (H, H, escape(A["aria"])))
    return head + "\n".join(out).replace("{H}", str(H)) + "\n</svg>"


def arch_columns(lab):
    """V10: the Architecture picture's columns, one cropped SVG each (own marker ids), for the stacked narrow view."""
    full, out = lab["arch_svg"], []
    for ci, (x, y, w, h) in enumerate(lab["_arch_crops"]):
        col = re.sub(r'viewBox="0 0 1200 \d+" width="1200" height="\d+"', 'viewBox="%d %d %d %d" width="%d" height="%d"' % (x, y, w, h, w, h), full, count=1)
        col = col.replace("arch-ah", "arch-ah-c%d" % ci).replace('aria-label="', 'aria-label="%s: ' % escape(lab["columns"][ci]["phase"]["name"]), 1)
        out.append(col)
    return out


def arch_text(lab):
    """V10: the picture's head and foot as plain text, so they wrap on a narrow screen."""
    A, t = lab["architecture"], lab["time_limits"]
    return {"title": A["title"], "subtitle": A["subtitle"], "coordinator": A["coordinator"],
            "coordinator_summary": A["coordinator_summary"], "setup": A["setup"], "setup_summary": lab["setup_summary"],
            "you_decide": A["you_decide"], "models": A["models"], "source": A["source"].format(**lab["placeholders"]),
            "time_label": A["time_label"], "time_value": "quick run %d min, full run %d min" % (t["quick"], t["full"])}


# ---------------------------------------------------------------- the whole map

def dashboard(root, block):
    """The lab map's dashboard settings, with install_url from the plugin's homepage (README#install)."""
    d = dict(block.get("dashboard") or {"mode": "plugin"})
    try:
        home = json.load(open(os.path.join(root, ".claude-plugin", "plugin.json"), encoding="utf-8")).get("homepage")
    except (OSError, ValueError):
        home = None
    d["install_url"] = home.rstrip("/") + "#install" if home else None
    return d


def load(root=ROOT, project=None):
    """root: the plugin (rules, agents, skills); project: where runs/ is (default: paths.project())."""
    project = project or paths.project()
    skill = read(root, os.path.join("skills", "run", "SKILL.md"))
    claude = read(root, os.path.join("reference", "rules.md"))
    agents = read_agents(root)
    block = read_block(skill)
    try:  # the one source of question text (fix E3); the lab-map block no longer holds Setup
        qs = json.loads(read(root, os.path.join("reference", "questions.json")))
        block["setup"] = qs["setup"]
        block["checkpoint_q"] = {"title": qs["checkpoint"]["title"], "approve": qs["checkpoint_approve"], "chat_line": qs["chat_line"]}
    except (ValueError, KeyError) as e:
        fail("reference/questions.json is not valid or has no setup screens (%s)" % e)
    types, groups = read_metrics(read(root, os.path.join("reference", "playbook.md")))
    runs_n, minutes = read_effort(read(root, os.path.join("reference", "effort-levels.md")))
    for t in types:
        extra = (block.get("types") or {}).get(t["name"]) or fail("lab map types has no entry for campaign type %s (playbook §2a)" % t["name"])
        t.update(extra)
    simulated = {m["name"].lower() for g in groups for m in g["metrics"] if m["simulated"]}
    for t in types:  # fix F1: Setup offers only metrics the simulator models
        t["suggested"] = [x for x in t["suggested"] if x.lower() in simulated]
        t["more"] = [x for x in t["more"] if x.lower() in simulated]
    shown = [g for g in groups if g["name"] != "Revenue"]
    revenue = next((g for g in groups if g["name"] == "Revenue"), None)
    srcs = [os.path.join(root, "reference", "rules.md")] + glob.glob(os.path.join(root, "agents", "*.md"))
    date = datetime.fromtimestamp(max(os.path.getmtime(p) for p in srcs))
    phases = read_phases(claude)
    cols = columns(agents, block, phases)
    lab = derive(agents, block, cols)
    topics = []
    for screen in block["setup"]:
        for q in screen:
            if q.get("topic") and q["topic"] not in topics:
                topics.append(q["topic"])
    lab.update({
        "agents": agents, "block": block, "phases": phases, "checkpoints": read_checkpoints(skill),
        "types": types, "metric_groups": groups,
        "groups_text": " ".join("%s: %s." % (g["name"], ", ".join(m["name"] for m in g["metrics"])) for g in shown),
        "revenue_note": block["revenue_note"].format(group=revenue["name"], metrics=", ".join(m["name"] for m in revenue["metrics"])) if revenue else "",
        "setup": block["setup"], "checkpoint_q": block["checkpoint_q"], "dashboard": dashboard(root, block), "main_metric": block["main_metric"], "charts": block.get("charts") or {},
        "architecture": block["architecture"], "runs": read_runs(project), "default_run": default_run(read_runs(project)),
        "run_sizes": runs_n, "time_limits": minutes,
        "setup_summary": ", ".join(topics)[:1].upper() + ", ".join(topics)[1:],
        "placeholders": {"quick_runs": runs_n["quick"], "full_runs": runs_n["full"],
                         "date": "%d %s" % (date.day, date.strftime("%b %Y"))},
    })
    lab["columns"] = cols
    lab["copy_groups"] = block.get("copy_groups") or {}
    lab["arch_svg"] = svg(lab)
    lab["arch_cols"], lab["arch_text"] = arch_columns(lab), arch_text(lab)
    return lab


def dataset(lab):
    """The `lab` dataset: one row with what the page draws (nested values become JSON text on upload)."""
    keep = ("rail", "checkpoints", "checkpoint_q", "phases", "setup", "types", "metric_groups", "groups_text", "revenue_note",
            "main_metric", "charts", "copy_groups", "runs", "default_run", "run_sizes", "arch_svg", "arch_cols", "arch_text", "dashboard")
    row = {k: lab[k] for k in keep}
    row["agents"] = [{k: a.get(k) for k in ("name", "label", "model", "step", "phase", "summary", "role", "reads", "writes", "skills", "tools", "max_turns")}
                     for a in lab["agents"]]
    row["placeholders"] = lab["placeholders"]
    return [row]


if __name__ == "__main__":
    lab = load(project=os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else None)
    json.dump({k: v for k, v in lab.items() if k not in ("block", "arch_svg", "columns")}, sys.stdout, ensure_ascii=False, indent=1)
    print()


# ---------------------------------------------------------------- check: the page types none of it

def hardcoded(lab, page_dir):
    """Where the v7 page (index.html and its scripts) still writes lab names itself instead of drawing them
    from the lab dataset: one line per finding, empty when clean. Comments are not checked."""
    found = []
    html = open(os.path.join(page_dir, "index.html"), encoding="utf-8").read()
    html = re.sub(r"<!--.*?-->", "", html, flags=re.S)
    for pat, what in [(r'<button[^>]*class="cl-step"', "a rail step button"), (r'<select[^>]*id="run-pick"[^>]*>\s*<option', "Run picker options"),
                      (r'id="d-title"[^>]*>\s*<span data-step=', "step titles"), (r'id="dlg-arch".*?<svg', "the Architecture picture")]:
        if re.search(pat, html, re.S):
            found.append("index.html: %s written into the page" % what)
    texts = {"index.html": re.findall(r">([^<>]+)<", re.sub(r"<(script|style)\b.*?</\1>", "", html, flags=re.S))}
    for js in sorted(glob.glob(os.path.join(page_dir, "*.js"))):
        src = open(js, encoding="utf-8").read()
        src = re.sub(r"/\*.*?\*/|(?<![:\\\"'])//[^\n]*", "", src, flags=re.S)
        src = re.sub(r"\b(?:labMetric|metric)\(\s*\"[^\"]*\"\s*\)", "", src)  # a metric looked up by name is not written
        texts[os.path.basename(js)] = [a or b for a, b in re.findall(r'"((?:[^"\\\n]|\\.)*)"|\'((?:[^\'\\\n]|\\.)*)\'', src)]
    names = {}
    for a in lab["agents"]:
        names[a["label"]] = "agent"
    for c in lab["checkpoints"]:
        names["Checkpoint %d · %s" % (c["n"], c["short"])] = names["Checkpoint %d: %s" % (c["n"], c["name"])] = "checkpoint"
    for t in lab["types"]:
        names[t["name"]] = "campaign type"
    for s in lab["setup"]:
        for q in s:
            names[q["title"]] = "Setup question"
            if q.get("hint") and "{" not in q["hint"]:
                names[q["hint"]] = "Setup hint"
    for g in lab["metric_groups"]:
        for m in g["metrics"]:
            names[m["name"][:1].upper() + m["name"][1:]] = "metric"  # as a label; lowercase prose around values is fine
    for v in list(lab["main_metric"].values()) + list(lab["charts"].values()) + list(lab["copy_groups"].values()):
        if " " in v:  # one-word labels ("Copy", "SEO") are also interface words (the Copy button)
            names[v] = "lab label"
    for f, strings in texts.items():
        for s in strings:
            s = s.strip() if f.endswith(".html") else s  # a JS string with spaces round it is part of a sentence
            if s in names:
                found.append("%s: %s %r written in the page" % (f, names[s], s))
    return sorted(set(found))
