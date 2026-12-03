---
source_url: https://orca.dev/docs/agents/hibernation
source_hash: sha256:2dd6dd645f53644bab9391a44a3ce42282ddcd1982eb27a1891e4654fa01349f
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 智能体休眠

让 Orca 暂停空闲的后台智能体终端，并在你重新打开工作区时自动恢复它们。

当你同时开着几十个工作区时，空闲智能体会越积越多——每一个都是活着的 PTY，在内存里挂着一个模型会话。智能体休眠让 Orca 在它们完成且长时间无人触碰之后悄悄停掉这些终端，然后在下次打开该工作区时恢复同一个会话。

> **实验性功能**
>
> 智能体休眠默认关闭。我们还在打磨安全模型，你可以在 **Settings → Experimental → Agent hibernation** 下打开它。

## 哪些会被休眠

只有在以下条件**全部**满足时，Orca 才会休眠一个智能体终端：

- 智能体处于 **done** 状态——它已经完成最后一轮，且不在等待输入。
- 该终端不在活动工作区中，也不在任何正在渲染前台终端的工作区中。
- 自智能体完成以来没有收到过按键。
- 该智能体属于具备[可恢复会话](session-history.md)的类型：Claude、Codex、Gemini、Antigravity、OpenCode、Pi、MiMo Code、Droid、Grok、Devin 或 OMP。
- 空闲时间至少达到配置的空闲窗口（默认 30 分钟）。
- 当前没有移动端会话在驱动该终端。
- 没有尚未结清的[编排](../cli/orchestration.md) Dispatch（`pending`、`dispatched` 或未知）。运行时确认的 `completed`、`failed` 或 `circuit_broken` 之后才允许再次休眠。
- 窗格上没有存活的子智能体 / 队友名册（只要还挂着子项，只有 provider 报 "done" 是不够的）。

任何一项检查不通过的终端都会继续运行。如果一个工作区有多个智能体窗格，它们会作为一个整体一起休眠，避免出现半暂停的工作区。

你也可以从侧边栏手动睡眠工作区（存在嵌套子工作区时包括 **Sleep with Descendants**）。参见 [工作区（Worktrees）](../model/worktrees.md)。手动睡眠会保留**已完成**和**被中断**的可恢复会话，所以重新打开工作区时仍能用同样的恢复标志重新拉起——它不会仅仅因为窗格不再"活着"就抹掉那些会话记录。

## 调整空闲窗口

在 **Agent hibernation** 开关下，**Hibernate after** 设定一个已完成的后台智能体需要等待多少空闲分钟才会被暂停。

- 默认：**30 分钟**。
- 范围：**1 分钟**到 **24 小时**。
- 计时从智能体最后一次 `done` 更新开始；任何按键、新输出，或回到该智能体的终端标签页都会重置计时。

更长的窗口用更少的内存节省换取更少的暂停；更短的窗口会更积极地暂停，但每次切回来都要付出一次恢复的成本。

## 找到正在睡眠的工作区

侧边栏筛选菜单控制是否显示睡眠中的工作区。如果你经常隐藏它们，可以在 [Settings → Shortcuts](../settings.md) 下为 **Toggle Sleeping Workspaces** 分配快捷键，不必打开筛选菜单就能显示或隐藏。

## 恢复

当你打开一个已休眠的工作区时，Orca 会用与 [智能体会话历史](session-history.md) 相同的恢复标志重新启动智能体 CLI——`claude --resume <id>`、`codex resume <id>` 等等——于是对话、工作目录和 provider 会话都从离开的地方接上。不需要点击任何东西；恢复是终端回到前台过程的一部分。

恢复还会复用 Orca 首次打开该智能体时捕获的启动命令、参数和私有环境。

如果智能体 CLI 出于任何原因无法恢复该会话（记录被删除、provider 轮换了会话 ID），终端会打开一个全新的提示符，而之前的记录仍可在该智能体的会话历史中找到。

## 限制

只有列出的可恢复智能体会被休眠。Cursor CLI、Hermes、Copilot、Trae 以及其他不可恢复的终端会保持运行。

## 下一步

- [智能体会话历史](session-history.md) —— 手动恢复任何过去的会话，包括 Orca 没有休眠的那些。
- [热切换 Codex 账号](codex-hot-swap.md) —— 不重启会话就切换当前 Codex 登录，可与休眠并行使用。
