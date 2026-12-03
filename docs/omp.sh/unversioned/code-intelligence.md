---
source_url: https://omp.sh/docs/code-intelligence
source_hash: sha256:ddf8f511dfddb024425cf3cd48cb54fb0de9960a5e8a6d41716af109492a8183
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# 代码智能与调试

> 把项目里已经在用的语言服务器和调试器交给 omp，让它安全重命名、发现类型错误，并检查正在运行的程序。

omp 可以和两类开发者工具对话：

- **语言服务器**（LSP）告诉 omp 一个符号意味着什么：它在哪定义、谁引用它、文件有哪些错误、哪些修复有效。重命名、影响面分析和诊断都用它。
- **调试适配器**（DAP）让 omp 运行或附加到真实程序、让它停下、查看实时值。当答案取决于运行时状态时用它。

两者默认开启，常见情况下不需要 omp 侧配置。omp 不会替你安装服务器或调试器：它只用它在你的项目里或 `PATH` 上找到的那些。

## 让语言服务器跑起来

1. 在项目里或全局安装你所用语言的语言服务器。例如 `typescript-language-server`、`rust-analyzer`、`gopls`、`pyright`、`clangd`。
2. 在包含项目标记文件（如 `package.json`、`Cargo.toml` 或 `go.mod`）的文件夹里启动 omp。
3. 提出你的需求：

```text
Rename issueToken to mintToken across the project. Show me the affected files first.
```

运行 `/session` 查看 omp 发现了什么。**LSP Servers** 一节列出每个服务器及其文件类型，并给出以下状态之一：

| 状态 | 含义 |
|---|---|
| `available` | 已找到。omp 第一次需要它时才启动。 |
| `connecting` | 正在启动。 |
| `ready` | 正在运行。 |
| `error` | 启动失败。原因跟在状态之后。 |

## 语言服务器带来了什么

| 让 omp | 会发生什么 |
|---|---|
| 显示定义、类型或实现 | omp 去问服务器，而不是从文本猜。 |
| 改动前找出所有引用 | 你得到一份全项目的影响列表。 |
| 重命名符号 | 服务器计算编辑。同名但无关的代码不动；导入和重导出会更新。 |
| 移动或重命名文件 | 文件移动，指向它的导入被重写。 |
| 解释文件为什么编译不过 | omp 读取某个文件、某个 glob 或整个工作区的诊断。 |
| 应用快速修复 | omp 列出服务器的代码操作，并应用你选的那个，例如补上缺失的导入。 |
| 搜索符号 | 按文件或跨工作区。 |

语言服务器在 omp 编辑时也会在后台工作：

- omp 写完文件后会收到该文件的诊断，因此能注意到自己刚引入的类型错误。
- 打开 `lsp.formatOnWrite` 时，每次写入后由服务器格式化文件。

语言服务器看不到动态字符串查找、注释或工作区之外的代码。一次大范围改动之后，还要让 omp 跑编译器和测试。

### 服务器是如何被找到的

omp 自带 50 多个服务器的定义，覆盖 TypeScript 与 JavaScript、Python、Rust、Go、C 与 C++、Java、Kotlin、C#、Swift、Ruby、PHP、Elixir、Zig、Lua、Dart、Terraform、YAML、JSON、HTML、CSS 等，以及 `eslint`、`biome`、`ruff` 这类 linter。一个服务器被使用需要同时满足：

1. 它的某个项目标记文件直接位于 omp 启动的文件夹里。不会搜索父文件夹。
2. 它的可执行文件在项目本地 bin 文件夹（例如 `node_modules/.bin` 或 Python 虚拟环境）里，或在你的 `PATH` 上。项目本地优先。

服务器在第一次使用时启动，同一项目里的多个 omp 实例会互相保持它们温热。

### 修改或添加服务器

把覆盖配置放进项目里的 `.omp/lsp.json`，或所有项目共用的 `~/.omp/agent/lsp.json`。YAML 也可以（`lsp.yaml`）。条目按服务器名与内置定义合并，因此你只写要改的部分。

