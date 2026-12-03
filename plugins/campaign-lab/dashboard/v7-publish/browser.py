"""One shared headless Chrome per process for the page checks (plain code, standard library only).

overlap.chrome() used to start a new Chrome for every check (`--dump-dom` with a window size and a virtual-time
budget). This keeps one Chrome open per process and runs each check as a new tab over the DevTools protocol on a
pipe (`--remote-debugging-pipe`: JSON messages ending in a NUL byte, Chrome reads fd 3 and writes fd 4). Each check
is a new window of the command line's --window-size (so the same viewport, 87 px less high than the window, and the
same 800x600 screen), in its own browser context, with the same virtual-time budget (Emulation.setVirtualTimePolicy,
pauseIfNetworkFetchesPending), and returns the same DOM.
Set CL_CHROME_PER_CHECK=1 to start one Chrome per check as before (to compare the two).
"""
import atexit
import json
import os
import shutil
import subprocess
import tempfile
import threading

FLAGS = ["--headless=new", "--disable-gpu", "--allow-file-access-from-files", "--no-first-run",
         "--no-default-browser-check", "--disable-background-networking", "--remote-debugging-pipe",
         # every check is a visible, focused window: no paused requestAnimationFrame or throttled timers in a tab
         "--disable-background-timer-throttling", "--disable-renderer-backgrounding",
         "--disable-backgrounding-occluded-windows"]


class Browser:
    def __init__(self, chrome):
        self.profile = tempfile.mkdtemp(prefix="cl-chrome-")
        to_chrome_r, self.to_chrome = os.pipe()
        self.from_chrome, from_chrome_w = os.pipe()

        def fds():  # in the child: Chrome reads commands on fd 3 and writes replies on fd 4
            os.dup2(to_chrome_r, 3)
            os.dup2(from_chrome_w, 4)
        self.proc = subprocess.Popen([chrome] + FLAGS + ["--user-data-dir=" + self.profile, "about:blank"],
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, preexec_fn=fds,
                                     close_fds=False, start_new_session=True)
        os.close(to_chrome_r)
        os.close(from_chrome_w)
        self.lock, self.next_id, self.waiting, self.events = threading.Lock(), 0, {}, {}
        threading.Thread(target=self.read, daemon=True).start()
        atexit.register(self.close)

    def read(self):
        buf = b""
        while True:
            chunk = os.read(self.from_chrome, 1 << 16)
            if not chunk:
                break
            buf += chunk
            while b"\0" in buf:
                raw, buf = buf.split(b"\0", 1)
                msg = json.loads(raw)
                if "id" in msg:
                    slot = self.waiting.pop(msg["id"], None)
                    if slot:
                        slot[1].append(msg)
                        slot[0].set()
                else:
                    ev = self.events.get((msg.get("sessionId"), msg.get("method")))
                    if ev:
                        ev.set()
        for slot in list(self.waiting.values()):  # Chrome is gone: wake everyone
            slot[0].set()

    def send(self, method, params=None, session=None, timeout=60):
        with self.lock:
            self.next_id += 1
            i = self.next_id
            slot = (threading.Event(), [])
            self.waiting[i] = slot
            msg = {"id": i, "method": method, "params": params or {}}
            if session:
                msg["sessionId"] = session
            os.write(self.to_chrome, json.dumps(msg).encode() + b"\0")
        if not slot[0].wait(timeout) or not slot[1]:
            raise TimeoutError(method)
        if "error" in slot[1][0]:
            raise RuntimeError("%s: %s" % (method, slot[1][0]["error"]))
        return slot[1][0].get("result") or {}

    def dump_dom(self, url, width, height, budget_ms, timeout):
        """The page's DOM after budget_ms of virtual time, as `chrome --dump-dom` prints it; None on a timeout."""
        ctx = self.send("Target.createBrowserContext")["browserContextId"]  # its own renderer: checks run side by side
        target = self.send("Target.createTarget", {"url": "about:blank", "newWindow": True, "browserContextId": ctx,
                                                   "width": width, "height": height})["targetId"]
        try:
            s = self.send("Target.attachToTarget", {"targetId": target, "flatten": True})["sessionId"]
            done = threading.Event()
            self.events[(s, "Emulation.virtualTimeBudgetExpired")] = done
            self.send("Emulation.setFocusEmulationEnabled", {"enabled": True}, s)
            self.send("Emulation.setVirtualTimePolicy", {"policy": "pause"}, s)
            self.send("Page.navigate", {"url": url}, s)
            self.send("Emulation.setVirtualTimePolicy", {"policy": "pauseIfNetworkFetchesPending",
                                                         "budget": budget_ms}, s)
            if not done.wait(timeout):
                return None
            r = self.send("Runtime.evaluate", {"expression": "document.documentElement.outerHTML",
                                               "returnByValue": True}, s)
            return "<!DOCTYPE html>\n" + r["result"]["value"]
        except TimeoutError:
            return None
        finally:
            self.events = {k: v for k, v in self.events.items() if k[0] != locals().get("s")}
            try:
                self.send("Target.closeTarget", {"targetId": target}, timeout=10)
                self.send("Target.disposeBrowserContext", {"browserContextId": ctx}, timeout=10)
            except (TimeoutError, RuntimeError, OSError):
                pass

    def tab(self, url, width, height, ready, timeout=30):
        """A new window at width x height in its own context, on url, once the JS expression `ready` is true. Waits are
        conditions, never sleeps (V73): Tab.wait polls an expression until it holds. Close it with Tab.close()."""
        return Tab(self, url, width, height, ready, timeout)

    def close(self):
        try:
            self.proc.kill()
            self.proc.wait(5)
        except Exception:
            pass
        shutil.rmtree(self.profile, True)


