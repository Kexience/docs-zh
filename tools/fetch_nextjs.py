#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Fetch nextjs.org/docs pages (served as Markdown at <url>.md) into the cache.

Page list comes from https://nextjs.org/docs/llms.txt.

Outputs:
  .cache/nextjs.org/raw/<slug>.md        raw source Markdown (cache)
  .cache/nextjs.org/pages_index.json     url -> slug / local path / sha256 map
"""
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "nextjs.org")
RAW = os.path.join(CACHE, "raw")
HOST = "https://nextjs.org"
LLMS = HOST + "/docs/llms.txt"


def get(url, retries=4):
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 docs-zh"})
            with urllib.request.urlopen(req, timeout=90) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1.5 + i * 2)
    raise RuntimeError(f"failed {url}: {last}")


def slug_of(url):
    path = url.split("?", 1)[0].split("#", 1)[0]
    path = path[len(HOST + "/docs"):].strip("/")
    return path


def local_path(slug):
    return "index.md" if slug == "" else slug + ".md"


def main():
    os.makedirs(RAW, exist_ok=True)
    llms = get(LLMS).decode("utf-8")
    urls = re.findall(r"^- \[[^\]]*\]\((https://nextjs\.org/docs[^)]*)\)", llms, re.M)
    # nested bullets are indented; collect those too
    urls += re.findall(r"^\s+- \[[^\]]*\]\((https://nextjs\.org/docs[^)]*)\)", llms, re.M)
    # section hub pages are linked from "## [Title](url)" headings
    urls += re.findall(r"^## \[[^\]]*\]\((https://nextjs\.org/docs[^)]*)\)", llms, re.M)
    seen, ordered = set(), []
    for u in urls:
        u = u.split("?")[0].split("#")[0].rstrip("/")
        if u.endswith("llms.txt"):
            continue
        if u not in seen:
            seen.add(u)
            ordered.append(u)
    # the docs root is not listed in llms.txt
    if HOST + "/docs" not in seen:
        ordered.insert(0, HOST + "/docs")

    pages, failed = [], []
    for url in ordered:
        slug = slug_of(url)
        md_url = url + ".md"
        path = os.path.join(RAW, slug.replace("/", "__") + ".md" if slug else "index.md")
        if os.path.exists(path) and os.path.getsize(path) > 0:
            body = open(path, "rb").read()
        else:
            body = get(md_url)
            if body.startswith(b"# Page Not Found"):
                failed.append(url)
                continue
            open(path, "wb").write(body)
            time.sleep(0.05)
        pages.append(
            {
                "url": url,
                "md_url": md_url,
                "slug": slug,
                "local_path": local_path(slug),
                "sha256": hashlib.sha256(body).hexdigest(),
                "bytes": len(body),
            }
        )
    index = {
        "host": "nextjs.org",
        "doc_version": "16.5.0",
        "count": len(pages),
        "failed": failed,
        "pages": pages,
    }
    with open(os.path.join(CACHE, "pages_index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, indent=1, ensure_ascii=False)
    total = sum(p["bytes"] for p in pages)
    print(f"{len(pages)} pages, {total} bytes, failed {len(failed)}")
    for u in failed:
        print("FAILED", u)


if __name__ == "__main__":
    sys.exit(main())
