/* Campaign Lab: safe markdown renderer (dashboard-plan.md, section 0, limit 5).
 *
 * Report text is data, never markup. This renderer never uses innerHTML, outerHTML,
 * insertAdjacentHTML, document.write or d3's .html(): it parses the markdown into a small tree
 * (parse) and builds DOM nodes with createElement and text nodes (render).
 * Links open only when they start with https:// or http://; any other link is shown as text.
 *
 * Supported: headings, paragraphs, bullet and numbered lists (nested by indent), tables,
 * blockquotes, fenced code, horizontal rules, **bold**, *italic*, `code`, [text](url), <url>,
 * bare https:// and http:// addresses.
 * Anything else stays plain text.
 */
(function (root) {
  "use strict";

  function isWebUrl(u) {
    return typeof u === "string" && /^https?:\/\//i.test(u);
  }

  // ------------------------------------------------------------------ inline

  function parseInline(text) {
    var out = [];
    var buf = "";
    var i = 0;
    function flush() {
      if (buf) { out.push({ type: "text", text: buf }); buf = ""; }
    }
    while (i < text.length) {
      var ch = text[i];
      var rest = text.slice(i);
      var m;
      if (ch === "\\" && i + 1 < text.length && /[\\`*_\[\]()#|<>!-]/.test(text[i + 1])) {
        buf += text[i + 1]; i += 2; continue;
      }
      if (ch === "`" && (m = /^`([^`]+)`/.exec(rest))) {
        flush(); out.push({ type: "code", text: m[1] }); i += m[0].length; continue;
      }
      if (ch === "*" && (m = /^\*\*([^*]+(?:\*(?!\*)[^*]*)*)\*\*/.exec(rest))) {
        flush(); out.push({ type: "strong", children: parseInline(m[1]) }); i += m[0].length; continue;
      }
      if (ch === "*" && (m = /^\*([^*\s][^*]*)\*/.exec(rest))) {
        flush(); out.push({ type: "em", children: parseInline(m[1]) }); i += m[0].length; continue;
      }
      if (ch === "[" && (m = /^\[([^\]]+)\]\(([^)\s]+)\)/.exec(rest))) {
        flush();
        out.push({ type: "link", href: m[2], safe: isWebUrl(m[2]), children: parseInline(m[1]) });
        i += m[0].length; continue;
      }
      if (ch === "<" && (m = /^<(https?:\/\/[^>\s]+)>/i.exec(rest))) {
        flush();
        out.push({ type: "link", href: m[1], safe: true, children: [{ type: "text", text: m[1] }] });
        i += m[0].length; continue;
      }
      if ((ch === "h" || ch === "H") && (i === 0 || /[\s(]/.test(text[i - 1])) &&
          (m = /^https?:\/\/[^\s<>()\[\]]+/i.exec(rest))) {
        var url = m[0].replace(/[.,;:!?'"]+$/, "");
        flush();
        out.push({ type: "link", href: url, safe: true, children: [{ type: "text", text: url }] });
        i += url.length; continue;
      }
      buf += ch; i += 1;
    }
    flush();
    return out;
  }

  // ------------------------------------------------------------------ blocks

  var RE_FENCE = /^\s*(```|~~~)/;
  var RE_HEADING = /^(#{1,6})\s+(.*?)\s*#*\s*$/;
  var RE_HR = /^\s*([-*_])(\s*\1){2,}\s*$/;
  var RE_LIST = /^(\s*)([-*+]|\d+[.)])\s+(.*)$/;
  var RE_QUOTE = /^\s*>\s?(.*)$/;
  var RE_TABLE_SEP = /^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$/;

  function splitRow(line) {
    var s = line.trim();
    if (s.charAt(0) === "|") s = s.slice(1);
    if (s.charAt(s.length - 1) === "|" && s.charAt(s.length - 2) !== "\\") s = s.slice(0, -1);
    var cells = [];
    var cur = "";
    for (var i = 0; i < s.length; i++) {
      if (s[i] === "\\" && s[i + 1] === "|") { cur += "|"; i++; continue; }
      if (s[i] === "|") { cells.push(cur.trim()); cur = ""; continue; }
      cur += s[i];
    }
    cells.push(cur.trim());
    return cells;
  }

  function indentOf(s) {
    var m = /^(\s*)/.exec(s);
    return m[1].replace(/\t/g, "    ").length;
  }

  function parseList(lines, start) {
    // Returns [node, nextIndex]. Items deeper than the first item's indent nest.
    var first = RE_LIST.exec(lines[start]);
    var base = indentOf(first[1]);
    var ordered = /\d/.test(first[2]);
    var node = { type: "list", ordered: ordered, items: [] };
    var i = start;
    while (i < lines.length) {
      var line = lines[i];
      if (!line.trim()) {
        // A blank line ends the list unless the next line continues it.
        var nx = lines[i + 1];
        var nm = nx !== undefined ? RE_LIST.exec(nx) : null;
        if (nm && (indentOf(nx) > base || /\d/.test(nm[2]) === ordered)) { i++; continue; }
        break;
      }
      var m = RE_LIST.exec(line);
      var ind = indentOf(line);
      if (m && ind === base && /\d/.test(m[2]) !== ordered) break; // other list type: new list
      if (m && ind === base) {
        node.items.push({ text: m[3], children: [] });
        i++;
        continue;
      }
      if (m && ind > base && node.items.length) {
        var sub = parseList(lines, i);
        node.items[node.items.length - 1].children.push(sub[0]);
        i = sub[1];
        continue;
      }
      if (!m && ind > base && node.items.length && RE_FENCE.test(line)) {
        // A fenced code block inside the item (indented under it): a code block in the item, as GitHub shows it.
        var f = RE_FENCE.exec(line)[1], code = [];
        i++;
        while (i < lines.length && lines[i].trim().indexOf(f) !== 0) { code.push(lines[i].slice(Math.min(ind, indentOf(lines[i])))); i++; }
        i++;
        node.items[node.items.length - 1].children.push({ type: "code", text: code.join("\n") });
        continue;
      }
      if (!m && ind > base && node.items.length) {
        // Continuation line of the last item; after its sub-list, a paragraph below that list (as GitHub shows it).
        var last = node.items[node.items.length - 1], tail = last.children[last.children.length - 1];
        if (!last.children.length) last.text += " " + line.trim();
        else if (tail.type === "paragraph" && tail.text != null) tail.text += " " + line.trim();
        else last.children.push({ type: "paragraph", text: line.trim() });
        i++;
        continue;
      }
      break;
    }
    node.items.forEach(function (it) {
      it.inlines = parseInline(it.text); delete it.text;
      it.children.forEach(function (c) { if (c.type === "paragraph" && c.text != null) { c.inlines = parseInline(c.text); delete c.text; } });
    });
    return [node, i];
  }

  function parse(md) {
    var lines = String(md == null ? "" : md).replace(/\r\n?/g, "\n").split("\n");
    var blocks = [];
    var i = 0;
    while (i < lines.length) {
      var line = lines[i];
      var m;
      if (!line.trim()) { i++; continue; }
      if ((m = RE_FENCE.exec(line))) {
        var fence = m[1];
        var code = [];
        i++;
        while (i < lines.length && lines[i].trim().indexOf(fence) !== 0) { code.push(lines[i]); i++; }
        i++;
        blocks.push({ type: "code", text: code.join("\n") });
        continue;
      }
      if ((m = RE_HEADING.exec(line))) {
        blocks.push({ type: "heading", level: m[1].length, inlines: parseInline(m[2]) });
        i++; continue;
      }
      if (RE_HR.test(line)) {
        blocks.push({ type: "hr" }); i++; continue;
      }
      if (line.indexOf("|") !== -1 && i + 1 < lines.length && RE_TABLE_SEP.test(lines[i + 1])) {
        var head = splitRow(line).map(parseInline);
        var rows = [];
        i += 2;
        while (i < lines.length && lines[i].trim() && lines[i].indexOf("|") !== -1) {
          rows.push(splitRow(lines[i]).map(parseInline));
          i++;
        }
        blocks.push({ type: "table", head: head, rows: rows });
        continue;
      }
      if (RE_QUOTE.test(line)) {
        var q = [];
        while (i < lines.length && (m = RE_QUOTE.exec(lines[i]))) { q.push(m[1]); i++; }
        blocks.push({ type: "quote", children: parse(q.join("\n")) });
        continue;
      }
      if (RE_LIST.test(line)) {
        var res = parseList(lines, i);
        blocks.push(res[0]);
        i = res[1];
        continue;
      }
      var para = [];
      while (i < lines.length && lines[i].trim() && !RE_HEADING.test(lines[i]) &&
             !RE_FENCE.test(lines[i]) && !RE_LIST.test(lines[i]) && !RE_QUOTE.test(lines[i]) &&
             !(lines[i].indexOf("|") !== -1 && i + 1 < lines.length && RE_TABLE_SEP.test(lines[i + 1]))) {
        para.push(lines[i].trim());
        i++;
      }
      blocks.push({ type: "paragraph", inlines: parseInline(para.join(" ")) });
    }
    return blocks;
  }

  // ------------------------------------------------------------------ render

  function renderInlines(doc, parent, inlines) {
    inlines.forEach(function (n) {
      var e;
      if (n.type === "text") {
        parent.appendChild(doc.createTextNode(n.text));
        return;
      }
      if (n.type === "code") {
        e = doc.createElement("code");
        e.textContent = n.text;
      } else if (n.type === "strong" || n.type === "em") {
        e = doc.createElement(n.type);
        renderInlines(doc, e, n.children);
      } else if (n.type === "link") {
        if (n.safe) {
          e = doc.createElement("a");
          e.setAttribute("href", n.href);
          e.setAttribute("target", "_blank");
          e.setAttribute("rel", "noopener noreferrer");
          renderInlines(doc, e, n.children);
        } else {
          // Not a web link (a local path, a fragment, javascript:...): plain text only.
          e = doc.createElement("span");
          e.className = "cl-md-nolink";
          renderInlines(doc, e, n.children);
          e.appendChild(doc.createTextNode(" (" + n.href + ")"));
        }
      } else {
        return;
      }
      parent.appendChild(e);
    });
  }

  function renderBlocks(doc, parent, blocks) {
    blocks.forEach(function (b) {
      var e;
      if (b.type === "heading") {
        // Report headings sit below the page's own: h1 -> h3 ... capped at h6.
        e = doc.createElement("h" + Math.min(6, b.level + 2));
        renderInlines(doc, e, b.inlines);
      } else if (b.type === "paragraph") {
        e = doc.createElement("p");
        renderInlines(doc, e, b.inlines);
      } else if (b.type === "code") {
        e = doc.createElement("pre");
        var c = doc.createElement("code");
        c.textContent = b.text;
        e.appendChild(c);
      } else if (b.type === "hr") {
        e = doc.createElement("hr");
      } else if (b.type === "quote") {
        e = doc.createElement("blockquote");
        renderBlocks(doc, e, b.children);
      } else if (b.type === "list") {
        e = doc.createElement(b.ordered ? "ol" : "ul");
        b.items.forEach(function (it) {
          var li = doc.createElement("li");
          renderInlines(doc, li, it.inlines);
          renderBlocks(doc, li, it.children);
          e.appendChild(li);
        });
      } else if (b.type === "table") {
        var wrap = doc.createElement("div");
        wrap.className = "cl-md-table";
        var t = doc.createElement("table");
        var th = doc.createElement("thead");
        var tr = doc.createElement("tr");
        b.head.forEach(function (cell) {
          var x = doc.createElement("th");
          renderInlines(doc, x, cell);
          tr.appendChild(x);
        });
        th.appendChild(tr);
        t.appendChild(th);
        var tb = doc.createElement("tbody");
        b.rows.forEach(function (row) {
          var r = doc.createElement("tr");
          row.forEach(function (cell) {
            var x = doc.createElement("td");
            renderInlines(doc, x, cell);
            r.appendChild(x);
          });
          tb.appendChild(r);
        });
        t.appendChild(tb);
        wrap.appendChild(t);
        e = wrap;
      } else {
        return;
      }
      parent.appendChild(e);
    });
  }

  function render(md, container, doc) {
    doc = doc || container.ownerDocument || root.document;
    var box = doc.createElement("div");
    box.className = "cl-md";
    renderBlocks(doc, box, parse(md));
    container.appendChild(box);
    return box;
  }

  var api = { parse: parse, parseInline: parseInline, render: render, isWebUrl: isWebUrl };
  if (typeof module !== "undefined" && module.exports) {
    module.exports = api;
  } else {
    root.CLMarkdown = api;
  }
})(typeof window !== "undefined" ? window : this);
