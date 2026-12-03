---
source_url: https://zed.dev/docs/languages/diff
source_hash: sha256:59f5f685c6a575fe08f143cb5764beb183bb4df92d3bc2f16616a1f5a9d122b6
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Diff

Zed 原生支持 Diff。

- Tree-sitter：[zed-industries/the-mikedavis/tree-sitter-diff](https://github.com/the-mikedavis/tree-sitter-diff)

## 配置

Zed 不会尝试格式化 diff 文件，且 [`remove_trailing_whitespace_on_save`](../reference/all-settings.md#remove-trailing-whitespace-on-save) 和 [`ensure-final-newline-on-save`](../reference/all-settings.md#ensure-final-newline-on-save) 都被设为 false。

Zed 会自动把扩展名为 `patch` 和 `diff` 的文件识别为 Diff 文件。要识别其他扩展名，请把它们加入 Zed settings.json 中的 `file_types`：

```json 
  "file_types": {
    "Diff": ["dif"]
  },
```
