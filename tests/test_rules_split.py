"""V170: the rules are split so each step reads only what it needs, and no step's must-read is over its limit.

The Polarise run (2026-12-14) read the 133 KB rules.md only in part. reference/must-read.json lists the coordinator's
files per step; every rules file is read by some step or marked for maintainers; rule IDs are unique across files.
"""
import glob
import json
import os
import re
import unittest

from _lab import PLUGIN

REF = os.path.join(PLUGIN, "reference")
MAP = json.load(open(os.path.join(REF, "must-read.json"), encoding="utf-8"))


def size(rel):
    return os.path.getsize(os.path.join(PLUGIN, rel))


class RulesSplit(unittest.TestCase):
    def test_no_file_over_its_limit(self):
        for p in glob.glob(os.path.join(REF, "rules*.md")):
            self.assertLessEqual(os.path.getsize(p), MAP["max_file_bytes"], os.path.basename(p))

    def test_no_step_must_read_over_its_limit(self):
        for ph in MAP["phases"]:
            for f in ph["read"]:
                self.assertTrue(os.path.exists(os.path.join(PLUGIN, f)), f)
                self.assertLessEqual(size(f), MAP["max_file_bytes"], f)
            total = sum(size(f) for f in ph["read"])
            self.assertLessEqual(total, MAP["max_step_bytes"], "%s reads %d bytes" % (ph["phase"], total))

    def test_every_rules_file_is_read_or_for_maintainers(self):
        listed = {f for ph in MAP["phases"] for f in ph["read"]} | set(MAP["not_for_runs"])
        for p in glob.glob(os.path.join(REF, "rules*.md")):
            self.assertIn("reference/" + os.path.basename(p), listed, os.path.basename(p))
        for ph in MAP["phases"]:
            self.assertIn("reference/rules.md", ph["read"])
            self.assertIn("reference/rules-run.md", ph["read"])

    def test_every_step_has_a_phase(self):
        import timing
        steps = {s for ph in MAP["phases"] for s in ph["steps"]}
        want = set(timing.BUDGETS["full"]) | {"setup", "checkpoint-1", "checkpoint-2", "checkpoint-3", "inputs-merge",
                                              "08-simulation", "09-monitor", "10-recommendation", "wrap-up"}
        self.assertEqual(want - steps, set())
        self.assertEqual(len(steps), sum(len(ph["steps"]) for ph in MAP["phases"]), "a step in two phases")

    def test_rule_ids_are_unique_across_files(self):
        seen = {}
        for p in sorted(glob.glob(os.path.join(REF, "rules*.md"))):
            for rid in re.findall(r"(?m)^- \*\*([A-Z]+\d*)[.\s]", open(p, encoding="utf-8").read()):
                if rid == "V118":  # the model list in rules.md, and its one-line pointer in rules-run.md
                    continue
                self.assertNotIn(rid, seen, "%s in %s and %s" % (rid, seen.get(rid), os.path.basename(p)))
                seen[rid] = os.path.basename(p)
        for rid in ("V93", "V121", "V164", "V165", "V166", "V167", "V168", "V169", "V170", "V171", "V172"):
            self.assertIn(rid, seen)

    def test_the_coordinator_is_told_to_read_by_step(self):
        skill = open(os.path.join(PLUGIN, "skills", "run", "SKILL.md"), encoding="utf-8").read()
        self.assertIn("must-read.json", skill)
        self.assertIn("rules-run.md", skill)
        self.assertIn("must-read.json", open(os.path.join(REF, "rules.md"), encoding="utf-8").read())


if __name__ == "__main__":
    unittest.main()
