/* Campaign Lab front page v7 (from dashboard/mockups/app-v7.html, the v4 publish's run filter kept):
   timeline, compact charts, header inputs and pop-ups. Loaded after app.js; v7.js after this. */
/* Mockup v3: drawings for the new right-hand section. The rail, pop-ups and lab stay the template's
   (app.js above). Same pattern as app.js: dash.draw per data-draw name, data from dash.data. */
/* The runs share each dataset; a "cl_run" column says whose row it is and the run filter picks one
   (default: the first run in the lab map's runs). */
function firstRun() {
  var d = dash.data("lab"), r = d.status === "ok" && Array.isArray(d.data) ? d.data[0] || {} : {}, runs = r.runs;
  if (typeof runs === "string") { try { runs = JSON.parse(runs); } catch (e) { runs = []; } }
  return String(r.default_run || ((runs || [])[0] || {}).n || "");  // the newest run (scripts/lab_map.py), set by the build
}
function curRun() {  // V178: the asked-for run, never another run's data in its place; no run asked: the default
  var p = (dash.params && dash.params()) || {};
  return String(p.run || firstRun());
}
function runData(id) {
  var d = dash.data(id);
  if (d.status !== "ok" || !Array.isArray(d.data)) return d;
  var r = curRun(), o = {};
  Object.keys(d).forEach(function (k) { o[k] = d[k]; });
  o.data = d.data.filter(function (x) { return String(x.cl_run == null ? firstRun() : x.cl_run) === r; });
  o.data.columns = d.data.columns;
  if (id === "run") o.data = o.data[0] || {};  // the run record is one object
  return o;
}
window.runData = runData;  // v7.js reads the picked run too (each script has its own scope in the dashboard)

