---
source_url: https://omp.sh/docs/plan
source_hash: sha256:b1e430cf01a5455ad85b1843c3d2edf3f64b9c6f7790453168014852e002d4ef
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# 计划模式

> 在不修改文件的情况下探索改动，审查并批注计划，然后选择把它交给实现的方式。

计划模式把“决定做什么”和“改代码”分开。跨文件重构、陌生的代码库、有顺序约束的迁移，或者任何你想在落盘之前先审一遍的设计，都适合用它。规划期间，omp 只读地检查你的项目，并把一份 Markdown 计划写成会话产物；未批准就离开，你的工作区不会有任何变化。

如果只是一个很小的、显而易见的编辑，跳过计划模式，用普通轮次即可。如果你想让强模型做规划，然后自动交给更快的模型、不需要人工审查界面，那就改用 [Prewalk](prewalk.md)。

带着目标和约束启动计划模式：

```text
/plan Replace the in-memory job queue with Postgres. Preserve the public API, include a rollback path, and call out every migration step.
```

你也可以先运行裸 `/plan` 或按 `Alt+Shift+P` 进入计划模式，再输入请求。状态栏显示 **Plan**，若配置了 `plan` 模型角色，omp 会切换到它，下一轮做调查和起草而不是编辑。

## 从请求到可审查的计划

1. **描述结果与约束。** 说明不可妥协的行为、关键文件，以及你打算如何验证成功。
2. **让 omp 调查。** 它会读代码、运行只读检查，并起草一份结构化的 Markdown 计划。
3. **审查草稿。** 计划就绪后，omp 打开全屏的 **Plan Review** 界面。若 `completion.notify` 为 `on`（默认），omp 还会通知你计划已可审批。计划审查期间自动压缩会暂停，绝不打断你。
4. **批注、编辑或批准。** 针对具体章节或行添加评论来打磨计划，直接编辑 Markdown，或者批准它开始实现。

在计划模式里，随时可以用 `/plan-review` 重新打开最近的草稿。

## 审查并批准计划

你的批准选项决定有多少规划上下文被带进实现，但不会改变已批准的计划本身。

| 选项 | 会发生什么 | 什么时候用 |
| --- | --- | --- |
| **Approve and execute** | 退出计划模式，开一个新会话，只把已批准的计划交给执行模型。 | 计划本身已自足，你想给实现留最大的上下文空间。 |
| **Approve and compact context** | 退出计划模式，把规划讨论压缩成聚焦该计划的摘要，并在当前会话里实现。 | 部分探索细节有用，但完整对话记录太吵或太贵。 |
| **Approve and keep context** | 退出计划模式，带着完整的规划对话记录在当前会话里实现。会显示执行模型的大致上下文用量。 | 决策依赖讨论中的某些细微差别，而这些没写进计划文本。 |
| **Refine plan** | 把你的评论和批注发回去再做一轮规划。不执行任何操作。 | 思路、范围或顺序还需要再过一遍。 |
| **Save** | 询问文件路径，把当前计划（含审查中所做的编辑）写入磁盘，并保持 Plan Review 打开。 | 你想在决定下一步之前先在磁盘上留一份计划副本。 |

只有当对话已超过执行模型上下文窗口的 95% 时，**Approve and keep context** 才会被禁用；这时改选 **Approve and compact context** 或 **Approve and execute**。

批准后立即开始实现。如果会话还没有名字，omp 会用计划标题给它命名；你自己设过的名字会保留。

### 选择实现模型

当至少有两个已配置的角色模型可用时，Plan Review 会显示 **continue with** 模型选择器（初始为 `default`）。操作区获得焦点时按 `Left`/`Right`（或在 Tern 里点击模型菜单）即可挑选由哪个角色执行计划。如果只有一个角色能解析出来，选择器会隐藏，omp 恢复计划模式之前使用的模型。

## 在 Plan Review 里批注、评论与编辑

你可以直接针对计划给出精准反馈，而不必在聊天里总结行号。只要你添加了至少一条评论或批注，主操作就切换为 **Refine plan**，这样按 `Enter` 会把你的所有笔记一起发回去。

- **在普通终端里**：在目录侧栏里聚焦某个章节，或在计划正文里聚焦某一行，按 `a` 添加笔记，按 `e` 编辑已有笔记。
- **在 [Tern](tern.md) 里**：双击计划文档即可内联编辑 Markdown，或选中任意文本附加边栏评论。

