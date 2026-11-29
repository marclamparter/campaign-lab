#!/usr/bin/env python3
"""Campaign Lab connections (plain code, standard library only).

A company's connections are listed in companies/<company>/connections.md (a ```json connections
block: channels to include or exclude, data sources, outputs). Keys and webhook URLs are never
in that file: it names them (e.g. "ACME_WEBHOOK_URL"), and their values live only in
secrets.local.env in the project root (gitignored and export-ignored). Only this script reads
that file, inside its own process; it never prints a value, and the project's guard hook blocks
any tool call that names the file.

Three kinds:
  connector  a Claude connector the user signed in to with /mcp (HubSpot, Supermetrics, Ahrefs,
             Slack, ...). The default. No key in the project; agents use it in their session.
  api_key    a data source read with a key from secrets.local.env (a fetcher in FETCHERS).
  webhook    an output: sends to a URL from secrets.local.env, only with --yes (the user's yes).

Usage:
  python3 scripts/connect.py status <company> [--run runs/<run>]
        check every connection; with --run, write runs/<run>/raw/connections.json (statuses only)
  python3 scripts/connect.py add-key <NAME>
        add an empty NAME= line to secrets.local.env for the user to fill in (never the value)
  python3 scripts/connect.py send <company> <output-name> --run runs/<run> --yes
        send that output (a webhook: the run's summary and dashboard link)

A missing or failing key is not an error for the run: its status says so, and the agents that
would use it fall back to public research and say so (CLAUDE.md, Connections).

Adding a data source: write fetch_<name>(secret, source, run_dir) that returns a dict of rows
(read-only calls, totals only, no personal data), add it to FETCHERS, and list the source in
connections.md with "kind": "api_key", "fetcher": "<name>", "key": "<COMPANY>_<NAME>_KEY".
See README.md, Connections.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths  # noqa: E402
ROOT = paths.project()
SECRETS = "secrets.local.env"
KINDS = ("connector", "api_key", "webhook")
NAME_RE = re.compile(r"^[A-Z][A-Z0-9_]{2,63}$")
USAGE = __doc__.split("Usage:\n", 1)[1].split("\n\n", 1)[0]


class ConnectError(Exception):
    pass


def now():
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")


# ---------------------------------------------------------------- files

def load_secrets(root=ROOT):
    """NAME -> value from secrets.local.env; empty values (a placeholder line) are left out."""
    path = os.path.join(root, SECRETS)
    out = {}
    if not os.path.exists(path):
        return out
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        v = v.strip().strip('"').strip("'")
        if v:
            out[k.strip()] = v
    return out


def load_connections(company, root=ROOT):
    """The company's connections.md block, or None when it has none yet (Setup asks once)."""
    path = os.path.join(root, "companies", company, "connections.md")
    if not os.path.exists(path):
        return None
    m = re.search(r"```json connections\n(.*?)\n```", open(path, encoding="utf-8").read(), re.S)
    if not m:
        raise ConnectError("companies/%s/connections.md has no ```json connections block" % company)
    cfg = json.loads(m.group(1))
    for item in (cfg.get("sources") or []) + (cfg.get("outputs") or []):
        if item.get("kind") not in KINDS:
            raise ConnectError("connection %r: kind must be one of %s" % (item.get("name"), ", ".join(KINDS)))
        if item["kind"] != "connector" and not NAME_RE.match(item.get("key") or ""):
            raise ConnectError("connection %r: 'key' must name a line in %s, e.g. ACME_WEBHOOK_URL"
                               % (item.get("name"), SECRETS))
    return cfg


def redact(text, secrets):
    """Text with every secret value replaced: for anything this script prints or saves."""
    text = str(text)
    for v in sorted(secrets.values(), key=len, reverse=True):
        if len(v) >= 6:
            text = text.replace(v, "[redacted]")
    return text


# ---------------------------------------------------------------- data sources (api_key) and outputs

def fetch_example(secret, source, run_dir):
    """The pattern for a data source: one read-only call with the key, totals only, no personal data.
    Not wired to a real service; copy it for one and list it in FETCHERS."""
    raise ConnectError("the example fetcher has no service behind it")


FETCHERS = {"example": fetch_example}


def summary_of(run_dir):
    """What a webhook sends: the run, its one-line recommendation, its summary lines, its dashboard link."""
    def load(name):
        p = os.path.join(run_dir, name)
        return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    rec, st = load("10-recommendation.json"), load("state.json")
    return {"run": st.get("run") or os.path.basename(run_dir), "company": st.get("company"),
            "recommendation": rec.get("headline"), "summary": rec.get("summary") or [],
            "dashboard": (st.get("dashboard") or {}).get("url"), "sent": now(), "from": "Campaign Lab"}


