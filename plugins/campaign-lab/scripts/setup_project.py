#!/usr/bin/env python3
"""Set up a Campaign Lab project in the working folder (cl-setup; the /campaign-lab:setup skill runs it).

Usage:  cl-setup [--no-example]

Adds what a project needs and never overwrites a file that is already there:
  companies/, runs/, learnings.md, benchmarks/channels.md   (from the plugin's templates/project/)
  companies/anthropic/, runs/example-claude-design/          (the read-only examples; skip with --no-example)
  companies/kuka/, runs/example-kuka-linear-units/
  companies/perplexity/, runs/example-perplexity-search-api/
  .gitignore lines for company data, runs, keys and the built dashboard
Then checks Python 3.8+ and numpy and prints the install command if numpy is missing (it installs nothing).
Exit 0 when the project is ready, 1 when numpy is missing.
"""
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402

IGNORE = ["# Campaign Lab: company data, runs, keys and the built dashboard stay local",
          "companies/", "runs/", "secrets.local.env", "dashboard/"]


def setup(project, example=True):
    done = []

    def copy(src, rel):
        dst = os.path.join(project, rel)
        if os.path.exists(dst):
            return
        (shutil.copytree if os.path.isdir(src) else shutil.copy)(src, dst)
        done.append(rel)

    for d in ("companies", "runs", "benchmarks"):
        os.makedirs(os.path.join(project, d), exist_ok=True)
    tpl = os.path.join(paths.PLUGIN, "templates", "project")
    copy(os.path.join(tpl, "learnings.md"), "learnings.md")
    copy(os.path.join(tpl, "benchmarks", "channels.md"), os.path.join("benchmarks", "channels.md"))
    if example:
        ex = os.path.join(paths.PLUGIN, "example")
        for kind in ("companies", "runs"):
            for name in sorted(os.listdir(os.path.join(ex, kind))):
                copy(os.path.join(ex, kind, name), os.path.join(kind, name))
    gi = os.path.join(project, ".gitignore")
    have = open(gi, encoding="utf-8").read().splitlines() if os.path.exists(gi) else []
    add = [line for line in IGNORE if line not in have]
    if [line for line in add if not line.startswith("#")]:
        with open(gi, "a", encoding="utf-8") as f:
            f.write(("\n" if have and have[-1] else "") + "\n".join(add) + "\n")
        done.append(".gitignore")
    return done


def numpy_ok():
    try:
        import numpy  # noqa: F401
        return True
    except ImportError:
        return False


MARKETING_SKILLS = ("campaign-plan", "brand-review", "competitive-brief", "seo-audit", "draft-content")
MARKETING_INSTALL = ("claude plugin marketplace add anthropics/knowledge-work-plugins\n"
                     "  claude plugin install marketing@knowledge-work-plugins --scope user")


def marketing_plugin(project, home=None):
    """V20: is Anthropic's marketing plugin enabled here (user, project or local settings)? The agents preload five of
    its skills (marketing:campaign-plan, …); without it those skills are not loaded."""
    home = home or os.path.expanduser("~")
    for p in (os.path.join(home, ".claude", "settings.json"), os.path.join(project, ".claude", "settings.json"),
              os.path.join(project, ".claude", "settings.local.json")):
        try:
            enabled = json.load(open(p, encoding="utf-8")).get("enabledPlugins") or {}
        except (OSError, ValueError):
            continue
        if any(k.startswith("marketing@") and v for k, v in enabled.items()):
            return True
    return False


def main(argv):
    project = paths.project()
    if os.path.realpath(project).startswith(os.path.realpath(paths.PLUGIN) + os.sep) or \
            os.path.realpath(project) == os.path.realpath(paths.PLUGIN):
        sys.exit("cl-setup: the project folder is inside the plugin; open your own project folder first.")
    done = setup(project, example="--no-example" not in argv)
    print("Campaign Lab project: %s" % project)
    print("Added: %s" % (", ".join(done) if done else "nothing (already set up)"))
    print("Python %d.%d: %s" % (sys.version_info[0], sys.version_info[1], "ok" if sys.version_info >= (3, 8) else "needs 3.8 or newer"))
    if not numpy_ok():
        print("numpy: missing. Install it with:\n  python3 -m pip install --user numpy")
        return 1
    print("numpy: ok")
    if marketing_plugin(project):
        print("Marketing plugin: ok")
    else:
        print("Marketing plugin: missing. The agents preload five of its skills (%s); without it they are not loaded. "
              "Install it before the first run:\n  %s"
              % (", ".join("marketing:" + k for k in MARKETING_SKILLS), MARKETING_INSTALL))
    print("Next: /campaign-lab:dashboard to see the example, /campaign-lab:run to start a run.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
