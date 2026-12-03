#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Assemble translated orca.dev pages into docs/, attach frontmatter, rewrite links.

Input : .cache/orca.dev/pages/<slug>.md      English source (from fetch_orca.py)
        .cache/orca.dev/pages/_index.json    url / slug / sha256
        .work/orca/zh/<slug>.md              translated body (first line = "# 标题")
Output: docs/orca.dev/unversioned/<path>.md
        docs/orca.dev/unversioned/_manifest.json
        .work/orca/report.json               per-page structural check
"""
import datetime
import json
import os
import posixpath
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "orca.dev")
SRC = os.path.join(CACHE, "pages")
ZH = os.path.join(ROOT, ".work", "orca", "zh")
OUT = os.path.join(ROOT, "docs", "orca.dev", "unversioned")
VERSION = 2

FENCE = re.compile(r"^(?P<indent>\s*)(?P<fence>`{3,}|~{3,})(?P<info>.*)$")


def local_path(slug):
    if slug == "index":
        return "index.md"
    return slug.replace("__", "/") + ".md"


def split_code(text):
    """Return (prose, blocks) where blocks holds fenced code verbatim."""
    blocks, prose = [], []
    cur = None
    for ln in text.split("\n"):
        m = FENCE.match(ln)
        if cur is None and m and m.group("info").strip() != "" or (cur is None and m):
            cur = [ln]
            continue
        if cur is not None:
            cur.append(ln)
            if m and m.group("info").strip() == "" and m.group("fence")[0] == cur[0].strip()[0] \
                    and len(m.group("fence")) >= len(cur[0].strip().split(" ")[0]):
                blocks.append("\n".join(cur))
                cur = None
            continue
        prose.append(ln)
    if cur is not None:
        blocks.append("\n".join(cur))
    return "\n".join(prose), blocks


def strip_code(text):
    out, cur = [], None
    for ln in text.split("\n"):
        m = FENCE.match(ln)
        if cur is None and m:
            cur = m.group("fence")[0]
            out.append("@@CODE@@")
            continue
        if cur is not None:
            if m and m.group("info").strip() == "" and m.group("fence")[0] == cur:
                cur = None
            continue
        out.append(ln)
    return "\n".join(out)


def counts(text):
    body = strip_code(text)
    return {
        "headings": len(re.findall(r"^#{1,6} ", body, re.M)),
        "images": len(re.findall(r"!\[[^\]]*\]\(", body)),
        "links": len(re.findall(r"(?<!!)\[[^\]]*\]\(", body)),
        "table_rows": len([l for l in body.split("\n") if l.strip().startswith("|")]),
        "code_blocks": len(re.findall(r"@@CODE@@", body)),
    }


def link_targets(text):
    body = strip_code(text)
    return sorted(re.findall(r"(?<!!)\[[^\]]*\]\(([^)\s]+)", body))


def fix_links(text, slug):
    src_local = posixpath.join("orca.dev", "unversioned", local_path(slug))

    def repl(m):
        href = m.group(1)
        frag = ""
        if "#" in href:
            href, frag = href.split("#", 1)
            frag = "#" + frag
        path = None
        for prefix in ("https://orca.dev", "http://orca.dev"):
            if href.startswith(prefix):
                path = href[len(prefix):]
        if path is None and href.startswith("/"):
            path = href
        if path is None:
            return m.group(0)
        if not path.startswith("/docs"):
            return m.group(0)
        if path in ("/docs", "/docs/"):
            target = "index.md"
        else:
            rest = path[len("/docs/"):].strip("/")
            target = rest + ".md"
        if not os.path.exists(os.path.join(OUT, target)):
            return m.group(0)
        rel = posixpath.relpath(posixpath.join("orca.dev", "unversioned", target), posixpath.dirname(src_local))
        return "[" + m.group(2) + "](" + rel + frag + ")"

    # only rewrite link destinations, not images
    text = re.sub(r"(?<!!)\[([^\]]*)\]\((https?://orca\.dev[^)\s]*|/docs[^)\s]*)\)", repl, text)

    def repl_rel(m):
        dest = m.group(2)
        frag = ""
        path = dest
        if "#" in path:
            path, frag = path.split("#", 1)
            frag = "#" + frag
        norm = posixpath.normpath(path)
        if norm.startswith("..") or norm == ".":
            return m.group(0)
        target = os.path.join(OUT, norm.replace("/", os.sep))
        if not os.path.exists(target):
            return m.group(0)
        rel = posixpath.relpath(posixpath.join("orca.dev", "unversioned", norm), posixpath.dirname(src_local))
        return "[" + m.group(1) + "](" + rel + frag + ")"

    return re.sub(r"(?<!!)\[([^\]]*)\]\(([^)\s:]+\.md(?:#[^)\s]*)?)\)", repl_rel, text)


def fix_images(text):
    return re.sub(r"!\[([^\]]*)\]\((/(?!/)[^)\s]*)\)", r"![\1](https://orca.dev\2)", text)


def main():
    index = json.load(open(os.path.join(SRC, "_index.json"), encoding="utf-8"))
    os.makedirs(OUT, exist_ok=True)
    stamp = datetime.datetime.now().astimezone().replace(microsecond=0).isoformat()
    report, pages = {}, []
    missing = []
    for url, info in index.items():
        slug = info["slug"]
        zh_path = os.path.join(ZH, slug + ".md")
        if not os.path.exists(zh_path):
            missing.append(slug)
            continue
        zh = open(zh_path, encoding="utf-8").read().replace("\r\n", "\n").strip() + "\n"
        en = open(os.path.join(SRC, slug + ".md"), encoding="utf-8").read().replace("\r\n", "\n").strip() + "\n"
        en_body, en_blocks = split_code(en)
        zh_body, zh_blocks = split_code(zh)
        same_blocks = en_blocks == zh_blocks
        ce, cz = counts(en), counts(zh)
        rel_targets_en = link_targets(en)
        body = fix_images(zh)
        body = fix_links(body, slug)
        local = local_path(slug)
        out = (
            "---\n"
            f"source_url: {url}\n"
            f"source_hash: sha256:{info['sha256']}\n"
            f"translated_at: {stamp}\n"
            f"translation_version: {VERSION}\n"
            "---\n\n"
            + body
        )
        dest = os.path.join(OUT, local.replace("/", os.sep))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, "w", encoding="utf-8", newline="\n").write(out)
        report[slug] = {
            "local_path": local,
            "code_blocks_identical": same_blocks,
            "src": ce,
            "out": cz,
            "links": len(rel_targets_en),
        }
        pages.append({
            "url": url,
            "local_path": local,
            "status": "translated",
            "source_hash": "sha256:" + info["sha256"],
            "translation_version": VERSION,
        })
    manifest = {
        "host": "orca.dev",
        "doc_version": "unversioned",
        "translation_version": VERSION,
        "updated_at": stamp,
        "source": "https://orca.dev/docs",
        "counts": {"total": len(index), "translated": len(pages), "failed": len(missing)},
        "pages": sorted(pages, key=lambda p: p["local_path"]),
    }
    json.dump(manifest, open(os.path.join(OUT, "_manifest.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    json.dump(report, open(os.path.join(ROOT, ".work", "orca", "report.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=2)
    problems = [s for s, r in report.items()
                if not r["code_blocks_identical"] or r["src"] != r["out"]]
    print(f"written {len(pages)}/{len(index)}; missing {len(missing)}; structural problems {len(problems)}")
    if problems:
        print("PROBLEMS:", " ".join(problems))
    if missing:
        print("MISSING:", " ".join(missing))


if __name__ == "__main__":
    main()
