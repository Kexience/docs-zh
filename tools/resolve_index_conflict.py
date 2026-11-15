#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""解决 INDEX.md 的 rebase/merge 冲突：按「站点」行键合并两边表格。

规则：
- 行按 `|` 切，取第 2 列（站点）做键；同一站点出现两次时取「译文版本」更大的那行（相等时取 theirs）。
- 只出现在一侧的行（新站点）直接保留。
- 表格外的 `> ...` 脚注做并集去重，其余文本保留 HEAD 侧。

用法：python3 resolve_index_conflict.py /opt/data/docs-zh/INDEX.md
"""
import re
import sys
from collections import OrderedDict

ROW = re.compile(r"^\|\s*(.+?)\s*\|\s*unversioned\s*\||^\|\s*(.+?)\s*\|\s*v[\d.]+\s*\|")


def parse(block):
    rows, notes, other = [], [], []
    for ln in block.splitlines():
        s = ln.strip()
        if not s:
            continue
        if s.startswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if cells and cells[0] in ("站点",) or set(s) <= set("|-"):
                continue
            rows.append(cells)
        elif s.startswith(">"):
            notes.append(s)
        else:
            other.append(s)
    return rows, notes, other


def key(cells):
    return cells[0]


def ver(cells):
    try:
        return int(cells[2])
    except (IndexError, ValueError):
        return 0


def main(path):
    txt = open(path, encoding="utf-8").read()
    m = re.search(r"<<<<<<< [^\n]*\n(.*?)\n=======\n(.*?)\n>>>>>>> [^\n]*\n", txt, re.S)
    if not m:
        print("没有冲突块")
        return 0
    ours_rows, ours_notes, _ = parse(m.group(1))
    theirs_rows, theirs_notes, _ = parse(m.group(2))

    merged = OrderedDict()
    for cells in ours_rows + theirs_rows:
        k = key(cells)
        if k not in merged or ver(cells) > ver(merged[k]):
            merged[k] = cells
        # 版本相同则保留先出现的（HEAD 侧）
    # 保持原顺序：HEAD 顺序优先，再补 theirs 里多出来的
    order = [key(c) for c in ours_rows]
    order += [key(c) for c in theirs_rows if key(c) not in order]
    rows = ["| " + " | ".join(merged[k]) + " |" for k in order]

    notes = list(OrderedDict.fromkeys(ours_notes + theirs_notes))
    body = "\n".join(rows + ([""] + notes if notes else []))
    txt = txt[: m.start()] + body + "\n" + txt[m.end():]
    open(path, "w", encoding="utf-8").write(txt)
    print("合并 %d + %d 行 → %d 行（新站点: %s）" % (
        len(ours_rows), len(theirs_rows), len(rows),
        ", ".join(k for k in order if k not in {key(c) for c in theirs_rows}) or "无"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "INDEX.md"))
