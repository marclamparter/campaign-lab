"""Fix V9: the public demo (docs/demo/index.html, GitHub Pages) is rebuilt in every release.

Fails when the demo's stamped version is not the version in plugin.json (run python3 tools/build_demo.py), when
it lacks either shipped example, or when it holds a local path. The README links to it.
"""
import json
import os
import re
import sys
import unittest

from _lab import REPO, PLUGIN  # noqa: E402

sys.path.insert(0, os.path.join(REPO, "tools"))
import build_demo  # noqa: E402

DEMO = os.path.join(REPO, "docs", "demo", "index.html")


class Demo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = open(DEMO, encoding="utf-8").read()

    def test_V9_demo_version_matches_plugin(self):
        v = json.load(open(os.path.join(PLUGIN, ".claude-plugin", "plugin.json"), encoding="utf-8"))["version"]
        m = re.search(r'<meta name="campaign-lab-version" content="([^"]+)">', self.page)
        self.assertTrue(m, "the demo has no version stamp: run python3 tools/build_demo.py")
        series = lambda x: re.sub(r"(-dev)\.\d+$", r"\1", x)  # V19: dev.N commits share their series' demo
        self.assertEqual(series(m.group(1)), series(v), "the demo is %s, the plugin %s: run python3 tools/build_demo.py" % (m.group(1), v))

    def test_V9_both_examples_no_local_paths(self):
        for run in ('"cl_run": "example"', '"cl_run": "example-2"'):
            self.assertIn(run, self.page)
        self.assertIsNone(build_demo.LOCAL.search(self.page))
        self.assertTrue(os.path.exists(os.path.join(REPO, "docs", ".nojekyll")))

    def test_V9_link_preview(self):
        """LinkedIn, X, Facebook, WhatsApp and Slack read og:title, og:description and og:image (build_demo.social)."""
        tags = dict(re.findall(r'<meta (?:property|name)="((?:og|twitter):[\w:]+)" content="([^"]*)">', self.page.split("</head>")[0]))
        for k in ("og:title", "og:description", "og:image"):
            self.assertTrue(tags.get(k), "the demo has no %s: run python3 tools/build_demo.py" % k)
        img = tags["og:image"]
        site = "https://marclamparter.github.io/campaign-lab/"
        self.assertTrue(img.startswith(site), "og:image must be an absolute https URL on the Pages site: %s" % img)
        path = os.path.join(REPO, "docs", *img[len(site):].split("/"))
        self.assertTrue(os.path.isfile(path), "og:image points at a file that doesn't exist: %s" % img)
        with open(path, "rb") as f:
            head = f.read(24)
        self.assertEqual(head[:8], b"\x89PNG\r\n\x1a\n", "og:image is not a PNG")
        self.assertEqual((int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")), (1200, 630))

    def test_V9_readme_links_the_demo(self):
        top = open(os.path.join(REPO, "README.md"), encoding="utf-8").read().split("## Install")[0]
        self.assertIn("https://marclamparter.github.io/campaign-lab/demo/", top)


if __name__ == "__main__":
    unittest.main()
