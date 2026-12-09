#!/usr/bin/env python3
"""Release push: only main and the release tag go to GitHub, nothing else (CLAUDE.md, release).

Usage:  python3 tools/push_release.py

Checks first that the tag campaign-lab--v<version> (plugin.json) exists and sits on main, then pushes exactly
`main` and that tag. Afterwards GitHub must hold no branch but main: any other branch is named and the exit is 1.
"""
import json
import os
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN_JSON = os.path.join(REPO, "plugins", "campaign-lab", ".claude-plugin", "plugin.json")


def git(*a):
    return subprocess.run(["git"] + list(a), cwd=REPO, capture_output=True, text=True)


def refs(version):
    """The only refs a release pushes."""
    return ["main", "refs/tags/campaign-lab--v%s" % version]


def extra_heads(ls_remote):
    """Branches on the remote other than main, from `git ls-remote --heads` output."""
    heads = [ln.split("\t")[1] for ln in ls_remote.splitlines() if "\t" in ln]
    return [h for h in heads if h != "refs/heads/main"]


def main():
    version = json.load(open(PLUGIN_JSON, encoding="utf-8"))["version"]
    tag = "campaign-lab--v" + version
    at_tag, at_main = git("rev-parse", "-q", "--verify", tag + "^{commit}").stdout.strip(), git("rev-parse", "main").stdout.strip()
    if not at_tag:
        raise SystemExit("no tag %s: tag the release first, nothing pushed" % tag)
    if at_tag != at_main:
        raise SystemExit("tag %s is not on main (%s vs %s), nothing pushed" % (tag, at_tag[:7], at_main[:7]))
    r = git("push", "origin", *refs(version))
    sys.stdout.write(r.stdout + r.stderr)
    if r.returncode:
        raise SystemExit("push failed")
    extra = extra_heads(git("ls-remote", "--heads", "origin").stdout)
    if extra:
        raise SystemExit("GitHub holds branches other than main: %s. Releases push only main and the tag; remove them "
                         "(git push origin --delete <branch>) after the owner's yes." % ", ".join(extra))
    print("pushed main and %s; GitHub has no other branch" % tag)


if __name__ == "__main__":
    main()
