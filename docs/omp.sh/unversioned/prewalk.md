---
source_url: https://omp.sh/docs/prewalk
source_hash: sha256:a356ba108d8babf0eea0ba2480bf5c7f83de911a563e165c16bdeb1d863cde42
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# Prewalk

> 让强模型规划任务并开局，然后把剩下的交给更快、更便宜的模型。

很多任务的难点都在开头：找到正确的文件、理解设计、定下方案。之后的编辑就都是常规操作了。Prewalk 正是在这一点上把任务切开。你当前的模型读代码、写一份待办清单，并完成第一次编辑。然后 omp 把会话切换到一个更快的模型，由它把清单走完。

交接每个任务只发生一次，且留在同一个会话里，所以更快的模型能看到规划者做过的一切。

Prewalk 不同于[计划模式](plan.md)（那里你在任何编辑之前批准计划），也不同于兜底（只在一个模型失败时才切换）。Prewalk 默认关闭。

## 在一个任务上试试

发送任务之前，运行：

```text
/prewalk
```

omp 用目标模型确认：

```text
Prewalk on: switching to openai/gpt-5-mini at the next edit/write (todo-gated).
```

现在发送你的提示词。当前模型规划并写出待办清单。在它第一次编辑文件时，omp 切换模型并告诉你：

```text
Prewalk: switched to openai/gpt-5-mini after first edit call.
```

目标默认是你的 `smol` 角色。要为这次交接另选目标，指定一个模型，或用 `@` 指定角色：

```text
/prewalk openai/gpt-5-mini
/prewalk @task
```

## 交接在什么时候发生

必须按顺序发生两件事：

1. 规划模型创建一份待办清单。omp 会催促它先做规划。
2. 规划模型完成第一次文件编辑或写入。

omp 在这一步结束时切换。读文件、搜索和运行命令都不会触发交接。

切换之后，prewalk 就用掉了。会话会留在目标模型上，直到你更改它或运行 `/prewalk restart`。

如果你在切换进行中自己挑了模型或思考级别，你的选择获胜，omp 会报告 **Prewalk: cancelled the switch …**。

## Prewalk 命令

| 命令 | 作用 |
|---|---|
| `/prewalk` | 布置一次从当前模型到 `prewalk.into` 的交接。 |
| `/prewalk <model-or-role>` | 改为布置到该目标的交接。 |
| `/prewalk restart` | 交接之后，回到规划模型（`prewalk.from`）并重新布置交接。下一个大任务之前用它。 |
| `/prewalk restart <from> <into>` | 同上，但为这一条命令指定规划模型和目标。 |
| `/prewalk off` | 取消待执行的交接。当前模型不变。 |

## 每个会话都使用 prewalk

在 `/settings`（**Model** 标签页）里打开 **Enable Prewalk**，或从 shell 设置：

```sh
omp config set prewalk.enabled true
```

此后每个新会话都一开始就布置好。想在一个模型上规划、在另一个上构建，在 `~/.omp/agent/config.yml` 里把两端都设好：

```yaml
prewalk:
  enabled: true
  from: "@slow"
  into: "@default"
```

`/new` 开始一个新的循环：omp 回到规划模型并重新布置交接。续接旧会话不会重新布置。

单次启动改用参数：

| 参数 | 作用 |
|---|---|
| `--prewalk` | 为本会话布置 prewalk。 |
| `--prewalk-into <model-or-role>` | 用该目标布置 prewalk。 |
| `--no-prewalk` | 不启用 prewalk 启动，即使 `prewalk.enabled` 是开着的。 |

## 让 omp 按任务决定

并非每个任务都适合 prewalk。一行的修改没有值得交接的规划阶段，而微妙的并发 bug 全程都需要强模型。用 `prewalk.auto` 时，omp 会判断你发送的每个新任务，只在任务合适时才布置交接。

| `prewalk.auto` | 作用 |
|---|---|
| `off`（默认） | 从不判断任务。 |
| `suggest` | 判断每个任务并显示结论。不做任何改动。 |
| `on` | 任务合适时，布置一次从当前模型到 `prewalk.autoTarget` 的交接。 |
| `escalate` | 任务合适时，先把任务移到 `prewalk.from` 去规划，再从那里交接。 |

先用 `suggest` 看看 omp 怎么判断你的提示词：

```text
Auto-prewalk: prewalk 0.84
Auto-prewalk: primary (prewalk 0.18)
Auto-prewalk: direct (prewalk 0.06)
Auto-prewalk: prewalk 0.55 (below threshold)
```

| 结论 | 含义 |
|---|---|
| `prewalk` | 难点在前，其余有界。很合适。 |
| `primary` | 全程需要强推理。留在当前模型。 |
| `direct` | 没什么可规划的：一个提问，或一个小而完整指定的编辑。 |

