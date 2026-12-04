"""Tests for scripts/guard_write.py: who may write what.

Run: python3 -m unittest discover -s tests
"""
import json
import os
import subprocess
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lab import REPO, PLUGIN, PROJECT, SCRIPTS, FIXTURES, EXAMPLE_RUN, env  # noqa: E402,F401
ROOT = PROJECT
GUARD = os.path.join(SCRIPTS, "guard_write.py")


def guard(agent, tool, **tool_input):
    call = {"tool_name": tool, "tool_input": tool_input, "cwd": ROOT}
    env = dict(os.environ, CLAUDE_PROJECT_DIR=ROOT)
    return subprocess.run([sys.executable, "-I", GUARD, agent], cwd=ROOT, env=env,
                          input=json.dumps(call), capture_output=True, text=True).returncode


def write(agent, path, tool="Write"):
    return guard(agent, tool, file_path=path)


class InputsFile(unittest.TestCase):
    """No agent writes companies/<company>/inputs.md; the coordinator merges wave-1 rows into it."""

    AGENTS = ["competitor-scout", "content-analyst", "ads-analyst", "market-researcher", "brand-auditor",
              "strategist", "seo", "copywriter", "verifier", "media-planner", "simulator", "monitor"]

    def matrix(self, calls):
        """Run the hook for every (agent, path, tool) side by side (each still its own process); results in order."""
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=8) as pool:
            return list(zip(calls, pool.map(lambda c: write(c[0], c[1], c[2]), calls)))

    def test_no_agent_may_write_inputs_file(self):
        calls = [(agent, path, tool) for agent in self.AGENTS for tool in ("Write", "Edit", "MultiEdit")
                 for path in ("companies/acme/inputs.md", "companies/acme/inputs.md", "companies/_template/inputs.md")]
        for (agent, path, tool), code in self.matrix(calls):
            with self.subTest(agent=agent, tool=tool, path=path):
                self.assertEqual(code, 2)

    def test_no_agent_may_write_idea_bank(self):
        """companies/<company>/ideas.md is appended by the coordinator at wrap-up, never by an agent."""
        calls = [(agent, path, tool) for agent in self.AGENTS for tool in ("Write", "Edit")
                 for path in ("companies/acme/ideas.md", "companies/_template/ideas.md")]
        for (agent, path, tool), code in self.matrix(calls):
            with self.subTest(agent=agent, tool=tool, path=path):
                self.assertEqual(code, 2)

    def test_absolute_and_dotted_paths_also_blocked(self):
        self.assertEqual(write("brand-auditor", os.path.join(ROOT, "companies", "acme", "inputs.md")), 2)
        self.assertEqual(write("market-researcher", "runs/x/../../companies/acme/inputs.md"), 2)
        self.assertEqual(write("brand-auditor", "companies/acme/../_template/brand.md"), 2)

    def test_wave1_agents_write_their_own_json(self):
        self.assertEqual(write("brand-auditor", "runs/2026-11-20-x/05-brand.json"), 0)
        self.assertEqual(write("brand-auditor", "companies/acme/brand.md", "Edit"), 0)
        self.assertEqual(write("brand-auditor", "companies/acme/brand.md"), 0)
        self.assertEqual(write("market-researcher", "runs/2026-11-20-x/04-market.json"), 0)
        self.assertEqual(write("market-researcher", "benchmarks/channels.md", "Edit"), 0)

    def test_wave1_agents_cannot_write_each_other(self):
        self.assertEqual(write("brand-auditor", "runs/2026-11-20-x/04-market.json"), 2)
        self.assertEqual(write("market-researcher", "runs/2026-11-20-x/05-brand.json"), 2)
        self.assertEqual(write("market-researcher", "companies/acme/brand.md"), 2)

    def test_template_and_old_paths_are_closed(self):
        """The template is never written; the old brand/ folder no longer exists for any agent."""
        for tool in ("Write", "Edit"):
            self.assertEqual(write("brand-auditor", "companies/_template/brand.md", tool), 2)
            self.assertEqual(write("brand-auditor", "companies/_template/README.md", tool), 2)
        self.assertEqual(write("brand-auditor", "brand/acme-brand.md"), 2)
        self.assertEqual(write("brand-auditor", "companies/acme/notes/brand.md"), 2)  # one folder deep only


