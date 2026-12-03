---
source_url: https://omp.sh/docs/context-files
source_hash: sha256:b2f6ea524a854315ddbb2e385cc85865de9911c76d79fa672b9fa109db2ce12a
translated_at: 2026-12-03T10:51:55+08:00
translation_version: 1
---

# 上下文文件

> 把项目规则在 AGENTS.md 里写一次，让 omp 在每个会话里照做。

上下文文件是一份写着固定指令的 Markdown 文件。omp 在会话开始时找到它，并在每次请求时随附发给模型，这样你不必在每个提示词里重复构建命令或约定。

把几乎每个任务都适用的内容放进上下文文件。只偶尔重要的流程，请改为写一份[技能](skills.md)：模型只在任务需要时才加载技能。

## 写第一份上下文文件

把 `AGENTS.md` 放在仓库根目录：

```md
# Project instructions

## Build and test
- Install dependencies with `bun install`.
- Run tests with `bun test`. Run one file with `bun test path/to/file.test.ts`.

## Conventions
- Never edit files under `src/generated/`.
- Public API changes need a changelog entry.
```

在仓库内任何地方启动 omp。文件已经在上下文里；你不需要让 omp 去读它。

想先要一份草稿，运行 `/init`。omp 会探索代码库并写一份供你编辑的 `AGENTS.md`。

让文件简短而具体。每一行都会在每次请求中发送，含糊的建议会挤掉真正重要的规则。

## omp 在哪里找

omp 读取这些名字的纯 Markdown 文件，不需要 frontmatter 或配置。

| 文件 | 作用域 | omp 如何找到它 |
|---|---|---|
| `AGENTS.md` | 项目 | 在你启动 omp 的目录及上溯到仓库根的各级目录。 |
| `CLAUDE.md` | 项目 | 同 `AGENTS.md`。 |
| `.omp/AGENTS.md` | 项目 | 在最近的有文件的 `.omp` 目录里，向上走到仓库根。 |
| `.claude/CLAUDE.md` | 项目 | 只在你启动 omp 的目录里。 |
| `.agents/AGENTS.md` 或 `.agent/AGENTS.md` | 项目 | 在上溯到仓库根的各级目录。 |
| `~/.omp/agent/AGENTS.md` | 用户 | 作用于每个项目。 |
| `~/.agents/AGENTS.md` 或 `~/.agent/AGENTS.md` | 用户 | 上一条文件不存在时，作用于每个项目。 |

当仓库位于你的家目录内部时，对 `AGENTS.md` 和 `CLAUDE.md` 的上溯会越过仓库根，穿过每一层上级文件夹，并在你的家目录之前停下。因此 `~/work/AGENTS.md` 这类文件会作用于 `~/work` 下的每个仓库。

omp 不读取其他智能体家目录里的上下文文件，例如 `~/.claude/CLAUDE.md` 或 `~/.codex/AGENTS.md`。它也不读 Cursor、Windsurf、Cline、Gemini CLI、GitHub Copilot 或 VS Code 的指令文件。请把那些指导搬到 `AGENTS.md` 或 `~/.omp/agent/AGENTS.md`。

使用命名 profile 时，用户文件位于 `~/.omp/profiles/<name>/agent/`，而不是 `~/.omp/agent/`。

## 哪个文件获胜

omp 每个目录保留一个用户文件和一个项目文件。

一个目录里有多个候选时，加载列表中的第一个，其余跳过：

1. `.omp/AGENTS.md`
2. `.claude/CLAUDE.md`
3. `.agents/AGENTS.md` 或 `.agent/AGENTS.md`
4. `AGENTS.md`
5. `CLAUDE.md`

不同目录的文件不竞争。它们都会加载，顺序从最通用到最局部：先是用户文件，然后是最外层的项目文件，再到每一层更近的。离你启动 omp 处最近的文件排在最后，因此权重最大。

```text
~/.omp/agent/AGENTS.md              user
~/work/repo/AGENTS.md               repository root
~/work/repo/packages/api/AGENTS.md  package
```

在 `packages/api` 启动 omp 会按这个顺序加载三份。共享规则放在根文件，包专用命令放在包文件。不要把根文件复制到每个包里。

## 导入另一个文件

写 `@` 加路径，即可就地插入该文件的内容：

```md
# Project instructions

Follow the testing guide: @docs/agent/testing.md
Release steps are in @../RELEASE.md
```

- 相对路径从包含该导入的文件解析。
- `~/` 路径和绝对路径可用。
- `@` 必须位于行首或跟在空格之后，因此邮箱地址和 `git@github.com` 不会被处理。
- 行内代码或围栏代码块里的导入不会展开。
- 被导入的文件可以再导入其他文件，最多五层。
- 目标无法读取时，`@path` 文本保持原样。

## 加载另一个名字的文件

omp 只找 `AGENTS.md` 和 `CLAUDE.md`。要额外加载其他名字（例如你不想入 git 的个人 `AGENTS.local.md`），把它加到 `contextFiles.extra`：

