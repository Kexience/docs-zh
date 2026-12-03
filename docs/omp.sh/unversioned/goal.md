---
source_url: https://omp.sh/docs/goal
source_hash: sha256:d52e27f1fa2bb14688686b1c7fa11a87b7a6029edbbe09d1a964e6abd1258b03
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# 目标与循环

> 让 omp 跨多个轮次朝一个目标推进、按计划或条件重复一条提示词，或者对某个可度量的指标做爬山优化。

多数任务能在一轮或几轮往返里完成。当工作需要大量迭代——全仓库迁移、反复检查直到某条命令通过，或优化某个指标——就用 omp 的自主循环，而不是手工重新提示。

## 选择合适的自主循环

| 你想做的事 | 使用 | 它如何决定停止 |
| --- | --- | --- |
| 完成一个有多步、终点明确的工程目标 | `/goal` 或 `/guided-goal` | omp 验证完所有交付物并完成、撞到你的 token 预算，或你暂停/放弃它 |
| 把一条提示词按次数、按时长，或在某条 shell 命令通过前/通过期间重复 | `/loop` | 次数或时长用完、`--until`/`--while` 条件触发，或你再运行一次 `/loop` |
| 为某个 LLM 流程建立评测，并在留出测试用例上改进它 | `/ratchet` | 门禁报告进入平台期或完成，或你手动停止 |
| 针对可重复的 `./autoresearch.sh` 基准指标优化代码 | `/autoresearch` | 分段迭代上限（`max_iterations`）、`/autoresearch off`，或某一轮没有记录新的运行 |

如果你只想稍后发送一条提示词（例如等限流重置之后），用[会话](sessions.md)里的 `/schedule`。如果你想指挥一队并行的常驻工作进程，见 [Vibe 模式](vibe.md)。

## 目标模式（`/goal` 与 `/guided-goal`）

目标模式让 omp 一轮接一轮地朝会话里保存的持久目标推进。开头就说清交付物、验证检查和边界，然后加一个 token 预算作为护栏：

```text
/goal Migrate the importer to streaming. Update every caller and user-facing doc, keep error behavior unchanged, and finish only after importer tests and typecheck pass.
/goal budget 200000
```

你也可以在 shell 里用 `omp --goal "<objective>"` 以目标模式启动，或在会话里运行裸 `/goal` 打开多行编辑器。

如果终点还模糊，先用 `/guided-goal`：

```text
/guided-goal Make authentication safer before launch
```

`/guided-goal [rough objective]` 会在聊天里采访你，把你的回答变成具体目标，然后替你启动目标模式。

### 引导、查看与停止目标

目标激活时，omp 在每个有产出的轮次之后会短暂停顿，然后自动继续。在输入框里打字、附加图片或按 `Escape`，都会在下一轮开始前夺回控制权。你随时可以用普通消息引导它。

| 命令 | 作用 |
| --- | --- |
| `/goal` | 有目标时打开目标菜单，没有激活目标时打开目标编辑器。 |
| `/goal show` | 打印目标、状态、已用与剩余 token，以及活跃时长。 |
| `/goal pause` | 停止自动继续，保留目标与用量计数。 |
| `/goal resume` | 恢复暂停的目标，并安排下一次继续。 |
| `/goal budget <N>` | 设置一个正整数总 token 上限（保留已消耗的用量）。 |
| `/goal budget off` | 移除 token 上限（保留已消耗的用量）。 |
| `/goal set <objective>` | 启动一个目标，或用全新计数、无预算的目标替换当前目标。 |
| `/goal drop` | 确认后永久删除目标。没有 `/goal stop`。 |

目标轮次进行中按 `Escape` 会打断该轮，并把目标保存为 **paused**。运行 `/goal resume` 之前先检查未完成的编辑。暂停的目标必须先恢复才能改预算，或者先放弃才能换一个新目标。

### Token 预算与完成

> **警告：** token 预算是安全护栏，不是成功的定义。用量达到上限时，状态变为 `budget-limited`，omp 会发一个收尾轮次总结进度与剩余工作。绝不要把 `budget-limited`、收尾回复或错误当作完成。

目标模式默认没有 token 上限。在 `/goal budget <N>` 里，`N` 是该目标的**总**预算，不是加到剩余额度上的额外 token。计费统计输入、输出和缓存写入 token（缓存读取 token 不计），进行中的轮次可能越过确切数字才停止。要继续一个 `budget-limited` 的目标，用 `/goal budget <N>` 设置更高的总量，或用 `/goal budget off` 移除上限。