def send_webhook(url, payload, timeout=20):
    req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), method="POST",
                                 headers={"Content-Type": "application/json", "User-Agent": "campaign-lab-connect/1"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status


# ---------------------------------------------------------------- commands

def status(company, run_dir=None, root=ROOT):
    """Every connection's status, never a value: only whether its key is there."""
    cfg = load_connections(company, root)
    secrets = load_secrets(root)
    out = {"company": company, "checked": now(), "asked": cfg is not None,
           "channels": (cfg or {}).get("channels") or {"include": [], "exclude": []}, "sources": [], "outputs": []}
    for group in ("sources", "outputs"):
        for item in (cfg or {}).get(group) or []:
            row = {"name": item.get("name"), "kind": item["kind"], "feeds": item.get("feeds") or [], "key": item.get("key")}
            if item["kind"] == "connector":
                row.update(ok=None, status="connector: used in the session where the user signed in (/mcp)")
            elif item.get("key") not in secrets:
                row.update(ok=False, status="key missing: public research instead" if group == "sources"
                           else "key missing: not sent")
            else:
                row.update(ok=True, status="key present")
            out[group].append(row)
    if run_dir:
        os.makedirs(os.path.join(run_dir, "raw"), exist_ok=True)
        text = redact(json.dumps(out, ensure_ascii=False, indent=1), secrets)
        open(os.path.join(run_dir, "raw", "connections.json"), "w", encoding="utf-8").write(text + "\n")
    return out


def add_key(name, root=ROOT):
    if not NAME_RE.match(name):
        raise ConnectError("key names are capitals, digits and _, e.g. ACME_WEBHOOK_URL")
    path = os.path.join(root, SECRETS)
    lines = open(path, encoding="utf-8").read().splitlines() if os.path.exists(path) else [
        "# Campaign Lab keys: one NAME=value per line. Never commit or share this file."]
    if any(l.split("=", 1)[0].strip() == name for l in lines):
        return "%s already has a %s line" % (SECRETS, name)
    lines.append(name + "=")
    open(path, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    os.chmod(path, 0o600)
    return "added an empty %s line to %s: fill in the value there, not in the chat" % (name, SECRETS)


def send(company, output, run_dir, yes=False, root=ROOT):
    """Send one output (a webhook). Only with yes=True: the user said yes to this send."""
    cfg = load_connections(company, root) or {}
    item = next((o for o in cfg.get("outputs") or [] if o.get("name") == output), None)
    if not item:
        raise ConnectError("no output %r in companies/%s/connections.md" % (output, company))
    if item["kind"] != "webhook":
        raise ConnectError("output %r is a %s; this script sends webhooks only" % (output, item["kind"]))
    if not yes:
        raise ConnectError("not sent: a send needs the user's yes (--yes)")
    secrets = load_secrets(root)
    url = secrets.get(item["key"])
    result = {"name": output, "kind": "webhook", "at": now()}
    if not url:
        result.update(ok=False, status="key missing: not sent")
    elif not (url.startswith("https://") or re.match(r"^http://(127\.0\.0\.1|localhost)[:/]", url)):  # local only for tests
        result.update(ok=False, status="not sent: the webhook URL must start with https://")
    else:
        try:
            code = send_webhook(url, summary_of(run_dir))
            result.update(ok=200 <= code < 300, status="sent, HTTP %d" % code)
        except (urllib.error.URLError, OSError, ValueError) as e:
            result.update(ok=False, status=redact("failed: %s" % e, secrets))
    log = os.path.join(run_dir, "raw", "connections-sent.json")
    os.makedirs(os.path.dirname(log), exist_ok=True)
    rows = json.load(open(log, encoding="utf-8")) if os.path.exists(log) else []
    rows.append(result)
    open(log, "w", encoding="utf-8").write(redact(json.dumps(rows, ensure_ascii=False, indent=1), secrets) + "\n")
    return result


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    opt = lambda k: a[a.index(k) + 1] if k in a[:-1] else None
    try:
        if a[:1] == ["status"] and len(a) >= 2:
            run = opt("--run")
            out = status(a[1], os.path.join(ROOT, run) if run else None)
            if not out["asked"]:
                print("%s: no connections.md yet (Setup asks once): public research only" % a[1])
            for row in out["sources"] + out["outputs"]:
                print("%-24s %-9s %s" % (row["name"], row["kind"], row["status"]))
            if out["channels"].get("exclude"):
                print("channels excluded: %s" % ", ".join(out["channels"]["exclude"]))
        elif a[:1] == ["add-key"] and len(a) >= 2:
            print(add_key(a[1]))
        elif a[:1] == ["send"] and len(a) >= 3 and opt("--run"):
            r = send(a[1], a[2], os.path.join(ROOT, opt("--run")), yes="--yes" in a)
            print("%s: %s" % (r["name"], r["status"]))
            return 0 if r["ok"] else 1
        else:
            print(USAGE)
            return 2
    except (ConnectError, ValueError) as e:
        print("connect: %s" % e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
