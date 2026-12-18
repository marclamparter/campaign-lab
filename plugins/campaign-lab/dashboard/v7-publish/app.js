/* Campaign Lab dashboard page (plain and functional; visual design comes later).
 *
 * One-writer form (Data type, one-writer.md): every value the data decides is drawn inside a
 * data-draw element with dash.draw; outside a drawing this script only listens and sets
 * hidden / aria-*. Views are <section>s switched with hidden; dash.setLink keeps the open view
 * in a copied link, and location.hash opens it.
 *
 * Datasets come from scripts/build_dashboard.py. Every value is shown with textContent (or the
 * safe markdown renderer for reports). A field a row lists under "missing" shows as MISSING
 * with its reason (information the run should have); a field under "absent" shows "none" (a
 * feature that does not exist yet, e.g. no messages.json); a field under "derived" says how it
 * was worked out, behind the "how this was worked out" toggle.
 *
 * Front page: the briefing (dashboard/mockups/c-briefing-v2.html, dashboard-plan.md 1.4): header,
 * KPI band, step rail with centred pop-ups, two charts, confirm list and final recommendation.
 * The lab sits one click behind it: "The story" (six cards: what we recommend, why, evidence
 * links) and "Behind the scenes". Single values carry
 * marks (data-source, data-field, data-where / data-row); tables are marked once
 * (data-source + data-row-key="key" on <table>, data-field on <th>, data-key on <tr>).
 */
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
/* A metric's name as playbook §2a spells it (the lab dataset's metric groups), first letter capitalised. */
function labMetric(name) {
  var d = dash.data("lab"), r = d.status === "ok" && Array.isArray(d.data) ? d.data[0] || {} : {}, g = r.metric_groups;
  if (typeof g === "string") { try { g = JSON.parse(g); } catch (e) { g = []; } }
  var m = [].concat.apply([], (g || []).map(function (x) { return x.metrics || []; }))
    .filter(function (x) { return String(x.name).toLowerCase() === name.toLowerCase(); })[0];
  var s = m ? m.name : name;
  return /^[A-Z]{2}/.test(s) ? s : s.charAt(0).toUpperCase() + s.slice(1);
}
window.labMetric = labMetric;  // v4.js uses it too (each script has its own scope in the dashboard)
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

