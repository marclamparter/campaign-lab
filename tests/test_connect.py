"""Connections: scripts/connect.py, the secrets guard, and what the dashboard build does with them.
A fake key must never appear in any output; a missing key falls back to public research."""
import http.server
import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.join(ROOT, "tests"))
import connect  # noqa: E402
import build_dashboard as bd  # noqa: E402
import test_build_dashboard as tb  # noqa: E402

FAKE = "FAKEKEY-0123456789abcdef-not-real"
CONNECTIONS = {"asked": "2026-11-28", "choice": "test", "channels": {"include": [], "exclude": ["Meta"]},
               "sources": [{"name": "Ads account", "kind": "api_key", "fetcher": "example", "key": "TESTCO_ADS_KEY", "feeds": ["media-planner"]},
                           {"name": "CRM", "kind": "api_key", "fetcher": "example", "key": "TESTCO_CRM_KEY", "feeds": ["simulator"]},
                           {"name": "HubSpot", "kind": "connector", "connector": "HubSpot", "feeds": ["strategist"]}],
               "outputs": [{"name": "Results webhook", "kind": "webhook", "key": "TESTCO_WEBHOOK_URL"}]}


def project(secrets):
    root = tempfile.mkdtemp()
    os.makedirs(os.path.join(root, "companies", "testco"))
    with open(os.path.join(root, "companies", "testco", "connections.md"), "w") as f:
        f.write("# Connections\n\n```json connections\n%s\n```\n" % json.dumps(CONNECTIONS))
    with open(os.path.join(root, connect.SECRETS), "w") as f:
        f.write("".join("%s=%s\n" % kv for kv in secrets.items()))
    run = os.path.join(root, "runs", "2026-11-28-testco-run")
    os.makedirs(run)
    with open(os.path.join(run, "state.json"), "w") as f:
        json.dump({"run": "runs/2026-11-28-testco-run", "company": "testco", "dashboard": {"url": "https://example.com/dash"}}, f)
    with open(os.path.join(run, "10-recommendation.json"), "w") as f:
        json.dump({"headline": "Test recommendation.", "summary": ["Line one."]}, f)
    return root, run


def all_text(root):
    out = []
    for d, _, files in os.walk(root):
        for n in files:
            if n != connect.SECRETS:
                out.append(open(os.path.join(d, n), encoding="utf-8", errors="replace").read())
    return "\n".join(out)


class Status(unittest.TestCase):
    def setUp(self):
        self.root, self.run = project({"TESTCO_ADS_KEY": FAKE})

    def tearDown(self):
        shutil.rmtree(self.root)

    def test_present_missing_and_connector(self):
        out = connect.status("testco", self.run, root=self.root)
        rows = {r["name"]: r for r in out["sources"] + out["outputs"]}
        self.assertTrue(rows["Ads account"]["ok"])
        self.assertFalse(rows["CRM"]["ok"])
        self.assertIn("public research", rows["CRM"]["status"])  # missing key: falls back, and says so
        self.assertIsNone(rows["HubSpot"]["ok"])
        self.assertEqual(out["channels"]["exclude"], ["Meta"])
        self.assertTrue(os.path.exists(os.path.join(self.run, "raw", "connections.json")))
        self.assertNotIn(FAKE, all_text(self.root))  # the fake key is in no file but the secrets file

    def test_no_connections_file_is_public_research(self):
        out = connect.status("nobody", root=self.root)
        self.assertFalse(out["asked"])
        self.assertEqual(out["sources"], [])

    def test_add_key_writes_an_empty_line_only(self):
        msg = connect.add_key("TESTCO_NEW_KEY", root=self.root)
        text = open(os.path.join(self.root, connect.SECRETS)).read()
        self.assertIn("TESTCO_NEW_KEY=\n", text)
        self.assertIn(FAKE, text)  # existing lines kept
        self.assertEqual(oct(os.stat(os.path.join(self.root, connect.SECRETS)).st_mode & 0o777), "0o600")
        self.assertIn("not in the chat", msg)
        with self.assertRaises(connect.ConnectError):
            connect.add_key("bad name", root=self.root)

    def test_redact(self):
        self.assertEqual(connect.redact("x %s y" % FAKE, {"K": FAKE}), "x [redacted] y")


