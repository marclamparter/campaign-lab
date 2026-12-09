"""How the Architecture is grouped changes only with the owner's approval (CLAUDE.md): the picture must match the newest
entry under "Approved architecture layouts" in docs/handover.md, its column titles (none since V164) and its hover
categories (lab map, architecture.categories)."""
import os
import re
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lab import PLUGIN  # noqa: E402

sys.path.insert(0, os.path.join(PLUGIN, "scripts"))
import lab_map  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def approved():
    text = open(os.path.join(REPO, "docs", "handover.md"), encoding="utf-8").read()
    sec = re.search(r"^## Approved architecture layouts$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return re.findall(r"^- \d{4}-\d{2}-\d{2}: ([^.]+)\.", sec.group(1), re.M) if sec else []


def now(lab):
    """The picture as the approved entries say it: its column titles, then its hover categories."""
    titles = re.findall(r'font-size="22" fill="[^"]+"[^>]*>([^<]+)</text>', lab["arch_svg"])[1:]  # [0] is the picture's title
    cats = " | ".join("%d %s" % (c["n"], c["name"]) for c in lab["architecture"]["categories"])
    return ("columns " + " | ".join(titles) if titles else "no column titles") + "; hover categories " + cats


class ApprovedLayout(unittest.TestCase):
    def test_architecture_matches_the_newest_approved_layout(self):
        layouts = approved()
        self.assertTrue(layouts, "docs/handover.md has no 'Approved architecture layouts' entry")
        self.assertEqual(now(lab_map.load()), layouts[-1].strip(),
                         "the Architecture's grouping changed without an approved entry in docs/handover.md: "
                         "show a mockup, get the owner's yes, then add the entry")


if __name__ == "__main__":
    unittest.main()
