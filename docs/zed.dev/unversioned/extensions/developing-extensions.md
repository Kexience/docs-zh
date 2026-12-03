---
source_url: https://zed.dev/docs/extensions/developing-extensions
source_hash: sha256:b73ea3ccd7a4fdc3fa2f728f287afba35cd6394c29e3c303441a722cb228b620
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 开发扩展 {#developing-extensions}

Zed 扩展是包含 `extension.toml` 清单的 Git 仓库。它们可以提供语言、主题、调试器、代码片段和 MCP 服务器。

## 扩展功能 {#extension-features}

扩展可以提供：

- [语言](./languages.md)
- [调试器](./debugger-extensions.md)
- [主题](./themes.md)
- [图标主题](./icon-themes.md)
- [代码片段](./snippets.md)
- [MCP 服务器](./mcp-extensions.md)

Zed 会依据扩展提供的功能，自动在扩展页把它归入相应分类。提供多种功能的扩展可能出现在多个分类中。

注意，已发布的扩展必须满足我们的[扩展发布前置条件](publishing/prerequisites.md)，其中包含对扩展所提供功能的要求。

## 在本地开发扩展

在开始为 Zed 开发扩展之前，请务必[通过 rustup 安装 Rust](https://www.rust-lang.org/tools/install)。

> Zed 使用 `wasm32-wasip2` Rust 目标编译扩展。如果 Rust 是通过 rustup 安装的，Zed 会自动安装该目标。如果用其他方式安装 Rust（例如通过 Homebrew 或 Nix），你必须自己让 `wasm32-wasip2` 目标可用——例如把它加到 Nix rust-overlay 或 fenix 工具链的 `targets` 中。

提供语法的扩展还需要 [wasi-sdk](https://github.com/WebAssembly/wasi-sdk) 来编译 Tree-sitter 解析器。Zed 会自动下载它，但你也可以通过把 `WASI_SDK_PATH` 环境变量设为已有安装的根目录（包含 `bin/clang` 的那个目录）来让 Zed 使用它。

开发扩展时，你可以把它作为*开发扩展*（dev extension）安装，从而无需发布即可在 Zed 中使用。

在扩展页面，点击 `Install Dev Extension` 按钮（或执行 <code class="hljs">zed: install dev extension</code> 操作），然后选择包含你扩展的目录。

如果需要排查问题，请查看 Zed.log（<code class="hljs">zed: open log</code>）中的额外输出。要获得调试输出，请关闭 Zed 并在命令行用 `zed --foreground` 重新启动，它会显示更详细的 INFO 级日志。

如果你已经安装了该扩展的发布版本，那么在安装开发扩展之前会先卸载发布版本。安装成功后，`Extensions` 页面会显示上游扩展"被开发扩展覆盖"（Overridden by dev extension）。

## Zed 扩展的目录结构

Zed 扩展是一个包含 `extension.toml` 的 Git 仓库。该文件必须包含关于扩展的一些基本信息：

```toml
id = "my-extension"
name = "My extension"
version = "0.0.1"
schema_version = 1
authors = ["Your Name <you@example.com>"]
description = "Example extension"
repository = "https://github.com/your-name/my-zed-extension"
```

除此之外，还有一些可选的文件和目录可用于为 Zed 扩展添加功能。下面是一个提供全部能力的扩展的示例目录结构：

```
my-extension/
  extension.toml
  Cargo.toml
  src/
    lib.rs
  languages/
    my-language/
      config.toml
      highlights.scm
  themes/
    my-theme.json
  snippets/
    snippets.json
    rust.json
```

## Rust 与 WebAssembly

> 请注意，大多数扩展在没有任何 Rust 代码的情况下也能正常工作。特别是，只有语言服务器、上下文服务器和调试器扩展需要自定义 Rust 代码才能正常工作。

扩展中涉及程序逻辑的部分用 Rust 编写并编译为 WebAssembly。要开发包含自定义代码的扩展，请包含如下的 `Cargo.toml`：

```toml
[package]
name = "my-extension"
version = "0.0.1"
edition = "2021"

[lib]
crate-type = ["cdylib"]

[dependencies]
zed_extension_api = "0.1.0"
```

使用 crates.io 上可用的最新版本 [`zed_extension_api`](https://crates.io/crates/zed_extension_api)。确保它仍然[与你想要支持的 Zed 版本兼容](https://github.com/zed-industries/zed/blob/main/crates/extension_api#compatible-zed-versions)。

在你的 Rust crate 的 `src/lib.rs` 文件中，你需要为扩展定义一个结构体并实现 `Extension` trait，同时使用 `register_extension!` 宏注册你的扩展：

```rs
use zed_extension_api as zed;

struct MyExtension {
    // ... state
}

impl zed::Extension for MyExtension {
    // ...
}

zed::register_extension!(MyExtension);
```

> 由于你的扩展会被编译为 WebAssembly，某些 Rust 特性可能无法按你预期的方式工作。例如 `cfg` 指令不会生效，`std::env::var` 也不会得到预期结果。请改用 [`zed_extension_api::current_platform`](https://docs.rs/zed_extension_api/latest/zed_extension_api/fn.current_platform.html) 方法获取当前环境信息，并了解 [`Worktree` 结构体及其方法](https://docs.rs/zed_extension_api/latest/zed_extension_api/struct.Worktree.html)，以读取环境变量和在用户的 `PATH` 中查找二进制。

### 调试你的 Rust 扩展

`stdout`/`stderr` 会直接转发到 Zed 进程。要看到扩展中的 `println!`/`dbg!` 输出，你可以在终端用 `--foreground` 标志启动 Zed。