class Webhook(unittest.TestCase):
    def setUp(self):
        self.got = []
        got = self.got

        class H(http.server.BaseHTTPRequestHandler):
            def do_POST(self):
                got.append(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
                self.send_response(200)
                self.end_headers()

            def log_message(self, *a):
                pass
        self.srv = http.server.HTTPServer(("127.0.0.1", 0), H)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.url = "http://127.0.0.1:%d/hook-%s" % (self.srv.server_port, FAKE)
        self.root, self.run = project({"TESTCO_WEBHOOK_URL": self.url})

    def tearDown(self):
        self.srv.shutdown()
        shutil.rmtree(self.root)

    def test_no_send_without_yes(self):
        with self.assertRaises(connect.ConnectError):
            connect.send("testco", "Results webhook", self.run, yes=False, root=self.root)
        self.assertEqual(self.got, [])

    def test_send_after_yes(self):
        r = connect.send("testco", "Results webhook", self.run, yes=True, root=self.root)
        self.assertTrue(r["ok"], r)
        self.assertEqual(self.got[0]["recommendation"], "Test recommendation.")
        self.assertEqual(self.got[0]["dashboard"], "https://example.com/dash")
        self.assertNotIn(FAKE, all_text(self.root))  # the URL (a secret) is not in the send log

    def test_missing_url_is_not_sent(self):
        os.remove(os.path.join(self.root, connect.SECRETS))
        r = connect.send("testco", "Results webhook", self.run, yes=True, root=self.root)
        self.assertFalse(r["ok"])
        self.assertIn("key missing", r["status"])


class Guard(unittest.TestCase):
    def call(self, tool, **args):
        p = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "scripts", "guard_write.py"), "--secrets"],
                           input=json.dumps({"tool_name": tool, "tool_input": args}), capture_output=True, text=True)
        return p.returncode

    def test_no_tool_touches_the_secrets_file(self):
        self.assertEqual(self.call("Read", file_path=connect.SECRETS), 2)
        self.assertEqual(self.call("Bash", command="cat " + connect.SECRETS), 2)
        self.assertEqual(self.call("Glob", pattern="*" + connect.SECRETS), 2)
        self.assertEqual(self.call("Edit", file_path=connect.SECRETS, old_string="a", new_string="b"), 2)

    def test_connect_py_and_other_files_are_fine(self):
        self.assertEqual(self.call("Bash", command="python3 scripts/connect.py add-key X_KEY"), 0)
        self.assertEqual(self.call("Read", file_path="CLAUDE.md"), 0)
        self.assertEqual(self.call("Write", file_path="notes.md", content="see " + connect.SECRETS), 0)

    def test_gitignored_and_export_ignored(self):
        self.assertEqual(subprocess.run(["git", "check-ignore", "-q", connect.SECRETS], cwd=ROOT).returncode, 0)
        attrs = subprocess.run(["git", "check-attr", "export-ignore", connect.SECRETS], cwd=ROOT, capture_output=True, text=True).stdout
        self.assertIn("export-ignore: set", attrs)


class Build(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def connections(self, run, **kw):
        os.makedirs(os.path.join(run, "raw"), exist_ok=True)
        cj = {"channels": {"include": [], "exclude": kw.get("exclude", [])},
              "sources": [{"name": "Ads account", "kind": "api_key", "ok": True}, {"name": "CRM", "kind": "api_key", "ok": False}],
              "outputs": []}
        json.dump(cj, open(os.path.join(run, "raw", "connections.json"), "w"))

    def test_connected_field(self):
        run = tb.make_run(self.tmp)
        self.connections(run)
        bd.build(run, os.path.join(self.tmp, "o"))
        f = tb.load(os.path.join(self.tmp, "o"), "front.json")[0]
        self.assertEqual(f["connected"], ["Ads account: connected", "CRM: key missing, public research"])

    def test_excluded_channel_is_an_error(self):
        def mutate(docs, state):
            docs["06-strategy"]["data"]["channels"] = ["LinkedIn"]
        run = tb.make_run(self.tmp, mutate)
        self.connections(run, exclude=["LinkedIn"])
        m = bd.build(run, os.path.join(self.tmp, "o"))
        self.assertTrue(any("LinkedIn is excluded" in e["text"] for e in m["validation"]["errors"]))

    def test_a_key_in_a_run_file_stops_the_build(self):
        def mutate(docs, state):
            docs["06-strategy"]["summary"] = ["token xoxb-1234567890-abcdefghij leaked"]
        run = tb.make_run(self.tmp, mutate)
        out = os.path.join(self.tmp, "o")
        with self.assertRaises(SystemExit) as e:
            bd.build(run, out)
        self.assertIn("a Slack token", str(e.exception))
        self.assertNotIn("xoxb-1234567890", str(e.exception))
        self.assertFalse(os.path.exists(os.path.join(out, "front.json")))  # nothing written

    def test_a_secrets_value_stops_the_build(self):
        def mutate(docs, state):
            docs["06-strategy"]["summary"] = ["value %s here" % FAKE]
        run = tb.make_run(self.tmp, mutate)
        orig = connect.load_secrets
        connect.load_secrets = lambda root=None: {"TESTCO_ADS_KEY": FAKE}
        try:
            with self.assertRaises(SystemExit) as e:
                bd.build(run, os.path.join(self.tmp, "o"))
        finally:
            connect.load_secrets = orig
        self.assertIn("TESTCO_ADS_KEY", str(e.exception))
        self.assertNotIn(FAKE, str(e.exception))


if __name__ == "__main__":
    unittest.main()
