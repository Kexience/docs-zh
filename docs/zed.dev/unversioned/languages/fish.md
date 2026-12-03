---
source_url: https://zed.dev/docs/languages/fish
source_hash: sha256:014564eebed7d76e2cd611c1988099b680966d40e824ee0aa6f289512503ec71
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Fish

Zed 中的 Fish 语言支持由社区维护的 [Fish 扩展](https://github.com/hasit/zed-fish)提供。
报告问题至：[https://github.com/hasit/zed-fish/issues](https://github.com/hasit/zed-fish/issues)

- Tree-sitter：[ram02z/tree-sitter-fish](https://github.com/ram02z/tree-sitter-fish)

### 格式化

Zed 支持使用 [`fish_indent`](https://fishshell.com/docs/current/cmds/fish_indent.html)等外部工具自动格式化 fish 代码，该工具随 fish 一起提供。

1. 确保 `fish_indent` 在你的 path 中可用，并检查版本：

```sh
which fish_indent
fish_indent --version
```

2. 配置 Zed 使用 `fish_indent` 自动格式化 fish 代码：

```json 
  "languages": {
    "Fish": {
      "formatter": {
        "external": {
          "command": "fish_indent"
        }
      }
    }
  },
```
