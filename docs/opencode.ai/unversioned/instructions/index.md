---
source_url: https://opencode.ai/docs/instructions/
source_hash: sha256:f2524d7f67d9f13898cbbb45a8a2bfa53902f3c9b82d2b341728844be343bbb3
translated_at: 2026-11-22T10:22:17+08:00
translation_version: 2
---

# 说明

添加一个 `AGENTS.md` 文件，为 OpenCode 提供持久的项目指导。可将它用于记录构建命令、架构说明、代码约定和验证要求。

```md title="AGENTS.md"
# Project instructions

- Run `bun typecheck` after changing TypeScript.
- Keep database queries in `src/database`.
- Do not edit generated files directly.
```

提交项目指导文件，让仓库中的每位成员都获得相同的指导。

## 作用范围

将 `AGENTS.md` 放在其指导应生效的目录中。OpenCode 会先加载全局文件，然后从当前工作区目录开始，沿着朝向主目录的路径加载每个 `AGENTS.md`。对于主目录之外的工作区，加载会停在项目根目录。

```text
~/.config/opencode/AGENTS.md
~/code/my-project/AGENTS.md
~/code/my-project/packages/AGENTS.md
~/code/my-project/packages/web/AGENTS.md  ← current workspace
```

在此示例中，四个文件都会被加载。它们按以下顺序合并：

```text
~/.config/opencode/AGENTS.md
packages/web/AGENTS.md
packages/AGENTS.md
AGENTS.md
```

将适用于所有地方的指导放在全局文件中。把仓库范围的指导放在项目根目录，把更具体的指导放在离其所覆盖代码更近的位置。OpenCode 会合并这些文件，但不会解决它们之间的冲突。

如果工作区位于项目根目录之外，则只加载全局文件。设置 `OPENCODE_DISABLE_PROJECT_CONFIG=1` 可跳过对项目 `AGENTS.md` 的发现，同时不禁用全局文件。

### CLAUDE.md 回退

在任何没有 `AGENTS.md` 的目录中，OpenCode 会改为读取 `CLAUDE.md`。如果没有全局
`~/.config/opencode/AGENTS.md`，则读取 `~/.claude/CLAUDE.md`。目录中的 `AGENTS.md` 始终优先于其
`CLAUDE.md`，因此在这两者之间建立符号链接时只会加载一次。

设置 `OPENCODE_DISABLE_CLAUDE_CODE_PROMPT=1` 可跳过所有 `CLAUDE.md`；设置 `OPENCODE_DISABLE_CLAUDE_CODE=1` 还会额外跳过
`.claude` 技能。服务器启动时会读取这两个变量。对于后台服务，请使用
`opencode service set env` 持久化这些变量，并运行 `opencode service restart`。

## 发现

当 agent 探索项目时，会发现工作区下的指导文件。读取文件或列出目录时，会加载该目标与工作区之间的所有 `AGENTS.md` 文件。

```text
my-project/                         ← current workspace
├── AGENTS.md                       loaded initially
└── packages/
    └── web/
        ├── AGENTS.md               loaded when this area is read
        └── src/
            └── app.ts              read target
```

嵌套文件按最近优先加载，并且在其指导条目仍保留于模型可见历史中时去重。再次读取同一区域通常不会再次注入它们。如果压缩或回退移除了该条目，之后的读取可以再次加载该文件。

嵌套文件加载后，对其编辑不会被自动检测。如果更新后的文本必须立即生效，请启动新会话。

## 顺序

所选 agent 或 provider 的系统提示词会首先发送。随后 OpenCode 按以下顺序组装初始指导：

```text
1. Agent or provider system prompt
2. Code Mode tool guidance, when enabled
3. MCP server, reference, and skill guidance
4. Global and project AGENTS.md files, then configured instructions
5. Built-in date and environment context
6. Session-specific instruction entries supplied through the API
```

这些来源会被合并，而不是作为覆盖项使用。之后发现的嵌套 `AGENTS.md` 文件会按发现顺序添加到会话历史中。

## 更新

在会话运行期间编辑全局或向上发现的 `AGENTS.md`，即可更新其指导。

```bash
$ printf '\n- Run the integration suite before committing.\n' >> AGENTS.md
```

在下一次模型请求之前，OpenCode 会检测到更改，并在传递待处理输入之前添加一条指导更新：

```text
AGENTS.md changes
→ instruction update
→ next prompt
```

- 移除所有环境中的 `AGENTS.md` 会告知会话，之前的环境指导不再适用。
- 临时读取失败会保留最后已知的指导，而不是将其视为已删除。
- 移动会话会保留其指导状态，因此目标位置的指导会作为更新引入。
- 提交会话回退会清除其指导状态，并在下一次提示词之前重新加载指导。

指导值仍保持特权状态。客户端可以看到哪些来源发生了变化，但看不到其内容。

## 配置

使用 `instructions` 数组在已发现的 `AGENTS.md` 文件之外添加文件、glob 模式或 HTTP(S) URL：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "instructions": [
    "CONTRIBUTING.md",
    "docs/guidelines/*.md",
    "~/rules/opencode.md",
    "https://example.com/instructions.md",
  ],
}
```

配置的指导会在 `AGENTS.md` 文件之后加载，顺序与列出的顺序一致。来自每个配置文档的条目会被合并。

| 条目                   | 解析方式                                                           |
| ----------------------- | -------------------------------------------------------------------- |
| 相对路径或 glob   | 从工作区向上到项目根目录，在每个目录中搜索 |
| `~/` 路径               | 从主目录解析                                    |
| 绝对路径           | 按原样使用；文件名可以是 glob                         |
| `http://` 或 `https://` | 配置加载时获取，超时时间为五秒                |

- 本地文件在更改时会像 `AGENTS.md` 一样更新。匹配 glob 的新文件会在下一次配置更改时加载。
- 缺失的文件会被跳过。无法获取的 URL 会被跳过，或保留其最后获取的内容。
- 使用 `OPENCODE_DISABLE_PROJECT_CONFIG=1` 时，或工作区位于项目之外时，相对条目会相对于全局配置目录解析。

已连接的 [OpenCode Console](../console/index.md) 工作区也可以共享指导。

有关配置位置和优先级，请参见 [Config](../config/index.md)。
