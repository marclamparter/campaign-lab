"""The plugin package: paths named in its text exist, the write guard reads the agent from the hook
input, and cl-setup builds a project without overwriting anything."""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _lab import REPO, PLUGIN, PROJECT, SCRIPTS, env  # noqa: E402
import setup_project  # noqa: E402

TEXT = glob.glob(os.path.join(PLUGIN, "agents", "*.md")) + glob.glob(os.path.join(PLUGIN, "reference", "*.md")) + \
    glob.glob(os.path.join(PLUGIN, "skills", "*", "SKILL.md")) + glob.glob(os.path.join(PLUGIN, "templates", "**", "*.md"), recursive=True)


class Package(unittest.TestCase):
    def test_plugin_paths_exist(self):
        bad = []
        for f in TEXT:
            for p in re.findall(r"\$\{CLAUDE_PLUGIN_ROOT\}/([\w./-]+)", open(f, encoding="utf-8").read()):
                p = p.rstrip(".")
                if "<" not in p and not os.path.exists(os.path.join(PLUGIN, p)):
                    bad.append("%s: %s" % (os.path.relpath(f, PLUGIN), p))
        self.assertEqual(bad, [])

    def test_commands_exist(self):
        named = set()
        for f in TEXT:
            named |= set(re.findall(r"`(cl-[a-z-]+)", open(f, encoding="utf-8").read()))
        have = set(os.listdir(os.path.join(PLUGIN, "bin")))
        self.assertTrue(named)
        self.assertEqual(named - have, set())
        for b in have:
            self.assertTrue(os.access(os.path.join(PLUGIN, "bin", b), os.X_OK), b)

    def test_no_old_paths(self):
        old = re.compile(r"\.claude/(agents|skills|reference)/|python3 scripts/|\bCLAUDE\.md\b")
        self.assertEqual([os.path.relpath(f, PLUGIN) for f in TEXT if f.find("/skills/") < 0 or "/run/" in f or "/setup/" in f
                          if old.search(open(f, encoding="utf-8").read())], [])

    def test_manifests(self):
        p = json.load(open(os.path.join(PLUGIN, ".claude-plugin", "plugin.json")))
        m = json.load(open(os.path.join(REPO, ".claude-plugin", "marketplace.json")))
        self.assertEqual(p["name"], "campaign-lab")
        self.assertEqual(p["license"], "MIT")
        self.assertEqual(m["plugins"][0]["source"], "./plugins/campaign-lab")
        hooks = json.load(open(os.path.join(PLUGIN, "hooks", "hooks.json")))["hooks"]
        self.assertEqual(set(hooks), {"PreToolUse", "PostToolUse", "UserPromptSubmit", "Stop", "SubagentStart", "SubagentStop"})  # V93: timing hooks; S6; V147
        for f in glob.glob(os.path.join(PLUGIN, "agents", "*.md")):
            self.assertNotIn("\nhooks:", open(f).read().split("\n---", 1)[0], f)  # ignored in plugin agents

    def test_no_company_data_in_repo(self):
        self.assertFalse(os.path.exists(os.path.join(REPO, "companies")))
        self.assertFalse(os.path.exists(os.path.join(REPO, "runs")))
        self.assertEqual(sorted(os.listdir(os.path.join(PLUGIN, "example", "companies"))), ["anthropic", "harvey", "kuka", "langchain", "perplexity", "supabase"])
        self.assertEqual(sorted(os.listdir(os.path.join(PLUGIN, "example", "runs"))),
                         ["example-claude-design", "example-harvey-command-center", "example-kuka-linear-units",
                          "example-langchain-langsmith-platform", "example-perplexity-search-api",
                          "example-supabase-database"])  # fix C, V22: six examples (1.2.9 adds LangChain, frozen on 1.2.8)


def hook(call):
    return subprocess.run([sys.executable, "-I", os.path.join(SCRIPTS, "guard_write.py")], env=env(),
                          input=json.dumps(call), capture_output=True, text=True).returncode


class GuardFromHookInput(unittest.TestCase):
    def write(self, agent_type, path):
        call = {"tool_name": "Write", "tool_input": {"file_path": path}, "cwd": PROJECT}
        if agent_type:
            call["agent_type"] = agent_type
        return hook(call)

    def test_agent_type_picks_the_rules(self):
        self.assertEqual(self.write("campaign-lab:media-planner", "runs/r/08-media-plan.json"), 0)
        self.assertEqual(self.write("campaign-lab:media-planner", "runs/r/raw/08-sim-input.json"), 0)  # V88
        self.assertEqual(self.write("campaign-lab:media-planner", "runs/r/08-simulation.json"), 2)  # written by code
        self.assertEqual(self.write("campaign-lab:media-planner", "runs/r/01-competitors.json"), 2)
        self.assertEqual(self.write("campaign-lab:media-planner", ".claude/agent-memory/campaign-lab-media-planner/a.md"), 2)  # V103: no memory writes
        self.assertEqual(self.write("campaign-lab:media-planner", ".claude/agent-memory/campaign-lab-verifier/a.md"), 2)
        self.assertEqual(self.write("campaign-lab:simulator", "runs/r/08-simulation.json"), 2)  # no such agent now
        self.assertEqual(self.write("campaign-lab:nobody", "runs/r/08-simulation.json"), 2)

    def test_main_thread_and_other_agents_pass(self):
        self.assertEqual(self.write(None, "runs/r/state.json"), 0)  # the coordinator
        self.assertEqual(self.write("general-purpose", "anything.md"), 0)
        self.assertEqual(self.write("other-plugin:simulator", "anything.md"), 0)

    def test_bash_commands(self):
        call = {"tool_name": "Bash", "agent_type": "campaign-lab:media-planner", "cwd": PROJECT,
                "tool_input": {"command": "cl-simulate runs/r/raw/08-media-plan-sim-input.json --out runs/r/raw/08-media-plan-sim.json"}}
        self.assertEqual(hook(call), 0)
        call["tool_input"]["command"] = "rm -rf runs"
        self.assertEqual(hook(call), 2)


class Setup(unittest.TestCase):
    def test_fresh_and_again(self):
        tmp = tempfile.mkdtemp()
        try:
            done = setup_project.setup(tmp)
            for rel in ("learnings.md", os.path.join("benchmarks", "channels.md"), os.path.join("companies", "anthropic"),
                        os.path.join("runs", "example-claude-design"), ".gitignore"):
                self.assertIn(rel, done)
                self.assertTrue(os.path.exists(os.path.join(tmp, rel)), rel)
            with open(os.path.join(tmp, "learnings.md"), "w") as f:
                f.write("mine")
            self.assertEqual(setup_project.setup(tmp), [])  # nothing again, nothing overwritten
            self.assertEqual(open(os.path.join(tmp, "learnings.md")).read(), "mine")
            gi = open(os.path.join(tmp, ".gitignore")).read().splitlines()
            for line in ("companies/", "runs/", "secrets.local.env", "dashboard/"):
                self.assertEqual(gi.count(line), 1, line)
        finally:
            shutil.rmtree(tmp)

    def test_no_example(self):
        tmp = tempfile.mkdtemp()
        try:
            setup_project.setup(tmp, example=False)
            self.assertEqual(os.listdir(os.path.join(tmp, "runs")), [])
        finally:
            shutil.rmtree(tmp)


if __name__ == "__main__":
    unittest.main()
