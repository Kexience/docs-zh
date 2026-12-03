---
source_url: https://zed.dev/docs/languages/terraform
source_hash: sha256:a6d272a9bb680330246dc2cc8c1ca39f51d81749be5f36dfab6425ebc0687a92
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Terraform

Terraform 支持可通过 [Terraform 扩展](https://github.com/zed-extensions/terraform)获得。

- Tree-sitter：[tree-sitter-grammars/tree-sitter-hcl](https://github.com/tree-sitter-grammars/tree-sitter-hcl)
- 语言服务器：[hashicorp/terraform-ls](https://github.com/hashicorp/terraform-ls)

## 配置

<!--
TBD: Add example using `rootModulePaths` to match upstream example https://github.com/hashicorp/terraform-ls/blob/main/docs/SETTINGS.md#vs-code
-->

Terraform 语言服务器可以在你的 `settings.json` 中配置，例如：

```json 
{
  "lsp": {
    "terraform-ls": {
      "initialization_options": {
        "experimentalFeatures": {
          "prefillRequiredFields": true
        }
      }
    }
  }
}
```

完整的服务器设置列表见[这里](https://github.com/hashicorp/terraform-ls/blob/main/docs/SETTINGS.md)。
