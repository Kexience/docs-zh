---
source_url: https://zed.dev/docs/configuring-languages
source_hash: sha256:d04af8198fa8cdf00824448a7b3682bea1617e9773d5f36ebb2cf9a7f829b569
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 配置支持的语言

Zed 的语言支持构建在两项技术之上：

1. **Tree-sitter** 负责语法高亮以及大纲面板等基于结构的功能。
2. **语言服务器协议（LSP）** 提供语义功能：代码补全、诊断、跳转到定义和重构。

本页涵盖语言专属设置、文件关联、语言服务器配置、格式化、lint 和语法高亮。

受支持语言的列表见[支持的语言](./languages.md)。要添加对新语言的支持，见[语言扩展](extensions/languages.md)。

## 语言专属设置

Zed 允许你为单个语言覆盖全局设置。这些自定义配置在你的 `settings.json` 文件中 `languages` 键下定义。

以下是语言专属设置的示例：

```json 
"languages": {
  "Python": {
    "tab_size": 4,
    "formatter": "language_server",
    "format_on_save": "on"
  },
  "JavaScript": {
    "tab_size": 2,
    "formatter": {
      "external": {
        "command": "prettier",
        "arguments": ["--stdin-filepath", "{buffer_path}"]
      }
    }
  }
}
```

你可以为每个语言自定义范围广泛的设置，包括：

