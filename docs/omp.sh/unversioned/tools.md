---
source_url: https://omp.sh/docs/tools
source_hash: sha256:b1b473ada9feb47c24d7a22aed6bc010f881c68582efbc97f7570dfbe28955b6
translated_at: 2026-12-03T11:01:24+08:00
translation_version: 1
---

# 内置工具

> 看清每个内置工具让 omp 能做什么、它是否开着，以及如何开关它。

工具是 omp 能采取的一个动作：读文件、运行命令、搜索网页、启动子代理。你不必自己调用工具。你描述结果，omp 来挑工具。

本页讲随 omp 分发的工具。MCP 服务器、扩展和插件会添加更多；见[扩展 omp 的方式](extend.md)。

## 查看哪些工具处于激活状态

在会话里运行：

```text
/tools
```

它列出 omp 现在能用的工具。该列表取决于你的设置、启动参数、已安装程序和已连接的 MCP 服务器。

## 打开或关闭工具

| 你想做的事 | 这样做 |
|---|---|
| 永久改变某个工具 | 打开 `/settings`，进入 **Tools**，用 **Available Tools** 下的开关。或从下表里设置键：`omp config set github.enabled true`。 |
| 把单个会话限制在少数工具 | 用 `omp --tools read,grep,glob` 启动。设置里关闭的工具保持关闭。 |
| 只用内置工具运行 | 加 `--no-tools`。只加载 `--tools` 里点名的工具：没有 MCP 服务器、语言服务器、扩展、自定义工具或记忆。 |
| 保留工具但先询问 | 把 `tools.approval.<tool>` 设为 `prompt`，或设为 `deny` 阻止它。见[工具审批](approvals.md)。 |

打开工具不会跳过审批。omp 使用工具前是否询问是另一个设置：`tools.approvalMode`。

## 文件与搜索

| 工具 | 让 omp 能做什么 | 默认 | 设置 |
|---|---|---|---|
| `read` | 读取文件、目录、网页、PDF 与办公文档、压缩包、图片和 SQLite 数据库。 | 开 | 始终可用。`fetch.enabled` 控制读取 URL（开）。 |
| `glob` | 按名称模式找文件。 | 开 | `glob.enabled` |
| `grep` | 用正则表达式搜索文件内容。 | 开 | `grep.enabled` |
| `find` | 用日常语言描述代码做什么来找到它。 | 自动 | `find.enabled`：`auto`、`on` 或 `off`。`auto` 在有合适的判定模型时打开。 |
| `ast_grep` | 按语法形状而不是文本搜索代码。 | 关 | `astGrep.enabled` |

见[文件与 shell](files.md)。

## 编辑

| 工具 | 让 omp 能做什么 | 默认 | 设置 |
|---|---|---|---|
| `edit` | 就地修改已有文件。 | 开 | `edit.mode: none` 会移除它。 |
| `write` | 创建或覆盖文件。 | 开 | 始终可用。 |
| `ast_edit` | 按语法模式跨文件重写代码。 | 开 | `astEdit.enabled` |

见[编辑代码](editing.md)。

## 运行代码

| 工具 | 让 omp 能做什么 | 默认 | 设置 |
|---|---|---|---|
| `bash` | 运行 shell 命令：构建、测试、git 和一次性程序。 | 开 | `bash.enabled` |
| `eval` | 在调用之间保持状态的内核里运行 Python 或 JavaScript。 | 开 | `eval.py` 和 `eval.js` |
| `lsp` | 向语言服务器询问定义、引用、诊断和重命名。 | 开 | `lsp.enabled`，或单次运行用 `--no-lsp` |
| `debug` | 在调试器下运行程序：断点、单步和变量。 | 开 | `debug.enabled` |

见[文件与 shell](files.md)和[代码智能与调试](code-intelligence.md)。

### `eval` 里的能力

有三项能力不是独立工具。omp 通过 `eval` 触达它们，所以它们需要 `eval` 开着。

| 能力 | 让 omp 能做什么 | 默认 | 设置 |
|---|---|---|---|
| 浏览器 | 在真实浏览器里打开页面、点击、填表单并截图。 | 开 | `browser.enabled` |
| 桌面控制 | 看到屏幕并用鼠标键盘操作应用。 | 关 | `computer.enabled`，或单会话 `/computer` |
| 二进制分析 | 通过 IDA、Ghidra 或 Binary Ninja 检查编译后的程序。 | 自动 | `disassembler.backend`：`auto`、`ghidra`、`ida`、`binja` 或 `none` |

见 [Web 与浏览器](web.md)和[桌面控制](computer.md)。

## Web

| 工具 | 让 omp 能做什么 | 默认 | 设置 |
|---|---|---|---|
| `web_search` | 搜索网页并返回带来源的结果。 | 开 | `web_search.enabled` |

读取已知 URL 属于 `read` 的一部分。见 [Web 与浏览器](web.md)。

## 委派与后台工作

| 工具 | 让 omp 能做什么 | 默认 | 设置 |
|---|---|---|---|
| `task` | 启动并行工作并回报的子代理。 | 开 | `task.maxRecursionDepth`（默认 `1`）：主会话可以启动子代理；子代理不能启动自己的。 |
| `wait` | 暂停直到后台任务或子代理结束。 | 开 | 跟随 `async.enabled` |
| `todo` | 为多步工作保留一个可见任务列表。 | 开 | `todo.enabled` |
| `ask` | 无法独自决定时向你提问并给出选项。仅交互式会话。 | 开 | `ask.enabled` |

