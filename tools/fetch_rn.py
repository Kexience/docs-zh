#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Fetch reactnative.dev pages (Docusaurus; serves raw Markdown at /<path>.md).

Page list: https://reactnative.dev/llms.txt (297 entries incl. blog archive).
Blog posts are historical announcements and are skipped, same convention as
docs.djangoproject.com's releases/ section.

Outputs:
  .cache/reactnative.dev/raw/<slug>.md      raw source Markdown (cache)
  .cache/reactnative.dev/pages_index.json   url / slug / sha256 map
"""
import hashlib
import json
import os
import re
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "reactnative.dev")
RAW = os.path.join(CACHE, "raw")
HOST = "https://reactnative.dev"
SKIP_PREFIX = ("/blog/",)


def get(url, retries=3):
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 docs-zh"})
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1 + i)
    raise RuntimeError(f"failed {url}: {last}")


def main():
    os.makedirs(RAW, exist_ok=True)
    llms = get(HOST + "/llms.txt").decode("utf-8")
    open(os.path.join(CACHE, "llms.txt"), "w", encoding="utf-8").write(llms)

    order, seen = [], set()
    sec = None
    for ln in llms.splitlines():
        if ln.startswith("## "):
            sec = ln[3:].strip()
            continue
        m = re.match(r"^- \[(.*?)\]\((/[^)]*?\.md)\)", ln)
        if not m:
            continue
        md_path = m.group(2)
        if md_path.startswith(SKIP_PREFIX):
            continue
        if md_path in seen:
            continue
        seen.add(md_path)
        order.append((sec, md_path))

    pages = []
    for sec, md_path in order:
        slug = md_path.lstrip("/")[:-3]
        path = os.path.join(RAW, slug.replace("/", os.sep) + ".md")
        if os.path.exists(path):
            body = open(path, "rb").read()
        else:
            body = get(HOST + md_path)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, "wb").write(body)
            time.sleep(0.1)
        pages.append(
            {
                "url": HOST + md_path[:-3],
                "md_url": HOST + md_path,
                "section": sec,
                "slug": slug,
                "local_path": None,  # filled by prep_rn.py
                "sha256": hashlib.sha256(body).hexdigest(),
                "bytes": len(body),
            }
        )

    index = {"host": "reactnative.dev", "doc_version": "unversioned",
             "count": len(pages), "pages": pages}
    with open(os.path.join(CACHE, "pages_index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, indent=1, ensure_ascii=False)
    total = sum(p["bytes"] for p in pages)
    print(f"{len(pages)} pages, {total} bytes")
    big = sorted(pages, key=lambda p: -p["bytes"])[:12]
    for p in big:
        print(f"  {p['bytes']:>8}  {p['slug']}")


if __name__ == "__main__":
    sys.exit(main())