当 omp 验证完所有交付物并完成时，你会看到 **Goal mode completed**，自动继续停止。压缩会保留已激活的目标。从冷启动重新打开一个持久化会话时，之前激活的目标会被恢复为 **paused**，因此它绝不会无人值守地自行继续。

### 目标设置

| 设置项 | 默认值 | 作用 |
| --- | --- | --- |
| `goal.enabled` | `true` | 允许 `/goal` 与 `/guided-goal`。 |
| `goal.statusInFooter` | `true` | 在状态栏的目标指示器旁显示目标 token 用量。 |
| `goal.continuationModes` | `["interactive"]` | 允许在轮次之间自动继续的运行模式（`interactive`、`rpc`）。 |

目标模式不能与[计划模式](plan.md)或 [Vibe 模式](vibe.md)同时运行。

## 用 `/loop` 重复提示词

循环模式记住一条提示词，并在每一轮后重新提交它。适合重复处理队列，或反复修复失败直到某个检查通过。

```text
/loop 5 Fix the next failing migration test
/loop 30m Process the next item in TODO.md
/loop --until 'bun test src/auth' Fix the remaining auth test failures
/loop --while 'grep -q TODO src/api.ts' Resolve the next TODO in src/api.ts
```

支持的形式：

- `/loop`：启用无限循环；你发送的下一条普通提示词成为被重复的提示词。
- `/loop <prompt>`：立即用 `<prompt>` 启动无限循环。
- `/loop <count> [prompt]`：在第一轮**之后**自动重新提交 `<count>` 次。
- `/loop <duration> [prompt]`：到达墙钟截止时间后停止重新提交（`s`、`m`、`h`、复数形式、`1h30m`、`10 minutes`）。
- `/loop --until '<cmd>' [prompt]` / `/loop --while '<cmd>' [prompt]`：用某条 shell 命令的退出状态来把守每次重放。

### `--until` 与 `--while` 如何判断

只看退出码（忽略 stdout）：

- 退出 `0`：条件为真——`--until` 认为满足并停止循环；`--while` 运行下一次迭代。
- 退出 `1`：条件为假——`--until` 运行下一次迭代；`--while` 干净地停止循环。
- 其他任何退出码（如 `2` 或 `127`）或超时：omp 认为条件命令本身坏了，关闭循环并报告错误，而不是假装工作成功。

条件命令在隔离的 shell 会话里运行，因此检查里的 `cd` 不会移动你会话的工作目录。

### 引导与停止循环

- 在轮次**进行中**按 `Escape` 会中止该轮；循环保持启用。
- 在轮次**之间**按 `Escape` 会暂停循环并丢弃已捕获的提示词；你下一条普通提示词会成为新的循环提示词。
- 再运行一次 `/loop` 会彻底关闭循环。

| 设置项 | 默认值 | 作用 |
| --- | --- | --- |
| `loop.mode` | `prompt` | 迭代之间的行为：`prompt` 在同一对话里继续，`compact` 先压缩，`reset` 开一个全新会话。 |
| `loop.conditionTimeoutMs` | `30000` | 等待 `--until`/`--while` 的最长毫秒数，超时则判定条件失败（`0` 表示无限等待）。 |

若两者同时激活，`/loop` 优先于目标模式的自动继续。`loop.mode: reset` 不能在 Vibe 模式里使用。

## 用 `/ratchet` 对 LLM 流程做爬山优化

`/ratchet` 为代码库里的某个 LLM 流程建立（或复用）一套评测，然后无人值守地对它做爬山优化，只保留能在留出测试上提升分数的改动：

```text
/ratchet Improve JSON extraction accuracy in src/extract.ts
```

一次 ratchet 运行的流程：

1. omp 读你的代码，发送一份澄清表单，涵盖流程、输入来源、目标、可编辑路径和停止规则。
2. 你显式批准三个检查点：输入、评分器和计划。
3. omp 在批准路径内每轮只做一个改动，允许分析器只看训练用例，而门禁评估留出测试用例。没有在留出用例上取胜的改动被拒绝。
4. 当门禁报告进入平台期或完成，或你用 `Escape` 打断时，循环停止。

