---
source_url: https://omp.sh/docs/memory
source_hash: sha256:9ca789b1ff7ffce48aac33ea6f750220a1eb4489e321a333f664fec3fae860a1
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# 记忆

> 打开记忆，让 omp 把决策、约定和偏好从一个会话带到下一个。

记忆让 omp 跨会话记住东西：这个仓库怎么构建、你上周决定了什么、你希望怎样做审查。没有它，每个新会话都只从你的[上下文文件](context-files.md)开始，别无其他。

记忆默认关闭。它与相邻功能的不同之处在于谁写入、能持续多久：

| 功能 | 谁写入 | 持续多久 |
| --- | --- | --- |
| [上下文文件](context-files.md) | 你 | 直到你修改它们 |
| [压缩](context.md) | omp，用来缩短一个长会话 | 那个会话 |
| 记忆 | omp，从你过去的会话中 | 跨会话 |

## 打开记忆

挑一个后端。后端即 omp 用来记忆的存储和方法。

```sh
omp config set memory.backend sharpshooter
```

你也可以在 `/settings` 的 **Memory** 标签页里选择。要让某个后端只作用于一个仓库，把同一个键写进该仓库的 `.omp/config.yml`。见[设置](settings.md)。

然后照常工作。在之后的会话里运行 `/memory`，看看 omp 现在会往每个新会话里带什么。

## 选择后端

| 你想要 | 使用 | 存储位置 |
| --- | --- | --- |
| 一份简短、可读的项目决策记录 | `sharpshooter` | 你机器上的文件，按项目分 |
| 可搜索、可补充、可纠正、可逐条遗忘的记忆 | `mnemopi` | 你机器上的数据库 |
| 无需你费力就生成的过去会话摘要 | `local` | 你机器上的文件，按项目分 |
| 放在服务器上、跨机器或与团队共享的记忆 | `hindsight` | 你的 Hindsight 服务器 |
| 不要记忆 | `off`（默认） | 无 |

同时只有一个后端生效。切换后端不会在它们之间搬运记忆，关闭某个后端也不会删除它存过的内容。

### Sharpshooter

Sharpshooter 为每个项目保留三个短文件：架构决策、产品决策和风格决策。它读取你输入的提示词，把其中持久的选择记录下来：一个决策、一条约束、一个被你否掉的方案、一次纠正。每隔几分钟它把新笔记折叠进这三个文件。该项目里的新会话会带着这些文件启动。

它适合那种重要知识是“你决定了什么”、而不是“每个会话发生了什么”的项目。它不需要服务器。

| 设置项 | 默认值 | 作用 |
| --- | --- | --- |
| `sharpshooter.model` | 未设置 | 提取并合并决策的模型。未设置时用 `smol` [角色](roles.md)。 |
| `sharpshooter.minPromptLength` | `16` | 短于这么多字符的提示词不被检查。调低它可以捕捉 “option 2” 这类短回答。 |
| `sharpshooter.intervalMinutes` | `5` | 合并进文件的最短间隔。 |

`/memory queue` 列出等待合并的笔记。`/memory sync` 立刻合并它们。

### Mnemopi

Mnemopi 是存在本地数据库里的可搜索记忆。会话开始时，omp 会回忆与你第一条提示词相符的记忆。你工作时，它在后台保存已完成的轮次。你也可以用日常语言告诉 omp 该记住什么、该忘掉什么。

默认每个项目有自己的记忆。`mnemopi.scoping` 可以改变这一点：

| 取值 | 行为 |
| --- | --- |
| `per-project`（默认） | 每个项目文件夹有自己的记忆，什么都不共享。 |
| `per-project-tagged` | omp 写入项目记忆，并从项目记忆和共享的全局记忆两边回忆。 |
| `global` | 所有项目共用一份记忆。 |

Mnemopi 运行一个本地嵌入模型来按语义搜索。它还会用 `memory` 角色里的模型来提取事实，因此会话文本会发到该模型的 provider。把 `mnemopi.llmMode` 设为 `none` 可以跳过这一步。

### Local

本地后端在 omp 启动时于后台读取你过去的会话，提取值得保留的内容，并为该项目写一份摘要。该项目里的下一个会话会带着摘要启动。

它是批量摘要，不是可搜索的存储。你无法让它记住或忘掉某一条事实。它用你的常规模型读取过去的会话，因此这些文本会再次发到你的模型 provider。

一个会话需要先沉淀一段时间，本地后端才会读取它，所以今天工作产生的记忆会出现在之后的会话里，而不是立刻出现。

### Hindsight

