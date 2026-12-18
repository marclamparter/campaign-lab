#!/usr/bin/env python3
"""Text never overlaps (rules.md, fix L1): a generic collision check over every visible text box on the page.

For each run in preview.html, one headless Chrome load holds the page in a frame and, at every width from 360 to
1920 px in 40 px steps, measures the client boxes of every visible text node (clipped to any ancestor that hides
overflow, so a label cut with "…" counts only as far as it shows) and compares every pair. Layers are checked on
their own: the page, the console, and each pop-up while it is open (the preview, Architecture, an agent, a step,
the confirm dialog and every popover). Two boxes from different text nodes that overlap by more than 1.5 px both
ways are a failure. Plain code, standard library only; used by tests/test_text_collisions.py.
"""
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from overlap import CHROME, runs  # noqa: E402

WIDTHS = list(range(360, 1921, 40))
HEIGHT = 900
SLACK = 1.5  # px: sub-pixel touching is not an overlap

PROBE = r"""<!doctype html><html><body style="margin:0"><iframe id="f" src="%(src)s" style="border:0;width:%(w0)spx;height:%(h)spx"></iframe>
<script>
(async function () { try {
  var f = document.getElementById('f'), widths = %(widths)s, fails = [], seen = {}, counted = 0, per = {};
  var sleep = function (ms) { return new Promise(function (r) { setTimeout(r, ms); }); };
  var frame = async function () { await sleep(150); if (f.contentDocument) void f.contentDocument.body.offsetHeight; };  // timers, not frames: headless virtual time
  await new Promise(function (r) { if (f.contentDocument && f.contentDocument.readyState === 'complete') r(); else f.onload = r; });
  await sleep(2500);
  var doc = f.contentDocument, win = f.contentWindow;
  for (var wait = 0; wait < 40 && doc.querySelector('.cl-main.page-loading'); wait++) await sleep(250);  // the page shows once its fonts are in (up to 4 s)
  if (doc.querySelector('.cl-main.page-loading')) fails.push({ w: 0, layer: 'page', a: 'not drawn', b: 'the page never showed (page-loading)', px: [0, 0] });
  ['[data-draw="v3-timeline"] svg', '[data-draw="v3-options"] .cl-kv', '[data-draw="v3-sens"] .cl-kv', '.cl-step'].forEach(function (q) {
    if (!doc.querySelector(q)) fails.push({ w: 0, layer: 'page', a: 'not drawn', b: q, px: [0, 0] });  // a broken page must not pass
  });
  function shown(el) {
    for (var n = el; n && n.nodeType === 1; n = n.parentElement) {
      var cs = win.getComputedStyle(n);
      if (cs.display === 'none' || cs.visibility === 'hidden' || cs.visibility === 'collapse' || +cs.opacity === 0) return false;
      if (n.tagName === 'DIALOG' && !n.open) return false;
      if (n.hasAttribute('popover') && !n.matches(':popover-open')) return false;
      if (n.tagName === 'DETAILS' && !n.open && !(el.closest('summary') && el.closest('summary').parentElement === n)) return false;  // a closed fold shows only its summary
    }
    return true;
  }
  function clip(el) {  // the visible part: intersect with every ancestor that hides overflow
    var c = { l: -1e9, t: -1e9, r: 1e9, b: 1e9, dots: false };
    for (var n = el; n && n.nodeType === 1 && n !== doc.documentElement; n = n.parentElement) {
      var cs = win.getComputedStyle(n);
      if (cs.textOverflow === 'ellipsis' || (cs.webkitLineClamp && cs.webkitLineClamp !== 'none')) c.dots = true;
      if (/auto|scroll/.test(cs.overflowY) && n !== el && n.scrollHeight > n.clientHeight + 1) { var sb = n.getBoundingClientRect(); c.scrollT = Math.max(c.scrollT || -1e9, sb.top); c.scrollB = Math.min(c.scrollB || 1e9, sb.bottom); }
      if (cs.overflowX !== 'visible' || cs.overflowY !== 'visible' || cs.textOverflow === 'ellipsis') {
        var b = n.getBoundingClientRect();
        if (cs.overflowX !== 'visible') { c.l = Math.max(c.l, b.left); c.r = Math.min(c.r, b.right); }
        if (cs.overflowY !== 'visible') { c.t = Math.max(c.t, b.top); c.b = Math.min(c.b, b.bottom); }
      }
      if (n.tagName === 'DIALOG' || n.hasAttribute('popover')) break;
    }
    return c;
  }
  var cuts = [];
  function boxes(root, skip) {
    var out = [], tw = doc.createTreeWalker(root, NodeFilter.SHOW_TEXT), t, id = 0;
    while ((t = tw.nextNode())) {
      if (!t.nodeValue.trim()) continue;
      var el = t.parentElement;
      if (!el || /^(SCRIPT|STYLE|TITLE|OPTION|TEXTAREA|NOSCRIPT)$/.test(el.tagName)) continue;
      if (skip && el.closest(skip)) continue;
      if (!shown(el)) continue;
      var c = clip(el), rg = doc.createRange(); rg.selectNodeContents(t); id++;
      Array.prototype.forEach.call(rg.getClientRects(), function (r) {
        var b = { l: Math.max(r.left, c.l), t: Math.max(r.top, c.t), r: Math.min(r.right, c.r), b: Math.min(r.bottom, c.b) };
        if (b.r - b.l > 1 && b.b - b.t > 1) {
          out.push({ id: id, l: b.l, t: b.t, r: b.r, b: b.b, s: t.nodeValue.trim().slice(0, 40), svg: el.closest('svg') ? (el.closest('text') || el) : null });  // V52: the chart label (one SVG <text>, its tspans included)
          // V13: part of the text shows and part is cut off, with no "…": clipped (scrolled-away text is not)
          var cutX = Math.max(0, c.l - r.left) + Math.max(0, r.right - c.r), cutY = Math.max(0, c.t - r.top) + Math.max(0, r.bottom - c.b);
          var scrolled = c.scrollT != null && (r.top < c.scrollT || r.bottom > c.scrollB);
          if (!c.dots && !scrolled && (cutX > 1.5 || cutY > 1.5)) cuts.push(t.nodeValue.trim().slice(0, 40) + ' (cut ' + Math.round(cutX) + 'x' + Math.round(cutY) + 'px)');
        }
      });
    }
    root.querySelectorAll('input, select').forEach(function (el) {  // field values are no text nodes: the field's box
      var v = el.tagName === 'SELECT' ? (el.selectedOptions[0] || {}).text : el.value;
      if (!v || !v.trim() || el.type === 'hidden' || el.type === 'checkbox' || (skip && el.closest(skip)) || !shown(el)) return;
      var c = clip(el.parentElement || el), r = el.getBoundingClientRect(); id++;
      var fb = el.parentElement.getBoundingClientRect(), fs = win.getComputedStyle(el.parentElement);  // V51: a field (and a select's arrow) stays inside its box
      var out_ = Math.max(fb.left + parseFloat(fs.borderLeftWidth) - r.left, r.right - fb.right + parseFloat(fs.borderRightWidth));
      if (out_ > 0.5) cuts.push(v.trim().slice(0, 40) + ' (field ' + (el.name || el.id) + ' ' + Math.round(out_) + 'px outside its box)');
      var b = { l: Math.max(r.left, c.l), t: Math.max(r.top, c.t), r: Math.min(r.right, c.r), b: Math.min(r.bottom, c.b) };
      if (b.r - b.l > 1 && b.b - b.t > 1) out.push({ id: id, l: b.l, t: b.t, r: b.r, b: b.b, s: v.trim().slice(0, 40) });
    });
    return out;
  }
  function margins(w) {  // V11/V13: every section inside the page margin (16 px on a narrow screen, the main column's padding on a wide one)
    var main = doc.querySelector('.cl-main'), mb = main.getBoundingClientRect(), cs = win.getComputedStyle(main);
    var lo = w <= 960 ? 16 : mb.left + parseFloat(cs.paddingLeft), hi = w <= 960 ? w - 16 : mb.right - parseFloat(cs.paddingRight);
    ['.v4-h1', '.v4-buttons', '.v7-label', '.v4-inputs', '.v4-assume', '.v7-h', '#kpis', '#timeline', '#verdict', '#faq', '#co'].forEach(function (q) {
      var e = doc.querySelector(q); if (!e || !shown(e)) return;
      var b = e.getBoundingClientRect(); if (b.width < 1) return;
      e.querySelectorAll('*').forEach(function (k) {  // V11: nothing spills out of its section (e.g. the chart's notes)
        var kb = k.getBoundingClientRect(), cs2 = win.getComputedStyle(k);
        if (kb.height > 0 && cs2.position !== 'absolute' && cs2.position !== 'fixed' && kb.bottom > b.bottom + 1.5 && shown(k) && !seen['s|' + q]) {
          seen['s|' + q] = 1; fails.push({ w: w, layer: 'page', a: 'outside the margin', b: q + ': ' + (k.className || k.tagName) + ' spills ' + Math.round(kb.bottom - b.bottom) + 'px below its section', px: [0, 0] });
        }
      });
      if ((b.left < lo - 1.5 || b.right > hi + 1.5) && !seen['m|' + q]) { seen['m|' + q] = 1; fails.push({ w: w, layer: 'page', a: 'outside the margin', b: q + ' ' + Math.round(b.left) + '-' + Math.round(b.right) + 'px, margin ' + Math.round(lo) + '-' + Math.round(hi), px: [0, 0] }); }
    });
  }
  function template(layer, root, w) {  // V15: every pop-up: a serif title and green section labels
    if (layer === 'architecture') return;  // its title is part of the picture
    var t = root.querySelector('.cl-pop-t, .d-title, .th, h2');
    if (!t || !shown(t)) { if (!seen['tt|' + layer]) { seen['tt|' + layer] = 1; fails.push({ w: w, layer: layer, a: 'pop-up template', b: 'no title', px: [0, 0] }); } return; }
    var cs = win.getComputedStyle(t);
    var f0 = cs.fontFamily.split(',')[0].replace(/["']/g, '').trim();  // the font actually asked for first
    if (!/^(Newsreader|Georgia|serif)$|Serif$/i.test(f0) || parseFloat(cs.fontSize) < 20) {
      if (!seen['ts|' + layer]) { seen['ts|' + layer] = 1; fails.push({ w: w, layer: layer, a: 'pop-up template', b: 'title is ' + cs.fontSize + ' ' + cs.fontFamily.split(',')[0], px: [0, 0] }); }
    }
    root.querySelectorAll('.cl-pop-h, .d-label, .v7-cp h3, .v7-agent dt').forEach(function (h) {
      if (!shown(h)) return; var c = win.getComputedStyle(h);
      if ((c.color !== 'rgb(46, 107, 87)' || c.textTransform !== 'uppercase') && !seen['th|' + layer]) {
        seen['th|' + layer] = 1; fails.push({ w: w, layer: layer, a: 'pop-up template', b: 'section label "' + h.textContent.trim().slice(0, 20) + '" is ' + c.color, px: [0, 0] });
      }
    });
  }
  function words(layer, root, w) {  // W2: never MISSING, unread or not measured in what the page shows
    // V65: an agent's or skill's file is previewed exactly as written; the forbidden words are the page's own text
    var t = (root.innerText || ''); root.querySelectorAll('.v7-fm, .v7-f-body').forEach(function (f) { t = t.split(f.innerText).join(' '); });
    var m = t.match(/.{0,30}(\bMISSING\b|\bunread\b|\bnot measured\b).{0,30}/i);
    if (m && !seen['w|' + layer + m[0]]) { seen['w|' + layer + m[0]] = 1; fails.push({ w: w, layer: layer, a: 'forbidden word', b: m[0].trim(), px: [0, 0] }); }
  }
  function cards(root) {  // V55: SVG text stays inside the card (the smallest drawn rect) its start sits on
    root.querySelectorAll('svg text').forEach(function (t) {
      if (!t.textContent.trim() || !shown(t)) return;
      var tb = t.getBoundingClientRect(); if (tb.width < 1) return;
      var px = tb.left + 1, py = tb.top + tb.height / 2, best = null, area = 1e12;
      t.ownerSVGElement.querySelectorAll('rect').forEach(function (r) {
        if (r.getAttribute('fill') === 'transparent' || r.getAttribute('fill') === 'none' && !r.getAttribute('stroke')) return;
        var rb = r.getBoundingClientRect();
        if (rb.width < 20 || rb.height < 10 || px < rb.left || px > rb.right || py < rb.top || py > rb.bottom) return;
        if (rb.width * rb.height < area) { area = rb.width * rb.height; best = rb; }
      });
      if (best && tb.right > best.right + 1) cuts.push(t.textContent.trim().slice(0, 40) + ' (runs ' + Math.round(tb.right - best.right) + 'px out of its card)');
    });
  }
  function check(layer, root, skip, w) {
    cuts = [];
    var bx = boxes(root, skip);
    if (layer === 'architecture' || layer === 'agent' || layer === 'skill') cards(root);
    cuts.forEach(function (c) { var k = 'cut|' + layer + c.replace(/ \(cut.*/, ''); if (!seen[k]) { seen[k] = 1; fails.push({ w: w, layer: layer, a: 'clipped text', b: c, px: [0, 0] }); } });
    if (layer !== 'page' && layer !== 'console' && root.scrollWidth > root.clientWidth + 1 && !seen['sx|' + layer]) {  // V13: no sideways scroll in a pop-up
      seen['sx|' + layer] = 1; fails.push({ w: w, layer: layer, a: 'sideways scroll', b: root.scrollWidth + 'px in ' + root.clientWidth + 'px', px: [0, 0] });
    }
    if (layer !== 'page' && layer !== 'console') root.querySelectorAll('*').forEach(function (n) {
      var cs = win.getComputedStyle(n);
      if (/auto|scroll/.test(cs.overflowX) && n.scrollWidth > n.clientWidth + 1 && n.clientWidth > 0 && !seen['sx|' + layer + n.className]) {
        seen['sx|' + layer + n.className] = 1; fails.push({ w: w, layer: layer, a: 'sideways scroll', b: (n.className || n.tagName) + ' ' + n.scrollWidth + 'px in ' + n.clientWidth + 'px', px: [0, 0] });
      }
    });
    bx = bx.sort(function (a, b) { return a.t - b.t; }); counted += bx.length; per[layer] = (per[layer] || 0) + bx.length;
    for (var i = 0; i < bx.length; i++) {
      for (var j = i + 1; j < bx.length && bx[j].t < bx[i].b - %(slack)s; j++) {
        var a = bx[i], b = bx[j];
        if (a.id === b.id) continue;
        var ox = Math.min(a.r, b.r) - Math.max(a.l, b.l), oy = Math.min(a.b, b.b) - Math.max(a.t, b.t);
        // V52: chart labels (SVG text) on one line must not touch either: less than 2 px apart counts ("22 Mar28 Mar")
        if ((ox > %(slack)s || (a.svg && b.svg && a.svg !== b.svg && ox > -2)) && oy > %(slack)s) {
          var k = layer + '|' + a.s + '|' + b.s;
          if (!seen[k]) { seen[k] = 1; fails.push({ w: w, layer: layer, a: a.s, b: b.s, px: [Math.round(ox), Math.round(oy)] }); }
        }
      }
    }
  }
  var redraw = function () {  // the charts the page redraws on resize (v4.js redrawNames)
    void doc.body.offsetHeight;
    if (win.dash) ['v3-timeline', 'v3-options', 'v3-sens', 'rb-mql', 'rb-cpm'].forEach(function (n) { try { win.dash.draw(n); } catch (e) {} });
    void doc.body.offsetHeight;
  };
  var closeAll = function () {
    doc.querySelectorAll('dialog[open]').forEach(function (d) { d.close(); });
    doc.querySelectorAll('[popover]').forEach(function (p) { try { p.hidePopover(); } catch (e) {} });
    doc.querySelectorAll('.v11-pw.open').forEach(function (p) { p.classList.remove('open', 'up'); });
    var co = doc.getElementById('co'); if (co) co.classList.remove('open', 'min');
  };
  var click = function (sel) { var e = doc.querySelector(sel); if (e) e.dispatchEvent(new win.MouseEvent('click', { bubbles: true })); return !!e; };
  var states = [
    ['page', null],
    ['preview', function () { return click('#co-start') || click('#co-send'); }],
    ['install', function () { return click('#co-install'); }],
    ['architecture', function () { return click('#open-arch'); }],
    ['agent', function () { click('#open-arch'); return click('[data-agent]'); }],
    ['step', function () { return click('.cl-step'); }],
    ['offer', function () { return click('.v7-more[data-card="Offer"]'); }],
    ['channel mix', function () { return click('.v7-more[data-card="Channel"]'); }],
    ['checkpoint', function () { return click('.cl-cp-row[data-cp="1"]'); }],
    ['setup', function () { return click('.cl-cp-row[data-cp="0"]'); }],
    ['skill', function () { click('#open-arch'); return click('[data-skill]'); }]
  ];
  doc.querySelectorAll('.v11-pw > .v6-pill').forEach(function (b) {  // V196: the small boxes under the Recommendation
    states.push(['box ' + b.textContent.trim(), function () { if (b.closest('[hidden]')) return false; b.dispatchEvent(new win.MouseEvent('click', { bubbles: true })); return true; }]);
  });
  doc.querySelectorAll('[popover][id]').forEach(function (p) {
    states.push(['popover ' + p.id, function () { if (!p.textContent.trim()) return false; try { p.showPopover(); return true; } catch (e) { return false; } }]);  // an empty pop-up (e.g. no offer) never opens
  });
  for (var wi = 0; wi < widths.length; wi++) {
    var w = widths[wi];
    f.style.width = w + 'px';
    await frame(); await sleep(250);
    // the page redraws its charts after a resize through timers and a ResizeObserver, which needs a rendered frame;
    // on a busy machine that frame comes late, so run the same redraws now (twice: the first can resize a box)
    closeAll();  // the page closes an open box on resize (tests/test_front_bar.py); that event can come late too
    for (var pass = 0; pass < 2; pass++) { redraw(); await frame(); }
    var sw = doc.documentElement.scrollWidth;  // no sideways scroll either
    if (sw > w + 1 && !seen['scroll' + w]) { seen['scroll' + w] = 1; fails.push({ w: w, layer: 'page', a: 'page width ' + sw + 'px', b: 'window ' + w + 'px', px: [sw - w, 0] }); }
    for (var si = 0; si < states.length; si++) {
      closeAll(); await frame();
      var name = states[si][0], open = states[si][1];
      if (open && !open()) continue;
      await frame();
      if (name === 'page') { check('page', doc.body, 'dialog, [popover], .co', w); check('console', doc.getElementById('co') || doc.body, null, w); words('page', doc.body, w); margins(w); }
      else if (name === 'preview') { check('preview', doc.getElementById('co'), null, w); words('preview', doc.getElementById('co'), w); }
      else {
        var top = doc.querySelectorAll('dialog[open]'), pop = doc.querySelector('[popover]:popover-open') || doc.querySelector('.v11-pw.open > .v11-box');
        var layer = pop || top[top.length - 1];
        if (layer) { check(name, layer, null, w); words(name, layer, w); if (!layer.classList.contains('v11-box')) template(name, layer, w); }  // V196: a small box has no title
      }
    }
  }
  closeAll();
  var p = document.createElement('pre'); p.id = 'cl-collide'; p.textContent = JSON.stringify({ widths: widths.length, states: states.length, boxes: counted, per: per, fails: fails });
  document.body.appendChild(p);
  } catch (e) { var q = document.createElement('pre'); q.id = 'cl-collide-err'; q.textContent = String(e && e.stack || e); document.body.appendChild(q); }
})();
</script></body></html>"""


