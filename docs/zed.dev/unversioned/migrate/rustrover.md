---
source_url: https://zed.dev/docs/migrate/rustrover
source_hash: sha256:34b13d8b0427c6006ca1dd68127ba8033e915dea2e764218331384e4c7e4c0ff
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 如何从 RustRover 迁移到 Zed

本指南介绍作为一名从 RustRover 转过来的 Rust 开发者，你会遇到的快捷键、设置以及差异。

## 安装 Zed

Zed 提供 macOS、Windows 和 Linux 版本。

在 macOS 上，你可以从 zed.dev/download 下载，或通过 Homebrew 安装：

```sh
brew install --cask zed
```

在 Windows 上，从 zed.dev/download 下载安装程序，或通过 winget 安装：

```sh
winget install Zed.Zed
```

对大多数 Linux 用户来说，安装 Zed 最简单的方式是使用我们的安装脚本：

```sh
curl -f https://zed.dev/install.sh | sh
```

安装后，你可以从 Applications 文件夹（macOS）、开始菜单（Windows）启动 Zed，或直接在终端使用：
`zed .`
这会在 Zed 中打开当前目录。

## 设置 JetBrains 键位映射

如果你来自 RustRover，最快找到熟悉感的方式是使用 JetBrains 键位映射。在引导流程中，你可以把它选为基础键位映射。如果你错过了那一步，随时可以更改：

1. 用 `Cmd+,`（macOS）或 `Ctrl+,`（Linux/Windows）打开设置
2. 搜索 `Base Keymap`
3. 选择 `JetBrains`

这会把熟悉的快捷键映射过来，例如 `Shift Shift` 用于 Search Everywhere、`Cmd+O` 用于 Go to Class、`Cmd+Shift+A` 用于 Find Action。

在编辑器中，JetBrains 键位映射还会让 `Alt+Left` / `Alt+Right` 和 `Shift+Alt+Left` / `Shift+Alt+Right` 按子词移动和选择，因此像 `camelCase` 和 `snake_case` 这样的标识符会像 RustRover 的 CamelHumps 导航那样运作。

## 设置编辑器偏好

你可以在设置编辑器（<kbd class="keybinding">cmd-,&#124;ctrl-,</kbd>）中配置大多数设置。对于高级设置，请从命令面板运行 <code class="hljs">zed: open settings file</code> 直接编辑设置文件。

RustRover 用户通常会先配置这些设置：

| Zed 设置                | 作用                                                                            |
| ----------------------- | ------------------------------------------------------------------------------- |
| `format_on_save`        | 保存时自动格式化。设为 `"on"` 启用（默认使用 rustfmt）。                         |
| `soft_wrap`             | 长行换行。选项：`"none"`、`"editor_width"`、`"preferred_line_length"`           |
| `preferred_line_length` | 换行和标尺的列宽。Rust 的惯例是 100。                                           |
| `inlay_hints`           | 内联显示类型提示、参数名和链式提示。                                            |
| `relative_line_numbers` | 如果你来自 IdeaVim，这会很有用。                                                |

Zed 也支持按项目设置。在项目根目录创建一个 `.zed/settings.json` 文件即可覆盖该项目的全局设置。

> **提示：** 如果你加入的是一个已有项目，请在第一次提交前检查 `format_on_save`。否则你可能在本只想改一行时意外格式化了整个文件。

## 打开或创建项目

设置完成后，按 `Cmd+Shift+O`（使用 JetBrains 键位映射）打开文件夹。它就成为你在 Zed 中的工作区。

要开始新项目，请从终端使用 Cargo：

```sh
cargo new my_project
cd my_project
zed .
```

或者创建库：

```sh
cargo new --lib my_library
```

你也可以在任意已有的 Cargo 项目内的终端中这样启动 Zed：
`zed .`

进入项目后：

- 使用 `Cmd+Shift+O` 或 `Cmd+E` 在文件之间快速跳转（类似 RustRover 的“Recent Files”）
- 使用 `Cmd+Shift+A` 或 `Shift Shift` 打开命令面板（类似 RustRover 的“Search Everywhere”）
- 使用 `Cmd+O` 搜索符号（类似 RustRover 的“Go to Symbol”）

打开的缓冲区会以标签页形式出现在顶部。项目面板显示你的文件树和 Git 状态。用 `Cmd+1` 切换它（就像 RustRover 的 Project 工具窗口）。

## 快捷键的差异

如果你在引导流程中选择了 JetBrains 键位映射，大多数快捷键应该已经让你感到熟悉。以下是 Zed 与 RustRover 的快速对照参考。

### 常见共用快捷键