只有 `prewalk` 获胜且得分至少 0.70 时，omp 才布置交接。拿不准时它什么也不做，因为错误的交接比漏掉的交接代价更高。

自动交接属于某一个任务。你发送下一个任务时，omp 会回到该任务开始时用的模型并重新判断。如果你在交接后自己选了模型，会话就留在你放的位置。

`prewalk.autoTarget` 设置自动交接的去向，默认是你的 `smol` 角色。

> **注意：** 自动模式需要一个判定模型：一个专门返回带分数结论的模型，分配给 `judge` 角色。聊天模型放在那个角色里不算数。没有判定模型时，omp 不判断任何东西，也不显示任何东西。见[模型与角色](roles.md)。

## 把困难任务升级到更强的模型

用 `escalate` 时，你可以日常用快速模型工作，只在需要时为规划借一个更强的模型：

```yaml
prewalk:
  auto: escalate
  from: "anthropic/claude-opus-4-5"
  autoTarget: "@initial"
```

当任务合适时：

1. omp 在任务开始前切换到 `prewalk.from` 里的模型。
2. 那个模型规划并做第一次编辑。
3. omp 交接给 `prewalk.autoTarget`。特殊值 `@initial` 表示“该任务开始时用的模型和思考级别”，因此会话最终回到你的日常模型。

不合适任务全程留在你的日常模型上。

`@initial` 只在 `escalate` 下有效。在 `on` 下，omp 会警告一次，改为交接给你的 `smol` 角色。

## 在子代理里使用 prewalk

子代理有自己的 prewalk 开关，与会话的分开。打开 `/agents`，在某个智能体上按 `Enter`，把它的 prewalk 设为开、关或某个目标模型。只为通用的 `task` 智能体打开时，在 `/settings` 里启用 **Generic Task Prewalk**（`task.prewalk`）。见[子代理](subagents.md)。

## 设置

以下都在 `/settings` 的 **Model** 标签页，**Prewalk** 下。

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `prewalk.enabled` | `false` | 在每个新会话里布置 prewalk。 |
| `prewalk.into` | `@smol` | `/prewalk`、`--prewalk` 和 `prewalk.enabled` 交接到的模型或角色。 |
| `prewalk.from` | `@default` | 规划模型或角色。`/prewalk restart` 回到它，`escalate` 在它上面规划。 |
| `prewalk.auto` | `off` | 判断每个任务：`off`、`suggest`、`on` 或 `escalate`。 |
| `prewalk.autoTarget` | `@smol` | 自动交接的去向模型或角色。`@initial` 交回起始模型（仅 `escalate`）。 |

以 `@` 开头的值是角色，其他都是模型，例如 `openai/gpt-5-mini`。

## 限制

- **每个任务只有一次交接。** Prewalk 不会在一个任务内部来回切换。
- **你的选择优先。** 你用 `/prewalk`、`--prewalk` 或 `prewalk.enabled` 布置的交接绝不会被自动交接替换。`/prewalk off` 和 `--no-prewalk` 也会让自动模式在该会话里失效，直到 `/new`。
- **只判断你自己的任务。** 自动模式会跳过引导消息、“ok” 这类短回复、计划模式和子代理。
- **目标必须可用。** 如果目标模型没有可用的登录，omp 会警告并留在当前模型。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| **Prewalk not armed: …** | 目标没有解析到可用的模型。检查 `/model` 里的 `smol` 角色，或用 `/prewalk <model-or-role>` 指定目标。 |
| **Auto-prewalk not armed: target …** | `prewalk.autoTarget` 没有解析到可用的模型。修正该设置或它指向的角色。 |
| **Prewalk: target … already matches the active model and thinking level; nothing to switch.** | 规划模型和目标相同。先切到更强的模型，或换一个目标。 |
| **Prewalk: already armed for …, waiting for the first edit/write.** | 已有待执行的交接。发送你的任务，或运行 `/prewalk off` 取消。 |
| `prewalk.auto` 开着但从不报告任何东西 | `judge` 角色没有分配判定模型。 |
| 模型始终不切换 | 交接在等待先有待办清单、再有第一次编辑。只读取或回答问题的任务永远不会触发它。 |
| 续接的会话没有布置 prewalk | `prewalk.enabled` 只布置新会话。在续接的会话里运行 `/prewalk`。 |
| 下一个任务仍留在快速模型上 | 你自己布置的交接不会被撤销。运行 `/prewalk restart` 回到规划模型并布置下一次交接。 |

## 相关

- [模型与角色](roles.md)：设置 prewalk 用到的 `default`、`smol`、`slow` 和 `judge` 角色
- [计划模式](plan.md)：在任何编辑前审查并批准计划
- [速度、用量与成本](usage.md)：其他用速度换成本的方式
- [子代理](subagents.md)：在 `/agents` 里按智能体配置 prewalk
