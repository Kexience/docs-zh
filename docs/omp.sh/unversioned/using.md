---
source_url: https://omp.sh/docs/using
source_hash: sha256:69fc0364842db686dec0eda1ed15a6c63d5a52abb65459167f3beccf2d0143d5
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# 使用 omp

> 写提示词、跟踪工具活动、引导正在运行的轮次、提出侧问，并在交互式会话中始终掌控局面。

直接运行 `omp` 会打开交互式终端 UI。日常写代码就用它：用日常语言描述结果，看 omp 检查并编辑你的项目，随时介入，并在同一段对话里打磨结果。如果脚本或 CI 任务需要的是 omp 的输出而不是人在键盘前操作，见[无头模式与 CI](headless.md)。

在项目目录里启动，然后发送一个有边界的请求：

```sh
cd my-project
omp
```

```text
Find the refresh-token race, fix only the implementation and its focused tests, show me the diff, and run those tests. Do not commit.
```

按 `Enter`。普通任务不需要斜杠命令或特殊提示词格式。

## 一个完整任务，逐轮展开

1. **说清结果与边界。** 指出 bug 或功能、相关路径、什么必须保持不动，以及哪个检查应该通过。
2. **让 omp 调查。** 它会叙述进度，并把每次读取、搜索、shell 命令或编辑作为卡片显示在对话里。
3. **边工作边引导或回答。** 在轮次中途发纠正，回答提问对话框，或拒绝你不想要的行动。
4. **审查证据。** 展开工具卡片和 diff，或打开 `/git` 看完整的分栏 diff 视图。检查改动的文件、命令退出码和测试结果。
5. **打磨或提交。** 在同一会话里要求后续修复，或运行 `/commit` 只提交 omp 及其子代理做过的改动。

编辑会随 omp 工作实时落到你的工作区，除非你要求，否则不会提交。

## 看懂屏幕

交互界面分三个区域：

- **对话记录**：你的提示词、助手回复、思考块、通知、提问和工具卡片。新输出出现在底部。
- **输入框**：你输入下一条提示词的编辑器。自动补全菜单、附件标签、排队消息条和选择器都出现在它周围。
- **状态栏**：显示当前模型与思考级别、工作模式、目录、Git 状态、上下文用量、成本和会话名。终端较窄时会缩短或省略某些片段。

omp 行为异常时先看状态栏——比如 **Plan**、**Goal**、**Vibe** 或 **Loop** 是否处于激活状态。

默认情况下（`tui.screen: inline`），已定稿的输出会滚入终端的常规回滚区。把 `tui.screen` 改成 `fullscreen` 可以把输入框固定在底部，并在 omp 内部滚动：`PageUp`/`PageDown`、`Alt+PageUp`/`Alt+PageDown`（上一条/下一条提示词）、`Alt+/`（搜索）、`Ctrl+Home`/`Ctrl+End`。如果你在 [Tern](tern.md) 里运行，Tern 会提供自己的原生回滚、卡片和窗格。

## 编写、附加与提交

| 你想做的事 | 这样做 |
| --- | --- |
| 发送提示词 | 按 `Enter`。 |
| 插入换行 | 按 `Shift+Enter`、`Ctrl+J` 或 `Alt+Enter`（Windows Terminal 里优先用 `Alt+Enter`）。 |
| 附加项目文件 | 输入 `@` 做模糊搜索，然后选中一个路径。omp 会把 `@path` 提及自动读入该轮次。 |
| 标记模型用于委派 | 输入 `^` 加模型选择器（如 `^opus` 或 `^provider/id:high`），在要求 omp 委派工作时引用某个模型。 |
| 补全文件路径 | 输入路径的一部分，按 `Tab` 接受高亮匹配。 |
| 附加图片 | 用 `Ctrl+V` 粘贴（macOS 是 `Super+V`，Windows 是 `Alt+V`），拖入或粘贴图片路径，或提及 `@path/to/image.png`。 |
| 粘贴大段文本 | 正常粘贴会把大段文本折叠成带编号的标签；按 `Ctrl+Shift+V` / `Alt+Shift+V` 可粘贴为可编辑的原始文本。 |
| 接受幽灵文本预测 | 按 `Tab` 或 `Right`，把建议的下一条消息插入输入框但不发送。 |
| 在编辑器里改长草稿 | 按 `Ctrl+G` 打开 `$VISUAL`（或 `$EDITOR`），保存关闭后文本回到输入框。 |
| 搜索提示词历史 | 按 `Ctrl+R`。在某个匹配项上按 `Delete` 可把它从历史里删除。 |
| 找回被清掉的草稿 | 用 `Ctrl+C` 清空后按 `Up`（由 `composer.recallClearedDrafts` 控制，默认 `true`）。 |

