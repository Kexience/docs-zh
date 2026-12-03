---
source_url: https://omp.sh/docs/how-it-works
source_hash: sha256:9ce3917d4b919949b82eb1a7139db428f35338b73655c71a95dedeeb46f53c30
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# omp 如何工作

> 理解会话、工具、审批、上下文、模型、子代理和扩展是如何拼在一起的。

omp 在你的工作目录里跑一个交互式循环：你描述目标，模型在你的机器上调用工具、读取结果，然后重复，直到任务被验证通过或它向你提问。理解了下面这六个组成部分，无论是快速修复还是持续数小时的改动，你都能干净地引导 omp。

## 会话与轮次

每次启动 `omp`，它都会打开或续接一个绑定当前项目目录的**会话**，并把每条提示词、每次工具调用和每次回复自动保存到磁盘。

会话以**树**的形式存储，而不是平铺的日志。如果某个思路走不通，你可以用 `/tree` 跳回之前的任意轮次，换一条分支尝试而不丢失原来的路径；也可以用 `/fork` 把某个分支拆成独立会话（配上 `/wt` 还能拆到新终端窗格或 git 工作区）。

轮次运行期间，控制权始终在你手上：

- 按 `Esc` 立即打断。
- 在 omp 工作时发送消息，等它当前的工具调用结束后**引导**当前轮次。
- 按 `Ctrl+Q`（支持的终端上还有 `Ctrl+Enter`）排队一条**跟进**消息，只在当前轮次结束后才运行。

见[使用 omp](using.md)、[会话](sessions.md)和[会话树](session-tree.md)。

## 工具与审批

omp 不让你来回复制代码，而是通过内置工具动手：

| 类别 | 内置工具 |
|---|---|
| 读取与编辑文件 | `read`（文件、目录、URL、压缩包、数据库、图片、PDF）、`edit`、`write`、`ast_edit` |
| 搜索代码 | `grep`（正则）、`glob`（文件名）、`find`（有判定模型时按行为搜索） |
| 运行与检查 | `bash`、`eval`（常驻的 Python 与 JavaScript 内核、浏览器与桌面辅助）、`lsp`（语言服务器）、`debug`（DAP 调试器） |
| Web 与外部服务 | `web_search`、`github`、`gitlab`（可选），以及任何已连接的 MCP 服务器工具 |
| 协调工作 | `task`（子代理）、`wait`（后台任务）、`todo`、`ask` |

工具运行之前，omp 会检查你的**审批模式**（`tools.approvalMode`）：

| 模式 | 行为 |
|---|---|
| `yolo`（默认） | 读取、写入和执行类工具自动运行，除非被逐工具策略、受限目录或拦截器规则覆盖 |
| `write` | 自动批准读取和文件编辑；`bash`、`eval`、`task` 等执行类工具运行前询问 |
| `always-ask` | 自动批准只读工具；写文件和执行前询问 |
| `always-ask-cached` | 读取、写入和执行前都询问，并允许你针对某个文件或目录在本次会话内或永久记住批准（`/forget-approvals` 清除已保存的授权） |

所有模式（包括 `yolo`）都有两道额外保护：`tools.restrictedFolders` 会强制要求对敏感目录内的任何访问显式批准，`toolInterceptor` 规则可以在匹配的工具调用运行前阻止它或要求确认。

见[内置工具](tools.md)、[工具审批](approvals.md)、[文件与 shell](files.md)和[编辑代码](editing.md)。

## 上下文与压缩

模型在某一轮看到的所有内容都在它的**上下文窗口**里：系统提示词、发现的工程指令（如 `AGENTS.md` 和 `RULES.md`）、启用的工具定义、对话轮次以及工具结果。

会话变长时，有两种机制让上下文保持聚焦：