| 操作                          | 快捷键                     |
| ----------------------------- | -------------------------- |
| Search Everywhere             | `Shift Shift`              |
| Find Action / 命令面板        | `Cmd + Shift + A`          |
| Go to File                    | `Cmd + Shift + O`          |
| Go to Symbol                  | `Cmd + O`                  |
| Recent Files                  | `Cmd + E`                  |
| Go to Definition              | `Cmd + B`                  |
| Find Usages                   | `Alt + F7`                 |
| Rename Symbol                 | `Shift + F6`               |
| Reformat Code                 | `Cmd + Alt + L`            |
| 切换项目面板                  | `Cmd + 1`                  |
| 切换终端                      | `Alt + F12`                |
| 复制行                        | `Cmd + D`                  |
| 删除行                        | `Cmd + Backspace`          |
| 上移/下移行                   | `Shift + Alt + Up/Down`    |
| 扩展/收缩选区                 | `Alt + Up/Down`            |
| 按子词移动                    | `Alt + Left/Right`         |
| 按子词选择                    | `Shift + Alt + Left/Right` |
| 注释行                        | `Cmd + /`                  |
| 后退 / 前进                   | `Cmd + [` / `Cmd + ]`      |
| 切换断点                      | `Ctrl + F8`                |

### 不同的快捷键（RustRover → Zed）

| 操作                   | RustRover   | Zed（JetBrains 键位映射）   |
| ---------------------- | ----------- | ------------------------ |
| 文件结构               | `Cmd + F12` | `Cmd + F12`（大纲）      |
| 导航到下一个错误       | `F2`        | `F2`                     |
| 运行                   | `Ctrl + R`  | `Ctrl + Alt + R`（任务） |
| 调试                   | `Ctrl + D`  | `Alt + Shift + F9`       |
| 停止                   | `Cmd + F2`  | `Ctrl + F2`              |
| 展开宏                 | `Alt+Enter` | `Cmd + Shift + M`        |

### Zed 独有

| 操作               | 快捷键                     | 说明                           |
| ------------------ | -------------------------- | ------------------------------ |
| 切换右侧停靠区     | `Cmd + R`                  | 智能体面板、通知               |
| 拆分窗格           | `Cmd + K`，然后按方向键    | 向任意方向创建拆分             |

### 如何自定义快捷键

- 打开命令面板（`Cmd+Shift+A` 或 `Shift Shift`）
- 运行 <code class="hljs">zed: open keymap</code>

这会打开所有可用绑定的列表。你可以覆盖单个快捷键或消除冲突。

Zed 也支持按键序列（多键快捷键）。

## 用户界面的差异

### 不同的分析引擎

RustRover 使用其专有的代码分析引擎来提供 Rust 智能。Zed 通过语言服务器协议（LSP）使用 rust-analyzer。

这对你意味着：

- **补全、跳转到定义、查找用法、类型推断** — 在 Zed 中通过 rust-analyzer 全部可用
- **宏展开** — 两者都可用（在 Zed 中使用 `Cmd+Shift+M`）
- **内联提示** — 两者都支持类型提示、参数提示和链式提示

你可能会注意到差异的地方：

- RustRover 中的某些重构可能没有对应的 rust-analyzer 实现
- RustRover 专属的检查（Clippy 之外的）在 Zed 中不存在
- 在 Zed 中 rust-analyzer 通过 JSON 配置，而不是通过 GUI

**如何适应：**

- 使用 `Alt+Enter` 查看可用的代码操作——rust-analyzer 提供了很多
- 在 `.zed/settings.json` 中为项目专属需求配置 rust-analyzer 设置
- 运行 `cargo clippy` 进行 lint（它会与 rust-analyzer 诊断集成）

### 项目配置

两个编辑器都把按项目的配置存放在隐藏文件夹中。RustRover 使用 `.idea`（含 XML 文件），Zed 使用 `.zed`（含 JSON 文件）。

**运行配置不会迁移。** RustRover 把运行/调试配置存储在 `.idea` 中。这些没有自动迁移路径。你需要在 `.zed/tasks.json` 中把它们重建为 Zed [任务](../tasks.md)，并在 `.zed/debug.json` 中重建调试配置。

**没有 Cargo 工具窗口。** RustRover 提供工作区成员、目标、特性和依赖的可视化树。Zed 没有这个。你直接使用 `Cargo.toml` 和 Cargo CLI。

**工具链管理是外部的。** RustRover 让你在其设置 UI 中选择和切换工具链。在 Zed 中，你通过 `rustup` 管理工具链。

**配置是可选的。** RustRover 在你打开项目时会自动生成 `.idea`。Zed 不生成任何东西。你按需创建 `.zed/settings.json`、`tasks.json` 和 `debug.json`。

**如何适应：**

- 在项目根目录创建 `.zed/settings.json` 以存放项目专属设置
- 在 `tasks.json` 中定义常用命令（通过命令面板打开：<code class="hljs">zed: open tasks</code>）：

