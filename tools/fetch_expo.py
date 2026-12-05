#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Fetch docs.expo.dev pages (serves raw Markdown at <path>.md).

Page list: https://docs.expo.dev/llms.txt (623 pages; the site also has ~1100
API-reference pages under /versions/ that llms.txt omits).
Outputs:
  .cache/docs.expo.dev/raw/<slug>.md      raw source Markdown (cache)
  .cache/docs.expo.dev/pages_index.json   url -> slug / local path / sha256 map
  .cache/docs.expo.dev/slugs.txt          slug list, llms.txt order
"""
import hashlib
import json
import os
import re
import sys
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "docs.expo.dev")
RAW = os.path.join(CACHE, "raw")
HOST = "https://docs.expo.dev"
LLMS = HOST + "/llms.txt"


def get(url, retries=4):
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 docs-zh"})
            with urllib.request.urlopen(req, timeout=90) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1 + i)
    raise RuntimeError(f"failed {url}: {last}")


def main():
    os.makedirs(RAW, exist_ok=True)
    llms_path = os.path.join(CACHE, "llms.txt")
    if os.path.exists(llms_path):
        llms = open(llms_path, "rb").read().decode("utf-8")
    else:
        llms = get(LLMS).decode("utf-8")
        open(llms_path, "w", encoding="utf-8", newline="\n").write(llms)

    links = re.findall(r"\]\(https://docs\.expo\.dev/([^)\s]+?\.md)\)", llms)
    seen, order = set(), []
    for link in links:
        if link not in seen:
            seen.add(link)
            order.append(link)
    open(os.path.join(CACHE, "slugs.txt"), "w", encoding="utf-8", newline="\n").write(
        "\n".join(order) + "\n")

    pages = []
    for slug in order:
        path = os.path.join(RAW, slug)
        if os.path.exists(path):
            body = open(path, "rb").read()
        else:
            body = get(HOST + "/" + slug)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, "wb").write(body)
            time.sleep(0.05)
        pages.append(
            {
                "url": HOST + "/" + slug[:-3],
                "md_url": HOST + "/" + slug,
                "slug": slug[:-3],
                "local_path": slug[:-3] + ".md",
                "sha256": hashlib.sha256(body).hexdigest(),
                "bytes": len(body),
            }
        )

    # pages that exist but are not listed in llms.txt
    for extra in ("versions/latest",):
        slug = extra + ".md"
        path = os.path.join(RAW, slug)
        if os.path.exists(path):
            body = open(path, "rb").read()
        else:
            body = get(HOST + "/" + slug)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            open(path, "wb").write(body)
        pages.append({
            "url": HOST + "/" + extra,
            "md_url": HOST + "/" + slug,
            "slug": extra,
            "local_path": extra + ".md",
            "sha256": hashlib.sha256(body).hexdigest(),
            "bytes": len(body),
        })

    # site root / (served as /index.md, not listed in llms.txt)
    root_path = os.path.join(RAW, "index.md")
    if os.path.exists(root_path):
        root_body = open(root_path, "rb").read()
    else:
        root_body = get(HOST + "/index.md")
        open(root_path, "wb").write(root_body)
    pages.insert(
        0,
        {
            "url": HOST + "/",
            "md_url": HOST + "/index.md",
            "slug": "index",
            "local_path": "index.md",
            "sha256": hashlib.sha256(root_body).hexdigest(),
            "bytes": len(root_body),
        },
    )

    index = {"host": "docs.expo.dev", "doc_version": "latest",
             "count": len(pages), "pages": pages}
    with open(os.path.join(CACHE, "pages_index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, indent=1, ensure_ascii=False)
    print(f"{len(pages)} pages, {sum(p['bytes'] for p in pages)} bytes")


if __name__ == "__main__":
    sys.exit(main())
