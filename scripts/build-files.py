#!/usr/bin/env python3
"""Fill in "size" and "sha256" in assets/files.json for the Files page and check every local file.

Add an entry by hand (id, cat, name, desc, path, date, lang, from, source; "from" is the short text of the Source column), then run: python3 scripts/build-files.py
A lost file has "missing": true and "file" instead of "path".
"""
import hashlib
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
index = root / "assets/files.json"
data = json.loads(index.read_text())
cats = {c["id"] for c in data["categories"]}
ids = set()
for f in data["files"]:
    if f["id"] in ids or f["cat"] not in cats:
        sys.exit(f"{f['id']}: repeated id or unknown category")
    ids.add(f["id"])
    if f.get("missing"):
        continue
    blob = (root / f["path"]).read_bytes()
    f["size"], f["sha256"] = len(blob), hashlib.sha256(blob).hexdigest()
index.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
print(len(ids), "files,", sum(bool(f.get("missing")) for f in data["files"]), "missing")
