"""The dashboard's safe markdown renderer (dashboard/v7-publish/markdown.js), run in Node with a tiny stand-in
document: HTML stays text, only web links become links. Skipped if Node is not installed.

Also V68: there is one dashboard page, dashboard/v7-publish/. The old page template (dashboard/template/) is gone and
nothing may point at it again, so two pages can never drift apart.
"""
import json
import os
import shutil
import subprocess
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.join(REPO, "plugins", "campaign-lab")
PAGE = os.path.join(ROOT, "dashboard", "v7-publish")
NODE = shutil.which("node")


class OnePage(unittest.TestCase):
    def test_V68_one_dashboard_page(self):
        self.assertEqual([d for d in sorted(os.listdir(os.path.join(ROOT, "dashboard"))) if not d.startswith(".")], ["v7-publish"])
        out = subprocess.run(["git", "grep", "-n", "dashboard/template\\|TEMPLATE_DIR", "--", "plugins", "tests", "tools"],
                             cwd=REPO, capture_output=True, text=True).stdout
        self.assertEqual([l for l in out.splitlines() if not l.startswith(("tests/test_markdown.py", "plugins/campaign-lab/reference/rules.md"))], [])  # the rule names it as gone


NODE_HARNESS = r"""
const md = require(process.argv[1]);
// Minimal document: records nodes; text only through createTextNode/textContent.
function Node(tag) { this.tag = tag; this.children = []; this.attrs = {}; this._text = null; this.className = ""; }
Node.prototype.appendChild = function (c) { this.children.push(c); return c; };
Node.prototype.setAttribute = function (k, v) { this.attrs[k] = String(v); };
Object.defineProperty(Node.prototype, "textContent", {
  set(v) { this._text = String(v); this.children = []; },
  get() { return this._text !== null ? this._text : this.children.map(c => c.textContent).join(""); }
});
Object.defineProperty(Node.prototype, "innerHTML", { set() { throw new Error("innerHTML used"); } });
const doc = {
  createElement: t => new Node(t),
  createTextNode: s => { const n = new Node("#text"); n._text = String(s); return n; }
};
function find(n, tag, out) { out = out || []; if (n.tag === tag) out.push(n); n.children.forEach(c => find(c, tag, out)); return out; }
const input = require("fs").readFileSync(0, "utf8");
const cases = JSON.parse(input);
const res = {};
for (const [name, text] of Object.entries(cases)) {
  const root = new Node("div");
  md.render(text, root, doc);
  const box = root.children[0];
  res[name] = {
    text: box.textContent,
    tags: Array.from(new Set((function all(n, a) { a.push(n.tag); n.children.forEach(c => all(c, a)); return a; })(box, []))),
    links: find(box, "a").map(a => a.attrs),
    cells: find(box, "td").map(td => td.textContent),
    lis: find(box, "li").length,
    nested: find(box, "li").some(li => find(li, "ul").length > 0)
  };
}
process.stdout.write(JSON.stringify(res));
"""

CASES = {
    "script": "Hello <script>alert(1)</script> <img src=x onerror=alert(2)>",
    "jslink": "[click](javascript:alert(1)) and [local](raw/03-ads.json)",
    "weblink": "See [the page](https://example.org/x?a=1) and https://example.org/bare.",
    "heading": "# Title\n\n## Sub *it* **bold** `code`",
    "table": "| A | B |\n|---|---|\n| 1 | x \\| y |\n| <b>2</b> | [S3] |",
    "list": "- one\n  - nested\n- two\n\n1. first\n2. second",
    "code": "```\n<b>not bold</b>\n```",
    "quote": "> quoted **text**\n\n---\n\nAfter",
}


@unittest.skipUnless(NODE, "node not installed")
class MarkdownRenderer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        r = subprocess.run([NODE, "-e", NODE_HARNESS, os.path.join(PAGE, "markdown.js")],
                           input=json.dumps(CASES), capture_output=True, text=True)
        if r.returncode != 0:
            raise AssertionError(r.stderr)
        cls.res = json.loads(r.stdout)

    def test_html_stays_text(self):
        r = self.res["script"]
        self.assertIn("<script>alert(1)</script>", r["text"])
        self.assertNotIn("script", r["tags"])
        self.assertNotIn("img", r["tags"])

    def test_only_web_links_are_links(self):
        r = self.res["jslink"]
        self.assertEqual(r["links"], [])
        self.assertIn("javascript:alert(1)", r["text"])
        w = self.res["weblink"]
        self.assertEqual([l["href"] for l in w["links"]], ["https://example.org/x?a=1", "https://example.org/bare"])
        for l in w["links"]:
            self.assertEqual(l["rel"], "noopener noreferrer")
            self.assertEqual(l["target"], "_blank")

    def test_blocks(self):
        h = self.res["heading"]
        self.assertIn("h3", h["tags"])
        self.assertIn("h4", h["tags"])
        for t in ("em", "strong", "code"):
            self.assertIn(t, h["tags"])
        t = self.res["table"]
        self.assertEqual(t["cells"], ["1", "x | y", "<b>2</b>", "[S3]"])
        lst = self.res["list"]
        self.assertEqual(lst["lis"], 5)
        self.assertTrue(lst["nested"])
        self.assertIn("ol", lst["tags"])
        c = self.res["code"]
        self.assertIn("pre", c["tags"])
        self.assertNotIn("b", c["tags"])
        self.assertIn("<b>not bold</b>", c["text"])
        q = self.res["quote"]
        self.assertIn("blockquote", q["tags"])
        self.assertIn("hr", q["tags"])


if __name__ == "__main__":
    unittest.main()
