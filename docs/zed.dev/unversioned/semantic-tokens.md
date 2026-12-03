---
source_url: https://zed.dev/docs/semantic-tokens
source_hash: sha256:caf336716a3de3f8eea3163ec66a713ae1c148512d2dad3a759e21263bc1e845
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 语义标记

语义标记通过使用来自语言服务器的信息提供更丰富的语法高亮。与纯粹基于语法的 tree-sitter 高亮不同，语义标记理解代码的含义——能区分局部变量与参数，或区分类定义与类引用。

## 启用语义标记

语义标记由 `semantic_tokens` 设置控制。默认情况下，语义标记是禁用的。

```json 
{
  "semantic_tokens": "combined"
}
```

该设置接受三个值：

| 值           | 说明                                                                                                                                                    |
| ------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `"off"`      | 不向语言服务器请求语义标记。仅使用 tree-sitter 高亮。（默认）                                                                                          |
| `"combined"` | 把 LSP 语义标记与 tree-sitter 高亮结合使用。tree-sitter 提供基础高亮，语义标记叠加额外信息。                                                          |
| `"full"`     | 仅使用 LSP 语义标记。对支持语义标记的缓冲区，完全禁用 tree-sitter 高亮。                                                                              |

你可以全局或按语言配置它：

```json 
{
  "semantic_tokens": "off",
  "languages": {
    "Rust": {
      "semantic_tokens": "combined"
    },
    "TypeScript": {
      "semantic_tokens": "full"
    }
  }
}
```

> **注意：** 更改 `semantic_tokens` 模式可能需要重启语言服务器才能生效。如果高亮没有立即更新，请从命令面板使用 <code class="hljs">editor: restart language server</code> 命令。

## 自定义标记颜色

语义标记通过规则来设置样式，这些规则把 LSP 标记类型和修饰符映射到主题样式或自定义颜色。Zed 提供了合理的默认值，但你可以在自己的 settings.json 中自定义：在 `global_lsp_settings.semantic_token_rules` 键下添加规则。

规则按顺序匹配，第一个匹配的规则生效。
用户定义的规则优先级最高，其次是扩展提供的语言规则，最后是 Zed 的默认值。

### 规则结构

每条规则可以指定：

| 属性               | 说明                                                                                                               |
| ------------------ | ------------------------------------------------------------------------------------------------------------------ |
| `token_type`       | 要匹配的 LSP 语义标记类型（例如 `"variable"`、`"function"`、`"class"`）。如果省略，则匹配所有类型。                |
| `token_modifiers`  | 必须全部存在的修饰符列表（例如 `["declaration"]`、`["readonly", "static"]`）。                                     |
| `style`            | 要尝试的主题样式名列表。使用当前主题中找到的第一个。                                                               |
| `foreground_color` | 以十六进制格式覆盖前景色（例如 `"#ff0000"`）。                                                                     |
| `background_color` | 以十六进制格式覆盖背景色。                                                                                         |
| `underline`        | 布尔值或十六进制颜色。若为 `true`，则用文本颜色加下划线。                                                          |
| `strikethrough`    | 布尔值或十六进制颜色。若为 `true`，则用文本颜色加删除线。                                                          |
| `font_weight`      | `"normal"` 或 `"bold"`。                                                                                           |
| `font_style`       | `"normal"` 或 `"italic"`。                                                                                         |

### 示例：高亮未解析的引用

要让未解析的引用更醒目：

```json 
{
  "global_lsp_settings": {
    "semantic_token_rules": [
      {
        "token_type": "unresolvedReference",
        "foreground_color": "#c93f3f",
        "font_weight": "bold"
      }
    ]
  }
}
```

### 示例：高亮不安全代码

要高亮 Rust 中的不安全操作：

```json 
{
  "global_lsp_settings": {
    "semantic_token_rules": [
      {
        "token_type": "punctuation",
        "token_modifiers": ["unsafe"],
        "foreground_color": "#AA1111",
        "font_weight": "bold"
      }
    ]
  }
}
```

### 示例：使用主题样式

与其硬编码颜色，不如引用主题中的样式：

```json 
{
  "global_lsp_settings": {
    "semantic_token_rules": [
      {
        "token_type": "variable",
        "token_modifiers": ["mutable"],
        "style": ["variable.mutable", "variable"]
      }
    ]
  }
}
```

使用当前主题中找到的第一个样式，这也提供了回退选项。

### 示例：禁用某个标记类型

要禁用某个特定标记类型的高亮，添加一条匹配它的空规则：

```json 
{
  "global_lsp_settings": {
    "semantic_token_rules": [
      {
        "token_type": "comment"
      }
    ]
  }
}
```

由于用户规则优先级最高且第一个匹配生效，这条空规则会阻止对注释标记应用任何样式。

## 默认规则

Zed 的默认语义标记规则把标准 LSP 标记类型映射到常见主题样式。例如：

- `function` → `function` 样式
- 带 `constant` 修饰符的 `variable` → `constant` 样式
- `class` → `type.class`、`class` 或 `type` 样式（取第一个找到的）
- 带 `documentation` 修饰符的 `comment` → `comment.documentation` 或 `comment.doc` 样式

完整的默认配置可以在 Zed 中用 <code class="hljs">zed: show default semantic token rules</code> 命令查看。

## 标准标记类型

语言服务器使用标准化类型来报告标记。常见类型包括：

| 类型            | 说明                               |
| --------------- | ---------------------------------- |
| `namespace`     | 命名空间或模块名                   |
| `type`          | 类型名                             |
| `class`         | 类名                               |
| `enum`          | 枚举类型名                         |
| `interface`     | 接口名                             |
| `struct`        | 结构体名                           |
| `typeParameter` | 泛型类型参数                       |
| `parameter`     | 函数/方法参数                      |
| `variable`      | 变量名                             |
| `property`      | 对象属性或结构体字段               |
| `enumMember`    | 枚举变体                           |
| `function`      | 函数名                             |
| `method`        | 方法名                             |
| `macro`         | 宏名                               |
| `keyword`       | 语言关键字                         |
| `comment`       | 注释                               |
| `string`        | 字符串字面量                       |
| `number`        | 数值字面量                         |
| `operator`      | 运算符                             |

常见修饰符包括：`declaration`、`definition`、`readonly`、`static`、`deprecated`、`async`、`documentation`、`defaultLibrary`，以及语言专属修饰符如 `unsafe`（Rust）或 `abstract`（TypeScript）。

完整规范见 [LSP 语义标记文档](https://microsoft.github.io/language-server-protocol/specifications/lsp/3.17/specification/#semanticTokenTypes)。

## 检查语义标记

要实时查看应用到代码上的语义标记，请从命令面板使用 <code class="hljs">dev: open highlights tree view</code> 命令。这会打开一个面板，显示当前缓冲区的所有高亮（包括语义标记），让你更容易理解应用了哪些标记并调试你的自定义规则。

## 故障排查

### 语义高亮没有出现

1. 确保该语言的 `semantic_tokens` 被设为 `"combined"` 或 `"full"`
2. 确认语言服务器支持语义标记（并非所有都支持）
3. 尝试用 <code class="hljs">editor: restart language server</code> 重启语言服务器
4. 检查 LSP 日志（<code class="hljs">dev: open language server logs</code>）中的错误

### 更改设置后颜色没有更新

对 `semantic_tokens` 模式的更改可能需要重启语言服务器。请从命令面板使用 <code class="hljs">editor: restart language server</code>。

### 主题样式没有被应用

确保你规则中的样式名与你主题中定义的样式匹配。`style` 数组提供回退选项——如果找不到第一个样式，Zed 会尝试下一个。