```yaml
# ~/.omp/agent/config.yml
contextFiles:
  extra:
    - AGENTS.local.md
```

omp 在与 `AGENTS.md` 相同的位置查找每个名字，也会查 `~/.omp/agent/`。额外文件在 `AGENTS.md` 旁边加载，而不是替代它。条目是文件名，不是路径。

在 git 工作区里，omp 还会在主检出的根目录查找每个额外名字。这正使主检出里被 gitignore 的 `AGENTS.local.md` 能到达它的工作区。

## 让规则在整个会话里保持生效

上下文文件是背景。长会话里模型可能偏离它。对少数绝不能松懈的规则，用 `RULES.md`：

```md
Never commit or push unless the user asks.
Do not edit generated files.
```

| 文件 | 作用域 |
|---|---|
| `~/.omp/agent/RULES.md` | 每个项目 |
| `.omp/RULES.md` | 该项目，从最近的有文件的 `.omp` 目录读取 |

两个文件都存在时都会加载。`RULES.md` 保持几行即可，其余都放进 `AGENTS.md`。

> **注意：** 子代理不会收到 `AGENTS.md`。它们会收到 `RULES.md` 和 `CLAUDE.md`。子代理必须遵守的内容请放进 `RULES.md`。

要在模型犯某个具体错误的当下抓住它，改用[流规则](ttsr.md)。

## 修改系统提示词

上下文文件添加项目指令。以下文件改变 omp 自身的指令。每一个都可以放在项目的 `.omp/` 或 `~/.omp/agent/` 里。

| 文件 | 作用 |
|---|---|
| `APPEND_SYSTEM.md` | 在 omp 内置指令之后追加你的文字。多数情况用这个。 |
| `SYSTEM.md` | 用你的文字替换 omp 的内置指令。omp 仍会添加上下文文件、技能和规则，但它关于工具和工作流的指导没有了。 |
| `SYSTEM_TEMPLATE.md` | 用可插入工具列表这类实时数据的模板替换内置指令。供高级用法。 |

项目文件优先于用户文件。单次运行时，`--append-system-prompt` 和 `--system-prompt` 接受文本或文件路径，并覆盖这些文件。

## 关闭上下文文件

| 你想做的事 | 这样做 |
|---|---|
| 单次运行跳过所有上下文文件 | `omp --no-context-files` |
| 单次运行跳过 `RULES.md` 和所有其他规则 | `omp --no-rules` |
| 忽略一个文件名但保留其余 | 把 `context-file:project:CLAUDE.md` 或 `context-file:user:AGENTS.md` 加到 `disabledExtensions` 设置 |
| 交互式开关文件 | 运行 `/extensions` 并关闭该文件 |

被禁用的文件不占位置。如果 `.claude/CLAUDE.md` 被禁用，而同目录有 `AGENTS.md`，则改为加载 `AGENTS.md`。

## 检查加载了什么

运行 `/extensions`。仪表板列出 omp 找到的每个上下文文件、它来自哪里，以及它是启用、禁用还是被更高优先级的文件遮住。

运行 `/context` 查看每个文件占用了多少上下文窗口。

omp 在会话开始时读取上下文文件。改完一个之后，运行 `/new` 或 `/clear` 加载改动。不需要重启。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| 文件没有加载 | 检查名称和大小写。除非在 `contextFiles.extra` 里列更多，只读取上表里的名字。 |
| `.claude/CLAUDE.md` 在仓库根加载，但在子目录里不加载 | 该文件只从你启动 omp 的目录读取。请用根目录的 `CLAUDE.md` 或 `AGENTS.md`，它们从任何子目录都能找到。 |
| `AGENTS.md` 被忽略，`/extensions` 显示它被遮住 | 同目录里另一个文件优先级更高。删除其一，或合并它们。 |
| 仓库根的 `.omp/AGENTS.md` 在包里不生效 | 该包有自己的 `.omp` 目录，而 omp 只用最近的那个。在那里加 `.omp/AGENTS.md`，或改用普通 `AGENTS.md` 文件（它们在每一层都加载）。 |
| `~/.claude/CLAUDE.md` 的指令不再生效 | omp 不读其他智能体的家目录。把文字复制到 `~/.omp/agent/AGENTS.md`。 |
| 导入仍是 `@path` | 从导入它的文件解析路径，并让该 token 位于代码片段和代码块之外。 |
| 子代理忽略了项目规则 | 子代理拿不到 `AGENTS.md`。把规则移到 `RULES.md`。 |
| 编辑没有效果 | 运行 `/new` 或 `/clear`。 |

## 相关

- [技能](skills.md)：只在任务需要时加载的指令
- [流规则](ttsr.md)：在具体错误发生时纠正它
- [从其他智能体迁移](coming-from.md)：从 Claude Code、Codex 或 OpenCode 搬来指令
- [设置](settings.md)：`contextFiles.extra` 和 `disabledExtensions` 在哪里设置
