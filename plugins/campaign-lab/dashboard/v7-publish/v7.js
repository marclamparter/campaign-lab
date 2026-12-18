/* Campaign Lab front page v7 (from dashboard/mockups/app-v7.html): key-metric grid, recommendation
   card, "Run in Claude Code" copy button and the console (demo questions only, not connected yet; plugin mode: the console only copies /campaign-lab:run).
   Loaded after v4.js; reads the picked run's rows through runData (v4.js, the cl_run column).
   One-writer form: what the data decides is drawn into data-draw elements; elsewhere this file only
   listens and sets hidden / class / disabled / value. */
(function () {
  function unnest(v) {
    if (typeof v === "string" && /^[\[{]/.test(v)) { try { return JSON.parse(v); } catch (e) { return v; } }
    return v;
  }
  function rows(id) {
    var d = window.runData(id);
    if (d.status !== "ok") return [];
    var list = Array.isArray(d.data) ? d.data : [d.data];
    return list.map(function (r) { var o = {}; Object.keys(r).forEach(function (k) { o[k] = unnest(r[k]); }); return o; });
  }
  function front() { return rows("front")[0] || {}; }
  function lab() { return rows("lab")[0] || {}; }
  function capf(s) { s = String(s || ""); return s.charAt(0).toUpperCase() + s.slice(1); }
  function cap(s) { return /^[A-Z]{2}/.test(s) ? s : s.charAt(0).toUpperCase() + s.slice(1); }
  /* A metric's name as playbook §2a spells it (via the lab map), first letter capitalised. */
  // V25: a label says the run's own word for a lead ("Sign-ups", "Cost per sign-up" when a lead is a sign-up)
  function lw(s) { var w = front().lead_word; return !w || w === "lead" ? s : String(s).replace(/\b([Ll])eads?\b/g, function (m, c) { return (c === "L" ? w.charAt(0).toUpperCase() + w.slice(1) : w) + (/s$/.test(m) ? "s" : ""); }); }
  function metric(name) {
    var all = [].concat.apply([], (lab().metric_groups || []).map(function (g) { return g.metrics || []; }));
    var m = all.filter(function (x) { return String(x.name).toLowerCase() === name.toLowerCase(); })[0];
    return cap(m ? m.name : name);
  }
  function esc(t) { return String(t == null ? "" : t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  // money under €20 keeps one decimal (€11.8, not €12): rules.md, dashboard fixes D5
  /* V78, V83: the card's Confidence. At 70% or more: the plan's own chance. Under 70% on the owner's target (given at
     Setup or kept at a checkpoint): "Won't be hit", once, here only, with the 70% target. Under 70% on a target the run
     set (a run made before balancing): the chance and the 70% target, no label. */
  /* V196: text for people in every pop-up: "[NEED: x]" reads "(still to find: x)"; no file names, proof IDs or section numbers */
  function need(t) { return String(t == null ? "" : t).replace(/\[NEED:?\s*([^\]]*)\]/g, function (m, a) { return a.trim() ? "(still to find: " + a.trim() + ")" : "(still to find)"; }); }
  var STEPS = { "01-competitors": "the competitor research", "02-content": "the content research", "03-ads": "the ad research", "04-market": "the market research",
    "04-keywords": "the keyword research", "05-brand": "the brand audit", "06-strategy": "the strategy", "06a-challenge": "the challenge", "07-copy": "the copy",
    "07-verify": "the copy check", "08-media-plan": "the media plan", "08-simulation": "the simulation", "09-monitor": "the monitor",
    "10-recommendation": "the recommendation", "10-results": "the results" };
  function people(t) {
    return need(t).replace(/^\s*\d\d[a-z]?-[a-z][a-z-]*(\.json|\.md)?:\s*/i, "").replace(/\s*\((?:inputs(?: file)?\s*§\s*\d+|launch hold [^)]*)\)/gi, "")
      .replace(/\s*\(\d\d[a-z]?-[A-Z]+\d+\)/g, "").replace(/(?:companies\/[\w-]+\/)?\binputs(?:\.md| file)?\s*§\s*\d+/gi, "the inputs file").replace(/\s*\bS\d+\s*§\s*\d+/g, "").replace(/\s*§\s*\d+/g, "")
      .replace(/(?<![\w-])(\d\d[a-z]?-[a-z]+(?:-[a-z]+)*)(?:\.json|\.md)?(?:\s+gaps\[\d+\])?/g, function (m, k) { return STEPS[k] || k.replace(/^\d\d[a-z]?-/, "").replace(/-/g, " "); })
      .replace(/\s*\((?:[PV](?!10\b|50\b|90\b)\d{1,3}(?:,\s*(?:dated)?)?)+\)/g, "").replace(/\b\d\d[a-z]?-[FD]\d+\b/g, "the finding").replace(/\s{2,}/g, " ").trim();
  }
  function gatedWhy(o) {  // "Ungated because the lead is …": the reason without a repeated "Ungated (recommended)." and starting in lower case
    var w = people(o.gated_why).replace(/^\s*(un)?gated\b(\s*\([^)]*\))?\s*[.:,-]?\s*/i, "").replace(/^chosen\b/i, "it was chosen").trim();
    // lower case after "because", unless the first word is a name from this run or the text is German (nouns keep their capital)
    var f = front(), first = (w.split(/[\s:,;]/)[0] || "").replace(/['’]s$/, ""), names = [f.company_name, f.company, f.product_name].concat(f.channels || []).join(" ");
    var german = /[äöüß]|\b(und|der|die|das|vor|einem|nicht)\b/i.test(w);
    return /^[A-Z][a-z]+$/.test(first) && !german && names.indexOf(first) < 0 ? w.charAt(0).toLowerCase() + w.slice(1) : w;
  }
  function chanceLine(f) {  // V182: the results file's sentence ("69% chance of staying under $870 per MQL"); the 70% target sits in the card note
    var c = (f.results || {}).confidence || "";
    return esc(c).replace(/^(\d+%)/, "<b>$1</b>");
  }

  var eur = function (v) { return window.clMoney(v, front().currency); };  // V159: the run's currency
  var num = function (v) { return v == null ? "—" : Math.round(v).toLocaleString("en-US"); };
  var dec = function (v) { return v == null ? "—" : (Math.round(v * 10) / 10).toFixed(1); };  // V175: frequency, one decimal

  /* Key metrics (3 columns x 2 rows, Chance included); more than 6: a More button. */
  dash.draw("v7-basis", function (el) {  // mixed runs: every number is paid media; one note for paid + organic
    var o = rows("sim_options").filter(function (x) { return x.chosen && x.variant === "main"; })[0] || {};
    el.textContent = o.basis && o.combined_cost_per_mql_p50 != null ? " · Paid media + organic: " + eur(o.combined_cost_per_mql_p50) + "/MQL" : "";
    // V99 (runs from 1.2.0-dev.4): the combined and organic figures' own labels, on hover; never the headline result
    var t = [o.combined_label && o.combined_label + ": " + eur(o.combined_cost_per_mql_p50) + "/MQL, " + num(o.combined_mql_p50) + " MQLs (P50)",
             o.organic_label && o.organic_label + ": " + num(o.organic_mql_p50) + " MQLs (P50)"].filter(Boolean).join("\n");
    if (t) el.title = t; else el.removeAttribute("title");
  });
  dash.draw("v7-metrics", function (host) {
    // V182: the cells come only from the run's results file (front.results, scripts/build_dashboard.py results_doc):
    // every chosen metric with its range or labelled estimate, unit and currency; "more" ones go under More.
    var f = front(), R = f.results || {}, later = [], M = [];
    var pct = function (v) { return v == null ? "—" : Math.round(v) + "%"; };
    var fmt = { money: eur, percent: pct, decimal: dec, count: num };
    (R.metrics || []).forEach(function (r) {
      var label = lw(metric(r.key));  // V25: the run's own word for a lead
      var cell = r.status === "none" ? [esc(label), null, null, null, null, false, null, r.basis]
                                     : [esc(label), r.p10, r.p50, r.p90, fmt[r.unit] || num, r.unit === "money" && /mql|new visitor/.test(r.key), r.status === "estimate" ? r.basis : null];
      (r.place === "more" ? later : M).push(cell);
    });
    var one = function (m) {
      if (!m[4] || m[2] == null) return '<div class="v6-cell"><span class="k">' + m[0] + '</span><span class="v muted">—</span><span class="s">' + esc(m[7] || "no range in this run") + '</span></div>';
      // V174: an estimate says so, its basis on hover
      return '<div class="v6-cell"' + (m[6] ? ' title="' + esc(m[6]) + '"' : '') + '><span class="k">' + m[0] + '</span><span class="v' + (m[5] ? " accent" : "") + '">' + m[4](m[2]) +
             '</span><span class="s">' + (m[1] === m[3] ? m[4](m[1]) : m[4](m[1]) + '–' + m[4](m[3])) + (m[6] ? ' · estimate' : '') + '</span></div>';
    };
    var cells = M.map(one);
    cells.push(R.chance_pct != null
      ? '<div class="v6-cell"><span class="k">Chance under ceiling</span><span class="v">' + f.prob_under_ceiling_pct + '%</span><span class="s">of runs ≤ ' + eur(f.ceiling_value) + ' per ' + esc(f.max_cost_per || "MQL") + '</span></div>'
      : '<div class="v6-cell"><span class="k">Chance under ceiling</span><span class="v muted">—</span><span class="s">not in the simulation</span></div>');
    var moreLabel = function () { return "More (" + later.length + "): secondary, estimate"; };
    if (later.length) {
      cells = cells.concat(later.map(function (m) { return one(m).replace('class="v6-cell"', 'class="v6-cell" data-extra'); }));
      cells.push('<button type="button" class="v6-pill more" aria-expanded="false">' + moreLabel() + '</button>');
    }
    host.classList.remove("open");
    host.innerHTML = cells.join("");
    var more = host.querySelector(".more");
    if (more) more.onclick = function () {
      var on = host.classList.toggle("open");
      more.setAttribute("aria-expanded", on);
      more.textContent = on ? "Less" : moreLabel();
    };
  });

  /* Header: key metric, every one as a tag, the main one first; the builder's clean list, each once (V75, V76). */
  dash.draw("v7-metric", function (el) {
    var f = front(), d = f.definitions || {}, defs = [d.lead && "Lead = " + d.lead, d.mql && "MQL = " + d.mql].filter(Boolean);
    el.innerHTML = (f.key_metrics || []).map(function (m) { return "<span>" + esc(m) + "</span>"; }).join("");
    // V24: the run's lead and MQL definitions go with the key metric (on hover), never in Custom
    if (defs.length) el.title = defs.join("\n"); else el.removeAttribute("title");
  });
  dash.draw("v8-mix", function (el) {  // the media plan's budget split per channel and the sponsored sites it picked
    var m = front().channel_mix || {}, money = function (v, c) { return v == null ? "not in this run" : window.clMoney(v, c || front().currency); };
    var split = (m.split || []).map(function (s) { return "<li><b>" + esc(s.channel) + "</b>: " + money(s.budget) + (s.share != null ? " (" + Math.round(s.share * 100) + "%)" : "") + (s.why ? " · " + esc(s.why) : "") + "</li>"; });
    var sites = (m.sites || []).map(function (s) {
      return "<li><b>" + esc(s.site) + "</b>: " + money(s.price, s.currency) + " per article · reach " + (s.reach == null ? "not in this run" : Math.round(s.reach).toLocaleString("en-US") + (s.reach_basis ? " " + esc(s.reach_basis) : "")) + (s.why ? " · " + esc(s.why) : "") + "</li>";
    });
    el.innerHTML = (split.length ? "<p>Budget split</p><ul>" + split.join("") + "</ul>" : "") + (sites.length ? "<p>Sponsored sites</p><ul>" + sites.join("") + "</ul>" : "") || "—";
  });
  /* V77: one field for what the user added at Setup that fits no other field and what the run is connected to (and
     what fell back to public research): one slot, so Inputs stay two rows; hidden when both are empty. */
  dash.draw("v7-custom-label", function (el) {
    var f = front(); el.textContent = [(f.custom || []).length && "Custom", (f.connected || []).length && "Connected"].filter(Boolean).join(" · ") || "Custom";
  });
  /* V195: Inputs values as tags. A value splits on "·"; a piece of up to 4 words is a tag; longer pieces go behind one
     "+N more" tag that opens the full text in the field's drop-down (hover, focus or click). A tag is never cut. */
  function tagField(el, pieces, hidden, more) {
    // V195: the tags show what fits; a "+N more" (or named) pill opens the 1.2.9 drop-down with only what is hidden
    var short = [], long = [];
    var extra = [];  // V196: "50+ employees (assumption)" shows "50+ employees"; the whole text goes in the box
    pieces.forEach(function (p) {
      p = String(p || "").trim(); if (!p) return;
      var m = /^(.*\S)\s*\(([^()]*)\)$/.exec(p);
      if (m && m[1].split(/\s+/).length <= 4) { short.push(m[1]); extra.push(p); return; }
      (p.split(/\s+/).length <= 4 ? short : long).push(p);
    });
    var title = {};
    if (!short.length && long.length && !more) {  // never only "+N more": the first piece's opening phrase, its full text on hover
      var first = long.shift(), lead = first.split(/\s*[,(\[]/)[0].trim().split(/\s+/).slice(0, 4).join(" ");
      if (lead) { short.push(lead); title[lead] = first; }
    }
    var rest = hidden || extra.concat(long), opens = more || (rest.length ? "+" + rest.length + " more" : "");  // only the hidden pieces
    var draw = function () {
      el.innerHTML = short.map(function (p) { return "<span" + (title[p] ? ' title="' + esc(title[p]) + '"' : "") + ">" + esc(p) + "</span>"; }).join("") +
        (opens && rest.length ? '<button type="button" class="v10-more" aria-expanded="false">' + esc(opens) + "</button>" : "");
    };
    draw();
    // V196: a tag never swells to two lines: one that would wrap goes into the box with the rest (one tag always stays)
    var fat = [].filter.call(el.querySelectorAll(":scope > span"), function (x) { return x.offsetParent && x.getBoundingClientRect().height > 24; }).map(function (x) { return x.textContent; });
    if (fat.length && short.length > fat.length && !more) {
      short = short.filter(function (p) { return fat.indexOf(p) < 0; });
      rest = rest.concat(fat.map(function (p) { return extra.filter(function (x) { return x.indexOf(p) === 0; })[0] || p; }).filter(function (p) { return rest.indexOf(p) < 0; }));
      opens = "+" + rest.length + " more"; draw();
    }
    var one = el.querySelector(":scope > span");  // the one tag left still wraps: its opening words that fit, the whole text in the box
    if (one && !more && one.offsetParent && one.getBoundingClientRect().height > 24) {
      var whole = one.textContent, words = whole.split(/\s+/);
      while (words.length > 1 && one.getBoundingClientRect().height > 24) { words.pop(); one.textContent = words.join(" "); }
      if (words.join(" ") !== whole) {  // changed in place (P2: a drawing never writes a node it then replaces)
        one.title = whole;
        var src = extra.filter(function (x) { return x.indexOf(whole) === 0; })[0] || whole;
        if (rest.indexOf(src) < 0) rest = [src].concat(rest);
        opens = "+" + rest.length + " more";
        var mb = el.querySelector(".v10-more");
        if (mb) mb.textContent = opens; else el.insertAdjacentHTML("beforeend", '<button type="button" class="v10-more" aria-expanded="false">' + esc(opens) + "</button>");
      }
    }
    el.setAttribute("data-more", JSON.stringify(opens && rest.length ? rest : []));  // markCut puts it in the field's drop-down
  }
  dash.draw("v7-custom", function (el) {  // one tag per item, named by its label ("Channel candidates"), opening the full text
    var f = front(), box = el.closest("label"), cu = f.custom || [], co = f.connected || [];
    var full = cu.concat(co.length ? ["Connected: " + co.join(", ")] : []).join(" · ");
    var names = cu.map(function (c) { var m = /^([^:]{1,40}):/.exec(String(c)); return m ? m[1] : String(c).split(/\s+/).slice(0, 3).join(" "); }).concat(co.length ? ["Connected"] : []);
    if (box) box.classList.toggle("v8-empty", !full);
    var bare = function (c) { return String(c).replace(/^[^:]{1,40}:\s*/, ""); };  // no "Channel candidates:" prefix: the pill says it
    tagField(el, [], cu.map(bare).concat(co.length ? [co.join(", ")] : []), names.join(" · "));
  });
  dash.draw("v10-objective", function (el) {  // V195: the Setup type and its focus, each a tag
    var f = front(), focus = String(f.campaign_focus || "").replace(/^Focus:\s*/i, "");
    var type = f.campaign_type || (f.goal ? String(f.goal).charAt(0).toUpperCase() + String(f.goal).slice(1) : "");
    tagField(el, [type, /^research decides$/i.test(focus) ? "" : focus]);  // not a choice: no tag
  });
  dash.draw("v10-mode", function (el) {
    var m = String(front().mode || "").toLowerCase();
    var w = { paid: "Paid", organic: "Organic", mixed: "Mixed: paid + organic", research: "Research decides" }[m] || (m ? m.charAt(0).toUpperCase() + m.slice(1) : "");
    tagField(el, [w]);
  });
  dash.draw("v7-region", function (inp) {  // Setup region; hidden for runs without one
    var r = front().region || "", box = inp.closest("label");
    inp.value = r; inp.title = r; if (box) box.classList.toggle("v8-empty", !r);
  });
  /* V69: small graphics under three Inputs values (decorative: the values stay in the fields as text) */
  dash.draw("v8-region", function (el) {  // "US first, then UK · holidays: …" -> US → UK; the rest shows on hover
    var r = String(front().region || ""), box = el.closest("label"), first = r.split(" · ")[0];
    var parts = first.split(/\s*,\s*then\s+|\s+then\s+|\s*,\s*|\s*\/\s*/).map(function (x) { return x.replace(/\s+first$/i, "").trim(); }).filter(Boolean);
    var order = /\bthen\b/.test(first);
    el.innerHTML = parts.map(function (x) { return '<span>' + esc(x) + '</span>'; }).join(order ? '<em>\u2192</em>' : '');
    if (box) box.classList.toggle("v8-tagged", parts.length > 0);
  });
  dash.draw("v8-time", function (el) {  // a mini timeline: start to end, any holiday pause as a gap, and the days
    var c = rows("v3_calendar")[0] || {}, t = function (x) { return x ? Date.parse(x + "T00:00:00Z") : NaN; };
    var a = t(c.start), b = t(c.end), days = Math.round((b - a) / 864e5) + 1;
    if (!(days > 0)) { el.innerHTML = ""; return; }
    var p0 = t(c.pause_from), p1 = t(c.pause_to), gap = p0 < p1 ? '<i style="left:' + ((p0 - a) / (b - a) * 100).toFixed(1) + '%;width:' + ((p1 - p0) / (b - a) * 100).toFixed(1) + '%"></i>' : "";
    el.innerHTML = '<span class="v8-line">' + gap + '</span><em>' + days + ' days</em>';
  });
  dash.draw("v8-cap", function (el) {  // the expected cost (P50) against the cap the budget sets
    var f = front(), cap = f.ceiling_value, per = f.max_cost_per || "MQL";
    var p50 = /visitor/i.test(per) ? f.cost_per_new_visitor_p50 : f.cost_per_mql_p50;
    if (cap == null || p50 == null || !(cap > 0)) { el.innerHTML = ""; return; }
    var top = Math.max(cap, p50) * 1.15, w = function (v) { return (v / top * 100).toFixed(1) + "%"; };
    el.title = "Expected " + eur(p50) + " per " + per + " (P50) against the " + eur(cap) + " cap";
    el.innerHTML = '<span class="v8-bar"><b class="' + (p50 > cap ? "over" : "") + '" style="width:' + w(p50) + '"></b><s style="left:' + w(cap) + '"></s></span><span class="v8-tags"><span>P50 ' + esc(eur(p50)) + '</span></span>';  // V195: a tag  // the cap is in the value above; the tick marks it
  });
  dash.draw("v7-runtime", function (el) {  // V93: machine time from timing.json (waits for the user never count); empty without it
    var f = front();
    el.textContent = f.machine_minutes == null ? "" : " Machine time " + f.machine_minutes + " min (target " + f.target_minutes + ", " + (f.time_effort || "full") + " run).";
  });
  dash.draw("v7-region-src", function (el) { var s = front().region_source; el.textContent = s ? "(" + s + ")" : ""; });
  dash.draw("v7-audience", function (el) { var a = front().audience_short || front().audience || ""; tagField(el, a.split(/\s*·\s*/)); });  // V195
  dash.draw("v7-budget", function (el) {  // V195: tags "$25,000" and "$870/MQL"; a note behind "+1 more"
    var f = front();
    if (f.budget_total == null) { el.innerHTML = ""; return; }
    var p = [eur(f.budget_total)].concat(f.ceiling_value != null ? [eur(f.ceiling_value) + "/" + (f.max_cost_per || "MQL")] : []);
    tagField(el, p.concat(f.budget_note ? [f.budget_note] : []));
  });
  dash.draw("v7-budget-src", function (el) {
    var f = front(), a = f.budget_source, b = f.max_cost_source;
    el.textContent = !a ? "" : "(" + a + (b && b !== a ? " · max: " + b : "") + ")";
  });

  /* Recommendation card: labelled parts in plain words. */
  dash.draw("v7-offer", function (el) {  // C3: the content offer the copywriter drafted (07-copy.json data.offer)
    var o = front().offer_detail;
    if (!o) { el.textContent = ""; return; }
    var gated = o.gated ? "Gated" : "Ungated", why = gatedWhy(o);
    el.innerHTML = '<div class="v7-offer"><p class="th">Content offer: ' + esc(o.title) + '</p>' +
      '<p>' + esc(String(o.format || "").charAt(0).toUpperCase() + String(o.format || "").slice(1)) + ' · ' + gated + (o.status === "to create" ? ' · <b>to create</b>' : ' · exists') + '</p>' +
      (why ? '<p>' + esc(gated) + ' because ' + esc(why) + '</p>' : '') +
      (o.gated && (o.form_fields || []).length ? '<p>Form fields: ' + esc(o.form_fields.join(", ")) + '</p>' : '') +
      (o.lives_at ? '<p>Lives at: ' + esc(need(o.lives_at)) + '</p>' : '') +
      ((o.outline || []).length ? '<details><summary>Outline (' + o.outline.length + ')</summary><ol>' + o.outline.map(function (x) { return '<li>' + esc(people(x)) + '</li>'; }).join("") + '</ol></details>' : '') + '</div>';
  });
  var full = {}, cardAt = null;  // V196: the full text of each Recommendation value, for its big card
  dash.draw("v7-parts", function (host) {
    var f = front(), cal = rows("v3_calendar")[0] || {};
    var about = function (v) { if (v == null || isNaN(v)) return null; var p = Math.pow(10, Math.max(0, String(Math.round(v)).length - 3)); return (Math.round(v / p) * p).toLocaleString("en-US"); };
    var plain = function (t) { return String(t || "").replace(/^Existing\s+/i, "").split(/\s+\(|,/)[0]; };
    var c3 = function (html, title) { return "<span class=\"v11-c3\"" + (title ? " title=\"" + esc(title) + "\"" : "") + ">" + html + "</span>"; };  // V196: 3 lines at most
    var aw = f.goal === "awareness";
    // Channel and Format: only the strategist's fields (front.channels / front.formats), never guessed
    var platform = (f.channels || []).join(" + ") || "not in this run", format = (f.formats || []).join(" + ") || "not in this run";
    var parts = [
      // a channel mix (e.g. LinkedIn + Sponsored articles): "more" opens the sites, prices and budget split in the big card
      ["Channel", c3(esc(platform), platform) + (f.channel_mix ? "<button type=\"button\" class=\"v7-more\" data-card=\"Channel\">more</button>" : "")],
      ["Format", c3(esc(format), format)],
      // C3: with the copywriter's drafted offer, its title and a "more" with the details (the big card)
      ["Offer", f.offer_detail ? c3(esc(f.offer_detail.title), f.offer_detail.title) + "<button type=\"button\" class=\"v7-more\" data-card=\"Offer\">more</button>"
                : c3(esc(plain(f.offer)), plain(f.offer))],
      ["Duration", c3(esc(f.days) + " live days" + (cal.pause_from ? ", holiday pause" : ""))],
      ["Total budget", eur(f.budget_total)],
      // the 3-month scale budget (media planner), only when the run has one
      f.scale_high ? ["Scale budget", c3((f.scale_low !== f.scale_high ? eur(f.scale_low) + "–" : "") + eur(f.scale_high) + " over " + esc(f.scale_months || 3) + " months if the test passes")] : null,
      // V173: a metric with no simulated value is left out (or "—"), never "about 0"
      ["Expected", c3(aw ? [about(f.reach_p50) && "about " + about(f.reach_p50) + " reached", about(f.new_visitors_p50) && "about " + about(f.new_visitors_p50) + " new visitors at about " + eur(f.cost_per_new_visitor_p50) + " each"].filter(Boolean).join(", ") || "—"
                      : about(f.mql_p50) ? "about " + about(f.mql_p50) + " MQLs at about " + eur(f.cost_per_mql_p50) + " each" : "—")],
      ["Confidence", c3(f.prob_under_ceiling_pct == null ? (aw ? "likely " + num(f.new_visitors_p10) + " to " + num(f.new_visitors_p90) + " new visitors" : "–")
                        : chanceLine(f))]
    ].filter(Boolean);
    // Copy, any format: its first line (the lead piece's headline, market version first); "more" opens all of it.
    // Then one field per other kind of copy (SEO, ...), same style: its first line and "more" for that kind.
    var st = rows("story").filter(function (x) { return x.key === "copy"; })[0] || {}, names = lab().copy_groups || {};
    var line = function (ld) { ld = ld || {}; return String(ld.main || ld.second || "").split("\n").join(", "); };  // V173: the main copy language
    var field = function (label, text, group, quote) {
      return [label, "<span class=\"v7-clamp\" title=\"" + esc(text) + "\">" + (quote ? "“" + esc(text) + "”" : esc(text)) + "</span>" +
                     "<button type=\"button\" class=\"v7-more\" data-group=\"" + esc(group || "") + "\">more</button>"];
    };
    var copyParts = [];
    if (line(st.lead)) copyParts.push(field(names.ads || "", line(st.lead), "", true));
    else if (st.no_copy) copyParts.push([names.ads || "", "not part of this run"]);
    (st.groups || []).forEach(function (g) { if (line(g.lead)) copyParts.push(field(g.label, line(g.lead), g.key, false)); });
    parts.splice.apply(parts, [3, 0].concat(copyParts));
    var extras = copyParts.length > 1, row2 = parts.findIndex(function (p) { return p[0] === "Duration"; });
    // extras take a second row (Duration onwards) on the same equal columns as the first; the last two
    // fields there (Expected, Confidence) take a second column where the first row leaves room
    var cols = extras ? row2 : 0, rest = parts.length - row2, wide = Math.max(0, Math.min(2, cols - rest));
    host.classList.toggle("v8-extras", extras);
    host.style.setProperty("--v8-cols", cols || 1);
    host.innerHTML = parts.map(function (p, i) {
      var span = extras && i >= parts.length - wide ? " style=\"grid-column: span 2\"" : "";
      return "<div data-k=\"" + esc(p[0]) + "\"" + (extras && i === row2 ? " class=\"v8-row2\"" : "") + span + "><dt>" + esc(p[0]) + "</dt><dd>" + p[1] + "</dd></div>";
    }).join("");  // V196: the card's notes sit behind the Notes pill
    full = {};  // V196: a value cut at its line limit gets "more", which opens the big card with the whole text
    host.querySelectorAll(":scope > div[data-k]").forEach(function (d) {
      var k = d.getAttribute("data-k"), c = d.querySelector(".v11-c3"); if (!c) return;
      full[k] = c.getAttribute("title") || c.textContent;
      if (!d.querySelector(".v7-more") && c.scrollHeight > c.clientHeight + 1) d.querySelector("dd").insertAdjacentHTML("beforeend", "<button type=\"button\" class=\"v7-more\" data-card=\"" + esc(k) + "\">more</button>");
    });
    host.querySelectorAll(".v7-more:not([data-card])").forEach(function (b) {
      b.onclick = function () { if (window.openCopy) window.openCopy(b.getAttribute("data-group") || null); };
    });
  });

  /* V196: the big card (the Simulation steps card) for a Recommendation value: the offer, the channel mix, or a value's whole text */
  dash.draw("v11-more", function (el) {
    var f = front(), k = cardAt, t = k, sub = "", body = "";
    if (!k) { el.textContent = ""; return; }
    var sec = function (h, html) { return html ? '<p class="v11-sec">' + esc(h) + '</p>' + html : ""; };
    if (k === "Offer" && f.offer_detail) {
      var o = f.offer_detail, g = o.gated ? "Gated" : "Ungated", why = gatedWhy(o);
      t = "Content offer"; sub = o.title;
      body = '<div class="v11-grid"><div>' + sec("Format", "<p>" + esc(capf(o.format || "—")) + "</p>") + '</div><div>' + sec("Access", "<p>" + g + "</p>") +
        '</div><div>' + sec("Status", "<p>" + esc(capf(o.status || "exists")) + "</p>") + "</div></div>" +
        sec("Why " + g.toLowerCase(), why ? "<p>" + g + " because " + esc(why) + "</p>" : "") +
        sec("Form fields", o.gated && (o.form_fields || []).length ? "<p>" + o.form_fields.map(function (x) { return '<span class="v11-tag">' + esc(x) + "</span>"; }).join("") + "</p>" : "") +
        sec("Lives at", o.lives_at ? "<p>" + esc(capf(need(o.lives_at))) + "</p>" : "") +
        sec("Outline", (o.outline || []).length ? "<ol>" + o.outline.map(function (x) { return "<li>" + esc(people(x)) + "</li>"; }).join("") + "</ol>" : "");
    } else if (k === "Channel" && f.channel_mix) {
      var m = f.channel_mix, money = function (v, c) { return v == null ? "not in this run" : window.clMoney(v, c || f.currency); };
      t = "Channel mix"; sub = (f.channels || []).join(" + ");
      body = sec("Budget split", (m.split || []).length ? "<ul>" + m.split.map(function (x) { return "<li><b>" + esc(x.channel) + "</b>: " + money(x.budget) + (x.share != null ? " (" + Math.round(x.share * 100) + "%)" : "") + (x.why ? ". " + esc(people(x.why)) : "") + "</li>"; }).join("") + "</ul>" : "") +
        sec("Sponsored sites", (m.sites || []).length ? "<ul>" + m.sites.map(function (x) { return "<li><b>" + esc(x.site) + "</b>: " + money(x.price, x.currency) + " per article · reach " + (x.reach == null ? "not in this run" : Math.round(x.reach).toLocaleString("en-US")) + (x.why ? ". " + esc(people(x.why)) : "") + "</li>"; }).join("") + "</ul>" : "");
    } else body = "<p>" + esc(people(full[k] || "")) + "</p>";
    el.innerHTML = '<h2 class="d-title" id="dlg-more-t">' + esc(t) + "</h2>" + (sub ? '<p class="cl-sub">' + esc(sub) + "</p>" : "") + body;
  });
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest(".v7-more[data-card]"), d = document.getElementById("dlg-more"); if (!b || !d) return;
    cardAt = b.getAttribute("data-card");
    if (d.showModal && !d.open) { d.showModal(); d.focus(); }
    dash.draw("v11-more");
  });

  /* V196: the small boxes under the Recommendation: Only if, Fallback, Break-even, Confirm, Notes */
  var lines = function (a) { return a.map(function (x) { return "<div>" + x + "</div>"; }).join(""); };
  // a run can file forecast notes and gaps under conditions, and its own tool gaps under to_confirm: each pill shows only its own kind
  var NOTE = /^(?:main forecast|blended|tighter|upside|gaps?|notes?)\b/i;
  var OWN = /^0[1-5][a-z]?-|^07-verify|^[\w-]+:\s*from public|\b(?:bash|shell|cl-[a-z-]+|ideas bank|playbook|learnings|balance|summary|hook [A-Z]|turn (?:budget|limit)|\d+-minute|fetch(?:es|ed)|not (?:read|opened)|funnel rows)\b/i;
  dash.draw("v11-onlyif", function (el) { var c = (front().conditions || []).filter(function (x) { return !NOTE.test(x); }); el.innerHTML = lines(c.length ? c.map(function (x) { return esc(people(x)); }) : ["No conditions in this run"]); });
  dash.draw("v11-fallback", function (el) {
    var f = front(), aw = f.goal === "awareness";
    if (!f.fallback) { el.innerHTML = lines(["No fallback in this run"]); return; }
    var l = ["<b>" + esc(people(f.fallback)) + "</b>"];
    if (!aw && f.fallback_cost_per_mql_p50 != null) l.push("P50 " + eur(f.fallback_cost_per_mql_p50) + " per MQL" + (f.fallback_prob_pct != null ? " · " + Math.round(f.fallback_prob_pct) + "% under the ceiling" : ""));
    if (aw && f.fallback_cost_per_new_visitor_p50 != null) l.push("P50 " + eur(f.fallback_cost_per_new_visitor_p50) + " per new visitor" + (f.fallback_new_visitors_p50 != null ? " · " + num(f.fallback_new_visitors_p50) + " new visitors" : ""));
    if (f.fallback_budget != null) l.push(eur(f.fallback_budget) + (f.fallback_days != null ? " over " + f.fallback_days + " days" : ""));
    el.innerHTML = lines(l);
  });
  dash.draw("v11-breakeven", function (el) {
    var f = front();
    el.innerHTML = lines(["<b>deals = cost ÷ (deal value × gross margin)</b>", f.breakeven ? esc(people(f.breakeven))
      : (f.goal === "awareness" ? "Deal value and gross margin are not in this run." : "Connect HubSpot for your deal values.") + " Campaign cost " + esc(eur(f.budget_total || 0)) + "."]);
  });
  dash.draw("v11-confirm", function (el) {
    var st = rows("story").filter(function (x) { return x.key === "final"; })[0] || {};  // the whole list; front holds its first five
    var c = (Array.isArray(st.confirm) && st.confirm.length ? st.confirm : front().confirm || []).filter(function (x) { return !OWN.test(x); }).slice(0, 5);
    el.innerHTML = lines(c.length ? ["<b>Settle before spending</b>"].concat(c.map(function (x) { return esc(capf(people(x).replace(/^default:\s*/i, ""))); })) : ["Nothing to settle in this run"]);
  });
  dash.draw("v11-notes", function (el) { el.innerHTML = lines((front().card_notes || []).map(function (x) { return esc(people(x)); })); });
  dash.onData(function () { var n = (front().card_notes || []).length; document.querySelectorAll(".v11-notes-pw").forEach(function (w) { w.hidden = !n; }); });
  function closeBoxes(keep) {
    document.querySelectorAll(".v11-pw.open").forEach(function (w) {
      if (w === keep) return; w.classList.remove("open", "up", "v11-right");
      var x = w.querySelector(".v11-box"); if (x) { x.style.left = ""; x.style.maxHeight = ""; }
      var b = w.querySelector(".v6-pill"); if (b) b.setAttribute("aria-expanded", "false");
    });
  }
  document.addEventListener("click", function (e) {  // one box at a time; a click elsewhere closes it; never moves the page
    var b = e.target.closest && e.target.closest(".v11-pw > .v6-pill"), w = b && b.parentNode;
    if (e.target.closest && e.target.closest(".v11-box")) return;
    closeBoxes(w); if (!w) return;
    var on = !w.classList.contains("open");
    w.classList.remove("up", "v11-right"); w.classList.toggle("open", on); b.setAttribute("aria-expanded", on);
    if (!on) return;
    var box = w.querySelector(".v11-box"); box.style.left = ""; box.style.maxHeight = "";
    var r = box.getBoundingClientRect(), co = document.querySelector("#co .co-card"), c = co && co.offsetParent ? co.getBoundingClientRect() : null;
    // V196: always inside the window: slid left or right as needed
    var dx = r.right > innerWidth - 8 ? innerWidth - 8 - r.right : 0; if (r.left + dx < 8) dx = 8 - r.left;
    if (dx) box.style.left = (dx - 1) + "px";
    // V196: always on top and in view: above the trigger when there is no room below or the console bar is there; the taller side wins
    var t = w.getBoundingClientRect(), below = innerHeight - t.bottom - 14, above = t.top - 14;
    var blocked = r.bottom > innerHeight - 8 || (c && !(r.right < c.left || r.left > c.right || r.bottom < c.top || r.top > c.bottom));
    if (blocked && (above >= r.height || above > below)) w.classList.add("up");
    var room = w.classList.contains("up") ? above : Math.min(below, c && c.top > t.bottom ? c.top - t.bottom - 14 : below);
    if (r.height > room) box.style.maxHeight = Math.max(80, room) + "px";  // a long box scrolls inside
  });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeBoxes(null); });
  addEventListener("resize", function () { closeBoxes(null); });  // a box placed for one window size never pokes out of another

  dash.onData(function () {
    var f = front();
    setTimeout(lockTicks, 0);
    // fix D11: show the page only once its fonts are in and every chart has drawn with them (no reflow after showing)
    var fonts = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
    Promise.race([fonts, new Promise(function (r) { setTimeout(r, 2000); })]).then(function () {
      dispatchEvent(new Event("resize"));  // charts redraw with the final fonts
      setTimeout(function () { requestAnimationFrame(function () { requestAnimationFrame(function () {
        document.querySelectorAll(".cl-main.page-loading").forEach(function (m) { m.classList.remove("page-loading"); });
      }); }); }, 60);
    });
  });
  setTimeout(function () { document.querySelectorAll(".cl-main.page-loading").forEach(function (m) { m.classList.remove("page-loading"); }); }, 4000);  // never stay hidden

  /* "Run in Claude Code": copy button (its three words are in the HTML) */
  document.querySelectorAll("[data-copy]").forEach(function (b) {
    function show(s) { b.querySelectorAll("[data-copy-state]").forEach(function (x) { x.hidden = x.getAttribute("data-copy-state") !== s; }); }
    b.addEventListener("click", function () {
      if (!navigator.clipboard) return show("fail");
      navigator.clipboard.writeText(b.getAttribute("data-copy")).then(function () { show("done"); setTimeout(function () { show("idle"); }, 1400); },
                                                                     function () { show("fail"); });
    });
  });

  /* Plugin mode (lab map "dashboard": mode "plugin"): the console only holds /campaign-lab:run. "Run in Claude Code",
     the copy icon and the send arrow (or Enter) all copy it and say so; the Setup demo never opens. These listeners run
     first (capture phase) and stop the click or submit, so the app-mode code below stays as it is. Mode "app": unchanged. */
  var RUN = "/campaign-lab:run", plugin = false, pv = false, said;  // pv: the preview pop-up (lab map dashboard.preview_popup)
  function note(html) { document.querySelectorAll(".co-note").forEach(function (n) { n.innerHTML = html; }); }
  function noteText() {
    var d = lab().dashboard || {};
    return "During a run, Claude Code pauses at checkpoints. Reply Approve or type your changes.";
  }
  function copyRun(btn) {
    function say(ok) {
      var msg = ok ? "Copied, paste it in Claude Code" : "Select /campaign-lab:run and copy it";
      note('<span class="co-said">' + esc(msg) + "</span>");
      if (btn && btn.id === "open-howto") { if (!btn.__label) btn.__label = btn.textContent; btn.textContent = msg; }
      clearTimeout(said);
      said = setTimeout(function () {
        note(noteText());
        var h = document.getElementById("open-howto"); if (h && h.__label) h.textContent = h.__label;
      }, 2200);
    }
    if (!navigator.clipboard) return say(false);
    var settled = false, slow = setTimeout(function () { settled = true; say(false); }, 800);  // a blocked clipboard may never answer
    navigator.clipboard.writeText(RUN).then(function () { if (!settled) { clearTimeout(slow); say(true); } },
                                            function () { if (!settled) { clearTimeout(slow); say(false); } });
  }
  /* V67: install first. Collapsed, the console is two buttons: Install opens the pop-up on the install steps (lab map
     dashboard.install, the README's quick start), each with its own copy button; Run opens it on /campaign-lab:run, with
     its copy button, above the preview of the questions. */
  var COPY_SVG = '<svg viewBox="0 0 16 16" aria-hidden="true"><rect x="5.5" y="5.5" width="8" height="8" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M10.5 3.5v-.5A1.5 1.5 0 0 0 9 1.5H4A1.5 1.5 0 0 0 2.5 3v5A1.5 1.5 0 0 0 4 9.5h.5" fill="none" stroke="currentColor" stroke-width="1.4"/></svg>';
  function steps() { return (lab().dashboard || {}).install || []; }
  function stepsHtml(list, from) {
    return '<ol class="co-steps-l">' + list.map(function (s, i) {
      return '<li class="co-step"><span class="co-n">' + (from + i + 1) + '.</span><span class="co-sl"><span class="co-lab">' + esc(s.label) +
        (s.then ? ' · <em>' + esc(s.then) + '</em>' : '') + '</span>' + (s.cmd ? '<code>' + esc(s.cmd) + '</code>' : '') + '</span>' +
        (s.cmd ? '<button type="button" class="co-copy co-cmd" data-cmd="' + esc(s.cmd) + '" aria-label="Copy ' + esc(s.cmd) + '" title="Copy">' + COPY_SVG + '</button>' : '') + '</li>';
    }).join("") + '</ol>' + (from === 0 && (lab().dashboard || {}).install_alt ? '<p class="co-alt">' + esc(lab().dashboard.install_alt) + '</p>' : '');  // V162: a step may have no command
  }
  function runRow() {
    var r = steps()[steps().length - 1] || { label: "Start a run", cmd: RUN };
    return '<div class="co-run"><span class="co-sl"><span class="co-lab">' + esc(r.label) + ': paste this in Claude Code. Below, the questions it asks.</span><code>' +
      esc(r.cmd) + '</code></span><button type="button" class="co-copy co-cmd" data-cmd="' + esc(r.cmd) + '" aria-label="Copy ' + esc(r.cmd) + '" title="Copy">' + COPY_SVG + '</button></div>';
  }
  dash.draw("v7-install", function (el) {
    modes();
    el.innerHTML = !hasBar() ? "" : '<span class="co-slash">/</span><button type="button" class="co-link" id="co-install">install</button><span>first, then</span><button type="button" class="co-link" id="co-start">run</button>';  // V70
  });
  // the page keeps room under its content for the closed console, whatever its height (V67)
  function roomForConsole() {
    var c = document.getElementById("co"), m = c && c.closest(".cl-main");
    if (m && !c.classList.contains("open")) m.style.setProperty("--co-h", c.querySelector(".co-card").offsetHeight + "px");
  }
  if (window.ResizeObserver && document.querySelector("#co .co-card")) new ResizeObserver(roomForConsole).observe(document.querySelector("#co .co-card"));
  document.addEventListener("click", function (e) {
    var b = e.target.closest && e.target.closest("[data-cmd]"); if (!b) return;
    var cmd = b.getAttribute("data-cmd"), done = function (ok) {
      note('<span class="co-said">' + esc(ok ? "Copied " + cmd + ", paste it in Claude Code" : "Select the command and copy it") + "</span>");
      b.classList.toggle("done", ok); clearTimeout(b.__t);
      b.__t = setTimeout(function () { b.classList.remove("done"); note(noteText()); }, 2200);
    };
    if (!navigator.clipboard) return done(false);
    navigator.clipboard.writeText(cmd).then(function () { done(true); }, function () { done(false); });
  });

  // P2: no load-time code writes to the command box: its value and readonly are in index.html; app mode unlocks it on focus.
  function modes() { var d = lab().dashboard || {}; plugin = (d.mode || "plugin") === "plugin"; pv = plugin && d.preview_popup !== false; }
  dash.onData(function () {
    modes();
    document.querySelectorAll("#co-copy").forEach(function (b) { b.hidden = !plugin; });
    var bar = hasBar(), c = document.getElementById("co");  // P2: the console's own classes are set here, beside the v7-install drawing
    if (c) c.classList.toggle("bar", bar);
    document.querySelectorAll("#co-form").forEach(function (f) { f.hidden = bar; });
  });
  function hasBar() { return pv && steps().length > 1; }
  document.addEventListener("focusin", function (e) { if (!plugin && e.target.id === "co-text") e.target.readOnly = false; });
  // P1: the note's text comes from here only; its element in index.html is empty.
  dash.draw("v7-note", function (el) {
    modes();
    el.innerHTML = plugin ? noteText() : "At checkpoints, type your changes under Other";
  });
  document.addEventListener("click", function (e) {
    var b = plugin && e.target.closest && e.target.closest("#open-howto, #co-copy, #co-send");
    if (!b) return;
    e.preventDefault(); e.stopImmediatePropagation(); copyRun(b); if (pv) preview();
  }, true);
  document.addEventListener("submit", function (e) {
    if (!plugin || !e.target.closest || !e.target.closest("#co-form")) return;
    e.preventDefault(); e.stopImmediatePropagation(); copyRun(); if (pv) preview();
  }, true);

  /* Console: the Setup screens from the lab map in skills/run/SKILL.md, as a demo
     (metrics per campaign type from playbook.md §2a, max-cost caps from the lab map). Nothing is sent. */
  function typeAt() {  // "screen:question" of the campaign type question (its options are the types)
    var S = lab().setup || [], k = null;
    S.forEach(function (s, i) { s.forEach(function (q, j) { if ((q.options || []).some(function (o) { return o.each === "types"; })) k = k || i + ":" + j; }); });
    return k;
  }
  function type() {  // the picked type; Other (or nothing) keeps the first type's lists
    var T = lab().types || [], a = ans[typeAt()];
    return (a && T[a.pick.indexOf(true)]) || T[0] || { name: "", suggested: [], more: [], caps: [] };
  }
  function screens() {
    var f = front(), L = lab(), tp = type(), rs = L.run_sizes || {};
    var all = (dash.data("front").data || []).map(function (r) { return r.product_name; }).filter(function (v, i, a) { return v && a.indexOf(v) === i; }).slice(0, 2);
    var vals = { company: f.company || "not in this run", company_option: f.example ? "Example: " + (f.company_name || f.company) : "Last run: " + (f.company_name || f.company || "not in this run"), type: tp.name, suggested: (tp.suggested || []).join(", "), groups: L.groups_text || "",
                 revenue_note: f.breakeven_status === "confirmed" ? "" : (L.revenue_note || ""), result: tp.result || "",
                 cap1: (tp.caps || [])[0] || "", cap2: (tp.caps || [])[1] || "", quick_runs: rs.quick || "", full_runs: rs.full || "",
                 lead_1: "A demo request", lead_1_what: "From a company in the target profile", lead_2: "A trial sign-up", lead_2_what: "With a work email",
                 currency_default: "\u20ac", currency_other: "$", cur: "\u20ac" };  // V112, V116: preview values
    function fill(s) { return s == null ? s : String(s).replace(/\{(\w+)\}/g, function (m, k) { return k in vals ? vals[k] : m; }); }
    var each = {
      types: function (o) { return (L.types || []).filter(function (x) { return !o.names || o.names.indexOf(x.name) >= 0; }).slice(0, o.max || 99).map(function (x) { return x.line ? [x.name, x.line] : [x.name]; }); },  // V151: the objectives the question names, one line each
      products: function (o) { return all.slice(0, o.max || 99).map(function (p) { return [p]; }); },
      suggested: function (o) { return (tp.suggested || []).map(function (x) { return [cap(x), "", null, o.tag]; }); },
      more: function (o) { return (tp.more || []).map(function (x) { return [cap(x)]; }); }
    };
    var cq = L.checkpoint_q || {}, setup = (L.setup || []).map(function (s) {
      return s.map(function (q) {
        var opts = [];
        (q.options || []).forEach(function (o) {
          if (o.each) opts = opts.concat(each[o.each] ? each[o.each](o) : []);
          else opts.push([fill(o.label)].concat("description" in o || "other" in o || o.tag ? [fill(o.description)] : [])
                         .concat("other" in o || o.tag ? [o.other] : []).concat(o.tag ? [o.tag] : []));
        });
        return { chip: q.chip, title: fill(q.title), hint: fill(q.hint), multi: !!q.multi, opts: opts };
      });
    });
    if (!pv || !cq.title) return setup;
    return setup.concat((L.checkpoints || []).map(function (c) {  // preview: the checkpoints after Setup, Approve or Other
      var t = cq.title.replace("{n}", c.n).replace("{name}", cap(c.name)), ok = String((cq.approve || {})[c.n] || "").replace("{pick}", f.option_id || "");
      return [{ chip: "Checkpoint " + c.n, cp: true, title: t, hint: cq.chat_line, opts: [["Approve", ok], ["Change an earlier answer", "Pick the answer to change; it is asked again"]] }];
    }));
  }
  var ans = {}, at = [0, 0];  // answers by "screen:question"; the open question
  function state() { var k = at[0] + ":" + at[1], Q = screens()[at[0]][at[1]]; if (!ans[k]) ans[k] = { pick: Q.opts.concat([0]).map(function () { return false; }), other: "" }; return ans[k]; }
  var co = document.getElementById("co");
  function last() { var S = screens(); return at[0] === S.length - 1 && at[1] === S[at[0]].length - 1; }
  function redraw() { dash.draw("v7-console"); nav(); }  // P2: the buttons are outside the drawing, so nav runs beside it, never in it
  dash.onData(function () { nav(); });  // new data can change which screen is last
  function nav() {
    document.querySelectorAll("#co-back").forEach(function (b) { b.disabled = inst || (!at[0] && !at[1] && !(pv && steps().length)); });
    document.querySelectorAll("#co-next").forEach(function (b) { b.hidden = !inst && last(); var t = inst ? "Already installed \u2192 Next" : "Next"; if (b.textContent !== t) b.textContent = t; });  // P2: no write when it reads right
    document.querySelectorAll("#co-submit").forEach(function (b) { b.hidden = inst || !last() || pv; });
    document.querySelectorAll("#co-endprev").forEach(function (b) { b.hidden = inst || !last() || !pv; });
    document.querySelectorAll("#co-q .sp").forEach(function (x) { x.hidden = inst; });
  }
  var CHECK = '<svg viewBox="0 0 10 10" aria-hidden="true"><path d="M2 5.2 4.2 7.3 8 3" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var inst = false;  // V67: the preview's first screen, the install steps
  dash.draw("v7-console", function (el) {
    if (inst) {
      el.innerHTML = '<div class="co-top"><span class="co-chip">Install</span></div><p class="co-title">Install Campaign Lab in Claude Code, once</p>' +
        '<p class="co-hint">Paste this into Claude Code. Already installed? Next shows the questions a run asks.</p>' + stepsHtml(steps(), 0);
      el.onclick = null; el.oninput = null; return;
    }
    var S = screens();
    if (!S.length || !S[at[0]] || !S[at[0]][at[1]]) { el.textContent = "—"; return; }  // the Setup screens are still loading
    var Q = S[at[0]][at[1]], a = state(), n = S.length;
    var ns = S.filter(function (s) { return !s[0].cp; }).length;
    var all = [].concat.apply([], S.map(function (s, i) { return s.map(function (_, j) { return [i, j]; }); }));
    var k = all.findIndex(function (x) { return x[0] === at[0] && x[1] === at[1]; });
    var list = Q.opts.concat([["Other", Q.cp ? "Type your changes" : Q.multi ? "Any metric by name, or a custom one" : "Type your own answer", ""]]);
    el.innerHTML = (pv ? runRow() : '') + '<div class="co-top"><span class="co-chip">' + esc(Q.chip) + '</span><span class="co-prog"><span class="co-dots">' +
      (pv ? all.map(function (_, i) { return '<i class="' + (i <= k ? "on" : "") + '"></i>'; }).join("") + '</span>' + (k + 1) + ' of ' + all.length  // V1: one counter
          : S.map(function (_, i) { return '<i class="' + (i <= at[0] ? "on" : "") + '"></i>'; }).join("") + '</span>' + (at[0] + 1) + ' of ' + n +
            (S[at[0]].length > 1 ? ' · question ' + (at[1] + 1) + ' of ' + S[at[0]].length : '')) + '</span></div>' +
      '<p class="co-title">' + (Q.cp || pv ? "" : 'Setup ' + (at[0] + 1) + '/' + ns + ': ') + esc(Q.title) + '</p>' + (Q.hint ? '<p class="co-hint">' + esc(Q.hint) + '</p>' : '') +
      '<ul class="co-opts ' + (Q.multi ? "multi" : "single") + '" role="listbox" aria-multiselectable="' + !!Q.multi + '">' +
      list.map(function (o, i) {
        return '<li class="co-opt" role="option" tabindex="0" data-i="' + i + '" aria-selected="' + !!a.pick[i] + '"><span class="co-n">' + (i + 1) + '.</span><span class="co-mark">' + CHECK + '</span>' +
          '<span class="co-l">' + esc(o[0]) + (o[3] ? '<small>(' + esc(o[3]) + ')</small>' : '') + '</span>' + (o[1] ? '<span class="co-d">' + esc(o[1]) + '</span>' : '') +
          (o[2] != null ? '<div class="co-other"><input aria-label="' + esc(o[0]) + '" placeholder="' + esc(o[2] || "Your answer") + '" value="' + esc(a.other) + '"></div>' : '') + '</li>';
      }).join("") + '</ul>';
    el.onclick = function (e) {
      if (e.target.closest("input")) return; var li = e.target.closest(".co-opt"); if (!li) return;
      pick(+li.getAttribute("data-i"));
    };
    el.oninput = function (e) { if (e.target.closest(".co-other")) state().other = e.target.value; };
  });
  function pick(i) {
    var a = state(), Q = screens()[at[0]][at[1]];
    if (Q.multi) a.pick[i] = !a.pick[i]; else a.pick = a.pick.map(function (_, j) { return j === i; });
    redraw();
    var inp = document.querySelector('#co-q .co-opt[data-i="' + i + '"][aria-selected="true"] .co-other input'); if (inp) inp.focus();
  }
  function open() { co.classList.add("open"); co.classList.remove("min"); document.querySelectorAll("#co-end, #co-endp").forEach(function (e) { e.hidden = true; }); redraw(); }
  function preview() {  // plugin mode: open the preview, from the start once it has ended
    var end = document.getElementById("co-endp");
    if (!co.classList.contains("open") && (!co.classList.contains("min") || (end && !end.hidden))) { ans = {}; at = [0, 0]; inst = steps().length > 0; }
    open();
  }
  function minimise() { co.classList.remove("open"); co.classList.add("min"); if (pv) document.querySelectorAll("#co-wait").forEach(function (b) { b.textContent = "Preview · Open"; }); }
  function move(d) {
    var S = screens(), s = at[0], q = at[1] + d;
    if (q >= S[s].length) { s++; q = 0; } else if (q < 0) { s--; q = s >= 0 ? S[s].length - 1 : 0; }
    if (s < 0) return; at = [s, q]; redraw();
  }
  function submit() { co.classList.remove("open", "min"); document.querySelectorAll(pv ? "#co-endp" : "#co-end").forEach(function (e) { e.hidden = false; }); }
  function on(id, fn) { document.querySelectorAll("#" + id).forEach(function (b) { b.addEventListener("click", fn); }); }
  on("co-next", function () { if (inst) { inst = false; redraw(); } else move(1); });
  on("co-back", function () { if (pv && !at[0] && !at[1] && steps().length) { inst = true; redraw(); } else move(-1); }); on("co-submit", submit); on("co-endprev", submit);
  on("co-endcopy", function (e) { copyRun(e.currentTarget); }); on("co-endagain", function () { ans = {}; at = [0, 0]; inst = steps().length > 0; open(); });
  on("co-min", minimise); on("co-wait", open);
  document.addEventListener("click", function (e) {  // V67: the collapsed console's two buttons
    var b = e.target.closest && e.target.closest("#co-install, #co-start"); if (!b) return;
    var resume = co.classList.contains("min");
    if (b.id === "co-install") inst = true;
    else { inst = false; if (!resume) { ans = {}; at = [0, 0]; } }
    open();
  });
  on("co-again", function () { ans = {}; at = [0, 0]; open(); });
  on("co-run", function () { var b = document.getElementById("open-howto"); if (b) b.click(); });
  document.querySelectorAll("#co-form").forEach(function (f) { f.addEventListener("submit", function (e) {
    e.preventDefault(); var t = document.getElementById("co-text"); if (!t.value.trim()) return;
    t.value = ""; ans = {}; at = [0, 0]; open();
  }); });
  document.addEventListener("keydown", function (e) {
    if (!co || !co.classList.contains("open") || (e.target.closest && e.target.closest("input, textarea, select"))) return;
    if (inst) { if (e.target.closest && e.target.closest("button")) return; if (e.key === "Enter") { e.preventDefault(); inst = false; redraw(); } else if (e.key === "Escape") minimise(); return; }
    var S = screens(); if (!S.length) return;
    var n = parseInt(e.key, 10), Q = S[at[0]][at[1]];
    if (n >= 1 && n <= Q.opts.length + 1) { e.preventDefault(); pick(n - 1); }
    else if (e.key === "Enter") { e.preventDefault(); if (last()) submit(); else move(1); }
    else if (e.key === "Escape") minimise();
  });
  /* Architecture: a click on an agent box opens its back end. Role, reads, writes, skills, tools, model and turn limit come
     from the agent's file (scripts/lab_map.py, backend). The Architecture is the general system, never a run (V64): what an
     agent found in a run is in that step's pop-up. */
  var agentAt = null;
  function openAgent(name) {
    agentAt = name; var d = document.getElementById("dlg-agent"); if (!d) return;
    if (d.showModal && !d.open) { d.showModal(); d.focus(); } dash.draw("v7-agent");
  }
  document.addEventListener("click", function (e) { var a = e.target.closest && e.target.closest("[data-agent]"); if (a) openAgent(a.getAttribute("data-agent")); });
  document.addEventListener("keydown", function (e) { if ((e.key === "Enter" || e.key === " ") && e.target.getAttribute && e.target.getAttribute("data-agent")) { e.preventDefault(); openAgent(e.target.getAttribute("data-agent")); } });
  /* V65: an agent's or skill's file as GitHub's Preview shows it: the front matter as one table (a column per key), then
     the whole text through the safe markdown renderer, with a link to the file on GitHub. Built from the file (lab_map.py
     file_view), so the pop-up is the file; nothing from a run. */
  function fileView(el, title, sub, v) {
    // one row per field, label left and value right (GitHub's Preview); a list, a key block or a JSON object nests
    var rows = function (pairs) { return '<table><tbody>' + pairs.map(function (r) { return '<tr><th>' + esc(r[0]) + '</th><td>' + cell(r[1]) + '</td></tr>'; }).join("") + '</tbody></table>'; };
    var cell = function (x) {
      if (typeof x === "string" && /^\{.*\}$/.test(x)) { try { x = JSON.parse(x); } catch (e) { /* not JSON: shown as written */ } }
      if (x && typeof x === "object" && !Array.isArray(x))
        return rows(Object.keys(x).map(function (k) { return [k, Array.isArray(x[k]) ? x[k].join(", ") : typeof x[k] === "object" ? JSON.stringify(x[k]) : String(x[k])]; }));
      if (!Array.isArray(x)) return esc(x);
      return x.every(Array.isArray) ? rows(x) : '<table><tbody>' + x.map(function (y) { return '<tr><td>' + cell(y) + '</td></tr>'; }).join("") + '</tbody></table>';
    };
    var gh = v && v.github ? '<a class="v7-f-gh" href="' + esc(v.github) + '" target="_blank" rel="noopener">View on GitHub</a>' : '';
    el.innerHTML = '<h2 class="cl-pop-t">' + esc(title) + '</h2><p class="v7-a-sub">' + esc(sub) + '</p>' +
      '<div class="v7-f-bar"><code>' + esc(v && v.file || "") + '</code>' + gh + '</div>' +
      (v && (v.head || []).length ? '<div class="v7-fm">' + rows(v.head) + '</div>' : '') +
      '<div class="v7-f-body"></div>';
    // a relative link opens the linked file on GitHub, as GitHub's Preview does
    var dir = v && v.github ? v.github.replace(/[^/]*$/, "") : "";
    if (v && v.file) window.CLMarkdown.render((v.body || "").replace(/\]\((?!https?:|#|mailto:)([^)\s]+)\)/g, "](" + dir + "$1)"), el.querySelector(".v7-f-body"), document);
    else el.querySelector(".v7-f-body").innerHTML = '<p class="v7-a-sub">This skill is part of a separate plugin, so its file is not in Campaign Lab: open it on GitHub.</p>';
  }
  dash.draw("v7-agent", function (el) {
    var a = (lab().agents || []).filter(function (x) { return x.name === agentAt; })[0];
    if (!a) { el.textContent = "—"; return; }
    fileView(el, a.label, "Agent · step " + a.step, a.view);
  });

  /* V14: a skill chip in the Architecture: what the skill does, its source and the agents that use it (lab skills_info) */
  var skillAt = null;
  document.addEventListener("click", function (e) {
    var c = e.target.closest && e.target.closest("[data-skill]"); if (!c) return;
    e.stopPropagation(); skillAt = c.getAttribute("data-skill");
    var d = document.getElementById("dlg-skill"); if (d && d.showModal && !d.open) { d.showModal(); d.focus(); } dash.draw("v7-skill");
  }, true);
  dash.draw("v7-skill", function (el) {
    var k = skillAt, sk = (lab().skills_info || {})[k];
    if (!k || !sk) { el.textContent = ""; return; }
    fileView(el, k, "Skill · " + sk.source + " · used by " + (sk.used_by || []).join(", "), sk.view);
  });

  /* mock-up: a Setup or checkpoint pop-up (rail row or Architecture box): the questions asked (questions.json via the
     lab data), the user's answer and what changed. Only what the run saved; older runs say so, nothing is filled in. */
  var cpAt = null, cpArch = false;  // V64: opened from the Architecture: the general checkpoint, no run answers
  function openCp(n, arch) { cpAt = +n; cpArch = !!arch; var d = document.getElementById("dlg-cp"); if (!d) return; if (d.showModal && !d.open) { d.showModal(); d.focus(); } dash.draw("v7-cp"); }
  document.addEventListener("click", function (e) { var a = e.target.closest && e.target.closest("[data-cp]"); if (a) openCp(a.getAttribute("data-cp"), a.closest("#dlg-arch")); });
  dash.draw("v7-cp", function (el) {
    if (cpAt == null) { el.textContent = ""; return; }
    var L = lab(), f = front(), list = function (a) { return '<ul>' + a.map(function (x) { return '<li>' + x + '</li>'; }).join("") + '</ul>'; };
    if (cpArch) { el.innerHTML = '<div class="v7-cp">' + archCp(L, list) + '</div>'; return; }
    if (cpAt === 0) {
      // the questions as this run was asked them: its own campaign type fills the type-dependent ones
      var tk = typeAt(), keep = ans[tk], ti = (L.types || []).map(function (t) { return t.name; }).indexOf(f.campaign_type);
      if (tk && ti >= 0) ans[tk] = { pick: (L.types || []).map(function (_, j) { return j === ti; }), other: "" };
      var qs = screens().filter(function (s) { return !s[0].cp; });
      if (tk) { if (keep) ans[tk] = keep; else delete ans[tk]; }
      var saved = f.setup_answers || null, html = '<h2>Setup</h2><p class="sub">The questions Claude Code asks before a run starts, and this run\'s answers.</p><h3>Questions asked</h3>' +
        list([].concat.apply([], qs).map(function (q) { return esc(q.title); }));
      // old runs kept only the settings: the same clean values the dashboard shows, never raw fields
      var cal = rows("v3_calendar")[0] || {}, rs = L.run_sizes || {}, md = function (v) { return v ? String(v).charAt(0).toUpperCase() + String(v).slice(1) : ""; };
      var clean = [["Run size", f.runs ? (+f.runs === +String(rs.full).replace(/\D/g, "") ? "Full run" : +f.runs === +String(rs.quick).replace(/\D/g, "") ? "Quick run" : "Other size") + ", " + num(f.runs) + " simulation runs" : ""],
                   ["Company", f.company_name], ["Objective", f.campaign_type], ["Mode", md(f.mode)], ["Product", f.product_name],
                   ["Region", f.region], ["Time frame", cal.start && cal.end ? cal.start + " to " + cal.end : ""],
                   ["Budget", f.budget_total ? eur(f.budget_total) : ""], ["Max cost", f.ceiling_value ? eur(f.ceiling_value) + " per " + (f.max_cost_per || "MQL") : ""]]
        .filter(function (p) { return p[1]; });
      html += '<h3>Your answers</h3>' + (saved ? list(saved.map(function (a) { return '<b>' + esc(a.question || a.topic) + '</b>: ' + esc(a.answer); }))
        : list(clean.map(function (p) { return '<b>' + esc(p[0]) + '</b>: ' + esc(p[1]); })) + '<p class="none">Saved as settings, not answer by answer, in this run.</p>');
      el.innerHTML = '<div class="v7-cp">' + html + '</div>'; return;
    }
    var c = (L.checkpoints || []).filter(function (x) { return x.n === cpAt; })[0] || {}, cq = L.checkpoint_q || {};
    var row = rows("checkpoints").filter(function (x) { return x.n === cpAt; })[0] || {};
    var title = String(cq.title || "").replace("{n}", cpAt).replace("{name}", cap(c.name || ""));
    var html = '<h2>Checkpoint ' + cpAt + ' · ' + esc(c.short || "") + '</h2><p class="sub">' + esc(cq.chat_line || "") + '</p>';
    (row.showings || []).forEach(function (s, i) {
      html += (row.showings.length > 1 ? '<h3>Showing ' + (i + 1) + '</h3>' : '') +
        '<h3>Question asked</h3><p class="q">' + esc(title) + '</p>' + list((s.proposed || []).map(function (p) { return esc(p.label) + (p.recommended ? ' <i>(recommended)</i>' : ''); }).concat(["Other: type your changes"])) +
        '<h3>Your answer</h3><p class="q">' + esc(s.decision || "No answer saved") + '</p>' + (s.notes ? '<div class="ans">' + esc(s.notes) + '</div>' : '') +
        '<h3>What changed</h3>' + (s.changed && s.changed.length ? list(s.changed.map(esc)) : '<p class="none">Not recorded in this run.</p>');
    });
    if (!(row.showings || []).length) html += '<h3>Question</h3><p class="q">' + esc(title) + '</p><p class="none">This run has no answer for this checkpoint.</p>';
    el.innerHTML = '<div class="v7-cp">' + html + '</div>';
  });

  /* V64: a checkpoint as the system defines it (questions.json): what it reviews, the question, its options and what each does */
  function archCp(L, list) {
    if (cpAt === 0) return '<h2>Setup</h2><p>' + esc((L.arch_text || {}).coordinator_note || "") + '</p><p class="sub">The questions Claude Code asks before a run starts.</p><h3>Questions asked</h3>' +  // V164
      list([].concat.apply([], screens().filter(function (s) { return !s[0].cp; })).map(function (q) { return esc(q.title); }));
    var c = (L.checkpoints || []).filter(function (x) { return x.n === cpAt; })[0] || {}, cq = L.checkpoint_q || {}, ab = (cq.about || {})[cpAt] || {};
    var approve = String((cq.approve || {})[cpAt] || "").replace("Budget option {pick}", "The media planner's pick");
    var opts = [["Approve", approve]].concat(ab.also || [], [["Other", ab.other || "Type your changes"]]);
    return '<h2>Checkpoint ' + cpAt + ' · ' + esc(c.short || "") + '</h2><p class="sub">' + esc(cq.chat_line || "") + '</p>' +
      '<h3>What it reviews</h3><p>' + esc(ab.reviews || cap(c.name || "")) + '</p>' +
      '<h3>The question</h3><p class="q">' + esc(String(cq.title || "").replace("{n}", cpAt).replace("{name}", cap(c.name || ""))) + '</p>' +
      '<h3>Options</h3>' + list(opts.map(function (o) { return '<b>' + esc(o[0]) + '</b>: ' + esc(o[1]); }));
  }

  window.CO = { open: open, minimise: minimise, go: function (s, q) { inst = false; at = [s - 1, q || 0]; open(); }, pick: pick, submit: submit,
    last: function () { var S = screens(); inst = false; at = [S.length - 1, S[S.length - 1].length - 1]; open(); } };  // for checks

  /* Read-only page: the confirm ticks are locked (the header inputs are readonly in the HTML). */
  function lockTicks() { document.querySelectorAll("#dlg-confirm input[type=checkbox]").forEach(function (i) { i.disabled = true; }); }
  document.querySelectorAll("#open-confirm").forEach(function (b) { b.addEventListener("click", function () { setTimeout(lockTicks, 0); }); });

  /* In a frame that grows to fit the page (claude.ai viewer), 100vh would grow with it: size to content instead. */
  if (window.self !== window.top) document.querySelectorAll(".cl-main.v4").forEach(function (m) { m.classList.add("cl-inframe"); });

  /* Charts measure their box when drawn: redraw whenever the day-by-day box changes size. */
  var tl = document.querySelector(".v6-timeline .v3-tl"), lastH = 0, t;
  if (tl && window.ResizeObserver) new ResizeObserver(function () {
    if (Math.abs(tl.clientHeight - lastH) < 4) return; lastH = tl.clientHeight;
    clearTimeout(t); t = setTimeout(function () { dispatchEvent(new Event("resize")); }, 40);
  }).observe(tl);
  /* Inputs are display only: a cut-off field shows its full text in a small drop-down on hover, focus or tap. */
  function markCut() {
    document.querySelectorAll(".v4-f").forEach(function (box) {
      var rb = box.getBoundingClientRect(); box.classList.toggle("v9-right", rb.left + rb.width / 2 > innerWidth / 2);  // V195: tag fields too
      var tf = box.querySelector(".v4-val[data-more]");
      if (tf) {  // V195: a tag field's "+N more": the same drop-down, only the hidden pieces, one per line
        var hid = []; try { hid = JSON.parse(tf.getAttribute("data-more") || "[]"); } catch (e) { hid = []; }
        var dd = box.querySelector(":scope > .v9-full");
        box.classList.toggle("v9-cut", hid.length > 0);
        if (!hid.length) { if (dd) dd.remove(); box.classList.remove("v9-open"); return; }
        if (!dd) { dd = document.createElement("div"); dd.className = "v9-full"; dd.setAttribute("role", "tooltip"); box.appendChild(dd); }
        dd.replaceChildren.apply(dd, hid.map(function (x) { var d = document.createElement("div"); d.textContent = x; return d; }));
        var rowBottom = [].reduce.call(document.querySelectorAll(".v4-inputs .v4-f"), function (m, x) {  // V195: open below the whole row
          var r = x.getBoundingClientRect(); return x.offsetParent && Math.abs(r.top - rb.top) < 4 ? Math.max(m, r.bottom) : m;
        }, rb.bottom);
        dd.style.top = Math.round(rowBottom - rb.top + 6) + "px";
        return;
      }
      var el = box.querySelector("input, select"); if (!el) return;
      var text = el.tagName === "SELECT" ? ((el.selectedOptions || [])[0] || {}).textContent || "" : el.value;
      var cut = el.scrollWidth > el.clientWidth + 1, pop = box.querySelector(".v9-full");
      box.classList.toggle("v9-cut", cut);
      var r = box.getBoundingClientRect(); box.classList.toggle("v9-right", r.left + r.width / 2 > innerWidth / 2);
      if (!cut) { if (pop) pop.remove(); box.classList.remove("v9-open"); return; }
      if (el.title) { text = el.title; el.removeAttribute("title"); }  // one tooltip: the drop-down, not the browser's too
      if (!pop) { pop = document.createElement("div"); pop.className = "v9-full"; pop.setAttribute("role", "tooltip"); box.appendChild(pop); }
      pop.textContent = text;
    });
  }
  document.addEventListener("click", function (e) {
    var box = e.target.closest && e.target.closest(".v4-f.v9-cut");
    document.querySelectorAll(".v4-f.v9-open").forEach(function (b) { if (b !== box) b.classList.remove("v9-open"); });
    // a tap on the label (Region's tags) would also click its input: one toggle, not two (V75)
    if (box && (box.querySelector("input") || (e.target.closest && e.target.closest(".v10-more")))) {  // V195: the pill opens it too
      e.preventDefault(); box.classList.toggle("v9-open");
      var m = box.querySelector(".v10-more"); if (m) m.setAttribute("aria-expanded", box.classList.contains("v9-open"));
    }
  });
  document.addEventListener("keydown", function (e) {  // V195: Escape closes an open drop-down
    if (e.key === "Escape") document.querySelectorAll(".v4-f.v9-open").forEach(function (b) { b.classList.remove("v9-open"); });
  });
  dash.onData(function () { requestAnimationFrame(function () { requestAnimationFrame(markCut); }); });
  addEventListener("resize", function () { requestAnimationFrame(markCut); });
})();
