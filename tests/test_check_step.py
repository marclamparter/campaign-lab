"""Tests for scripts/check_step.py (the coordinator's check after every agent pass).

Run: python3 -m unittest discover -s tests
"""
import json
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import check_step  # noqa: E402

GOOD = {"schema": "campaign-lab/step@2", "step": "08-simulation", "agent": "simulator", "company": "testco",
        "product": "p", "status": "complete", "headline": "h", "summary": ["s"], "data": {}}


class CheckStep(unittest.TestCase):
    def setUp(self):
        self.run = tempfile.mkdtemp()
        json.dump({"company": "testco", "product": "p"}, open(os.path.join(self.run, "state.json"), "w"))

    def tearDown(self):
        shutil.rmtree(self.run)

    def write(self, text, name="08-simulation.json"):
        with open(os.path.join(self.run, name), "w") as f:
            f.write(text)

    def test_valid_file_passes(self):
        self.write(json.dumps(GOOD))
        self.write("{}", "08-simulation.evidence.json")
        self.write("# report", "08-simulation.md")
        self.assertEqual(check_step.check(self.run, "08-simulation"), ([], []))
        self.assertEqual(check_step.main([self.run, "08-simulation"]), 0)

    def test_missing_report_is_a_fix(self):
        self.write(json.dumps(dict(GOOD, report="runs/x/08-simulation.md")))
        self.write("{}", "08-simulation.evidence.json")
        problems, warns = check_step.check(self.run, "08-simulation", need_report=True)
        self.assertTrue(any("readable report" in p for p in problems), problems)
        self.assertTrue(any("readable report" in w for w in check_step.check(self.run, "08-simulation")[1]))

    def test_broken_json_is_a_fix(self):
        self.write(json.dumps(GOOD)[:-5] + "}}}")  # one brace too many, like the run 6 finishing pass
        problems, _ = check_step.check(self.run, "08-simulation")
        self.assertEqual(len(problems), 1)
        self.assertIn("not valid JSON", problems[0])
        self.assertEqual(check_step.main([self.run, "08-simulation"]), 1)

    def test_wrong_company_status_and_missing_keys(self):
        self.write(json.dumps(dict(GOOD, company="other", status="done", headline=None)))
        problems, warnings = check_step.check(self.run, "08-simulation")
        text = "\n".join(problems)
        for part in ("company is 'other'", "status 'done'", "'headline'"):
            self.assertIn(part, text)
        self.assertIn("08-simulation.evidence.json is missing", warnings)

    def test_hook_checks_only_step_files(self):
        runs = os.path.join(self.run, "runs", "r1")
        os.makedirs(runs)
        shutil.copy(os.path.join(self.run, "state.json"), runs)
        call = lambda p: json.dumps({"tool_name": "Write", "tool_input": {"file_path": p}})
        bad = os.path.join(runs, "08-simulation.json")
        with open(bad, "w") as f:
            f.write("{broken")
        self.assertEqual(check_step.hook(call(bad)), 2)
        self.assertEqual(check_step.hook(call(os.path.join(runs, "08-simulation.evidence.json"))), 2)  # checks its step
        self.assertEqual(check_step.hook(call(os.path.join(runs, "state.json"))), 0)
        self.assertEqual(check_step.hook(call(os.path.join(runs, "raw", "08-sim-input.json"))), 0)
        self.assertEqual(check_step.hook(call(os.path.join(self.run, "notes.json"))), 0)
        self.assertEqual(check_step.hook("not json"), 0)
        with open(bad, "w") as f:
            json.dump(GOOD, f)
        self.assertEqual(check_step.hook(call(bad)), 0)

    def test_missing_file_and_usage(self):
        self.assertIn("is missing", check_step.check(self.run, "09-monitor")[0][0])
        self.assertEqual(check_step.main([]), 2)


if __name__ == "__main__":
    unittest.main()
