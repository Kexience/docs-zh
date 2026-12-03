---
source_url: https://zed.dev/docs/languages/go
source_hash: sha256:49d9dbada0c59ae805a81b1a361faa2b107e4347f69520df65d293165ee408b4
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Go

Zed 原生支持 Go。

- Tree-sitter：[tree-sitter/tree-sitter-go](https://github.com/tree-sitter/tree-sitter-go)
- 语言服务器：[golang/tools/tree/master/gopls](https://github.com/golang/tools/tree/master/gopls)
- 调试适配器：[delve](https://github.com/go-delve/delve)

## 设置

我们建议通过 Go 的包管理器安装 gopls，而不要通过 Homebrew 或你的 Linux 发行版的包管理器安装。

1. 确保你已经卸载了通过包管理器安装的任何 gopls 版本：

```sh
# MacOS homebrew
brew remove gopls
# Ubuntu
sudo apt-get remove gopls
sudo snap remove gopls
# Arch
sudo pacman -R gopls
```

2. 使用 Go 模块工具安装/更新 `gopls` 到最新版本：

```sh
go install golang.org/x/tools/gopls@latest
```

3. 确保 `gopls` 在你的 path 中：

```sh
which gopls
gopls version
```

如果找不到 `gopls`，你很可能需要把 `export PATH="$PATH:$HOME/go/bin"` 加到你的 `.zshrc` / `.bash_profile` 中

## 内联提示

Zed 为内联提示设置了以下初始化选项：

```json
"hints": {
    "assignVariableTypes": true,
    "compositeLiteralFields": true,
    "compositeLiteralTypes": true,
    "constantValues": true,
    "functionTypeParameters": true,
    "parameterNames": true,
    "rangeVariableTypes": true
}
```

这样当 Zed 的设置中启用了内联提示时，语言服务器就会返回这些提示。

使用

```json
"lsp": {
    "gopls": {
        "initialization_options": {
            "hints": {
                // ....
            }
        }
    }
}
```

来覆盖这些设置。

更多信息请参见 [gopls inlayHints 文档](https://github.com/golang/tools/blob/master/gopls/doc/inlayHints.md)。

## Code Lens

Zed 默认会为 `gopls` 启用 `test` code lens。这会在 `*_test.go` 文件中的 `Test` 和 `Benchmark` 函数上方显示 "run test" 和 "run benchmark" 链接。要使用它们，请启用 `code_lens` 设置：

```json 
{
  "code_lens": "on"
}
```

你可以在 `settings.json` 中覆盖默认的 code lens 设置：

```json 
{
  "lsp": {
    "gopls": {
      "initialization_options": {
        "codelenses": {
          "test": true,
          "generate": true,
          "regenerate_cgo": true,
          "tidy": true,
          "upgrade_dependency": true,
          "vendor": true
        }
      }
    }
  }
}
```

更多信息请参见 [gopls code lenses 文档](https://go.dev/gopls/codelenses)。

## 调试

Zed 使用 Delve 支持对 Go 测试和入口点（`func main`）进行零配置调试。运行 <code class="hljs">debugger: start</code>（<kbd class="keybinding">f4&#124;f4</kbd>）即可看到这些预配置调试任务的上下文列表。

如需更多控制，你可以把调试配置添加到 `.zed/debug.json`。示例见下文。

- [Delve 配置文档](https://github.com/go-delve/delve/blob/master/Documentation/api/dap/README.md#launch-and-attach-configurations)

### 调试 Go 包

要调试特定的包，你可以把 Delve 的 mode 设为 "debug"。此时 "program" 应设为包名。

```json 
[
  {
    "label": "Go (Delve)",
    "adapter": "Delve",
    "program": "$ZED_FILE",
    "request": "launch",
    "mode": "debug"
  },
  {
    "label": "Run server",
    "adapter": "Delve",
    "request": "launch",
    "mode": "debug",
    // For Delve, the program can be a package name
    "program": "./cmd/server"
    // "args": [],
    // "buildFlags": [],
  }
]
```

### 调试 Go 测试

要调试某个包的测试，请把 Delve 的 mode 设为 "test"。
"program" 仍然是包名，你可以用 "buildFlags" 来做设置标签之类的事情，用 "args" 为测试二进制设置参数。（相关内容请参见 `go help testflags`）。

```json 
[
  {
    "label": "Run integration tests",
    "adapter": "Delve",
    "request": "launch",
    "mode": "test",
    "program": ".",
    "buildFlags": ["-tags", "integration"]
    // To filter down to just the test your cursor is in:
    // "args": ["-test.run", "$ZED_SYMBOL"]
  }
]
```

### 分别构建与调试

如果你需要用特定命令构建应用程序，可以使用 Delve 的 "exec" 模式。此时 "program" 应指向一个可执行文件，
而 "build" 命令应负责构建它。

```json 
[
  {
    "label": "Debug Prebuilt Unit Tests",
    "adapter": "Delve",
    "request": "launch",
    "mode": "exec",
    "program": "${ZED_WORKTREE_ROOT}/__debug_unit",
    "args": ["-test.v", "-test.run=${ZED_SYMBOL}"],
    "build": {
      "command": "go",
      "args": [
        "test",
        "-c",
        "-tags",
        "unit",
        "-gcflags\"all=-N -l\"",
        "-o",
        "__debug_unit",
        "./pkg/..."
      ]
    }
  }
]
```

### 附加到已有的 Delve 实例

你可能会需要连接到已有的 Delve 实例，而它不一定运行在你的机器上；这种情况下，你可以用 `tcp_arguments` 来配置 Zed 到 Delve 的连接。

```json 
[
  {
    "adapter": "Delve",
    "label": "Connect to a running Delve instance",
    "program": "/Users/zed/Projects/language_repositories/golang/hello/hello",
    "cwd": "/Users/zed/Projects/language_repositories/golang/hello",
    "args": [],
    "env": {},
    "request": "launch",
    "mode": "exec",
    "stopOnEntry": false,
    "tcp_connection": { "host": "127.0.0.1", "port": 53412 }
  }
]
```

这种情况下 Zed 不会启动新的 Delve 实例，而是选择使用已有的实例。带来的结果是 Zed 中_不会有终端_；你必须直接与该 Delve 实例交互，因为它负责被调试程序的 stdin/stdout。

## Go Mod

- Tree-sitter：[camdencheek/tree-sitter-go-mod](https://github.com/camdencheek/tree-sitter-go-mod)
- 语言服务器：不适用

## Go Sum

- Tree-sitter：[amaanq/tree-sitter-go-sum](https://github.com/amaanq/tree-sitter-go-sum)
- 语言服务器：不适用

## Go Work

- Tree-sitter：
  [tree-sitter-go-work](https://github.com/d1y/tree-sitter-go-work)
- 语言服务器：不适用

## 在 Templ 中使用 Tailwind CSS 语言服务器

要在 [Templ](https://github.com/a-h/templ) 文件中获得 [Tailwind CSS 语言服务器](https://github.com/tailwindlabs/tailwindcss-intellisense/tree/HEAD/packages/tailwindcss-language-server#readme)的全部功能（自动补全、lint 等），你需要为 Templ 启用该语言服务器，并通过把以下内容添加到 `settings.json` 来配置它去哪里查找 CSS 类：

```json 
{
  "languages": {
    "Templ": {
      "language_servers": ["tailwindcss-language-server", "..."]
    }
  },
  "lsp": {
    "tailwindcss-language-server": {
      "settings": {
        "includeLanguages": {
          "templ": "html"
        },
        "experimental": {
          "classRegex": ["class=\"([^\"]*)\""]
        }
      }
    }
  }
}
```

> 注意：与其他语言不同，你需要显式告诉 Tailwind 把 `.templ` 文件当作 HTML 处理。

这样你就能在 `.templ` 文件的 `class="..."` 属性中获得 Tailwind CSS 补全。
