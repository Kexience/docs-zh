#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Prepare nextjs.org docs for translation.

Input : .cache/nextjs.org/raw/<slug>.md     raw Markdown served by <url>.md
Output: .work/nextjs/units/<uid>.md         title + page prose, code fences replaced by @@CODE@@
        .work/nextjs/units.json             translation units (id / src / zh / bytes / slug)
        .work/nextjs/batches/batchNN.txt    unit ids, one per line
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.path.join(ROOT, ".cache", "nextjs.org")
RAW = os.path.join(CACHE, "raw")
WORK = os.path.join(ROOT, ".work", "nextjs")
UNITS = os.path.join(WORK, "units")
BATCHES = os.path.join(WORK, "batches")

BOILER = "> For an index of all documentation, see [/docs/llms.txt](/docs/llms.txt).\n"
TAIL_BOILER = "\n---\n\nFor a semantic overview of all documentation"
BATCH_TARGET = 100000  # bytes of source prose per batch
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")


def split_code(text):
    """Return (prose_with_@@CODE@@_placeholders, [code blocks verbatim])."""
    prose, blocks = [], []
    cur, marker = None, None
    for ln in text.split("\n"):
        m = FENCE.match(ln)
        if cur is None:
            if m:
                cur, marker = [ln], m.group(1)
                prose.append("@@CODE@@")
                continue
            prose.append(ln)
            continue
        cur.append(ln)
        if m and m.group(2).strip() == "" and m.group(1)[0] == marker[0] and \
                len(m.group(1)) >= len(marker):
            blocks.append("\n".join(cur))
            cur, marker = None, None
    if cur is not None:
        blocks.append("\n".join(cur))
    return "\n".join(prose), blocks


def unit_id(slug):
    return slug.replace("/", "__") if slug else "index"


def parse(raw):
    """Return (title, body) with frontmatter and llms.txt boilerplate removed."""
    text = raw.replace("\r\n", "\n")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    title = ""
    if m:
        tm = re.search(r"^title:\s*(.+?)\s*$", m.group(1), re.M)
        if tm:
            title = tm.group(1).strip().strip('"')
        text = text[m.end():]
    text = text.replace(BOILER, "", 1)
    tail = text.find(TAIL_BOILER)
    if tail != -1:
        text = text[:tail]
    return title, text.strip("\n") + "\n"


def main():
    for d in (UNITS, BATCHES):
        os.makedirs(d, exist_ok=True)
    idx = json.load(open(os.path.join(CACHE, "pages_index.json"), encoding="utf-8"))
    units = []
    for p in idx["pages"]:
        slug = p["slug"]
        uid = unit_id(slug)
        raw = open(os.path.join(RAW, uid + ".md"), encoding="utf-8").read()
        title, body = parse(raw)
        prose, blocks = split_code(body)
        content = f"# {title}\n\n{prose.strip(chr(10))}\n"
        src = os.path.join(UNITS, uid + ".md")
        with open(src, "w", encoding="utf-8", newline="\n") as f:
            f.write(content)
        units.append({
            "id": uid,
            "slug": slug,
            "src": os.path.relpath(src, ROOT).replace(os.sep, "/"),
            "zh": f".work/nextjs/zh/{uid}.md",
            "bytes": len(prose.encode()),
            "code_blocks": len(blocks),
            "url": p["url"],
            "local_path": p["local_path"],
        })
    json.dump({"count": len(units), "units": units},
              open(os.path.join(WORK, "units.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)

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
    total = sum(u["bytes"] for u in units)
    print(f"{len(units)} units, {total} prose bytes, "
          f"{sum(u['code_blocks'] for u in units)} code blocks, {len(batches)} batches")


if __name__ == "__main__":
    sys.exit(main())
