---
source_url: https://zed.dev/docs/languages/erlang
source_hash: sha256:2c4b5abbb22da4f69f9a489945907af69297b8f1c94a10d7c00f6f37c99c6e58
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Erlang

Erlang 支持通过 [Erlang 扩展](https://github.com/zed-extensions/erlang)提供。

- Tree-sitter：[WhatsApp/tree-sitter-erlang](https://github.com/WhatsApp/tree-sitter-erlang)
- 语言服务器：
  - [erlang-ls/erlang_ls](https://github.com/erlang-ls/erlang_ls)
  - [WhatsApp/erlang-language-platform](https://github.com/WhatsApp/erlang-language-platform)

## 选择语言服务器

Erlang 扩展为 `erlang_ls` 和 `erlang-language-platform` 提供语言服务器支持。

`erlang_ls` 默认启用。

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）的 Languages > Erlang 下配置语言服务器，或添加到你的设置文件：

```json 
{
  "languages": {
    "Erlang": {
      "language_servers": ["elp", "!erlang-ls", "..."]
    }
  }
}
```

## 另见：

- [Elixir](./elixir.md)
- [Gleam](./gleam.md)
