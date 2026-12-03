---
source_url: https://zed.dev/docs/development/debuggers
source_hash: sha256:19efa72696a5ec0129818f03bbf251aab074c5a6d8e36cee2ad0aa854a69b07c
translated_at: 2026-12-03T16:14:15+08:00
translation_version: 1
---

# 使用调试器

> 本页讲的不是[配置 Zed 的调试器](../debugger.md)。
> 而是介绍在开发 Zed 本身时如何使用调试器。

## 使用 Zed 内置的调试器

在 Zed 项目打开的状态下，你可以打开 `New Process Modal` 并选择 `Debug` 选项卡。在那里你能看到两个用于调试 Zed 的调试配置，一个针对 GDB，一个针对 LLDB。选择你想要的配置，Zed 就会构建并启动二进制。

GDB 在 Apple Silicon Mac 上不受支持。

## Release 构建配置档的考量

默认情况下，使用 release 配置档（nightly、preview 和 stable 使用的配置档）的构建只包含有限的调试信息。

这是通过把根 `Cargo.toml` 中的 `profile.(release).debug` 字段设为 `"limited"` 实现的。

`debug` 字段的官方文档在[这里](https://doc.rust-lang.org/cargo/reference/profiles.html#debug)。
简而言之，`"limited"` 会剥离类型级和变量级的调试信息。

在 release 构建中，这会减小二进制体积。有用的调用栈并不需要类型级和变量级的调试信息。

然而，当你正在积极调试时，这些数据很重要。没有它们，调试器无法解析局部变量、查看值，或用 pretty-printer 格式化输出。

要在 release 构建上获得完整的调试体验，请编译带完整调试信息的 Zed 二进制。

最简单的方法是在运行 `cargo run` 或 `cargo build` 时用 `--config` 覆盖根 `Cargo.toml` 中的 `debug` 字段：

```sh
cargo run --config 'profile.release.debug="full"'
cargo build --config 'profile.release.debug="full"'
```

> 如果你不想在每条 `cargo` 命令上都传 `--config`，也可以把[根 `Cargo.toml`](https://github.com/zed-industries/zed/blob/main/Cargo.toml) 中的这一节
>
> 从
>
> ```toml
> [profile.release]
> debug = "limited"
> ```
>
> 改为
>
> ```toml
> [profile.release]
> debug = "full"
> ```
>
> 这样所有 `cargo run --release` 或 `cargo build --release` 调用都会带完整调试信息编译。
>
> **警告：** 不要提交这些改动。

## 用 shell 调试器 GDB/LLDB 运行 Zed

### 背景

当你通过 rustup 安装 Rust 时（Zed 开发推荐的安装方式；平台指南见[这里](../development.md)），rustup 还会安装用于调试 Rust 二进制的辅助脚本。

这些脚本是 `rust-gdb` 和 `rust-lldb`。

你可以在[这里](https://michaelwoerister.github.io/2015/03/27/rust-xxdb.html)阅读更多关于这些脚本的内容。

它们是 `gdb` 和 `lldb` 的包装脚本，会为 pretty-printer 和类型信息等 Rust 专用功能注入命令和标志。

要使用 `rust-gdb` 或 `rust-lldb`，请在你的系统上安装 `gdb` 或 `lldb`。

[链接的文章](https://michaelwoerister.github.io/2015/03/27/rust-xxdb.html)指出，支持的最低版本是 GDB 7.7 和 LLDB 310。实践中，更新的版本通常更好。

> **注意**：Windows 上默认不安装 `rust-gdb`，因为那里的 `gdb` 支持不稳定。请改用 `rust-lldb`。

如果你对这些工具不熟悉，请参见 `gdb` 文档（[这里](https://www.gnu.org/software/gdb/)）和 `lldb` 文档（[这里](https://lldb.llvm.org/)）。

### 与 Zed 一起使用

在启用完整调试信息并用 `cargo build` 构建之后，针对编译出的 Zed 二进制运行 `rust-gdb` 或 `rust-lldb`：

```
rust-gdb target/debug/zed
rust-lldb target/debug/zed
```

你也可以附加到一个正在运行的 Zed 进程（例如用 `cargo run` 启动的进程）：

```
rust-gdb -p <pid>
rust-lldb -p <pid>
```

`<pid>` 是你要附加的 Zed 实例的进程 ID。

要找到 PID，请使用你系统的进程工具，例如 Windows 上的任务管理器或 macOS 上的活动监视器。

你也可以在 macOS 和 Linux 上运行 `ps aux | grep zed`，或在 Windows 的 PowerShell 中运行 `Get-Process | Select-Object Id, ProcessName`。

#### 调试 panic 与崩溃

调试器对找出 panic 和崩溃的原因很有用，包括在 Zed 中。

默认情况下，当附加到 `gdb` 或 `lldb` 的进程遇到 panic 之类的异常时，调试器会停在那一刻，以便你检查程序状态。

最初的停点通常在 Rust 标准库的 panic 或异常处理代码中，因此你一般需要沿栈向上走才能找到根因。

在 `lldb` 中，使用 `backtrace` 配合 `frame select`。`gdb` 提供等价命令。

当程序因异常停下后，你通常无法继续正常执行。你仍然可以在栈帧之间移动并查看变量和表达式，这往往足以确定崩溃原因。

关于调试 Zed 崩溃的更多信息见[这里](./debugging-crashes.md)。