class OwnFiles(unittest.TestCase):
    def test_each_agent_writes_only_its_step(self):
        self.assertEqual(write("competitor-scout", "runs/r/01-competitors.json"), 0)
        self.assertEqual(write("competitor-scout", "runs/r/02-content.json"), 2)
        self.assertEqual(write("strategist", "runs/r/06-strategy.json"), 0)
        self.assertEqual(write("strategist", "runs/r/06-strategy.md"), 2)  # V96: no markdown step files
        self.assertEqual(write("copywriter", "runs/r/07-verify.json"), 2)
        self.assertEqual(write("verifier", "runs/r/07-verify.json"), 0)

    def test_no_agent_writes_run_state_or_learnings(self):
        for agent in InputsFile.AGENTS:
            with self.subTest(agent=agent):
                self.assertEqual(write(agent, "runs/r/state.json"), 2)
                self.assertEqual(write(agent, "learnings.md"), 2)
                self.assertEqual(write(agent, "runs/r/10-recommendation.json"), 2)

    def test_star_does_not_cross_folders(self):
        self.assertEqual(write("strategist", "runs/a/b/06-strategy.md"), 2)

    def test_memory_folder(self):
        self.assertEqual(write("ads-analyst", ".claude/agent-memory/campaign-lab-ads-analyst/notes.md"), 2)  # V103: no memory writes
        self.assertEqual(write("ads-analyst", ".claude/agent-memory/campaign-lab-content-analyst/notes.md"), 2)

    def test_unknown_agent_blocked(self):
        self.assertEqual(write("coordinator", "runs/r/state.json"), 2)


class Commands(unittest.TestCase):
    def test_merge_script_not_runnable_by_agents(self):
        cmd = "python3 scripts/merge_inputs.py runs/r"
        for agent in ("market-researcher", "brand-auditor", "simulator"):
            with self.subTest(agent=agent):
                self.assertEqual(guard(agent, "Bash", command=cmd), 2)

    def test_teardown_rules(self):
        base = "cl-teardown "
        self.assertEqual(guard("ads-analyst", "Bash", command=base + "ads acme.com --out runs/r/raw/03-acme.json"), 0)
        self.assertEqual(guard("ads-analyst", "Bash", command=base + "sc-ads acme.com"), 2)
        self.assertEqual(guard("ads-analyst", "Bash", command=base + "ads acme.com --out runs/r/raw/02-acme.json"), 2)
        self.assertEqual(guard("ads-analyst", "Bash", command=base + "ads acme.com | cat"), 2)


if __name__ == "__main__":
    unittest.main()


class EvidenceFiles(unittest.TestCase):
    """Each agent writes its own NN-step.evidence.json, no other step's, and never messages.json."""

    OWN = {
        "competitor-scout": "01-competitors", "content-analyst": "02-content", "ads-analyst": "03-ads",
        "market-researcher": "04-market", "brand-auditor": "05-brand", "strategist": "06-strategy",
        "copywriter": "07-copy", "verifier": "07-verify", "media-planner": "08-media-plan",
    }  # 08-simulation and 09-monitor are written by code (cl-simfiles, V88), never by an agent

    def test_each_agent_writes_its_own_evidence_file(self):
        for agent, stem in self.OWN.items():
            with self.subTest(agent=agent):
                self.assertEqual(write(agent, f"runs/2026-11-21-x/{stem}.evidence.json"), 0)

    def test_no_agent_writes_another_steps_evidence_file(self):
        stems = list(self.OWN.values())
        for agent, stem in self.OWN.items():
            other = stems[(stems.index(stem) + 1) % len(stems)]
            with self.subTest(agent=agent, other=other):
                self.assertEqual(write(agent, f"runs/2026-11-21-x/{other}.evidence.json"), 2)

    def test_no_agent_writes_messages_file(self):
        for agent in self.OWN:
            for tool in ("Write", "Edit"):
                with self.subTest(agent=agent, tool=tool):
                    self.assertEqual(write(agent, "runs/2026-11-21-x/messages.json", tool), 2)