你可以在一条提示词里混合自然语言、`@file` 提及、粘贴文本和图片。说清每个附件是干什么用的：

```text
Compare @src/auth/refresh.ts with @test/auth/refresh.test.ts. The attached screenshot is the production error. Fix the race without changing the token format, then run the focused test.
```

**图片。** 具备视觉能力的模型会直接收到附加图片。纯文本模型收到的是可复用的描述，omp 还可以通过 `read` 工具（`read path/to/image.png?q=...`）就图片回答具体问题。用 `images.questionRouting` 控制由哪个模型回答图片问题：`auto`（默认）依次使用你的 `vision` 角色、`default` 角色、当前模型，或任何可用的视觉模型；`active` 只允许当前模型回答图片问题，绝不把图片发给其他 provider。

**输入框预测与 Vim 模式。** 下一条消息的幽灵文本预测（`composer.predictions`）默认开启，每完成一轮会多发一次请求；如果想完全不发额外请求，在 `/settings` 的 **Interaction → Input** 里关掉。你还可以用 `tui.vimMode: true` 在输入框里启用模态 Vim 编辑。

## 工具活动与对话显示

工具卡片是你的提示词与最终答案之间的审计轨迹。

- 按 `Ctrl+O` 展开或折叠工具输出和完整 diff。
- 按 `Ctrl+Shift+O` 让 `display.toolActivity` 在三种模式间循环：
  - `detailed`（默认）：完整的工具卡片，含参数和输出预览。
  - `concise`：每次调用一行状态，显示时间、状态、工具和意图。
  - `hidden`：隐藏模型的工具调用与结果，只保留纯文本对话。
- 按 `Ctrl+T` 显示或隐藏思考块。这只改变显示，不改变推理力度。
- 按 `Alt+O` 用提示标签选取屏幕上的链接，连按两次打开全屏链接浏览器。运行 `/open` 可在浏览器里打开对话里最后一个链接。
- 运行 `/git` 查看仓库 diff 并暂存改动，或运行 `/hub`（`Alt+A`）观察实时子代理。

## 处理审批与提问

当你的审批策略要求确认时，omp 会在行动前暂停，并显示命令、路径或 diff 预览。

- 按 `Ctrl+Enter` 或 `Ctrl+Q` 批准，或用屏幕上的选择器选项批准/拒绝。
- 按 `Escape` 取消而不批准。
- 审批提示挂起时输入框仍可正常使用。

默认的 **Yolo** 模式不询问就直接执行普通的读取、编辑和 shell 命令。想切换到 **Always ask** 或 **Ask and remember**，见[工具审批](approvals.md)。

当 omp 在交互式表单里提出澄清问题时：

- 单选题用 `Up`/`Down` 加 `Enter`，多选题用 `Space` 切换选择后按 `Enter`。
- 选择 **Other** 输入自定义答案，或按 `n`（下拉框里是 `Alt+N`）给高亮选项附加备注。
- 用 `Tab`、`Shift+Tab` 或 `Left`/`Right` 在多个问题标签间移动。
- 按 `Alt+H` 临时隐藏或显示对话框，方便阅读它后面的对话。
- 按 `Escape` 取消，改为在输入框里说明你的约束。

