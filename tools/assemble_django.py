#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Assemble translated Django pages into docs/docs.djangoproject.com/<ver>/.

Reads:
  .cache/docs.djangoproject.com/clean.json      page list (url / local_path / sha256)
  .work/django/zh/<local_path>                  translated Markdown (no frontmatter, h1 first)
Writes:
  docs/docs.djangoproject.com/<ver>/...         final pages with frontmatter
  docs/docs.djangoproject.com/<ver>/_manifest.json

Rewrite rule: absolute Django doc links -> relative .md when the target page exists
locally; otherwise keep the absolute URL.
Usage: python tools/assemble_django.py [--check]
"""
import json
import os
import posixpath
import re
import sys
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VER = "6.1"
HOST = "docs.djangoproject.com"
SRC = os.path.join(ROOT, ".cache", HOST, "clean.json")
ZH = os.path.join(ROOT, ".work", "django", "zh")
OUT = os.path.join(ROOT, "docs", HOST, VER)
BASE = f"https://{HOST}/en/{VER}/"
TZ = timezone(timedelta(hours=8))
NOW = datetime.now(TZ).replace(microsecond=0).isoformat()

LINK = re.compile(r"\]\((https://docs\.djangoproject\.com/en/6\.1/[^)\s]*)\)")


def norm(u):
    u = u.split("#")[0]
    return u if u.endswith("/") else u + "/"


def main():
    check = "--check" in sys.argv
    pages = json.load(open(SRC, encoding="utf-8"))
    by_url = {norm(p["url"]): p for p in pages}
    # root page canonical is /en/6.1/ ; sitemap also lists /en/6.1/index/ -> same file
    root = next(p for p in pages if p["local_path"] == "index.md")
    by_url[norm(BASE)] = root

    translated = []
    for p in pages:
        src = os.path.join(ZH, p["local_path"].replace("/", os.sep))
        if os.path.exists(src):
            translated.append((p, src))
    if not translated:
        print("no translated pages yet")
        return 1

    local_of = {p["url"] for p, _ in translated}

    def rewrite(text, cur_local):
        def rep(m):
            url = m.group(1)
            frag = ""
            if "#" in url:
                url, frag = url.split("#", 1)
                frag = "#" + frag
            tgt = by_url.get(norm(url))
            if tgt and tgt["url"] in local_of:
                rel = posixpath.relpath(tgt["local_path"], posixpath.dirname(cur_local) or ".")
                return f"]({rel}{frag})"
            return f"]({url}{frag})"
        return LINK.sub(rep, text)

    written = []
    for p, src in translated:
        body = open(src, encoding="utf-8").read().replace("\r\n", "\n").strip() + "\n"
        body = rewrite(body, p["local_path"])
        fm = (
            "---\n"
            f"source_url: {p['url']}\n"
            f"source_hash: sha256:{p['sha256']}\n"
            f"translated_at: {NOW}\n"
            "translation_version: 1\n"
            "---\n\n"
        )
        dest = os.path.join(OUT, p["local_path"].replace("/", os.sep))
        if check:
            print(f"OK   {p['local_path']}  {len(body)} chars")
            continue
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, "w", encoding="utf-8", newline="\n").write(fm + body)
        written.append(p["local_path"])

    if check:
        return 0

    entries = []
    for p in pages:
        rel = p["local_path"]
        entries.append({
            "url": p["url"],
            "local_path": rel,
            "status": "translated" if rel in written else "pending",
            "source_hash": "sha256:" + p["sha256"],
        })
    releases = sum(1 for p in pages if p["local_path"].startswith("releases/"))
    manifest = {
        "host": HOST,
        "doc_version": VER,
        "translation_version": 1,
        "updated_at": NOW,
        "scope": "站点入口页 + intro/ 入门部分（概览、快速安装、教程 1-8、接下来读什么、可复用应用）。"
                 "尚未翻译：intro/contributing、ref/、topics/、howto/、internals/、faq/、misc/ 及 releases/（681 页中的 665 页）。",
        "counts": {
            "total": len(pages),
            "translated": len(entries) - sum(1 for e in entries if e["status"] == "pending"),
            "pending": sum(1 for e in entries if e["status"] == "pending"),
            "releases_pending": releases,
            "failed": 0,
        },
        "pages": entries,
    }
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "_manifest.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(f"wrote {len(written)} pages -> docs/{HOST}/{VER}")
    print(manifest["counts"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
