---
source_url: https://zed.dev/docs/running-testing
source_hash: sha256:2774e4fb820935d305c5dd775dc656afe3b84e65b9a7fbcf7e02f373b3bdc192
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 运行与测试

使用本节在 Zed 中运行和测试代码，然后无需离开编辑器即可调试问题。

## 本节内容

- **[终端](./terminal.md)**：Zed 内置的终端模拟器。打开多个终端、自定义你的 shell，并与编辑器集成。任务与命令都在这里运行。

- **[任务](./tasks.md)**：定义并运行 shell 命令，可访问当前文件、选区或符号等编辑器上下文。使用任务来构建、lint、运行脚本，或执行任何可重复的工作流。

- **[调试器](./debugger.md)**：使用 Zed 内置的调试器设置断点、单步执行代码并检查变量。通过调试适配器协议支持 C、C++、Go、JavaScript、Python、Rust、TypeScript 等。

- **[REPL](./repl.md)**：使用 Jupyter 内核以交互方式运行代码。执行选区或单元并就地查看结果——适用于 Python、TypeScript（Deno）、R、Julia 及其他受支持的语言。

## 快速开始

**打开终端**：按 `` Ctrl+` `` 切换终端面板，或按 `Ctrl+~` 打开新终端。

**运行命令**：按 `Cmd+Shift+R`（macOS）或 `Ctrl+Shift+R`（Linux/Windows）打开任务选择器，然后输入任意 shell 命令。

**开始调试**：按 `Cmd+Shift+D`（macOS）或 `Ctrl+Shift+D`（Linux/Windows）打开调试面板并选择一个配置。

**交互式运行代码**：在 Python 或 TypeScript 文件中选中一些代码，按 `Ctrl+Shift+Enter` 在 REPL 会话中执行它。
