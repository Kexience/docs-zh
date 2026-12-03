#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Assemble translated omp.sh pages into docs/omp.sh/unversioned/.

Inputs:
  .cache/omp.sh/pages_index.json         page list + source hashes
  .work/omp/zh/<slug>.md                 translated body (starts with "# 标题")

Behaviour:
  - unchanged source_hash + existing output -> keep as is (no overwrite)
  - changed/new -> write frontmatter + body, rewrite /docs links to relative .md
  - writes _manifest.json
"""
import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "omp.sh")
SRC = os.path.join(ROOT, ".work", "omp", "zh")
OUT = os.path.join(ROOT, "docs", "omp.sh", "unversioned")
TZ = timezone(timedelta(hours=8))
BASE = "https://omp.sh/docs"


def now():
    return datetime.now(TZ).replace(microsecond=0).isoformat()


def existing_meta(path):
    if not os.path.exists(path):
        return None
    text = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fm = m.group(1)

    def grab(key):
        mm = re.search(rf"^{key}:\s*(.+?)\s*$", fm, re.M)
        return mm.group(1) if mm else None

    return {
        "source_hash": grab("source_hash"),
        "translation_version": int(grab("translation_version") or 0),
    }


def rel_link(target_slug, from_local):
    """Relative .md path from one local page to another."""
    if target_slug == "index":
        tgt = "index.md"
    else:
        tgt = target_slug + ".md"
    src_dir = os.path.dirname(from_local)
    if not src_dir:
        return "./" + tgt
    return os.path.relpath(tgt, src_dir).replace(os.sep, "/")


def rewrite_links(body, slug, local, known):
    def repl(m):
        url = m.group(2).rstrip("/")
        mm = re.match(r"^https://omp\.sh/docs/(.*)$", url)
        if not mm:
            if url == "https://omp.sh/docs":
                return f"{m.group(1)}({rel_link('index', local)})"
            return m.group(0)
        t = mm.group(1)
        if t.endswith(".md"):
            t = t[:-3]
        if t in known:
            return f"{m.group(1)}({rel_link(t, local)})"
        return m.group(0)

    return re.sub(r"(\[[^\]]*\]\()([^)]+)\)", repl, body)


def main():
    idx = json.load(open(os.path.join(CACHE, "pages_index.json"), encoding="utf-8"))
    known = {p["slug"] for p in idx["pages"]}
    os.makedirs(OUT, exist_ok=True)
    report = []
    for p in idx["pages"]:
        slug, local = p["slug"], p["local_path"]
        dest = os.path.join(OUT, local)
        src_hash = "sha256:" + p["sha256"]
        old = existing_meta(dest)
        trans = os.path.join(SRC, slug + ".md")
        if old and old["source_hash"] == src_hash:
            report.append({"url": p["url"], "local_path": local, "status": "kept",
                           "source_hash": src_hash, "translation_version": old["translation_version"]})
            continue
        if not os.path.exists(trans):
            report.append({"url": p["url"], "local_path": local, "status": "missing",
                           "source_hash": src_hash, "translation_version": 0})
            continue
        body = open(trans, encoding="utf-8").read().strip("\n")
        body = rewrite_links(body, slug, local, known)
        tv = (old["translation_version"] + 1) if old else 1
        os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
        with open(dest, "w", encoding="utf-8", newline="\n") as f:
            f.write("---\n")
            f.write(f"source_url: {p['url']}\n")
            f.write(f"source_hash: {src_hash}\n")
            f.write(f"translated_at: {now()}\n")
            f.write(f"translation_version: {tv}\n")
            f.write("---\n\n")
            f.write(body + "\n")
        report.append({"url": p["url"], "local_path": local, "status": "translated",
                       "source_hash": src_hash, "translation_version": tv})
    manifest = {
        "host": "omp.sh",
        "doc_version": "unversioned",
        "translation_version": max([r["translation_version"] for r in report] or [1]),
        "updated_at": now(),
        "source": "https://omp.sh/docs",
        "counts": {
            "total": len(report),
            "translated": sum(1 for r in report if r["status"] in ("translated", "kept")),
            "failed": sum(1 for r in report if r["status"] == "missing"),
        },
        "pages": report,
    }
    with open(os.path.join(OUT, "_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(json.dumps(manifest["counts"]))
    for r in report:
        if r["status"] == "missing":
            print("MISSING", r["url"])


if __name__ == "__main__":
    sys.exit(main())