## 引导、排队、暂停与停止

omp 工作时你可以继续输入。提交方式决定你的消息是改变当前轮次，还是等这一轮结束。

| 操作 | 默认按键或命令 | 什么时候用 |
| --- | --- | --- |
| 引导当前轮次 | `Enter` | 你想立刻纠正当前思路：“Keep the public signature.” |
| 排队跟进消息 | `Ctrl+Q`、`Ctrl+Enter` 或 `/queue <message>` | 你想让当前轮次先结束，再执行下一条指令。 |
| 把排队文本拉回输入框 | `Alt+Up` 或 `Shift+Up` | 你想编辑或取消一条排队消息。 |
| 打断当前轮次 | `Escape` | 你想停止当前回复、工具调用、重试或本地 `!`/`$` 命令。 |
| 暂停所有智能体 | `/pause` | 你想把主会话、子代理和 advisor 全部冻结，直到你恢复。 |
| 打断后继续 | 发送 `.` 或 `c` | 你停在了一个好的检查点，想让 omp 接着干。 |
| 重试失败的轮次 | `F5`、`Alt+R` 或 `/retry` | 某个 provider 或工具轮次失败，你想就地重跑。 |

默认情况下，排队的引导消息和跟进消息一次放行一条（`steeringMode: one-at-a-time`、`followUpMode: one-at-a-time`），并且引导会立即打断工具执行（`interruptMode: immediate`）。如果你希望运行中的工具调用先跑完再生效，把 `interruptMode` 改成 `wait`。

`Escape` 会看焦点：如果有选择器、自动补全菜单或对话框打开，第一次按下只会关掉那个界面，而不会打断轮次。它永远不会退出 omp。

## 提出侧问与开旁支

有时你想问个快问题，或者开一条不相关的工作线，而不想带偏主对话。

### 用 `/btw` 或 `?` 提侧问

在提示词前加 `/btw` 或单个 `?`，即可基于当前对话上下文提一个侧问。它运行时不往主记录里添噪音，即使主轮次正在流式输出也能用：

```text
? Why did we pick Postgres over SQLite for the queue earlier?
```

在 `/btw` 答案面板里：

- `c` 复制答案。
- `f` 在同一侧线里继续追问。
- `b` 把侧问答案分叉进主对话。
- 当 `btw.inject` 启用时（默认 `false`），`Alt+I` 把起草好的引导提示词注入主会话。
- `Escape` 关闭面板。

不带问题直接运行 `/btw`，可以浏览本会话的侧问历史。

### 用 `/tan` 开后台旁支

运行 `/tan <work>` 可以把旁支工作（比如刚发现的偶发失败测试）外派给一个完整的后台智能体，它会以当前对话为上下文，并自动生成智能体名称：

```text
/tan Investigate why test/retry.test.ts failed in the last run and fix it
```

旁支在后台工作时，你的主会话保持专注。打开 `/hub`（`Alt+A`）即可查看或与它交互。

## 切换模型、力度与一次性覆盖

在任务需要改变之前，沿用你的默认值。状态栏始终显示当前模型和力度。

| 控件 | 作用 |
| --- | --- |
| `/model` 或 `Alt+M` | 打开模型中心，查看或更新持久的角色分配。 |
| `/switch [model]` 或 `Alt+P` | 为本会话临时切换模型，不改动已保存的角色（接受 `provider/id`、模糊名称、`@role`、`:level`）。 |
| `Ctrl+P` / `Ctrl+Shift+P` | 按你配置的模型循环顺序向前或向后循环。 |
| `/effort [level]` 或 `Shift+Tab` | 为本会话设置或循环思考力度。 |
| `/modelpreset [save\|switch\|delete\|list] [name]` | 保存或应用一套命名的角色模型与思考级别组合。 |
| `/force <tool-name> [prompt]` | 把下一次模型调用钉在 `/tools` 里的某个激活工具上，然后恢复正常轮次。 |

