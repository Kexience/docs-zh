---
source_url: https://zed.dev/docs/languages/lua
source_hash: sha256:99cce81d2955851e5d9d5971e74d6db440afd13af254208d4ebbb4cee03044c3
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Lua

Lua 支持可通过 [Lua 扩展](https://github.com/zed-extensions/lua)获得。

- Tree-sitter：[tree-sitter-grammars/tree-sitter-lua](https://github.com/tree-sitter-grammars/tree-sitter-lua)
- 语言服务器：[LuaLS/lua-language-server](https://github.com/LuaLS/lua-language-server)

## luarc.json

要配置 LuaLS，你可以在项目根目录创建一个 `.luarc.json` 文件。

```json
{
  "$schema": "https://raw.githubusercontent.com/LuaLS/vscode-lua/master/setting/schema.json",
  "runtime.version": "Lua 5.4",
  "format.enable": true,
  "workspace.library": ["../somedir/library"]
}
```

所有可用的配置选项请参见 [LuaLS 设置文档](https://luals.github.io/wiki/settings/)，或者在 Zed 中编辑该文件时可用设置项会自动补全（例如 `runtime.version` 会把 `"Lua 5.1"`、`"Lua 5.2"`、`"Lua 5.3"`、`"Lua 5.4"` 和 `"LuaJIT"` 显示为可选值）。注意，从 VS Code 导入设置项时要移除 `Lua.` 前缀。（例如用 `runtime.version` 而不是 `Lua.runtime.version`）。

### LuaCATS 定义

LuaLS 可以借助 LuaCATS（Lua Comment and Type System）定义提供增强的 LSP 自动补全建议和类型校验。这些定义对许多常见 Lua 库可用，可以通过 `luarc.json` 中的 `workspace.library` 指定包含它们的本地路径。如果你把定义检出到项目的同级父目录（`../playdate-luacats`、`../love2d` 等），就可以用相对路径来完成。另外，你也可以为每个 LuaCATS 定义仓库在项目内创建子模块。

### LÖVE (Love2D) {#love2d}

要在 Zed 中使用 [LÖVE (Love2D)](https://love2d.org/)，请把 [LuaCATS/love2d](https://github.com/LuaCATS/love2d) 检出到一个名为 `love2d-luacats` 的文件夹中，该文件夹位于你项目的父文件夹内：

```sh
cd .. && git clone https://github.com/LuaCATS/love2d love2d-luacats
```

然后在你的 `.luarc.json` 中：

```
{
  "$schema": "https://raw.githubusercontent.com/LuaLS/vscode-lua/master/setting/schema.json",
  "runtime.version": "Lua 5.4",
  "workspace.library": ["../love2d-luacats"],
  "runtime.special": {
    "love.filesystem.load": "loadfile"
  }
}
```

### PlaydateSDK

要在 Zed 中使用 [Playdate Lua SDK](https://play.date/dev/)，请把 [playdate-luacats](https://github.com/notpeter/playdate-luacats) 检出到你项目的父文件夹中：

```sh
cd .. && git clone https://github.com/notpeter/playdate-luacats
```

然后在你的 `.luarc.json` 中：

```json
{
  "$schema": "https://raw.githubusercontent.com/LuaLS/vscode-lua/master/setting/schema.json",
  "runtime.version": "Lua 5.4",
  "runtime.nonstandardSymbol": [
    "+=",
    "-=",
    "*=",
    "/=",
    "//=",
    "%=",
    "<<=",
    ">>=",
    "&=",
    "|=",
    "^="
  ],
  "diagnostics.severity": { "duplicate-set-field": "Hint" },
  "diagnostics.globals": ["import"],
  "workspace.library": ["../playdate-luacats"],
  "format.defaultConfig": {
    "indent_style": "space",
    "indent_size": "4"
  },
  "format.enable": true,
  "runtime.builtin": { "io": "disable", "os": "disable", "package": "disable" }
}
```

### 内联提示

要在 Zed 中为 LuaLS 启用[内联提示](../configuring-languages.md#inlay-hints)

1. 在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > Lua 下配置内联提示，或添加到你的设置文件：

```json 
{
  "languages": {
    "Lua": {
      "inlay_hints": {
        "enabled": true,
        "show_type_hints": true,
        "show_parameter_hints": true,
        "show_other_hints": true
      }
    }
  }
}
```

2. 在 `.luarc.json` 中添加 `"hint.enable": true`。

## 格式化

### LuaLS 格式化

要用你的 LuaLS 启用自动格式化（由 [CppCXY/EmmyLuaCodeStyle](https://github.com/CppCXY/EmmyLuaCodeStyle) 提供），请确保你的 .luarc.json 中有 `"format.enable": true,`：

```json
{
  "$schema": "https://raw.githubusercontent.com/sumneko/vscode-lua/master/setting/schema.json",
  "format.enable": true
}
```

在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > Lua 下配置格式化，或添加到你的设置文件：

```json 
{
  "languages": {
    "Lua": {
      "format_on_save": "on",
      "formatter": "language_server"
    }
  }
}
```

你可以通过 `.editorconfig` 自定义各种 EmmyLuaCodeStyle 样式选项，所有可用选项见 [lua.template.editorconfig](https://github.com/CppCXY/EmmyLuaCodeStyle/blob/master/lua.template.editorconfig)。

### StyLua 格式化

另一个选择是使用 [StyLua](https://github.com/JohnnyMorganz/StyLua) 进行自动格式化：

1. 安装 [StyLua](https://github.com/JohnnyMorganz/StyLua)：`brew install stylua` 或 `cargo install stylua --features lua52,lua53,lua54,luau,luajit`（可以随意去掉你不需要的 Lua 版本）。
2. 在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中的 Languages > Lua 下配置格式化，或添加到你的设置文件：

```json 
{
  "languages": {
    "Lua": {
      "format_on_save": "on",
      "formatter": {
        "external": {
          "command": "stylua",
          "arguments": [
            "--syntax=Lua54",
            "--respect-ignores",
            "--stdin-filepath",
            "{buffer_path}",
            "-"
          ]
        }
      }
    }
  }
}
```

你可以在上面的命令行中（例如 `--syntax=Lua54`）或项目中的 `stylua.toml` 里为 StyLua 指定各种选项：

```toml
syntax = "Lua54"
column_width = 100
line_endings = "Unix"
indent_type = "Spaces"
indent_width = 4
quote_style = "AutoPreferDouble"
call_parentheses = "Always"
collapse_simple_statement = "All"

[sort_requires]
enabled = true
```

可用选项的完整列表请参见：[StyLua 选项](https://github.com/JohnnyMorganz/StyLua?tab=readme-ov-file#options)。
