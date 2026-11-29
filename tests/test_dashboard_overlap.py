"""The v7 overlap test (plugin: dashboard/v7-publish/overlap.py) as a unit test.

Checks the project's dashboard/preview.html ($CLAUDE_PROJECT_DIR, else the working folder); skipped
when it or Chrome is missing. Run: python3 -m unittest discover -s tests
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                                "plugins", "campaign-lab", "dashboard", "v7-publish"))
from overlap import Overlap, check, runs, CHROME, PREVIEW  # noqa: E402,F401
