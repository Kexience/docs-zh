#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Fetch zed.dev/docs pages (mdBook, serves raw Markdown at /docs/<path>.md).

Page list: https://zed.dev/docs/llms.txt (mirrors docs/src/SUMMARY.md, 190 pages).
Outputs:
  .cache/zed.dev/raw/<slug>.md        raw source Markdown (cache)
  .cache/zed.dev/pages_index.json     url -> slug / local path / sha256 map
"""
import hashlib
import json
import os
import re
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "zed.dev")
RAW = os.path.join(CACHE, "raw")
HOST = "https://zed.dev"
LLMS = HOST + "/docs/llms.txt"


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
    llms = get(LLMS).decode("utf-8")
    links = re.findall(r"\]\((https://zed\.dev/docs/[^)]+\.md)\)", llms)
    seen = set()
    order = []
    for link in links:
        if link not in seen:
            seen.add(link)
            order.append(link)

    pages = []
    for md_url in order:
        slug = md_url[len(HOST + "/docs/"):-len(".md")]
        path = os.path.join(RAW, slug + ".md")
        if os.path.exists(path):
            body = open(path, "rb").read()
        else:
            body = get(md_url)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, "wb").write(body)
            time.sleep(0.1)
        pages.append(
            {
                "url": HOST + "/docs/" + slug,
                "md_url": md_url,
                "slug": slug,
                "local_path": slug + ".md",
                "sha256": hashlib.sha256(body).hexdigest(),
                "bytes": len(body),
            }
        )

    # site root /docs/ (mdBook first chapter, served as /docs/index.md)
    root_path = os.path.join(RAW, "index.md")
    if os.path.exists(root_path):
        root_body = open(root_path, "rb").read()
    else:
        root_body = get(HOST + "/docs/index.md")
        open(root_path, "wb").write(root_body)
    pages.insert(
        0,
        {
            "url": HOST + "/docs/",
            "md_url": HOST + "/docs/index.md",
            "slug": "index",
            "local_path": "index.md",
            "sha256": hashlib.sha256(root_body).hexdigest(),
            "bytes": len(root_body),
        },
    )

    index = {"host": "zed.dev", "doc_version": "unversioned", "count": len(pages), "pages": pages}
    with open(os.path.join(CACHE, "pages_index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, indent=1, ensure_ascii=False)
    total = sum(p["bytes"] for p in pages)
    print(f"{len(pages)} pages, {total} bytes")


if __name__ == "__main__":
    sys.exit(main())
