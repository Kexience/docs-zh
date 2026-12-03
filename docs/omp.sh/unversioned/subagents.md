---
source_url: https://omp.sh/docs/subagents
source_hash: sha256:22d3ab577c58cc577a8a88a9f6de6ac616922ecdf00caffcb43f7130da958477
translated_at: 2026-12-03T10:47:16+08:00
translation_version: 1
---

# 子代理

> 把工作拆给并行的智能体、观察它们工作，并在不离开会话的情况下引导或停止每一个。

子代理是你的主智能体为某一项任务启动的独立 omp 会话。它有自己的上下文窗口、自己的模型和自己的对话记录。完成时，它的结果回到主智能体，由主智能体整合。

当工作能拆成互不依赖的几块时用子代理：在代码库的三个部分做调研、在各自独立的包里做编辑，或做一次不应共享作者上下文的审查。小规模或必须严格串行的工作留在主会话。如果你希望主会话除了协调什么都不做，改用 [Vibe 模式](vibe.md)。

## 委派工作

用日常语言提出。点明各块、谁负责哪些文件，以及什么不能改：

```text
Migrate the three packages under packages/ to the new logger API in parallel.
One subagent per package, each stays inside its own package directory.
When they finish, run the full test suite yourself.
```

主智能体为每个子代理写一份自足的委派说明，启动它们，并在它们运行时继续工作。结果会自己回来。

两件要知道的事：

- **子代理看不到你的对话。** 它拿到的是自己的委派说明、主智能体为整批写的共享背景，以及你项目的上下文文件。如果某条约束重要，在你的提示词里说出来，让主智能体转达。
- **有些模型只在被要求时委派。** 想推动主智能体委派，把 `task.eager` 设为 `preferred` 或 `always`（`/settings` 的 **Tasks** 标签页，**Prefer Task Delegation**）。

## 选择智能体

智能体是一个命名的专家：指令、一组工具和一个默认模型。在你的提示词里点名，或让主智能体挑。

| 智能体 | 用于 | 工具 | 默认模型 |
|---|---|---|---|
| `task` | 通用的多步工作。默认。 | 全部 | `task` 角色 |
| `sonic` | 机械式编辑和几乎不需要推理的数据收集。 | 全部 | `smol` 角色 |
| `scout` | 快速代码库调研，返回压缩后的摘要。 | 读取、搜索和网页搜索。不编辑。 | `smol` 角色 |
| `reviewer` | 面向质量和安全的代码审查。 | 读取、搜索、shell 和语言服务器。无编辑工具。 | `slow` 角色 |
| `security-reviewer` | 有证据支撑的漏洞发现。 | 读取、搜索和语言服务器。不编辑。 | 你会话的模型 |

例如：“Have a scout map every place we read `AUTH_TOKEN`, then have the reviewer check the diff.” 智能体名区分大小写。

`smol` 和 `slow` 这类角色指向你选择的模型。见[模型与角色](roles.md)。

### 用特定模型运行子代理

在提示词里输入 `^`，挑一个模型，然后把句子写完：

```text
Have ^ review this change while you keep fixing the tests.
```

输入 `^` 会打开模型选择器，把你选的模型作为标签插入。omp 会在该模型上运行一个通用子代理。

## 观察并引导子代理

子代理运行时，提示词上方的固定 **Subagents** 列表显示每个活动智能体。要看全貌，打开**智能体中心**：

| 输入 | 作用 |
|---|---|
| `Alt+A` 或 `Ctrl+S` | 打开或关闭智能体中心。 |
| `/hub`（别名 `/subagents`） | 在活动日志上打开智能体中心。 |
| 空提示词上双击 `←` | 会话有可显示的智能体时打开智能体中心。 |

每一行显示智能体状态、它的任务或当前活动、它的模型，以及成本、时间、请求数、工具调用数和 token。

| 状态 | 含义 |
|---|---|
| **running** | 智能体正在一轮里。 |
| **idle** | 它的轮次结束了。它仍在内存里，准备接受跟进。 |
| **parked** | 闲置后被保存到磁盘。你打开或给它发消息时它会回来。 |
| **aborted** | 它被杀了。对话记录保留，可以复活。 |

中心里：

| 按键 | 操作 |
|---|---|
| `j` / `k`、`↑` / `↓` | 选择一个智能体。 |
| `Enter` | 打开选中的智能体。 |
| `t` | 在平铺列表和父子树之间切换。 |
| `/` | 按名称过滤智能体。 |
| `1` / `2` | 在智能体列表和活动日志之间切换。 |
| `Tab` | 在窄终端上显示详情面板。 |
| `r` | 复活一个 parked 或被杀掉的智能体。 |
| `x` | 杀掉选中的智能体。立即生效。 |
| `Esc` | 先清除过滤，再关闭中心。 |