`/ratchet` 需要 `eval` 和 `task` 工具处于激活状态。建立并批准一个新的 ratchet 流程需要交互式会话；无头会话只能继续一个审批已经有效的流程。

## 用 `/autoresearch` 优化基准指标

`/autoresearch` 把会话变成由基准驱动的优化循环。omp 写一个 `./autoresearch.sh` 脚本，它退出 `0` 并打印 `METRIC <name>=<value>`；omp 运行它、记录指标、编辑代码，然后重复。

```text
/autoresearch Reduce p95 query latency in src/search.ts
```

| 命令或按键 | 作用 |
| --- | --- |
| `/autoresearch <goal>` | 以 `<goal>` 进入 autoresearch 模式并开始搭建测试框架。 |
| `/autoresearch` | 若已激活则关闭 autoresearch；否则重新进入并续接当前分支上的实验。 |
| `/autoresearch off` | 停止 autoresearch 模式，保留已保存的运行与历史。 |
| `/autoresearch clear [--keep-tree\|--reset-tree]` | 关闭实验，删除框架文件（`autoresearch.sh` 等），并把工作区重置到基线，除非传入 `--keep-tree`。 |
| `Ctrl+X` / `Ctrl+Shift+X` | 切换 autoresearch 仪表板小部件并打开其浮层。 |

在 Git 仓库里，`/autoresearch` 会创建并检出 `autoresearch/<goal>-<date>` 分支（除非你已经在 `autoresearch/*` 分支上）。它会拒绝脏工作区，或没有 `.git/` 的纯 Jujutsu 工作区。在 `autoresearch/*` 分支上，被保留的运行会自动提交，被丢弃或崩溃的运行会把工作区重置到 `HEAD`。

发送任何提示词都会暂停该轮的循环，但不会关闭 autoresearch；下一次记录实验时会恢复它。要永久停止，运行 `/autoresearch off`。

> **警告：** `/autoresearch` 没有内置的 token、成本或墙钟预算，其分段迭代上限默认无限。在 `autoresearch/*` 分支上，被丢弃的运行会还原已跟踪的改动和未跟踪但未忽略的文件（`git reset --hard` 与 `git clean`）。

## 自主循环不会改变什么

- **审批与安全规则照旧生效。** 这些模式都不会绕过[工具审批](approvals.md)或受限目录。
- **不会自动提交（`/autoresearch` 除外）。** 除非你的提示词要求提交，`/goal`、`/loop` 和 `/ratchet` 都把改动留在工作区。
- **不能替代人工审查。** 交付之前，你自己检查 diff，并运行发布或生产检查。
- **`/loop` 不会自行判断质量。** 没有 `--until` 或 `--while` 时，它只是把你的提示词重新提交到次数或计时结束。

## 故障排查

| 症状 | 解决方式 |
| --- | --- |
| 按 `Escape` 或重开 omp 后目标显示 **paused** | 检查未完成的改动，然后运行 `/goal resume`。 |
| 目标显示 **budget-limited** | 运行 `/goal show`，然后用 `/goal budget <N>` 提高总上限，或运行 `/goal budget off`。 |
| 激活的目标停止了自动继续 | 清掉输入框里未发送的草稿或图片，或发一条普通消息以恢复。 |
| 循环还在重复，但状态徽标不见了 | Plan、Prewalk、Goal 和 Vibe 在模式片段里优先显示。在自动补全里输入 `/loop` 查看状态，或运行 `/loop` 停止它。 |
| `/loop --until` 立刻带错误停止 | `0` 和 `1` 之外的退出码（或超时）会按坏检查中止循环。先在 shell 里测一下该命令，或调高 `loop.conditionTimeoutMs`。 |
| `/ratchet` 提示缺必需工具 | 为会话启用 `eval` 和 `task` 工具，再运行 `/ratchet`。 |
| `/autoresearch` 拒绝启动 | 先提交或 stash 未提交的改动；autoresearch 需要干净的 Git 工作区才能创建 `autoresearch/*` 分支。 |

## 相关

- [计划模式](plan.md)：在自主实现之前审查并批准方案。
- [使用 omp](using.md)：引导、排队和打断进行中的轮次。
- [Vibe 模式](vibe.md)：指挥一队并行的常驻工作会话。
- [工具审批](approvals.md)：控制循环时 omp 能自行运行什么。