class Tab:
    def __init__(self, b, url, width, height, ready, timeout):
        self.b = b
        self.ctx = b.send("Target.createBrowserContext")["browserContextId"]
        self.target = b.send("Target.createTarget", {"url": "about:blank", "newWindow": True, "browserContextId": self.ctx,
                                                     "width": width, "height": height})["targetId"]
        try:
            self.s = b.send("Target.attachToTarget", {"targetId": self.target, "flatten": True})["sessionId"]
            b.send("Emulation.setFocusEmulationEnabled", {"enabled": True}, self.s)
            b.send("Emulation.setDeviceMetricsOverride", {"width": width, "height": height, "deviceScaleFactor": 1,
                                                           "mobile": False}, self.s)
            b.send("Page.navigate", {"url": url}, self.s)
            self.wait(ready, timeout)
        except BaseException:
            self.close()
            raise

    def ev(self, expr):
        r = self.b.send("Runtime.evaluate", {"expression": expr, "returnByValue": True, "awaitPromise": True}, self.s)
        if "exceptionDetails" in r:
            raise RuntimeError("%s: %s" % (expr[:80], r["exceptionDetails"].get("exception", {}).get("description")))
        return r["result"].get("value")

    def wait(self, expr, timeout=30):
        """Poll until expr is true in the page (an exception counts as not yet); TimeoutError names it."""
        import time
        end = time.monotonic() + timeout
        while True:
            try:
                if self.ev(expr):
                    return
            except RuntimeError:
                pass
            if time.monotonic() > end:
                raise TimeoutError("never true: " + expr)
            time.sleep(.05)

    def close(self):
        for m, p in (("Target.closeTarget", {"targetId": self.target}), ("Target.disposeBrowserContext", {"browserContextId": self.ctx})):
            try:
                self.b.send(m, p, timeout=10)
            except (TimeoutError, RuntimeError, OSError):
                pass


_shared, _start = None, threading.Lock()


def shared(chrome):
    """This process's Chrome (started on first use; a crashed one is started again)."""
    global _shared
    with _start:
        if _shared is None or _shared.proc.poll() is not None:
            _shared = Browser(chrome)
        return _shared


def dump(cmd, timeout):
    """Run a `chrome ... --dump-dom <url>` command line in the shared Chrome; None if it can't (the caller then
    starts Chrome itself) or on a timeout."""
    if os.environ.get("CL_CHROME_PER_CHECK") or "--dump-dom" not in cmd:
        return False
    opt = lambda name, d: next((a.split("=", 1)[1] for a in cmd if a.startswith(name + "=")), d)
    w, h = (int(x) for x in opt("--window-size", "800,600").split(","))
    budget = int(opt("--virtual-time-budget", "5000"))
    url = cmd[cmd.index("--dump-dom") + 1]
    return shared(cmd[0]).dump_dom(url, w, h, budget, timeout)


if __name__ == "__main__":  # self-check: the same DOM through the pipe as from --dump-dom
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from overlap import CHROME
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, "t.html")
        open(p, "w").write("<html><body><script>setTimeout(function(){document.body.textContent="
                           "innerWidth+'x'+innerHeight},3000)</script></body></html>")
        out = dump([CHROME, "--window-size=640,480", "--virtual-time-budget=5000", "--dump-dom", "file://" + p], 30)
        assert "640x480" in out, out
    print("ok")