### 与单个子代理对话

在某个智能体上按 `Enter` 聚焦它。对话记录、状态栏和提示词现在都属于那个子代理：

- 输入消息按 `Enter`。运行中的智能体在下一步被引导。闲置的智能体开始一轮跟进。parked 的智能体会先被复活。
- 用 `/switch` 或 `/effort` 改变它的模型或思考级别。改动只作用于该子代理。
- `/tools`、`/context`、`/stats` 和 `/dump` 这类会话命令报告的是聚焦的子代理。
- 在空提示词上按 `Esc`，或双击 `←`，回到主会话。这不会打断子代理。

想不离开主视图就给子代理发消息，用 `@` 开头起草，选择智能体，然后输入消息。

优先给同一个智能体发跟进，而不是新开一个：它已经持有上下文。

### 调整固定列表

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `display.pinnedAgents` | `collapsed` | `collapsed` 显示几行带展开器，`full` 列出每个智能体，`off` 隐藏列表。 |
| `display.subagentLivePreview` | `false` | 在每个行下加第二行，显示该智能体当前的工具调用。 |
| `tui.mouse` | `false` | 允许点击子代理卡片或固定行来聚焦该智能体。开启时用 `Shift`+拖拽选中文本。 |

## 后台任务与等待

子代理作为后台任务运行。主智能体会立刻收到确认、继续其他工作，并在每个结果就绪时收到它。没有别的事可做时，它等待下一个结果，而不是轮询。长的 shell 命令也能以同样方式作为后台任务运行；见[文件与 shell](files.md)。

| 命令 | 作用 |
|---|---|
| `/jobs` | 显示运行中和最近结束的后台任务。 |
| `/jobs full` | 同上，带完整命令行。 |
| `/jobs kill <id>` | 取消一个运行中的任务。 |
| `/jobs kill all` | 取消所有运行中的任务。 |
| `/pause` | 冻结所有智能体（主、子代理、advisor），直到你恢复。 |

要让每次委派阻塞到其子代理结束，把 `async.enabled` 设为 `false`。

## 看某个子代理用了哪个模型

- 智能体中心显示每个智能体的角色及其解析到的模型。
- 主智能体收到的每个结果都会写明是哪个模型服务的、以及该模型是否为兜底，所以你可以问“每个子代理跑在哪个模型上？”
- 要在对话记录里每个子代理的状态栏上显示模型 ID，打开 `task.showResolvedModelBadge`（`/settings` 的 **Appearance** 标签页，**Show Resolved Model Badge**）。

要更改某个智能体的模型，打开 `/agents`，选中该智能体并设置它的模型。该选择优先于智能体自身的默认值。

## 隔离并行编辑

默认每个子代理都在与你相同的检出里编辑。这很快，但两个智能体编辑同一个文件可能互相覆盖。让每个各管自己的文件。

要更强的隔离，让子代理在仓库的隔离副本里工作：

1. 打开 `/settings`，进入 **Tasks** 标签页，打开 **Allow Isolated Subagents**（`task.isolation.enabled`）。
2. 明确提出：“Run the three implementation subagents isolated.”

隔离是按任务的。主智能体标记每个应获得独立副本的任务；其余留在共享检出里。隔离子代理成功时，omp 把它的改动应用回你的检出。

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `task.isolation.enabled` | `false` | 允许隔离任务。未标记隔离的任务仍共享你的检出。 |
| `task.isolation.apply` | `true` | 把成功的隔离改动应用到你的检出。关掉则保留为补丁或分支产物。 |
| `task.isolation.merge` | `patch` | `patch` 应用合并后的 diff。`branch` 按任务提交并合并。 |
| `isolation.backend` | `auto` | 副本如何制作。`auto` 选你的文件系统支持的最佳方式。 |
| `worktree.base` | 未设置 | 隔离副本所在位置。未设置时用 `~/.omp/wt`。 |

限制：

- 隔离需要 Git 仓库，且在[计划模式](plan.md)里不可用。
- 两个隔离子代理如果改动相同的行，应用改动时仍会冲突。先分清所有权。
- 隔离分离的是文件编辑，不是安全沙箱：隔离子代理仍能运行命令并访问网络。

## 让子代理启动自己的子代理

默认不能。`task.maxRecursionDepth` 从你的会话开始计算代际：

| 取值 | 效果 |
|---|---|
| `0` | 完全没有子代理。 |
| `1`（默认） | 你的会话可以启动子代理。它们不能再启动自己的。 |
| `2`、`3` | 再多一或两层。 |
| `-1` | 不限制。 |

