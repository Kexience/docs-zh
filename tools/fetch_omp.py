#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Fetch omp.sh/docs pages (served as Markdown) into the cache.

Outputs:
  .cache/omp.sh/raw/<slug>.md         raw source Markdown (cache)
  .cache/omp.sh/pages/_index.json     url -> slug / local path / sha256 map
"""
import hashlib
import json
import os
import re
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "omp.sh")
RAW = os.path.join(CACHE, "raw")
HOST = "https://omp.sh"
LLMS = HOST + "/llms.txt"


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
    links = re.findall(r"^- \[[^\]]*\]\((https://omp\.sh/docs/[^)]+)\)", llms, re.M)
    pages = []
    for link in links:
        md_url = link if link.endswith(".md") else link + ".md"
        slug = md_url[len(HOST + "/docs/"):-len(".md")]
        local = "index.md" if slug == "index" else slug + ".md"
        path = os.path.join(RAW, slug + ".md")
        if os.path.exists(path):
            body = open(path, "rb").read()
        else:
            body = get(md_url)
            open(path, "wb").write(body)
            time.sleep(0.1)
        canon = HOST + "/docs" + ("" if slug == "index" else "/" + slug)
        pages.append(
            {
                "url": canon,
                "md_url": md_url,
                "slug": slug,
                "local_path": local,
                "sha256": hashlib.sha256(body).hexdigest(),
                "bytes": len(body),
            }
        )
    index = {"host": "omp.sh", "doc_version": "unversioned", "count": len(pages), "pages": pages}
    with open(os.path.join(CACHE, "pages_index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, indent=1, ensure_ascii=False)
    total = sum(p["bytes"] for p in pages)
    print(f"{len(pages)} pages, {total} bytes")


if __name__ == "__main__":
    sys.exit(main())
