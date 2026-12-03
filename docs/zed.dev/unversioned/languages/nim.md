---
source_url: https://zed.dev/docs/languages/nim
source_hash: sha256:8121d1206d6dadbe635b26f2213d751fa9e21c2ccaf2cd6b6b61806162b77c94
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Nim

Zed 中的 Nim 语言支持由社区维护的 [Nim 扩展](https://github.com/foxoman/zed-nim)提供。
问题请反馈至：[https://github.com/foxoman/zed-nim/issues](https://github.com/foxoman/zed-nim/issues)

- Tree-sitter：[alaviss/tree-sitter-nim](https://github.com/alaviss/tree-sitter-nim)
- 语言服务器：[nim-lang/langserver](https://github.com/nim-lang/langserver)

## 格式化

要把 [arnetheduck/nph](https://github.com/arnetheduck/nph) 用作格式化器，请按 [nph 安装说明](https://github.com/arnetheduck/nph?tab=readme-ov-file#installation)操作。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > Nim 下配置格式化，或添加到你的设置文件：

```json 
  "languages": {
    "Nim": {
      "formatter": {
        "external": {
          "command": "nph",
          "arguments": ["-"]
        }
      }
    }
  }
```
