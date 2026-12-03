"""A fresh Campaign Lab project with one new run of the user's own, made with the plugin's builder (V77).

Not a shipped example: a run copied from the Claude Design example's step files with synthetic Setup inputs
that stress the front page: a key-metric list with repeats and a combined label, custom fields (a budget note, a
definition, extras), connections, a long region and audience. Being the newest own run, it is the run the page
opens on, as it is for a new user. Built once per process with the plugin's own make.py.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

from _lab import PLUGIN

RUN = "2026-12-03-freshco-launch"
SETUP = {
    "metrics": [{"name": n} for n in ("cost per MQL", "Leads", "leads", "Reach and new visitors", "CPC", "MQLs")],
    "custom": [{"label": "Trade fair", "text": "Hannover Messe in April, booth 12, demos every afternoon"},
               {"label": "Budget", "text": "Q1 only; finance signs off anything above the cap"},
               {"label": "Lead", "text": "Lead = demo request with a work email"},
               "Bring printed samples to every demo",
               {"label": "Legal", "text": "No competitor names in ads"}],
    "region": {"choice": "region", "value": "US first, then UK, then Canada", "note": "holidays: US, UK and Canada"},
}
CONNECTIONS = {"sources": [{"name": "HubSpot", "ok": True}, {"name": "LinkedIn Ads", "ok": False},
                           {"name": "Google Ads", "ok": None}],
               "outputs": [{"name": "Slack", "ok": True}]}
AUDIENCE = {"role": "Head of product operations or product manager", "industry": "Software, SaaS and developer tools",
            "company_size": "50–2,000 employees; teams of 5–200 seats", "countries": ["US", "GB", "CA"]}

_DIR = []


def project():
    """The fresh project's folder, built once: setup, the new run, then the dashboard (dashboard/preview.html)."""
    if _DIR:
        return _DIR[0]
    root = os.path.realpath(tempfile.mkdtemp(prefix="cl-fresh-project-"))
    import atexit
    atexit.register(shutil.rmtree, root, True)
    env = dict(os.environ, CLAUDE_PROJECT_DIR=root, CL_SKIP_LAYOUT_CHECKS="1")
    subprocess.run([sys.executable, os.path.join(PLUGIN, "scripts", "setup_project.py"), root], env=env,
                   check=True, capture_output=True)
    src = os.path.join(root, "runs", "example-claude-design")
    run = os.path.join(root, "runs", RUN)
    shutil.copytree(src, run)
    st = json.load(open(os.path.join(run, "state.json"), encoding="utf-8"))
    st.pop("example", None)
    st.update(run="runs/" + RUN, name=RUN, started="2026-12-03", updated="2026-12-03")
    st["dashboard"] = {"url": None, "published": None, "manifest_hash": None}
    st["setup"].update(SETUP)
    json.dump(st, open(os.path.join(run, "state.json"), "w", encoding="utf-8"))
    json.dump(CONNECTIONS, open(os.path.join(run, "raw", "connections.json"), "w", encoding="utf-8"))
    p = os.path.join(run, "06-strategy.json")
    doc = json.load(open(p, encoding="utf-8"))
    doc["data"]["audience"] = AUDIENCE
    json.dump(doc, open(p, "w", encoding="utf-8"))
    r = subprocess.run([sys.executable, os.path.join(PLUGIN, "dashboard", "v7-publish", "make.py")], cwd=root, env=env,
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    _DIR.append(root)
    return root
