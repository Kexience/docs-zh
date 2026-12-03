#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Fetch docs.djangoproject.com/en/<ver>/ pages listed in sitemap-en.xml.

Outputs:
  .cache/docs.djangoproject.com/html/<path>.html    raw HTML (cache)
  .cache/docs.djangoproject.com/index.json          url -> local path / sha256 map
"""
import hashlib
import json
import os
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VER = sys.argv[1] if len(sys.argv) > 1 else "6.1"
HOST = "docs.djangoproject.com"
CACHE = os.path.join(ROOT, ".cache", HOST)
HTML = os.path.join(CACHE, "html")
BASE = f"https://{HOST}/en/{VER}/"


def get(url, retries=8):
    last = None
    for i in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 docs-zh"})
            with urllib.request.urlopen(req, timeout=90) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            last = e
            wait = 5 * (i + 1) if "429" in str(e) else 1 + 2 * i
            time.sleep(wait)
    raise RuntimeError(f"failed {url}: {last}")


def url_path(url):
    """/en/6.1/topics/db/models/ -> topics/db/models (trailing slash kept as dir)"""
    p = url[len(BASE):]
    return p


def local_md(url):
    """trailing slash -> <segment>/index.md; root -> index.md (AGENTS.md §2)."""
    p = url_path(url).strip("/")
    if p in ("", "index"):
        return "index.md"
    return p + "/index.md"


def main():
    os.makedirs(HTML, exist_ok=True)
    sm = get(f"https://{HOST}/sitemap-en.xml").decode("utf-8")
    urls = [u for u in __import__("re").findall(r"<loc>(https://docs\.djangoproject\.com/en/[^<]+)</loc>", sm)
            if u.startswith(BASE)]
    urls = sorted(set(urls))
    print(f"{len(urls)} urls for {VER}")

    def one(url):
        rel = url_path(url).rstrip("/")
        rel = "index" if rel == "" else rel
        path = os.path.join(HTML, rel.replace("/", os.sep) + ".html")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if os.path.exists(path):
            body = open(path, "rb").read()
        else:
            body = get(url)
            open(path, "wb").write(body)
            time.sleep(0.25)
        return {"url": url, "local_path": local_md(url),
                "cache": os.path.relpath(path, ROOT).replace(os.sep, "/"),
                "sha256": hashlib.sha256(body).hexdigest(), "bytes": len(body)}

    with ThreadPoolExecutor(max_workers=2) as ex:
        pages = list(ex.map(one, urls))

    idx = {"host": HOST, "doc_version": VER, "count": len(pages), "pages": pages}
    with open(os.path.join(CACHE, "index.json"), "w", encoding="utf-8") as f:
        json.dump(idx, f, indent=1, ensure_ascii=False)
    print(f"done: {len(pages)} pages, {sum(p['bytes'] for p in pages)} bytes html")


if __name__ == "__main__":
    sys.exit(main())
