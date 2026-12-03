#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Write one worker spec file per batch: .work/zed/SPEC_batchNN.md"""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORK = os.path.join(ROOT, ".work", "zed")
BATCHES = os.path.join(WORK, "batches")

SPEC = """# 任务：把 Zed 官方文档译成中文（批次 __NN__）

工作目录 `D:\\code\\docs-zh`，就在当前工作区，不要新建 worktree，不要改 `tools/`、`docs/`、`INDEX.md`。

## 本批 unit 见下方清单__NOTE__

| unit id | 源文件（英文） | 译文写到 |
|---|---|---|
__ROWS__

## 硬性规则

1. 每个译文文件只写正文：正文首行是翻译后的 `# 标题`；分段 unit（形如 `*.part2`）若该段原文首行不是 H1，译文首行也不要补 H1，按原文开头照译。
2. 结构逐项对应原文：标题数、段落、列表项、表格行、图片、链接数一致；标题里的锚点 `{#anchor}` 原样保留，只译标题文字。
3. **代码块逐字节复制**：围栏标记、语言标记、缩进、注释、空行、命令参数一个字符都不改；代码块内容绝不翻译。
4. 行内代码（反引号内容）原样保留；命令名、设置键、JSON 字段、快捷键、UI 控件名保留英文，控件名用粗体（如 **Settings → Editor**）。
5. 链接：`](...)` 里的 URL 原样保留，链接文字译成中文；图片 `![alt](src)` 的 src 不动，alt 可译。
6. 表格保持 Markdown 表格语法，单元格译文不得含未转义的 `|`；表内 `<code class="hljs">` 等 HTML 原样保留。
7. 提示块保持引用块：`> **Note:**` → `> **注意：**`，`> **Warning:**` → `> **警告：**`，`> **Tip:**` → `> **提示：**`。
8. 不加 frontmatter，不加译者注，不增删章节，不要留 TODO 或未译的英文段落。
9. 术语与语气见 `.work/zed/STYLE.md`，动手前先读一遍。

## 自检（必须做）

```
python tools/qa_zed.py --batch __NN__
```

输出必须是 `0 mismatch, 0 missing`。若有 mismatch，按它报的字段（headings / links / table_rows / images / code_identical）对照原文补齐，再跑一次，直到通过。

## 完成时只回一句

`batch__NN__ done: <unit 数> units, qa ok`
"""


def main():
    nn = int(sys.argv[1]) if len(sys.argv) > 1 else None
    units = json.load(open(os.path.join(WORK, "units.json"), encoding="utf-8"))["units"]
    by_id = {u["id"]: u for u in units}
    for name in sorted(os.listdir(BATCHES)):
        bnn = int(name[5:7])
        if nn and bnn != nn:
            continue
        ids = open(os.path.join(BATCHES, name), encoding="utf-8").read().split()
        rows = "\n".join(
            "| `" + uid + "` | `" + by_id[uid]["src"] + "` | `" + by_id[uid]["zh"] + "` |"
            for uid in ids)
        parts = [u for u in (by_id[i] for i in ids) if u["parts"] > 1]
        note = ""
        if parts:
            note = ("\n\n> 分段 unit：" + "、".join(
                "`" + p["id"] + "`（`" + p["slug"] + "` 第 " + str(p["part"]) + "/"
                + str(p["parts"]) + " 段）" for p in parts)
                + "——只译本段内容，段内没有 H1 就不要补标题，不要跨段合并。")
        text = (SPEC.replace("__NN__", f"{bnn:02d}")
                    .replace("__NOTE__", note)
                    .replace("__ROWS__", rows))
        out = os.path.join(WORK, f"SPEC_batch{bnn:02d}.md")
        open(out, "w", encoding="utf-8", newline="\n").write(text)
        print(out, len(ids), "units")


if __name__ == "__main__":
    main()