def check(preview, run, widths=WIDTHS, timeout=600):
    """Failure messages for one run (empty = no text overlaps anywhere)."""
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "collide-%s.html" % run)
        with open(path, "w", encoding="utf-8") as f:
            f.write(PROBE % {"src": "file://%s?run=%s" % (os.path.abspath(preview), run), "w0": widths[0], "h": HEIGHT,
                             "widths": json.dumps(widths), "slack": SLACK})
        import overlap
        out = overlap.chrome([CHROME, "--headless=new", "--disable-gpu", "--allow-file-access-from-files",
                              "--window-size=1960,%d" % HEIGHT, "--virtual-time-budget=%d" % (len(widths) * 20000),
                              "--dump-dom", "file://" + path], timeout=180) or ""  # a hung browser is retried once
    m = re.search(r'<pre id="cl-collide">(.*?)</pre>', out, re.S)
    if not m:
        e = re.search(r'<pre id="cl-collide-err">(.*?)</pre>', out, re.S)
        return ["run %s: the collision probe did not finish%s" % (run, ": " + e.group(1)[:300] if e else "")]
    d = json.loads(m.group(1).replace("&quot;", '"').replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">"))
    if not d.get("boxes"):
        return ["run %s: the probe measured no text (page not loaded?)" % run]
    return [("run %s at %dpx, %s: %s %r" % (run, x["w"], x["layer"], x["a"], x["b"])) if x["a"] in ("forbidden word", "clipped text", "sideways scroll", "outside the margin", "not drawn", "pop-up template") else
            "run %s at %dpx, %s: %r overlaps %r by %dx%dpx" % (run, x["w"], x["layer"], x["a"], x["b"], x["px"][0], x["px"][1])
            for x in d["fails"]]


def check_all(preview, run_list, widths=WIDTHS):
    """check() for several runs side by side (each in its own window of the shared Chrome); messages in run order."""
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=len(run_list) or 1) as pool:
        return [m for ms in pool.map(lambda r: check(preview, r, widths), run_list) for m in ms]


if __name__ == "__main__":  # python3 collide.py <preview.html>
    page = sys.argv[1]
    fails = check_all(page, runs(open(page, encoding="utf-8").read()))
    print("\n".join(fails) or "no text overlaps")
    sys.exit(1 if fails else 0)
