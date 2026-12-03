---
source_url: https://omp.sh/docs/subagent-authoring
source_hash: sha256:15bab9d25c19e7e7cb3a191ee94abbfd833de9d9554dbe4af513704393c82070
translated_at: 2026-12-03T10:56:24+08:00
translation_version: 1
---

# 编写子代理

> 用一个 Markdown 文件定义命名专家，给它需要的工具和模型，让 omp 按名字委派给它。

子代理定义是一个 Markdown 文件：frontmatter 命名智能体并设置其工具和模型，正文成为它的系统提示词。当你总是委派同一类工作时就写一个，例如审查 API 改动或检查迁移。

定义给工作一个名字、固定指令和固定的一组工具。如果指令应该由主会话自己遵守，请改为写一份[技能](skills.md)。委派如何工作以及如何观察运行中的智能体，见[子代理](subagents.md)。

## 创建第一个智能体

把下面内容存为项目里的 `.omp/agents/api-reviewer.md`：

```md
---
name: api-reviewer
description: Review API changes for compatibility, missing tests, and contract drift.
tools: read, grep, glob
---

Review the assigned API change.

Check exported types, HTTP behavior, tests, and documented contracts.
Report only concrete findings with file and line references. Do not edit files.
```

然后按名字要求它：

> Use the api-reviewer subagent to review the current branch.

omp 在每次委派之前都会重新读取智能体文件。添加或编辑一个之后不需要重启。

要确认 omp 找到了该文件，运行 `/agents`。在那里按 `Ctrl+R` 重新加载列表，按 `Space` 启用或禁用选中的智能体。

## 选择放在哪里