```json
{
  "servers": {
    "eslint": { "disabled": true },
    "gopls": {
      "settings": { "gopls": { "staticcheck": true } }
    },
    "my-language-server": {
      "command": "my-language-server",
      "args": ["--stdio"],
      "fileTypes": [".xyz"],
      "rootMarkers": [".xyz-project"]
    }
  }
}
```

新服务器需要 `command`、`fileTypes` 和 `rootMarkers`。`settings` 这类对象会整体替换内置值，所以要把你想保留的内容都写上。改完文件或装好服务器后，让 omp 重新加载语言服务器，或开一个新会话。

## 调试正在运行的程序

当读代码不够时用调试器：某个值意外变化、分支只在某个输入下被走到、进程挂住，或线程互相干扰。

```text
Debug etl/transform.py with sample.csv. Break on line 58 when i == 3,
show the locals and the running total, and explain where the bad value comes from.
```

omp 根据文件类型和项目标记挑选适配器，启动程序并驱动它。调试活动以调试卡片出现在对话里，含适配器、状态、停止原因、当前栈帧和源码位置。

### omp 在调试会话里能做什么

| 方面 | 操作 |
|---|---|
| 启动 | 带参数启动程序，或附加到某个进程 ID 或主机加端口 |
| 断点 | 设置和移除行断点与函数断点（可带条件）、指令断点和数据断点 |
| 控制 | 继续、暂停、单步跳过、单步进入、单步跳出、终止 |
| 检查 | 线程、调用栈、作用域、变量、程序输出、已加载模块和源码 |
| 求值 | 在停下时的栈帧里运行表达式 |
| 底层 | 反汇编、读写内存 |

同时只能有一个调试会话。停下的程序是真的暂停：它持有锁、停止响应请求，直到 omp 继续或结束它。求值表达式可能调用代码并改变状态，所以当这一点重要时说“inspect without evaluating”。

给 omp 一个路径，而不是 shell 命令。如果目标需要构建，先让它构建：

```text
Build the server, then launch build/server with --config test/fixtures/dev.toml.
Stop in parseConfig and show the arguments.
```

```text
Attach lldb-dap to PID 48120. Pause it, list all threads, and tell me which one is blocking shutdown.
```

### 安装调试适配器

适配器是你要单独安装的程序。omp 知道如何启动这些：

| 语言 | 适配器名 | 你需要 |
|---|---|---|
| C、C++、Rust | `gdb` | `PATH` 上支持 DAP 的 `gdb` |
| C、C++、Objective-C、Swift、Rust、Zig | `lldb-dap` | `PATH` 上的 `lldb-dap` |
| C、C++、Rust、Zig | `codelldb` | `PATH` 上的 `codelldb` |
| Python | `debugpy` | `PATH` 上的 `python`，并装有 `debugpy` 包 |
| Go | `dlv` | `go install github.com/go-delve/delve/cmd/dlv@latest` |
| Ruby | `rdbg` | `gem install debug` |
| JavaScript、TypeScript | `js-debug-adapter` | vscode-js-debug 服务器；见下文 |
| C#、F# | `netcoredbg` | `PATH` 上的 `netcoredbg` |
| Kotlin | `kotlin-debug-adapter` | `PATH` 上的 `kotlin-debug-adapter` |
| PHP | `php-debug-adapter` | `PATH` 上的 `php-debug-adapter` |
| Bash | `bash-debug-adapter` | `PATH` 上的 `bash-debug-adapter` |
| Dart、Flutter | `dart-debug-adapter`、`flutter-debug-adapter` | Dart SDK（`PATH` 上的 `dart`） |
| Elixir | `elixir-ls-debugger` | `PATH` 上的 `elixir-ls-debugger` |

在请求里点名适配器可以覆盖自动选择。对于没有扩展名的原生可执行文件，omp 先试 `gdb`，再试 `lldb-dap`。Go 可以调试包文件夹；其他适配器需要文件。

