"""README matches the plugin: the examples it ships, the commands a user can type, what the dashboard button does,
and the screenshot at the top. Run: python3 -m unittest discover -s tests
"""
import glob
import json
import os
import re
import struct
import unittest

from _lab import REPO, PLUGIN  # noqa: E402
import lab_map  # noqa: E402


def read(*p):
    with open(os.path.join(*p), encoding="utf-8") as f:
        return f.read()


README = read(REPO, "README.md")


class Readme(unittest.TestCase):
    def test_examples(self):
        runs = sorted(glob.glob(os.path.join(PLUGIN, "example", "runs", "*", "state.json")))
        self.assertEqual(len(runs), 3)
        self.assertIn("three examples", README)
        self.assertNotRegex(README, r"\bthe example\b(?! company)")  # singular left over from one example
        for p in runs:
            st = json.load(open(p, encoding="utf-8"))
            self.assertIn(st["dashboard"]["short_name"], README)
            self.assertIn("runs/%s/" % os.path.basename(os.path.dirname(p)), README)
            self.assertIn("companies/%s/" % st["company"], README)

    def test_commands(self):
        typed = set()
        for f in glob.glob(os.path.join(PLUGIN, "skills", "*", "SKILL.md")):
            fm = read(f).split("\n---", 1)[0]
            if "disable-model-invocation: true" in fm:
                typed.add(re.search(r"^name: (\S+)", fm, re.M).group(1))
        self.assertEqual(typed, {"run", "setup", "dashboard"})
        named = set(re.findall(r"/campaign-lab:([a-z-]+)", README))
        self.assertEqual(named, typed, "README names exactly the commands a user can type")
        table = README[README.index("## Commands"):README.index("## Try the examples")]
        for c in typed:
            self.assertIn("`/campaign-lab:%s" % c, table)

    def test_button_copies_in_plugin_mode(self):
        self.assertEqual(lab_map.load(PLUGIN)["dashboard"]["mode"], "plugin")
        self.assertIn("plugin = false", read(PLUGIN, "dashboard", "v7-publish", "v7.js"))
        self.assertIn('"Run in Claude Code" and the console\'s copy button both copy `/campaign-lab:run`', README)
        self.assertNotIn("opens the console", README)

    def test_opening_names_both_goals(self):
        self.assertIn("cost per marketing qualified lead (MQL) for lead gen, reach and cost per new visitor for awareness, "
                      "always as a range", README)

    def test_screenshot(self):
        self.assertIn("](docs/dashboard.png)", README.split("## Install")[0])
        data = open(os.path.join(REPO, "docs", "dashboard.png"), "rb").read()
        self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">I", data[16:20])[0], 1440)
        self.assertNotIn(b"/Users/", data)
        self.assertFalse(re.findall(rb"tEXt|iTXt|zTXt", data), "no text metadata in the PNG")


    def test_V7_architecture_screenshot(self):
        how = README[README.index("## How it works"):README.index("## Connect your tools")]
        self.assertIn("](docs/architecture.png)", how)
        data = open(os.path.join(REPO, "docs", "architecture.png"), "rb").read()
        self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">I", data[16:20])[0], 1440)
        self.assertNotIn(b"/Users/", data)
        self.assertFalse(re.findall(rb"tEXt|iTXt|zTXt", data), "no text metadata in the PNG")


if __name__ == "__main__":
    unittest.main()