`/force` 也接受 `/force:<tool-name> [prompt]`。不附带内联提示词时，它作用于你下一条发送的提示词。如果指定工具未激活——例如[计划模式](plan.md)里的写入工具——它会直接失败，而不是猜。

服务层级控制（`/fast`、`/ultrafast`、`/slow`）见[速度、用量与成本](usage.md)。持久的角色设置见[模型与角色](roles.md)。

## 自己运行本地命令

以下转义前缀会直接从输入框运行，不经过模型：

| 前缀 | 作用 |
| --- | --- |
| `! <command>` | 在你的 shell 里运行，把输出流式显示在对话里，并把输出纳入模型上下文。 |
| `!! <command>` | 运行并显示输出，但不加入模型上下文。 |
| `$ <code>` | 在会话共享的 Python 内核里运行 Python，并把输出纳入模型上下文（`$` 后必须有空格，这样 `$HOME` 仍被当作普通文本）。 |
| `$$ <code>` | 运行 Python 并显示输出，但不加入模型上下文。 |

成功的 `! cd <path>` 也会更新 omp 的工作目录。按 `Escape` 取消正在运行的转义命令。`!!` 和 `$$` 不把输出纳入模型上下文，但它们仍以你的用户权限在本地执行。

## 退出、重启与恢复

- **干净退出**：`/exit`、`/quit`、`/q` 或 `Ctrl+D`。`Ctrl+D` 会保存输入框里未发送的草稿，并在你续接时恢复。在全新的空会话里，直接输入 `exit`、`quit` 或 `q` 也能退出（`input.bareExitOnEmptySession`，默认 `true`）。
- **清空或双击退出**：`Ctrl+C` 清空输入框；半秒内再按一次即退出。
- **就地重启**：`/restart` 用相同的启动参数重启 omp，并续接当前会话及其运行中的子代理。
- **录屏**：`/record` 开始或停止录制为可回放文件，之后可用 `omp play` 播放。
- **稍后回来**：在同一个项目目录运行 `omp -c` 续接最近的会话，或运行 `omp -r` 打开会话选择器。

## 故障排查

| 症状 | 解决方式 |
| --- | --- |
| 按键在移动列表而不是输入文字 | 有选择器、自动补全菜单或对话框获得了焦点。按 `Escape` 关闭它。 |
| 排队消息内容不对 | 按 `Alt+Up` 或 `Shift+Up` 把它拉回输入框，编辑后重新提交。 |
| 工具输出或 diff 被截断 | 按 `Ctrl+O` 展开，或者当工具活动设为 `concise` 或 `hidden` 时按 `Ctrl+Shift+O`。 |
| 调整窗口大小或重连后终端显示错乱 | 按 `Alt+L` 重置并重绘显示。 |
| omp 只读文件却拒绝编辑 | 检查状态栏是否处于 **Plan** 模式或有待处理的审批提示。用 `/plan` 退出计划模式，或批准该操作。 |
| 回复在轮次中途失败 | 读错误卡片，然后按 `F5` 或 `Alt+R`（或运行 `/retry`）重试。 |
| 上下文用量接近 100% | 运行 `/compact` 或 `/handoff`。见[上下文与压缩](context.md)。 |
| 忘了某个快捷键 | 运行 `/hotkeys`，或查看[快捷键](keybindings.md)。 |

## 相关

- [计划模式](plan.md)：只读地探索改动，在编辑文件前批准计划。
- [目标与循环](goal.md)：让 omp 跨轮次自主推进一个目标或指标。
- [会话](sessions.md)：续接、命名、固定、移动、安排和共享会话。
- [快捷键](keybindings.md)：完整快捷键参考以及如何重新映射按键。
