"""Two roots: the plugin (code, rules, templates; read-only) and the project (companies/, runs/, learnings).

PLUGIN is this file's grandparent folder. The project is $CLAUDE_PROJECT_DIR (set by Claude Code for hooks
and tools), else the working directory.
"""
import os

PLUGIN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def project():
    return os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd())


def ref(name):
    """A reference file: the project's own copy wins (e.g. its own playbook.md), else the plugin's."""
    own = os.path.join(project(), name)
    return own if os.path.isfile(own) else os.path.join(PLUGIN, "reference", name)
