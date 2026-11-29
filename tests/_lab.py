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


def env():
    """Environment for a script run as a subprocess: the test project."""
    return dict(os.environ, CLAUDE_PROJECT_DIR=PROJECT)