| 控件 | 作用 |
| --- | --- |
| `Up`/`Down`、`Enter` | 在条目间移动并确认高亮选项。 |
| `Tab` / `Shift+Tab` | 在目录侧栏、计划正文和操作区之间移动焦点。 |
| `Left` / `Right` | 切换 **continue with** 执行模型（操作区聚焦时），或在目录与正文之间移动。 |
| `PageUp` / `PageDown`、`Shift+Up` / `Shift+Down` | 滚动浏览长计划。 |
| `a` | 在聚焦的章节或可见的计划行上添加批注。 |
| `e` | 编辑或删除已有批注（保存空笔记即删除）。 |
| `d` 或 `Delete` | 在目录侧栏里移除选中章节。 |
| `u` | 撤销最近一次章节删除或批注修改。 |
| `c` | 把当前计划复制到剪贴板。 |
| `Ctrl+G` | 用 `$VISUAL` 或 `$EDITOR` 打开计划（使用你的 `app.editor.external` 绑定）。 |
| `Escape` | 关闭 Plan Review，既不批准也不离开计划模式。 |

当计划至少有两个标题时才会出现目录侧栏（在 Tern 里显示边栏内联评论时会隐藏）。按 `Escape` 关闭再用 `/plan-review` 重新打开时，章节编辑、外部编辑器改动和批注都会保留。

如果你想用普通聊天消息而不是批注来打磨计划，按 `Escape` 关闭 Plan Review，在输入框里输入跟进内容：

```text
Keep the database schema, but revise the rollout so old and new workers can run together for one deploy.
```

## 暂停、恢复或离开

`/plan` 是一个有状态的开关：

1. 计划模式激活时，再运行一次 `/plan` 会暂停它。若已有草稿，omp 会要求确认。状态栏变为 **Plan paused**，普通工具和你之前的模型恢复，不执行任何操作。
2. 暂停期间，运行 `/plan <follow-up>` 会重新进入计划模式并立即提交这条跟进内容。
3. 暂停期间，再运行一次裸 `/plan` 会彻底关闭计划模式并清除暂停状态。

计划模式不能与[目标模式](goal.md)或 [Vibe 模式](vibe.md)同时运行。切换之前请先退出当前激活或暂停的模式。

## 配置规划模型与自动保存

计划模式默认启用，但启动时关闭。进入时会临时切换到你的 `modelRoles.plan` 模型（含其配置的思考级别），退出时恢复之前的模型，除非你在 Plan Review 里选了执行角色。

```yaml
plan:
  enabled: true
  defaultOnStartup: false
  autosave: true
  autosaveDir: .omp/plans

modelRoles:
  plan: anthropic/claude-opus-4-5:high
```

| 设置项 | 默认值 | 作用 |
| --- | --- | --- |
| `plan.enabled` | `true` | 启用 `/plan` 与计划模式。 |
| `plan.defaultOnStartup` | `false` | 每个新的交互式会话都以计划模式启动（续接的会话不受影响）。 |
| `plan.autosave` | `false` | 计划模式结束时自动把已批准的计划写入磁盘。 |
| `plan.autosaveDir` | 未设置（`<project>/.omp/plans/`） | 自动保存计划的目录。支持 `~`、绝对路径和项目相对路径。 |
| `modelRoles.plan` | 未设置 | 规划期间使用的模型与可选思考级别。未设置则沿用当前模型。 |
| `completion.notify` | `on` | 轮次结束或计划可审批时发送通知。 |

在 shell 里，`omp --plan <model-id>` 或 `PI_PLAN_MODEL=<model-id>` 可以为该次启动选择 `plan` 角色模型，而不进入计划模式。若要做没有审查界面的无头规划加执行，用 `omp --plan-yolo`（见[无头模式与 CI](headless.md)）。

## 限制与故障排查

> **注意：** 规划对 omp 是只读的，对你不是。你自己运行的本地 `!` shell 命令照样能修改文件。

| 症状 | 解决方式 |
| --- | --- |
| **Plan mode is disabled** | 在 `/settings` 或 `config.yml` 里设置 `plan.enabled: true`，然后运行 `/plan`。 |
| **Exit goal mode first** 或 **Exit vibe mode first** | 先结束或放弃冲突的模式。进入目标模式前，暂停中的计划也必须彻底清除。 |
| **No plan to review yet** | 等规划轮次产出草稿，再运行 `/plan-review`。 |
| **Approve and keep context** 呈灰色 | 对话用量已超过执行模型窗口的 95%。选择压缩执行或全新执行。 |
| 批准后压缩被取消 | 计划保持已批准状态但未开始执行。发一条消息，从已批准的计划继续。 |
| `Ctrl+G` 打不开编辑器 | 在环境里设置 `$VISUAL` 或 `$EDITOR`，或改用内联批注加聊天跟进。 |
| `plan.defaultOnStartup` 在 `-p` 或 JSON 模式下没生效 | 启动时进入计划模式仅限交互式，因为无头运行没有审查界面。无人值守的“先规划再执行”请用 `--plan-yolo`。 |

## 相关

- [使用 omp](using.md)：日常交互流程、引导与审批。
- [Prewalk](prewalk.md)：自动从规划模型交接给构建模型，无需暂停审查。
- [目标与循环](goal.md)：明确要造什么之后，做自主的多轮工作。
- [代码审查](review.md)：审查 diff、pull request 和计划。
