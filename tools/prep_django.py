#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Prepare Django doc pages for translation.

Reads cleaned Markdown from .cache/docs.djangoproject.com/md/<path>, protects
fenced code blocks as @@CODE_n@@ placeholders, splits long prose at '## '
boundaries, and writes:

  .work/django/prose/<safe>[__pN].md     prose to translate (placeholders kept)
  .work/django/blocks/<safe>.json        fenced blocks, byte-exact, per page
  .work/django/index.json                page -> parts / blocks / hash
  .work/django/batches/b<N>.txt          part files assigned to one worker

Usage: python tools/prep_django.py [--prefix topics] [--chunk 18000] [--batch 110000]
"""
import hashlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = "docs.djangoproject.com"
CLEAN = os.path.join(ROOT, ".cache", HOST, "clean.json")
MD = os.path.join(ROOT, ".cache", HOST, "md")
WORK = os.path.join(ROOT, ".work", "django")
PROSE = os.path.join(WORK, "prose")
BLOCKS = os.path.join(WORK, "blocks")
BATCHES = os.path.join(WORK, "batches")

FENCE = re.compile(r"^(?P<indent>\s*)(?P<fence>`{3,}|~{3,})(?P<info>.*)$")
H2 = re.compile(r"^## ")


def protect_blocks(body):
    """Replace fenced code blocks with @@CODE_n@@ placeholders (1-based)."""
    lines = body.split("\n")
    out, blocks = [], []
    fence, buf, info = None, [], None
    for ln in lines:
        m = FENCE.match(ln)
        if fence is None:
            if m:
                fence, info, buf = m.group("fence"), m.group("info"), [ln]
                continue
            out.append(ln)
            continue
        buf.append(ln)
        tok = m.group("fence") if m else None
        if tok and tok[0] == fence[0] and len(tok) >= len(fence) and m.group("info").strip() == "":
            fence = None
            blocks.append({"index": len(blocks) + 1, "info": (info or "").strip(),
                           "text": "\n".join(buf)})
            out.append("@@CODE_%d@@" % len(blocks))
            buf = []
    if buf:  # unterminated fence: keep it, never lose text
        blocks.append({"index": len(blocks) + 1, "info": (info or "").strip(),
                       "text": "\n".join(buf)})
        out.append("@@CODE_%d@@" % len(blocks))
    return "\n".join(out), blocks


def chunk(prose, safe, limit):
    """Split at '## ' boundaries into parts <= limit, else return whole."""
    if len(prose) <= limit:
        return [(safe + ".md", prose)]
    lines = prose.split("\n")
    starts = [i for i, l in enumerate(lines) if H2.match(l)]
    if not starts:
        return [(safe + ".md", prose)]
    starts = [0] + starts
    groups, cur, cur_len = [], [], 0
    for idx, s in enumerate(starts):
        e = starts[idx + 1] if idx + 1 < len(starts) else len(lines)
        size = len("\n".join(lines[s:e]))
        if cur and cur_len + size > limit:
            groups.append(cur)
            cur, cur_len = [], 0
        cur.append((s, e))
        cur_len += size
    if cur:
        groups.append(cur)
    if len(groups) < 2:
        return [(safe + ".md", prose)]
    return [("%s__p%d.md" % (safe, gi), "\n".join(lines[g[0][0]:g[-1][1]]))
            for gi, g in enumerate(groups, 1)]


def main():
    prefix = "topics"
    tag = None          # separate batch dir, so a new prefix never disturbs a running round
    limit = 18000
    batch_max = 110000
    args = sys.argv[1:]
    if "--prefix" in args:
        prefix = args[args.index("--prefix") + 1]
    if "--tag" in args:
        tag = args[args.index("--tag") + 1]
    if "--chunk" in args:
        limit = int(args[args.index("--chunk") + 1])
    if "--batch" in args:
        batch_max = int(args[args.index("--batch") + 1])

    for d in (PROSE, BLOCKS, BATCHES):
        os.makedirs(d, exist_ok=True)

    pages = json.load(open(CLEAN, encoding="utf-8"))
    prefixes = [x for x in prefix.split(",") if x]
    todo = [p for p in pages
            if not prefixes or any(p["local_path"].startswith(x + "/") for x in prefixes)]
    index, parts_all = [], []
    for p in todo:
        rel = p["local_path"]
        src = os.path.join(MD, rel.replace("/", os.sep))
        body = open(src, encoding="utf-8").read().replace("\r\n", "\n")
        safe = rel[:-3].replace("/", "__")
        prose, blocks = protect_blocks(body)
        parts = chunk(prose, safe, limit)
        for name, text in parts:
            with open(os.path.join(PROSE, name), "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
        with open(os.path.join(BLOCKS, safe + ".json"), "w", encoding="utf-8", newline="\n") as f:
            json.dump(blocks, f, ensure_ascii=False, indent=1)
        index.append({
            "url": p["url"],
            "local_path": rel,
            "safe": safe,
            "source_hash": "sha256:" + p["sha256"],
            "prose_parts": [".work/django/prose/" + n for n, _ in parts],
            "zh_parts": [".work/django/zh/" + n for n, _ in parts],
            "blocks_file": ".work/django/blocks/%s.json" % safe,
            "chars": len(body),
            "prose_chars": len(prose),
            "code_blocks": len(blocks),
        })
        for n, t in parts:
            parts_all.append({"page": rel, "part": n, "chars": len(t)})

    # merge into the existing index so later prefixes (ref/, howto/) accumulate
    idx_path = os.path.join(WORK, "index.json")
    merged = {}
    if os.path.exists(idx_path):
        for e in json.load(open(idx_path, encoding="utf-8"))["pages"]:
            merged[e["local_path"]] = e
    for e in index:
        merged[e["local_path"]] = e
    index = [merged[k] for k in sorted(merged)]
    with open(idx_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"host": HOST, "prefix": prefix, "pages": index}, f, indent=1, ensure_ascii=False)

    # packing: keep pages whole where possible, then balance
    bdir = os.path.join(WORK, "batches" + ("_" + tag if tag else ""))
    os.makedirs(bdir, exist_ok=True)
    os.makedirs(BATCHES, exist_ok=True)
    target = bdir if tag else BATCHES
    batches, cur, cur_len = [], [], 0
    for it in parts_all:
        if cur and cur_len + it["chars"] > batch_max:
            batches.append(cur)
            cur, cur_len = [], 0
        cur.append(it)
        cur_len += it["chars"]
    if cur:
        batches.append(cur)
    for f in os.listdir(target):
        if f.endswith(".txt"):
            os.remove(os.path.join(target, f))
    manifest = []
    for i, b in enumerate(batches, 1):
        with open(os.path.join(target, "b%d.txt" % i), "w", encoding="utf-8", newline="\n") as f:
            for it in b:
                f.write(".work/django/prose/%s\t%d\t%s\n" % (it["part"], it["chars"], it["page"]))
        manifest.append({"batch": i, "parts": len(b), "chars": sum(x["chars"] for x in b)})
    with open(os.path.join(WORK, "batches%s.json" % ("_" + tag if tag else "")), "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, indent=1)
    print("%d pages this run (%d in index), %d parts, %d batches"
          % (len(todo), len(index), len(parts_all), len(batches)))
    for m in manifest:
        print("  b%-2d %2d parts %7d chars" % (m["batch"], m["parts"], m["chars"]))


if __name__ == "__main__":
    sys.exit(main())
