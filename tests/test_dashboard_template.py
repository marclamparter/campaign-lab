"""Tests for the dashboard page template (dashboard/template/).

- Static checks against the Claude Dashboards page rules (dashboard-plan.md, section 0, limit 5):
  no innerHTML-style sinks, no on...= attributes, no type="module", no outside scripts.
- The safe markdown renderer (markdown.js), run in Node with a tiny stand-in document.
  Skipped if Node is not installed.
Run: python3 -m unittest discover -s tests
"""
import json
import os
import re
import shutil
import subprocess
import unittest

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "plugins", "campaign-lab")
TEMPLATE = os.path.join(ROOT, "dashboard", "template")
NODE = shutil.which("node")


def read(name):
    with open(os.path.join(TEMPLATE, name), encoding="utf-8") as f:
        return f.read()


class StaticRules(unittest.TestCase):
    def test_files_present(self):
        for n in ("index.html", "app.js", "markdown.js"):
            self.assertTrue(os.path.exists(os.path.join(TEMPLATE, n)), n)

    def test_no_html_sinks(self):
        sinks = re.compile(r"\.innerHTML|\.outerHTML|insertAdjacentHTML|document\.write|\.html\(|eval\(|new Function")
        for n in ("app.js", "markdown.js"):
            code = re.sub(r"/\*.*?\*/", "", read(n), flags=re.S)  # comments may name the sinks
            self.assertIsNone(sinks.search(code), "%s uses %s" % (n, (sinks.search(code) or [""])[0]))

    def test_page_rules(self):
        page = re.sub(r"<!--.*?-->", "", read("index.html"), flags=re.S)  # the header comment names the rules
        self.assertIsNone(re.search(r"\son[a-z]+\s*=", page), "event attribute in index.html")
        self.assertNotIn('type="module"', page)
        self.assertNotIn("innerHTML", page)
        srcs = re.findall(r'<script[^>]*\ssrc="([^"]+)"', page)
        self.assertEqual(srcs, ["markdown.js", "app.js"])
        self.assertNotIn("<iframe", page)
        self.assertNotRegex(page, r"(?m)^\s*(body|html)\s*[{,]")
        self.assertLess(len(page.encode()), 256 * 1024)
        for n in ("app.js", "markdown.js"):
            self.assertLess(len(read(n).encode()), 256 * 1024)

    def test_one_writer_form(self):
        """Data type one-writer.md: the meta line first; every drawing in the page is registered,
        stored empty or with a dash; views are sections switched with hidden."""
        page = read("index.html")
        self.assertTrue(page.startswith('<meta name="dash-one-writer">'))
        code = read("app.js")
        names = re.findall(r'data-draw="([a-z0-9-]+)"', page)
        self.assertGreater(len(set(names)), 10)
        # Only these drawings repeat: one function fills many marked values by their data-field.
        repeated = {n for n in names if names.count(n) > 1}
        self.assertLessEqual(repeated, {"fv", "rail-found", "rail-suggest", "rail-decided", "d-product"})
        for n in set(names):
            self.assertRegex(code, r'(drawing|dash\.draw)\("%s"' % re.escape(n), n)
        for m in re.finditer(r'<(\w+)[^>]*data-draw="[^"]+"[^>]*>(.*?)</\1>', page, flags=re.S):
            self.assertIn(m.group(2).strip(), ("", "—"), m.group(0)[:80])
        sections = re.findall(r'<section id="([a-z]+)" class="cl-view"( hidden)?>', page)
        self.assertEqual([s[0] for s in sections], ["story", "overview", "steps", "evidence", "checkpoints",
                                                    "competitors", "build", "simulation"])
        # The briefing is the front page; the lab (every view above) is hidden behind it at start.
        self.assertEqual([bool(s[1]) for s in sections], [True] * 8)
        self.assertIn('<div class="cl-front" id="front">', page)
        self.assertIn('<div class="cl-lab" id="lab" hidden>', page)
        self.assertIn("dash.setLink", code)
        self.assertIn('"data-row-key"', code)

    def test_front_page_is_the_briefing(self):
        """c-briefing-v2: header, KPI band with range bars and the floor note, the step rail, both
        charts, confirm list, final recommendation, centred pop-ups and the lab one click behind."""
        page = read("index.html")
        front = page[page.index('<div class="cl-front" id="front">'):page.index('<div class="cl-lab" id="lab"')]
        for part in ('id="rail"', 'id="front-head"', 'id="kpis"', 'id="chart-range"', 'id="chart-sens"',
                     'id="confirm"', 'id="verdict"', '<dialog class="cl-dlg" id="step-dialog"',
                     'data-draw="rb-mql"', 'data-draw="rb-cpm"', 'data-draw="d-lang"', 'data-draw="d-ads"',
                     "-MQL floor", "Open the lab", "Open in the lab", "Break-even"):
            self.assertIn(part, front, part)
        steps = re.findall(r'<button type="button" class="cl-step" id="rail-([a-z]+)" data-step="\1">', front)
        self.assertEqual(steps, ["competitors", "market", "brand", "messaging", "copy", "channel", "budget", "final"])
        for kind in ("competitors", "market", "options", "floor", "sweep", "product", "copy"):
            self.assertIn('data-chart="%s"' % kind, front)
        self.assertIn("Back to overview", page[page.index('<div class="cl-lab" id="lab"'):])
        # Front values are marked on the front dataset, one row.
        for m in re.finditer(r'data-draw="fv"([^>]*)>', page):
            self.assertIn('data-source="front" data-row="0" data-field="', m.group(1))
        code = read("app.js")
        self.assertIn('text: "none"', code)          # absent features show "none", not MISSING
        self.assertIn('text: "MISSING"', code)
        self.assertIn("ui.showDerived &&", code)     # derived notes only behind the toggle in the lab
        self.assertIn("showModal", code)
        # Tokens: colours and fonts come from the type's tokens, the v2 look only as their fallback.
        for token in ("--color-fg", "--color-fg-muted", "--color-bg", "--color-panel", "--color-border-line",
                      "--font-anthropic-serif", "--font-anthropic-sans"):
            self.assertIn("var(%s" % token, page)
        css = page[page.index("<style>"):page.index("</style>")]
        self.assertNotRegex(css, r"(?m)^\s*(body|html|dialog|h1|h2|button)\s*[{,]")

    def test_faq_box_is_collapsed_under_the_verdict(self):
        page = read("index.html")
        front = page[page.index('<div class="cl-front" id="front">'):page.index('<div class="cl-lab" id="lab"')]
        self.assertIn('<details class="cl-faq" id="faq">', front)          # no `open`: collapsed by default
        self.assertLess(front.index('id="verdict"'), front.index('id="faq"'))
        self.assertLess(front.index('id="faq"'), front.index('class="cl-feet"'))
        self.assertIn('data-draw="faq-list" data-source="faq"', front)
        code = read("app.js")
        self.assertIn('"data-source": "faq", "data-field": "text"', code)   # each line marked on its row
        self.assertIn('gap(r, "text")', code)                              # MISSING lines with their reason

    def test_lab_has_the_front_page_look(self):
        """The lab uses the same --cl-* tokens as the front page (Dashboards tokens, v2 look as the
        local fallback); no lab rule falls back to browser defaults or system fonts alone."""
        page = read("index.html")
        css = page[page.index("<style>"):page.index("</style>")]
        lab = css[css.index("/* ---------------------------------------------------------------- the lab"):
                  css.index("/* ---------------------------------------------------------------- front page")]
        for rule in (".cl-lab {", ".cl-lab h1", ".cl-lab h2", ".cl-btn {", ".cl-card, .cl-story-card", ".cl-lab table",
                     ".cl-lab th", ".cl-stamp", ".cl-md {", ".cl-figure strong"):
            self.assertIn(rule, lab, rule)
        for token in ("var(--cl-sans)", "var(--cl-serif)", "var(--cl-bg)", "var(--cl-panel)", "var(--cl-line)",
                      "var(--cl-accent)", "var(--cl-muted)"):
            self.assertIn(token, lab, token)
        self.assertNotIn("system-ui", lab)            # fonts come only through --cl-sans / --cl-serif
        self.assertNotIn("inherit)", lab)             # no token without a v2 fallback
        self.assertRegex(css, r"--cl-sans: var\(--font-anthropic-sans, \"Instrument Sans\"")
        self.assertRegex(css, r"--cl-bg: var\(--color-bg, #FAFBF9\)")

    def test_lab_copy_uses_the_language_switch(self):
        code = read("app.js")
        self.assertNotIn("English market version", code)        # no side-by-side versions
        self.assertNotIn("cl-ad-en", code)
        copy = code[code.index("    copy: function (r, D) {"):code.index("    channel: function (r)")]
        self.assertIn("langSwitch(langs, LANG_DRAWS)", copy)
        self.assertIn("adCard(", copy)
        self.assertIn('var LANG_DRAWS = ["d-lang", "d-ads", "story-cards"];', code)   # one switch state for pop-up and lab
        self.assertIn('drawing("story-cards", ["story", "rail"]', code)

    def test_app_sets_no_event_attributes(self):
        code = read("app.js")
        self.assertIn("if (/^on/i.test(k)) return;", code)
        self.assertNotRegex(code, r"setAttribute\(\s*[\"']on")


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
        r = subprocess.run([NODE, "-e", NODE_HARNESS, os.path.join(TEMPLATE, "markdown.js")],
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
