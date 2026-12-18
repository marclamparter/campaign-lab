"""Fixes C1-C3 and C5: the copywriter drafts the content offer, the verifier checks its claims, the dashboard
shows it, and the shipped examples (made before 1.1, without an offer) still build and pass unchanged.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'plugins', 'campaign-lab', 'dashboard', 'v7-publish'))
import overlap  # noqa: E402  (its chrome() retries a hung browser once)

from _lab import PLUGIN  # noqa: E402
import check_step  # noqa: E402

sys.path.insert(0, os.path.join(PLUGIN, "dashboard", "v7-publish"))
import collide  # noqa: E402

KUKA = os.path.join(PLUGIN, "example", "runs", "example-kuka-linear-units")
OFFER = {"title": "Linear unit selection checklist", "format": "checklist",
         "outline": ["Payload and reach", "Which robots share the axis", "Floor or ceiling mount"],
         "gated": True, "gated_why": "the lead is the point and the checklist saves an engineer a day",
         "form_fields": ["Work email", "Company"], "lives_at": "new landing page /linear-units-checklist",
         "status": "to create"}


def run_copy(tmp, offer=OFFER, version="1.1.0", claims=None, verify=None):
    """A copy of the KUKA run with plugin_version set and an offer in 07-copy.json."""
    run = os.path.join(tmp, "runs", "r")
    shutil.copytree(KUKA, run)
    st = json.load(open(os.path.join(run, "state.json"), encoding="utf-8"))
    if version:
        st["plugin_version"] = version
    json.dump(st, open(os.path.join(run, "state.json"), "w", encoding="utf-8"))
    doc = json.load(open(os.path.join(run, "07-copy.json"), encoding="utf-8"))
    if offer is not None:
        doc["data"]["offer"] = offer
    doc["data"]["claims"] = (doc["data"].get("claims") or []) + (claims or [])
    json.dump(doc, open(os.path.join(run, "07-copy.json"), "w", encoding="utf-8"))
    if verify is not None:
        v = json.load(open(os.path.join(run, "07-verify.json"), encoding="utf-8"))
        v["data"]["claims"] = (v["data"].get("claims") or []) + verify
        json.dump(v, open(os.path.join(run, "07-verify.json"), "w", encoding="utf-8"))
    return run


class ContentOffer(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def offer_fixes(self, run):
        return [p for p in check_step.check(run, "07-copy")[0] if "offer" in p]

    def test_C1_copywriter_drafts_the_offer(self):
        self.assertEqual(self.offer_fixes(run_copy(self.tmp)), [])
        for broken, word in ((dict(OFFER, format="ebook"), "format"), (dict(OFFER, outline=[]), "outline"),
                             (dict(OFFER, form_fields=[]), "form_fields"), (dict(OFFER, status="planned"), "status"),
                             ({k: v for k, v in OFFER.items() if k != "gated_why"}, "gated_why")):
            shutil.rmtree(self.tmp); os.makedirs(self.tmp)
            fixes = self.offer_fixes(run_copy(self.tmp, offer=broken))
            self.assertTrue(any(word in f for f in fixes), (word, fixes))
        shutil.rmtree(self.tmp); os.makedirs(self.tmp)
        self.assertTrue(any("is missing" in f for f in self.offer_fixes(run_copy(self.tmp, offer=None))))
        cw = open(os.path.join(PLUGIN, "agents", "copywriter.md"), encoding="utf-8").read()
        for word in ("guide", "checklist", "webinar", "tool", "template", "gated_why", "form_fields", "lives_at", "to create"):
            self.assertIn(word, cw)

    def test_C5_runs_before_1_1_need_no_offer(self):
        for run in (KUKA, os.path.join(PLUGIN, "example", "runs", "example-claude-design")):
            self.assertNotIn("plugin_version", json.load(open(os.path.join(run, "state.json"), encoding="utf-8")))
            self.assertEqual([p for p in check_step.check(run, "07-copy")[0] if "offer" in p], [])
        self.assertEqual(self.offer_fixes(run_copy(self.tmp, offer=None, version=None)), [])

    def test_C2_verifier_traces_the_offer_claims(self):
        claim = {"text": "One linear unit serves up to four robots", "where": "offer.outline[1]", "source": "P5"}
        run = run_copy(self.tmp, claims=[claim])
        fixes = check_step.check(run, "07-verify")[0]
        self.assertTrue(any("offer claim" in f and claim["text"] in f for f in fixes), fixes)
        shutil.rmtree(self.tmp); os.makedirs(self.tmp)
        run = run_copy(self.tmp, claims=[claim], verify=[dict(claim, result="pass", reason="P5 says so")])
        self.assertEqual([f for f in check_step.check(run, "07-verify")[0] if "offer claim" in f], [])
        self.assertIn("offer", open(os.path.join(PLUGIN, "agents", "verifier.md"), encoding="utf-8").read())

    @unittest.skipUnless(os.path.exists(collide.CHROME), "needs Chrome")
    def test_C3_dashboard_shows_the_offer(self):
        proj = os.path.join(self.tmp, "proj")
        sys.path.insert(0, os.path.join(PLUGIN, "scripts"))
        import setup_project
        env = dict(os.environ, CLAUDE_PROJECT_DIR=proj)
        os.makedirs(proj)
        subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, %r); import setup_project; setup_project.setup(%r)"
                        % (os.path.join(PLUGIN, "scripts"), proj)], env=env, check=True, capture_output=True)
        copy = os.path.join(proj, "runs", "example-kuka-linear-units", "07-copy.json")
        doc = json.load(open(copy, encoding="utf-8"))
        doc["data"]["offer"] = OFFER
        json.dump(doc, open(copy, "w", encoding="utf-8"))
        # light build: this test accepts a layout-check failure anyway, and checks the page itself below
        r = subprocess.run([sys.executable, os.path.join(PLUGIN, "dashboard", "v7-publish", "make.py")], cwd=proj,
                           env=dict(env, CL_SKIP_LAYOUT_CHECKS="1"), capture_output=True, text=True)
        self.assertTrue(r.returncode == 0 or "Overlap test" in r.stdout + r.stderr, r.stdout + r.stderr)
        front = json.load(open(os.path.join(proj, "dashboard", "data", "front.json"), encoding="utf-8"))
        kuka = [f for f in front if f["cl_run"] == "example-2"][0]
        self.assertEqual(kuka["offer_detail"]["title"], OFFER["title"])
        self.assertIsNone([f for f in front if f["cl_run"] == "example"][0]["offer_detail"])  # C5: no offer, as before
        page = open(os.path.join(proj, "dashboard", "preview.html"), encoding="utf-8").read()
        probe = """<script>setTimeout(function(){
          var more = document.querySelector('.v7-more[data-card="Offer"]'); if (more) more.click();  // V196: the big card
          var pop = document.getElementById('dlg-more'), out = {more: !!more, pop: pop.innerText, open: pop.open,
            items: pop.querySelectorAll('ol li').length}; pop.close();
          document.querySelector('.cl-step:nth-of-type(1)');
          var steps = [].slice.call(document.querySelectorAll('.cl-step')), cw = steps.filter(function(s){ return /Copywriter/.test(s.textContent); })[0];
          if (cw) cw.click();
          setTimeout(function(){ var d = document.querySelector('#step-dialog .d-offer'); out.dialog = d ? d.innerText : '';
            var p = document.createElement('pre'); p.id = 'probe'; p.textContent = JSON.stringify(out); document.body.appendChild(p); }, 400);
        }, 3500)</script></body>"""
        path = os.path.join(self.tmp, "p.html")
        open(path, "w", encoding="utf-8").write(page.replace("</body>", probe, 1))
        out = (overlap.chrome([collide.CHROME, "--headless=new", "--disable-gpu", "--window-size=1440,900", "--virtual-time-budget=8000",
                              "--dump-dom", "file://%s?run=example-2" % path]) or '')
        m = re.search(r'<pre id="probe">(.*?)</pre>', out, re.S)
        self.assertTrue(m, "probe did not run")
        d = json.loads(m.group(1).replace("&quot;", '"').replace("&amp;", "&"))
        self.assertTrue(d["more"], d)
        self.assertTrue(d["open"], d)
        self.assertRegex(d["pop"], r"Content offer\s+Linear unit selection checklist")
        self.assertIn("To create", d["pop"])
        self.assertEqual(d["items"], 3, d)
        self.assertIn("Content offer: Linear unit selection checklist", d["dialog"])
        fails = collide.check(os.path.join(proj, "dashboard", "preview.html"), "example-2", widths=[400, 1000, 1440])
        self.assertEqual(fails, [], "\n".join(fails))


if __name__ == "__main__":
    unittest.main()
