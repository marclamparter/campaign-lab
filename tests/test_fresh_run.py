"""V77: a new run gets every page rule, not only the shipped examples.

tests/_fresh.py builds a fresh project with one run of the user's own from the plugin's builder (synthetic Setup inputs:
a key-metric list with repeats and a combined label, custom fields, connections, a long budget note, region and
audience). The run's data is checked here; then the run-generic page tests run again against that project, where
the new run is the one the page opens on: Inputs (V75-V77), the install bar and console (V67, V70, P2), the Architecture
and its pop-ups (V64-V66), phones (V59, V60, V66) and the text and layout checks (L1, W1, W2, V13). The README rules
(V72) check the demo built from the examples, so they hold for every run.
"""
import json
import os
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _lab  # noqa: E402
import _fresh  # noqa: E402

sys.path.insert(0, os.path.join(_lab.PLUGIN, "dashboard", "v7-publish"))
import collide  # noqa: E402

TESTS = os.path.dirname(os.path.abspath(__file__))
# the run-generic page tests: each loops over every run, or checks the page the project opens on
AGAIN = ["test_front_inputs.py::FullValues", "test_install_steps.py::Page", "test_console_modes.py",
         "test_architecture_general.py", "test_mobile_fixes.py::Phone", "test_text_collisions.py"]


def fresh_front():
    rows = json.load(open(os.path.join(_fresh.project(), "dashboard", "data", "front.json"), encoding="utf-8"))
    return next(r for r in rows if not str(r["cl_run"]).startswith("example"))


class FreshData(unittest.TestCase):
    def test_V77_the_new_run_is_the_default_and_its_data_is_clean(self):
        import lab_map
        runs = lab_map.read_runs(_fresh.project())
        self.assertEqual(lab_map.default_run(runs), fresh_front()["cl_run"])  # the page opens on it
        f = fresh_front()
        km = f["key_metrics"]
        self.assertEqual(km[0], "Cost per MQL")  # the main metric first
        self.assertEqual(len({m.lower() for m in km}), len(km), km)  # "Leads", "leads", "cost per MQL": once each
        self.assertIn("Reach", km)
        self.assertIn("New visitors", km)  # Setup's combined label is split too
        self.assertFalse([m for m in km if " and " in m], km)
        self.assertIn("Q1 only", f["budget_note"])  # the budget custom field goes to Budget
        self.assertFalse([c for c in f["custom"] if "Lead =" in c or "Q1 only" in c], f["custom"])  # V24, Budget
        self.assertEqual(len(f["custom"]), 3)
        self.assertEqual(len(f["connected"]), 4)


@unittest.skipUnless(os.path.exists(collide.CHROME), "needs Chrome")
class FreshPage(unittest.TestCase):
    def test_V77_every_run_generic_page_test_passes_for_a_new_run(self):
        root = _fresh.project()
        env = dict(os.environ, CL_TEST_PROJECT=root, CLAUDE_PROJECT_DIR=root)
        r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "-n", "0"] + AGAIN,
                           cwd=TESTS, env=env, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout[-6000:] + r.stderr[-2000:])


if __name__ == "__main__":
    unittest.main()
