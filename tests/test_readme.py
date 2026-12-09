"""README matches the plugin: the examples it ships, the commands a user can type, what the dashboard button does,
and the screenshot at the top. Run: python3 -m unittest discover -s tests
"""
import glob
import hashlib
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
        self.assertEqual(len(runs), 5)
        self.assertIn("five examples", README)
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
        self.assertIn('"Run in Claude Code" copies `/campaign-lab:run`', README)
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


class ReadmeImagesInTheRepo(unittest.TestCase):
    """Every image a README links to is in the repository (tracked by git, staged counts), so GitHub can show it."""

    def test_every_linked_image_is_tracked(self):
        import subprocess
        tracked = set(subprocess.run(["git", "ls-files"], cwd=REPO, capture_output=True, text=True, check=True).stdout.split("\n"))
        readmes = sorted(f for f in tracked if os.path.basename(f).lower() == "readme.md")
        self.assertIn("README.md", readmes)
        missing, seen = [], 0
        for f in readmes:
            text = read(REPO, f)
            for src in re.findall(r"!\[[^\]]*\]\(([^)\s]+)[^)]*\)", text) + re.findall(r"<img[^>]+src=[\"']([^\"']+)", text):
                if re.match(r"[a-z]+:|//|#", src):
                    continue  # a web image or an anchor: not a repository file
                seen += 1
                path = os.path.normpath(os.path.join(os.path.dirname(f), src.split("?")[0].split("#")[0]))
                if path not in tracked or not os.path.isfile(os.path.join(REPO, path)):
                    missing.append("%s links %s" % (f, src))
        self.assertGreaterEqual(seen, 2)  # the dashboard and the Architecture screenshots at least
        self.assertEqual(missing, [], "add the image to the repository (git add) or fix the link")


class ReadmeMatchesTheBuild(unittest.TestCase):
    """V72: every release retakes the screenshots from the built demo and checks the README's text against it."""
    DEMO = os.path.join(REPO, "docs", "demo", "index.html")

    def test_V72_screenshots_taken_from_this_demo(self):
        sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
        rec = json.load(open(os.path.join(REPO, "docs", "screenshots.json"), encoding="utf-8"))
        self.assertEqual(rec["demo"], sha(self.DEMO), "the demo was rebuilt: run python3 tools/screenshots.py")
        self.assertEqual(set(rec["files"]), {"dashboard.png", "architecture.png"})
        for name, digest in rec["files"].items():
            self.assertEqual(digest, sha(os.path.join(REPO, "docs", name)), "%s changed by hand: retake it" % name)

    def test_V72_readme_text_is_the_build(self):
        page = read(self.DEMO)
        tag = re.search(r'<p class="v7-tag">([^<]+)</p>', page).group(1)
        self.assertIn("**%s**" % tag, README.split("## Install")[0], "tagline")
        rail = re.search(r'<h2 class="cl-who-h">([^<]+)</h2>', page).group(1)
        self.assertIn("**%s**" % rail, README, "rail title")
        bar = re.search(r'(<span class="co-slash">.*?</button>)\'', page).group(1)
        bar = " ".join(re.sub(r"<[^>]+>", " ", bar).split())
        self.assertEqual(bar, "/ install first, then run")
        self.assertEqual(README.count('"%s"' % bar), 2, "the bar, in the quick start and under Commands")
        self.assertNotRegex(README, r"console's (Install|Run) button|Needs the plugin")
        words = {3: "three", 4: "four", 5: "5", 6: "6", 7: "7", 10: "10", 13: "13"}
        agents = len(glob.glob(os.path.join(PLUGIN, "agents", "*.md")))
        self.assertIn("**The %s agents:**" % words[agents], README)
        q = json.load(open(os.path.join(PLUGIN, "reference", "questions.json"), encoding="utf-8"))
        gates = len([k for k in q["checkpoint_about"] if k.isdigit()])
        self.assertIn("**%s checkpoints**" % words[gates].capitalize(), README)
        self.assertIn("each of the %d checkpoints" % gates, README)
        screens = [x for x in q["setup"] if not all(y.get("only") for y in x)]  # V112: the lead question only for Lead gen and Conversion; V121: every other screen on every run
        self.assertIn("**Setup (%s short screens" % words[len(screens)], README)
        self.assertNotIn("what it found in the selected run", README)  # V64: the Architecture is never a run
        self.assertNotIn("unittest discover", README)  # the suite runs with pytest


if __name__ == "__main__":
    unittest.main()
