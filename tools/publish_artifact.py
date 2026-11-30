#!/usr/bin/env python3
"""Release step: the payload for the Claude artifact "Campaign Lab v7" (a Dashboard-type artifact), and the record of
which release it holds (rules.md, V63). Plain code, standard library only.

The artifact keeps the page's files (index.html, app.js, v4.js, v7.js, markdown.js) as text and one dataset per
data file (an uploaded JSON). Claude republishes it with the Artifact tools, from what this writes:

  python3 tools/publish_artifact.py prepare <dir>
      builds every shipped example (as tools/build_demo.py does) and writes <dir>/data/<dataset>.json (to upload),
      <dir>/files/<name>.json ({"text": ...}, the store's file documents) and <dir>/manifest.json
      (release, version, datasets, files, the run labels)
  python3 tools/publish_artifact.py dataset <old-doc.json> <blob-url> <dir>
      prints a dataset document: the old one (title, description kept) with the new upload, its release and runs
  python3 tools/publish_artifact.py record <release>
      writes docs/artifact.json after a republish: the artifact's title and the release it now holds (never its link)
      (tests/test_artifact.py fails when that is not the plugin version and the latest release tag)
"""
import datetime
import json
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_demo  # noqa: E402

REPO = build_demo.REPO
V7 = os.path.join(build_demo.PLUGIN, "dashboard", "v7-publish")
FILES = ("index.html", "app.js", "v4.js", "v7.js", "markdown.js")
RECORD = os.path.join(REPO, "docs", "artifact.json")


def prepare(out):
    import subprocess
    import tempfile
    v = build_demo.version()
    tmp = os.path.realpath(tempfile.mkdtemp(prefix="cl-artifact-"))
    try:
        env = dict(os.environ, CLAUDE_PROJECT_DIR=tmp)
        sys.path.insert(0, os.path.join(build_demo.PLUGIN, "scripts"))
        import setup_project
        import lab_map
        setup_project.setup(tmp)
        r = subprocess.run([sys.executable, os.path.join(V7, "make.py")], cwd=tmp, env=env, capture_output=True, text=True)
        if r.returncode:
            raise SystemExit("dashboard build failed, nothing written:\n" + r.stdout + r.stderr)
        labels = [x["short_name"] for x in lab_map.read_runs(tmp)]
        os.makedirs(os.path.join(out, "data"), exist_ok=True)
        os.makedirs(os.path.join(out, "files"), exist_ok=True)
        names = sorted(f[:-5] for f in os.listdir(os.path.join(tmp, "dashboard", "data")) if f.endswith(".json"))
        for n in names:
            text = open(os.path.join(tmp, "dashboard", "data", n + ".json"), encoding="utf-8").read()
            hit = build_demo.LOCAL.search(text) or (tmp in text and tmp)
            if hit:
                raise SystemExit("not written: %s.json holds a local path" % n)
            shutil.copy(os.path.join(tmp, "dashboard", "data", n + ".json"), os.path.join(out, "data", n + ".json"))
    finally:
        shutil.rmtree(tmp, True)
    for f in FILES:
        json.dump({"text": open(os.path.join(V7, f), encoding="utf-8").read()}, open(os.path.join(out, "files", f + ".json"), "w"))
    manifest = {"release": "campaign-lab--v" + v, "version": v, "datasets": names, "files": list(FILES), "runs": labels}
    json.dump(manifest, open(os.path.join(out, "manifest.json"), "w"), indent=1, ensure_ascii=False)
    print("%d datasets and %d files for %s in %s" % (len(names), len(FILES), manifest["release"], out))


def dataset(old_path, blob, out):
    m = json.load(open(os.path.join(out, "manifest.json"), encoding="utf-8"))
    doc = json.load(open(old_path, encoding="utf-8"))
    doc = {k: v for k, v in doc.items() if k not in ("certifiedAs", "certifiedFrom")}  # only the page writes these
    name = os.path.basename(old_path)[:-5]
    doc["source"] = {"kind": "file", "format": "json", "name": name + ".json", "url": blob}
    doc["fixed"] = True
    doc["schedule"] = ("Snapshot of the shipped examples (%s), built by scripts/build_dashboard.py via dashboard/v7-publish/make.py "
                       "from release %s; the cl_run column says which run a row belongs to. Rebuilt and republished with every "
                       "release (rules.md, V63)." % ("; ".join(m["runs"]), m["release"]))
    doc["updated"] = {"at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
                      "by": "dashboard/v7-publish/make.py (release %s)" % m["release"]}
    print(json.dumps(doc, ensure_ascii=False))


def record(release):
    json.dump({"title": "Campaign Lab v7", "release": release,  # no link: the repo is public, the artifact's sharing is the owner's
               "published": datetime.date.today().isoformat()}, open(RECORD, "w"), indent=1)
    print("docs/artifact.json: %s" % release)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["prepare"] and len(a) == 2:
        prepare(a[1])
    elif a[:1] == ["dataset"] and len(a) == 4:
        dataset(a[1], a[2], a[3])
    elif a[:1] == ["record"] and len(a) == 2:
        record(a[1])
    else:
        raise SystemExit(__doc__)
