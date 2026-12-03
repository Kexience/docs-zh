---
source_url: https://zed.dev/docs/languages/opentofu
source_hash: sha256:b66d50ed1c6474ea8014435f2ec6d4a6d551b54b93217a0d7f74b7803cf4b881
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# OpenTofu

OpenTofu 支持可通过 [OpenTofu 扩展](https://github.com/ashpool37/zed-extension-opentofu)获得。

- Tree-sitter：[tree-sitter-grammars/tree-sitter-hcl](https://github.com/tree-sitter-grammars/tree-sitter-hcl)
- 语言服务器：[opentofu/tofu-ls](https://github.com/opentofu/tofu-ls)

## 配置

要在编辑 `.tf` 和 `.tfvars` 文件时自动使用 OpenTofu 扩展和语言服务器，
请卸载 Terraform 扩展，或在你的 settings.json 中添加以下内容：

```json
"file_types": {
  "OpenTofu": ["tf"],
  "OpenTofu Vars": ["tfvars"]
},
```

服务器设置的完整列表请参见[这里](https://github.com/opentofu/tofu-ls/blob/main/docs/SETTINGS.md)。
