"""V63: every release republishes the Claude artifact "Campaign Lab v7" (rules.md, "Releases: the Claude artifact").
docs/artifact.json records the release the artifact holds; it must be the plugin version and the latest release tag."""
import json
import _lab  # noqa: E402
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


DEV = re.compile(r"^\d+\.\d+\.\d+-dev(\.\d+)?$")


def holds_check_applies(version):
    """V63: the artifact holds the last release, so its digest can match only a release build. On a dev version
    (x.y.z-dev.N) the check is skipped; on a release version it always runs, so a release can't skip a republish."""
    return not DEV.match(version)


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
        version = json.loads(read(PLUGIN, ".claude-plugin", "plugin.json"))["version"]
        if not holds_check_applies(version):
            self.skipTest("dev version %s: the artifact keeps the last release until the release republishes it (V63)" % version)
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

    def test_V63_holds_check_runs_at_release(self):
        """The skip is only for dev versions: every release version runs the digest check."""
        for v in ("1.2.0", "1.1.8", "2.0.0"):
            self.assertTrue(holds_check_applies(v), v)
        for v in ("1.2.0-dev.5", "1.2.0-dev", "1.1.0-dev.12"):
            self.assertFalse(holds_check_applies(v), v)
        self.assertTrue(holds_check_applies("1.2.0-rc.1"))  # anything not a dev version is checked

    def test_V63_release_steps_and_tool(self):
        claude = read(REPO, "CLAUDE.md")
        self.assertIn("republish the Claude artifact", claude)
        self.assertIn("Every push to GitHub", claude)
        self.assertIn("**V63. Every push to GitHub republishes the Claude artifact, in the same step.**", _lab.rules())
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


class LiveDigest(unittest.TestCase):
    """V74: the record is only written from the live artifact read back, so a stale artifact can't pass again (at 1.1.5
    docs/artifact.json said 1.1.4 while the artifact held 1.1.3 data)."""

    def test_V74_record_names_the_live_digest(self):
        rec = json.loads(read(REPO, "docs", "artifact.json"))
        self.assertEqual(rec.get("live", {}).get("digest"), rec["digest"], "record the artifact from a live read-back (V74)")

    def test_V74_record_reads_the_artifact_back_itself(self):
        """record downloads every upload from the artifact's frame host itself: a stale upload, a local host or a
        read-back made of local copies fails; page files are read back in full or checked by the owner, with versions."""
        sys.path.insert(0, os.path.join(REPO, "tools"))
        import publish_artifact as pa
        origin = "https://a9066b5b-d837-4c51-b3dc-70bda2b49e16.frame.claudeusercontent.com"
        with tempfile.TemporaryDirectory() as d:
            out, live, rec = os.path.join(d, "out"), os.path.join(d, "live"), os.path.join(d, "artifact.json")
            for sub in ("out/data", "live/files"):
                os.makedirs(os.path.join(d, sub))
            server, ids = {}, {}
            for i, name in enumerate(("front", "lab")):
                body = json.dumps([{"n": i}])
                open(os.path.join(out, "data", name + ".json"), "w").write(body)
                ids[name] = "%032x" % (i + 1)
                server["%s/_blob/%s" % (origin, ids[name])] = body.encode()
            for f in pa.FILES:
                json.dump({"text": read(pa.V7, f)}, open(os.path.join(live, "files", f + ".json"), "w"))
            versions = {f: {"version": 3, "updated": "2026-12-14T15:00:00Z"} for f in pa.FILES}

            def spec(**kw):
                p = os.path.join(d, "readback.json")
                json.dump(dict({"origin": origin, "uploads": ids, "pages": {"read": os.path.join(live, "files")}}, **kw), open(p, "w"))
                return p
            old_rec, old_fetch = pa.RECORD, pa.fetch
            pa.RECORD, pa.fetch = rec, lambda url: server[url]  # the artifact host, faked: what it serves
            try:
                pa.record("campaign-lab--v9.9.9", out, spec())  # the artifact holds the build: recorded
                r = json.loads(read(rec))
                self.assertEqual((r["digest"], r["live"]["digest"]), (pa.digest(os.path.join(out, "data")),) * 2)
                self.assertEqual(r["live"]["pages"], "read back in full")
                pa.record("campaign-lab--v9.9.9", out, spec(pages={"checked": "every key metric shows", "versions": versions}))
                self.assertEqual(json.loads(read(rec))["live"]["pages"]["versions"], versions)
                for bad in (dict(pages={"checked": "", "versions": versions}),  # no owner check
                            dict(pages={"checked": "looked", "versions": {"v7.js": versions["v7.js"]}}),  # not every page file
                            dict(origin="http://localhost:8000"),  # a local server is not the artifact
                            dict(origin="/tmp/live"),  # nor are local copies
                            dict(uploads={"front": ids["front"]})):  # a dataset not read back
                    with self.subTest(bad=bad), self.assertRaises(SystemExit):
                        pa.record("campaign-lab--v9.9.10", out, spec(**bad))
                server["%s/_blob/%s" % (origin, ids["lab"])] = b"[]"  # the artifact holds older data
                with self.assertRaises(SystemExit):
                    pa.record("campaign-lab--v9.9.10", out, spec())
                self.assertEqual(json.loads(read(rec))["release"], "campaign-lab--v9.9.9")  # nothing written
            finally:
                pa.RECORD, pa.fetch = old_rec, old_fetch


if __name__ == "__main__":
    unittest.main()


class UnchangedPages(unittest.TestCase):
    """V187: the record step confirms unchanged page files by code (same live versions, no git change since the last
    recorded release); anything else still needs a read-back or the owner's check."""

    def setUp(self):
        sys.path.insert(0, os.path.join(REPO, "tools"))
        import publish_artifact
        self.pa = publish_artifact
        self.v = {f: {"version": 1, "updated": "2026-12-01T00:00:00Z"} for f in publish_artifact.FILES}
        self.old = {"release": "campaign-lab--v1.2.8", "live": {"pages": {"versions": self.v, "checked": "owner check"}}}

    def test_same_versions_and_no_git_change_pass(self):
        from unittest import mock
        with mock.patch.object(self.pa.subprocess, "run", return_value=mock.Mock(returncode=0)):
            texts, how = self.pa.unchanged_pages(dict(self.v), self.old)
        self.assertEqual(sorted(texts), sorted(self.pa.FILES))
        self.assertEqual(how["unchanged_since"], "campaign-lab--v1.2.8")
        self.assertEqual(how["carried"], {"checked": "owner check"})

    def test_other_versions_or_a_changed_file_fail(self):
        from unittest import mock
        moved = dict(self.v, **{"v7.js": {"version": 2, "updated": "2026-12-02T00:00:00Z"}})
        with self.assertRaises(SystemExit):
            self.pa.unchanged_pages(moved, self.old)
        with mock.patch.object(self.pa.subprocess, "run", return_value=mock.Mock(returncode=1)):
            with self.assertRaises(SystemExit):
                self.pa.unchanged_pages(dict(self.v), self.old)
        with self.assertRaises(SystemExit):
            self.pa.unchanged_pages(dict(self.v), {"release": "x", "live": {"pages": "read back in full"}})
