#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Assemble translated nextjs.org pages into docs/nextjs.org/16.5.0/.

Input : .cache/nextjs.org/pages_index.json  page list (url / slug / sha256)
        .work/nextjs/units.json             translation units
        .work/nextjs/zh/<unit>.md           translated prose (with @@CODE@@ placeholders)
Output: docs/nextjs.org/16.5.0/<path>.md
        docs/nextjs.org/16.5.0/_manifest.json
        .work/nextjs/report.json            per-page structural check
"""
import datetime
import json
import os
import posixpath
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "nextjs.org")
WORK = os.path.join(ROOT, ".work", "nextjs")
OUT = os.path.join(ROOT, "docs", "nextjs.org", "16.5.0")
HOST = "https://nextjs.org"
VERSION = 1

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from prep_nextjs import split_code  # noqa: E402
from qa_nextjs import counts  # noqa: E402


def local_path(slug):
    return "index.md" if not slug else slug + ".md"


def link_from(from_local, tgt_slug):
    tgt = local_path(tgt_slug)
    rel = posixpath.relpath(tgt, posixpath.dirname(from_local) or ".")
    if rel.startswith(".."):
        return rel
    return "./" + rel if "/" not in rel else rel


def rewrite_links(text, slug, known, local):
    base_dir = posixpath.dirname(slug)

    def target_of(path):
        p = path.split("#", 1)[0].split("?", 1)[0]
        if p.startswith(HOST):
            p = p[len(HOST):]
        p = p.lstrip("/")
        if p.startswith("docs/"):
            p = p[len("docs/"):]
        p = p.strip("/")
        if p.endswith(".md"):
            p = p[:-3]
        return p

    def repl_docs(m):
        label, href = m.group(1), m.group(2)
        frag = ""
        if "#" in href:
            href, frag = href.split("#", 1)
            frag = "#" + frag
        href = href.split("?", 1)[0]
        tgt = target_of(href)
        if tgt in known:
            return "[" + label + "](" + link_from(local, tgt) + frag + ")"
        remote = HOST + "/docs" + ("" if not tgt else "/" + tgt)
        return "[" + label + "](" + remote + frag + ")"

    def repl_root(m):
        label, href = m.group(1), m.group(2)
        return "[" + label + "](" + HOST + href + ")"

    def repl_rel(m):
        label, href = m.group(1), m.group(2)
        frag = ""
        if "#" in href:
            href, frag = href.split("#", 1)
            frag = "#" + frag
        joined = posixpath.normpath(posixpath.join(base_dir, href))
        tgt = joined[:-3] if joined.endswith(".md") else joined
        if tgt in known:
            return "[" + label + "](" + link_from(local, tgt) + frag + ")"
        return "[" + label + "](" + HOST + "/docs/" + tgt + frag + ")"

    # links whose URL points anywhere under /docs (site-relative or absolute)
    text = re.sub(r"(?<!!)\[([^\]]*)\]\((" + re.escape(HOST) + r"/docs[^)\s]*|/docs[^)\s]*)\)",
                  repl_docs, text)
    # other site-relative URLs (/blog, /learn, ...) become absolute
    text = re.sub(r"(?<!!)\[([^\]]*)\]\((/(?!/)[^)\s]*)\)", repl_root, text)
    # any remaining relative .md links
    text = re.sub(r"(?<!!)\[([^\]]*)\]\(((?:\.{1,2}/)[^)\s]*\.md(?:#[^)\s]*)?)\)",
                  repl_rel, text)
    # MDX href props
    text = re.sub(r'href="(/docs[^"]*)"', lambda m: 'href="' + HOST + m.group(1) + '"', text)
    # reference-style link definitions: [label]: /docs/...
    def repl_ref(m):
        label, href = m.group(1), m.group(2)
        frag = ""
        if "#" in href:
            href, frag = href.split("#", 1)
            frag = "#" + frag
        tgt = target_of(href)
        if tgt in known:
            return "[" + label + "]: " + link_from(local, tgt) + frag
        return "[" + label + "]: " + (href if href.startswith("http")
                                      else HOST + "/docs/" + tgt) + frag

    text = re.sub(r"^\[([^\]]+)\]:\s*(\S+)\s*$", repl_ref, text, flags=re.M)
    return text


def splice_code(zh, en):
    """Fill every @@CODE@@ placeholder with the source block, byte for byte.

    The translation may either keep placeholders (no fences at all) or carry the
    fenced blocks itself; in the latter case it is returned untouched.
    """
    en_prose, en_code = split_code(en)
    zh_prose, zh_code = split_code(zh)
    if zh_code:
        return zh
    pieces = zh.split("@@CODE@@")
    if len(pieces) != len(en_code) + 1:
        return zh
    out = [pieces[0]]
    for block, tail in zip(en_code, pieces[1:]):
        out.append(block)
        out.append(tail)
    return "".join(out)


def rewrite_images(text):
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
    force = "--force" in sys.argv[1:]
    pages = json.load(open(os.path.join(CACHE, "pages_index.json"), encoding="utf-8"))["pages"]
    units = json.load(open(os.path.join(WORK, "units.json"), encoding="utf-8"))["units"]
    known = {p["slug"] for p in pages}
    by_slug = {u["slug"]: u for u in units}
    os.makedirs(OUT, exist_ok=True)
    stamp = datetime.datetime.now().astimezone().replace(microsecond=0).isoformat()
    report, rows, missing = {}, [], []
    for p in pages:
        slug, local = p["slug"], p["local_path"]
        src_hash = "sha256:" + p["sha256"]
        dest = os.path.join(OUT, local.replace("/", os.sep))
        old = existing_meta(dest)
        if not force and old and old["source_hash"] == src_hash and os.path.exists(dest):
            body = open(dest, encoding="utf-8").read()
            en = open(os.path.join(CACHE, "raw", (slug.replace("/", "__") or "index") + ".md"),
                      encoding="utf-8").read()
            _, en_code = split_code(en)
            _, zh_code = split_code(body)
            u0 = by_slug.get(slug)
            src_text = open(os.path.join(ROOT, u0["src"]), encoding="utf-8").read() if u0 else en
            report[slug] = {
                "local_path": local,
                "code_blocks_identical": en_code == zh_code,
                "src": counts(src_text),
                "out": counts(split_code(body)[0]),
            }
            rows.append({"url": p["url"], "local_path": local, "status": "kept",
                         "source_hash": src_hash,
                         "translation_version": old["translation_version"]})
            continue
        u = by_slug.get(slug)
        zh_path = os.path.join(ROOT, u["zh"]) if u else None
        if not zh_path or not os.path.exists(zh_path):
            missing.append(slug or "index")
            rows.append({"url": p["url"], "local_path": local, "status": "missing",
                         "source_hash": src_hash, "translation_version": 0})
            continue
        zh = open(zh_path, encoding="utf-8").read().replace("\r\n", "\n").strip("\n") + "\n"
        en = open(os.path.join(CACHE, "raw", (slug.replace("/", "__") or "index") + ".md"),
                  encoding="utf-8").read()
        # original body without frontmatter/boilerplate, for code splicing
        from prep_nextjs import parse
        _, en_body = parse(en)
        en_prose, en_code = split_code(en_body)
        zh_prose, zh_code = split_code(zh)
        src_text = open(os.path.join(ROOT, u["src"]), encoding="utf-8").read()
        body = rewrite_images(zh)
        # the site's .md exporter escapes backticks in link descriptions; unescape
        body = body.replace("\\`", "`")
        body = rewrite_links(body, slug, known, local)
        body = splice_code(body, en_body)
        tv = old["translation_version"] if old else VERSION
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
            "code_blocks_identical": en_code == split_code(body)[1],
            "src": counts(src_text),
            "out": counts(zh_prose),
        }
        rows.append({"url": p["url"], "local_path": local, "status": "translated",
                     "source_hash": src_hash, "translation_version": tv})
    manifest = {
        "host": "nextjs.org",
        "doc_version": "16.5.0",
        "translation_version": max([r["translation_version"] for r in rows] or [1]),
        "updated_at": stamp,
        "source": "https://nextjs.org/docs",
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
        print("MISSING:", " ".join(missing))


if __name__ == "__main__":
    main()