(function () {
  var NS = "http://www.w3.org/2000/svg";
  var C = { ink: "var(--cl-ink)", muted: "var(--cl-muted)", grid: "var(--cl-grid)", bar: "var(--cl-bar)",
            acc: "var(--cl-accent)", soft: "var(--cl-soft)", band: "var(--cl-band)", panel: "var(--cl-panel)", line: "var(--cl-line)" };
  var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

  function unnest(v) {
    if (typeof v === "string" && /^[\[{]/.test(v)) { try { return JSON.parse(v); } catch (e) { return v; } }
    return v;
  }
  function rows(id) {
    var d = runData(id);
    if (d.status !== "ok") return [];
    var list = Array.isArray(d.data) ? d.data : [d.data];
    return list.map(function (r) { var o = {}; Object.keys(r).forEach(function (k) { o[k] = unnest(r[k]); }); return o; });
  }
  function front() { return rows("front")[0] || {}; }
  function money(v) { return window.clMoney(v, front().currency); }  // V159
  function kmoney(v) { return window.clMoney(v, front().currency, true); }
  function h(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }
  /* L1: every label + value row is one .cl-kv row (index.html): the value never shrinks, the label wraps
     (or, with one: true, ends with "…" and shows the full text on hover). Text never overlaps. */
  function kv(label, value, one, cls) {
    var r = h("div", "cl-kv" + (one ? " one" : "") + (cls ? " " + cls : "")), l = h("span", "cl-kv-l", label);
    if (one) l.title = label;
    r.appendChild(l); r.appendChild(h("span", "cl-kv-v", value)); return r;
  }
  function strip(w, hgt, label) {  // a bar under a .cl-kv row
    var s = document.createElementNS(NS, "svg");
    s.setAttribute("width", w); s.setAttribute("height", hgt); s.setAttribute("viewBox", "0 0 " + w + " " + hgt);
    s.setAttribute("role", "img"); s.setAttribute("aria-label", label); s.setAttribute("class", "cl-strip"); return s;
  }
  function svgIn(host, w, hgt, label) {
    var s = document.createElementNS(NS, "svg");
    s.setAttribute("width", w); s.setAttribute("height", hgt); s.setAttribute("viewBox", "0 0 " + w + " " + hgt);
    s.setAttribute("role", "img"); s.setAttribute("aria-label", label);
    host.replaceChildren(s); return s;
  }
  function add(s, tag, a, text) {
    var e = document.createElementNS(NS, tag);
    Object.keys(a).forEach(function (k) { e.setAttribute(k, a[k]); });
    if (text != null) e.textContent = text; s.appendChild(e); return e;
  }
  function tipBox(host) { var t = host.querySelector(".cl-tip"); if (!t) { t = h("div", "cl-tip"); t.hidden = true; host.appendChild(t); } return t; }
  function placeTip(host, t, x, y) {
    var w = host.clientWidth, tw = t.offsetWidth;
    t.style.left = Math.max(0, Math.min(w - tw, x - tw / 2)) + "px"; t.style.top = Math.max(0, y) + "px";
  }
  function hoverTip(host, mark, text) {
    mark.style.cursor = "default";
    mark.addEventListener("mouseenter", function () {
      var t = tipBox(host); t.textContent = text; t.hidden = false;
      var r = mark.getBoundingClientRect(), hr = host.getBoundingClientRect();
      placeTip(host, t, r.left - hr.left + r.width / 2, r.top - hr.top - 30);
    });
    mark.addEventListener("mouseleave", function () { tipBox(host).hidden = true; });
  }
  function date(d) { return d.getUTCDate() + " " + MONTHS[d.getUTCMonth()]; }
  function utc(s) { var p = s.split("-"); return new Date(Date.UTC(+p[0], +p[1] - 1, +p[2])); }

  /* ------------------------------------------------ campaign timeline (09-monitor, cumulative) */
  dash.draw("v3-timeline", function (host) {
    var days = rows("v3_daily"), cal = rows("v3_calendar")[0], f = front();
    if (!days.length || !cal) { host.textContent = "Not in this run: day-by-day data (09-monitor)"; return; }
    var start = utc(cal.start), end = utc(cal.end), DAY = 864e5;
    var span = Math.round((end - start) / DAY) + 1;                 // calendar days shown
    var restartIdx = cal.restart ? Math.round((utc(cal.restart) - start) / DAY) : span;  // index of the restart day
    var pauseIdx = cal.pause_from ? Math.round((utc(cal.pause_from) - start) / DAY) : span;
    function idxOf(d) { return d <= cal.phase1_days ? d - 1 : restartIdx + (d - cal.phase1_days - 1); }

    var w = host.clientWidth || 800, narrow = w < 560;
    // V11: narrow R leaves room for the end label ("€30,000") inside the chart
    var L = narrow ? 36 : 46, R = narrow ? 70 : 104, T = 18, hgt = Math.min(420, Math.max(120, (host.clientHeight || 182) - (host.__keyH || 30))), k = hgt / 182;  // v6: fills its box; v7: shrinks (not spills) when the console opens
    var sTop = T, mTop = 86 * k, mBot = hgt - 34, sBot = Math.min(60 * k, mTop - 24);  // v7: a short chart keeps room for the MQLs title and the date labels
    var x = function (i) { return L + (w - L - R) * i / span; };
    var last = days[days.length - 1];
    var sMax = Math.max(last.spend_p90, f.budget_total || 0) * 1.04;
    // fix D8: the lower panel is MQLs for growth runs, new visitors for awareness runs
    var mk = last.mql_p50 != null ? "mql" : last.new_visitors_p50 != null ? "new_visitors" : null;
    var mName = mk === "mql" ? window.labMetric("MQLs") : window.labMetric("new visitors"), mUnit = mk === "mql" ? " MQLs" : " new visitors";
    var hasM = mk != null, hasP = !!cal.pause_from;  // some runs have no pause
    if (!hasM) sBot = mBot;  // v6: no MQL panel, spend uses the full height
    var mMax = Math.ceil(Math.max(hasM ? last[mk + "_p90"] : 0, mk === "mql" ? f.mql_floor || 0 : 0) * 1.08 / 10) * 10 || 10;
    var ys = function (v) { return sBot - (sBot - sTop) * v / sMax; };
    var ym = function (v) { return mBot - (mBot - mTop) * v / mMax; };

    // points: (calendar position at the end of each live day, value); flat over the pause
    var zero = { spend_p10: 0, spend_p50: 0, spend_p90: 0 }; if (hasM) { zero[mk + "_p10"] = 0; zero[mk + "_p50"] = 0; zero[mk + "_p90"] = 0; }
    var pts = [{ i: 0, r: zero }];
    days.forEach(function (r) {
      if (r.day === cal.phase1_days + 1) pts.push({ i: restartIdx, r: pts[pts.length - 1].r });
      pts.push({ i: idxOf(r.day) + 1, r: r });
    });
    function line(k, sy) { return pts.map(function (p, n) { return (n ? "L" : "M") + x(p.i).toFixed(1) + "," + sy(p.r[k]).toFixed(1); }).join(""); }
    function area(lo, hi, sy) {
      return line(hi, sy) + pts.slice().reverse().map(function (p) { return "L" + x(p.i).toFixed(1) + "," + sy(p.r[lo]).toFixed(1); }).join("") + "Z";
    }

    var s = svgIn(host, w, hgt, "Campaign timeline " + date(start) + " to " + date(end) + ": money spent" + (hasM ? " and" + mUnit : "") + ", cumulative, P10 to P90 with P50");
    // pause band
    if (hasP) add(s, "rect", { x: x(pauseIdx), y: sTop - 8, width: x(restartIdx) - x(pauseIdx), height: mBot - sTop + 8, fill: C.grid, opacity: .55 });
    if (hasP) add(s, "text", { x: (x(pauseIdx) + x(restartIdx)) / 2, y: mTop + 6, "text-anchor": "middle", fill: C.muted, "font-size": 10.5 }, narrow ? "Pause" : "Holiday pause, no spend");
    // grids and y labels
    [0, sMax / 1.04 / 2, sMax / 1.04].filter(function (v, n) { return n !== 1 || sBot - sTop >= 30; }).forEach(function (v) {  // v7: no middle label when short
      add(s, "line", { x1: L, x2: w - R, y1: ys(v), y2: ys(v), stroke: C.grid });
      add(s, "text", { x: L - 6, y: ys(v) + 3.5, "text-anchor": "end", fill: C.muted, "font-size": 10 }, kmoney(Math.round(v)));
    });
    (hasM ? [0, mMax / 2, mMax] : []).filter(function (v, n) { return n !== 1 || mBot - mTop >= 30; }).forEach(function (v) {
      add(s, "line", { x1: L, x2: w - R, y1: ym(v), y2: ym(v), stroke: C.grid });
      add(s, "text", { x: L - 6, y: ym(v) + 3.5, "text-anchor": "end", fill: C.muted, "font-size": 10 }, String(v));
    });
    add(s, "text", { x: 0, y: sTop - 8, fill: C.ink, "font-size": 11, "font-weight": 600 }, "Spent");
    if (hasM) add(s, "text", { x: 0, y: mTop - 8, fill: C.ink, "font-size": 11, "font-weight": 600 }, mName);
    // floor line
    if (f.mql_floor && mk === "mql") {
      add(s, "line", { x1: L, x2: w - R, y1: ym(f.mql_floor), y2: ym(f.mql_floor), stroke: C.ink, "stroke-width": 1, "stroke-dasharray": "3 3" });
      add(s, "text", { x: L + 4, y: ym(f.mql_floor) - 4, fill: C.ink, "font-size": 10.5 }, f.mql_floor + "-MQL floor");
    }
    // bands and P50 lines
    add(s, "path", { d: area("spend_p10", "spend_p90", ys), fill: C.soft, opacity: .7 });
    add(s, "path", { d: line("spend_p50", ys), fill: "none", stroke: C.acc, "stroke-width": 2 });
    if (hasM) add(s, "path", { d: area(mk + "_p10", mk + "_p90", ym), fill: C.soft, opacity: .7 });
    if (hasM) add(s, "path", { d: line(mk + "_p50", ym), fill: "none", stroke: C.acc, "stroke-width": 2 });
    // markers
    (cal.markers || []).forEach(function (m, n) {
      var mx = x(idxOf(m.day) + 1);
      add(s, "line", { x1: mx, x2: mx, y1: sTop - 4, y2: mBot, stroke: C.ink, "stroke-width": 1, "stroke-dasharray": "1 3" });
      add(s, "circle", { cx: mx, cy: sTop - 4, r: 6.5, fill: C.panel, stroke: C.ink, "stroke-width": 1 });
      add(s, "text", { x: mx, y: sTop - 0.5, "text-anchor": "middle", fill: C.ink, "font-size": 9.5, "font-weight": 600 }, String(n + 1));
    });
    // end labels
    var ex = w - R + 8;
    add(s, "text", { x: ex, y: ys(last.spend_p50) + 4, fill: C.ink, "font-size": 12.5, "font-weight": 600 }, money(last.spend_p50));
    var far = function (a, b) { return Math.abs(a - b) >= 12; };  // a range label that would sit on the P50 label is left out
    if (!narrow && far(ys(last.spend_p10), ys(last.spend_p50))) add(s, "text", { x: ex, y: ys(last.spend_p10) + 4, fill: C.muted, "font-size": 10.5 }, "P10 " + money(last.spend_p10));
    if (hasM) {
    var p10 = last[mk + "_p10"], p50 = last[mk + "_p50"], p90 = last[mk + "_p90"], n0 = function (v) { return Math.round(v).toLocaleString("en-US"); };
    add(s, "text", { x: ex, y: ym(p50) + 4, fill: C.ink, "font-size": 12.5, "font-weight": 600 }, n0(p50) + (narrow ? "" : mk === "mql" ? " MQLs" : " visitors"));
    if (far(ym(p90), ym(p50))) add(s, "text", { x: ex, y: ym(p90) + 4, fill: C.muted, "font-size": 10.5 }, "P90 " + n0(p90));
    if (far(ym(p10), ym(p50))) add(s, "text", { x: ex, y: ym(p10) + 4, fill: C.muted, "font-size": 10.5 }, "P10 " + n0(p10));
    }
    // x axis: dates
    var step = 7; while (x(step) - x(0) < 48 && step < span) step += 7;  // L1: date labels never touch
    var tickIdx = []; for (var ti = 0; ti < span; ti += step) tickIdx.push(ti);
    var placed = [add(s, "text", { x: x(span), y: mBot + 16, "text-anchor": "end", fill: C.ink, "font-size": 10.5, "font-weight": 600 }, date(end)).getBBox()];
    tickIdx.filter(function (i) { return i < span; }).forEach(function (i) {
      var t = add(s, "text", { x: x(i), y: mBot + 16, "text-anchor": i ? "middle" : "start", fill: C.muted, "font-size": 10.5 }, date(new Date(+start + i * DAY))), b = t.getBBox();
      // V52: a date label at least 6 px from every other (measured, so "22 Mar" never runs into the end date "28 Mar")
      if (placed.some(function (p) { return b.x < p.x + p.width + 6 && p.x < b.x + b.width + 6; })) { s.removeChild(t); return; }
      placed.push(b);
      add(s, "line", { x1: x(i), x2: x(i), y1: mBot, y2: mBot + 4, stroke: C.muted });
    });
    add(s, "text", { x: x(restartIdx) + 3, y: mBot + 28, fill: C.muted, "font-size": 10 }, narrow || !hasP ? "" : "restart " + date(utc(cal.restart)));

    // hover: a guide line and the day's numbers
    var guide = add(s, "line", { x1: 0, x2: 0, y1: sTop - 8, y2: mBot, stroke: C.acc, "stroke-width": 1, opacity: 0 });
    var hit = add(s, "rect", { x: L, y: sTop - 8, width: w - L - R, height: mBot - sTop + 8, fill: "transparent" });
    var byIdx = {}; days.forEach(function (r) { byIdx[idxOf(r.day)] = r; });
    hit.addEventListener("mousemove", function (ev) {
      var b = s.getBoundingClientRect(), px = ev.clientX - b.left;
      var i = Math.max(0, Math.min(span - 1, Math.floor((px - L) / ((w - L - R) / span))));
      var d = new Date(+start + i * DAY), r = byIdx[i], t = tipBox(host);
      if (!r) { t.textContent = date(d) + ": holiday pause, no spend"; }
      else t.textContent = date(d) + " (live day " + r.day + "): spent " + money(r.spend_p50) + (hasM ? " · " + mName + " " + r[mk + "_p50"] + " (" + r[mk + "_p10"] + "–" + r[mk + "_p90"] + ")" : "");
      t.hidden = false; guide.setAttribute("x1", x(i + 1)); guide.setAttribute("x2", x(i + 1)); guide.setAttribute("opacity", .6);
      placeTip(host, t, x(i + 1), 0);
    });
    hit.addEventListener("mouseleave", function () { tipBox(host).hidden = true; guide.setAttribute("opacity", 0); });

    // marker key under the chart
    var key = h("div", "v3-key");
    (cal.markers || []).forEach(function (m, n) {
      var d = new Date(+start + idxOf(m.day) * DAY), k = h("span");
      var kt = date(d) + ": " + m.text;
      k.appendChild(h("b", null, String(n + 1))); k.appendChild(h("span", "t", kt)); k.title = kt;
      key.appendChild(k);
    });
    var k2t = "Lower spend edge: runs a stop rule paused." + (hasP ? " Holiday pause " + date(utc(cal.pause_from)) + "–" + date(utc(cal.pause_to)) + "." : "");
    var k2 = h("span", "plain"); k2.appendChild(h("span", "t", k2t)); k2.title = k2t;
    key.appendChild(k2);
    var ff = front();  // below the playbook floor: said once, at the line's right end
    if (ff.below_floor && ff.mql_floor) key.appendChild(h("span", "plain v8-floor", "Below the " + ff.mql_floor + "-MQL floor: a test, not proof yet."));
    host.appendChild(key);
    // V11: notes that wrap (a phone) need more than the 30 px kept for them: redraw once with a shorter chart, never spill.
    // V43: the room follows the notes both ways, so a window widened after a narrow one gets its full chart back
    var kh = Math.max(30, key.offsetHeight + 6);
    if (Math.abs(kh - (host.__keyH || 30)) > 1) { host.__keyH = kh; setTimeout(function () { dash.draw("v3-timeline"); }, 0); }
  });

  /* ------------------------------------------------ cost per MQL by option (short names) */
  dash.draw("v3-options", function (host) {
    var d = rows("v3_options"), f = front();
    if (f.goal === "awareness") { awarenessOptions(host, d); return; }
    if (!d.length) { host.textContent = "Not in this run: simulated options"; return; }
    // v6: each option's name on its own line, the bar below it, values on the name line (never over a bar); L1: .cl-kv rows
    var w = host.clientWidth || 420, L = 4, R = w - 6, max = (f.range_max || 2000) * 1.04;
    var x = function (v) { return L + (R - L) * Math.min(v, max) / max; };
    var ticks = [0, 500, 1000, 1500, 2000].filter(function (t) { return t <= max; });
    while (ticks.length > 2 && x(ticks[1]) - x(ticks[0]) < 46) ticks = ticks.filter(function (t, n) { return n % 2 === 0; });  // V52: labels 46 px apart, never touching
    var box = h("div", "cl-kv-list"); box.setAttribute("role", "group"); box.setAttribute("aria-label", "Cost per MQL range per option against the target and ceiling");
    d.forEach(function (o, n) {
      var on = o.chosen === true, row = kv(o.short + (on ? " ✓" : ""), money(o.p50) + " · " + (o.under_pct == null ? "–" : o.under_pct + "%"), true, on ? "on" : "");
      var s = strip(w, 16, o.label), yb = 8;
      add(s, "rect", { x: x(f.target_low), y: yb - 7, width: x(f.target_high) - x(f.target_low), height: 14, fill: C.band });
      ticks.forEach(function (t) { add(s, "line", { x1: x(t), x2: x(t), y1: yb - 7, y2: yb + 7, stroke: C.grid }); });
      add(s, "line", { x1: x(f.ceiling_value), x2: x(f.ceiling_value), y1: 0, y2: 16, stroke: C.ink, "stroke-width": 1.2, "stroke-dasharray": "3 3" });
      add(s, "rect", { x: x(o.p10), y: yb - 2, width: Math.max(2, x(o.p90) - x(o.p10)), height: 4, rx: 2, fill: on ? C.soft : C.bar });
      var c = add(s, "circle", { cx: x(o.p50), cy: yb, r: 5, fill: on ? C.acc : C.muted, stroke: C.panel, "stroke-width": 2 });
      hoverTip(host, c, o.label + ": P10 " + money(o.p10) + ", P50 " + money(o.p50) + ", P90 " + money(o.p90) + "; " + (o.under_pct == null ? "–" : o.under_pct + "%") + " under the ceiling");
      box.appendChild(row); box.appendChild(s);
    });
    var ax = strip(w, 14, "Scale");
    ticks.forEach(function (t) { add(ax, "text", { x: x(t), y: 11, "text-anchor": t ? "middle" : "start", fill: C.muted, "font-size": 10 }, window.clSign(front().currency) + t.toLocaleString("en-US")); });
    box.appendChild(ax); host.replaceChildren(box);
    if (f.ceiling_value != null) {  // V196: on the title line; where the title leaves no room, above the rows as before
      var ceil = h("div", "v11-ceil", money(f.ceiling_value) + " ceiling"); host.appendChild(ceil);
      var k = host.parentNode.querySelector(".k"), kr = k && k.getBoundingClientRect(), cr = ceil.getBoundingClientRect(), tw = 0;
      if (k) [].forEach.call(k.querySelectorAll("span"), function (x) { if (x.offsetParent) tw = Math.max(tw, x.getBoundingClientRect().right); });
      if (kr && tw > cr.left - 8) { ceil.className = "v11-ceil v11-in"; box.insertBefore(ceil, box.firstChild); }
    }
    alignOptions(host);
  });
  /* V196: each option's row sits level with the same row of "What would change the answer", so both columns line up */
  function alignOptions(host) {
    var o = host.querySelector(".cl-kv-list"), s = document.querySelector('[data-draw="v3-sens"] .cl-kv-list');
    if (!o) return;
    [].forEach.call(o.children, function (e) { e.style.margin = "0"; });
    if (!s || Math.abs(s.getBoundingClientRect().top - o.getBoundingClientRect().top) > 60) { [].forEach.call(o.children, function (e) { e.style.margin = ""; }); return; }  // not side by side
    var sk = s.querySelectorAll(":scope > .cl-kv"), sb = s.querySelectorAll(":scope > .cl-kv-bar");
    [].forEach.call(o.querySelectorAll(":scope > .cl-kv"), function (r, i) {
      if (!sk[i] || !sb[i]) return;
      r.style.marginTop = Math.max(0, sk[i].getBoundingClientRect().top - r.getBoundingClientRect().top) + "px";
      var st = r.nextElementSibling, bc = sb[i].getBoundingClientRect();
      if (st) st.style.marginTop = Math.max(0, bc.top + bc.height / 2 - st.getBoundingClientRect().height / 2 - st.getBoundingClientRect().top) + "px";
    });
    var last = o.lastElementChild; if (last) last.style.marginTop = "4px";
  }

  /* Awareness runs: options by cost per new visitor, no target or ceiling; one option gets a note. */
  function awarenessOptions(host, d) {
    if (d.length < 2) { host.replaceChildren(h("p", "v3-note", "Only one option was simulated in this run.")); return; }
    var w = host.clientWidth || 420, L = 4, R = w - 6;
    var max = Math.max.apply(null, d.map(function (o) { return o.p90; })) * 1.1;
    var x = function (v) { return L + (R - L) * v / max; };
    var step = max > 40 ? 20 : 10; while ((x(step) - x(0)) < 40) step *= 2;
    var ticks = []; for (var t = 0; t <= max; t += step) ticks.push(t);
    var box = h("div", "cl-kv-list"); box.setAttribute("role", "group"); box.setAttribute("aria-label", "Cost per new visitor range per option");
    d.forEach(function (o) {
      var on = o.chosen === true, row = kv(o.short + (on ? " ✓" : ""), money(o.p50) + " · " + (o.under_pct == null ? "–" : o.under_pct + "%"), true, on ? "on" : "");  // fix D4: one line, "…", full name on hover
      var s = strip(w, 16, o.label), yb = 8;
      ticks.forEach(function (t) { add(s, "line", { x1: x(t), x2: x(t), y1: 1, y2: 15, stroke: C.grid }); });
      add(s, "rect", { x: x(o.p10), y: yb - 2, width: Math.max(2, x(o.p90) - x(o.p10)), height: 4, rx: 2, fill: on ? C.soft : C.bar });
      var c = add(s, "circle", { cx: x(o.p50), cy: yb, r: 5, fill: on ? C.acc : C.muted, stroke: C.panel, "stroke-width": 2 });
      hoverTip(host, c, o.label + ": cost per new visitor P10 " + money(o.p10) + ", P50 " + money(o.p50) + ", P90 " + money(o.p90) + "; " + o.new_visitors_p50 + " new visitors (P50)");
      box.appendChild(row); box.appendChild(s);
    });
    var ax = strip(w, 14, "Scale");
    ticks.forEach(function (t) { add(ax, "text", { x: x(t), y: 11, "text-anchor": t ? "middle" : "start", fill: C.muted, "font-size": 10 }, window.clSign(front().currency) + t); });
    box.appendChild(ax); host.replaceChildren(box);
    alignOptions(host);
  }

  /* ------------------------------------------------ sensitivity, compact */
  dash.draw("v3-sens", function (host) {
    var d = rows("front_sens"), f = front();
    if (!d.length) { host.textContent = "Not in this run: sensitivity"; return; }
    // v6: label and value on one line, the bar on the line below; L1: a .cl-kv row, the label wraps, the value never shrinks
    var max = Math.max.apply(null, d.map(function (r) { return r.swing; })) * 1.02;
    var aw = f.goal === "awareness", unit = function (v) { return aw ? "±" + Math.round(v).toLocaleString("en-US") + " visitors" : "±" + money(v); };
    var box = h("div", "cl-kv-list"); box.setAttribute("role", "group"); box.setAttribute("aria-label", aw ? "Top assumptions by swing in P50 new visitors" : "Top assumptions by swing in P50 cost per MQL");
    d.forEach(function (r, n) {
      var bar = h("div", "cl-kv-bar"), fill = h("i"); fill.style.width = Math.max(1, 100 * r.swing / max) + "%"; if (n === 0) fill.className = "top";
      bar.appendChild(fill);
      hoverTip(host, bar, r.label + " (" + r.option_label + "): " + unit(r.swing) + (aw ? " in P50 new visitors" : " in P50 cost per MQL"));
      box.appendChild(kv(r.label, unit(r.swing))); box.appendChild(bar);
    });
    host.replaceChildren(box);
    if (f.lead_to_mql_breakeven) {
      var p = h("p", "v3-note", "For " + (d[0].option_label.split(",")[0]) + ". The ceiling fails below about " + Math.round(100 * f.lead_to_mql_breakeven) + "% lead-to-MQL (interpolated).");
      host.appendChild(p);
    }
    setTimeout(function () { dash.draw("v3-options"); }, 0);  // V196: the options rows line up with these rows (after this drawing)
  });

  /* ------------------------------------------------ confirm before spending: ticks in this browser only */
  function KEY() { return "cl-v3-confirm:" + (front().key || "front") + ":" + ((rows("run")[0] || {}).run || ""); }
  function loadTicks() { try { return JSON.parse(localStorage.getItem(KEY()) || "{}") || {}; } catch (e) { return {}; } }
  function saveTicks(t) { try { localStorage.setItem(KEY(), JSON.stringify(t)); } catch (e) { /* not saved: private window or blocked storage */ } }
  function ticked() {
    var f = front(), t = loadTicks(), n = (f.confirm || []).filter(function (c) { return t[c]; }).length;
    return n + " of " + (f.confirm || []).length + " ticked";
  }
  dash.draw("v3-ticked", function (node) { node.textContent = ticked(); });
  dash.draw("v3-confirm", function (ul) {
    var f = front(), t = loadTicks();
    ul.replaceChildren.apply(ul, (f.confirm || []).map(function (c, n) {
      var li = h("li"), lab = h("label"), cb = h("input"), sp = h("span", null, c);
      cb.type = "checkbox"; cb.checked = !!t[c]; cb.id = "v3-c" + n;
      cb.addEventListener("change", function () { var now = loadTicks(); if (cb.checked) now[c] = true; else delete now[c]; saveTicks(now); dash.draw("v3-ticked"); });
      lab.appendChild(cb); lab.appendChild(sp); li.appendChild(lab); return li;
    }));
  });

  /* ------------------------------------------------ verdict lines */
  dash.draw("v3-conditions", function (node) {
    var f = front(), c = f.conditions || [];
    if (!c.length) { node.replaceChildren(h("b", null, "Not in this run:"), document.createTextNode(" conditions")); return; }
    node.textContent = c.join(" and ");
    if (f.conditions_from) node.title = "From " + f.conditions_from;
  });
  dash.draw("v3-breakeven", function (node) {
    var f = front();
    if (f.breakeven) { node.textContent = f.breakeven; return; }
    node.textContent = "Connect HubSpot for your deal values.";  // W2: deal value and margin, never MISSING
    node.title = String((f.missing || {}).breakeven || "").replace(/^MISSING\s*/, "");
  });

  var redrawNames = ["v3-timeline", "v3-options", "v3-sens", "rb-mql", "rb-cpm"], pending;
  window.addEventListener("resize", function () {
    clearTimeout(pending);
    pending = setTimeout(function () { redrawNames.forEach(function (n) { dash.draw(n); }); }, 120);
  });
})();

/* v4 additions: header lines, verdict tiles, confirm count, pop-ups. */
(function () {
  var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  function rows(id) {
    var d = runData(id); if (d.status !== "ok") return [];
    var list = Array.isArray(d.data) ? d.data : [d.data];
    return list.map(function (r) { var o = {}; Object.keys(r).forEach(function (k) { var v = r[k]; if (typeof v === "string" && /^[\[{]/.test(v)) { try { v = JSON.parse(v); } catch (e) {} } o[k] = v; }); return o; });
  }
  function front() { return rows("front")[0] || {}; }
  function money(v) { return window.clMoney(v, front().currency); }  // V159
  function d(s) { var p = s.split("-"); return (+p[2]) + " " + MONTHS[+p[1] - 1]; }
  function h(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; }

  dash.draw("v4-when", function (node) {
    var f = front(), c = rows("v3_calendar")[0];
    if (!c) { node.textContent = f.days + "-day campaign"; return; }
    node.textContent = f.days + "-day campaign, " + d(c.start) + "–" + d(c.end) + (c.pause_from ? ", holiday pause " + d(c.pause_from) + "–" + d(c.pause_to) : "") + ".";
  });
  dash.draw("v4-goal", function (node) {
    var f = front(), goal = String(f.goal || "");
    node.title = f.audience || "";
    var aud = String(f.audience || "");
    var kind = f.campaign_type || goal.charAt(0).toUpperCase() + goal.slice(1);  // the Setup type (Lead gen), else the goal
    node.textContent = kind + " campaign, judged on " + (goal === "awareness" ? "reach and new visitors" : "cost per MQL") + ", for " + aud.charAt(0).toLowerCase() + aud.slice(1) + ".";
  });
  dash.draw("v4-conditions", function (ul) {
    var c = front().conditions || [];
    if (!c.length) { ul.replaceChildren(h("li", "miss", "Not in this run: conditions")); return; }
    ul.replaceChildren.apply(ul, c.map(function (t) { return h("li", null, t); }));
  });
  dash.draw("v4-breakeven", function (node) {
    var f = front();
    if (f.breakeven) { node.textContent = f.breakeven; return; }
    if (f.goal === "awareness") { node.className = "sm"; node.textContent = "Deal value and gross margin are not in this run (inputs file §9). Campaign cost " + window.clMoney(f.budget_total || 0, f.currency) + "."; return; }
    node.className = "sm miss";
    node.replaceChildren(h("b", null, "Connect HubSpot for your deal values."), document.createTextNode(" Campaign cost " + window.clMoney(f.budget_total || 0, f.currency) + "."));
    node.title = String((f.missing || {}).breakeven || "").replace(/^MISSING\s*/, "");
  });
  /* Header inputs: pre-filled from the run, typable, saved in this browser only (stage 2 sends them via the SDK). */
  function IKEY() { return "cl-v4-inputs:" + ((rows("run")[0] || {}).run || ""); }
  /* Fields are controls in the HTML: outside a drawing a script only sets their value and listens. */
  var typed = {};
  function inputDefaults() {
    var f = front(), c = rows("v3_calendar")[0], goal = String(f.goal || ""), lab = rows("lab")[0] || {};
    var tp = (lab.types || []).filter(function (x) { return x.goal === goal; })[0];
    return {
      target: f.company_name || "", product: f.product_name || "",
      runs: f.runs != null ? (function (e) { return e ? e.charAt(0).toUpperCase() + e.slice(1) + " · " : ""; })(String((rows("run")[0] || {}).effort || "")) + Number(f.runs).toLocaleString("en-US") : "",  // v7: "Quick · 2,000"
      time: c ? d(c.start) + "–" + d(c.end) + (c.pause_from ? ", holiday pause " + d(c.pause_from) + "–" + d(c.pause_to) : "") : "",
      type: [f.campaign_type || (tp ? tp.name : goal.charAt(0).toUpperCase() + goal.slice(1)), f.campaign_focus].filter(Boolean).join(" · "),  // V144: Setup's type and its optional focus
      metric: [].concat((lab.main_metric || {})[goal === "awareness" ? "awareness" : "growth"] || []).join(", "),  // V76: a list per goal
      mode: f.mode === "research" ? "Research decides" : f.mode ? f.mode.charAt(0).toUpperCase() + f.mode.slice(1) : "",  // v7
      audience: f.audience || ""
    };
  }
  function savedInputs() { try { return JSON.parse(localStorage.getItem(IKEY()) || "{}") || {}; } catch (e) { return {}; } }
  var pick = document.getElementById("run-pick"), shownRun = curRun();
  dash.onData(function () {
    if (curRun() !== shownRun) { shownRun = curRun(); typed = {}; }  // a new run refills the inputs
    if (pick && document.activeElement !== pick && pick.value !== shownRun) pick.value = shownRun;
    var def = inputDefaults(), saved = savedInputs();
    document.querySelectorAll(".v4-inputs input[name]").forEach(function (inp) {
      if (typed[inp.name] || document.activeElement === inp) return;
      var v = Object.prototype.hasOwnProperty.call(saved, inp.name) ? saved[inp.name] : def[inp.name];
      if (v && inp.value !== v) inp.value = v;
    });
  });
  document.querySelectorAll(".v4-inputs input[name]").forEach(function (inp) {
    inp.addEventListener("input", function () {
      typed[inp.name] = true;
      var now = savedInputs(); now[inp.name] = inp.value;
      try { localStorage.setItem(IKEY(), JSON.stringify(now)); } catch (e) { /* not saved: storage blocked */ }
    });
  });
  if (pick) pick.addEventListener("change", function () { dash.setParams({ run: pick.value }); });
  document.querySelectorAll(".v4-inputs").forEach(function (form) { form.addEventListener("submit", function (e) { e.preventDefault(); }); });

  function count() {
    var f = front(), t = {};
    try { t = JSON.parse(localStorage.getItem("cl-v3-confirm:" + (f.key || "front") + ":" + ((rows("run")[0] || {}).run || "")) || "{}") || {}; } catch (e) {}
    return (f.confirm || []).filter(function (c) { return t[c]; }).length + " of " + (f.confirm || []).length;
  }
  dash.draw("v4-count", function (node) { node.textContent = count(); });
  document.addEventListener("change", function (e) { if (e.target.closest && e.target.closest("#dlg-confirm")) dash.draw("v4-count"); });

  function open(id) {
    var dl = document.getElementById(id); if (!dl) return;
    if (dl.showModal) dl.showModal(); else dl.setAttribute("open", "");
    dl.focus();  // V6: the dialog holds the focus on open, not its close button
    dl.querySelectorAll("[data-draw]").forEach(function (n) { dash.draw(n.getAttribute("data-draw")); });
  }
  document.getElementById("open-arch").addEventListener("click", function () { open("dlg-arch"); });
  document.getElementById("open-howto").addEventListener("click", function () { open("dlg-howto"); });
  document.querySelectorAll(".v4-dlg").forEach(function (dl) {
    dl.querySelectorAll("[data-close]").forEach(function (b) { b.addEventListener("click", function () { dl.close(); }); });
    dl.addEventListener("click", function (e) { if (e.target === dl) dl.close(); });
  });
})();
