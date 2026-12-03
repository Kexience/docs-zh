---
source_url: https://zed.dev/docs/languages/jsonnet
source_hash: sha256:02ac610eb12b6fe5b6e7288b9cb51a6f5a563af1b234ea3ec0a0df1b6b7ff2ae
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Jsonnet

Zed 中的 Jsonnet 语言支持由社区维护的 [Jsonnet 扩展](https://github.com/narqo/zed-jsonnet)提供。

- Tree-sitter：[sourcegraph/tree-sitter-jsonnet](https://github.com/sourcegraph/tree-sitter-jsonnet)
- 语言服务器：[grafana/jsonnet-language-server](https://github.com/grafana/jsonnet-language-server)

## 配置

工作区配置选项可以通过 `settings.json` 的 `lsp` 设置传递给语言服务器。

下面的示例配置 `jsonnet-language-server` 以解析 [tanka](https://tanka.dev) 的导入路径：

```json 
{
  "lsp": {
    "jsonnet-language-server": {
      "settings": {
        "resolve_paths_with_tanka": true
      }
    }
  }
}
```