```json
[
  {
    "label": "cargo run",
    "command": "cargo run"
  },
  {
    "label": "cargo build",
    "command": "cargo build"
  },
  {
    "label": "cargo test",
    "command": "cargo test"
  },
  {
    "label": "cargo clippy",
    "command": "cargo clippy"
  },
  {
    "label": "cargo run --release",
    "command": "cargo run --release"
  }
]
```

- 用 `Ctrl+Alt+R` 快速运行任务
- 任务覆盖不到的事情依靠终端（`Alt+F12`）

### 没有 Cargo 集成 UI

RustRover 的 Cargo 工具窗口提供对项目目标、依赖和常用 Cargo 命令的可视化访问。你可以一键运行构建、测试和基准测试。

Zed 没有 Cargo GUI。你通过以下方式使用 Cargo：

- **终端** — 直接运行任意 Cargo 命令
- **任务** — 为常用命令定义快捷键
- **装订线图标** — 使用可点击的图标运行测试和二进制文件

**如何适应：**

- 熟悉 Cargo CLI 命令：`cargo build`、`cargo run`、`cargo test`、`cargo clippy`、`cargo doc`
- 为你经常运行的命令使用任务
- 依赖管理请直接编辑 `Cargo.toml`（rust-analyzer 会为 crate 名称和版本提供补全）

### 工具窗口与停靠区

RustRover 把辅助视图组织成带编号的工具窗口（Project = 1，Cargo = Alt+1，Terminal = Alt+F12 等）。Zed 使用类似的概念，称为“停靠区（dock）”：

| RustRover 工具窗口    | Zed 对应物     | 快捷键（JetBrains 键位映射） |
| --------------------- | -------------- | --------------------------- |
| Project (1)           | 项目面板       | `Cmd + 1`                   |
| Git (9 或 Cmd+0)      | Git 面板       | `Cmd + 0`                   |
| Terminal (Alt+F12)    | 终端面板       | `Alt + F12`                 |
| Structure (7)         | 大纲面板       | `Cmd + 7`                   |
| Problems (6)          | 诊断           | `Cmd + 6`                   |
| Debug (5)             | 调试面板       | `Cmd + 5`                   |

Zed 有三个停靠位置：左侧、底部和右侧。面板可以通过拖动或通过设置在各停靠区之间移动。

注意 Zed 中没有专属的 Cargo 工具窗口。请使用终端，或为常用的 Cargo 命令定义任务。

### 调试

RustRover 和 Zed 都为 Rust 提供集成调试，但使用不同的后端：

- RustRover 使用自己的调试器集成
- Zed 使用 **CodeLLDB**（VS Code 中流行的同一个调试适配器）

要在 Zed 中调试 Rust 代码：

- 用 `Ctrl+F8` 设置断点
- 用 `Alt+Shift+F9` 开始调试，或按 `F4` 并选择一个调试目标
- 用 `F7`（步入）、`F8`（步过）、`Shift+F8`（步出）单步执行代码
- 用 `F9` 继续执行

Zed 可以自动检测你的 Cargo 项目中可调试的目标。按 `F4` 查看可用选项。

如需更多控制，请创建 `.zed/debug.json` 文件：

```json
[
  {
    "label": "Debug Binary",
    "adapter": "CodeLLDB",
    "request": "launch",
    "program": "${workspaceFolder}/target/debug/my_project"
  },
  {
    "label": "Debug Tests",
    "adapter": "CodeLLDB",
    "request": "launch",
    "cargo": {
      "args": ["test", "--no-run"],
      "filter": {
        "kind": "test"
      }
    }
  },
  {
    "label": "Debug with Arguments",
    "adapter": "CodeLLDB",
    "request": "launch",
    "program": "${workspaceFolder}/target/debug/my_project",
    "args": ["--config", "dev.toml"]
  }
]
```

### 运行测试

RustRover 有专用的测试运行器，提供可视化界面显示每个测试的通过/失败状态。Zed 通过以下方式提供测试运行：

- **装订线图标** — 点击 `#[test]` 函数或测试模块旁边的播放按钮
- **任务** — 在 `tasks.json` 中定义 `cargo test` 命令
- **终端** — 直接运行 `cargo test`

测试输出出现在终端面板中。如需更详细的输出，请使用：

- `cargo test -- --nocapture` 查看 println! 输出
- `cargo test -- --test-threads=1` 顺序执行测试
- `cargo test specific_test_name` 运行单个测试

### 扩展与插件

RustRover 拥有完整的 JetBrains 插件目录。

Zed 的扩展目录更小、更聚焦：

- 语言支持与语法高亮
- 主题
- 上下文服务器

在其他编辑器中可能需要插件的若干功能在 Zed 中是内置的：

