---
source_url: https://zed.dev/docs/languages/json
source_hash: sha256:d94504a87eed5b6c4077fca8c056b7687f921d26a8684818703a34eb76d95b46
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# JSON

Zed 原生支持 JSON。

- Tree-sitter：[tree-sitter/tree-sitter-json](https://github.com/tree-sitter/tree-sitter-json)
- 语言服务器：[zed-industries/json-language-server](https://github.com/zed-industries/json-language-server)

## JSON Lines 预览

打开 `.jsonl` 或 `.ndjson` 文件并运行 <code class="hljs">tabular data: open preview</code>，即可把它作为只读表格查看。使用 <code class="hljs">tabular data: open preview to the side</code> 可以让源文件与预览并排可见。

每个非空行都必须包含一个 JSON 对象。顶层键按它们在文件中首次出现的顺序成为列。第一条记录中的键保持其源文件顺序，后续记录中的新键追加到右侧。缺失的字段显示为空单元格。值保留其 JSON 表示，因此 `null`、`"null"` 和 `""` 仍相互区分；嵌套对象和数组以紧凑 JSON 显示。

预览会随你对源文件的编辑而更新。无效记录会显示错误并给出源文件行号。排序比较的是显示出来的文本，而更改列名或列顺序会清除当前生效的排序和过滤。

## JSONC

Zed 还支持 JSON 的一个超集 JSONC，它允许在 JSON 文件中使用单行注释（`//`）。
编辑这些文件时，你可以使用 `cmd-/`（macOS）或 `ctrl-/`（Linux）为当前行或选中内容切换注释。

## JSONC 的 Prettier 格式化

如果你对使用 `*.jsonc` 扩展名的文件执行 `Format Document`，或启用了 `format_on_save`，Zed 会调用 Prettier 作为格式化器。Prettier 有一个[尚未解决的问题](https://github.com/prettier/prettier/issues/15956)：它会为扩展名为 `jsonc` 的文件添加尾随逗号。使用 `.json` 扩展名的 JSONC 文件不受影响。

要绕过这一行为，你可以在 `.prettierrc` 配置文件中添加以下内容：

```json
{
  "overrides": [
    {
      "files": ["*.jsonc"],
      "options": {
        "parser": "json",
        "trailingComma": "none"
      }
    }
  ]
}
```

## JSON 语言服务器

Zed 开箱即用地自动支持对 `package.json` 和 `tsconfig.json` 文件进行 JSON Schema 校验，而 `json-language-server` 还可以使用项目文件中的 JSON Schema 定义、来自 [JSON Schema Store](https://www.schemastore.org)的定义或其他公开可用的 URL 来做 JSON 校验。

### 内联指定 Schema

要在 JSON 文件中内联指定 schema，请添加一个指向你的 json schema 文件的顶层 `$schema` 键。

例如，下面是为 [lua-language-server](https://github.com/LuaLS/lua-language-server/) 使用的 `.luarc.json`：

```json
{
  "$schema": "https://raw.githubusercontent.com/sumneko/vscode-lua/master/setting/schema.json",
  "runtime.version": "Lua 5.4"
}
```

### 通过设置指定 Schema

你可以在语言服务器设置中使用相对路径把 JSON Schema 与文件路径关联起来。Zed 会相对于你的项目根目录解析路径：

```json 
"lsp": {
  "json-language-server": {
    "settings": {
      "json": {
        "schemas": [
          {
            "fileMatch": ["config/*.json"],
            "url": "./schemas/custom-schema.json"
          },
          {
            "fileMatch": ["*.config.json"],
            "url": "~/global-schemas/shared.json"
          },
          {
            "fileMatch": ["*/*.luarc.json"],
            "url": "https://raw.githubusercontent.com/sumneko/vscode-lua/master/setting/schema.json"
          }
        ]
      }
    }
  }
}
```

以 `./` 开头的路径相对于工作树根目录解析。以 `~/` 开头的路径会展开到你的主目录。

你也可以通过在 Zed 的 settings.json 中指定[受支持的设置](https://github.com/Microsoft/vscode/blob/main/extensions/json-language-features/server/README.md#settings)，把它们传给 json-language-server：

<!--
待办：补充格式化器（prettier）设置（自动格式化、tab_size 等）
-->