只在子代理的职责确实是协调时才调高它。每多一层都会成倍放大成本。

## 限制与成本

每个子代理都是一个独立的模型会话，所以并行工作会成倍放大请求数和成本。智能体中心表头汇总所有智能体的用量。

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `task.maxConcurrency` | `32` | 同时运行多少子代理。多出的排队。`0` 为不限。 |
| `task.softRequestBudget` | `200` | 子代理可发多少请求后 omp 要求它收尾。达到预算的 1.5 倍时 omp 停止它并取走部分发现。`0` 关闭该保护。`scout` 和 `sonic` 上限为 100。 |
| `task.maxRuntimeMs` | `0` | 每个子代理的墙钟限制（毫秒）。`0` 表示不限。 |
| `task.agentIdleTtlMs` | `420000` | 闲置子代理在内存里停留多久后被 park（7 分钟）。`0` 让闲置智能体存活到退出。 |
| `task.maxRecursionDepth` | `1` | 允许的子代理代际数。 |
| `task.eager` | `default` | 推动主智能体委派的力度：`default`、`preferred` 或 `always`。 |
| `async.enabled` | `true` | 在后台运行子代理和长命令。 |

子代理没有可向你提问的提示词，所以它不会为每次调用停下等待审批。请限定每份委派说明的范围，调研优先用 `scout` 这类只读智能体。见[工具审批](approvals.md)。

## 与其他 omp 会话里的智能体协作

在同一台机器上运行的 omp 会话可以互相发现。你的智能体可以读取另一个会话的智能体输出并向它发消息，例如问正在处理 API 的会话改了什么。

在提示词里输入 `@` 可引用同一项目里的活动 omp 会话。输入 `@chat:` 可包含其他项目的会话，它们会带上文件夹标签。

此功能默认开启。要关掉，把 `task.crossInstance` 设为 `false`（`/settings` 的 **Tasks** 标签页，**Cross-Instance Agent Messaging**）。

## 定义你自己的智能体

智能体定义是一个 Markdown 文件：frontmatter 写名称、描述、工具和模型，然后是指令。

```md
---
name: release-auditor
description: Check release readiness and report concrete blockers.
tools: read, grep, glob, bash
model: "@slow"
---

Inspect the assigned release scope. Report evidence and blockers. Do not edit files.
```

| 位置 | 作用域 |
|---|---|
| `.omp/agents/*.md` | 本项目。 |
| `~/.omp/agent/agents/*.md` | 你所有的项目。 |

两个定义同名时，项目文件优先于你的用户文件，两者都优先于内置智能体。这样你可以为一个仓库替换 `reviewer`。

在 `/agents` 里管理智能体：

| 按键 | 操作 |
|---|---|
| `Space` | 启用或禁用选中的智能体。 |
| `Enter` | 设置该智能体的模型、prewalk 或 advisor。 |
| `Ctrl+R` | 你改完文件后重新加载定义。 |
| **New agent…** | 起草一个新定义。 |

你在 `/agents` 里做的选择保存在设置中，并优先于文件里的 frontmatter。[编写子代理](subagent-authoring.md)覆盖每个 frontmatter 字段。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| omp 自己干活而不委派 | 明确要求（“use three subagents, one per package”），或把 `task.eager` 设为 `preferred` 或 `always`。 |
| 指定的智能体未知 | 打开 `/agents`。检查精确且区分大小写的名称，以及该智能体是否启用。改完文件后按 `Ctrl+R`。 |
| 子代理一直排队 | 运行中的智能体已达到 `task.maxConcurrency`，或 provider 正在限流。等一等，或减少智能体数量。 |
| 子代理无法启动自己的子代理 | `task.maxRecursionDepth` 默认是 `1`。设为 `2` 或更高。 |
| 主智能体无法隔离任务 | 打开 `task.isolation.enabled`，在 Git 仓库里运行，并退出计划模式。 |
| **Isolated subagent execution could not be prepared: …** | 消息会说明原因：不是 Git 仓库，或未提交改动太大无法快照。提交或清理后重试。 |
| 结果不完整 | 子代理撞到请求预算或运行时限制，或被停止。在智能体中心打开它，把剩余工作作为跟进发过去。 |
| 智能体中心是空的 | 它只显示当前会话的智能体。续接启动它们的那个会话。 |

## 相关

- [编写子代理](subagent-authoring.md)：编写并调优你自己的智能体定义
- [Vibe 模式](vibe.md)：让主会话成为常驻工作进程的全职指挥
- [Advisor](advisor.md)：给会话或某个智能体加一个审查模型
- [模型与角色](roles.md)：选择 `task`、`smol` 和 `slow` 背后的模型
