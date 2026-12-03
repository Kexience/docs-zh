---
source_url: https://omp.sh/docs/vibe
source_hash: sha256:f8f6aa29dc8fe810288a58857879e2deed88280e65a319770b34930ecc0278d6
translated_at: 2026-12-03T10:47:16+08:00
translation_version: 1
---

# Vibe 模式

> 把会话变成一个指挥者，把工作派给常驻工作进程，并检查它们交付的结果。

在 vibe 模式里，你的主会话不再编辑和运行命令。它变成指挥者：拆分工作、把每一块派给一个工作进程、读工作进程改过的文件，并发出纠正。搜索、编辑和构建由工作进程完成。

每个工作进程都是一个长生命周期的会话，有自己的对话。它记得更早的指令，所以你可以让同一个工作进程在整项工作里负责同一条工作线。

对包含多条独立工作线、且每条都需要不止一轮的工作，用 vibe 模式，例如后端改动、配套的前端改动，以及对两者的审查。普通会话里的一次性交接用常规[子代理](subagents.md)。小的顺序编辑用普通提示词更简单也更便宜。

## 启动 vibe 模式

用一条命令进入模式并给出第一条指令：

```text
/vibe Update every caller of parseConfig() in packages/ui to the new signature, and separately redesign the retry logic in packages/server so it stops double-sending. Verify both before you report done.
```

或者单独运行 `/vibe`，在下一条消息里描述工作。

omp 用 **Vibe mode enabled. You direct fast/good worker sessions; toolset is read + optional parent Todo + vibe tools.** 确认。模式开启期间状态栏显示 **Vibe**。

## 挑对工作进程类型

有两种。说明你要哪种，或让指挥者选。

| 工作进程 | 用于 | 模型 |
|---|---|---|
| `fast` | 机械式、规格明确、量大的工作：重命名、样板代码、套用已经定好的模式。 | 你的 `smol` 角色 |
| `good` | 设计、调试、有风险的改动，以及审查 `fast` 工作进程的产出。 | 你的 `task` 角色 |

常见套路：先用 `fast` 起草，工作卡住或需要判断力时转给 `good`。

要改这两种背后的模型，在 `/model` 里重新分配角色，或打开 `/agents` 给 `sonic`（`fast` 工作进程）或 `task`（`good` 工作进程）设置模型。见[模型与角色](roles.md)。

## 指挥工作进程

用日常语言和指挥者说话。它启动工作进程、给它们发消息、等结果并替你停掉它们。

工作进程从空白开始。它永远看不到你和指挥者的对话，所以指挥者必须给每个写一份完整简报。按工作线说清以下内容来帮它：

- 工作进程拥有哪些文件或子系统；
- 结果是什么，以及如何判断完成；
- 什么不能改；
- 另一条工作线依赖什么。

```text
Run these in parallel:

1. Fast worker: own packages/parser/src/ and update the call sites. Run the parser tests.
2. Good worker: own packages/server/src/ and design the compatibility change. Do not touch parser files.

When both finish, read their changes and check that the two sides agree.
```

工作进程共享你的工作区。两个工作进程编辑同一个文件可能互相覆盖，所以让每个各管自己的文件。

工作进程运行时，你可以继续和指挥者说话：

| 你想做的事 | 说 |
|---|---|
| 查看所有工作进程 | “List the workers, with their state and model.” |
| 纠正某个工作进程 | “Tell the parser worker to keep the legacy error code.” |
| 给某个工作进程下一步 | “When the server worker is idle, have it review the parser worker's changes.” |
| 停掉某个工作进程 | “Kill the docs worker. We no longer need it.” |

发给忙碌工作进程的纠正会在它下一步到达。如果它当时接不了，omp 把它排成该工作进程的下一轮。闲置工作进程会立刻开始处理。

工作进程也会出现在智能体中心（`Alt+A`），你可以在那里读每个工作进程的对话记录。

## 检查工作

工作进程一轮结束只代表这一轮结束了，不代表工作正确。指挥者的职责是验证：它读改过的文件，与你要求的内容比对。重要时请明确要求：

```text
Before you report done, read every file the workers changed and have the good worker run the failing request again.
```

指挥者自己不能运行命令。任何需要命令的事，例如跑测试，都交给工作进程。

## 停止

| 操作 | 作用 |
|---|---|
| 按 `Esc` | 打断指挥者当前的轮次。Vibe 模式保持开启。 |
| 让指挥者杀掉某个工作进程 | 停掉该工作进程并丢弃它排队的消息。其他工作进程继续。 |
| 再运行一次 `/vibe` | 离开该模式。omp 停止指挥者的轮次、杀掉所有剩余工作进程并恢复你的常规工具。 |

退出时 omp 会报告 **Vibe mode disabled. Killed 2 worker sessions.**，数字是实际数量。以这种方式被杀的工作进程不会回来。再次进入 vibe 模式会启动新的工作进程。

闲置的工作进程并没有消失，它在等下一条指令，直到你杀掉它或离开模式。

## Vibe 模式里不能做什么

- **计划模式和目标模式。** Vibe 模式不能与它们组合，包括它们处于暂停状态时。先退出另一种模式。
- **会话变更。** 开始新会话、分叉、移动或交接会话会被拒绝，提示 **Exit vibe mode first.**
- **直接编辑。** 指挥者没有编辑或 shell 工具。想自己快速改一处，先离开模式。

## 续接 vibe 会话

Vibe 模式随会话保存。续接一个曾处于 vibe 模式的会话时，已完成轮次的工作进程以闲置状态回来，对话完好，指挥者可以继续使用它们。

omp 停止时正在运行的工作进程轮次不会被重放。继续之前，先问指挥者每个工作进程最后完成了什么。

## 成本与安全

- 每个工作进程都是独立的模型会话。多个工作进程同时运行会同时消耗 token，再加上指挥者自己的用量。工作线完成的工作进程请杀掉。
- 工作进程是完整的编程智能体。它们编辑文件、运行命令，不会每次调用都向你申请审批。指挥者是只读的，不代表工作进程也是只读的。
- 大运行之前先提交或 stash 重要工作，这样坏结果容易丢弃。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| **Exit plan mode first.** 或 **Plan mode is paused — run /plan again to fully exit.** | 彻底退出计划模式，再运行 `/vibe`。 |
| **Exit goal mode first.** | 放弃或完成目标，再运行 `/vibe`。 |
| **Exit vibe mode first.** | 运行 `/vibe` 离开模式，再重试该命令。 |
| 模式开着但没有工作进程启动 | 给指挥者一条具体的工作线：文件、结果和检查方式。 |
| 工作进程用了错误的模型 | 检查 `/model` 里的 `smol` 和 `task` 角色，以及 `/agents` 里 `sonic` 和 `task` 上设置的模型。 |
| 纠正没有改变当前步骤 | 它被排给了工作进程的下一轮。等这一轮结束，或如果继续不安全就让指挥者杀掉该工作进程。 |
| 两个工作进程改了同一个文件 | 让指挥者停掉一个、为该文件指定唯一的负责人，并让该工作进程调和结果。 |
| 重启后工作进程看起来卡住了 | 它最后一轮被打断且没有重放。让指挥者把剩余工作发过去。 |

## 相关

- [子代理](subagents.md)：从普通会话委派，并使用智能体中心
- [目标与循环](goal.md)：让单个智能体自主推进一个目标
- [计划模式](plan.md)：在任何代码改动之前先就方案达成一致
- [模型与角色](roles.md)：设置 `fast` 和 `good` 工作进程背后的模型
