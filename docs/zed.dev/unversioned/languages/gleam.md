---
source_url: https://zed.dev/docs/languages/gleam
source_hash: sha256:8a71ca4dea1c4cb6ca0aecab64dcde12b5d4baee3dd9addc5f212255d84021d5
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Gleam

Gleam 支持通过 [Gleam 扩展](https://github.com/gleam-lang/zed-gleam)提供。想了解 Gleam，见[文档](https://gleam.run/documentation/)或查看 [`stdlib` 参考](https://hexdocs.pm/gleam_stdlib/)。Gleam 语言服务器功能丰富，包括跳转到定义、自动导入，以及[更多](https://gleam.run/language-server/)。

- Tree-sitter：[gleam-lang/tree-sitter-gleam](https://github.com/gleam-lang/tree-sitter-gleam)
- 语言服务器：[gleam lsp](https://github.com/gleam-lang/gleam/tree/main/language-server)

## 在 Gleam 中使用 Tailwind CSS 语言服务器

要在 Gleam 文件中获得 [Tailwind CSS 语言服务器](https://github.com/tailwindlabs/tailwindcss-intellisense/tree/HEAD/packages/tailwindcss-language-server#readme)的全部功能（自动补全、lint 等），你需要为 Gleam 启用该语言服务器，并通过把以下内容添加到 `settings.json` 来配置它到哪里查找 CSS 类名：

```json 
{
  "languages": {
    "Gleam": {
      "language_servers": ["tailwindcss-language-server", "..."]
    }
  },
  "lsp": {
    "tailwindcss-language-server": {
      "settings": {
        "experimental": {
          "classRegex": ["\"([^\"]*)\""]
        }
      }
    }
  }
}
```

这既适用于普通字符串字面量，也适用于类名作为字符串参数传入的 [Lustre](https://github.com/lustre-labs/lustre) 视图模板。

另见：

- [Elixir](./elixir.md)
- [Erlang](./erlang.md)