**JavaScript 与 TypeScript。** `js-debug-adapter` 不是 npm 包。从 [vscode-js-debug releases](https://github.com/microsoft/vscode-js-debug/releases) 下载一个 `js-debug-dap` 归档并解压，使下面这个文件存在：

```text
~/.local/opt/js-debug/src/dapDebugServer.js
```

用 Neovim Mason 安装的 `js-debug-adapter` 也能被找到。放在其他位置时，在启动 omp 之前把 `JS_DEBUG_DAP_SERVER` 设为 `dapDebugServer.js` 的路径。

### 修改或添加适配器

把覆盖配置放进项目里的 `.omp/dap.json`，或所有项目共用的 `~/.omp/agent/dap.json`。条目按名字与内置适配器合并。下面这个例子让 Python 使用项目的虚拟环境：

```json
{
  "adapters": {
    "debugpy": {
      "command": ".venv/bin/python",
      "launchDefaults": { "justMyCode": true }
    }
  }
}
```

`launchDefaults` 和 `attachDefaults` 存放提示词表达不了的适配器专用选项，例如 source-map 设置或主类。新适配器至少需要 `command`，如果希望 omp 自动选择它，还需要 `fileTypes` 和 `rootMarkers`。

> **注意：** `/debug` 和 `omp debug` 是另一回事：它们收集关于 omp 自身的诊断。见[故障排查](troubleshooting.md)。

## 设置

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `lsp.enabled` | `true` | 开关语言服务器支持：查询、诊断和格式化。 |
| `lsp.lazy` | `true` | 首次使用时启动服务器，而不是会话开始时。 |
| `lsp.shared` | `true` | 让同一项目里的 omp 实例复用温热的服务器。 |
| `lsp.diagnosticsOnWrite` | `true` | omp 写文件后返回诊断。 |
| `lsp.diagnosticsOnEdit` | `false` | 每次定向编辑后也返回诊断。 |
| `lsp.diagnosticsDeduplicate` | `true` | 隐藏 omp 已见过的某文件诊断。 |
| `lsp.formatOnWrite` | `false` | 写入后用文件的语言服务器格式化。 |
| `lsp.requestTimeout` | `10` | 等待服务器回答的秒数。启动慢的服务器请调高。 |
| `debug.enabled` | `true` | 给 omp 调试器能力。 |

在 `/settings` 的 **Files → LSP** 和 **Tools → Available Tools** 下，或配置文件里修改这些。见[设置](settings.md)。为单次运行关闭语言服务器：

```sh
omp --no-lsp
```

## 故障排查

| 症状 | 解决方式 |
|---|---|
| `/session` 里没有列出服务器 | 在包含项目标记文件的文件夹里启动 omp；不会搜索父文件夹。检查服务器能否从你的 shell 运行，例如 `command -v rust-analyzer`。 |
| 服务器停在 `available` | 这很正常。omp 第一次需要它时才启动。把 `lsp.lazy` 设为 `false` 可随会话启动服务器。 |
| 服务器显示 `error` | 在你的 shell 里运行它的命令看为什么失败，然后让 omp 重新加载语言服务器。 |
| 大项目里诊断来得晚或没有 | 服务器还在建索引。调高 `lsp.requestTimeout`。 |
| 用错了 Python 或 JavaScript 服务器 | 装了多个。在 `.omp/lsp.json` 里禁用你不要的那些。 |
| 重命名漏掉了字符串键或注释 | 语言服务器只重命名代码符号。让 omp 搜索剩余文本。 |
| **adapter 'debugpy' is not available: python not found in PATH** | 把 `python` 放到 `PATH` 上，或在 `.omp/dap.json` 里设置该适配器的 `command`。 |
| **adapter '…' is not available: configured command '…' did not resolve** | `dap.json` 里的 `command` 不存在。修正路径。 |
| 断点始终不命中 | 检查路径和行是否属于真正在运行的代码。带调试符号重新构建；为生成的 JavaScript 检查 source map。 |
| omp 无法启动第二个调试会话 | 同时只能有一个。先让 omp 终止当前的。 |

## 相关

- [编辑代码](editing.md)：不需要语言服务器的定向编辑和 codemod
- [文件与 shell](files.md)：文本与语义搜索
- [设置](settings.md)：配置文件在哪里以及如何合并
- [内置工具](tools.md)：开关 `lsp` 和 `debug` 工具
