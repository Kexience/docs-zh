#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Assemble translated zed.dev pages into docs/zed.dev/unversioned/.

Input : .cache/zed.dev/pages_index.json   page list (url / slug / sha256)
        .work/zed/units.json              translation units (part order)
        .work/zed/zh/<unit>.md            translated bodies
Output: docs/zed.dev/unversioned/<path>.md
        docs/zed.dev/unversioned/_manifest.json
        .work/zed/report.json             per-page structural check
"""
import datetime
import json
import os
import posixpath
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "zed.dev")
WORK = os.path.join(ROOT, ".work", "zed")
OUT = os.path.join(ROOT, "docs", "zed.dev", "unversioned")
HOST = "https://zed.dev"
VERSION = 1

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qa_zed import counts, split_code  # noqa: E402


def local_path(slug):
    return "index.md" if slug == "index" else slug + ".md"


def rewrite_links(text, slug, known, local):
    """Relative .md links that resolve to a fetched page stay relative; the rest
    become absolute zed.dev URLs. Site-root /docs/... links are handled too."""
    base_slug_dir = posixpath.dirname(slug)

    def target_of(path):
        p = path.lstrip("/")
        if p.startswith("docs/"):
            p = p[len("docs/"):]
        p = p.strip("/")
        if p.endswith(".md"):
            p = p[:-3]
        return p or "index"

    def link_from(from_local, tgt_slug):
        tgt = local_path(tgt_slug)
        rel = posixpath.relpath(tgt, posixpath.dirname(from_local) or ".")
        return rel if rel.startswith("..") else "./" + rel if "/" not in rel else rel

    def repl_abs(m):
        label, href = m.group(1), m.group(2)
        frag = ""
        if "#" in href:
            href, frag = href.split("#", 1)
            frag = "#" + frag
        path = href[len(HOST):] if href.startswith(HOST) else href
        if not path.startswith("/docs"):
            return m.group(0)
        if path.rstrip("/") in ("/docs", "/docs/index.md"):
            tgt = "index"
        else:
            tgt = target_of(path)
        if tgt in known:
            return "[" + label + "](" + link_from(local, tgt) + frag + ")"
        return "[" + label + "](" + (href if href.startswith("http")
                                     else HOST + path) + frag + ")"

    def repl_rel(m):
        label, href = m.group(1), m.group(2)
        frag = ""
        if "#" in href:
            href, frag = href.split("#", 1)
            frag = "#" + frag
        joined = posixpath.normpath(posixpath.join(base_slug_dir, href))
        tgt = joined[:-3] if joined.endswith(".md") else joined
        if tgt == "index" or tgt in known:
            return "[" + label + "](" + link_from(local, tgt) + frag + ")"
        remote = HOST + "/docs/" + ("" if tgt == "index" else tgt)
        return "[" + label + "](" + remote + frag + ")"

    text = re.sub(r"(?<!!)\[([^\]]*)\]\((" + re.escape(HOST) + r"[^)\s]*|/docs[^)\s]*)\)",
                  repl_abs, text)
    text = re.sub(r"(?<!!)\[([^\]]*)\]\(((?:\.{1,2}/)[^)\s]*\.md(?:#[^)\s]*)?)\)",
                  repl_rel, text)
    return text


def splice_code(zh, en):
    """Force every fenced block in the translation to be byte-identical to the
    source: keep the translated prose (with @@CODE@@ placeholders) and refill the
    blocks from the source when the block counts agree."""
    zh_prose, zh_code = split_code(zh)
    en_prose, en_code = split_code(en)
    if len(zh_code) != len(en_code):
        return zh
    pieces = zh_prose.split("@@CODE@@")
    if len(pieces) != len(en_code) + 1:
        return zh
    out = [pieces[0]]
    for block, tail in zip(en_code, pieces[1:]):
        out.append(block)
        out.append(tail)
    return "".join(out)


def rewrite_images(text):
    # images live on absolute URLs already; only normalise site-root paths
    return re.sub(r"!\[([^\]]*)\]\((/(?!/)[^)\s]*)\)", r"![\1](" + HOST + r"\2)", text)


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

    return {"source_hash": grab("source_hash"),
            "translation_version": int(grab("translation_version") or 0)}


def main():
    pages = json.load(open(os.path.join(CACHE, "pages_index.json"), encoding="utf-8"))["pages"]
    units = json.load(open(os.path.join(WORK, "units.json"), encoding="utf-8"))["units"]
    known = {p["slug"] for p in pages}
    by_slug = {}
    for u in units:
        by_slug.setdefault(u["slug"], []).append(u)
    for v in by_slug.values():
        v.sort(key=lambda u: u["part"])
    os.makedirs(OUT, exist_ok=True)
    stamp = datetime.datetime.now().astimezone().replace(microsecond=0).isoformat()
    report, rows, missing = {}, [], []
    for p in pages:
        slug, local = p["slug"], p["local_path"]
        src_hash = "sha256:" + p["sha256"]
        dest = os.path.join(OUT, local.replace("/", os.sep))
        old = existing_meta(dest)
        if old and old["source_hash"] == src_hash:
            body = open(dest, encoding="utf-8").read()
            en = open(os.path.join(CACHE, "pages", slug + ".md"), encoding="utf-8").read()
            _, en_code = split_code(en)
            _, zh_code = split_code(body)
            report[slug] = {
                "local_path": local,
                "code_blocks_identical": en_code == zh_code,
                "src": counts(en),
                "out": counts(body),
            }
            rows.append({"url": p["url"], "local_path": local, "status": "kept",
                         "source_hash": src_hash,
                         "translation_version": old["translation_version"]})
            continue
        parts = by_slug.get(slug, [])
        if not parts or any(not os.path.exists(os.path.join(ROOT, u["zh"])) for u in parts):
            missing.append(slug)
            rows.append({"url": p["url"], "local_path": local, "status": "missing",
                         "source_hash": src_hash, "translation_version": 0})
            continue
        zh = "\n".join(open(os.path.join(ROOT, u["zh"]), encoding="utf-8")
                       .read().replace("\r\n", "\n").strip("\n") for u in parts) + "\n"
        en = open(os.path.join(CACHE, "pages", slug + ".md"), encoding="utf-8").read()
        zh = splice_code(zh, en)
        en_body, en_code = split_code(en)
        zh_body, zh_code = split_code(zh)
        body = rewrite_images(zh)
        body = rewrite_links(body, slug, known, local)
        tv = (old["translation_version"] + 1) if old else VERSION
        os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
        with open(dest, "w", encoding="utf-8", newline="\n") as f:
            f.write("---\n")
            f.write(f"source_url: {p['url']}\n")
            f.write(f"source_hash: {src_hash}\n")
            f.write(f"translated_at: {stamp}\n")
            f.write(f"translation_version: {tv}\n")
            f.write("---\n\n")
            f.write(body)
        report[slug] = {
            "local_path": local,
            "code_blocks_identical": en_code == zh_code,
            "src": counts(en),
            "out": counts(zh),
        }
        rows.append({"url": p["url"], "local_path": local, "status": "translated",
                     "source_hash": src_hash, "translation_version": tv})
    manifest = {
        "host": "zed.dev",
        "doc_version": "unversioned",
        "translation_version": max([r["translation_version"] for r in rows] or [1]),
        "updated_at": stamp,
        "source": "https://zed.dev/docs",
        "counts": {"total": len(pages),
                   "translated": sum(1 for r in rows if r["status"] in ("translated", "kept")),
                   "written": sum(1 for r in rows if r["status"] == "translated"),
                   "kept": sum(1 for r in rows if r["status"] == "kept"),
                   "failed": len(missing)},
        "pages": rows,
    }
    with open(os.path.join(OUT, "_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=1)
        f.write("\n")
    json.dump(report, open(os.path.join(WORK, "report.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    problems = [s for s, r in report.items()
                if not r["code_blocks_identical"] or r["src"] != r["out"]]
    print(f"assembled {len(report)} pages; missing {len(missing)}; "
          f"structural problems {len(problems)}")
    if problems:
        print("PROBLEMS:", " ".join(sorted(problems)))
    if missing:
        print("MISSING:", " ".join(sorted(missing)))


if __name__ == "__main__":
    main()