- [`tab_size`](reference/all-settings.md#tab-size)：每个缩进层级使用的空格数
- [`formatter`](reference/all-settings.md#formatter)：用于代码格式化的工具
- [`format_on_save`](reference/all-settings.md#format-on-save)：保存时是否自动格式化代码
- [`enable_language_server`](reference/all-settings.md#enable-language-server)：切换语言服务器支持
- [`hard_tabs`](reference/all-settings.md#hard-tabs)：缩进使用制表符而非空格
- [`preferred_line_length`](reference/all-settings.md#preferred-line-length)：推荐的最大行长度
- [`soft_wrap`](reference/all-settings.md#soft-wrap)：长代码行如何换行
- [`show_completions_on_input`](reference/all-settings.md#show-completions-on-input)：输入时是否显示补全
- [`show_completion_documentation`](reference/all-settings.md#show-completion-documentation)：是否在补全菜单中为条目内联显示并并列显示文档
- [`colorize_brackets`](reference/all-settings.md#colorize-brackets)：是否使用 tree-sitter 括号查询来检测并着色编辑器中的括号（也称作“彩虹括号”）

这些设置让你可以在不同语言和项目中保持特定的编码风格。

## 文件关联

Zed 会根据扩展名自动检测文件类型，但你可以自定义这些关联以贴合你的工作流。

要设置自定义文件关联，请在你的 `settings.json` 中使用 [`file_types`](reference/all-settings.md#file-types) 设置：

```json 
"file_types": {
  "C++": ["c"],
  "TOML": ["MyLockFile"],
  "Dockerfile": ["Dockerfile*"]
}
```

该配置告诉 Zed：

- 把 `.c` 文件当作 C++ 而不是 C
- 把名为 "MyLockFile" 的文件识别为 TOML
- 对任何以 "Dockerfile" 开头的文件应用 Dockerfile 语法

你可以使用 glob 模式进行更灵活的匹配，从而处理项目中复杂的命名约定。

## 使用语言服务器

语言服务器是 Zed 智能编码功能的关键部分，提供自动补全、跳转到定义和实时错误检查等能力。

### 什么是语言服务器？

语言服务器实现语言服务器协议（LSP），该协议标准化了编辑器与语言专属工具之间的通信。这让 Zed 无需为每项功能单独实现，就能为多种编程语言提供高级功能。

语言服务器提供的一些关键功能包括：

- 代码补全
- 错误检查与诊断
- 代码导航（跳转到定义、查找引用）
- 代码操作（重命名、提取方法）
- 悬停信息
- 工作区符号搜索

### 管理语言服务器

Zed 为用户简化了语言服务器管理：

1. 自动下载：当你打开一个匹配的文件类型时，Zed 会自动下载合适的语言服务器。对于已知的文件类型，Zed 可能会提示你安装扩展。

2. 存储位置：

   - macOS：`~/Library/Application Support/Zed/languages`
   - Linux：`$XDG_DATA_HOME/zed/languages`、`$FLATPAK_XDG_DATA_HOME/zed/languages` 或 `$HOME/.local/share/zed/languages`

3. 自动更新：Zed 会让你的语言服务器保持最新，确保你始终拥有最新的功能和改进。

### 选择语言服务器

Zed 中的有些语言提供多个语言服务器选项。你可能安装了多个扩展，它们捆绑了针对同一语言的语言服务器，可能导致能力重叠。为确保你获得想要的功能，Zed 允许你指定使用哪些语言服务器及其顺序。

你可以用 `language_servers` 设置来指定偏好：

```json 
  "languages": {
    "PHP": {
      "language_servers": ["intelephense", "!phpactor", "!phptools", "!phpantom", "..."]
    }
  }
```

在这个示例中：

- `intelephense` 被设为首选语言服务器。
- `phpactor`、`phptools` 和 `phpantom` 被禁用（注意 `!` 前缀）。
- `"..."` 展开为为 PHP 注册的、尚未列出的其余语言服务器。

`"..."` 条目相当于一个通配符，包含所有你未明确提及的已注册语言服务器。你按名称列出的服务器保留其位置，而 `"..."` 会在列表中的该位置填入其余服务器。带 `!` 前缀的服务器被完全排除。这意味着如果安装了新的语言服务器扩展，或为某语言注册了新的服务器，`"..."` 会自动包含它。如果你想完全控制启用哪些服务器，请省略 `"..."`——只有你按名称列出的服务器会被使用。

有些语言服务器在某些语言中是默认禁用的，例如 TypeScript 的 `typescript-language-server`，或 Python 的 `ty`。扩展也可以把它们的语言服务器标记为[默认禁用](extensions/languages.md#opt-in-language-servers)。这类服务器无论你如何配置都不会被 `"..."` 包含，只有按名称列出它们时才会启动，例如 `["my-alternative-server", "..."]`。

#### 示例

假设你在处理 Ruby。默认配置是：

```json 
{
  "languages": {
    "Ruby": {
      "language_servers": [
        "solargraph",
        "!ruby-lsp",
        "!rubocop",
        "!sorbet",
        "!steep",
        "!kanayago",
        "!fuzzy-ruby-server",
        "..."
      ]
    }
  }
}
```

当你在设置中覆盖 `language_servers` 时，你的列表会**完全替换**默认列表。这意味着像 `kanayago` 这样默认禁用的服务器会被 `"..."` 重新启用，除非你再次明确禁用它。

| 配置                                              | 结果                                                                                    |
| ------------------------------------------------- | --------------------------------------------------------------------------------------- |
| `["..."]`                                         | `solargraph`、`ruby-lsp`、`rubocop`、`sorbet`、`steep`、`kanayago`、`fuzzy-ruby-server` |
| `["ruby-lsp", "..."]`                             | `ruby-lsp`、`solargraph`、`rubocop`、`sorbet`、`steep`、`kanayago`、`fuzzy-ruby-server` |
| `["ruby-lsp", "!solargraph", "!kanayago", "..."]` | `ruby-lsp`、`rubocop`、`sorbet`、`steep`、`fuzzy-ruby-server`                           |
| `["ruby-lsp", "solargraph"]`                      | `ruby-lsp`、`solargraph`                                                                |

> 注意：在第一个示例中，`"..."` 包含了 `kanayago`，即使它默认是禁用的。覆盖替换了默认列表，因此 `"!kanayago"` 条目已不存在。要让它保持禁用，你必须在配置中包含 `"!kanayago"`。

#### 顶层语言设置

每个语言设置也可以在 `settings.json` 的顶层设置，即在 `languages` 映射之外。
顶层条目是所有语言的默认值：语言专属的值总是**完全替换**顶层的值，两者从不合并。

### 工具链

有些语言服务器需要用当前的“工具链”来配置，工具链是某门编程语言编译器或/和解释器的特定版本的安装，它可能包含项目的整套依赖。
Zed 认为的工具链的一个例子是 Python 中的虚拟环境。
并非 Zed 中的所有语言都支持工具链发现与选择，但对于支持的语言，你可以在工具链选择器中指定工具链（通过 <code class="hljs">toolchain: select</code>）。要更多了解 Zed 中的工具链，见 [`toolchains`](./toolchains.md)。

### 配置语言服务器

在你的 `settings.json` 中配置语言服务器时，自动补全建议会包含 Zed 识别到的所有可用 LSP 适配器，而不仅是当前已加载语言所激活的那些。这有助于你在打开使用它们的文件之前就发现并配置语言服务器。

许多语言服务器接受自定义配置选项。你可以在 `settings.json` 的 `lsp` 段中设置它们：

```json 
  "lsp": {
    "rust-analyzer": {
      "initialization_options": {
        "check": {
          "command": "clippy"
        }
      }
    }
  }
```

这个示例把 Rust Analyzer 配置为在保存文件时使用 Clippy 进行额外 lint。

#### 嵌套对象

在 Zed 中配置语言服务器选项时，重要的是使用嵌套对象而不是点分隔的字符串。在处理更复杂的配置时这一点尤为重要。让我们看一个使用 TypeScript 语言服务器的真实示例：

假设你想为 TypeScript 配置以下设置：

- 启用严格的 null 检查
- 把目标 ECMAScript 版本设为 ES2020

以下是你应该在 Zed 的 `settings.json` 中如何组织这些设置：

```json 
"lsp": {
  "typescript-language-server": {
    "initialization_options": {
      // These are not supported (VSCode dotted style):
      // "preferences.strictNullChecks": true,
      // "preferences.target": "ES2020"
      //
      // These is correct (nested notation):
      "preferences": {
        "strictNullChecks": true,
        "target": "ES2020"
      },
    }
  }
}
```

#### 可能的配置选项

语言服务器可能根据实现使用不同的配置选项。

- [initializationOptions](https://microsoft.github.io/language-server-protocol/specifications/lsp/3.17/specification/#version_3_17_0)

在语言服务器启动时发送一次，需要重启服务器才能重新应用更改。

例如，rust-analyzer 和 clangd 只依赖这种配置方式。

```json 
  "lsp": {
    "rust-analyzer": {
      "initialization_options": {
        "checkOnSave": false
      }
    }
  }
```

- [配置请求](https://microsoft.github.io/language-server-protocol/specifications/lsp/3.17/specification/#workspace_configuration)

服务器可能多次查询它。
大多数服务器只依赖这种配置方式。

```json 
"lsp": {
  "tailwindcss-language-server": {
    "settings": {
      "tailwindCSS": {
        "emmetCompletions": true,
      },
    }
  }
}
```

除了与 LSP 相关的服务器配置选项外，Zed 中的某些服务器允许配置 Zed 启动二进制文件的方式。

如果在你的 path 中找到语言服务器，它们会被自动下载或启动；如果你想指定一个明确的替代二进制文件，可以在设置中指定：

```json 
  "lsp": {
    "rust-analyzer": {
      "binary": {
        // Whether to fetch the binary from the internet, or attempt to find locally.
        "ignore_system_version": false,
        "path": "/path/to/langserver/bin",
        "arguments": ["--option", "value"],
        "env": {
          "FOO": "BAR"
        }
      }
    }
  }
```

### 启用或禁用语言服务器

你可以全局或按语言切换语言服务器支持：

```json 
  "languages": {
    "Markdown": {
      "enable_language_server": false
    }
  }
```

这会为 Markdown 文件禁用语言服务器，在大型文档项目中对于性能很有用。你可以在 `~/.config/zed/settings.json` 中全局配置，或在项目目录中的 `.zed/settings.json` 中配置。

## 格式化与 Lint

Zed 提供代码格式化和 lint 支持，以保持一致代码风格并尽早发现潜在问题。

### 配置格式化器

Zed 同时支持内置和外部格式化器。更多内容见 [`formatter`](reference/all-settings.md#formatter) 文档。你可以在 `settings.json` 中全局或按语言配置格式化器：

```json 
"languages": {
  "JavaScript": {
    "formatter": {
      "external": {
        "command": "prettier",
        "arguments": ["--stdin-filepath", "{buffer_path}"]
      }
    },
    "format_on_save": "on"
  },
  "Rust": {
    "formatter": "language_server",
    "format_on_save": "on"
  }
}
```

这个示例为 JavaScript 使用 Prettier，为 [Rust](languages/rust.md) 使用语言服务器的格式化器，两者都设为保存时格式化。

要为某个语言禁用格式化：

```json 
"languages": {
  "Markdown": {
    "format_on_save": "off"
  }
}
```

### 设置 Linter

Zed 中的 lint 通常由语言服务器处理。许多语言服务器允许你配置 lint 规则：

```json 
"lsp": {
  "eslint": {
    "settings": {
      "codeActionOnSave": {
        "rules": ["import/order"]
      }
    }
  }
}
```

该配置把 ESLint 设置为在保存时整理 [JavaScript](languages/javascript.md) 文件的导入。

要在保存时自动运行 linter 修复：

```json 
"languages": {
  "JavaScript": {
    "formatter": {
      "code_action": "source.fixAll.eslint"
    }
  }
}
```

### 格式化选区

Zed 支持只格式化选中的文本，通过 <code class="hljs">editor: format selections</code>（<div>No default binding</div>）。其
工作方式取决于所配置的格式化器：

- 只有当活动格式化器确实能为至少一个选中缓冲区格式化范围时，才会显示该操作。
- **语言服务器**：为每个选区发送 LSP 范围格式化请求。这提供最精确的仅选区格式化，且只在所配置的语言服务器声明支持范围格式化时可用。
- **Prettier**：使用 Prettier 内置的范围格式化来格式化覆盖所有选区的范围。任何落在所选范围之外的结果编辑都会被丢弃，因此只有选中的代码被修改。
- **外部命令**：外部命令格式化器不支持范围格式化，在格式化选区时会被跳过。
- **代码操作格式化器**：代码操作作用于整个缓冲区，因此它们本身不会启用 `format selections`。

### 整合格式化与 Lint

Zed 允许你在保存时同时运行格式化和 lint。以下示例对 JavaScript 文件使用 Prettier 格式化并用 ESLint 进行 lint：

```json 
"languages": {
  "JavaScript": {
    "formatter": [
      {
        "code_action": "source.fixAll.eslint"
      },
      {
        "external": {
          "command": "prettier",
          "arguments": ["--stdin-filepath", "{buffer_path}"]
        }
      }
    ],
    "format_on_save": "on"
  }
}
```

### 故障排查

如果你在格式化或 lint 中遇到问题：

1. 检查 Zed 的日志文件中的错误信息（使用命令面板：<code class="hljs">zed: open log</code>）
2. 确保外部工具（格式化器、linter）已正确安装并在你的 PATH 中
3. 核对 Zed 设置和语言专属配置文件（例如 `.eslintrc`、`.prettierrc`）中的配置

## 语法高亮与主题

Zed 提供语法高亮和主题的自定义选项，让你可以调整代码的视觉外观。

### 自定义语法高亮

Zed 使用 Tree-sitter 语法进行语法高亮。使用 `theme_overrides` 设置覆盖默认高亮。

这个示例让注释变为斜体并改变字符串的颜色：

```json 
"theme_overrides": {
  "One Dark": {
    "syntax": {
      "comment": {
        "font_style": "italic"
      },
      "string": {
        "color": "#00AA00"
      }
    }
  }
}
```

### 选择并自定义主题

更改你的主题：

1. 使用主题选择器（<kbd class="keybinding">cmd-k cmd-t&#124;ctrl-k ctrl-t</kbd>）
2. 或在你的 `settings.json` 中设置：

```json 
"theme": {
  "mode": "dark",
  "dark": "One Dark",
  "light": "GitHub Light"
}
```

通过在 `~/.config/zed/themes/` 中创建 JSON 文件来创建自定义主题。Zed 会自动检测并让该目录中的所有主题可用。

### 使用主题扩展

Zed 支持主题扩展。从扩展面板（<kbd class="keybinding">cmd-shift-x&#124;ctrl-shift-x</kbd>）浏览并安装主题扩展。

要创建你自己的主题扩展，请参考[开发主题扩展](extensions/themes.md)指南。

## 使用语言服务器功能

### 语义标记

语义标记通过使用语言服务器提供的类型与作用域信息提供更丰富的语法高亮。用 `semantic_tokens` 设置启用它们：

```json 
"semantic_tokens": "combined"
```

- `"off"` — 仅使用 Tree-sitter 高亮（默认）
- `"combined"` — LSP 语义标记叠加在 tree-sitter 之上
- `"full"` — LSP 语义标记完全取代 tree-sitter

你可以在设置中通过 `global_lsp_settings.semantic_token_rules` 自定义标记的颜色和样式。

→ [语义标记文档](./semantic-tokens.md)

### 内联提示

内联提示在代码中内联提供额外信息，例如参数名或推断出的类型。在 `settings.json` 中配置内联提示：

```json 
"inlay_hints": {
  "enabled": true,
  "show_type_hints": true,
  "show_parameter_hints": true,
  "show_other_hints": true
}
```

将鼠标悬停在提示上可查看其工具提示，双击可把它插入代码（前提是语言服务器为此提供了编辑，例如 rust-analyzer 的类型提示）。
如果提示有关联命令，点击它会改为运行该命令。

<code class="hljs">editor: accept inlay hint</code> 会插入选区内的第一个可编辑提示，每次调用插入一个。

语言专属的内联提示设置，请参阅各语言的文档。

### 代码操作

代码操作提供快速修复和重构选项。使用 <code class="hljs">editor: toggle code actions</code> 命令访问代码操作，或点击当有可用操作时出现在光标旁的灯泡图标。

### 跳转到定义与引用

使用这些命令在你的代码库中导航：

- <code class="hljs">editor: go to definition</code>（<kbd>f12|f12</kbd>）
- <code class="hljs">editor: go to type definition</code>（<kbd>cmd-f12|ctrl-f12</kbd>）
- <code class="hljs">editor: find all references</code>（<kbd>shift-f12|shift-f12</kbd>）

### 重命名符号

要在项目中重命名一个符号：

1. 把光标放在该符号上
2. 使用 <code class="hljs">editor: rename</code> 命令（<kbd>f2|f2</kbd>）
3. 输入新名称并按 Enter

这些功能取决于各语言语言服务器的能力。

当重命名一个跨多个文件的符号时，Zed 会在多重缓冲区中打开预览。这让你可以在应用之前审阅项目中所有更改。要确认重命名，只需保存该多重缓冲区。如果你决定不继续重命名，可以撤销更改，或关闭多重缓冲区而不保存。

### 悬停信息

使用 <code class="hljs">editor: hover</code> 命令显示光标下符号的信息。这通常包括类型信息、文档以及相关资源的链接。

### 工作区符号搜索

<code class="hljs">project symbols: toggle</code> 命令让你可以在整个项目中搜索符号（函数、类、变量）。这对于在大型代码库中快速导航很有用。

### 代码补全

Zed 在你输入时提供智能代码补全建议。你可以用 <code class="hljs">editor: show completions</code> 命令手动触发补全。使用 <kbd>tab|tab</kbd> 或 <kbd>enter|enter</kbd> 接受建议。

### 诊断

语言服务器会在你编码时提供实时诊断（错误、警告、提示）。使用 <code class="hljs">diagnostics: deploy</code> 命令查看项目的所有诊断。
