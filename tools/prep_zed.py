#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Prepare zed.dev docs for translation.

Input : .cache/zed.dev/raw/<slug>.md   raw Markdown served by https://zed.dev/docs/<slug>.md
Output: .cache/zed.dev/pages/<slug>.md  cleaned page (site boilerplate line removed)
        .cache/zed.dev/parts/<slug>.partN.md  chunks of the two huge reference pages
        .work/zed/units.json            translation units (id / src / zh / bytes / slug)
        .work/zed/batches/batchNN.txt   unit ids, one per line (also printed)
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "zed.dev")
RAW = os.path.join(CACHE, "raw")
PAGES = os.path.join(CACHE, "pages")
PARTS = os.path.join(CACHE, "parts")
WORK = os.path.join(ROOT, ".work", "zed")
BATCHES = os.path.join(WORK, "batches")

BOILER = "> For the complete documentation index and Markdown links, see [llms.txt](/docs/llms.txt).\n\n"
SPLIT_THRESHOLD = 45000   # bytes; bigger pages get chunked
PART_TARGET = 70000       # bytes per chunk
BATCH_TARGET = 85000      # bytes of source per worker batch


def unit_id(slug):
    return slug.replace("/", "__")


def clean(text):
    text = text.replace("\r\n", "\n")
    if text.startswith(BOILER):
        text = text[len(BOILER):]
    return text.strip("\n") + "\n"


def split_parts(slug, text):
    """Split a huge page into <= PART_TARGET chunks at safe boundaries."""
    if len(text.encode()) <= SPLIT_THRESHOLD:
        return [text]
    if slug == "all-actions":
        # entries start at "<dt"
        boundaries = [i for i, ln in enumerate(text.split("\n")) if ln.startswith("<dt")]
    elif slug == "reference/all-settings":
        boundaries = [i for i, ln in enumerate(text.split("\n")) if ln.startswith("## ")]
    else:
        boundaries = []
    if not boundaries:
        return [text]
    lines = text.split("\n")
    chunks, start = [], 0
    for idx, b in enumerate(boundaries):
        nxt = boundaries[idx + 1] if idx + 1 < len(boundaries) else len(lines)
        size = len("\n".join(lines[start:nxt]).encode())
        if size >= PART_TARGET and nxt < len(lines):
            chunks.append("\n".join(lines[start:nxt]).rstrip("\n") + "\n")
            start = nxt
    chunks.append("\n".join(lines[start:]).rstrip("\n") + "\n")
    return chunks


def main():
    for d in (PAGES, PARTS, BATCHES):
        os.makedirs(d, exist_ok=True)
    idx = json.load(open(os.path.join(CACHE, "pages_index.json"), encoding="utf-8"))
    units = []
    for p in idx["pages"]:
        slug = p["slug"]
        src = os.path.join(RAW, slug + ".md")
        text = clean(open(src, "rb").read().decode("utf-8"))
        page_path = os.path.join(PAGES, slug + ".md")
        os.makedirs(os.path.dirname(page_path) or ".", exist_ok=True)
        open(page_path, "w", encoding="utf-8", newline="\n").write(text)
        chunks = split_parts(slug, text)
        for n, chunk in enumerate(chunks, 1):
            if len(chunks) == 1:
                uid, srcp = unit_id(slug), page_path
            else:
                uid = f"{unit_id(slug)}.part{n}"
                srcp = os.path.join(PARTS, uid + ".md")
                open(srcp, "w", encoding="utf-8", newline="\n").write(chunk)
            units.append({
                "id": uid,
                "slug": slug,
                "part": n if len(chunks) > 1 else 0,
                "parts": len(chunks),
                "src": os.path.relpath(srcp, ROOT).replace(os.sep, "/"),
                "zh": f".work/zed/zh/{uid}.md",
                "bytes": len(chunk.encode()),
                "url": p["url"],
            })
    json.dump({"count": len(units), "units": units},
              open(os.path.join(WORK, "units.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)

    # pack units into batches, keeping declared order, big units alone
    batches, cur, cur_bytes = [], [], 0
    for u in units:
        if cur and cur_bytes + u["bytes"] > BATCH_TARGET:
            batches.append(cur)
            cur, cur_bytes = [], 0
        cur.append(u)
        cur_bytes += u["bytes"]
    if cur:
        batches.append(cur)
    for i, b in enumerate(batches, 1):
        name = f"batch{i:02d}.txt"
        with open(os.path.join(BATCHES, name), "w", encoding="utf-8") as f:
            f.write("\n".join(u["id"] for u in b) + "\n")
        print(f"{name}: {len(b)} units, {sum(u['bytes'] for u in b)} bytes, "
              f"{b[0]['id']} .. {b[-1]['id']}")
    print(f"{len(units)} units in {len(batches)} batches")


if __name__ == "__main__":
    sys.exit(main())