- **输出外溢：** 极长的命令输出或读取结果在上下文里被摘要，全文保存到会话本地的 `local://` 文件，omp（或你，用 `/local`）可以按需查看。
- **压缩：** 窗口填满之前，omp 把较早的轮次摘要成一个紧凑的检查点，保留最近的轮次不动。默认情况下，自动压缩在模型窗口减去预留量时触发，在百万 token 模型上封顶为 **690,000 token**，以保证延迟和成本可预测。

你也可以用 `/compact` 手动压缩，用 `/handoff` 把提炼后的摘要搬进一个干净会话，或者在你希望 omp 跨会话保留事实时启用可选的跨会话[记忆](memory.md)后端（`memory.backend`，默认关闭）。

见[上下文与压缩](context.md)、[上下文文件](context-files.md)和[记忆](memory.md)。

## 模型与角色

omp 不把你锁在一个 provider 或一个模型上。你可以登录多个 provider（订阅、API key、网关或本地服务器），并把模型分配到**角色**上：

- `default` 处理日常轮次。
- `smol` 处理快速、低成本的背景操作。
- `slow` 在用 `/slow` 切换后处理更深的推理。
- `plan` 在[计划模式](plan.md)和 [Prewalk](prewalk.md) 中做架构规划。
- `task` 处理被委派的子代理。
- `commit` 负责生成提交信息；`advisor` 驱动行内审查模型。
- 专用角色（`web`、`image`、`speech`、`dictation`、`judge`、`memory`）路由非聊天能力。

随时用 `/model`（持久化默认值）或 `/switch`（仅当前会话）切换模型，用 `/effort` 或 `Shift+Tab` 调整推理力度，用 `/modelpreset` 保存角色组合，并配置兜底链，使限流或故障不会中断一次运行。

见[Provider](providers.md)、[模型与角色](roles.md)、[速度、用量与成本](usage.md)和 [Prewalk](prewalk.md)。

## 子代理

当任务包含彼此独立的部分——审计多个包、同时调查两个 bug，或跑一次独立审查——omp 可以通过 `task` 工具生成**子代理**。

每个子代理都在进程内运行，拥有自己全新的上下文窗口，因此探索性读取不会撑大你的主会话，最后把结果返回给父会话。递归深度默认是 `1`，也就是说子代理不会再生成子代理，除非你调高 `task.maxRecursionDepth`。

按 `Alt+A`（或运行 `/hub`）打开**智能体中心**，在那里查看正在运行的子代理、读取它们的实时对话、发送引导消息，或者停掉某个工作进程而不取消主会话。若想在每一轮都获得持续的第三方意见，把审查模型和 [Advisor](advisor.md) 配在一起。

见[子代理](subagents.md)、[Advisor](advisor.md)和 [Vibe 模式](vibe.md)。

## 扩展与定制

按需要从最轻到最深地定制 omp：

| 层次 | 最适合 |
|---|---|
| [上下文文件](context-files.md)（`AGENTS.md`、`RULES.md`） | 每个会话都加载的固定项目约定与硬性规则 |
| [技能](skills.md) | 在任务匹配之前不占上下文的可复用操作手册 |
| [提示词模板与关键词](prompt-templates.md) | 可复用的 `/commands` 以及 `ultrathink` 这类单词触发的模式 |
| [流规则](ttsr.md) | 休眠的护栏：只在模型犯特定错误时于流式输出中途打断并纠正 |
| [MCP 服务器](mcp.md) | 通过 Model Context Protocol 连接外部工具与数据源 |
| [插件](plugins.md)与[扩展](extension-authoring.md) | 安装打包好的能力，或编写自定义 TypeScript 工具、钩子和 UI 组件 |

## 相关

- [使用 omp](using.md)：日常的提示词控制、引导和键盘操作流程。
- [计划模式](plan.md)：在 omp 动代码之前先审一遍计划。
- [扩展 omp 的方式](extend.md)：为某条规则或某个工作流挑对定制层。
- [最佳实践](best-practices.md)：能带来更干净编辑和更短运行的习惯。
