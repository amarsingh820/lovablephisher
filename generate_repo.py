#!/usr/bin/env python3
"""
Auto-generate repo.json for a CloudStream extensions repo.

- Scans current directory for *.cs3 files
- Computes fileSize + sha256 fileHash for each
- Builds raw.githubusercontent URL from env vars or defaults below
- Preserves existing metadata from old repo.json (name/description/authors/
  language/status/tvTypes/iconUrl/version/apiVersion/internalName) when present
- Writes repo.json (a JSON array of plugin manifest objects)

Usage:
    python3 generate_repo.py
Optional env vars:
    GH_USER   (default: amarsingh820)
    GH_REPO   (default: lovablecloud)
    GH_BRANCH (default: main)
"""
import json, os, hashlib, sys

USER   = os.environ.get("GH_USER",   "amarsingh820")
REPO   = os.environ.get("GH_REPO",   "lovablecloud")
BRANCH = os.environ.get("GH_BRANCH", "main")

ROOT = os.path.dirname(os.path.abspath(__file__))
old  = {}
old_path = os.path.join(ROOT, "repo.json")
if os.path.exists(old_path):
    try:
        for p in json.load(open(old_path)):
            old[p.get("internalName") or p.get("name")] = p
    except Exception:
        old = {}

DEFAULT = {
    "status": 1,
    "apiVersion": 1,
    "version": 1,
    "authors": [],
    "description": "",
    "language": "en",
    "tvTypes": ["Movie", "TvSeries"],
    "iconUrl": "",
}

out = []
for fn in sorted(os.listdir(ROOT)):
    if not fn.endswith(".cs3"):
        continue
    name = fn[:-4]
    data = open(os.path.join(ROOT, fn), "rb").read()
    prev = old.get(name, {})
    entry = {**DEFAULT, **prev}
    entry["name"]          = prev.get("name", name)
    entry["internalName"]  = name
    entry["url"]           = f"https://raw.githubusercontent.com/{USER}/{REPO}/{BRANCH}/{fn}"
    entry["repositoryUrl"] = f"https://github.com/{USER}/{REPO}"
    entry["fileSize"]      = len(data)
    entry["fileHash"]      = "sha256-" + hashlib.sha256(data).hexdigest()
    for k in ("jarUrl", "jarHash", "jarFileSize"):
        entry.pop(k, None)
    out.append(entry)

json.dump(out, open(os.path.join(ROOT, "repo.json"), "w"), indent=2)
print(f"Wrote repo.json with {len(out)} plugins for {USER}/{REPO}@{BRANCH}")
