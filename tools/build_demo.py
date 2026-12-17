#!/usr/bin/env python3
"""Release step: rebuild the public demo, docs/demo/index.html, from this version (rules.md, Releases).

Makes a temporary Campaign Lab project with the plugin's own setup (templates and every shipped example), builds its
dashboard with cl-dashboard's make.py, stamps the plugin version into the page
(<meta name="campaign-lab-version">) and writes it to docs/demo/index.html. Stops, writing nothing, if the build
fails or the page holds a local path. Plain code, standard library only.

Usage:  python3 tools/build_demo.py
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN = os.path.join(REPO, "plugins", "campaign-lab")
OUT = os.path.join(REPO, "docs", "demo", "index.html")
LOCAL = re.compile(r"(?<![\w.\-/])/(?:Users|home|private|var/folders|tmp)/|file://|\b[A-Z]:\\\\")  # not inside a web address


def version():
    return json.load(open(os.path.join(PLUGIN, ".claude-plugin", "plugin.json"), encoding="utf-8"))["version"]


def stamp(page, v):
    """The page with the plugin version in a meta tag (tests/test_demo.py reads it)."""
    page = re.sub(r'<meta name="campaign-lab-version" content="[^"]*">', "", page)
    return page.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="campaign-lab-version" content="%s">' % v, 1)


URL = "https://marclamparter.github.io/campaign-lab/demo/"
SOCIAL = [  # the link preview LinkedIn, X, Facebook, WhatsApp and Slack show; og.png sits beside the page
    ("property", "og:title", "Campaign Lab: plan your campaign before you spend"),
    ("property", "og:description", "Free, open-source B2B campaign simulator for Claude Code. Channel mix, budget, KPIs, funnel, offer."),
    ("property", "og:image", URL + "og.png"),
    ("property", "og:image:width", "1200"),
    ("property", "og:image:height", "630"),
    ("property", "og:url", URL),
    ("property", "og:type", "website"),
    ("name", "twitter:card", "summary_large_image"),
]


def social(page):
    """The page with the link-preview tags in its head (tests/test_demo.py checks them)."""
    page = re.sub(r'<meta (?:property="og:|name="twitter:)[^>]*>', "", page)
    tags = "".join('<meta %s="%s" content="%s">' % t for t in SOCIAL)
    return page.replace("</title>", "</title>" + tags, 1)


def build():
    v = version()
    tmp = os.path.realpath(tempfile.mkdtemp(prefix="cl-demo-"))
    try:
        env = dict(os.environ, CLAUDE_PROJECT_DIR=tmp)
        r = subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, %r); import setup_project; setup_project.setup(%r)"
                            % (os.path.join(PLUGIN, "scripts"), tmp)], env=env, capture_output=True, text=True)
        if r.returncode:
            raise SystemExit("setup failed:\n" + r.stdout + r.stderr)
        r = subprocess.run([sys.executable, os.path.join(PLUGIN, "dashboard", "v7-publish", "make.py")], cwd=tmp, env=env,
                           capture_output=True, text=True)
        if r.returncode:
            raise SystemExit("dashboard build failed, demo not written:\n" + r.stdout + r.stderr)
        page = open(os.path.join(tmp, "dashboard", "preview.html"), encoding="utf-8").read()
    finally:
        shutil.rmtree(tmp, True)
    hit = LOCAL.search(page) or (tmp in page and tmp)
    if hit:
        raise SystemExit("demo not written: the page holds a local path (%s)" % (hit.group(0) if hasattr(hit, "group") else hit))
    page = social(stamp(page, v))
    if 'content="%s"' % v not in page:
        raise SystemExit("demo not written: could not stamp the version")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(page)
    print("docs/demo/index.html rebuilt for %s (every example)" % v)
    import build_benchmarks  # V193: the published benchmark pages and CSVs, rebuilt with every release
    print("docs/benchmarks/: %s rebuilt" % ", ".join(sorted(build_benchmarks.build())))


if __name__ == "__main__":
    build()
