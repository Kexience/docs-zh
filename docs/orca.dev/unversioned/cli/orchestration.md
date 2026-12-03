---
source_url: https://orca.dev/docs/cli/orchestration
source_hash: sha256:3540c394168afc09662ffbd0048ac9753cea3f5fad47950a1965554ed3d9d008
translated_at: 2026-12-03T09:36:27+08:00
translation_version: 2
---

# 编排

用 Run、任务、受监督工作进程、消息和决策门来协调智能体。

编排是 Orca 结构化的多智能体层：一个 **Run**（命名空间 + 协调者收件箱）、**Tasks**、**Dispatches**、受监督的**工作进程**、消息，以及决策门。

当你需要归属关系、完成跟踪或一个 DAG 时使用它。对于一次性提示，用 `orca terminal send`。对于不需要监督的完整归属移交，用 `orca-cli` 技能里的工作区 / 终端命令。

> **实验性功能**
>
> 在使用这些命令之前，先在 Settings → Experimental 下启用编排。实验性的 Orchestration 面板及其开关暂不可用。CLI 与正在运行的 Orca 运行时通信，所以 `orca status --json` 应能先成功。

> **旧命令已退役**
>
> `orca orchestration run` 和 `run-stop`（以及 `coordinator-start` / `coordinator-stop`）**不再产生任何效果**。它们会返回恢复提示，指向 `orca skills get orchestration --full`。请使用下面的 Run + worker-start 流程。

工作进程可以启动辅助工作进程，深度上限为 Settings 中的 **Nested worker depth**。默认是 4；此前设为 1 的 profile 会一次性迁移到 4，之后的选择会被保留。停止一个工作进程也会停止它的辅助进程。

## 核心模型

- **Run** —— 持久的命名空间与主收件箱。从不调度或放置工作进程。
- **Task** —— 一个工作项，带规格、依赖和状态：`pending`、`ready`、`dispatched`、`completed`、`failed` 或 `blocked`。
- **Dispatch** —— 任务在某个终端上的一次尝试；是 `worker_done` / 心跳的生命周期权威。
- **Message** —— 收件箱邮件（`status`、`dispatch`、`worker_done`、`escalation`、`question`、`heartbeat` 等）。
- **决策门** —— 由协调者拥有、会阻塞任务直到被解决的一个问题。

完成权威来自活动的 dispatch 上下文。工作进程的完成与心跳消息应同时包含 `taskId` 和 `dispatchId`。

终端中打印的任务 ID（例如 `task_...`）是可点击链接。点击它会向 Orca 运行时查询该任务当前的 dispatch，并聚焦被指派的终端，即使该任务位于远程或 SSH 运行时中也是如此。

## 首选受监督循环

```
orca orchestration run-create --objective "Split checkout QA and summarize blockers" --json
orca orchestration task-create --spec "Audit billing settings for mobile layout" --task-title "Billing audit" --json
orca orchestration worker-start --task <taskId> --worktree current --agent codex --json
# or new worktree:
orca orchestration worker-start --task <taskId> --worktree new-child --name billing-audit --agent codex --setup run --json
# optional per-worker model / effort (Claude, Codex, Muse, Cursor, Antigravity, OpenCode; not with --terminal):
orca orchestration worker-start --task <taskId> --worktree current --agent claude --model <opaque-model-id> --effort high --json
# Run Antigravity as a supervised worker in a local child worktree:
orca orchestration worker-start --task <taskId> --worktree new-child --name research --agent antigravity --setup run --json
```

`--model` 接受 Claude、Codex、Muse、Cursor、Antigravity 和 OpenCode 的不透明 provider 模型 ID。对 Muse，请传你的 Muse 安装所接受的模型 id（例如 `muse-spark-1.3`）；对 Antigravity，请使用 `agy models` 报告的模型 slug。OpenCode 工作进程请求的模型会在执行宿主上校验，并只保留给该工作进程，因此不会改变你其他启动的默认模型。`--effort` 需要配合 `--model`，且只在该智能体 / 模型支持该级别时生效。这两个参数都不能与 `--terminal`（复用已有窗格）组合。对于比 Orca 内置列表更新的 Codex 模型（例如 `gpt-6.x`），当安装的 Codex 支持时，`--effort` 接受完整的已知词表，包括 `max` 和 `ultra`；未知的 effort 名称仍会被拒绝。覆盖只作用于那次启动，并会显示在启动回执的 `launch.requested` / `launch.effective` 中。联邦启动需要一个声明支持启动偏好的工作进程宿主。

对于新工作区，省略 `--name` 让 Orca 自动生成。

在 **Settings → Agent Orchestration** 下关闭工作进程心跳，或从 1 到 60 分钟中选择一个间隔。默认是 5 分钟。改动应用到新派发的工作进程；已有工作进程保持原来的简报，较旧宿主保持 5 分钟的默认值。

当 [Chat UI](../agents/native-chat.md) 开启时，`worker-start` 启动受支持智能体的方式与新建智能体标签页相同：当智能体和宿主支持时作为结构化聊天，否则作为终端。`--terminal` 仍然复用已有的窗格。

Orca 会在启动本地 Antigravity 子工作区的工作进程之前为其准备信任。这套信任设置不支持通过 SSH 监督 Antigravity。它的常规智能体功能见 [受支持的智能体](../agents/supported.md)。

等待完成（处理一个 Delivery 里的每条消息，然后 ack）：

```
orca orchestration check --wait --types worker_done,escalation,question --timeout-ms 900000 --json
orca orchestration check --ack <deliveryId> --wait --types worker_done,escalation,question --timeout-ms 900000 --json
```

工作进程完成（在工作进程窗格中执行；带上注入的 ID）：