Hindsight 把记忆存在你运行或有权访问的 [Hindsight](https://hindsight.vectorize.io/) 服务器上。服务器把记忆分组到 bank 里。

```yaml
memory:
  backend: hindsight
hindsight:
  apiUrl: http://localhost:8888
```

当服务器需要令牌时，设置 `hindsight.apiToken` 或 `HINDSIGHT_API_TOKEN` 环境变量。

omp 在会话第一轮回忆记忆，并每隔几轮把已完成的对话轮次发给服务器。你的提示词和 omp 的回复会离开你的机器前往该服务器。

| 设置项 | 默认值 | 作用 |
| --- | --- | --- |
| `hindsight.apiUrl` | `http://localhost:8888` | 服务器地址。 |
| `hindsight.apiToken` | 未设置 | 服务器需要令牌时使用。`HINDSIGHT_API_TOKEN` 也可设置它。 |
| `hindsight.scoping` | `per-project-tagged` | `per-project-tagged` 共用一个 bank 并给每个项目的记忆打标签。`per-project` 让每个项目有自己的 bank。`global` 用一个 bank 且不区分项目。 |
| `hindsight.autoRecall` | `true` | 在第一轮回忆记忆。 |
| `hindsight.autoRetain` | `true` | 把已完成的轮次发给服务器。 |

Hindsight 还维护心智模型（mental model），即服务器维护的固定摘要，例如关于你的偏好。用 `/memory mm` 管理它们：

| 命令 | 效果 |
| --- | --- |
| `/memory mm list` | 列出心智模型 |
| `/memory mm show <id>` | 显示一个 |
| `/memory mm refresh [id]` | 刷新一个，或刷新所有自动刷新的 |
| `/memory mm history <id>` | 显示某个模型的变化历程 |
| `/memory mm seed` | 创建缺失的内置心智模型 |
| `/memory mm delete <id>` | 从服务器删除一个 |
| `/memory mm reload` | 把心智模型重新加载进本会话 |

## 告诉 omp 要记住什么

使用 `mnemopi` 或 `hindsight` 时，用普通提示词即可：

```text
Remember that this repository uses pnpm and Node 22.
```

```text
Before changing authentication, recall why we rejected session cookies.
```

```text
What have you learned about how I review pull requests?
```

使用 `sharpshooter` 时，在提示词里陈述决策，omp 会无需询问就记录下来：

```text
We will not add an ORM. Keep all queries in plain SQL under db/queries.
```

`local` 后端无法按需保存单条事实，它从已完成的会话中学习。

记忆是背景知识，不是指令。当记忆与你当前的提示词或眼前的代码冲突时，omp 以提示词和代码为准。

## 查看 omp 记住了什么

| 命令 | 显示 |
| --- | --- |
| `/memory` 或 `/memory view` | omp 加入本会话的记忆 |
| `/memory stats` | 当前后端的统计信息（若有） |
| `/memory diagnose` | 当前后端的诊断信息（若有） |
| `/memory queue` | 等待合并的笔记（仅 `sharpshooter`） |

如果 `/memory` 回答 **Memory payload is empty (memory backend off, disabled, or no memory available).**，说明后端已关闭，或者这个项目还没有任何记忆。

## 立刻更新记忆

`/memory sync` 立刻运行当前后端的维护工作。`/memory enqueue` 做同样的事；`/memory rebuild` 是它的另一个名字。

| 后端 | 作用 |
| --- | --- |
| `sharpshooter` | 立刻把等待中的笔记合并进决策文件。 |
| `mnemopi` | 保存当前会话并整理已存记忆。 |
| `hindsight` | 发送仍待处理的内容，包括当前会话。 |
| `local` | 把项目标记为需要新摘要。摘要会在 omp 下次启动时构建。 |

## 遗忘记忆

要忘掉某件事，直接要求即可。这对 `mnemopi` 有效：

```text
Forget the memory that says releases happen on Fridays. That policy was retired.
```

当描述可能匹配多条记忆时，先让 omp 列出候选。

要忘掉当前后端为当前项目保存的全部内容，运行：

```text
/memory clear
```

> **警告：** `/memory clear` 立即删除且不询问确认。`/memory reset` 是同一个命令。

| 后端 | `/memory clear` 移除什么 |
| --- | --- |
| `sharpshooter` | 项目的决策文件和等待中的笔记 |
| `mnemopi` | 当前作用域内已存的记忆 |
| `local` | 项目的摘要和已保存的经验 |
| `hindsight` | 只删本会话的本地副本。服务器上的记忆会保留，请在 Hindsight 服务器上删除。 |

清除记忆绝不会删除你的会话历史。某个会话已经回忆过的记忆也仍留在该会话的对话记录里。

## 限制

- 记忆不能替代上下文文件。omp 必须始终遵守的规则请放进[上下文文件](context-files.md)。
- 记忆可能过期。被记住的决策可能在保存之后已经改变。
- 子代理使用主会话的记忆，不会构建自己的记忆。
- omp 在存储记忆前会过滤常见的密钥模式，但不要让它记住密钥。
- 当别的程序通过 RPC 或 ACP 运行 omp 时，记忆默认关闭，除非那个程序把它打开。

## 故障排查

| 症状 | 解决方式 |
| --- | --- |
| **Memory backend is off — there is nothing to show.** | 设置 `memory.backend`。 |
| **Memory queue is not available for the local backend.** | 只有 `sharpshooter` 有队列。消息里会写出你当前的后端。 |
| **Hindsight backend is not active for this session.** | `/memory mm` 需要 `memory.backend: hindsight`。 |
| Sharpshooter 没有记录短回答 | 调低 `sharpshooter.minPromptLength`。 |
| 工作一天后本地后端仍无内容 | 它只在会话闲置若干小时后才读取，并在启动时构建摘要。稍后开一个新会话。 |
| omp 一直使用过时的事实 | 让它遗忘或纠正该记忆（`mnemopi`），或运行 `/memory clear`。 |

## 相关

- [上下文文件](context-files.md)：你自己写的指令
- [上下文与压缩](context.md)：让一个长会话保持在上下文窗口内
- [技能](skills.md)：可复用的操作手册，包括 omp 自己学到的
- [哪些数据会离开你的机器](privacy.md)：会话文本去往何处
