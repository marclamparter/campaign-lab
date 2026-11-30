"""Fix V19: every commit on a dev branch bumps the dev version (x.y.z-dev.N), so `claude plugin update` always
picks it up. Fails when a dev version is not x.y.z-dev.N, when two commits share a dev.N version, or when changed
plugin files are about to be committed under the last commit's version (run python3 tools/bump_dev.py).
Releases (no "-dev") are set by hand and not checked here.
"""
import json
import os
import re
import subprocess
import unittest

from _lab import REPO  # noqa: E402

PJ = "plugins/campaign-lab/.claude-plugin/plugin.json"
DEV_N = re.compile(r"^\d+\.\d+\.\d+-dev\.\d+$")


def git(*a):
    return subprocess.run(["git", "-C", REPO] + list(a), capture_output=True, text=True)


def version_at(rev):
    r = git("show", "%s:%s" % (rev, PJ))
    return json.loads(r.stdout)["version"] if r.returncode == 0 else None


@unittest.skipUnless(git("rev-parse", "HEAD").returncode == 0, "needs the git repository")
class DevVersion(unittest.TestCase):
    def setUp(self):
        self.version = json.load(open(os.path.join(REPO, PJ), encoding="utf-8"))["version"]

    def test_V19_dev_version_shape(self):
        if "-dev" in self.version:
            self.assertRegex(self.version, DEV_N, "a dev version is x.y.z-dev.N: run python3 tools/bump_dev.py")

    def test_V19_no_two_commits_share_a_dev_version(self):
        revs = git("log", "--format=%H", "--", "plugins/campaign-lab").stdout.split()
        seen = {}
        for rev in revs:
            v = version_at(rev)
            if v and DEV_N.match(v):
                self.assertNotIn(v, seen, "commits %s and %s both carry %s" % (seen.get(v, "")[:7], rev[:7], v))
                seen[v] = rev

    def test_V19_changes_need_a_new_dev_version(self):
        if "-dev" not in self.version:
            return
        changed = [f for f in git("diff", "--name-only", "HEAD", "--", "plugins/campaign-lab").stdout.split() if f != PJ]
        if changed and self.version == version_at("HEAD"):
            self.fail("plugin files changed since the last commit but the version is still %s: "
                      "run python3 tools/bump_dev.py before committing (%s)" % (self.version, ", ".join(changed[:5])))


if __name__ == "__main__":
    unittest.main()
