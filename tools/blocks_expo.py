#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Block-level translation helper for long, highly repetitive pages.

Some docs.expo.dev pages (set-up-your-environment) repeat the same paragraphs
for every platform/device combination. Translating unique blocks once and
re-assembling the page keeps the wording consistent and avoids retyping.

Usage:
  python tools/blocks_expo.py split get-started__set-up-your-environment
  ... translate .work/expo/blocks/<uid>/NNN.zh (one file per unique block)
  python tools/blocks_expo.py join  get-started__set-up-your-environment
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = os.path.join(ROOT, ".cache", "docs.expo.dev", "pages")
WORK = os.path.join(ROOT, ".work", "expo")
BLOCKS = os.path.join(WORK, "blocks")


def split_blocks(text):
    """Split on blank lines, keeping the exact separators."""
    parts = re.split(r"(\n{2,})", text)
    blocks, seps = [], []
    for i, part in enumerate(parts):
        if i % 2 == 0:
            blocks.append(part)
        else:
            seps.append(part)
    return blocks, seps


def cmd_split(uid):
    text = open(os.path.join(PAGES, uid + ".md"), encoding="utf-8").read()
    blocks, seps = split_blocks(text)
    uniq, order = {}, []
    for b in blocks:
        if b and b not in uniq:
            uniq[b] = len(uniq)
            order.append(b)
    d = os.path.join(BLOCKS, uid)
    os.makedirs(d, exist_ok=True)
    for i, b in enumerate(order):
        open(os.path.join(d, "%03d.src" % i), "w", encoding="utf-8", newline="\n").write(b + "\n")
    json.dump({"blocks": blocks, "seps": seps, "unique": order, "count": len(uniq)},
              open(os.path.join(d, "_index.json"), "w", encoding="utf-8"),
              indent=1, ensure_ascii=False)
    print("%d blocks, %d unique -> %s" % (len(blocks), len(uniq), d))


def cmd_join(uid):
    d = os.path.join(BLOCKS, uid)
    idx = json.load(open(os.path.join(d, "_index.json"), encoding="utf-8"))
    out, missing = [], []
    for b in idx["blocks"]:
        if not b:
            out.append(b)
            continue
        i = idx["unique"].index(b)
        zh_path = os.path.join(d, "%03d.zh" % i)
        if os.path.exists(zh_path):
            out.append(open(zh_path, encoding="utf-8").read().rstrip("\n"))
        else:
            out.append(b)
            missing.append(i)
    text = ""
    for i, b in enumerate(out):
        text += b
        if i < len(idx["seps"]):
            text += idx["seps"][i]
    zh_path = os.path.join(WORK, "zh", uid + ".md")
    os.makedirs(os.path.dirname(zh_path), exist_ok=True)
    open(zh_path, "w", encoding="utf-8", newline="\n").write(text)
    print("wrote %s; %d blocks untranslated %s" % (
        zh_path, len(set(missing)), sorted(set(missing))[:20]))


if __name__ == "__main__":
    cmd = sys.argv[1]
    uid = sys.argv[2]
    {"split": cmd_split, "join": cmd_join}[cmd](uid)
