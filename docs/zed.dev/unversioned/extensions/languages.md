---
source_url: https://zed.dev/docs/extensions/languages
source_hash: sha256:35f20391ad5be8ce074c54cab3a1bf86fbd6b33dcc0eccc29a87660c47403167
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 语言扩展

Zed 中的语言支持由几个组成部分构成：

- 语言元数据与配置
- 语法
- 查询
- 语言服务器

## 语言元数据

Zed 支持的每种语言都必须在扩展 `languages` 目录下的一个子目录中定义。

该子目录必须包含一个名为 `config.toml` 的文件，其结构如下：

```toml
name = "My Language"
grammar = "my-language"
path_suffixes = ["myl"]
line_comments = ["# "]
```

- `name`（必填）是会在 Select Language 下拉列表中显示的人类可读名称。
- `grammar`（必填）是语法的名称。语法是单独注册的，下面会介绍。
- `path_suffixes` 是应与该语言关联的文件后缀数组。与设置中的 `file_types` 不同，它不支持 glob 模式。
- `line_comments` 是用于标识该语言行注释的字符串数组。它用于 `editor::ToggleComments` 快捷键：<kbd class="keybinding">cmd-/&#124;ctrl-k ctrl-c</kbd> 用于切换代码行的注释。
- `tab_size` 定义该语言使用的缩进/制表符宽度（默认为 `4`）。
- `hard_tabs` 表示缩进使用制表符（`true`）还是空格（`false`，为默认值）。
- `first_line_pattern` 是一个正则表达式，可以与（上面的）`path_suffixes` 或设置中的 `file_types` 配合使用，以匹配应使用该语言的文件。例如，Zed 用它通过匹配脚本第一行的 [shebang 行](https://github.com/zed-industries/zed/blob/main/crates/grammars/src/bash/config.toml) 来识别 Shell 脚本。
- `debuggers` 是用于标识该语言中调试器的字符串数组。当启动调试器的 `New Process Modal` 时，Zed 会按该数组中条目的顺序排列可用调试器。

<!--
TBD: Document `language_name/config.toml` keys

- autoclose_before
- brackets (start, end, close, newline, not_in: ["comment", "string"])
- word_characters
- prettier_parser_name
- opt_into_language_servers
- code_fence_block_name
- scope_opt_in_language_servers
- collapsed_placeholder
- auto_indent_on_paste, auto_indent_using_last_non_empty_line
- overrides: `[overrides.element]`, `[overrides.string]`
-->

## 语法

Zed 使用 [Tree-sitter](https://tree-sitter.github.io) 解析库来提供内置的语言相关功能。许多语言都有可用的语法，你也可以[开发自己的语法](https://tree-sitter.github.io/tree-sitter/creating-parsers/3-writing-the-grammar.html)。越来越多的 Zed 功能是通过对语法树进行模式匹配的 Tree-sitter 查询实现的。如前所述，在扩展中定义的每种语言都必须指定用于解析的 Tree-sitter 语法名称。这些语法随后在扩展的 `extension.toml` 文件中单独注册，如下所示：

```toml
[grammars.gleam]
repository = "https://github.com/gleam-lang/tree-sitter-gleam"
rev = "58b7cac8fc14c92b0677c542610d8738c373fa81"
```

`repository` 字段必须指定应从中加载 Tree-sitter 语法的仓库，`rev` 字段必须包含要使用的 Git 修订版本，例如某个 Git 提交的 SHA。如果你在本地开发扩展并希望从本地文件系统加载语法，可以为 `repository` 使用 `file://` URL。一个扩展可以通过引用多个 tree-sitter 仓库来提供多个语法。

## Tree-sitter 查询

Zed 使用 [Tree-sitter](https://tree-sitter.github.io) 查询语言产生的语法树来实现
多项功能：

- 语法高亮
- 括号匹配
- 代码大纲/结构
- 自动缩进
- 代码注入
- 语法覆盖
- 文本遮蔽
- 可运行代码检测
- 选择类、函数等

下面各节以 [JSON 语法](https://www.json.org/json-en.html) 为例，详细说明
[Tree-sitter 查询](https://tree-sitter.github.io/tree-sitter/using-parsers/queries/index.html)如何在 Zed 中启用这些
功能。

### 语法高亮

在 Tree-sitter 中，`highlights.scm` 文件为特定语法定义语法高亮规则。

下面是 JSON 的 `highlights.scm` 中的一个示例：

```scheme
(string) @string

(pair
  key: (string) @property.json_key)

(number) @number
```

该查询标记字符串、对象键和数字以供高亮。以下是主题支持的全部捕获列表：

| 捕获 | 说明 |
| ------------------------ | -------------------------------------- |
| @attribute               | 捕获属性                    |
| @boolean                 | 捕获布尔值                |
| @comment                 | 捕获注释                      |
| @comment.doc             | 捕获文档注释        |
| @constant                | 捕获常量                     |
| @constant.builtin        | 捕获内置常量            |
| @constructor             | 捕获构造函数                  |
| @embedded                | 捕获嵌入内容              |
| @emphasis                | 捕获强调文本              |
| @emphasis.strong         | 捕获强调程度更强的文本      |
| @enum                    | 捕获枚举                  |
| @function                | 捕获函数                     |
| @hint                    | 捕获提示                         |
| @keyword                 | 捕获关键字                      |
| @label                   | 捕获标签                        |
| @link_text               | 捕获链接文本                     |
| @link_uri                | 捕获链接 URI                     |
| @number                  | 捕获数值                |
| @operator                | 捕获运算符                     |
| @predictive              | 捕获预测性文本               |
| @preproc                 | 捕获预处理器指令       |
| @primary                 | 捕获主要元素              |
| @property                | 捕获属性                    |
| @punctuation             | 捕获标点                   |
| @punctuation.bracket     | 捕获括号                      |
| @punctuation.delimiter   | 捕获分隔符                    |
| @punctuation.list_marker | 捕获列表标记                  |
| @punctuation.special     | 捕获特殊标点           |
| @string                  | 捕获字符串字面量               |
| @string.escape           | 捕获字符串中的转义字符 |
| @string.regex            | 捕获正则表达式           |
| @string.special          | 捕获特殊字符串               |
| @string.special.symbol   | 捕获特殊符号               |
| @tag                     | 捕获标签                          |
| @tag.doctype             | 捕获 doctype（例如 HTML 中的）      |
| @text.literal            | 捕获字面文本                  |
| @title                   | 捕获标题                        |
| @type                    | 捕获类型                         |
| @type.builtin            | 捕获内置类型                |
| @variable                | 捕获变量                     |
| @variable.special        | 捕获特殊变量             |
| @variable.parameter      | 捕获函数/方法参数    |
| @variant                 | 捕获变体                      |

#### 后备捕获

单个 Tree-sitter 模式可以在同一个节点上指定多个捕获，以定义后备高亮。
Zed 从右到左解析它们：它先尝试最右侧的捕获，如果当前主题没有为它定义样式，则回退到左边下一个捕获，依此类推。

例如：

```scheme
(type_identifier) @type @variable
```

这里 Zed 会先尝试从主题中解析 `@variable`。如果主题为 `@variable` 定义了样式，就使用该样式。否则，Zed 回退到 `@type`。

当某种语言希望提供一种并非所有主题都支持的首选高亮，同时仍回退到大多数主题都会定义的更常见捕获时，这很有用。

### 括号匹配

`brackets.scm` 文件定义匹配的括号。

下面是 JSON 的 `brackets.scm` 文件中的一个示例：

```scheme
("[" @open "]" @close)
("{" @open "}" @close)
("\"" @open "\"" @close)
```

该查询识别开括号、闭括号、花括号和引号。

| 捕获 | 说明 |
| ------- | --------------------------------------------- |
| @open   | 捕获开括号、花括号和引号 |
| @close  | 捕获闭括号、花括号和引号 |

Zed 用它们来高亮匹配的括号：为每一对括号涂上不同的颜色（"彩虹括号"），并在光标位于括号对内时高亮这些括号。

要退出彩虹括号着色，请在相应的 `brackets.scm` 条目中添加以下内容：

```scheme
(("\"" @open "\"" @close) (#set! rainbow.exclude))
```

### 代码大纲/结构

`outline.scm` 文件定义代码大纲的结构。

下面是 JSON 的 `outline.scm` 文件中的一个示例：

```scheme
(pair
  key: (string (string_content) @name)) @item
```

该查询为大纲结构捕获对象键。

| 捕获 | 说明 |
| -------------- | ------------------------------------------------------------------------------------ |
| @name          | 捕获对象键的内容                                                  |
| @item          | 捕获整个键值对                                                   |
| @context       | 捕获为大纲条目提供上下文的元素                          |
| @context.extra | 捕获大纲条目的额外上下文信息                      |
| @annotation    | 捕获为大纲条目添加注解的节点（文档注释、属性、装饰器）[^1] |

[^1]: 这些注解由 Assistant 在生成代码修改步骤时使用。

### 自动缩进

`indents.scm` 文件定义缩进规则。

#### 基于语法缩进和反缩进

| 捕获 | 说明 |
| -------- | ---------------------------------------------------------------------- |
| @indent  | 使用捕获的节点定义缩进范围                   |
| @start   | 把 `@indent` 范围的开始移到捕获节点的末尾  |
| @end     | 把 `@indent` 范围的末尾移到捕获节点的开始  |
| @outdent | 在捕获节点的开始处结束最内层的缩进范围 |

例如，要缩进 `if_statement` 节点的全部内容：

```scheme
(if_statement) @indent
```

缩进范围从节点的开始延伸到它的末尾。

一个 HTML 元素包含它的开始标签和结束标签。要只缩进
两者之间的内容：

```scheme
(element
  (start_tag) @start ; Begin indentation after the opening tag
  (end_tag)? @end) @indent ; End indentation before the closing tag
```

后续的 case 标签必须从前面的 case 主体反缩进，以便
同级标签保持对齐：

```scheme
(compound_statement
  (case_statement
    ":" @start) ; Begin indenting the case body
  "}" @end) @indent

(compound_statement
  (case_statement)
  (case_statement) @outdent) ; Align subsequent case labels
```

#### 基于行模式缩进和反缩进

对匹配行内容而非语法节点的缩进规则，使用以下 `config.toml` 选项：

| 选项 | 说明 |
| -------------------------- | ------------------------------------------------------------------------ |
| `increase_indent_pattern`  | 匹配的行会把下一行缩进一级                  |
| `decrease_indent_pattern`  | 匹配的行会反缩进一级，而不考虑语法上下文 |
| `decrease_indent_patterns` | 匹配的行会与之前允许的语法结构对齐          |

例如，要在以 `:` 结尾的行之后缩进：

```toml
increase_indent_pattern = ":\\s*$"
```

例如，要反缩进以 `end` 开头的行：

```toml
decrease_indent_pattern = "^\\s*end\\b"
```

#### 让子句与相关代码块对齐

当某一行应与相关代码块对齐，而不是总是向左移动一级时，使用 `decrease_indent_patterns`。
在 `indents.scm` 中用具名的 `@start.<name>` 捕获标记代码块的开始：

```scheme
(if_statement) @start.if
```

在 `config.toml` 中，把捕获后缀列在 `valid_after` 中：

```toml
decrease_indent_patterns = [
  { pattern = "^\\s*else\\b", valid_after = ["if"] },
]
```

以 `else` 开头的行会与同一缩进层级或更低层级中最近的 `@start.if` 对齐。如果 Zed 找不到匹配的代码块，则保持缩进不变。

诸如 `@start.if` 这样的具名捕获为这些规则标记代码块。与 `@start` 不同，它们不会改变 `@indent` 范围。

Zed 按顺序检查规则，并在第一个匹配的 `pattern` 处停止。把
更具特异性的模式放在相互重叠的通用模式之前。

### 代码注入

`injections.scm` 文件定义在一种语言中嵌入另一种语言的规则，例如 Markdown 中的代码块或 Python 字符串中的 SQL 查询。

下面是 Markdown 的 `injections.scm` 文件中的一个示例：

```scheme
(fenced_code_block
  (info_string
    (language) @injection.language)
  (code_fence_content) @injection.content)

((inline) @content
 (#set! injection.language "markdown-inline"))
```

该查询识别围栏代码块，捕获 info string 中指定的语言以及代码块内的内容。它还捕获内联内容并把其语言设为 "markdown-inline"。

| 捕获 | 说明 |
| ------------------- | ---------------------------------------------------------- |
| @injection.language | 捕获代码块的语言标识符          |
| @injection.content  | 捕获要按另一种语言处理的内容 |

请注意，我们在这里无法使用 JSON 作为示例，因为它不支持语言注入。

### 语法覆盖

`overrides.scm` 文件定义语法 _作用域_，可用于在特定语言构造内覆盖某些编辑器设置。

例如，有一个名为 `word_characters` 的语言专用设置，它控制哪些非字母字符被视为单词的一部分，例如当你双击选择变量时。在 JavaScript 中，"$" 和 "#" 被视为单词字符。

还有一个名为 `completion_query_characters` 的语言专用设置，它控制哪些字符会触发自动补全建议。在 JavaScript 中，当光标位于 _字符串_ 内时，`-` 应被视为补全查询字符。为此，JavaScript 的 `overrides.scm` 文件包含以下模式：

```scheme
[
  (string)
  (template_string)
] @string
```

而 JavaScript 的 `config.toml` 包含此设置：

```toml
word_characters = ["#", "$"]

[overrides.string]
completion_query_characters = ["-"]
```

你也可以在特定作用域中禁用某些自动闭合括号。例如，要阻止在字符串内自动闭合 `'`，你可以在 JavaScript 的 `config.toml` 中放入以下内容：

```toml
brackets = [
  { start = "'", end = "'", close = true, newline = false, not_in = ["string"] },
  # other pairs...
]
```

#### 范围包含性

默认情况下，`overrides.scm` 中定义的范围是 _排他的_。所以在上面这种情况下，如果你的光标位于分隔字符串的引号 _之外_，`string` 作用域不会生效。有时你可能希望让范围 _包含_ 边界。你可以通过在查询中为捕获名称添加 `.inclusive` 后缀来做到这一点。

例如，在 JavaScript 中，我们还禁用了注释内单引号的自动闭合。而注释作用域必须一直延伸到行注释之后的换行处。为此，JavaScript 的 `overrides.scm` 包含以下模式：

```scheme
(comment) @comment.inclusive
```

### 文本对象

`textobjects.scm` 文件定义按文本对象导航的规则。此功能在 Zed v0.165 中加入，目前仅用于 [Vim 模式](../vim.md)。

Vim 提供了两个层级的文件导航粒度。用 `[]` 等逐节导航，用 `]m` 等逐方法导航。即使是不支持函数和类的语言，也可以通过定义类似概念来良好工作。例如 CSS 把规则集定义为方法，把媒体查询定义为类。

对于有闭包的语言，这些通常不应在 Zed 中算作函数。不过这属于尽力而为，因为像 JavaScript 这样的语言在语法上并不区分闭包和顶层函数声明。

对于像 C 这样有声明语句的语言，请提供匹配 `@class.around` 或 `@function.around` 的查询。如果没有 inside 捕获，`if` 和 `ic` 文本对象会默认使用这些。

如果你不确定在 textobjects.scm 中该放什么，[nvim-treesitter-textobjects](https://github.com/nvim-treesitter/nvim-treesitter-textobjects) 和 [Helix 编辑器](https://github.com/helix-editor/helix) 都为许多语言提供了查询。你可以参考 Zed 的[内置语言](https://github.com/zed-industries/zed/tree/main/crates/grammars/src)了解如何改编这些查询。

| 捕获 | 说明 | Vim 模式 |
| ---------------- | ----------------------------------------------------------------------- | ------------------------------------------------ |
| @function.around | 整个函数定义或文件中等效的小段内容。    | `[m`、`]m`、`[M`,`]M` 移动。`af` 文本对象  |
| @function.inside | 函数体（花括号内的内容）。                        | `if` 文本对象                                 |
| @class.around    | 整个类定义或文件中等效的大段内容。       | `[[`、`]]`、`[]`、`][` 移动。`ac` 文本对象 |
| @class.inside    | 类定义的内容。                                     | `ic` 文本对象                                 |
| @comment.around  | 整个注释（例如所有相邻的行注释，或一个块注释） | `gc` 文本对象                                 |
| @comment.inside  | 注释的内容                                               | `igc` 文本对象（很少受支持）             |

例如：

```scheme
; include only the content of the method in the function
(method_definition
    body: (_
        "{"
        (_)* @function.inside
        "}")) @function.around

; match function.around for declarations with no body
(function_signature_item) @function.around

; join all adjacent comments into one
(comment)+ @comment.around
```

### 文本遮蔽

`redactions.scm` 文件定义文本遮蔽规则。在协作并共享你的屏幕时，它确保某些语法节点以遮蔽模式渲染，以避免泄漏。

下面是 JSON 的 `redactions.scm` 文件中的一个示例：

```scheme
(pair value: (number) @redact)
(pair value: (string) @redact)
(array (number) @redact)
(array (string) @redact)
```

该查询标记键值对和数组中的数字与字符串值以供遮蔽。

| 捕获 | 说明 |
| ------- | ------------------------------ |
| @redact | 捕获要遮蔽的值 |

### 可运行代码检测

`runnables.scm` 文件定义检测可运行代码的规则。

下面是 JSON 的 `runnables.scm` 文件中的一个示例：

```scheme
(
    (document
        (object
            (pair
                key: (string
                    (string_content) @_name
                    (#eq? @_name "scripts")
                )
                value: (object
                    (pair
                        key: (string (string_content) @run @script)
                    )
                )
            )
        )
    )
    (#set! tag package-script)
    (#set! tag composer-script)
)
```

该查询检测 package.json 和 composer.json 文件中的可运行脚本。

`@run` 捕获指定运行按钮应在编辑器中出现的具体位置。其他捕获（以下划线为前缀的除外）在运行代码时会以 `ZED_CUSTOM_$(capture_name)` 为前缀作为环境变量暴露。

| 捕获 | 说明 |
| ------- | ------------------------------------------------------ |
| @\_name | 捕获 "scripts" 键                             |
| @run    | 捕获脚本名称                               |
| @script | 也捕获脚本名称（用于不同目的） |

<!--
TBD: `#set! tag`
-->

## 语言服务器

Zed 使用 [Language Server Protocol](https://microsoft.github.io/language-server-protocol/) 提供高级语言支持。

一个扩展可以提供任意数量的语言服务器。要从你的扩展提供语言服务器，请在 `extension.toml` 中添加一个条目，包含语言服务器的名称及它适用的语言。`languages` 列表中的条目必须与该语言 `config.toml` 文件中的 `name` 字段匹配：

```toml
[language_servers.my-language-server]
name = "My Language LSP"
languages = ["My Language"]
```

然后，在你扩展的 Rust 代码中，为你的扩展实现 `language_server_command` 方法：

```rust
impl zed::Extension for MyExtension {
    fn language_server_command(
        &mut self,
        language_server_id: &LanguageServerId,
        worktree: &zed::Worktree,
    ) -> Result<zed::Command> {
        Ok(zed::Command {
            command: get_path_to_language_server_executable()?,
            args: get_args_for_language_server()?,
            env: get_env_for_language_server()?,
        })
    }
}
```

### 选择加入的语言服务器

如果你的扩展附带一个只有用户选择加入时才应运行的语言服务器（例如主语言服务器的替代品），请在 `opt_in_languages` 中列出默认情况下不应为哪些语言启动它。在那里列出的每种语言也必须列在 `languages` 中：

```toml
[language_servers.my-alternative-server]
name = "My Alternative LSP"
languages = ["My Language", "My Other Language"]
opt_in_languages = ["My Language"]
```

对于 `opt_in_languages` 中列出的语言，该语言服务器不受 [`language_servers`](../configuring-languages.md#choosing-language-servers) 设置中 `"..."` 通配符的覆盖。用户通过显式命名它来启用：

```json 
{
  "languages": {
    "My Language": {
      "language_servers": ["my-alternative-server", "..."]
    }
  }
}
```

> **注意：** 不支持 `opt_in_languages` 的 Zed 版本会忽略它，并为它的所有 `languages` 启动该语言服务器。

你可以使用 `Extension` trait 中的若干可选方法来自定义语言服务器的处理方式。例如，你可以用 `label_for_completion` 方法控制补全的样式。完整的方法列表见 [Zed 扩展 API 的 API 文档](https://docs.rs/zed_extension_api)。

### 使用语义标记的语法高亮

Zed 支持使用所附加语言服务器的[语义标记](../semantic-tokens.md)进行语法高亮。该功能目前默认禁用，但可以在你的设置文件中启用：

```json 
{
  // Enable semantic tokens globally, backed by tree-sitter highlights for each language:
  "semantic_tokens": "combined",
  // Or, specify per-language:
  "languages": {
    "Rust": {
      // No tree-sitter, only LSP semantic tokens:
      "semantic_tokens": "full"
    }
  }
}
```

`semantic_tokens` 设置接受以下取值：

- `"off"`（默认）：不向语言服务器请求语义标记。
- `"combined"`：把 LSP 语义标记与 tree-sitter 高亮一起使用。
- `"full"`：仅使用 LSP 语义标记，取代 tree-sitter 高亮。

#### 由扩展提供的语义标记规则

语言扩展可以为其语言服务器的自定义标记类型附带默认语义标记规则。为此，请在语言目录中与 `config.toml` 放在一起，添加一个 `semantic_token_rules.json` 文件：

```
my-extension/
  languages/
    my-language/
      config.toml
      highlights.scm
      semantic_token_rules.json
```

该文件使用与用户设置中 `semantic_token_rules` 数组相同的格式——一个由规则对象组成的 JSON 数组：

```json
[
  {
    "token_type": "lifetime",
    "style": ["lifetime"]
  },
  {
    "token_type": "builtinType",
    "style": ["type"]
  },
  {
    "token_type": "selfKeyword",
    "style": ["variable.special"]
  }
]
```

当语言服务器报告了 Zed 内置默认规则未覆盖的自定义（非标准）语义标记类型时，这很有用。扩展提供的规则充当该语言的合理默认值——用户始终可以通过设置文件中的 `semantic_token_rules` 覆盖它们，而内置默认规则只在用户规则和扩展规则都不匹配时使用。

#### 自定义语义标记样式

Zed 支持自定义用于语义标记的样式。你可以在设置文件中定义规则，自定义语义标记如何映射到主题中的样式。

```json 
{
  "global_lsp_settings": {
    "semantic_token_rules": [
      {
        // Highlight macros as keywords.
        "token_type": "macro",
        "style": ["syntax.keyword"]
      },
      {
        // Highlight unresolved references in bold red.
        "token_type": "unresolvedReference",
        "foreground_color": "#c93f3f",
        "font_weight": "bold"
      },
      {
        // Underline all mutable variables/references/etc.
        "token_modifiers": ["mutable"],
        "underline": true
      }
    ]
  }
}
```

所有匹配给定 `token_type` 和 `token_modifiers` 的规则都会被应用。较靠前的规则优先。如果没有规则匹配，该标记不会被高亮。

规则按以下优先级顺序应用（从高到低）：

1. **用户设置** —— 来自你设置文件中 `semantic_token_rules` 的规则。
2. **扩展规则** —— 来自扩展语言目录中 `semantic_token_rules.json` 的规则。
3. **默认规则** —— Zed 为标注 LSP 标记类型内置的规则。

`semantic_token_rules` 数组中的每条规则定义如下：

- `token_type`：[LSP 规范](https://microsoft.github.io/language-server-protocol/specifications/lsp/3.17/specification/#textDocument_semanticTokens)中定义的语义标记类型。如果省略，该规则匹配所有标记类型。
- `token_modifiers`：要匹配的语义标记修饰符列表。必须存在所有修饰符才算匹配。
- `style`：要使用的当前语法主题中的样式列表。使用找到的第一个样式。下面的任何设置都会覆盖该样式。
- `foreground_color`：用于该标记类型的前景色，十六进制格式（例如 `"#ff0000"`）。
- `background_color`：用于该标记类型的背景色，十六进制格式（例如 `"#ff0000"`）。
- `underline`：一个布尔值或用于下划线的颜色，十六进制格式。如果为 `true`，则用文本颜色给标记加下划线。
- `strikethrough`：一个布尔值或用于删除线的颜色，十六进制格式。如果为 `true`，则用文本颜色给标记加删除线。
- `font_weight`：`"normal"`、`"bold"` 之一。
- `font_style`：`"normal"`、`"italic"` 之一。

### 多语言支持

如果你的语言服务器支持其他语言，你可以用 `language_ids` 把 Zed 的 `languages` 映射到所需的[LSP 专用 `languageId`](https://microsoft.github.io/language-server-protocol/specifications/lsp/3.17/specification/#textDocumentItem) 标识符：

```toml

[language-servers.my-language-server]
name = "Whatever LSP"
languages = ["JavaScript", "HTML", "CSS"]

[language-servers.my-language-server.language_ids]
"JavaScript" = "javascript"
"TSX" = "typescriptreact"
"HTML" = "html"
"CSS" = "css"
```