(function () {
  "use strict";
  var dash = window.dash;
  if (!dash) return;

  var ui = { step: null, evStep: "", evLabel: "", evUndated: false, showDerived: false, view: "front",
             rail: null, lang: "main" };

  // ---------------------------------------------------------------- helpers

  function el(tag, attrs, kids) {
    var e = document.createElement(tag);
    if (attrs) {
      Object.keys(attrs).forEach(function (k) {
        var v = attrs[k];
        if (v === null || v === undefined || v === false) return;
        if (/^on/i.test(k)) return; // never event attributes
        if (k === "class") e.className = v;
        else if (k === "text") e.textContent = String(v);
        else e.setAttribute(k, v === true ? "" : String(v));
      });
    }
    (kids || []).forEach(function (c) {
      if (c === null || c === undefined || c === false) return;
      e.appendChild(typeof c === "string" || typeof c === "number" ? document.createTextNode(String(c)) : c);
    });
    return e;
  }

  function enc(s) { return encodeURIComponent(String(s)); }

  function where(obj) {
    return Object.keys(obj).map(function (k) { return enc(k) + "=" + enc(obj[k]); }).join("&");
  }

  /* V196: text for people in every pop-up: "[NEED: x]" reads "(still to find: x)"; no file names, proof IDs or section numbers */
  var STEPS = { "01-competitors": "the competitor research", "02-content": "the content research", "03-ads": "the ad research", "04-market": "the market research",
    "04-keywords": "the keyword research", "05-brand": "the brand audit", "06-strategy": "the strategy", "06a-challenge": "the challenge", "07-copy": "the copy",
    "07-verify": "the copy check", "08-media-plan": "the media plan", "08-simulation": "the simulation", "09-monitor": "the monitor",
    "10-recommendation": "the recommendation", "10-results": "the results" };
  function people(t) {
    return String(t == null ? "" : t).replace(/\[NEED:?\s*([^\]]*)\]/g, function (m, a) { return a.trim() ? "(still to find: " + a.trim() + ")" : "(still to find)"; })
      .replace(/^\s*\d\d[a-z]?-[a-z][a-z-]*(\.json|\.md)?:\s*/i, "").replace(/\s*\((?:inputs(?: file)?\s*§\s*\d+|launch hold [^)]*)\)/gi, "")
      .replace(/\s*\(\d\d[a-z]?-[A-Z]+\d+\)/g, "").replace(/(?:companies\/[\w-]+\/)?\binputs(?:\.md| file)?\s*§\s*\d+/gi, "the inputs file").replace(/\s*\bS\d+\s*§\s*\d+/g, "").replace(/\s*§\s*\d+/g, "")
      .replace(/(?<![\w-])(\d\d[a-z]?-[a-z]+(?:-[a-z]+)*)(?:\.json|\.md)?(?:\s+gaps\[\d+\])?/g, function (m, k) { return STEPS[k] || k.replace(/^\d\d[a-z]?-/, "").replace(/-/g, " "); })
      .replace(/\s*\((?:[PV](?!10\b|50\b|90\b)\d{1,3}(?:,\s*(?:dated)?)?)+\)/g, "").replace(/\b\d\d[a-z]?-[FD]\d+\b/g, "the finding").replace(/\s{2,}/g, " ").trim();
  }
  function pf(v) { return people(fmt(v)); }
  function plist(items) { return el("ul", null, (items || []).map(function (t) { return el("li", { text: pf(t) }); })); }

  function fmt(v) {
    if (v === null || v === undefined) return "";
    if (typeof v === "number") return Math.abs(v) < 1 && v !== 0 ? String(Math.round(v * 1000) / 1000) : v.toLocaleString("en-US");
    if (typeof v === "boolean") return v ? "yes" : "no";
    if (Array.isArray(v)) return v.map(fmt).join("; ");
    if (typeof v === "object") return Object.keys(v).map(function (k) { return k + ": " + fmt(v[k]); }).join(", ");
    return String(v);
  }

  function missingTag(reason) {
    return el("span", { class: "cl-missing", title: reason || "", text: "not in this run" });  // W2: never the word MISSING
  }

  /* obj[field] as text. MISSING with its reason if the build listed it; a note if derived.
     mark = {source, where} or {source, row} puts a data mark on the value. */
  function val(obj, field, mark) {
    var listed = obj && obj.missing && Object.prototype.hasOwnProperty.call(obj.missing, field);
    var v = obj ? obj[field] : undefined;
    var notYet = obj && obj.absent && Object.prototype.hasOwnProperty.call(obj.absent, field);
    if (notYet && (v === null || v === undefined)) {
      return el("span", { class: "cl-none", title: obj.absent[field], text: "none" });
    }
    if (listed && (v === null || v === undefined || (Array.isArray(v) && !v.length))) {
      return el("span", null, [missingTag(obj.missing[field]), " ",
                               el("span", { class: "cl-muted cl-small", text: obj.missing[field] })]);
    }
    var attrs = { text: fmt(v) };
    if (mark) {
      attrs["data-source"] = mark.source;
      attrs["data-field"] = field;
      if (mark.where) attrs["data-where"] = where(mark.where);
      if (mark.row !== undefined) attrs["data-row"] = String(mark.row);
    }
    var span = el("span", attrs);
    if (ui.showDerived && obj && obj.derived && obj.derived[field]) {
      return el("span", null, [span, " ", el("span", { class: "cl-derived", title: obj.derived[field],
                                                       text: "(derived: " + obj.derived[field] + ")" })]);
    }
    return span;
  }

  function kv(pairs) {
    var dl = el("dl", { class: "cl-kv" });
    pairs.forEach(function (p) {
      dl.appendChild(el("dt", { text: p[0] }));
      dl.appendChild(el("dd", null, [p[1]]));
    });
    return dl;
  }

  function list(items) {
    return el("ul", null, (items || []).map(function (t) { return el("li", { text: fmt(t) }); }));
  }

  /* A table. With `source`, it is one dataset's rows and is marked once: the type marks the
     cells under each <th> that names a column, finding rows by their "key". */
  function table(id, source, cols, rows) {
    var head = el("tr", null, cols.map(function (c) {
      return el("th", { class: c.num ? "cl-num" : null, "data-field": source && c.field ? c.field : null,
                        text: c.label });
    }));
    var body = el("tbody", null, rows.map(function (r) {
      return el("tr", { "data-key": source && r.key !== undefined ? enc(r.key) : null }, cols.map(function (c) {
        return el("td", { class: c.num ? "cl-num" : null }, [c.render ? c.render(r) : val(r, c.field)]);
      }));
    }));
    return el("div", { class: "cl-table-wrap" }, [
      el("table", { id: id, "data-source": source || null, "data-row-key": source ? "key" : null },
         [el("thead", null, [head]), body])
    ]);
  }

  function button(label, fn) {
    var b = el("button", { type: "button", class: "cl-btn", text: label });
    b.addEventListener("click", fn);
    return b;
  }

  /* The dashboard hands nested values inside rows (lists, objects such as "missing") to the
     page as JSON text. Turn them back into values; text that is not JSON stays text. */
  function unnest(v) {
    if (typeof v === "string" && /^\s*[\[{]/.test(v)) {
      try { return JSON.parse(v); } catch (e) { return v; }
    }
    return v;
  }

  function normalise(data) {
    if (Array.isArray(data)) {
      return data.map(function (row) {
        if (!row || typeof row !== "object" || Array.isArray(row)) return row;
        var r = {};
        Object.keys(row).forEach(function (k) { r[k] = unnest(row[k]); });
        return r;
      });
    }
    return data;
  }

  /* Read datasets; null (and the element shows why) until every one is ok. */
  function get(el0, ids) {
    var out = {}, bad = null;
    ids.forEach(function (id) {
      var d = runData(id);
      if (d.status !== "ok" && !bad) bad = { id: id, status: d.status };
      out[id] = normalise(d.data);
    });
    if (bad) {
      el0.replaceChildren(bad.status === "error"
        ? el("span", { class: "cl-missing", text: "Failed to load: " + bad.id })
        : document.createTextNode("—"));
      return null;
    }
    return out;
  }

  /* Register a drawing: fn(D, el) returns the nodes to show. */
  function drawing(name, ids, fn) {
    dash.draw(name, function (node) {
      var D = get(node, ids);
      if (!D) return;
      var made = fn(D, node);
      if (made !== undefined) node.replaceChildren.apply(node, [].concat(made));
    });
  }

  function redraw(names) { names.forEach(function (n) { dash.draw(n); }); }

  function first(rows) { return Array.isArray(rows) ? rows[0] || {} : rows || {}; }

  // ---------------------------------------------------------------- views: switching

  function show(view) {
    var sections = document.querySelectorAll(".cl-view");
    var found = view === "front";
    sections.forEach(function (s) { if (s.id === view) found = true; });
    if (!found) return;
    var front = view === "front";
    document.querySelectorAll("#front").forEach(function (f) { f.hidden = !front; });
    document.querySelectorAll("#lab").forEach(function (l) { l.hidden = front; });
    sections.forEach(function (s) { s.hidden = s.id !== view; });
    ui.view = view;
    if (front) {
      if (dash.setLink) dash.setLink("front");
      var fnames = [];
      document.querySelectorAll("#front [data-draw]").forEach(function (d) {
        var n = d.getAttribute("data-draw");
        if (fnames.indexOf(n) === -1 && !d.closest("dialog")) fnames.push(n);
      });
      redraw(fnames);
      return;
    }
    var sub = document.getElementById("cl-subnav");
    if (sub) sub.hidden = view === "story";
    document.querySelectorAll("#cl-subnav [data-view]").forEach(function (b) {
      if (b.getAttribute("data-view") === view) b.setAttribute("aria-current", "page");
      else b.removeAttribute("aria-current");
    });
    document.querySelectorAll("#cl-nav [data-group]").forEach(function (b) {
      var on = b.getAttribute("data-group") === (view === "story" ? "story" : "behind");
      if (on) b.setAttribute("aria-current", "page"); else b.removeAttribute("aria-current");
    });
    if (dash.setLink) dash.setLink(view);
    var names = ["run-name", "run-line"];
    document.querySelectorAll("#" + view + " [data-draw]").forEach(function (d) {
      names.push(d.getAttribute("data-draw"));
    });
    redraw(names);
  }

  document.querySelectorAll("[data-view]").forEach(function (b) {
    b.addEventListener("click", function () { show(b.getAttribute("data-view")); });
  });
  document.querySelectorAll("#derived-toggle").forEach(function (cb) {
    cb.addEventListener("change", function () { ui.showDerived = cb.checked; show(ui.view); });
  });
  document.querySelectorAll("#ev-undated").forEach(function (cb) {
    cb.addEventListener("change", function () { ui.evUndated = cb.checked; redraw(["evidence-table", "sources-table"]); });
  });

  // ---------------------------------------------------------------- header

  drawing("run-name", ["run"], function (D) { return document.createTextNode(D.run.name || "run"); });
  drawing("run-line", ["run"], function (D) {
    var r = D.run;
    return document.createTextNode([r.company && (r.company + (r.product ? " · " + r.product : "")), r.run, r.status, r.mode, r.effort && r.effort + " run"].filter(Boolean).join(" · "));
  });
  // ---------------------------------------------------------------- the story (front page)

  function label(t) { return el("div", { class: "cl-label", text: t }); }

  /* A value that may be a list: a list becomes bullets, MISSING / none stay as val shows them. */
  function block(r, field, cls) {
    var v = r[field];
    if (Array.isArray(v) && v.length) return list(v);
    return el("p", { class: cls || null }, [val(r, field)]);
  }

  function openEvidence(e) {
    if (e.view === "steps") { ui.step = e.step; show("steps"); }
    else if (e.view === "evidence") { ui.evStep = e.step || ""; show("evidence"); }
    else show(e.view);
  }

  function evidenceLinks(r) {
    var row = el("div", { class: "cl-links" }, [el("span", { class: "cl-muted", text: "See evidence:" })]);
    (r.evidence || []).forEach(function (e) {
      var b = el("button", { type: "button", class: "cl-link", text: e.label });
      b.addEventListener("click", function () { openEvidence(e); });
      row.appendChild(b);
    });
    if (!(r.evidence || []).length) row.appendChild(missingTag("no evidence link"));
    if ((r.based_on || []).length) {
      row.appendChild(el("span", { class: "cl-muted", text: "· based on " + r.based_on.join(", ") }));
    }
    return row;
  }

  function howWorkedOut(r) {
    var d = r.derived || {};
    var keys = Object.keys(d);
    if (!keys.length) return null;
    return el("details", { class: "cl-how" }, [
      el("summary", { text: "how this was worked out" }),
      list(keys.map(function (k) { return k + ": " + d[k]; }))
    ]);
  }

  function figure(name, kids) {
    return el("div", { class: "cl-figure" }, [el("span", { class: "cl-small cl-muted", text: name }),
                                              el("strong", null, kids)]);
  }

  /* One piece of copy (a variant, the shared lines, keywords, the landing page...) in the language picked
     with the DE | EN switch (ui.lang), shared by the pop-up and the lab's copy card. Any format: its
     single-line headline in the headline style, its CTA as a button, every other field as a labelled
     line (a list one item per line). langs = {main, second} from the rail's copy row. */
  function adCard(v, langs, recommended) {
    langs = langs || {};
    var second = ui.lang === "second" && langs.second;
    var code = String((second ? langs.second : langs.main) || "").toUpperCase();
    var text = function (f) { var t = second ? f.second : f.main; return t == null ? t : people(t); };
    var fields = v.fields || [];
    var hl = fields.filter(function (f) { return /^headline/i.test(f.label) && !/\n/.test(f.main || ""); })[0];
    var cta = fields.filter(function (f) { return /^cta$/i.test(f.label); })[0];
    var letter = /^(?:ad|variant)[-_ ]([a-z])$/i.exec(v.name || v.id || "");  // V196: a file's own piece name (seo-measure-…) is never shown
    var name = recommended ? "Runs with the chosen option" : letter ? "Variant " + letter[1].toUpperCase() : /^(?:[a-z0-9]+|\w+(?:[-_]\w+)+)$/.test(v.name || "x") ? "" : v.name;
    var tag = [name, code ? code + (second ? " market version" : " main market") : ""].filter(Boolean).join(" · ");
    var ad = el("div", { class: "d-ad", lang: (second ? langs.second : langs.main) || null }, tag ? [el("div", { class: "tag", text: tag })] : []);
    if (hl) ad.appendChild(text(hl) ? el("div", { class: "hl", text: text(hl) }) : el("div", { class: "hl", text: fmt(null) }));
    fields.forEach(function (f) {
      if (f === hl || f === cta) return;
      var lines = String(text(f) == null ? fmt(null) : text(f)).split("\n"), kids = [el("b", { text: f.label + ": " })];
      lines.forEach(function (l, i) { if (i) kids.push(el("br")); kids.push(document.createTextNode(l)); });
      ad.appendChild(el("p", { class: "body" }, kids));
    });
    if (cta && text(cta)) ad.appendChild(el("span", { class: "cta", text: text(cta) }));
    return ad;
  }

  /* The DE | EN buttons; a click redraws every drawing named in `names`. Empty without a second language. */
  function langSwitch(langs, names) {
    if (!langs || !langs.second) return [];
    return [["main", langs.main], ["second", langs.second]].map(function (p) {
      var b = el("button", { type: "button", "aria-pressed": String(ui.lang === p[0]), text: String(p[1] || p[0]).toUpperCase() });
      b.addEventListener("click", function () { ui.lang = p[0]; redraw(names); });
      return b;
    });
  }
  var LANG_DRAWS = ["d-lang", "d-ads", "story-cards"];

  var STORY_BODY = {
    research: function (r) {
      return [label("Who we researched"), block(r, "recommend"),
              label("Key findings"), block(r, "why"),
              el("details", { class: "cl-small cl-muted" }, [
                el("summary", null, ["Partial research: ", val(r, "partial_count", r.mk), " of ",
                                     val(r, "research_count", r.mk), " steps (why)"]),
                el("p", null, [val(r, "partial")])])];
    },
    messaging: function (r) {
      return [label("We recommend"), block(r, "recommend", "cl-rec"),
              label("Audience"), block(r, "audience"), label("Why"), block(r, "why")];
    },
    copy: function (r, D) {
      var langs = (r.ad && r.ad.languages && r.ad.languages.second) ? r.ad.languages
        : railFile(D, "07-copy").languages || {};
      var out = [label("We recommend"), block(r, "recommend", "cl-rec")];
      var sw = langSwitch(langs, LANG_DRAWS);
      var head = function (t) {
        return el("div", { class: "cl-copyhead" }, [label(t),
          sw.length ? el("div", { class: "d-lang", role: "group", "aria-label": "Copy language" }, sw) : null]);
      };
      if (r.ad) { out.push(head("Runs with the chosen option")); out.push(adCard(r.ad, langs, false)); sw = []; }
      if ((r.variants || []).length) {
        out.push(head((r.ad ? "Other copy written" : "Copy written") + (r.test ? " (" + r.test + ")" : "")));
        r.variants.forEach(function (v) { out.push(adCard(v, langs, false)); });
      } else out.push(block(r, "variants"));
      out.push(label("Why this hook"), block(r, "why"), label("Why this CTA"), block(r, "why_cta"));
      return out;
    },
    channel: function (r) {
      return [label("We recommend"), block(r, "recommend", "cl-rec"), label("Why"), block(r, "why"),
              label("Options it beat"), block(r, "beat")];
    },
    budget: function (r) {
      var mk = r.mk;
      return [label("We recommend"), block(r, "recommend", "cl-rec"),
        el("div", { class: "cl-figures" }, [
          figure("Spend and duration", [val(r, "currency"), " ", val(r, "budget_total", mk), " · ",
                                        val(r, "days", mk), " days"]),
          figure("MQLs P10 / P50 / P90", [val(r, "mql_p10", mk), " / ", val(r, "mql_p50", mk), " / ",
                                          val(r, "mql_p90", mk)]),
          figure("Cost per MQL P10 / P50 / P90", [val(r, "cost_per_mql_p10", mk), " / ",
                 val(r, "cost_per_mql_p50", mk), " / ", val(r, "cost_per_mql_p90", mk)]),
          figure("Chance under the ceiling", [val(r, "prob_under_ceiling_pct", mk), "% of runs under ",
                 val(r, "currency"), " ", val(r, "ceiling_value", mk)])
        ]),
        el("p", { class: "cl-small cl-muted" }, ["Simulated, not a forecast. The ceiling is the target cost per MQL (",
          val(r, "target_status"), "). ", r.note ? val(r, "note") : null]),
        el("p", { class: "cl-small", id: "story-breakeven" }, [
          el("strong", { text: "Break-even (" + (r.breakeven_status === "confirmed" ? "confirmed" : "assumption") + "): " }),
          val(r, "breakeven", mk)]),
        label("Why"), block(r, "why")];
    },
    final: function (r) {
      return [label("We recommend"), block(r, "recommend", "cl-rec"), label("Why"), block(r, "why"),
              label("Confirm before spending"), block(r, "confirm"),
              label("Top 3 assumptions that would change it"), block(r, "assumptions")];
    }
  };

  drawing("story-cards", ["story", "rail"], function (D) {
    return D.story.map(function (r) {
      r.mk = { source: "story", where: { key: r.key } };
      var body = (STORY_BODY[r.key] || function () { return [block(r, "recommend"), block(r, "why")]; })(r, D);
      return el("article", { class: "cl-story-card", id: "story-" + r.key },
                [el("h2", { text: r.n + ". " + r.title })].concat(body, [evidenceLinks(r), howWorkedOut(r)]));
    });
  });

  // ---------------------------------------------------------------- competitor activity (proxy)

  drawing("competitor-table", ["competitors"], function (D) {
    if (!D.competitors.length) return el("p", { class: "cl-none", text: "none" });
    return table("competitor-rows", "competitors", [
      { label: "Rank", field: "rank", num: true }, { label: "Competitor", field: "name" },
      { label: "Activity score (proxy)", field: "score", num: true },
      { label: "Channels", render: function (r) { return list(r.channels); } },
      { label: "Sources", render: function (r) { return el("span", { text: fmt(r.sources) }); } }
    ], D.competitors);
  });

  // ---------------------------------------------------------------- overview

  drawing("run-facts", ["run"], function (D) {
    var run = D.run;
    return kv([
      ["Status", val(run, "status")], ["Started", val(run, "started")], ["Updated", val(run, "updated")],
      ["Company", val(run, "company")], ["Product", val(run, "product")], ["Mode", val(run, "mode")], ["Effort", val(run, "effort")], ["Why this effort", val(run, "effort_reason")],
      ["Focus", val(run, "focus")], ["Reused research", val(run, "reused_label")]
    ]);
  });

  drawing("schema-note", ["run"], function (D) {
    return document.createTextNode(D.run.schema_note || "Schema 2 run: all dashboard fields come from the run files.");
  });

  drawing("cards", ["steps", "checkpoints"], function (D) {
    var out = [];
    D.steps.forEach(function (c) {
      var mk = { source: "steps", where: { id: c.id } };
      var card = el("article", { class: "cl-card", id: "card-" + c.id }, [
        el("div", { class: "cl-card-head" }, [
          el("strong", { text: c.n + ". " + c.name }),
          el("span", { class: "cl-badge", title: "workflow status (state.json)" }, [val(c, "status")]),
          el("span", { class: "cl-badge", title: "the agent's own output status" }, ["output: ", val(c, "output")]),
          el("span", { class: "cl-muted cl-small", text: (c.agents || []).join(", ") })
        ]),
        el("p", null, [val(c, "headline")]),
        el("div", { class: "cl-small" }, ["Mode ", val(c, "mode"), " · attempts ", val(c, "attempts", mk),
                                          " · gaps ", val(c, "gap_count", mk), " · open messages ", val(c, "open_messages")])
      ]);
      if ((c.parts || []).length > 1) {
        card.appendChild(el("ul", { class: "cl-parts" }, c.parts.map(function (p) {
          if (p.kind === "checkpoint") {
            return el("li", { text: "Checkpoint " + p.key.split("-")[1] + ": " + fmt(p.status) + " · " +
                                    fmt(p.decision) + " · rating " + fmt(p.rating) });
          }
          var line = p.key + ": " + fmt(p.status) + " / output " + fmt(p.output) +
                     (p.verdict ? " · verdict " + p.verdict : "") + (p.stale ? " · STALE: " + fmt(p.stale) : "");
          return el("li", null, [line, p.note ? el("div", { class: "cl-muted", text: p.note }) : null]);
        })));
      } else if (c.parts && c.parts[0] && c.parts[0].note) {
        card.appendChild(el("div", { class: "cl-muted cl-small", text: "Note: " + c.parts[0].note }));
      }
      if (c.recommendation) card.appendChild(recommendationBlock(c.recommendation));
      if (c.step) card.appendChild(button("Open step", function () { ui.step = c.step; show("steps"); }));
      out.push(card);
      if (c.checkpoint_after) out.push(checkpointMarker(D.checkpoints, c.checkpoint_after));
    });
    return out;
  });

  function checkpointMarker(cps, key) {
    var cp = cps.filter(function (c) { return c.checkpoint === key; })[0] || {};
    var mk = { source: "checkpoints", where: { key: key } };
    return el("div", { class: "cl-checkpoint", id: "marker-" + key }, [
      el("strong", { text: "Checkpoint " + key.split("-")[1] + " " }),
      fmt(cp.status) + " · " + fmt(cp.decision) + " · rating ", val(cp, "rating", mk),
      " · showings ", val(cp, "showing_count", mk), " ",
      button("Details", function () { show("checkpoints"); })
    ]);
  }

  function recommendationBlock(r) {
    var mk = { source: "recommendation", row: 0 };
    return el("div", { id: "recommendation", class: "cl-stamp" }, [
      el("strong", { text: "Recommendation (from simulated outcomes, not a forecast)" }),
      kv([
        ["Option", val(r, "option")], ["Channel", val(r, "channel")], ["Audience", val(r, "audience")],
        ["Offer", val(r, "offer")],
        ["Budget", el("span", null, [val(r, "currency"), " ", val(r, "budget_total", mk), " over ",
                                      val(r, "days", mk), " days (", val(r, "budget_daily", mk), " a day)"])],
        ["MQLs P10 / P50 / P90", el("span", null, [val(r, "mql_p10", mk), " / ", val(r, "mql_p50", mk), " / ", val(r, "mql_p90", mk)])],
        ["Cost per MQL P10 / P50 / P90", el("span", null, [val(r, "cost_per_mql_p10", mk), " / ",
                                                           val(r, "cost_per_mql_p50", mk), " / ", val(r, "cost_per_mql_p90", mk)])],
        ["Target cost per MQL", el("span", null, [val(r, "target_low", mk), "–", val(r, "target_high", mk), " (", val(r, "target_status"), ")"])],
        ["Share of runs under ceiling", val(r, "prob_under_ceiling", mk)],
        ["Conditions", r.conditions ? list(r.conditions) : val(r, "conditions")],
        ["Fallback", val(r, "fallback")],
        ["Learning test", val(r, "learning_test_note")]
      ])
    ]);
  }

  drawing("build-check", ["build_check"], function (D) {
    var b = first(D.build_check);
    var mk = { source: "build_check", row: 0 };
    var out = [el("p", { class: "cl-small" }, ["Errors ", val(b, "errors", mk), " · warnings ", val(b, "warnings", mk),
                                               " · fields marked MISSING ", val(b, "missing", mk),
                                               " · sources ", val(b, "sources", mk), " (undated ", val(b, "sources_undated", mk), ")"])];
    if ((b.issues || []).length) {
      out.push(list(b.issues.map(function (i) { return (i.level === "error" ? "ERROR " : "") + i.where + ": " + i.text; })));
    }
    return out;
  });

  // ---------------------------------------------------------------- steps

  function currentStep(D) {
    var rows = D.step_view || [];
    if (!ui.step && rows.length) ui.step = rows[0].step;
    return rows.filter(function (x) { return x.step === ui.step; })[0];
  }

  var STEP_DRAWS = ["step-select", "step-head", "step-brand", "step-summary", "step-numbers", "step-findings",
                    "step-decisions", "step-gaps", "step-report"];

  dash.draw("step-select", function (sel) {
    var d = runData("step_view");
    var rows = d.status === "ok" ? d.data : [];
    if (!ui.step && rows.length) ui.step = rows[0].step;
    sel.replaceChildren.apply(sel, rows.map(function (x) { return new Option(x.step, x.step); }));
    sel.value = ui.step || "";
    sel.onchange = function () { ui.step = sel.value; redraw(STEP_DRAWS.slice(1)); };
  });

  drawing("step-head", ["step_view"], function (D) {
    var s = currentStep(D);
    if (!s) return document.createTextNode("No step selected.");
    var st = s.state || {};
    return [el("p", null, [el("strong", { text: s.step + ": " }), val(s, "headline")]), kv([
      ["Agent", val(s, "agent")], ["Mode", val(s, "mode")], ["Written", val(s, "written")],
      ["Workflow status", val(st, "status")], ["Output status", val(st, "output")],
      ["Verdict", st.verdict !== undefined ? val(st, "verdict") : el("span", { text: "–" })],
      ["Stale", val(st, "stale")], ["Attempts", val(st, "attempts")], ["Note", val(st, "note")],
      ["Schema", val(s, "schema")],
      ["Built on", s.inputs ? el("span", { text: fmt(s.inputs) || "none" }) : val(s, "inputs")],
      ["Sources", val(s, "sources_count", { source: "step_view", where: { key: s.key } })]
    ])];
  });

  // Brand audit box: the campaign product's positioning and USP (05-brand.json data.products).
  drawing("step-brand", ["step_view"], function (D) {
    var s = currentStep(D);
    if (!s || s.step !== "05-brand" || !s.product_brand) return [];
    var p = s.product_brand;
    var vs = p.vs_competitors && p.vs_competitors.text
      ? el("span", { text: p.vs_competitors.text + " (" + (p.vs_competitors.label || "inferred") + ")" })
      : val(p, "vs_competitors");
    var strength = p.proof_strength
      ? el("span", null, [el("strong", { text: p.proof_strength }), p.proof_note ? " · " + p.proof_note : ""])
      : val(p, "proof_strength");
    return [el("h3", { text: "Product positioning" + (p.name ? ": " + p.name : "") }), kv([
      ["Product", val(p, "product")], ["Positioning", val(p, "positioning")],
      ["USP", p.usp && p.usp_label === "inferred" ? el("span", { text: p.usp + " (inferred)" }) : val(p, "usp")],
      ["Against competitors", vs], ["Proof strength", strength], ["Last checked", val(p, "last_checked")]
    ])];
  });

  drawing("step-summary", ["step_view"], function (D) {
    var s = currentStep(D);
    return s && (s.summary || []).length ? list(s.summary) : el("p", { class: "cl-muted", text: "None." });
  });

  drawing("step-numbers", ["step_view"], function (D) {
    var s = currentStep(D);
    if (!s || !(s.key_numbers || []).length) return el("p", { class: "cl-muted", text: "None." });
    return table("numbers-table", null, [
      { label: "Name", field: "name" }, { label: "Value", field: "value" }, { label: "Unit", field: "unit" },
      { label: "Type", field: "type" }, { label: "Source", field: "source" }
    ], s.key_numbers);
  });

  drawing("step-findings", ["step_view"], function (D) {
    var s = currentStep(D);
    if (!s) return [];
    if ((s.key_findings || []).length) {
      return list(s.key_findings.map(function (f) { return f.id + " (" + f.label + "): " + f.text; }));
    }
    return el("p", null, [val(s, "key_findings")]);
  });

  drawing("step-decisions", ["step_view"], function (D) {
    var s = currentStep(D);
    if (!s || !(s.decisions || []).length) return el("p", { class: "cl-muted", text: "No decisions recorded." });
    return table("decisions-table", null, [
      { label: "ID", field: "id" }, { label: "Decision", field: "decision" }, { label: "Why", field: "why" },
      { label: "Based on", field: "based_on" }, { label: "Alternatives", field: "alternatives" }
    ], s.decisions);
  });

  drawing("step-gaps", ["step_view"], function (D) {
    var s = currentStep(D);
    if (!s) return [];
    var out = [(s.gaps || []).length ? list(s.gaps) : el("p", { class: "cl-muted", text: "None." })];
    if ((s.unresolved_refs || []).length) {
      out.push(el("p", { class: "cl-small", text: "Report cites source IDs not in this step's source list: " +
                                                 s.unresolved_refs.join(", ") }));
    }
    return out;
  });

  drawing("step-report", ["step_view", "reports"], function (D, node) {
    var s = currentStep(D);
    if (!s) return [];
    var rep = D.reports.filter(function (r) { return r.step === s.step; })[0];
    var out = [el("p", { class: "cl-small cl-muted" }, ["File: ", val(s, "report")])];
    if (!rep) { out.push(el("p", { class: "cl-muted", text: "No readable report for this step." })); return out; }
    node.replaceChildren.apply(node, out);
    window.CLMarkdown.render(rep.text, node, document);
    return undefined;
  });

  // ---------------------------------------------------------------- evidence

  dash.draw("ev-step", function (sel) {
    var d = runData("sources");
    var steps = [];
    (d.status === "ok" ? d.data : []).forEach(function (s) { if (steps.indexOf(s.step) === -1) steps.push(s.step); });
    sel.replaceChildren.apply(sel, [new Option("all steps", "")].concat(steps.map(function (s) { return new Option(s, s); })));
    sel.value = ui.evStep;
    sel.onchange = function () { ui.evStep = sel.value; redraw(["evidence-table", "sources-table"]); };
  });

  dash.draw("ev-label", function (sel) {
    var d = runData("evidence");
    var labels = [];
    (d.status === "ok" ? d.data : []).forEach(function (r) { if (labels.indexOf(r.label) === -1) labels.push(r.label); });
    sel.replaceChildren.apply(sel, [new Option("all labels", "")].concat(labels.map(function (l) { return new Option(l, l); })));
    sel.value = ui.evLabel;
    sel.onchange = function () { ui.evLabel = sel.value; redraw(["evidence-table"]); };
  });

  function sourceLink(r) {
    var title = r.title || r.source || r.id || "";
    if (r.url_is_web && /^https?:\/\//i.test(r.url || "")) {
      return el("a", { href: r.url, target: "_blank", rel: "noopener noreferrer", text: title });
    }
    return el("span", { text: title + (r.url ? " (" + r.url + ")" : "") });
  }

  drawing("evidence-table", ["evidence", "run"], function (D) {
    var rows = D.evidence.filter(function (r) {
      return (!ui.evStep || r.step === ui.evStep) && (!ui.evUndated || r.undated) && (!ui.evLabel || r.label === ui.evLabel);
    });
    if (!D.evidence.length) {
      return el("p", { class: "cl-stamp" }, [missingTag("no evidence files"), " ",
        D.run.schema1_run ? "Schema 1 run: no finding IDs or quotes in the JSON files; quotes are only in the reports."
                          : "No evidence rows in this run."]);
    }
    return table("evidence-rows", "evidence", [
      { label: "Step", field: "step" }, { label: "Finding", field: "finding" }, { label: "Claim", field: "claim" },
      { label: "Label", field: "label" }, { label: "Source", field: "title", render: sourceLink },
      { label: "Published", field: "published" }, { label: "Accessed", field: "accessed" },
      { label: "Quote", field: "quote" }, { label: "Speaker", field: "quote_by" },
      { label: "Flags", render: function (r) {
        var f = [];
        if (r.undated) f.push("undated");
        if (r.snippet_unverified) f.push("snippet, unverified");
        if (!r.quote) f.push("no quote");
        return el("span", { text: f.join(", ") });
      } }
    ], rows);
  });

  drawing("sources-table", ["sources"], function (D) {
    var rows = D.sources.filter(function (r) { return (!ui.evStep || r.step === ui.evStep) && (!ui.evUndated || r.undated); });
    return table("sources-rows", "sources", [
      { label: "Step", field: "step" }, { label: "ID", field: "id" },
      { label: "Source", field: "title", render: sourceLink },
      { label: "Published", field: "published" }, { label: "Accessed", field: "accessed" },
      { label: "Flags", render: function (r) { return el("span", { text: r.undated ? "undated" : "" }); } }
    ], rows);
  });

  // ---------------------------------------------------------------- checkpoints

  drawing("checkpoint-list", ["checkpoints"], function (D) {
    var out = [el("p", { class: "cl-small" }, ["Ratings: "].concat(D.checkpoints.map(function (c, i) {
      return el("span", null, [(i ? " · " : "") + "C" + c.n + " ",
                               val(c, "rating", { source: "checkpoints", where: { key: c.key } })]);
    })))];
    D.checkpoints.forEach(function (c) {
      var card = el("article", { class: "cl-card", id: "checkpoint-" + c.n }, [
        el("div", { class: "cl-card-head" }, [el("strong", { text: "Checkpoint " + c.n }),
          el("span", { class: "cl-badge" }, [val(c, "status")]),
          el("span", { class: "cl-muted cl-small", text: "showings " + fmt(c.showing_count) })]),
        kv([["Final decision", val(c, "decision")], ["Final rating", val(c, "rating")], ["Date", val(c, "date")]])
      ]);
      (c.showings || []).forEach(function (s) {
        card.appendChild(el("h4", { text: "Showing " + s.n }));
        card.appendChild(kv([
          ["Shown", val(s, "shown")],
          ["Summary shown", s.summary && s.summary.length ? list(s.summary) : val(s, "summary")],
          ["Files", val(s, "files")],
          ["Options proposed", s.proposed && s.proposed.length ? list(s.proposed.map(function (p) {
            return (p.label || p.id) + (p.recommended ? " (recommended)" : "") +
                   (p.total !== undefined ? " · " + fmt(p.total) : "") + (p.days !== undefined ? " · " + p.days + " days" : "");
          })) : val(s, "proposed")],
          ["Decision", val(s, "decision")], ["Rating", val(s, "rating")], ["Notes", val(s, "notes")],
          ["Answered", val(s, "at")], ["Via", val(s, "via")], ["Outcome", val(s, "outcome")],
          ["Logged to learnings.md", val(s, "logged")]
        ]));
      });
      out.push(card);
    });
    return out;
  });

  // ---------------------------------------------------------------- simulation

  drawing("sim-meta", ["sim_meta"], function (D) {
    var m = first(D.sim_meta);
    var mk = { source: "sim_meta", row: 0 };
    return kv([
      ["Runs", val(m, "runs", mk)], ["Script version", val(m, "script_version")], ["Seed", val(m, "seed", mk)],
      ["Ceiling (cost per MQL)", el("span", null, [val(m, "ceiling_value", mk), " ", val(m, "ceiling_currency"),
                                                   " (", val(m, "ceiling_status"), ")"])],
      ["Input / output", el("span", { text: fmt(m.input) + " → " + fmt(m.output) })],
      ["Pipeline view", val(m, "pipeline_view")]
    ]);
  });

  function triple(prefix, label) {
    return ["p10", "p50", "p90"].map(function (q) {
      return { label: label + " " + q.toUpperCase(), field: prefix + "_" + q, num: true };
    });
  }

  drawing("sim-options", ["sim_options"], function (D) {
    return table("sim-options-rows", "sim_options", [
      { label: "#", field: "number" }, { label: "Option", field: "label" }, { label: "Variant", field: "variant" },
      { label: "Chosen", field: "chosen" }, { label: "Budget", field: "budget", num: true },
      { label: "Days", field: "days", num: true }, { label: "Can stop", field: "can_stop" }]
      .concat(triple("spend", "Spend"), triple("leads", labMetric("leads")), triple("mql", labMetric("MQLs")),
              triple("cost_per_mql", labMetric("cost per MQL")),
              [{ label: "Share under ceiling", field: "prob_under_ceiling", num: true }]), D.sim_options);
  });

  drawing("sim-sensitivity", ["sim_sensitivity"], function (D) {
    if (!D.sim_sensitivity.length) return el("p", null, [missingTag("no numeric sensitivity"), " No numeric sensitivity in this run."]);
    return table("sim-sensitivity-rows", "sim_sensitivity", [
      { label: "Option", field: "option_label" }, { label: "Rank", field: "rank", num: true },
      { label: "Assumption", field: "assumption" }, { label: "Spearman", field: "spearman", num: true },
      { label: "P50 swing", field: "swing_p50", num: true },
      { label: "P50 at low decile", field: "p50_at_low", num: true },
      { label: "P50 at high decile", field: "p50_at_high", num: true }
    ], D.sim_sensitivity);
  });

  drawing("sim-breakeven", ["sim_breakeven"], function (D) {
    if (!D.sim_breakeven.length) return el("p", { class: "cl-muted", text: "None." });
    return table("sim-breakeven-rows", "sim_breakeven", [
      { label: "Option", field: "option_label" }, { label: "Break-even", field: "value", num: true },
      { label: "Planned", field: "planned", num: true },
      { label: "Planned low", field: "planned_low", num: true }, { label: "Planned high", field: "planned_high", num: true },
      { label: "Note", field: "note" }
    ], D.sim_breakeven);
  });

  drawing("sim-sweep", ["sim_sweep"], function (D) {
    if (!D.sim_sweep.length) return el("p", { class: "cl-muted", text: "No sweep in this run." });
    return table("sim-sweep-rows", "sim_sweep", [
      { label: "Option", field: "option_label" }, { label: "Variant", field: "variant" },
      { label: "Lead-to-MQL", field: "lead_to_mql", num: true },
      { label: "P50 cost per MQL", field: "cost_per_mql_p50", num: true }
    ], D.sim_sweep);
  });

  drawing("sim-triggers", ["sim_meta"], function (D) {
    var t = first(D.sim_meta).triggers || [];
    return t.length ? list(t.map(function (x) { return "If " + x["if"] + " → " + x.then; }))
                    : el("p", { class: "cl-muted", text: "None." });
  });

  drawing("sim-downside", ["sim_meta"], function (D) {
    var m = first(D.sim_meta);
    return m.downside ? list(Object.keys(m.downside).map(function (k) { return k + ": " + fmt(m.downside[k]); }))
                      : val(m, "downside");
  });

  drawing("sim-ab", ["sim_meta"], function (D) {
    return el("p", { text: fmt(first(D.sim_meta).ab_callable) });
  });

  // ---------------------------------------------------------------- front page (briefing)
  //
  // dashboard/mockups/c-briefing-v2.html, drawn from the front, rail, front_sens and market_cpm
  // datasets (scripts/build_dashboard.py). Fixed words are in index.html; the drawings here fill
  // only the values. A value the run lacks shows MISSING with its reason, a feature that does not
  // exist yet shows "none". Charts are SVG with a tooltip kept inside the chart box.

  var NS = "http://www.w3.org/2000/svg";
  var SIGN = { EUR: "€", USD: "$", GBP: "£" };
  /* V159: the one money formatter for the page (app.js, v4.js, v7.js): the run's own currency (front.currency),
     € for older runs without one; under 20 keeps one decimal (D5); short: 12.5k. */
  window.clSign = function (cur) { return SIGN[cur] || (cur ? cur + " " : "€"); };
  window.clMoney = function (v, cur, short) {
    if (v === null || v === undefined || v === "" || isNaN(v)) return "—";
    var s = window.clSign(cur);
    if (short && v >= 1000) return s + (v / 1000).toLocaleString("en-US", { maximumFractionDigits: 1 }) + "k";
    return s + (Math.abs(v) < 20 && Math.round(v) !== v ? (Math.round(v * 10) / 10).toFixed(1) : Math.round(v).toLocaleString("en-US"));
  };
  var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var C = { ink: "var(--cl-ink)", muted: "var(--cl-muted)", grid: "var(--cl-grid)", bar: "var(--cl-bar)",
            acc: "var(--cl-accent)", soft: "var(--cl-soft)", band: "var(--cl-band)", panel: "var(--cl-panel)" };

  function money(v, cur) {
    if (v === null || v === undefined || v === "") return "";
    var n = typeof v === "number" ? v.toLocaleString("en-US") : String(v);
    return window.clSign(cur) + n;
  }

  function day(s) {
    var m = /^(\d{4})-(\d{2})-(\d{2})/.exec(String(s || ""));
    return m ? (+m[3]) + " " + MONTHS[+m[2] - 1] + " " + m[1] : fmt(s);
  }

  /* The note for a value the build left out: MISSING with its reason, or "none". */
  var gapWord = "not in this run";  // W2: every run says "not in this run", never MISSING
  function gap(row, field, short) {
    if (row && row.absent && Object.prototype.hasOwnProperty.call(row.absent, field)) {
      return el("span", { class: "cl-none", title: row.absent[field], text: "none" });
    }
    var why = row && row.missing && row.missing[field];
    if (short) return el("span", { class: "cl-miss", title: why || "" }, [el("b", { text: gapWord })]);
    return el("span", { class: "cl-miss" }, [el("b", { text: gapWord }), why ? " " + why.replace(/^MISSING\s*/, "") : ""]);
  }

  function isGap(row, field) {
    var v = row ? row[field] : undefined;
    return v === null || v === undefined || (Array.isArray(v) && !v.length);
  }

  function frontValue(row, field, kind) {
    if (isGap(row, field)) return gap(row, field);
    var v = row[field];
    if (kind === "money") return document.createTextNode(money(v, row.currency));
    if (kind === "int") return document.createTextNode(typeof v === "number" ? v.toLocaleString("en-US") : fmt(v));
    if (kind === "date") return document.createTextNode(day(v));
    if (kind === "join") return document.createTextNode(Array.isArray(v) ? v.join(", ") : fmt(v));
    return document.createTextNode(fmt(v));
  }

  function frontRow(D) { return first(D.front); }
  function railRow(D, key) { return (D.rail || []).filter(function (r) { return r.key === key; })[0] || {}; }
  function railFile(D, file) { return (D.rail || []).filter(function (r) { return r.lab === file; })[0] || {}; }

  drawing("fv", ["front"], function (D, node) {
    // the mark points at this run's row of the shared dataset
    var all = dash.data("front"), r = curRun(), i = (all.data || []).findIndex(function (x) { return String(x.cl_run == null ? firstRun() : x.cl_run) === r; });
    if (node.hasAttribute("data-row") && i >= 0) node.setAttribute("data-row", String(i));
    return frontValue(frontRow(D), node.getAttribute("data-field"), node.getAttribute("data-fmt"));
  });

  /* Sentences the data picks between: shown or hidden before the drawings run. */
  dash.onData(function () {
    var d = runData("front");
    if (d.status !== "ok") return;
    var f = normalise(d.data)[0] || {};
    gapWord = "not in this run";
    document.querySelectorAll("[data-goal]").forEach(function (n) { n.hidden = (n.getAttribute("data-goal") === "awareness") !== (f.goal === "awareness"); });
    document.querySelectorAll("[data-floor]").forEach(function (n) {
      n.hidden = f.below_floor === null || f.below_floor === undefined ||
                 (n.getAttribute("data-floor") === "below") !== !!f.below_floor;
    });
    var noFallback = f.absent && Object.prototype.hasOwnProperty.call(f.absent, "fallback");
    document.querySelectorAll("[data-fallback]").forEach(function (n) {
      n.hidden = (n.getAttribute("data-fallback") === "none") !== !!noFallback;
    });
    document.querySelectorAll("[data-schema]").forEach(function (n) {
      n.hidden = !f.schema_note;
    });
    document.querySelectorAll("[data-partial]").forEach(function (n) {
      n.hidden = (n.getAttribute("data-partial") === "none") !== (f.partial_count === 0);
    });
  });

  // Rail
  function stepOf(node) {
    var s = node.closest("[data-step]");
    return s ? s.getAttribute("data-step") : null;
  }

  function decided(r, node) {
    var b = el("b", { text: fmt(r.decided_by) + (r.rating !== null && r.rating !== undefined ? " " + r.rating + "/5" : "") });
    var tail = isGap(r, "decision") ? [" · ", gap(r, "decision", true)] : [" · " + fmt(r.decision)];
    return [b].concat(tail);
  }

  /* The rail's steps: one button per rail row (the lab map's steps), with the Found / Suggest /
     Decided lines drawn below. Rebuilt only when the steps change, so a selected step stays selected. */
  function escHtml(t) { return String(t == null ? "" : t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  drawing("rail-steps", ["rail", "lab", "checkpoints"], function (D, node) {
    var rail = D.rail || [], cps = (labRow(D).checkpoints) || [], cpRows = normalise(D.checkpoints || []);
    if (!cps.length || !D.checkpoints) return;  // drawn once, with the checkpoint rows, so the rail never shifts
    var sig = JSON.stringify(rail.map(function (r) { return [r.key, r.name]; })) + cpRows.length;
    // mock-up: thin rows for Setup and the four checkpoints, each after the last step it decides
    var cpRow = function (n, label, ans) {
      return '      <button type="button" class="cl-cp-row" data-cp="' + n + '"><span class="cl-cp-mark">' + (n ? n : "0") + '</span><span class="cl-cp-l">' + escHtml(label) + '</span>' +
             (ans ? '<span class="cl-cp-a">' + escHtml(ans) + '</span>' : '') + '</button>\n';
    };
    var after = {};
    rail.forEach(function (r, i) { var m = /Checkpoint (\d)/.exec(r.decided_by || ""); if (m) after[m[1]] = i; });
    if (node.getAttribute("data-sig") !== sig) {
    node.innerHTML = cpRow(0, "Setup", "") + rail.map(function (r, i) {
      var k = escHtml(r.key), line = function (cls, label, field) {
        return '          <span class="' + cls + '"><i>' + label + '</i><span class="cl-rail-v" data-source="rail" data-field="' + field +
               '" data-where="key=' + k + '">—</span></span>\n';
      };
      return '      <button type="button" class="cl-step" id="rail-' + k + '" data-step="' + k + '">\n' +
             '        <span class="cl-dot"></span>\n' +
             '        <span class="cl-step-body"><span class="cl-step-name">' + escHtml(r.name) + '</span>\n' +
             line("cl-ln", "Found", "found") + line("cl-ln", "Suggest", "suggest") +
             '        </span>\n      </button>\n' +
             Object.keys(after).filter(function (n) { return after[n] === i; }).map(function (n) {
               var c = cps.filter(function (x) { return String(x.n) === n; })[0] || {}, row = cpRows.filter(function (x) { return String(x.n) === n; })[0] || {};
               return cpRow(+n, "Checkpoint " + n + " · " + (c.short || ""), (row.final || {}).decision || "");
             }).join("");
    }).join("");
      node.setAttribute("data-sig", sig);
    }
    // Found and Suggest are drawn here, in this drawing (the live dashboard draws no slot another drawing adds)
    node.querySelectorAll(".cl-rail-v").forEach(function (v) {
      var r = railRow(D, stepOf(v)), f = v.getAttribute("data-field");
      v.replaceChildren(isGap(r, f) ? gap(r, f, true) : document.createTextNode(fmt(r[f])));
    });
  });
  drawing("d-name", ["rail", "lab"], function (D) {
    var g = ui.copyGroup && ((railRow(D, ui.rail).groups || []).filter(function (x) { return x.key === ui.copyGroup; })[0] || {}).label;
    return document.createTextNode(g || fmt(railRow(D, ui.rail).name));
  });
  drawing("d-results", ["rail"], function (D) {  // Key results: 3-5 plain lines (built in build_dashboard.py)
    var r = railRow(D, ui.rail);
    return (r.key_results || r.results || []).map(function (t) { return el("li", { text: pf(t) }); });
  });
  /* Full detail: everything the lab shows for the step's files, in folds that open in place (closed). */
  /* The lab's own tables, drawn into a fold of the step whose file they come from (the lab is gone). */
  var FOLD_DRAWS = {
    "02-content": [["Competitor table", "competitor-table"]],
    "08-simulation": [["Simulation settings", "sim-meta"], ["Options and variants", "sim-options"], ["Sensitivity", "sim-sensitivity"],
                      ["Sweep by lead-to-MQL rate", "sim-sweep"], ["Break-even", "sim-breakeven"], ["Downside run", "sim-downside"],
                      ["Trigger points", "sim-triggers"], ["A/B test", "sim-ab"]],
    "10-recommendation": [["Run facts", "run-facts"], ["Steps and statuses", "cards"], ["Story", "story-cards"], ["Build check", "build-check"]]
  };
  drawing("d-folds", ["rail", "step_view", "findings", "sources", "reports", "evidence", "checkpoints"], function (D) {
    if (ui.copyGroup) return [];
    var r = railRow(D, ui.rail), steps = (r.files || []).map(function (f) { return f.step; }).concat(r.extra_steps || []), out = [];
    var fold = function (title, n, body) {
      var b = el("div", { class: "d-fold-b", hidden: "" }), h = el("button", { type: "button", class: "d-fold-h", "aria-expanded": "false" },
        [el("span", { class: "tag", text: title + (n != null ? " · " + n : "") }), el("span", { class: "d-chev", "aria-hidden": "true" })]);
      [].concat(body).forEach(function (x) { b.appendChild(x); });
      h.onclick = function () {
        var on = h.getAttribute("aria-expanded") !== "true"; h.setAttribute("aria-expanded", on); b.hidden = !on;
        if (on) b.querySelectorAll("[data-draw]").forEach(function (n) { dash.draw(n.getAttribute("data-draw")); });  // drawn once visible
      };
      out.push(el("div", { class: "d-ad d-fold" }, [h, b]));
    };
    steps.forEach(function (st) {
      var v = (D.step_view || []).filter(function (x) { return x.step === st; })[0];
      if (!v) return;
      // the pop-up's own step needs no suffix; an attached one is named in plain words ("inputs-merge" -> "Inputs merge")
      var nm = st.replace(/^\d+[a-z]?-/, "").replace(/-/g, " "), who = st === steps[0] ? "" : " · " + nm.charAt(0).toUpperCase() + nm.slice(1);
      var sum = [v.headline].concat(v.summary || []).filter(Boolean);
      if (sum.length) fold("Summary" + who, sum.length, plist(sum));
      if ((v.key_numbers || []).length) fold("Key numbers" + who, v.key_numbers.length, table("d-numbers-" + st, null, [
        { label: "Name", field: "name" }, { label: "Value", field: "value" }, { label: "Unit", field: "unit" },
        { label: "Type", field: "type" }, { label: "Source", field: "source" }], v.key_numbers));
      var fs = (D.findings || []).filter(function (x) { return x.step === st; });
      if (fs.length) fold("Findings" + who, fs.length, el("ul", null, fs.map(function (x) {
        var ev = (D.evidence || []).filter(function (e) { return e.step === st && e.finding === x.id && e.quote; });
        return el("li", null, [people(x.text)].concat(ev.map(function (e) {
          return el("div", { class: "d-quote" }, ["“" + e.quote + "”" + (e.quote_by ? " (" + e.quote_by + ")" : "") + " · " + (e.title || e.source || "") +
            (e.published || e.accessed ? ", " + (e.published || e.accessed) : "") + (e.snippet_unverified ? ", snippet, unverified" : "")]); })));
      })));
      if ((v.decisions || []).length) fold("Decisions" + who, v.decisions.length, plist(v.decisions.map(function (x) {
        return x.decision + (x.why ? " Why: " + x.why : ""); })));
      var src = (D.sources || []).filter(function (x) { return x.step === st; });
      if (src.length) fold("Sources" + who, src.length, el("ul", { class: "d-list" }, src.map(function (x) {
        var t = (x.title || x.url || "") + (x.published || x.accessed ? " (" + (x.published || x.accessed) + ")" : "");
        return el("li", null, [x.url && x.url_is_web ? el("a", { href: x.url, target: "_blank", rel: "noopener", text: t }) : t]);
      })));
      (FOLD_DRAWS[st] || []).forEach(function (fd) {
        fold(fd[0], null, el("div", { "data-draw": fd[1] }));
      });
      var rep = (D.reports || []).filter(function (x) { return x.step === st; })[0];
      if (rep) { var box = el("div", { class: "d-fold-rep" }); window.CLMarkdown.render(rep.text, box, document); fold("Full report" + who, null, box); }
    });
    var cp = /^Checkpoint (\d+)/.exec(r.decided_by || "");
    var c = cp && (D.checkpoints || []).filter(function (x) { return String(x.n) === cp[1]; })[0];
    if (c) fold(r.decided_by, (c.showings || []).length, (c.showings || []).map(function (s) {
      return el("div", { class: "d-show" }, [el("p", { class: "d-label", text: "Showing " + s.n + (s.shown ? " · " + s.shown : "") }), list([
        "Decision: " + (s.decision || "–") + (s.rating !== null && s.rating !== undefined ? " (rated " + s.rating + " of 5)" : ""),
        "Notes: " + (s.notes || "none"), "Outcome: " + (s.outcome || "–")].concat((s.summary || []).map(function (x) { return "Shown: " + x; }))
        .concat((s.proposed || []).map(function (p) { return "Option: " + (p.label || p.id) + (p.recommended ? " (recommended)" : ""); })))]); }));
    return out;
  });
  function labRow(D) { return first(D.lab); }
  drawing("chart-title", ["lab"], function (D, node) {
    return document.createTextNode(fmt((labRow(D).charts || {})[node.getAttribute("data-chart-key")]));
  });
  drawing("arch", ["lab"], function (D, node) {
    var L = labRow(D), s = L.arch_svg || "", t = L.arch_text || {}, cols = L.arch_cols || [];
    if (node.getAttribute("data-sig") === String(s.length)) return;
    node.setAttribute("data-sig", String(s.length));
    // V10: the whole picture on a wide screen; on a narrow one its head and foot as text and its columns stacked
    var e = function (v) { return String(v == null ? "" : v).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
    var details = '<details class="arch-details"><summary>Details</summary><p>' + e(t.models) + '</p><p>' + e(t.time_label) + ' <b>' + e(t.time_value) + '</b></p><p class="arch-src">' + e(t.source) + '</p></details>';  // V14
    node.innerHTML = '<div class="arch-wide">' + s + '</div>' +  // the SVGs are built and escaped by scripts/lab_map.py
      '<div class="arch-narrow"><h3 class="cl-pop-t">' + e(t.title) + '</h3>' +
      '<div class="arch-line arch-setup" data-cp="0" role="button" tabindex="0"><b>' + e(t.setup) + '</b><em>' + e(t.you_decide) + '</em><span>' + e(t.setup_line) + '</span></div>' +
      cols.map(function (c) { return '<div class="arch-col">' + c + '</div>'; }).join("") + '</div>' + details;
    // V164: over (or focused on) any box, its category stays, the rest fades and the category's name shows top right; nothing moves
    var wide = node.querySelector(".arch-wide svg");
    if (!wide) return;
    var veils = [].slice.call(wide.querySelectorAll(".cat-veil")), label = wide.querySelector(".cat-label"), cur = null;
    var set = function (v) {
      var c = v ? v.getAttribute("data-cat") : null;
      if (c === cur) return;
      cur = c;
      veils.forEach(function (x) { x.setAttribute("opacity", c && x.getAttribute("data-cat") !== c ? ".62" : "0"); });
      if (label) { label.textContent = v ? v.getAttribute("data-name") : ""; label.setAttribute("opacity", v ? "1" : "0"); }
    };
    var at = function (px, py) {
      return veils.filter(function (x) { var r = x.getBoundingClientRect(); return px >= r.left && px <= r.right && py >= r.top && py <= r.bottom; })[0] || null;
    };
    wide.addEventListener("mousemove", function (ev) { set(at(ev.clientX, ev.clientY)); });
    wide.addEventListener("mouseleave", function () { set(null); });
    wide.addEventListener("focusin", function (ev) { var r = ev.target.getBoundingClientRect(); set(at(r.left + r.width / 2, r.top + r.height / 2)); });
    wide.addEventListener("focusout", function () { set(null); });
  });
  drawing("run-options", ["lab"], function (D, node) {
    var runs = labRow(D).runs || [], r = curRun();
    node.replaceChildren.apply(node, runs.map(function (x) { return el("option", { value: x.n, text: x.short_name }); }));
    node.value = r;
  });

  drawing("rail-found", ["rail"], function (D, node) {
    var r = railRow(D, stepOf(node));
    return isGap(r, "found") ? gap(r, "found", true) : document.createTextNode(fmt(r.found));
  });
  drawing("rail-suggest", ["rail"], function (D, node) {
    var r = railRow(D, stepOf(node));
    return isGap(r, "suggest") ? gap(r, "suggest", true) : document.createTextNode(fmt(r.suggest));
  });
  drawing("rail-decided", ["rail"], function (D, node) { return decided(railRow(D, stepOf(node)), node); });

  drawing("confirm-list", ["front"], function (D) {
    var f = frontRow(D);
    if (isGap(f, "confirm")) return el("li", null, [gap(f, "confirm")]);
    return f.confirm.map(function (c) { return el("li", { text: fmt(c) }); });
  });

  /* FAQ box under the final recommendation: the faq dataset, one row per answer line, grouped by
     question in the build's order. Each line is marked on its row; its title names the run files it
     was built from. */
  drawing("faq-list", ["faq"], function (D) {
    var groups = [], byQ = {};
    D.faq.forEach(function (r) {
      if (!byQ[r.q]) { byQ[r.q] = { question: r.question, rows: [] }; groups.push(byQ[r.q]); }
      byQ[r.q].rows.push(r);
    });
    if (!groups.length) return el("p", null, [gap({ missing: { text: "no faq dataset" } }, "text")]);
    return groups.map(function (g) {
      return el("div", { class: "cl-faq-q" }, [
        el("h3", { text: g.question }),
        el("ul", null, g.rows.map(function (r) {
          if (isGap(r, "text")) return el("li", null, [gap(r, "text")]);
          return el("li", { text: fmt(r.text), "data-source": "faq", "data-field": "text",
                            "data-where": where({ key: r.key }),
                            title: (r.from || []).length ? "From: " + r.from.join("; ") : null });
        }))
      ]);
    });
  });

  // Charts: small SVG helpers, sized from the box, with a tooltip inside the box.
  function svgIn(host, w, h, label) {
    var s = document.createElementNS(NS, "svg");
    s.setAttribute("width", w); s.setAttribute("height", h); s.setAttribute("viewBox", "0 0 " + w + " " + h);
    s.setAttribute("role", "img"); s.setAttribute("aria-label", label);
    host.replaceChildren(s);
    return s;
  }
  function add(s, tag, a, text) {
    var e = document.createElementNS(NS, tag);
    Object.keys(a).forEach(function (k) {
      if (k === "fill" || k === "stroke") e.style[k] = a[k]; else e.setAttribute(k, a[k]);
    });
    if (text !== undefined && text !== null) e.textContent = String(text);
    s.appendChild(e);
    return e;
  }
  function tip(host, mark, text) {
    function at(ev) {
      var t = host.querySelector(".cl-tip");
      if (!t) { t = el("div", { class: "cl-tip", role: "tooltip" }); host.appendChild(t); }
      t.textContent = text;
      var box = host.getBoundingClientRect();
      var x = (ev.touches ? ev.touches[0].clientX : ev.clientX) - box.left, y = (ev.touches ? ev.touches[0].clientY : ev.clientY) - box.top;
      t.style.left = Math.max(0, Math.min(x + 10, box.width - t.offsetWidth)) + "px";
      t.style.top = Math.max(0, y - 34) + "px";
    }
    mark.addEventListener("mousemove", at);
    mark.addEventListener("touchstart", at, { passive: true });
    mark.addEventListener("mouseleave", function () { var t = host.querySelector(".cl-tip"); if (t) t.remove(); });
    mark.style.cursor = "default";
  }
  function niceStep(max, n) {
    var raw = max / (n || 5), p = Math.pow(10, Math.floor(Math.log10(raw || 1))), m = raw / p;
    return (m > 5 ? 10 : m > 2 ? 5 : m > 1 ? 2 : 1) * p;
  }
  function ticks(max, n) {
    var st = niceStep(max, n), out = [];
    for (var t = 0; t <= max + 1e-9; t += st) out.push(Math.round(t * 1000) / 1000);
    return out;
  }
  function failed(host, id) { host.replaceChildren(el("span", { class: "cl-miss" }, [el("b", { text: "Not in this run:" }), " no data for this chart (" + id + ")"])); }

  /* Range bar under a KPI: P10–P90, P50 tick, optional band and limit line. */
  function rangeBar(node, o) {
    var w = node.clientWidth || 160, x = function (v) { return 2 + (w - 4) * Math.min(v, o.max) / o.max; };
    node.setAttribute("viewBox", "0 0 " + w + " 22");
    node.replaceChildren();
    if (o.band) add(node, "rect", { x: x(o.band[0]), y: 4, width: Math.max(0, x(o.band[1]) - x(o.band[0])), height: 14, fill: C.band });
    add(node, "rect", { x: 2, y: 10, width: w - 4, height: 2, fill: C.grid });
    add(node, "rect", { x: x(o.lo), y: 8, width: Math.max(2, x(o.hi) - x(o.lo)), height: 6, rx: 3, fill: C.soft });
    add(node, "rect", { x: x(o.mid) - 1.5, y: 4, width: 3, height: 14, fill: C.acc });
    if (o.limit !== null && o.limit !== undefined) add(node, "line", { x1: x(o.limit), x2: x(o.limit), y1: 2, y2: 20, stroke: C.ink, "stroke-width": 1, "stroke-dasharray": "2 2" });
  }

  drawing("rb-mql", ["front"], function (D, node) {
    var f = frontRow(D);
    if (f.mql_p50 === null || f.mql_p50 === undefined) { node.replaceChildren(); return undefined; }
    rangeBar(node, { lo: f.mql_p10, mid: f.mql_p50, hi: f.mql_p90, max: Math.max(f.mql_p90 || 0, f.mql_floor || 0) * 1.12 || 1, limit: f.mql_floor });
    return undefined;
  });
  drawing("rb-cpm", ["front"], function (D, node) {
    var f = frontRow(D);
    if (f.cost_per_mql_p50 === null || f.cost_per_mql_p50 === undefined) { node.replaceChildren(); return undefined; }
    rangeBar(node, { lo: f.cost_per_mql_p10, mid: f.cost_per_mql_p50, hi: f.cost_per_mql_p90, max: (f.range_max || f.cost_per_mql_p90) * 1.05,
                     band: f.target_low !== null && f.target_high !== null ? [f.target_low, f.target_high] : null, limit: f.ceiling_value });
    return undefined;
  });

  /* Cost per MQL by option, with the target band and the ceiling line.
     Each option's full name sits on its own line(s) above its bar and wraps instead of being cut off.
     P50 is written at the right end of the bar line. The target band, grid and dashed ceiling line
     are drawn only next to the bars, so they never cross an option name. */
  function optionsChart(host, D) {
    var f = frontRow(D), cur = f.currency;
    var d = (D.sim_options || []).filter(function (o) { return o.variant === "main" && o.cost_per_mql_p50 !== null; });
    if (!d.length) return failed(host, "sim_options");
    var w = host.clientWidth || 420, top = 22, lh = 15, barGap = 18, rowGap = 12, valW = 74;
    var max = (f.range_max || Math.max.apply(null, d.map(function (o) { return o.cost_per_mql_p90 || o.cost_per_mql_p50; }))) * 1.04;
    var x = function (v) { return 6 + (w - valW - 14) * v / max; };
    var s = svgIn(host, w, 100, "Cost per MQL range per option against the target");
    var under = add(s, "g", {}), over = add(s, "g", {});
    /* Word-wrap a name into lines that fit the full width (measured when the browser can, else estimated). */
    function wrap(text, on) {
      var probe = add(over, "text", { x: 0, y: -100, "font-size": 12, "font-weight": on ? 600 : 400 }, "");
      var fits = function (str) {
        probe.textContent = str;
        var len = probe.getComputedTextLength ? probe.getComputedTextLength() : 0;
        return len ? len <= w - 4 : str.length * 6.6 <= w - 4;
      };
      var words = String(text).split(/\s+/), lines = [], cur = "";
      words.forEach(function (wd) {
        var tryLine = cur ? cur + " " + wd : wd;
        if (!cur || fits(tryLine)) cur = tryLine; else { lines.push(cur); cur = wd; }
      });
      if (cur) lines.push(cur);
      over.removeChild(probe);
      return lines;
    }
    var y0 = top, rows = [];
    d.forEach(function (o) {
      var on = o.chosen === true || o.chosen === "true";
      var lines = wrap(o.label + (on ? " (chosen)" : ""), on);
      rows.push({ o: o, on: on, lines: lines, y0: y0, y: y0 + lines.length * lh + barGap / 2 + 2 });
      y0 += lines.length * lh + barGap + rowGap;
    });
    var h = y0 - rowGap + 22;
    s.setAttribute("height", h); s.setAttribute("viewBox", "0 0 " + w + " " + h);
    var tk = ticks(max, 5);
    rows.forEach(function (r) {
      var b0 = r.y - barGap / 2, b1 = r.y + barGap / 2;
      if (f.target_low !== null && f.target_high !== null) add(under, "rect", { x: x(f.target_low), y: b0, width: x(f.target_high) - x(f.target_low), height: barGap, fill: C.band });
      tk.forEach(function (t) { add(under, "line", { x1: x(t), x2: x(t), y1: b0, y2: b1, stroke: C.grid }); });
      if (f.ceiling_value !== null && f.ceiling_value !== undefined) {
        add(under, "line", { x1: x(f.ceiling_value), x2: x(f.ceiling_value), y1: b0 - 2, y2: b1 + 2, stroke: C.ink, "stroke-width": 1.2, "stroke-dasharray": "3 3" });
      }
    });
    tk.forEach(function (t) { add(under, "text", { x: x(t), y: h - 4, "text-anchor": "middle", fill: C.muted, "font-size": 10.5 }, money(t, cur)); });
    if (f.ceiling_value !== null && f.ceiling_value !== undefined) {
      var cx = x(f.ceiling_value), right = cx > w * 0.7;
      add(over, "text", { x: right ? cx - 5 : cx + 5, y: 12, "text-anchor": right ? "end" : "start", fill: C.ink, "font-size": 10.5, "font-weight": 600 }, money(f.ceiling_value, cur) + " ceiling");
    }
    rows.forEach(function (r) {
      var o = r.o, on = r.on;
      r.lines.forEach(function (ln, k) {
        add(over, "text", { x: 0, y: r.y0 + 11 + k * lh, fill: on ? C.ink : C.muted, "font-size": 12, "font-weight": on ? 600 : 400 }, ln);
      });
      add(over, "text", { x: w - 2, y: r.y + 4, "text-anchor": "end", fill: on ? C.ink : C.muted, "font-size": 11, "font-weight": 600 }, "P50 " + money(o.cost_per_mql_p50, cur));
      add(over, "rect", { x: x(o.cost_per_mql_p10), y: r.y - 2, width: Math.max(2, x(o.cost_per_mql_p90) - x(o.cost_per_mql_p10)), height: 4, rx: 2, fill: on ? C.soft : C.bar });
      var c = add(over, "circle", { cx: x(o.cost_per_mql_p50), cy: r.y, r: 6, fill: on ? C.acc : C.muted, stroke: C.panel, "stroke-width": 2 });
      tip(host, c, o.label + ": P10 " + money(o.cost_per_mql_p10, cur) + ", P50 " + money(o.cost_per_mql_p50, cur) + ", P90 " + money(o.cost_per_mql_p90, cur) +
          (o.prob_under_ceiling !== null ? "; " + Math.round(100 * o.prob_under_ceiling) + "% of runs under the ceiling" : ""));
    });
  }

  /* Horizontal bars (sensitivity, competitor scores). */
  function bars(host, rows, o) {
    if (!rows.length) return failed(host, o.id);
    var w = host.clientWidth || 420, lw = Math.min(o.lw || 140, w * 0.4), rh = o.rh || 34;
    // a label wider than its column goes above its bar (full-size text; only the bars get shorter)
    var probe = svgIn(host, w, 20, ""), fit = rows.every(function (r) {
      var t = add(probe, "text", { "font-size": 12 }, r.label), n = t.getComputedTextLength ? t.getComputedTextLength() : String(r.label).length * 6.5;
      return n <= lw - 8;
    });
    if (!fit) { lw = 0; rh += 14; }
    var h = rows.length * rh + 4;
    var max = Math.max.apply(null, rows.map(function (r) { return r.value; })) * 1.05 || 1;
    var x = function (v) { return Math.max(0, (w - lw - 64) * v / max); }, s = svgIn(host, w, h, o.label);
    rows.forEach(function (r, i) {
      var y = i * rh + rh / 2 + (fit ? 0 : 7);
      add(s, "text", fit ? { x: 0, y: r.sub ? y : y + 4, fill: C.ink, "font-size": 12 } : { x: 0, y: y - 9, fill: C.ink, "font-size": 12 }, r.label);
      if (r.sub) add(s, "text", { x: 0, y: y + 13, fill: C.muted, "font-size": 10.5 }, r.sub);
      var b = add(s, "rect", { x: lw, y: y - 4, width: Math.max(2, x(r.value)), height: 8, rx: 4, fill: i === 0 ? C.acc : C.bar });
      tip(host, b, r.label + (r.sub ? " (" + r.sub + ")" : "") + ": " + r.text);
      add(s, "text", { x: lw + x(r.value) + 6, y: y + 4, fill: C.ink, "font-size": 11.5, "font-weight": 600 }, r.text);
    });
  }

  drawing("chart-options", ["sim_options", "front"], function (D, node) { optionsChart(node, D); return undefined; });
  drawing("d-chart-options", ["sim_options", "front"], function (D, node) { optionsChart(node, D); return undefined; });

  drawing("chart-sens", ["front_sens", "front"], function (D, node) {
    var f = frontRow(D);
    if (!D.front_sens.length) { node.replaceChildren(gap(f, "sensitivity")); return undefined; }
    bars(node, D.front_sens.map(function (r) {
      return { label: r.label, sub: (r.option_label || r.option) + (r.role === "fallback" ? " (fallback)" : ""), value: r.swing,
               text: "±" + money(r.swing, r.unit) };
    }), { lw: 150, rh: 38, id: "front_sens", label: "Top assumptions by swing in P50 cost per MQL" });
    return undefined;
  });

  drawing("d-chart-competitors", ["competitors"], function (D, node) {
    var rows = D.competitors.filter(function (c) { return c.score !== null && c.score !== undefined; })
      .sort(function (a, b) { return b.score - a.score; });
    bars(node, rows.map(function (c) { return { label: c.name, value: +c.score, text: (+c.score).toFixed(1) }; }),
         { lw: 150, rh: 24, id: "competitors", label: "Competitor activity score (proxy)" });
    return undefined;
  });

  drawing("d-chart-market", ["market_cpm", "front"], function (D, node) {
    var f = frontRow(D), d = D.market_cpm;
    if (!d.length) return failed(node, "market_cpm");
    var w = node.clientWidth || 600, lw = Math.min(200, w * 0.4), top = 24, rh = 34, h = top + d.length * rh + 20;
    var max = Math.max.apply(null, d.map(function (r) { return r.high; })) * 1.12;
    var x = function (v) { return lw + (w - lw - 16) * v / max; }, s = svgIn(node, w, h, "Cost per MQL by channel from market research");
    if (f.target_low !== null && f.target_high !== null) {
      add(s, "rect", { x: x(f.target_low), y: top - 6, width: x(f.target_high) - x(f.target_low), height: d.length * rh + 6, fill: C.band });
      add(s, "text", { x: x((f.target_low + f.target_high) / 2), y: 12, "text-anchor": "middle", fill: C.muted, "font-size": 10.5 },
          "target " + money(f.target_low, f.currency) + "–" + f.target_high.toLocaleString("en-US") + " (" + f.currency + ")");
    }
    ticks(max, 4).forEach(function (t) { add(s, "text", { x: x(t), y: h - 4, "text-anchor": "middle", fill: C.muted, "font-size": 10.5 }, t.toLocaleString("en-US")); });
    d.forEach(function (r, i) {
      var y = top + i * rh + rh / 2, home = r.currency === f.currency;
      var lab = add(s, "text", { x: 0, y: y, fill: C.ink, "font-size": 12 }, r.channel);
      var full = String(r.channel || "");
      while (lab.getComputedTextLength && lab.getComputedTextLength() > lw - 8 && full.length > 4) { full = full.slice(0, -2); lab.textContent = full + "…"; }
      add(s, "text", { x: 0, y: y + 13, fill: C.muted, "font-size": 10.5 }, [r.region, r.basis].filter(Boolean).join(", "));
      var b = add(s, "rect", { x: x(r.low), y: y - 4, width: Math.max(3, x(r.high) - x(r.low)), height: 8, rx: 4, fill: home ? C.acc : C.bar });
      tip(node, b, r.channel + ": " + money(r.low, r.currency) + "–" + r.high.toLocaleString("en-US") + " per MQL (" + [r.region, r.basis, r.date].filter(Boolean).join(", ") + ")");
      add(s, "text", { x: x(r.high) + 6, y: y + 4, fill: C.ink, "font-size": 11 }, money(r.low, r.currency) + "–" + r.high.toLocaleString("en-US"));
    });
    return undefined;
  });

  drawing("d-chart-floor", ["front"], function (D, node) {
    var f = frontRow(D);
    if (f.mql_p50 === null || f.mql_floor === null) { node.replaceChildren(gap(f, f.mql_p50 === null ? "mql_p50" : "mql_floor")); return undefined; }
    var w = node.clientWidth || 600, h = 64, max = Math.max(f.mql_p90, f.mql_floor) * 1.15;
    var x = function (v) { return 10 + (w - 30) * v / max; }, s = svgIn(node, w, h, "MQL range against the floor");
    add(s, "rect", { x: x(0), y: 26, width: x(max) - x(0), height: 2, fill: C.grid });
    var r = add(s, "rect", { x: x(f.mql_p10), y: 23, width: Math.max(3, x(f.mql_p90) - x(f.mql_p10)), height: 8, rx: 4, fill: C.soft });
    tip(node, r, "MQLs P10 " + f.mql_p10 + ", P50 " + f.mql_p50 + ", P90 " + f.mql_p90);
    add(s, "rect", { x: x(f.mql_p50) - 1.5, y: 17, width: 3, height: 20, fill: C.acc });
    add(s, "text", { x: x(f.mql_p50), y: 12, "text-anchor": "middle", fill: C.ink, "font-size": 11, "font-weight": 600 }, f.mql_p50 + " MQLs at P50");
    add(s, "line", { x1: x(f.mql_floor), x2: x(f.mql_floor), y1: 14, y2: 40, stroke: C.ink, "stroke-dasharray": "3 3" });
    add(s, "text", { x: x(f.mql_floor), y: 50, "text-anchor": "middle", fill: C.ink, "font-size": 11 }, f.mql_floor + "-MQL floor");
    ticks(max, 6).forEach(function (t) { add(s, "text", { x: x(t), y: 62, "text-anchor": "middle", fill: C.muted, "font-size": 10.5 }, t); });
    return undefined;
  });

  drawing("d-chart-sweep", ["sim_sweep", "sim_breakeven", "front"], function (D, node) {
    var f = frontRow(D), cur = f.currency;
    var d = D.sim_sweep.filter(function (r) { return r.option === f.option_id; });
    var main = d.filter(function (r) { return r.variant === "main"; });
    d = (main.length ? main : d).sort(function (a, b) { return a.lead_to_mql - b.lead_to_mql; });
    if (!d.length) return failed(node, "sim_sweep");
    var be = D.sim_breakeven.filter(function (r) { return r.option === f.option_id; })[0];
    var w = node.clientWidth || 600, h = 160, l = 48, r = 16, t = 16, b = 26;
    var xs = d.map(function (p) { return p.lead_to_mql; }), ys = d.map(function (p) { return p.cost_per_mql_p50; });
    var x0 = Math.min.apply(null, xs), x1 = Math.max.apply(null, xs);
    var yMax = Math.max.apply(null, ys.concat([f.ceiling_value || 0])) * 1.1, yMin = Math.min.apply(null, ys) * 0.8;
    var x = function (v) { return l + (w - l - r) * (v - x0) / ((x1 - x0) || 1); };
    var y = function (v) { return t + (h - t - b) * (1 - (v - yMin) / ((yMax - yMin) || 1)); };
    var s = svgIn(node, w, h, "P50 cost per MQL by lead-to-MQL rate for the chosen option");
    ticks(yMax, 4).filter(function (v) { return v >= yMin; }).forEach(function (v) {
      add(s, "line", { x1: l, x2: w - r, y1: y(v), y2: y(v), stroke: C.grid });
      add(s, "text", { x: l - 6, y: y(v) + 4, "text-anchor": "end", fill: C.muted, "font-size": 10.5 }, money(v, cur));
    });
    if (f.ceiling_value !== null && f.ceiling_value !== undefined) {
      add(s, "line", { x1: l, x2: w - r, y1: y(f.ceiling_value), y2: y(f.ceiling_value), stroke: C.ink, "stroke-dasharray": "3 3" });
      add(s, "text", { x: w - r, y: y(f.ceiling_value) - 5, "text-anchor": "end", fill: C.ink, "font-size": 10.5, "font-weight": 600 }, money(f.ceiling_value, cur) + " ceiling");
    }
    if (be && be.value !== null && be.value >= x0 && be.value <= x1) {
      add(s, "line", { x1: x(be.value), x2: x(be.value), y1: t, y2: h - b, stroke: C.muted, "stroke-dasharray": "2 3" });
      add(s, "text", { x: x(be.value) + 5, y: t + 10, fill: C.muted, "font-size": 10.5 }, "break-even " + Math.round(be.value * 1000) / 10 + "%");
    }
    add(s, "path", { d: d.map(function (p, i) { return (i ? "L" : "M") + x(p.lead_to_mql) + "," + y(p.cost_per_mql_p50); }).join(""), fill: "none", stroke: C.acc, "stroke-width": 2 });
    d.forEach(function (p) {
      var c = add(s, "circle", { cx: x(p.lead_to_mql), cy: y(p.cost_per_mql_p50), r: 4, fill: C.acc });
      tip(node, c, Math.round(p.lead_to_mql * 1000) / 10 + "% lead-to-MQL: P50 " + money(p.cost_per_mql_p50, cur) + " per MQL");
      add(s, "text", { x: x(p.lead_to_mql), y: h - 8, "text-anchor": "middle", fill: C.muted, "font-size": 10.5 }, Math.round(p.lead_to_mql * 1000) / 10 + "%");
    });
    return undefined;
  });

  // Pop-up: one dialog; its drawings read the step the reader opened (ui.rail).
  var DIALOG_DRAWS = ["d-name", "d-visual", "d-results", "d-folds", "chart-title", "d-found", "d-suggest", "d-decided", "d-product", "d-lang", "d-ads", "d-detail", "d-notes",
                      "d-files", "d-chart-competitors", "d-chart-market", "d-chart-options", "d-chart-floor", "d-chart-sweep", "fv", "v7-offer"];  // v7-offer: C3, the content offer in the Copy pop-up

  /* The pop-up's values are marked only once a step is open: mark the rail row it shows. */
  function where0(node) {
    if (!ui.rail) { ["data-source", "data-field", "data-where"].forEach(function (a) { node.removeAttribute(a); }); return; }
    node.setAttribute("data-source", "rail");
    node.setAttribute("data-field", node.getAttribute("data-mark"));
    node.setAttribute("data-where", "key=" + enc(ui.rail));
  }

  drawing("d-found", ["rail"], function (D, node) {
    where0(node); var r = railRow(D, ui.rail);
    return isGap(r, "found") ? gap(r, "found") : document.createTextNode(pf(r.found));
  });
  drawing("d-suggest", ["rail"], function (D, node) {
    where0(node); var r = railRow(D, ui.rail);
    return isGap(r, "suggest") ? gap(r, "suggest") : document.createTextNode(pf(r.suggest));
  });
  drawing("d-decided", ["rail"], function (D, node) {
    where0(node); var r = railRow(D, ui.rail);
    if (/^Checkpoint/.test(r.decided_by || "")) {
      return isGap(r, "decision") ? gap(r, "decision")
        : document.createTextNode(pf(r.decision) + " (" + r.decided_by + (r.rating !== null ? ", rated " + r.rating + " of 5" : "") + ")");
    }
    return [el("b", { text: fmt(r.decided_by) }), " · ", isGap(r, "decision") ? gap(r, "decision") : pf(r.decision)];
  });
  drawing("d-product", ["rail"], function (D, node) {
    var p = railFile(D, "05-brand").product || {}, fld = node.getAttribute("data-field");
    if (p[fld] === null || p[fld] === undefined) return gap({ missing: p.missing }, fld);
    var extra = fld === "usp" && p.usp_label === "inferred" ? " (inferred)" : fld === "proof_strength" && p.proof_note ? ": " + p.proof_note : "";
    return document.createTextNode(fmt(p[fld]) + extra);
  });
  drawing("d-lang", ["rail"], function (D) {
    return langSwitch(railFile(D, "07-copy").languages, LANG_DRAWS);
  });
  drawing("d-ads", ["rail"], function (D) {
    var r = railFile(D, "07-copy");
    if (isGap(r, "ads")) return gap(r, "ads");
    var g = ui.copyGroup;  // the card's SEO (or other) "more" shows that kind of copy only
    return r.ads.filter(function (v) { return !g || v.group === g; }).map(function (v) { return adCard(v, r.languages, v.recommended); });
  });
  /* One small visual for a step with no chart of its own: bars, or a row of key figures (built from the run). */
  drawing("d-visual", ["rail"], function (D, node) {
    var v = ui.copyGroup ? null : railRow(D, ui.rail).visual;
    if (!v) { node.replaceChildren(); return undefined; }
    if (v.kind === "figures") {  // the dashboard's key-metric style: small label, big figure
      node.replaceChildren(el("div", { class: "v6-metrics d-figs" }, v.items.map(function (x) {
        return el("div", { class: "v6-cell" }, [el("span", { class: "k", text: x.label }), el("span", { class: "v", text: x.value })]); })));
      return undefined;
    }
    var box = el("div", { class: "cl-chart" });
    node.replaceChildren(el("h3", { text: v.title }), box);
    bars(box, v.rows.map(function (x) { return { label: x.label, value: +x.value, text: x.text || String(x.value) }; }),
         { lw: 180, rh: 24, id: "rail", label: v.title });
    return undefined;
  });
  var miss = function (t) { return el("li", { class: "d-miss", text: people(String(t).replace(/^(\s*MISSING:?\s*)+/i, "Not found: ")) }); };
  drawing("d-detail", ["rail"], function (D) {
    var r = railRow(D, ui.rail), items = (r.detail || []).map(function (t) { return /^\s*MISSING/i.test(t) ? miss(t) : el("li", { text: pf(t) }); });
    return items;
  });
  drawing("d-notes", ["rail"], function (D) {
    var r = railRow(D, ui.rail);
    return (r.notes || []).length ? el("ul", { class: "d-list" }, r.notes.map(miss)) : [];
  });
  drawing("d-files", ["rail"], function (D) {
    var r = railRow(D, ui.rail);
    return document.createTextNode((r.files || []).map(function (f) {
      return f.step + (f.sources !== null && f.sources !== undefined ? " (" + f.sources + " sources)" : "");
    }).join(", "));
  });

  var dlg = document.getElementById("step-dialog");
  function openStep(key, btn, group) {
    if (!dlg) return;
    ui.rail = key;
    ui.copyGroup = group || null;
    var d = runData("rail"), r = d.status === "ok" ? (normalise(d.data).filter(function (x) { return x.key === key; })[0] || {}) : {};
    document.querySelectorAll(".cl-step").forEach(function (n) { n.classList.toggle("sel", n === btn); });
    dlg.querySelectorAll("[data-chart]").forEach(function (n) { n.hidden = n.getAttribute("data-chart") !== r.chart; });
    dlg.querySelectorAll(".d-results-wrap").forEach(function (n) { n.hidden = !(r.key_results || r.results || []).length || !!group; });
    // V196: SEO, Organic or Copy "more" shows that copy only, under its own title: not the copywriter step's grid and detail
    dlg.querySelectorAll(".d-grid, .d-folds-wrap, [data-draw=d-detail], [data-draw=d-notes], .d-offer").forEach(function (n) { if (!n.closest(".d-chart[data-chart=product]")) n.hidden = !!group; });
    if (!dlg.open) { dlg.showModal(); dlg.focus(); }  // V6: the dialog holds the focus, not its close button
    redraw(DIALOG_DRAWS);
  }

  document.querySelectorAll(".cl-steps").forEach(function (host) {  // on the rail itself: gone with the page when it reloads
    host.addEventListener("click", function (e) {
      var b = e.target.closest && e.target.closest(".cl-step[data-step]");
      if (b) openStep(b.getAttribute("data-step"), b);
    });
  });
  /* The Recommendation card's "more": the copywriter's pop-up, all copy or one kind (SEO, ...). */
  window.openCopy = function (group) {
    var r = railFile({ rail: normalise(runData("rail").data) }, "07-copy"), b = document.getElementById("rail-" + r.key);
    if (r.key) openStep(r.key, b, group);
  };
  document.querySelectorAll("#d-close").forEach(function (b) { b.addEventListener("click", function () { dlg.close(); }); });
  if (dlg) dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
  if (dlg) dlg.addEventListener("close", function () {  // the open step's dot goes back to hollow
    document.querySelectorAll(".cl-step.sel").forEach(function (n) { n.classList.remove("sel"); });
  });
  function openLab(step) { ui.step = step; if (dlg && dlg.open) dlg.close(); show("steps"); }
  document.querySelectorAll("#d-open-lab").forEach(function (b) {  // gone with the lab; kept harmless for old pages
    b.addEventListener("click", function () {
      var d = runData("rail"), r = d.status === "ok" ? (normalise(d.data).filter(function (x) { return x.key === ui.rail; })[0] || {}) : {};
      openLab(r.lab || null);
    });
  });
  document.querySelectorAll(".cl-ev[data-lab]").forEach(function (b) {
    b.addEventListener("click", function () { openLab(b.getAttribute("data-lab")); });
  });

  // ---------------------------------------------------------------- open the linked view

  var start = (location.hash || "").replace(/^#/, "");
  if (start && start !== "front") show(start);
})();
