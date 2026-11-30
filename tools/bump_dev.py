#!/usr/bin/env python3
"""Dev versions (rules.md, V19): every commit on a dev branch gets the next dev number, so `claude plugin update`
always picks it up (the plugin cache is keyed by version).

Usage:  python3 tools/bump_dev.py           1.1.0-dev -> 1.1.0-dev.1, 1.1.0-dev.4 -> 1.1.0-dev.5
"""
import json
import os
import re
import sys

PLUGIN_JSON = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "plugins", "campaign-lab",
                           ".claude-plugin", "plugin.json")
DEV = re.compile(r"^(\d+\.\d+\.\d+-dev)(?:\.(\d+))?$")


def next_dev(version):
    m = DEV.match(version)
    if not m:
        raise SystemExit("%s is not a dev version (x.y.z-dev or x.y.z-dev.N): releases are set by hand" % version)
    return "%s.%d" % (m.group(1), int(m.group(2) or 0) + 1)


def main():
    text = open(PLUGIN_JSON, encoding="utf-8").read()
    old = json.loads(text)["version"]
    new = next_dev(old)
    with open(PLUGIN_JSON, "w", encoding="utf-8") as f:
        f.write(text.replace('"version": "%s"' % old, '"version": "%s"' % new, 1))
    print("%s -> %s" % (old, new))


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        assert next_dev("1.1.0-dev") == "1.1.0-dev.1" and next_dev("1.1.0-dev.9") == "1.1.0-dev.10"
        print("ok")
    else:
        main()