见[子代理](subagents.md)。

## GitHub 与 GitLab

| 工具 | 让 omp 能做什么 | 默认 | 设置 |
|---|---|---|---|
| `github` | 查看仓库与文件、搜索 issue、pull request 和代码、创建/更新/检出/推送 pull request，并观察 Actions 运行。使用 `gh` 命令行工具。 | 关 | `github.enabled` |
| `gitlab` | 读取并对项目、issue、merge request 和流水线执行操作。使用 `glab` 命令行工具。 | 关 | `gitlab.enabled` |

见 [GitHub 与 GitLab](github.md)。

## 上下文

| 工具 | 让 omp 能做什么 | 默认 | 设置 |
|---|---|---|---|
| `checkpoint` | 在探索性工作之前标记对话中的一个点。 | 关 | `checkpoint.enabled` |
| `rewind` | 把对话退回某个检查点，只保留之后发生之事的简短报告。它不撤销文件改动。 | 关 | `checkpoint.enabled` |
| `context_notes` | 读取或替换会话的持久笔记。实验性。 | 关 | `compaction.experimentalContextManagement` |
| `new_context` | 在当前轮次之后要求新的上下文窗口。实验性。 | 关 | `compaction.experimentalContextManagement` |

见[上下文与压缩](context.md)。

## 记忆与学习

记忆在你用 `memory.backend` 选择后端之前是关闭的。

| 工具 | 让 omp 能做什么 | 何时可用 |
|---|---|---|
| `recall` | 搜索长期记忆。 | `memory.backend` 为 `hindsight` 或 `mnemopi` |
| `retain` | 把事实存入长期记忆。 | `memory.backend` 为 `hindsight` 或 `mnemopi` |
| `reflect` | 根据记忆里的内容回答问题。 | `memory.backend` 为 `hindsight` 或 `mnemopi` |
| `memory_edit` | 编辑或遗忘已存记忆。 | `memory.backend` 为 `mnemopi` |
| `learn` | 保存可复用的经验。 | `autolearn.enabled` 开着，且 `memory.backend` 为 `local`、`hindsight` 或 `mnemopi` |
| `manage_skill` | 创建、更新或删除 omp 自己维护的技能。 | `autolearn.enabled` 开着 |

见[记忆](memory.md)和[技能](skills.md)。

## 安全与媒体

| 工具 | 让 omp 能做什么 | 默认 | 设置 |
|---|---|---|---|
| `security_scan` | 对项目运行安全扫描。 | 关 | `security.enabled` |
| `generate_image` | 按描述创建或编辑图片。 | 关 | `generate_image.enabled` |
| `tts` | 把文本变成语音音频文件。 | 关 | `speechgen.enabled` |

见[安全扫描](security.md)和[语音](voice.md)。

## 作为命令运行的工具

`tools.commands` 开启时（默认），omp 保持最常用的工具已加载，把很少用的工具作为 shell 命令运行。这能在每次请求时节省上下文。它改变的是工具的调用方式，而不是允许什么：审批照旧生效。

由此引出两点：

- 很少用的工具，例如 `github` 或 `debug`，在对话记录里表现为一条 shell 命令。
- 这些工具需要 `bash` 开着。`bash` 关闭时，omp 按常规方式加载它们。

把 `tools.commands` 设为 `false` 可让每个已启用工具都直接加载。

## 添加更多工具

| 来源 | 如何工作 |
|---|---|
| MCP 服务器 | 已连接的服务器添加它自己的工具。见 [MCP 服务器](mcp.md)。 |
| 扩展与插件 | 你安装的代码可以注册工具。见[插件与市场](plugins.md)和[编写扩展](extension-authoring.md)。 |
| SDK、RPC 与编辑器 | 宿主应用可以为其会话提供工具。见 [SDK](sdk.md)。 |

## 修复缺失的工具

| 症状 | 解决方式 |
|---|---|
| `/tools` 里没有某个工具 | 检查上表里它的设置。检查你是否用 `--tools` 或 `--no-tools` 启动。 |
| `find` 缺失 | `find.enabled` 为 `auto` 时，只有存在合适的判定模型才出现。把 `find.enabled` 设为 `on`，即可用 `judge` 角色使用的任何模型始终启用它。见[模型与角色](roles.md)。 |
| `github` 或 `gitlab` 失败 | 先安装并登录 `gh` 或 `glab`。 |
| `lsp` 或 `debug` 对某语言毫无作用 | 该语言的语言服务器或调试适配器没有安装。见[代码智能与调试](code-intelligence.md)。 |
| 子代理无法启动子代理 | 这是默认行为。调高 `task.maxRecursionDepth`。 |
| 记忆工具缺失 | 设置 `memory.backend`。见[记忆](memory.md)。 |
| omp 每次工具调用前都询问 | 那是审批模式，不是工具开关。见[工具审批](approvals.md)。 |

## 相关

- [工具审批](approvals.md)：决定什么自行运行、什么先询问
- [设置](settings.md)：本页的键放在哪里
- [扩展 omp 的方式](extend.md)：添加你自己的工具
- [omp 如何工作](how-it-works.md)：工具如何融入一个轮次
