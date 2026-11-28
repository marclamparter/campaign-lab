"""scripts/lab_map.py: the lab's shape is read from the project files, and a change there shows up."""
import json
import os
import shutil
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import lab_map  # noqa: E402

DUMMY = """---
name: dummy-checker
description: Test agent.
tools: Read
model: haiku
lab: {"step": 9, "phase": 3, "outputs": ["09-dummy"], "rail": ["dummy"], "rail_name": "Dummy check", "summary": "Checks nothing"}
---
Test only.
"""


def copy_lab():
    tmp = tempfile.mkdtemp()
    for rel in ("CLAUDE.md", "playbook.md"):
        shutil.copy(os.path.join(ROOT, rel), tmp)
    shutil.copytree(os.path.join(ROOT, ".claude", "agents"), os.path.join(tmp, ".claude", "agents"))
    shutil.copytree(os.path.join(ROOT, ".claude", "reference"), os.path.join(tmp, ".claude", "reference"))
    os.makedirs(os.path.join(tmp, ".claude", "skills", "campaign-lab"))
    shutil.copy(os.path.join(ROOT, ".claude", "skills", "campaign-lab", "SKILL.md"),
                os.path.join(tmp, ".claude", "skills", "campaign-lab"))
    return tmp


class LabMap(unittest.TestCase):
    def test_project(self):
        lab = lab_map.load(ROOT)
        names = {os.path.splitext(f)[0] for f in os.listdir(os.path.join(ROOT, ".claude", "agents")) if f.endswith(".md")}
        self.assertEqual({a["name"] for a in lab["agents"]}, names)
        for a in lab["agents"]:
            self.assertIn(">%s<" % a["label"], lab["arch_svg"])
            self.assertIn(a["name"], [r["key"] for r in lab["rail"]])  # every agent is a step
        ET.fromstring(lab["arch_svg"])  # well-formed
        self.assertEqual([c["n"] for c in lab["cards"]], sorted(c["n"] for c in lab["cards"]))
        json.dumps(lab_map.dataset(lab))

    def test_new_agent_shows(self):
        tmp = copy_lab()
        try:
            with open(os.path.join(tmp, ".claude", "agents", "dummy-checker.md"), "w") as f:
                f.write(DUMMY)
            lab = lab_map.load(tmp)
            keys = [r["key"] for r in lab["rail"]]
            self.assertIn("dummy-checker", keys)
            self.assertLess(keys.index("dummy-checker"), keys.index("final"))  # by its step, before 10-recommendation
            self.assertEqual(lab["rail"][keys.index("dummy-checker")]["files"], ["09-dummy"])
            self.assertEqual(lab["rail"][keys.index("dummy-checker")]["name"], "Dummy check")
            self.assertIn(">Dummy checker<", lab["arch_svg"])
            self.assertIn("09-dummy", lab["step_files"])
            ET.fromstring(lab["arch_svg"])
        finally:
            shutil.rmtree(tmp)

    def test_missing_lab_field_fails(self):
        tmp = copy_lab()
        try:
            with open(os.path.join(tmp, ".claude", "agents", "dummy-checker.md"), "w") as f:
                f.write(DUMMY.replace(', "summary": "Checks nothing"', ""))
            with self.assertRaises(SystemExit) as e:
                lab_map.load(tmp)
            self.assertIn("lab.summary", str(e.exception))
        finally:
            shutil.rmtree(tmp)

    def test_page_draws_the_lab(self):
        page = os.path.join(ROOT, "dashboard", "v7-publish")
        self.assertEqual(lab_map.hardcoded(lab_map.load(ROOT), page), [])

    def test_check_finds_a_written_name(self):
        tmp = tempfile.mkdtemp()
        try:
            src = os.path.join(ROOT, "dashboard", "v7-publish")
            for f in os.listdir(src):
                if f == "index.html" or f.endswith(".js"):
                    shutil.copy(os.path.join(src, f), tmp)
            with open(os.path.join(tmp, "extra.js"), "w") as f:
                f.write('var x = "Competitor scout"; // "Strategist" in a comment is fine\n')
            found = lab_map.hardcoded(lab_map.load(ROOT), tmp)
            self.assertEqual(found, ["extra.js: agent 'Competitor scout' written in the page"])
        finally:
            shutil.rmtree(tmp)


if __name__ == "__main__":
    unittest.main()


class DefaultRun(unittest.TestCase):
    def test_newest_own_run_else_the_example(self):
        ex = {"n": "example"}
        self.assertEqual(lab_map.default_run([ex, {"n": "1"}, {"n": "2"}]), "2")
        self.assertEqual(lab_map.default_run([ex]), "example")
        self.assertIsNone(lab_map.default_run([]))

