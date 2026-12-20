---
source_url: https://opencode.ai/docs/migrate-v1/
source_hash: sha256:596b0046466b8d70ad8a3a1c300f3137f6a018032a652c6aa6235655c6a795fb
translated_at: 2026-11-29T10:21:28+08:00
translation_version: 3
---

# 从 V1 迁移

OpenCode 1 和 OpenCode 2 都使用 `opencode` 命令，并且默认情况下不再并排安装。安装 V2 之前，请先移除由包管理器管理的 V1 安装；V2 的 curl 安装程序会替换 V1 二进制文件。

## 破坏性变更

V2 有三项有意为之的破坏性变更：

- [插件](../build/plugins/migrate-v1/index.md)使用新的插件 API。
- [服务器 API 和客户端](../README.md#server-api-and-clients)采用新的接口约定。
- [终端客户端配置](../cli/config/index.md)从分层的 `tui.json(c)` 文件迁移为单个全局 `cli.json` 文件（自动迁移）。

上述领域之外受支持的 V1 功能仍旨在与 V1 保持兼容。V1 schema 接受的某些字段从未有对应的 V2 形式，因此会被有意忽略；这些字段列在[接受但不支持的字段](../README.md#accepted-but-unsupported-fields)下。

现有受支持的服务器配置字段、agent 定义、命令定义、技能以及 `.opencode/` 中的其他文件应无需更改即可继续工作。如果本指南中描述的受支持行为在 V2 中停止工作，请将其视为兼容性缺陷，而不是预期的迁移要求。

<Callout type="tip">
  如果受支持的 V1 功能在 V2 中无法工作，请遵循[故障排查](../troubleshooting/index.md)中的问题报告指南，并提交兼容性问题。
</Callout>

## 安装 V2

按照[安装说明](../README.md#cli)安装 V2 终端客户端。

开始使用 V2 之前，不需要重写所有内容。一种实用的迁移方式是：

1. 保留现有配置和基于文件的定义。
2. 启动 V2，并验证模型、凭据、agent、权限和 MCP 服务器。
3. 移植插件，因为 V1 插件实现无法在 V2 中运行。
4. 移植调用服务器 API 的集成。
5. 准备好后，将配置转换为原生 V2 形式。此步骤是可选的。

在验证迁移期间，请保留一份 V1 设置的副本。V1 和 V2 使用相同的配置位置，因此将文件转换为仅适用于原生 V2 的形式后，不要再让 V1 指向这些文件。

## 配置

本节介绍 JSON/JSONC 配置以及 `.opencode/` 下基于文件的定义。

### 使用现有配置

V2 会从与 V1 相同的位置读取现有的系统、全局和项目配置：

```text
/Library/Application Support/opencode/opencode.json(c)
/etc/opencode/opencode.json(c)
%ProgramData%\opencode\opencode.json(c)
/Library/Managed Preferences/<user>/ai.opencode.managed.plist
/Library/Managed Preferences/ai.opencode.managed.plist
~/.config/opencode/opencode.json(c)
<project>/opencode.json(c)
<project>/.opencode/opencode.json(c)
```

V2 会在内存中规范化受支持的 V1 字段和原生 V2 字段，而不会重写源文件。现有受支持的 V1 配置旨在继续工作，因此无需转换即可试用或采用 V2。

与 V1 一样，系统配置和 macOS 受管理偏好设置具有最高优先级，因此它们的设置会覆盖全局和项目文件。它们的[策略](../policies/index.md#precedence)（包括迁移后的 `enabled_providers` 和 `disabled_providers`）也优先于全局和项目策略。覆盖某项设置无法阻止用户添加 provider、MCP 服务器、agent 或插件，因此请将管理员强制实施的限制表达为 `policies`，而不是 `permissions` 这类普通设置。

### 让 OpenCode 执行迁移

V1 配置格式仍受支持。原生 V2 格式是可选的，它让若干设置更明确、更易用。

推荐的迁移路径是让 OpenCode 为你更新配置：

```text
Migrate my OpenCode configuration, including file-based definitions, from the V1 format to the native V2 format.
Preserve its behavior and all unrelated settings.
```

OpenCode 可以检查完整文件，应用下文中的相关更改，并避免重写无需更改的设置。转换不必一次性完成：受支持的 V1 字段和原生 V2 字段可以在顶层共存。当两种形式设置相同的规范值时，有效的原生 V2 值优先，无论 JSON 键的顺序如何。

嵌套混用受到有意限制。OpenCode 能识别 `mcp`、`compaction` 和 `experimental` 中混用的 V1 与 V2 成员，但不会在单个 agent、provider、命令或模型内部递归推断格式。请让这些嵌套条目完全保持为一种格式。受支持的 V1 语法本身不会产生警告；格式错误的值、不支持的旧字段以及冲突的 V1/V2 值会产生警告，同时无关的有效设置会继续加载。

### 权限和工具

V1 按工具对权限效果进行分组。V2 使用一个有序的 `permissions` 数组，使优先级和例外更明确：

```jsonc
// V1
{
  "permission": {
    "bash": {
      "git push *": "ask"
    },
    "edit": "allow"
  },
  "tools": {
    "websearch": false
  }
}

// V2
{
  "permissions": [
    { "action": "shell", "resource": "git push *", "effect": "ask" },
    { "action": "edit", "resource": "*", "effect": "allow" },
    { "action": "websearch", "resource": "*", "effect": "deny" }
  ]
}
```

权限动作也发生了变化：`bash` 现在为 `shell`，`task` 现在为 `subagent`，`write` 和 `patch` 现在为 `edit`。有关有序的 V2 规则格式，请参阅[权限](../permissions/index.md)。

V2 中默认关闭待办事项。要启用它们，请使用实验性标志。该标志可能会在未来的版本中更改或被移除；请参阅[实验性功能](../config/index.md#experimental)。

```jsonc
{
  "experimental": {
    "todo": true,
  },
}
```

<Callout type="warning">
  V1 在访问项目外路径之前会询问。V2 不会：`external_directory` 默认被允许。要保留 V1 行为，请将 `{ "action": "external_directory", "resource": "*", "effect": "ask" }` 添加到 `permissions`。
</Callout>

### Agent 和模式

单数形式的 `agent` 和已弃用的 `mode` 映射变为 `agents`。Agent 字段与 V2 配置的其余部分更加一致：

```jsonc
// V1
{
  "agent": {
    "reviewer": {
      "prompt": "Review for correctness and missing tests.",
      "model": "anthropic/claude-sonnet-5-5",
      "variant": "high",
      "disable": false,
      "permission": {
        "edit": "deny"
      }
    }
  }
}

// V2
{
  "agents": {
    "reviewer": {
      "system": "Review for correctness and missing tests.",
      "model": "anthropic/claude-sonnet-5-5#high",
      "disabled": false,
      "permissions": [
        { "action": "edit", "resource": "*", "effect": "deny" }
      ]
    }
  }
}
```

`prompt` 变为 `system`，`disable` 变为 `disabled`，单独的 `variant` 会通过 `#` 附加到模型引用后。`maxSteps` 变为 `steps`。旧 `mode` 映射中的条目变为主 agent。

Agent 的 [`request.body`](../agents/index.md#request) 会被保留，但不会发送给模型，因此 V1 的 `temperature`、`top_p` 和 `options` 在那里没有效果。请改为在模型 variant 上设置它们。DeepSeek 仅在关闭 thinking 时应用 `temperature`，因此此 variant 也会关闭 thinking：

```jsonc title="opencode.jsonc"
{
  "providers": {
    "opencode": {
      "models": {
        "deepseek-v4.1-flash": {
          "variants": [{ "id": "review", "body": { "thinking": { "type": "disabled" }, "temperature": 0.2 } }],
        },
      },
    },
  },
  "agents": {
    "reviewer": { "model": "opencode/deepseek-v4.1-flash#review" },
  },
}
```

使用 `body` 表示 provider 的 JSON 字段，使用 `settings` 表示 provider 包选项。请参阅[模型选项](../models/index.md#options)。

### 快照

将单数形式的 `snapshot` 字段重命名为 `snapshots`。其布尔值不变：

```jsonc
// V1
{ "snapshot": false }

// V2
{ "snapshots": false }
```

### 媒体

将单数形式的 `attachment` 对象重命名为 `media`。嵌套的图片设置保持相同名称：

```jsonc
// V1
{ "attachment": { "image": { "auto_resize": true } } }

// V2
{ "media": { "image": { "auto_resize": true } } }
```

### MCP 服务器

V2 将服务器分组到 `mcp.servers` 下，用相反的 `disabled` 替换 `enabled`，并区分超时的用途：

```jsonc
// V1
{
  "mcp": {
    "playwright": {
      "type": "local",
      "command": ["npx", "@playwright/mcp"],
      "enabled": true,
      "timeout": 30000
    }
  }
}

// V2
{
  "mcp": {
    "servers": {
      "playwright": {
        "type": "local",
        "command": ["npx", "@playwright/mcp"],
        "disabled": false,
        "timeout": {
          "catalog": 30000,
          "execution": 30000
        }
      }
    }
  }
}
```

远程 OAuth 字段使用蛇形命名：`clientId` 变为 `client_id`，`clientSecret` 变为 `client_secret`，`callbackPort` 变为 `callback_port`，`redirectUri` 变为 `redirect_uri`。V1 的 `experimental.mcp_timeout` 值也会成为默认的 `mcp.timeout.catalog` 和 `mcp.timeout.execution` 值。请参阅 [MCP 服务器](../mcp-servers/index.md)。

### 压缩

V2 将保留上下文的 token 预算分组到 `keep` 下，并为预留量提供了更清晰的名称：

```jsonc
// V1
{
  "compaction": {
    "preserve_recent_tokens": 8000,
    "reserved": 20000
  }
}

// V2
{
  "compaction": {
    "keep": {
      "tokens": 8000
    },
    "buffer": 20000
  }
}
```

V1 的 token 数量按原样沿用。V2 还接受模型窗口的百分比，例如 `"buffer": "15%"`，这适用于具有不同窗口大小的模型。

`auto` 保留其名称。V2 没有原生的 `tail_turns` 或 `prune` 字段；这两个旧字段会被忽略并产生警告。近期上下文则改为通过 token 预算保留。请参阅[压缩](../compaction/index.md)。

### 技能

V1 将额外的技能路径和 URL 分开。V2 将两者合并为一个有序数组：

```jsonc
// V1
{
  "skills": {
    "paths": ["./team-skills"],
    "urls": ["https://example.com/skills/"]
  }
}

// V2
{
  "skills": ["./team-skills", "https://example.com/skills/"]
}
```

现有技能文件以及 `.opencode/skills/` 的自动发现不会改变。请参阅[技能](../skills/index.md)。

### 命令

将单数形式的 `command` 映射重命名为 `commands`，将 `subtask` 重命名为 `subagent`。将单独的模型 `variant` 附加到模型引用：

```jsonc
// V1
{
  "command": {
    "review": {
      "template": "Review the current changes.",
      "model": "anthropic/claude-sonnet-5-5",
      "variant": "high",
      "subtask": true
    }
  }
}

// V2
{
  "commands": {
    "review": {
      "template": "Review the current changes.",
      "model": "anthropic/claude-sonnet-5-5#high",
      "subagent": true
    }
  }
}
```

`template`、`description` 和 `agent` 保留其名称。旧版 `subtask` 仍会被接受；委派的命令现在会在后台自动运行，并将结果报告给父会话。现有 Markdown 命令定义仍受支持。请参阅[命令](../commands/index.md)。

### 引用

将已弃用的单数形式 `reference` 映射重命名为 `references`：

```jsonc
// V1
{ "reference": { "docs": "../docs" } }

// V2
{ "references": { "docs": "../docs" } }
```

V1 已接受 `references`，因此当文件使用它时无需更改。引用条目保持相同的结构。请参阅[引用](../references/index.md)。

### Provider

将单数形式的 `provider` 映射重命名为 `providers`。V2 将运行时包、端点和请求设置分开：

```jsonc
// V1
{
  "provider": {
    "acme": {
      "npm": "@ai-sdk/openai-compatible",
      "api": "https://llm.example.com/v1",
      "options": {
        "apiKey": "{env:ACME_API_KEY}"
      }
    }
  }
}

// V2
{
  "providers": {
    "acme": {
      "package": "aisdk:@ai-sdk/openai-compatible",
      "settings": {
        "baseURL": "https://llm.example.com/v1",
        "apiKey": "{env:ACME_API_KEY}"
      }
    }
  }
}
```

V1 的 `npm` 变为 `package`，AI SDK 包会获得 `aisdk:` 前缀。`api` 变为 `settings.baseURL`。Provider 的 `options` 会根据其在请求中的角色分别放入 `settings`、`headers` 和 `body`。`options.setCacheKey` 变为 provider 上的 `compatibility.supportsPromptCacheKey`。请参阅 [Provider](../providers/index.md)。

V2 合并了两个旧版 provider 命名空间：

| V1 provider ID             | 规范的 V2 provider ID |
| -------------------------- | ------------------------ |
| `azure-cognitive-services` | `azure`                  |
| `google-vertex-anthropic`  | `google-vertex`          |

对无歧义的 V1 provider、agent、命令和 provider 过滤字段进行迁移时，会使用这些规范 ID。共享的顶层 `model` 字段会保留其确切的 provider ID，因为相同的语法在原生 V2 配置中有效；迁移旧版内置 provider 时，请将该字段更新为规范 ID。
### 模型与变体

模型仍嵌套在各自的 provider 下，但若干模型字段变得更加明确：

- `id` 变为 `modelID`。
- `tool_call` 和 `modalities` 变为 `capabilities.tools`、`capabilities.input` 和 `capabilities.output`。
- `"deprecated"` 的 `status` 变为 `disabled: true`。
- 缓存成本从 `cache_read` 和 `cache_write` 移至 `cache.read` 和 `cache.write`。
- provider 特定的 `options` 变为 `settings`。
- V1 的变体对象变为 V2 数组，每个条目带有一个 `id`。

```jsonc
// V1
{
  "variants": {
    "high": {
      "reasoningEffort": "high"
    }
  }
}

// V2
{
  "variants": [
    {
      "id": "high",
      "settings": {
        "reasoningEffort": "high"
      }
    }
  ]
}
```

完整的原生模型结构见 [Models](../models/index.md)。

### 没有直接原生等价项的受支持字段

大多数保持相同结构的字段无需迁移，包括 `shell`、`model`、`default_agent`、`watcher`、`formatter`、
`instructions`、`enterprise` 和 `tool_output`。

V2 接受并保留 `lsp` 配置，但不会运行语言服务器、暴露 LSP 工具，也不会产生 LSP
诊断。请改用项目的 lint、typecheck 或编译器命令来替代依赖这些能力的工作流。

V1 的 provider 过滤器没有一一对应的原生 V2 配置字段，但其行为仍可通过
[policies](../policies/index.md) 支持：

- `enabled_providers` 变为内部的默认拒绝 provider 策略，随后为列出的 provider 添加允许规则。
- `disabled_providers` 变为针对所列 provider 的内部拒绝策略。
- `autoupdate` 变为 `update`：`false` 映射为 `"disable"`，`"notify"` 映射为 `"notify"`，`true` 映射为 `"auto"`。
- `small_model` 变为内置 `title` agent 的 `model` 选择。原生 V2 配置应改用
  `agents.title.model`。

你可以继续以 V1 语法保留这些字段。OpenCode 会在不发出警告的情况下将它们规范化。

### 接受但不支持的字段

V1 schema 还接受一些在 V2 中没有受支持行为的字段。V2 会忽略这些值并发出警告，以免它们被误认为生效的配置：

- `logLevel`：启动 OpenCode 时使用 `OPENCODE_LOG_LEVEL`。
- `server`：使用 V2 服务和显式服务器选项；服务器 API 是有意引入的破坏性变更。
- 顶层的 `subagent_depth`：改用 `experimental.subagent_depth`。
- `compaction.tail_turns` 和 `compaction.prune`：V2 改用 `compaction.keep.tokens` 和基于检查点的压缩。
- V1 JSON 配置中 agent 的 `name`。
- 仅启用且没有 `type` 的 V1 MCP 条目。
- V1 实验性字段 `batch_tool`、`openTelemetry`、`primary_tools` 和 `continue_loop_on_deny`。
- V1 provider 字段 `id`、`whitelist` 和 `blacklist`。
- V1 provider-model 字段 `release_date`、`attachment`、`reasoning`、`temperature`、`experimental`、非 `deprecated`
  的 `status`，以及布尔值 `interleaved`。

忽略这些字段是有意为之，并非兼容性回归。如果 V2 没有保留本指南其他位置标识为受支持的行为，请遵循
[Troubleshooting](../troubleshooting/index.md) 中的问题报告指引。

### Agent 文件

V1 agent 文件可能使用 `agent/`、`agents/`、`mode/` 或 `modes/`。V2 仍会发现全部四个目录。首选的
V2 位置是：

```text
.opencode/agents/<name>.md
```

V1 `mode/` 或 `modes/` 目录下的文件代表主 agent。将其移入 `agents/` 时，请在其 frontmatter 中添加
`mode: primary`。`agent/` 下的文件可以移入 `agents/`，而无需更改其由路径派生的 ID。

将 frontmatter 转换为原生 V2 字段时：

- 将 Markdown 正文保留为 agent 的系统指令。
- 当 `prompt` 出现在 JSON 配置中时，将其重命名为 `system`；文件正文不需要 `system` 字段。
- 将 `disable` 重命名为 `disabled`，将 `permission` 重命名为 `permissions`。
- 将 `model` 和 `variant` 合并为 `provider/model#variant`。
- 在模型变体上设置采样和 provider 选项，如[上文](../README.md#agents-and-modes)所示。
- 如果文件在 frontmatter 中设置了字符串 `name`，该值会用作 agent ID 而非文件路径；省略 `name`，或让 `opencode.json` 中的 `agents.<id>` 键与其一致，使两者合并为同一个 agent。

V1 agent frontmatter 已弃用，但仍会自动转换。每个文件按一种格式读取。使用了 `permissions`、`request`、`system` 或 `disabled` 中任一字段的文件会按 V2 读取，其中的 V1 字段（如 `tools`、
`permission` 或 `temperature`）会被忽略，并在日志中发出警告。使用 V1 字段的其他文件按 V1 读取。请一次性转换文件的整个 frontmatter，不要混用两种格式。见 [Agents](../agents/index.md)。

### 命令文件

V1 命令文件可能使用 `command/` 或 `commands/`。V2 会发现两者。首选位置是：

```text
.opencode/commands/<name>.md
```

将文件从 `command/` 移动到 `commands/` 下的相同相对路径，以保留命令名。Markdown 正文仍是
命令模板，`description` 和 `agent` frontmatter 保持相同名称。将 `subtask` 重命名为 `subagent`，以使用
后台委派的原生名称。如果 frontmatter 中分别有
`model` 和 `variant` 字段，请将变体追加到模型，并移除 `variant`：

```yaml
# V1
model: anthropic/claude-sonnet-5-5
variant: high
subtask: true

# V2
model: anthropic/claude-sonnet-5-5#high
subagent: true
```

见 [Commands](../commands/index.md)。

### 技能文件

V2 会从 `.opencode/skill/` 和 `.opencode/skills/` 发现技能。首选布局是：

```text
.opencode/skills/<skill-id>/SKILL.md
```

移动整个技能目录，而不仅是 `SKILL.md`，以便相对脚本、引用和其他支持文件仍然可用。保持目录名稳定，以保留技能 ID。现有技能 frontmatter 和 Markdown 正文无需按 V2 重写。见 [Skills](../skills/index.md)。

### 指令文件

现有 `AGENTS.md` 文件保持原位。V2 会发现全局 `~/.config/opencode/AGENTS.md` 以及从当前目录到 home 的环境 `AGENTS.md`
文件。对于 home 之外的项目，发现会在项目根目录停止。

V2 保留 V1 的 `CLAUDE.md` 回退：没有 `AGENTS.md` 的目录会使用其 `CLAUDE.md`，并且 `~/.claude/CLAUDE.md`
会替代缺失的全局 `AGENTS.md`。`OPENCODE_DISABLE_CLAUDE_CODE` 会跳过所有 `CLAUDE.md`，
`OPENCODE_DISABLE_CLAUDE_CODE_PROMPT` 也是如此，而后者在 V1 中仅跳过 `~/.claude/CLAUDE.md`。与 V1 在整棵目录树中
找到的第一个文件名处停止不同，V2 会按目录选择，因此根目录的 `AGENTS.md` 不再遮蔽
嵌套的 `CLAUDE.md`。见 [Instructions](../instructions/index.md)。

## 终端客户端配置

V2 用一个全局终端客户端配置文件取代分层的 V1 `tui.json(c)` 文件：

```text
~/.config/opencode/cli.json
```

终端客户端拥有此文件；后台服务不会加载它。当 `cli.json` 不存在时，首次 V2
终端客户端启动会迁移受支持的全局 `tui.json` 设置和持久化偏好，同时保持 V1 文件不变。项目本地客户端配置不会迁移，因为 V2 客户端配置是全局的。当前客户端设置参考见
[CLI 设置](../cli/config/index.md)。

在 `cli.json` 存在之后，对 `tui.json` 的编辑会被忽略。参见[旧版 `tui.json`](../cli/config/index.md#legacy-tuijson)。

## 插件

将 `plugin` 重命名为 `plugins`。将包与选项组成的元组替换为对象：

```jsonc
// V1
{
  "plugin": ["opencode-example-plugin", ["./plugin/local.ts", { "enabled": true }]]
}

// V2
{
  "plugins": [
    "opencode-example-plugin",
    {
      "package": "./plugin/local",
      "options": { "enabled": true }
    }
  ]
}
```

V2 会从 `.opencode/plugin/` 和 `.opencode/plugins/` 发现本地插件；V2 文件请使用 `.opencode/plugins/`。
配置的本地路径必须是目录，因此请将移植后的插件移动到 `./plugin/local/index.ts`。

<Callout type="warning">
  V1 插件实现不会在 V2 中运行。仅移动文件或重命名其配置条目是不够的。
</Callout>

请使用专门的[插件迁移指南](../build/plugins/migrate-v1/index.md)移植入口点、hooks、工具、事件和包导出。

## 服务器 API 和客户端

OpenCode 2 具有修订后更符合人体工学的服务器 API 以及一组新客户端。调用 V1 服务器 API 的集成
必须迁移到 V2 API。

使用 `@opencode/client` 包访问已发布的 V2 API。其端点、请求类型和响应见生成的 [API 参考](../build/api/index.md)。

### 服务器身份验证

V2 服务器仍使用 HTTP Basic 身份验证，但有这些变化：

- `OPENCODE_PASSWORD` 设置密码。`OPENCODE_SERVER_PASSWORD` 仍然有效。
- 不再支持 `OPENCODE_SERVER_USERNAME`。用户名始终是 `opencode`。

```bash
# V1
OPENCODE_SERVER_USERNAME=alice OPENCODE_SERVER_PASSWORD=secret opencode serve

# V2
OPENCODE_PASSWORD=secret opencode serve
```

见 [Web](../cli/web/index.md#authentication)。

## 验证你的设置

在依赖 V2 进行日常工作之前，先在项目中验证你的模型、provider 凭据、agent、权限、MCP 服务器和插件。在确认你需要的 V2 行为之前，请保留 V1 设置，并且不要让 V1 指向
已转换为原生 V2 结构的配置。
