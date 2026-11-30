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


def git(*a, repo=REPO):
    return subprocess.run(["git", "-C", repo] + list(a), capture_output=True, text=True)


def version_at(rev, repo=REPO):
    r = git("show", "%s:%s" % (rev, PJ), repo=repo)
    return json.loads(r.stdout)["version"] if r.returncode == 0 else None


def shared_versions(repo=REPO):
    """Dev versions carried by more than one commit that changed the plugin: [(version, rev, other_rev)]."""
    seen, out = {}, []
    for rev in git("log", "--format=%H", "--", "plugins/campaign-lab", repo=repo).stdout.split():
        v = version_at(rev, repo)
        if v and DEV_N.match(v):
            if v in seen:
                out.append((v, rev, seen[v]))
            seen[v] = rev
    return out


def needs_bump(repo=REPO):
    """Plugin files changed since the last commit while the dev version is still the last commit's."""
    v = json.load(open(os.path.join(repo, PJ), encoding="utf-8"))["version"]
    if "-dev" not in v:
        return []
    changed = [f for f in git("diff", "--name-only", "HEAD", "--", "plugins/campaign-lab", repo=repo).stdout.split() if f != PJ]
    return changed if changed and v == version_at("HEAD", repo) else []


@unittest.skipUnless(git("rev-parse", "HEAD").returncode == 0, "needs the git repository")
class DevVersion(unittest.TestCase):
    def setUp(self):
        self.version = json.load(open(os.path.join(REPO, PJ), encoding="utf-8"))["version"]

    def test_V19_dev_version_shape(self):
        if "-dev" in self.version:
            self.assertRegex(self.version, DEV_N, "a dev version is x.y.z-dev.N: run python3 tools/bump_dev.py")

    def test_V19_no_two_commits_share_a_dev_version(self):
        self.assertEqual(shared_versions(), [])

    def test_V19_changes_need_a_new_dev_version(self):
        changed = needs_bump()
        self.assertEqual(changed, [], "plugin files changed but the version is still the last commit's: run python3 tools/bump_dev.py")

    def test_V19_control_a_reused_version_fails(self):
        """A throwaway repository where the second commit keeps the first one's dev version must fail both checks."""
        import shutil
        import tempfile
        tmp = tempfile.mkdtemp()
        try:
            os.makedirs(os.path.join(tmp, os.path.dirname(PJ)))
            put = lambda rel, text: open(os.path.join(tmp, rel), "w", encoding="utf-8").write(text)
            run = lambda *a: subprocess.run(["git", "-C", tmp, "-c", "user.name=t", "-c", "user.email=t@example.invalid"] + list(a),
                                            capture_output=True, check=True)
            run("init", "-q")
            put(PJ, '{"version": "1.1.0-dev.1"}')
            put("plugins/campaign-lab/a.md", "one")
            run("add", "-A"); run("commit", "-q", "-m", "first")
            put("plugins/campaign-lab/a.md", "two")  # a change, version not bumped
            self.assertEqual(needs_bump(tmp), ["plugins/campaign-lab/a.md"])
            run("add", "-A"); run("commit", "-q", "-m", "second")
            self.assertEqual([v for v, *_ in shared_versions(tmp)], ["1.1.0-dev.1"])
            put(PJ, '{"version": "1.1.0-dev.2"}')  # bumped: the change is fine
            put("plugins/campaign-lab/a.md", "three")
            self.assertEqual(needs_bump(tmp), [])
        finally:
            shutil.rmtree(tmp, True)


if __name__ == "__main__":
    unittest.main()
