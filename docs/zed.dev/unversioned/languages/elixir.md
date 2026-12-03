---
source_url: https://zed.dev/docs/languages/elixir
source_hash: sha256:cb6dee412973bff1ff3d3bd69dbd1d1ee39d2cfe1bced913819151644d82b294
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Elixir

Elixir 支持通过 [Elixir 扩展](https://github.com/zed-extensions/elixir)提供。

- Tree-sitter 语法：
  - [elixir-lang/tree-sitter-elixir](https://github.com/elixir-lang/tree-sitter-elixir)
  - [phoenixframework/tree-sitter-heex](https://github.com/phoenixframework/tree-sitter-heex)
- 语言服务器：
  - [expert-lsp/expert](https://github.com/expert-lsp/expert)
  - [elixir-lsp/elixir-ls](https://github.com/elixir-lsp/elixir-ls)
  - [elixir-tools/next-ls](https://github.com/elixir-tools/next-ls)
  - [lexical-lsp/lexical](https://github.com/lexical-lsp/lexical)
  - [remoteoss/dexter](https://github.com/remoteoss/dexter)
- 调试适配器：[ElixirLS](https://github.com/elixir-lsp/elixir-ls)

此外，该扩展还支持 [EEx](https://hexdocs.pm/eex/EEx.html)（Embedded Elixir）模板和 [HEEx](https://hexdocs.pm/phoenix/components.html#heex) 模板，后者是 Phoenix LiveView 应用所使用的 HTML 与 EEx 的混合形式。

## 语言服务器

Elixir 扩展为 ElixirLS、Expert、Dexter、Next LS 和 Lexical 提供语言服务器支持。默认情况下只启用 ElixirLS。你可以在 **Settings**（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）的 Languages > Elixir/EEx/HEEx 下更改或禁用已启用的语言服务器，也可以直接在设置文件中修改。

该扩展会尝试在 `$PATH` 中查找并使用本地二进制文件作为已启用的语言服务器。如果在那里找不到，它会回退到为你安装它们。

或者，你可以在设置文件中分别通过 `lsp.{language-server-id}.binary.path` 和 `lsp.{language-server-id}.binary.arguments` 传入路径和参数，提供自己的自定义二进制文件；注意有少数语言服务器需要特定参数才能工作。更多信息请阅读下文与你希望使用自定义二进制文件的语言服务器对应的章节。

有些语言服务器还可以接受初始化选项或工作区配置选项。各个服务器支持的内容概览见下文各节。配置可以分别通过 `lsp.{language-server-id}.initialization_options` 和 `lsp.{language-server-id}.settings` 在设置文件中传入。

关于如何编辑设置文件的更多信息，请访问[配置 Zed](https://zed.dev/docs/configuring-zed#settings-files)指南。

### 使用 ElixirLS

ElixirLS 可以接受工作区配置选项。

以下示例禁用 [Dialyzer](https://github.com/elixir-lsp/elixir-ls#dialyzer-integration)：

```json 
  "lsp": {
    "elixir-ls": {
      "settings": {
        "dialyzerEnabled": false
      }
    }
  }
```

全部可用选项见 [ElixirLS 配置设置](https://github.com/elixir-lsp/elixir-ls#elixirls-configuration-settings)的官方列表。

### 使用 Expert

[Expert](https://expert-lsp.org) 是 Elixir 的官方语言服务器。它融合了 ElixirLS、Next LS 和 Lexical。它支持的功能包括：跳转到定义、跳转到引用、悬停文档、自动补全、代码操作、编译器诊断和保存时格式化。

通过把以下内容添加到设置文件来启用 Expert：

```json 
  "languages": {
    "Elixir": {
      "language_servers": ["expert", "!elixir-ls", "!dexter", "!next-ls", "!lexical", "..."]
    },
    "EEx": {
      "language_servers": ["expert", "!elixir-ls", "!dexter", "!next-ls", "!lexical", "..."]
    },
    "HEEx": {
      "language_servers": ["expert", "!elixir-ls", "!dexter", "!next-ls", "!lexical", "..."]
    }
  }
```

Expert 可以接受工作区配置选项。

以下示例设置项目符号搜索返回结果所需的最小字符数：

```json 
  "lsp": {
    "expert": {
      "settings": {
        "workspaceSymbols": {
          "minQueryLength": 0
        }
      }
    }
  }
```

全部可用选项见 [Expert 配置](https://expert-lsp.org/docs/configuration/)页面。

要使用自定义的 Expert 二进制文件，请把以下内容添加到设置文件：

```json 
  "lsp": {
    "expert": {
      "binary": {
        "path": "/path/to/expert",
        "arguments": ["--stdio"]
      }
    }
  }
```

### 使用 Dexter

[Dexter](https://github.com/remoteoss/dexter) 是一个为大型代码库优化的快速、功能完备的 Elixir 语言服务器。它直接解析源文件，无需编译。它支持的功能包括：跳转到定义、跳转到引用、悬停文档、自动补全、重命名和保存时格式化。

通过把以下内容添加到设置文件来启用 Dexter：

```json 
  "languages": {
    "Elixir": {
      "language_servers": ["dexter", "!expert", "!elixir-ls", "!next-ls", "!lexical", "..."]
    },
    "EEx": {
      "language_servers": ["dexter", "!expert", "!elixir-ls", "!next-ls", "!lexical", "..."]
    },
    "HEEx": {
      "language_servers": ["dexter", "!expert", "!elixir-ls", "!next-ls", "!lexical", "..."]
    }
  }
```

Dexter 可以接受初始化选项。

以下示例禁止跟随 `defdelegate` 到目标函数：

```json 
  "lsp": {
    "dexter": {
      "initialization_options": {
        "followDelegates": false
      }
    }
  }
```

全部可用选项见 [Dexter 初始化设置](https://github.com/remoteoss/dexter#lsp-options)的官方列表。

要使用自定义的 Dexter 二进制文件，请把以下内容添加到设置文件：

```json 
  "lsp": {
    "dexter": {
      "binary": {
        "path": "/path/to/dexter",
        "arguments": ["lsp"]
      }
    }
  }
```

### 使用 Next LS

通过把以下内容添加到设置文件来启用 Next LS：

```json 
  "languages": {
    "Elixir": {
      "language_servers": ["next-ls", "!expert", "!elixir-ls", "!dexter", "!lexical", "..."]
    },
    "EEx": {
      "language_servers": ["next-ls", "!expert", "!elixir-ls", "!dexter", "!lexical", "..."]
    },
    "HEEx": {
      "language_servers": ["next-ls", "!expert", "!elixir-ls", "!dexter", "!lexical", "..."]
    }
  }
```

Next LS 可以接受初始化选项。

补全是 Next LS 中的实验性功能，在 Zed 中默认启用。通过把以下内容添加到设置文件来禁用它们：

```json 
  "lsp": {
    "next-ls": {
      "initialization_options": {
        "experimental": {
          "completions": {
            "enable": false
          }
        }
      }
    }
  }
```

Next LS 还有一个用于集成 [Credo](https://hexdocs.pm/credo/overview.html) 的扩展，默认启用。你可以通过把以下段落添加到设置文件来禁用它：

```json 
  "lsp": {
    "next-ls": {
      "initialization_options": {
        "extensions": {
          "credo": {
            "enable": false
          }
        }
      }
    }
  }
```

Next LS 还可以把 CLI 选项直接传给 Credo。以下示例向它传递 `--min-priority high`：

```json 
  "lsp": {
    "next-ls": {
      "initialization_options": {
        "extensions": {
          "credo": {
            "cli_options": ["--min-priority high"]
          }
        }
      }
    }
  }
```

更多 CLI 选项见 [Credo 命令行开关](https://hexdocs.pm/credo/suggest_command.html#command-line-switches)页面。

要使用自定义的 Next LS 二进制文件，请把以下内容添加到设置文件：

```json 
  "lsp": {
    "next-ls": {
      "binary": {
        "path": "/path/to/next-ls",
        "arguments": ["--stdio"]
      }
    }
  }
```

### 使用 Lexical

通过把以下内容添加到设置文件来启用 Lexical：

```json 
  "languages": {
    "Elixir": {
      "language_servers": ["lexical", "!expert", "!elixir-ls", "!dexter", "!next-ls", "..."]
    },
    "EEx": {
      "language_servers": ["lexical", "!expert", "!elixir-ls", "!dexter", "!next-ls", "..."]
    },
    "HEEx": {
      "language_servers": ["lexical", "!expert", "!elixir-ls", "!dexter", "!next-ls", "..."]
    }
  }
```

## 不使用语言服务器进行格式化

如果你更喜欢不使用语言服务器工作，但仍希望由 [Mix](https://hexdocs.pm/mix/Mix.html) 提供代码格式化，可以把以下内容添加到设置文件，将其配置为外部格式化器：

```json 
  "languages": {
    "Elixir": {
      "enable_language_server": false,
      "format_on_save": "on",
      "formatter": {
        "external": {
          "command": "mix",
          "arguments": ["format", "--stdin-filename", "{buffer_path}", "-"]
        }
      }
    },
    "EEx": {
      "enable_language_server": false,
      "format_on_save": "on",
      "formatter": {
        "external": {
          "command": "mix",
          "arguments": ["format", "--stdin-filename", "{buffer_path}", "-"]
        }
      }
    },
    "HEEx": {
      "enable_language_server": false,
      "format_on_save": "on",
      "formatter": {
        "external": {
          "command": "mix",
          "arguments": ["format", "--stdin-filename", "{buffer_path}", "-"]
        }
      }
    }
  }
```

## 调试

Elixir 扩展还通过 ElixirLS 提供调试适配器。与语言服务器一样，该扩展会尝试在 `$PATH` 中查找并使用本地二进制文件。如果找不到，它会回退到安装它。

或者，你可以在设置文件中分别通过 `dap.ElixirLS.binary` 和 `dap.ElixirLS.args` 传入路径和参数，提供自己的自定义二进制文件。

关于 Zed 中调试如何工作的更多信息，请参阅[调试器](../debugger.md#getting-started)文档。

### 使用 ElixirLS

以下示例让你可以调试项目的测试文件：

```json 
[
  {
    "label": "Debug tests",
    "adapter": "ElixirLS",
    "request": "launch",
    "projectDir": "$ZED_WORKTREE_ROOT",
    "task": "test",
    "taskArgs": ["--trace"],
    "requireFiles": ["test/**/test_helper.exs", "test/**/*_test.exs"]
  }
]
```

以下示例让你可以调试 Phoenix 服务器：

```json 
[
  {
    "label": "Debug Phoenix server",
    "adapter": "ElixirLS",
    "request": "launch",
    "projectDir": "$ZED_WORKTREE_ROOT",
    "task": "phx.server",
    "debugAutoInterpretAllModules": false,
    "debugInterpretModulesPatterns": ["MyApp*", "MyAppWeb*"],
    "exitAfterTaskReturns": false
  }
]
```

更多信息见官方的 [ElixirLS 文档](https://github.com/elixir-lsp/elixir-ls#debugger-support)。

## 在 HEEx 模板中使用 Tailwind CSS 语言服务器

要在 HEEx 模板中获得 [Tailwind CSS 语言服务器](https://github.com/tailwindlabs/tailwindcss-intellisense/tree/HEAD/packages/tailwindcss-language-server#readme)的全部功能（自动补全、lint 和悬停文档），请把以下内容添加到设置文件：

```json 
  "lsp": {
    "tailwindcss-language-server": {
      "settings": {
        "includeLanguages": {
          "elixir": "html",
          "heex": "html"
        },
        "experimental": {
          "classRegex": ["class=\"([^\"]*)\"", "class='([^']*)'"]
        }
      }
    }
  }
```

有了这些设置，你就能在 HEEx 模板中获得 Tailwind CSS 类的补全。示例：

```heex
<%!-- Standard class attribute --%>
<div class="flex items-center <completion here>">
  <p class="text-lg font-bold <completion here>">Hello World</p>
</div>

<%!-- With Elixir expression --%>
<div class={"flex #{@custom_class} <completion here>"}>
  Content
</div>

<%!-- With Phoenix function --%>
<div class={class_list(["flex", "items-center", "<completion here>"])}>
  Content
</div>
```

## 另见

- [Erlang](./erlang.md)
- [Gleam](./gleam.md)