| 作用域 | 位置 | 用于 |
|---|---|---|
| 项目 | `.omp/agents/<name>.md` | 属于该仓库并随它走的智能体。 |
| 用户 | `~/.omp/agent/agents/<name>.md` | 你自己的智能体，在每个项目里都有。 |
| 插件 | 插件内的 `agents/<name>.md` | 你分发的智能体。见[编写扩展](extension-authoring.md#把扩展打包成插件)。 |

使用命名 profile 时，用户文件夹是 `~/.omp/profiles/<name>/agent/agents/`。项目文件夹方面，omp 用当前目录处或之上的最近那个 `.omp/agents` 目录。

两个定义同名时，按这个顺序第一个获胜：

1. 项目
2. 用户
3. 扩展包，然后是市场插件
4. 随 omp 分发的智能体

名字区分大小写。与内置智能体同名的项目或用户智能体会替换它。

omp 不读取 `.claude/agents` 或 `.codex/agents`。它们的文件格式不同。

## Frontmatter 字段

只有 `name` 和 `description` 必需。键可以写成 kebab-case 或 camelCase。

| 字段 | 默认值 | 作用 |
|---|---|---|
| `name` | 必需 | 你和模型用来挑选智能体的名字。`main` 和 `sub` 保留。 |
| `description` | 必需 | 何时使用该智能体。主模型读它来决定是否委派。 |
| `tools` | omp 的默认工具 | 该智能体可用的内置工具，逗号分隔字符串或列表。 |
| `model` | 父会话的模型 | 一个模型，或依次尝试的多个。像 `"@smol"` 这样的值指向[模型角色](roles.md)。 |
| `thinking-level` | 模型自身的设置 | `off`、`auto`、`minimal`、`low`、`medium`、`high`、`xhigh` 或 `max`。 |
| `spawns` | 无 | 该智能体可以委派给的智能体：名字，或 `*` 表示任意。 |
| `autoload-skills` | 无 | 在第一条提示词之前加载的[技能](skills.md)名。未知名字被忽略。 |
| `blocking` | `false` | 为 `true` 时，即使委派在后台运行，父会话也等这个智能体。 |
| `output` | 无 | 结构化结果的 schema。需要 `structured: true` 或 `task.structured` 设置。 |
| `structured` | `false` | 为 `true` 时智能体返回按 `output` 校验的结果。 |
| `read-summarize` | 继承 | 为 `false` 时 `read` 工具逐字返回文件，而不是结构摘要。 |
| `prewalk` | 关 | `true` 从该智能体的模型开始，并在第一次编辑时交接给更便宜的模型。字符串指定目标。见 [Prewalk](prewalk.md)。 |
| `advisor` | 关 | `true` 让该智能体配 `advisor` 角色里的模型。字符串指定模型。见 [Advisor](advisor.md)。 |

## 写指令

Markdown 正文是智能体的系统提示词。让它围绕角色，把变化的工作放进你的请求里。“Review API compatibility” 属于文件，“Review the pagination change on this branch” 属于提示词。

说明这些：

- 智能体负责什么，以及它绝不能做什么。
- 要遵循的检查或步骤。
- 它的答案必须包含什么，例如文件和行号引用。
- 它是否可以编辑文件。

为“决定何时委派”的那个模型写 `description`。“Review database migrations for unsafe locks and missing rollbacks” 有效，“A helpful database expert” 无效。

## 给它合适的工具

`tools` 是内置工具的允许清单。从能完成任务的最小集合开始：

| 智能体需要 | 给它 |
|---|---|
| 读取和搜索代码 | `read`、`grep`、`glob`、`find` |
| 按符号导航 | 加 `lsp` 或 `ast_grep` |
| 修改文件 | 加 `edit` 和 `write` |
| 运行命令 | 加 `bash`。shell 也能改文件。 |
| 上网查东西 | 加 `web_search` |
| 继续委派 | 设置 `spawns` |

要注意：

- 省略 `tools`，智能体拿到 omp 的默认工具。那只适合通用工作进程，不适合审查者。
- `tools: []` 不给智能体任何内置工具。
- 来自 MCP 服务器和扩展的工具会加在这个列表之上。
- 你不用列出智能体用来回传结构化结果的工具，omp 会加上。

确切工具名见[内置工具](tools.md)。

## 选择模型

把 `model` 指向一个角色，并在设置里映射该角色。换模型时智能体文件保持不变：

```md
---
name: api-reviewer
description: Review API changes for compatibility, missing tests, and contract drift.
tools: read, grep, glob
model: "@review"
thinking-level: high
---
```

```yaml
modelRoles:
  review: openai/gpt-5.4:high
```

`model` 也接受 `openai/gpt-5-mini` 这样的具体模型，或一个列表。omp 按顺序尝试条目，用第一个可用的。

你可以在不改文件的情况下覆盖智能体的模型。在 `/agents` 里选中该智能体并设置它的模型、prewalk 或 advisor。这些选择保存在 `task.agentModelOverrides`、`task.agentPrewalk` 和 `task.agentAdvisor` 里，并优先于 frontmatter。

## 让智能体委派

智能体只有在 `spawns` 点名时才能启动其他智能体：

```md
---
name: release-lead
description: Coordinate a release check across reviewers.
spawns: api-reviewer, scout
---
```

`spawns: "*"` 允许任何智能体。委派能有多深由设置决定：

| 设置项 | 默认值 | 作用 |
|---|---|---|
| `task.maxRecursionDepth` | `1` | 允许的子代理代际数。`1` 让主会话可以委派，但其子代理不能。`0` 关闭子代理。`-1` 不限。 |
| `task.disabledAgents` | 无 | omp 拒绝启动的智能体名。 |

默认深度下，智能体的 `spawns` 没有效果。把 `task.maxRecursionDepth` 调到 `2` 才能让你的智能体委派。

## 返回结构化结果

当脚本或另一个智能体要消费答案时，给智能体一个 `output` schema：

```md
---
name: api-reviewer
description: Review API changes for compatibility, missing tests, and contract drift.
tools: read, grep, glob
structured: true
output:
  properties:
    verdict:
      enum: [compatible, breaking]
    summary:
      type: string
  optionalProperties:
    findings:
      elements:
        properties:
          file_path:
            type: string
          body:
            type: string
---
```

该智能体随后返回一个由 omp 按 schema 校验的对象，而不是散文消息。没有 `structured: true` 时，schema 只在 `task.structured` 设置开启时生效。

## 从内置智能体起步

omp 自带 `task`、`sonic`、`scout`、`reviewer` 和 `security-reviewer`。想把它们的定义复制到磁盘作为起点：

```sh
omp agents unpack            # into ~/.omp/agent/agents
omp agents unpack --project  # into .omp/agents
```

加 `--force` 覆盖已存在的文件。删掉你不改的副本。你保留的每一个都会替换同名的内置智能体，并停止接收更新。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| `/agents` 里缺少该智能体 | 按 `Ctrl+R`。检查文件以 `.md` 结尾、直接位于 `agents` 文件夹，且同时有 `name` 和 `description`。frontmatter 损坏的文件会被跳过。 |
| **Unknown agent "name". Available: ...** | 名字不完全匹配。名字区分大小写。 |
| 运行了错误的定义 | `/agents` 显示哪个文件获胜。在项目或用户文件夹里找同名的 `name`。 |
| omp 不自行挑中该智能体 | 按名字要求它，并让 `description` 说明它的独特之处。检查它在 `/agents` 里已启用。 |
| 模型无法解析 | 检查 `model` 里的模型或角色已配置并登录。列出多个模型以便兜底。 |
| 智能体不能用某个工具 | 把工具的确切名字加到 `tools`。 |
| 智能体无法委派 | 设置 `spawns`，并把 `task.maxRecursionDepth` 调到 `1` 以上。 |
| 插件的智能体没出现 | 运行 `/reload-plugins`。 |

## 相关

- [子代理](subagents.md)：委派工作并观察智能体运行。
- [模型与角色](roles.md)：定义 `model` 指向的角色。
- [技能](skills.md)：智能体可用 `autoload-skills` 加载的指令。
- [内置工具](tools.md)：可以放进 `tools` 的名字。
