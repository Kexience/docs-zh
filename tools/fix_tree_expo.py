#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Copy directory-tree indentation from the source page into the translated page.

The docs.expo.dev Markdown export renders file trees as one paragraph per line
indented with figure/en spaces (U+2002/U+2003), which are easy to mangle when
retyping. This script aligns every translated line of the form "`name`" with the
leading whitespace of the matching source line.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = os.path.join(ROOT, ".cache", "docs.expo.dev", "pages")
WORK = os.path.join(ROOT, ".work", "expo")


def tree_lines(text):
    out = {}
    for line in text.split("\n"):
        m = re.match(r"^([^\S\n]*)(`[^`]+`)$", line)
        if m:
            out.setdefault(m.group(2), m.group(1))
    return out


def main():
    units = json.load(open(os.path.join(WORK, "units.json"), encoding="utf-8"))
    changed = 0
    for u in units:
        zh_path = os.path.join(ROOT, u["zh"])
        if not os.path.exists(zh_path):
            continue
        src = open(os.path.join(PAGES, u["id"] + ".md"), encoding="utf-8").read()
        src_tree = tree_lines(src)
        if not src_tree:
            continue
        lines = open(zh_path, encoding="utf-8").read().split("\n")
        out = []
        for line in lines:
            m = re.match(r"^([^\S\n]*)(`[^`]+`)$", line)
            if m and m.group(2) in src_tree:
                want = src_tree[m.group(2)]
                if want != m.group(1):
                    line = want + m.group(2)
                    changed += 1
            out.append(line)
        open(zh_path, "w", encoding="utf-8", newline="\n").write("\n".join(out))
    print("aligned %d tree lines" % changed)


if __name__ == "__main__":
    sys.exit(main())
