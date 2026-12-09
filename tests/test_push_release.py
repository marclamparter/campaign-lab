"""A release pushes only main and its tag (CLAUDE.md, release; tools/push_release.py)."""
import os
import sys
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "tools"))
import push_release  # noqa: E402


class PushRelease(unittest.TestCase):
    def test_pushes_only_main_and_the_tag(self):
        self.assertEqual(push_release.refs("1.2.5"), ["main", "refs/tags/campaign-lab--v1.2.5"])

    def test_flags_any_other_branch_on_github(self):
        out = "abc\trefs/heads/main\ndef\trefs/heads/plan-balancing\n"
        self.assertEqual(push_release.extra_heads(out), ["refs/heads/plan-balancing"])
        self.assertEqual(push_release.extra_heads("abc\trefs/heads/main\n"), [])

    def test_claude_md_release_uses_it(self):
        text = open(os.path.join(REPO, "CLAUDE.md"), encoding="utf-8").read()
        release = next(ln for ln in text.splitlines() if ln.startswith("- A release:"))
        self.assertIn("python3 tools/push_release.py", release)
        self.assertIn("only main and the tag", release)


if __name__ == "__main__":
    unittest.main()