- 带语音聊天的实时协作
- AI 编码辅助
- 内置终端
- 任务运行器
- rust-analyzer 集成
- rustfmt 格式化

### Zed 中没有什么

以下是 RustRover 提供而 Zed 没有的东西：

- **性能剖析器集成** — 使用 `cargo flamegraph`、`perf` 或外部性能剖析工具
- **数据库工具** — 使用 DataGrip、DBeaver 或 TablePlus
- **HTTP 客户端** — 使用 `curl`、`httpie` 或 Postman 之类的工具
- **覆盖率可视化** — 在外部使用 `cargo tarpaulin` 或 `cargo llvm-cov`

## 关于许可证与遥测的说明

关于许可证与遥测：

- **Zed 是开源的**（主要以 GPL 授权，并包含 Apache 授权的组件）
- **遥测是可选的**，可以在引导流程或设置中禁用

## Zed 与 RustRover 中的协作

RustRover 以单独的 Code With Me 功能提供协作。Zed 把协作内建在核心体验中。

- 在左侧停靠区打开 Collab 面板
- 创建一个频道并[邀请你的协作者](https://zed.dev/docs/collaboration#inviting-a-collaborator)加入
- 直接[共享你的屏幕或代码库](https://zed.dev/docs/collaboration#share-a-project)

连接后，你会实时看到彼此的光标、选区和编辑。语音聊天已包含在内。无需单独的工具或第三方登录。

## 在 Zed 中使用 AI

Zed 内置 AI 功能。如果你用过 JetBrains AI Assistant，以下是设置方法。

### 配置 GitHub Copilot

1. 用 `Cmd+,`（macOS）或 `Ctrl+,`（Linux/Windows）打开设置
2. 导航到 **AI → Edit Predictions**
3. 点击“Configure Providers”旁的 **Configure**
4. 在 **GitHub Copilot** 下点击 **Sign in to GitHub**

登录后，直接开始输入即可。Zed 会内联提供建议供你接受。

### 其他 AI 选项

要在 Zed 中使用其他 AI 模型，你有几种选择：

- 使用 Zed 托管的模型，速率限制更高。需要通过 [Zed Pro](https://zed.dev/docs/account/zed-hosted-models.html)完成[认证](../authentication.md)并获取访问权限。
- 自带 [API 密钥](https://zed.dev/docs/ai/use-api-access.html)，无需认证
- 使用[外部智能体，例如 Claude Agent](https://zed.dev/docs/ai/external-agents.html)

## 高级配置与生产力调整

Zed 为想要精细调整环境的高级用户暴露了高级设置。

以下是面向 Rust 开发者的一些有用调整：

**保存时格式化（默认使用 rustfmt）：**

```json
"format_on_save": "on"
```

**为 Rust 配置内联提示：**

```json
{
  "inlay_hints": {
    "enabled": true,
    "show_type_hints": true,
    "show_parameter_hints": true,
    "show_other_hints": true
  }
}
```

**配置 rust-analyzer 设置**（需要手动编辑 JSON）：

```json
{
  "lsp": {
    "rust-analyzer": {
      "initialization_options": {
        "checkOnSave": {
          "command": "clippy"
        },
        "cargo": {
          "allFeatures": true
        },
        "procMacro": {
          "enable": true
        }
      }
    }
  }
}
```

**为 rust-analyzer 使用独立的 target 目录（更快的构建）：**

```json
{
  "lsp": {
    "rust-analyzer": {
      "initialization_options": {
        "rust-analyzer.cargo.targetDir": true
      }
    }
  }
}
```

这会告诉 rust-analyzer 使用 `target/rust-analyzer` 而不是 `target`，这样 IDE 分析就不会与你手动执行的 `cargo build` 命令冲突。

**启用 direnv 支持（对使用 direnv 的 Rust 项目很有用）：**

```json
"load_direnv": "shell_hook"
```

**为工作区配置关联项目：**

如果你处理多个不在同一工作区中的 Cargo 项目，可以告诉 rust-analyzer 它们的位置：

```json
{
  "lsp": {
    "rust-analyzer": {
      "initialization_options": {
        "linkedProjects": ["./project-a/Cargo.toml", "./project-b/Cargo.toml"]
      }
    }
  }
}
```

## 下一步

现在你已经设置完成，以下资源可以帮助你充分利用 Zed：

- [所有设置](../reference/all-settings.md) — 自定义设置、主题和编辑器行为
- [快捷键](../key-bindings.md) — 学习如何自定义和扩展你的键位映射
- [任务](../tasks.md) — 为你的项目设置构建和运行命令
- [AI 功能](../ai/overview.md) — 探索 Zed 在代码补全之外的 AI 能力
- [协作](../collaboration/overview.md) — 实时共享你的项目和代码
- [Zed 中的 Rust](../languages/rust.md) — Rust 专属的设置与配置
