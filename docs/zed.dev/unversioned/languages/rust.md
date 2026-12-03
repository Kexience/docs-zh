---
source_url: https://zed.dev/docs/languages/rust
source_hash: sha256:157d484a9f34b920c91aefd4d004c226e71aff0254cabb7e106bf5906d85f12b
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# Rust

Zed 原生支持 Rust。

- Tree-sitter：[tree-sitter/tree-sitter-rust](https://github.com/tree-sitter/tree-sitter-rust)
- 语言服务器：[rust-lang/rust-analyzer](https://github.com/rust-lang/rust-analyzer)
- 调试适配器：[CodeLLDB](https://github.com/vadimcn/codelldb)（首选）、[GDB](https://sourceware.org/gdb/)（次选，Apple silicon 上不可用）

<!--
TBD: Polish Rust docs. Zed has strong Rust support, and the docs should reflect that clearly.
TBD: Users may not know what inlayHints, don't start there.
TBD: Provide explicit examples not just `....`
-->

## 内联提示

可以使用以下配置来更改 Rust 中 `rust-analyzer` 的内联提示设置：

```json 
{
  "lsp": {
    "rust-analyzer": {
      "initialization_options": {
        "inlayHints": {
          "maxLength": null,
          "lifetimeElisionHints": {
            "enable": "skip_trivial",
            "useParameterNames": true
          },
          "closureReturnTypeHints": {
            "enable": "always"
          }
        }
      }
    }
  }
}
```

更多信息见 Rust Analyzer 手册中的[内联提示](https://rust-analyzer.github.io/book/features.html#inlay-hints)。

## 目标目录

`rust-analyzer` 的目标目录可以在 `initialization_options` 中设置：

```json 
{
  "lsp": {
    "rust-analyzer": {
      "initialization_options": {
        "rust": {
          "analyzerTargetDir": true
        }
      }
    }
  }
}
```

把它设为 `true` 会把目标目录设为 `target/rust-analyzer`。你也可以用 `"target/analyzer"` 这样的字符串代替 `true` 来指定自定义目录。

## 二进制

你可以配置 Zed 应使用哪个 `rust-analyzer` 二进制。

默认情况下，Zed 会尝试在你的 `$PATH` 中查找 `rust-analyzer` 并使用它。如果该二进制能成功执行 `rust-analyzer --help`，就会使用它。否则，Zed 会回退到安装自己的稳定版 `rust-analyzer` 并使用它。

如果你想改用预发布版本的 `rust-analyzer`，可以在 `settings.json` 中把 `pre_release` 设为 `true` 来让 Zed 这样做：

```json 
{
  "lsp": {
    "rust-analyzer": {
      "fetch": {
        "pre_release": true
      }
    }
  }
}
```

如果你希望禁止 Zed 查找系统中的 `rust-analyzer` 二进制，可以在 `settings.json` 中把 `ignore_system_version` 设为 `true`：

```json 
{
  "lsp": {
    "rust-analyzer": {
      "binary": {
        "ignore_system_version": true
      }
    }
  }
}
```

如果你想使用自定义位置上的二进制，可以指定 `path` 和可选的 `arguments`：

```json 
{
  "lsp": {
    "rust-analyzer": {
      "binary": {
        "path": "/Users/example/bin/rust-analyzer",
        "arguments": []
      }
    }
  }
}
```

该 `"path"` 必须是绝对路径。

## 备用目标

如果你希望 rust-analyzer 为当前平台之外的目标提供诊断（例如在 macOS 上为 Windows 提供诊断），可以使用以下 Zed lsp 设置：

```json 
{
  "lsp": {
    "rust-analyzer": {
      "initialization_options": {
        "cargo": {
          "target": "x86_64-pc-windows-msvc"
        }
      }
    }
  }
}
```

如果你在使用 `rustup`，可以通过运行以下命令查看可用的目标三元组列表（`aarch64-apple-darwin`、`x86_64-unknown-linux-gnu` 等）：

```sh
rustup target list --installed
```

## LSP 任务

Zed 使用 tree-sitter 提供任务，但 rust-analyzer 有一个 LSP 扩展方法，可以通过 LSP 查询与文件相关的任务。
该功能默认启用，可以这样配置

```json 
"lsp": {
  "rust-analyzer": {
    "enable_lsp_tasks": true,
  }
}
```

## 手动获取 Cargo 诊断

默认情况下，rust-analyzer 启用了 `checkOnSave: true`，这会导致每次保存缓冲区都触发 `cargo check --workspace --all-targets` 命令。
如果用 `checkOnSave: false` 禁用了它（参见上文服务器配置 json 的示例），仍可以手动获取诊断：在 Rust 文件中使用 `editor: run/clear/cancel flycheck` 命令刷新 cargo 诊断；当该设置启用时，项目诊断编辑器也会通过 <code class="hljs">editor: run flycheck</code> 命令刷新 cargo 诊断。

## 更多服务器配置

<!--
TBD: Is it possible to specify RUSTFLAGS? https://github.com/zed-industries/zed/issues/14334
-->

Rust-analyzer [手册](https://rust-analyzer.github.io/book/)描述了 rust-analyzer 语言服务器的各种功能和配置选项。
Zed 中的 rust-analyzer 以默认参数运行。

### 大型项目与性能

在大型项目中可能导致大量资源占用的主要原因之一，是以下功能的组合：

```
rust-analyzer.checkOnSave (default: true)
    Run the check command for diagnostics on save.
```

```
rust-analyzer.check.workspace (default: true)
    Whether --workspace should be passed to cargo check. If false, -p <package> will be passed instead.
```

```
rust-analyzer.cargo.allTargets (default: true)
    Pass --all-targets to cargo invocation
```

这意味着每次 Zed 保存时，都会运行 `cargo check --workspace --all-targets` 命令，检查整个项目（工作区）、lib、doc、test、bin、bench 以及[其他目标](https://doc.rust-lang.org/cargo/reference/cargo-targets.html)。

这在小型项目上运行良好，但扩展性不佳。

替代做法是使用[任务](../tasks.md)，因为 Zed 已经提供了 `cargo check --workspace --all-targets` 任务，并支持在终端输出上 cmd/ctrl 点击以跳转到错误；同时还可以限制或完全关闭保存时检查功能。

保存时检查功能负责基于 cargo check 输出返回部分诊断，因此关闭它会使 rust-analyzer 只能使用自己的[诊断](https://rust-analyzer.github.io/book/diagnostics.html)。

如需更细粒度的配置，可以考虑手册中更多的 `rust-analyzer.cargo.`、`rust-analyzer.check.` 和 `rust-analyzer.diagnostics.` 设置。
下面是 Zed settings.json 的片段（`lsp.rust-analyzer` 段被编辑并保存后，语言服务器会自动重启）：

```json 
{
  "lsp": {
    "rust-analyzer": {
      "initialization_options": {
        // get more cargo-less diagnostics from rust-analyzer,
        // which might include false-positives (those can be turned off by their names)
        "diagnostics": {
          "experimental": {
            "enable": true
          }
        },
        // To disable the checking entirely
        // (ignores all cargo and check settings below)
        "checkOnSave": false,
        // To check the `lib` target only.
        "cargo": {
          "allTargets": false
        },
        // Use `-p` instead of `--workspace` for cargo check
        "check": {
          "workspace": false
        }
      }
    }
  }
}
```

### 多项目工作区

如果你希望 rust-analyzer 分析同一文件夹中未在 Cargo 工作区的 `[members]` 里列出的多个 Rust 项目，可以在本地项目设置的 `linkedProjects` 中列出它们：

```json 
{
  "lsp": {
    "rust-analyzer": {
      "initialization_options": {
        "linkedProjects": ["./path/to/a/Cargo.toml", "./path/to/b/Cargo.toml"]
      }
    }
  }
}
```

### 代码片段

有一种方式可以从 rust-analyzer 获得自定义补全项，它会根据代码片段主体转换代码：

```json 
{
  "lsp": {
    "rust-analyzer": {
      "initialization_options": {
        "completion": {
          "snippets": {
            "custom": {
              "Arc::new": {
                "postfix": "arc",
                "body": ["Arc::new(${receiver})"],
                "requires": "std::sync::Arc",
                "scope": "expr"
              },
              "Some": {
                "postfix": "some",
                "body": ["Some(${receiver})"],
                "scope": "expr"
              },
              "Ok": {
                "postfix": "ok",
                "body": ["Ok(${receiver})"],
                "scope": "expr"
              },
              "Rc::new": {
                "postfix": "rc",
                "body": ["Rc::new(${receiver})"],
                "requires": "std::rc::Rc",
                "scope": "expr"
              },
              "Box::pin": {
                "postfix": "boxpin",
                "body": ["Box::pin(${receiver})"],
                "requires": "std::boxed::Box",
                "scope": "expr"
              },
              "vec!": {
                "postfix": "vec",
                "body": ["vec![${receiver}]"],
                "description": "vec![]",
                "scope": "expr"
              }
            }
          }
        }
      }
    }
  }
}
```

## 调试

Zed 使用 `CodeLLDB` 和 `GDB` 开箱支持调试 Rust 二进制和测试。运行 <code class="hljs">debugger: start</code>（<kbd class="keybinding">f4&#124;f4</kbd>）可启动其中一个预配置的调试任务。

如需更多控制，你可以把调试配置加到 `.zed/debug.json`。见下面的示例。

- [CodeLLDB 配置文档](https://github.com/vadimcn/codelldb/blob/master/MANUAL.md#starting-a-new-debug-session)
- [GDB 配置文档](https://sourceware.org/gdb/current/onlinedocs/gdb.html/Debugger-Adapter-Protocol.html)

### 先构建二进制再调试

```json 
[
  {
    "label": "Build & Debug native binary",
    "build": {
      "command": "cargo",
      "args": ["build"]
    },
    "program": "$ZED_WORKTREE_ROOT/target/debug/binary",
    // sourceLanguages is required for CodeLLDB (not GDB) when using Rust
    "sourceLanguages": ["rust"],
    "request": "launch",
    "adapter": "CodeLLDB"
  }
]
```

### 根据构建命令自动定位调试目标

当你使用 `cargo build` 或 `cargo test` 作为构建命令时，Zed 可以推断输出二进制的路径。

```json 
[
  {
    "label": "Build & Debug native binary",
    "adapter": "CodeLLDB",
    "build": {
      "command": "cargo",
      "args": ["build"]
    },
    // sourceLanguages is required for CodeLLDB (not GDB) when using Rust
    "sourceLanguages": ["rust"]
  }
]
```
