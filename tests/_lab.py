"""Shared test setup: the plugin under test and one temporary Campaign Lab project for the whole run.

The project is made with the plugin's own setup (scripts/setup_project.py: templates and the example) and
set as CLAUDE_PROJECT_DIR before any script is imported, the way Claude Code runs the plugin.
"""
import atexit
import os
import shutil
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN = os.path.join(REPO, "plugins", "campaign-lab")
SCRIPTS = os.path.join(PLUGIN, "scripts")
FIXTURES = os.path.join(REPO, "tests", "fixtures")
sys.path.insert(0, SCRIPTS)

if os.environ.get("CL_TEST_PROJECT"):
    PROJECT = os.environ["CL_TEST_PROJECT"]
else:
    PROJECT = os.path.realpath(tempfile.mkdtemp(prefix="cl-test-project-"))
    os.environ["CL_TEST_PROJECT"] = PROJECT
    atexit.register(shutil.rmtree, PROJECT, True)
os.environ["CLAUDE_PROJECT_DIR"] = PROJECT

import setup_project  # noqa: E402
setup_project.setup(PROJECT)
EXAMPLE_RUN = os.path.join(PROJECT, "runs", "example-claude-design")
_START = {top: set(os.listdir(os.path.join(PROJECT, top))) for top in ("runs", "companies")}


def clean():
    """A test file's tearDownModule (tearDownModule = _lab.clean): remove the runs and companies it added to this
    worker's shared project, so the next file here builds the page (build()) without a test run that fails the build."""
    for top, had in _START.items():
        for name in set(os.listdir(os.path.join(PROJECT, top))) - had:
            p = os.path.join(PROJECT, top, name)
            shutil.rmtree(p, True) if os.path.isdir(p) else os.remove(p)


def env():
    """Environment for a script run as a subprocess: the test project."""
    return dict(os.environ, CLAUDE_PROJECT_DIR=PROJECT)


_BUILT = {}  # project state -> (layout checked, make.py result)


def build(layout=False):
    """The test project's dashboard (dashboard/v7-publish/make.py), built once per process and reused until a test
    changes the project's runs or companies. layout=True: a full build with the layout checks (overlap test) run
    once, as cl-dashboard does; otherwise a light build (CL_SKIP_LAYOUT_CHECKS). Returns the CompletedProcess."""
    import subprocess
    stamp = max((os.path.getmtime(os.path.join(d, f)) for top in ("runs", "companies")
                 for d, _, fs in os.walk(os.path.join(PROJECT, top)) for f in fs), default=0)
    hit = _BUILT.get(stamp)
    if hit and (hit[0] or not layout):
        return hit[1]
    e = env() if layout else dict(env(), CL_SKIP_LAYOUT_CHECKS="1")
    r = subprocess.run([sys.executable, os.path.join(PLUGIN, "dashboard", "v7-publish", "make.py")], cwd=PROJECT,
                       env=e, capture_output=True, text=True)
    _BUILT.clear()
    _BUILT[stamp] = (layout, r)
    return r


def rules():
    """Every rules file's text (V170: reference/rules.md and the per-phase rules-*.md), for tests that look for a rule."""
    import glob
    return "\n".join(open(p, encoding="utf-8").read() for p in sorted(glob.glob(os.path.join(PLUGIN, "reference", "rules*.md"))))
