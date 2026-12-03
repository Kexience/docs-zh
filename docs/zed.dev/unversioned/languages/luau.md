---
source_url: https://zed.dev/docs/languages/luau
source_hash: sha256:08a78a4c05622a7ce04825a7e73dcd0a4294dabe939b97bb058818703291acef
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Luau

[Luau](https://luau.org/) 是一种源自 Lua 的快速、小巧、安全、渐进式类型化的可嵌入脚本语言。Luau 由 Roblox 开发，以 MIT 许可证发布。

Zed 中的 Luau 语言支持由社区维护的 [Luau 扩展](https://github.com/4teapo/zed-luau)提供。
问题请反馈至：[https://github.com/4teapo/zed-luau/issues](https://github.com/4teapo/zed-luau/issues)

- Tree-sitter：[4teapo/tree-sitter-luau](https://github.com/4teapo/tree-sitter-luau)
- 语言服务器：[JohnnyMorganz/luau-lsp](https://github.com/JohnnyMorganz/luau-lsp)

## 配置

配置说明请参见 [Luau Zed 扩展的 README](https://github.com/4teapo/zed-luau)。

## 格式化

要支持自动格式化你的代码，可以使用 [JohnnyMorganz/StyLua](https://github.com/JohnnyMorganz/StyLua)，这是一个 Lua 代码格式化器。

安装方式：

```sh
# macOS via Homebrew
brew install stylua
# Or via Cargo
cargo install stylua --features lua52,lua53,lua54,luau
```

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > Luau 下配置格式化，或添加到你的设置文件：

```json 
  "languages": {
    "Luau": {
      "formatter": {
        "external": {
          "command": "stylua",
          "arguments": ["-"]
        }
      }
    }
  }
```
