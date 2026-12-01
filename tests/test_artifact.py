"""V63: every release republishes the Claude artifact "Campaign Lab v7" (rules.md, "Releases: the Claude artifact").
docs/artifact.json records the release the artifact holds; it must be the plugin version and the latest release tag."""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lab import REPO, PLUGIN  # noqa: E402


def read(*p):
    with open(os.path.join(*p), encoding="utf-8") as f:
        return f.read()


def tags():
    out = subprocess.run(["git", "tag", "-l", "campaign-lab--v*"], cwd=REPO, capture_output=True, text=True).stdout.split()
    key = lambda t: tuple(int(x) for x in re.findall(r"\d+", t.split("--v", 1)[1].split("-")[0]))
    return sorted((t for t in out if re.fullmatch(r"campaign-lab--v\d+\.\d+\.\d+", t)), key=key)  # releases, not rc or dev


class Artifact(unittest.TestCase):
    def test_V63_artifact_build_is_the_latest_release(self):
        rec = json.loads(read(REPO, "docs", "artifact.json"))
        version = json.loads(read(PLUGIN, ".claude-plugin", "plugin.json"))["version"]
        self.assertEqual(rec["title"], "Campaign Lab v7")
        self.assertNotIn("url", rec)  # the public repository never holds the artifact's link
        if "-dev" not in version:  # on a dev branch the artifact keeps the last release
            self.assertEqual(rec["release"], "campaign-lab--v" + version, "republish the Claude artifact (CLAUDE.md, release)")
        t = tags()
        if t:
            self.assertEqual(rec["release"], t[-1], "the artifact is not on the latest release tag: republish it")

    def test_V63_artifact_holds_this_build(self):
        """The payload this commit builds is the one on the artifact (its digest): a push that changes the page or the
        examples' data without republishing fails here first (CLAUDE.md: every push republishes the artifact)."""
        rec = json.loads(read(REPO, "docs", "artifact.json"))
        sys.path.insert(0, os.path.join(REPO, "tools"))
        import publish_artifact
        with tempfile.TemporaryDirectory() as d:
            r = subprocess.run([sys.executable, os.path.join(REPO, "tools", "publish_artifact.py"), "prepare", d],
                               env=dict(os.environ, CL_SKIP_LAYOUT_CHECKS="1"), capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            from test_release_fixes import PRIVATE  # V58: no private name in what the artifact holds (the previewed files too)
            for n in sorted(os.listdir(os.path.join(d, "data"))):
                m = PRIVATE.search(read(d, "data", n))
                self.assertIsNone(m, "%s: %r" % (n, m and m.group(0)))
            self.assertEqual(publish_artifact.digest(os.path.join(d, "data")), rec["digest"],
                             "this build is not on the Claude artifact: republish it (tools/publish_artifact.py)")

    def test_V63_release_steps_and_tool(self):
        claude = read(REPO, "CLAUDE.md")
        self.assertIn("republish the Claude artifact", claude)
        self.assertIn("Every push to GitHub", claude)
        self.assertIn("**V63. Every push to GitHub republishes the Claude artifact, in the same step.**", read(PLUGIN, "reference", "rules.md"))
        tool = read(REPO, "tools", "publish_artifact.py")
        self.assertNotRegex(tool, r"claude\.ai/artifact/\w+")
        # the dataset document keeps the old title and description and names its release
        with tempfile.TemporaryDirectory() as d:
            json.dump({"release": "campaign-lab--v9.9.9", "runs": ["Example · A B (lead gen, full)"]}, open(os.path.join(d, "manifest.json"), "w"))
            old = os.path.join(d, "front.json")
            json.dump({"title": "Front", "description": "Key figures", "certifiedAs": "x", "source": {"kind": "file", "url": "/_blob/old"}}, open(old, "w"))
            out = subprocess.run([sys.executable, os.path.join(REPO, "tools", "publish_artifact.py"), "dataset", old, "/_blob/new", d],
                                 capture_output=True, text=True, check=True).stdout
        doc = json.loads(out)
        self.assertEqual((doc["title"], doc["description"], doc["source"]["url"], doc["source"]["name"]), ("Front", "Key figures", "/_blob/new", "front.json"))
        self.assertNotIn("certifiedAs", doc)
        self.assertIn("campaign-lab--v9.9.9", doc["updated"]["by"])


if __name__ == "__main__":
    unittest.main()
