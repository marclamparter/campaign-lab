#!/usr/bin/env python3
"""Release step: retake the README screenshots from the built demo, docs/demo/index.html (rules.md, V72).

docs/dashboard.png is the front page, docs/architecture.png the Architecture pop-up, both 1440 wide and tall enough to show
all of it (at least 1000) in headless Chrome. Writes docs/screenshots.json with the demo's sha256 and each picture's, so tests/test_readme.py fails when
the demo was rebuilt and the pictures were not retaken. Run it after tools/build_demo.py.

Usage:  python3 tools/screenshots.py
"""
import base64
import hashlib
import json
import os
import sys
import time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "plugins", "campaign-lab", "dashboard", "v7-publish"))
import browser  # noqa: E402
from overlap import CHROME  # noqa: E402

DEMO = os.path.join(REPO, "docs", "demo", "index.html")
RECORD = os.path.join(REPO, "docs", "screenshots.json")
W, H = 1440, 1000
READY = "!!document.querySelector('.cl-cp-row') && !document.querySelector('.cl-main.page-loading')"
SHOTS = [("dashboard.png", None),  # (file, (click, ready when)) on the default run
         ("architecture.png", ("document.getElementById('open-arch').click()",
                               "!!document.querySelector('#dlg-arch[open] [data-agent]')"))]
# the whole page (console bar included) and the whole open pop-up (its margin is 48 px above and below)
HEIGHT = ("Math.max(document.documentElement.scrollHeight, "
          "...[...document.querySelectorAll('dialog[open]')].map(d => d.scrollHeight + 96))")


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def shoot(b, name, action):
    ctx = b.send("Target.createBrowserContext")["browserContextId"]
    t = b.send("Target.createTarget", {"url": "about:blank", "newWindow": True, "browserContextId": ctx,
                                       "width": W, "height": H})["targetId"]
    try:
        s = b.send("Target.attachToTarget", {"targetId": t, "flatten": True})["sessionId"]
        b.send("Emulation.setDeviceMetricsOverride", {"width": W, "height": H, "deviceScaleFactor": 1, "mobile": False}, s)
        ev = lambda e: b.send("Runtime.evaluate", {"expression": e, "returnByValue": True, "awaitPromise": True},
                              s)["result"].get("value")
        b.send("Page.navigate", {"url": "file://" + DEMO}, s)
        for click, step in [(None, READY)] + ([action] if action else []):
            if click:
                ev(click)
            for _ in range(80):
                if ev(step):
                    break
                time.sleep(.25)
            else:
                raise SystemExit("%s: the page never got ready (%s)" % (name, step))
        ev("document.fonts.ready.then(() => true)")
        h = H
        for _ in range(5):  # a taller window can lay the pop-up out taller: grow until it fits
            time.sleep(1)  # transitions and the dialog's fade settle
            need = max(H, ev(HEIGHT))
            if need <= h:
                break
            h = need
            b.send("Emulation.setDeviceMetricsOverride", {"width": W, "height": h, "deviceScaleFactor": 1, "mobile": False}, s)
        data = base64.b64decode(b.send("Page.captureScreenshot", {"format": "png"}, s)["data"])
    finally:
        b.send("Target.closeTarget", {"targetId": t})
        b.send("Target.disposeBrowserContext", {"browserContextId": ctx})
    with open(os.path.join(REPO, "docs", name), "wb") as f:
        f.write(data)


def main():
    b = browser.Browser(CHROME)
    try:
        for name, action in SHOTS:
            shoot(b, name, action)
    finally:
        b.close()
    rec = {"demo": sha(DEMO), "files": {n: sha(os.path.join(REPO, "docs", n)) for n, _ in SHOTS}}
    with open(RECORD, "w", encoding="utf-8") as f:
        json.dump(rec, f, indent=2)
        f.write("\n")
    print("docs/dashboard.png and docs/architecture.png retaken from docs/demo/index.html")


if __name__ == "__main__":
    main()
