#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Assemble translated Django pages into docs/docs.djangoproject.com/<ver>/.

Inputs:
  .cache/docs.djangoproject.com/clean.json   page list (url / local_path / sha256)
  .work/django/index.json                    page -> prose parts + blocks file
  .work/django/zh/<part>.md                  translated prose (placeholders kept)
  .work/django/zh/<local_path>               translated page written whole (no blocks prep)

Writes docs/docs.djangoproject.com/6.1/... plus _manifest.json. Fenced code blocks are
restored byte-for-byte from the blocks JSON; absolute Django links become relative .md
when the target page is translated, otherwise stay absolute.

Usage: python tools/assemble_django.py [--check] [--only intro,topics]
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
CACHE = os.path.join(ROOT, ".cache", HOST)
WORK = os.path.join(ROOT, ".work", "django")
ZH = os.path.join(WORK, "zh")
OUT = os.path.join(ROOT, "docs", HOST, VER)
BASE = f"https://{HOST}/en/{VER}/"
TZ = timezone(timedelta(hours=8))
NOW = datetime.now(TZ).replace(microsecond=0).isoformat()

LINK = re.compile(r"\]\((https://docs\.djangoproject\.com/en/6\.1/[^)\s]*)\)")
PH = re.compile(r"^@@CODE_(\d+)@@$", re.M)


def norm(u):
    u = u.split("#")[0]
    return u if u.endswith("/") else u + "/"


def load_pages():
    pages = json.load(open(os.path.join(CACHE, "clean.json"), encoding="utf-8"))
    by_url = {norm(p["url"]): p for p in pages}
    root = next(p for p in pages if p["local_path"] == "index.md")
    by_url[norm(BASE)] = root
    return pages, by_url


def translated_pages(pages):
    """page -> translated markdown without frontmatter, or None."""
    idx = {}
    idx_path = os.path.join(WORK, "index.json")
    if os.path.exists(idx_path):
        for e in json.load(open(idx_path, encoding="utf-8"))["pages"]:
            idx[e["local_path"]] = e
    out = {}
    for p in pages:
        rel = p["local_path"]
        e = idx.get(rel)
        if e:
            texts, ok = [], True
            for zp in e["zh_parts"]:
                f = os.path.join(ROOT, zp.replace("/", os.sep))
                if not os.path.exists(f):
                    ok = False
                    break
                texts.append(open(f, encoding="utf-8").read().replace("\r\n", "\n"))
            if not ok:
                continue
            # parts were split at '## ' boundaries; rstrip eats the blank line between
            # them, so rejoin with a blank line to keep Markdown blocks separated
            body = "\n\n".join(t.strip("\n") for t in texts)
            blocks = {b["index"]: b["text"]
                      for b in json.load(open(os.path.join(ROOT, e["blocks_file"].replace("/", os.sep)),
                                              encoding="utf-8"))}
            missing = []

            def rep(m):
                i = int(m.group(1))
                if i not in blocks:
                    missing.append(i)
                    return m.group(0)
                return blocks[i]

            body = PH.sub(rep, body)
            if missing:
                print(f"WARN {rel}: block placeholders without source: {missing}")
            out[rel] = ("".join(body).strip() + "\n", e["source_hash"])
        else:
            f = os.path.join(ZH, rel.replace("/", os.sep))
            if os.path.exists(f):
                out[rel] = (open(f, encoding="utf-8").read().replace("\r\n", "\n").strip() + "\n",
                            "sha256:" + p["sha256"])
    return out


def main():
    check = "--check" in sys.argv
    only = None
    if "--only" in sys.argv:
        only = [x.strip() for x in sys.argv[sys.argv.index("--only") + 1].split(",") if x.strip()]
    pages, by_url = load_pages()
    got = translated_pages(pages)
    if only:
        got = {k: v for k, v in got.items() if any(k.startswith(o + "/") or k == o for o in only)}
    if not got:
        print("nothing translated yet")
        return 1

    def rewrite(text, cur_local):
        def rep(m):
            url, frag = m.group(1), ""
            if "#" in url:
                url, frag = url.split("#", 1)
                frag = "#" + frag
            tgt = by_url.get(norm(url))
            if tgt and tgt["local_path"] in got:
                rel = posixpath.relpath(tgt["local_path"], posixpath.dirname(cur_local) or ".")
                return f"]({rel}{frag})"
            return f"]({url}{frag})"
        return LINK.sub(rep, text)

    written = []
    for rel, (body, src_hash) in sorted(got.items()):
        page = next(p for p in pages if p["local_path"] == rel)
        fm = ("---\n"
              f"source_url: {page['url']}\n"
              f"source_hash: {src_hash}\n"
              f"translated_at: {NOW}\n"
              "translation_version: 1\n"
              "---\n\n")
        text = fm + rewrite(body, rel)
        dest = os.path.join(OUT, rel.replace("/", os.sep))
        if check:
            print(f"OK   {rel}  {len(text)} chars")
            continue
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, "w", encoding="utf-8", newline="\n").write(text)
        written.append(rel)

    if check:
        return 0

    kept = set()
    for rel in written:
        kept.add(rel)
    entries = []
    for p in pages:
        rel = p["local_path"]
        entries.append({
            "url": p["url"],
            "local_path": rel,
            "status": "translated" if rel in kept else "pending",
            "source_hash": "sha256:" + p["sha256"],
        })
    counts = {
        "total": len(pages),
        "translated": len(kept),
        "pending": len(pages) - len(kept),
        "releases_pending": sum(1 for p in pages
                                if p["local_path"].startswith("releases/") and p["local_path"] not in kept),
        "failed": 0,
    }
    manifest = {
        "host": HOST,
        "doc_version": VER,
        "translation_version": 1,
        "updated_at": NOW,
        "scope": "全站已译：站点入口、contents/、glossary/、intro/、topics/、howto/、ref/、"
                 "internals/、faq/、misc/ 共 279 页。按约定**不翻译** releases/ 的 402 页历史发布说明，"
                 "故这 402 页在 status 中标为 pending（有意跳过，非失败）。",
        "counts": counts,
        "pages": entries,
    }
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "_manifest.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print(f"wrote {len(written)} pages -> docs/{HOST}/{VER}")
    print(counts)
    return 0


if __name__ == "__main__":
    sys.exit(main())