```
orca orchestration send \
  --type worker_done \
  --subject "Completed mobile audit" \
  --body "Fixed footer overlap; no follow-ups." \
  --task-id <taskId> \
  --dispatch-id <dispatchId> \
  --outcome succeeded \
  --files-modified "src/app/settings/Billing.tsx" \
  --json
```

`worker_done` 需要 `--outcome succeeded|failed`。

查看 / 恢复：

```
orca orchestration worker-show --dispatch <dispatchId> --json
orca orchestration worker-read --dispatch <dispatchId> --limit 50 --json
orca orchestration worker-stop --dispatch <dispatchId> --json
# After an accepted worker_done: reuse the same terminal for a follow-up Dispatch, or release it
# (archives inspectable output, then closes only that coordinator-owned agent terminal):
orca orchestration worker-release --dispatch <dispatchId> --json
# Keep a settled worker live for debugging when the user asked to retain it:
orca orchestration worker-retain --dispatch <dispatchId> --json
# retry placement is explicit — --retry-of does not inherit --on/worktree:
orca orchestration worker-start --task <taskId> --retry-of <dispatchId> --worktree current --agent codex --json
```

不要为了重读输出而把已完成的工作进程终端一直开着——在 `worker-release` 之后用 `worker-read`。当 release 返回 `release_pending` 或 `release_unknown` 时，不要用宽泛的 `terminal close` 代替；请按回执给出的恢复动作操作。

## 联邦工作进程（可选）

```
orca orchestration worker-start \
  --task <taskId> \
  --on windows \
  --worktree new-top-level \
  --repo <exact_remote_repo_selector> \
  --name remote-worker \
  --agent codex \
  --setup run \
  --json
orca orchestration send --to dispatch:<dispatchId> --subject "Follow-up" --body "…" --json
```

后续命令按 Dispatch ID 路由；不要重复 `--on`。

## 底层派发（自定义拓扑）

```
orca worktree create --name billing-audit --agent codex --json
orca terminal wait --terminal <workerHandle> --for tui-idle --timeout-ms 60000 --json
orca orchestration dispatch --task <taskId> --to <workerHandle> --inject --json
```

## 消息说明

- 默认的 `check` 是已绑定 Run 中最旧的未 ack Delivery（FIFO）。会重放直到 `--ack`。
- `--peek` / `--all` 不会消费邮件。
- 群组地址：`@all`、`@idle`、`@claude`、`@codex`、`@opencode`、`@gemini`、`@droid`、`@grok`、`@cursor`、`@worktree:<id>`——绝不用于 `worker_done` / 心跳。
- 在 PowerShell 中给群组地址加引号：`--to "@all"`。
- `send` 会唤醒收件人。若只想例行汇报进度、不发消息也不唤醒，活动中的工作进程可以用 `orca orchestration task-update --id <taskId> --note "..."`（最多 500 字符）。该说明会出现在工作进程视图中；较旧的运行时可能不支持。

```
orca orchestration send --to @all --subject "Heads up" --body "Pausing dispatches for a review." --json
orca orchestration send --to @idle --subject "Anyone free?" --json
orca orchestration send --to @codex --subject "Codex agents only" --json
```

等待处于活动状态时，CLI 每 15 秒向 stderr 输出小的 JSON 心跳行。stdout 仍是最终的命令结果。

## 工作进程约定

被派发的工作进程会收到一段前导说明，告诉它如何与协调者通信：

- 恰好发送一次 `worker_done`，即使失败也要发，并带上 `--outcome`。
- 在 `--body` 里写简短摘要：做了什么、发现了什么、还剩什么。
- 同时带上任务 ID 和 dispatch ID，使过期的重试无法完成错误的 dispatch。
- 当派发简报要求时，在长时间的活动工作中发送 `heartbeat` 消息。
- 阻塞性问题用 `orca orchestration ask`，而不是本地 TUI 提示。

```
orca orchestration ask \
  --to <coordinatorHandle> \
  --question "Should I update the shared component or only this page?" \
  --options "shared,page-only" \
  --timeout-ms 600000 \
  --json
```

使用 `--json` 时，`ask` 会打印单个 JSON 对象，工作进程可以把它通过管道交给 `jq -r .answer`。

## 决策门

工作进程向协调者提问时用 `ask`。当协调者已经建立任务 DAG、并希望阻塞某个任务直到某个决策被记录时，用显式的门：

```
orca orchestration gate-create \
  --task <taskId> \
  --question "Merge the shared button change into the task branch?" \
  --options '["yes","no"]' \
  --json

orca orchestration gate-resolve --id <gateId> --resolution "yes" --json
```

## 恢复

```
orca orchestration dispatch-show --task <taskId> --json
orca orchestration dispatch-show --task <taskId> --preamble --json
orca orchestration task-list --json
orca orchestration task-update --id <taskId> --status blocked --result '{"reason":"waiting on credentials"}' --json
```

只有当你确实要放弃编排状态时才重置：

```
orca orchestration reset --tasks --json
orca orchestration reset --messages --json
orca orchestration reset --all --json
```

`reset` 影响运行时全局的编排状态。除非那正是你想要的清理，否则不要在其他协调者活动时运行它。

## 选择正确的命令

对你正在观察的智能体发一条轻量提示，用 `orca terminal send`。

当工作进程必须回报 `worker_done`、通过协调者提问、并按任务 ID 被跟踪时，用 `orca orchestration worker-start`（或 `dispatch --inject`）。

当你想要持久的 Run 命名空间和受监督的多智能体循环时，用 `orca orchestration run-create` + 任务 + 工作进程——而不是已退役的 `orchestration run` 命令。

## 完整指南

命令参数会随应用演进。安装之后，智能体应当运行：

```
orca skills get orchestration --full
```
