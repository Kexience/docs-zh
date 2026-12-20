---
source_url: https://opencode.ai/docs/config/
source_hash: sha256:2469ec69d074137a6b768fd4992f6af045a78ecc67cdd7045a697a54635ae9d7
translated_at: 2026-12-13T10:35:32+08:00
translation_version: 4
---

# 配置

在项目中创建 `opencode.jsonc` 以配置 OpenCode。添加 schema 用于编辑器验证，然后仅设置你需要的选项。

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "model": "anthropic/claude-sonnet-5-5",
}
```

你也可以让 OpenCode 为你更新此文件。

## 格式

OpenCode 支持 JSON 和 JSONC。当你需要注释或尾随逗号时，请使用 JSONC。

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  // Use this model by default.
  "model": "anthropic/claude-sonnet-5-5",
}
```

## 位置

将受管理的、机器范围的设置放在系统配置目录中：

| 平台 | 目录                                   |
| -------- | --------------------------------------- |
| macOS    | `/Library/Application Support/opencode` |
| Linux    | `/etc/opencode`                         |
| Windows  | `%ProgramData%\opencode`                |

系统目录的工作方式与全局目录类似。除了 `opencode.json(c)`，它还会为机器上的每个用户加载 `agents/`、`commands/`、`skills/` 和 `plugins/`：

```text
/etc/opencode/
├── opencode.json
├── agents/review.md
├── commands/release.md
└── skills/deploy/SKILL.md
```

在 macOS 上，OpenCode 还会读取 MDM 工具为 `ai.opencode.managed` 域部署的受管理偏好设置。用户特定的配置文件会替换机器范围的配置文件：

```text
/Library/Managed Preferences/<user>/ai.opencode.managed.plist
/Library/Managed Preferences/ai.opencode.managed.plist
```

在 Windows 上，OpenCode 还会读取 `HKLM\SOFTWARE\Policies\opencode` 注册表项的 `Config` 字符串值，Intune 和组策略可以设置它，且只有管理员能修改。它的内容与 `opencode.json` 相同：

```cmd
reg add HKLM\SOFTWARE\Policies\opencode /v Config /t REG_SZ /d "{\"share\":\"disabled\"}" /f
```

受管理设置具有最高优先级，因此用户和项目无法覆盖它们所设置的值，并且受管理偏好设置和该注册表项会覆盖系统目录。仅靠设置无法阻止用户添加 provider、MCP 服务器、agent 或插件；请在受管理配置中使用[策略](../policies/index.md#precedence)来强制执行限制。

将适用于所有项目的用户设置放在全局配置中：

```text
~/.config/opencode/opencode.json(c)
```

将项目设置放在以下任一文件中：

```text
/home/user/projects/my-app/opencode.json(c)
/home/user/projects/my-app/.opencode/opencode.json(c)
```

OpenCode 从当前目录搜索到文件系统根目录。它首先从最远目录到最近目录合并直接的 `opencode.json(c)` 文件，然后按相同顺序合并 `.opencode` 目录内的文件。这意味着每个发现的 `.opencode` 配置都会覆盖每个直接配置。除非你需要这种行为，否则请在整个目录树中使用一种形式。

例如，从 `/home/user/projects/acme/packages/web` 启动 OpenCode：

```text
/etc/opencode/opencode.json
~/.config/opencode/opencode.json

/home/user/projects/acme/
├── opencode.json
└── packages/
    └── web/
        ├── opencode.json
        └── src/
```

OpenCode 按优先级从低到高应用这些文件：

1. `~/.config/opencode/opencode.json`
2. `/home/user/projects/acme/opencode.json`
3. `/home/user/projects/acme/packages/web/opencode.json`
4. `/etc/opencode/opencode.json`

包配置会覆盖仓库配置中的匹配设置，而仓库配置会覆盖全局配置。系统配置会覆盖所有这些配置。不冲突的设置会保留。来自全局和项目文件的[策略](../policies/index.md#precedence)按相反顺序评估，并且系统策略的优先级高于所有这些策略。

## Schema

完整的 OpenCode 配置 schema 可在 [opencode.ai/config.json](https://opencode.ai/config.json) 获取。

将 `$schema` 字段添加到配置文件中，以在支持 JSON Schema 的编辑器中启用验证和自动补全：

```json title="opencode.json"
{
  "$schema": "https://opencode.ai/config.json"
}
```

将 schema 作为可用字段、可接受值和嵌套配置结构的权威来源。

### Shell

设置终端和 shell 工具所使用的 shell。

```jsonc
{
  "shell": "/bin/zsh",
}
```

### 模型

以 `provider/model` 格式设置默认模型。根默认值目前不保留 `#variant`；agent 和命令的模型引用可以选择一个。

```jsonc
{
  "model": "anthropic/claude-sonnet-5-5",
}
```

有关模型选择和本地模型，请参阅[模型指南](../models/index.md)。

### Agent

选择当会话未明确选择时使用的主 agent。

```jsonc
{
  "default_agent": "build",
}
```

有关内置和自定义 agent，请参阅 [agent 指南](../agents/index.md)。

### 更新

从全局配置控制更新检查。将 `update` 设置为 `"disable"` 以跳过检查，设置为 `"notify"` 以在安装前显示可用更新，或设置为 `"auto"` 以自动安装更新。省略时，`update` 默认为 `"notify"`。

自动安装不会重启正在运行的服务器。请手动重启以激活已安装的更新。
项目级值会被忽略。

```jsonc
{
  "update": "notify",
}
```

### 用户名

设置用户名。OpenCode 接受此字段，但不会在对话中显示它。

```jsonc
{
  "username": "alice",
}
```

### 权限

定义有序规则，在 agent 对匹配资源使用工具之前允许、拒绝或询问。

```jsonc
{
  "permissions": [
    {
      "action": "shell",
      "resource": "git push *",
      "effect": "ask",
    },
  ],
}
```

有关规则匹配和可用操作，请参阅[权限指南](../permissions/index.md)。

### 策略

允许或拒绝使用 provider，硬性拒绝权限检查，或阻止 MCP 服务器、技能或插件，使用可由更广泛配置覆盖的有序语句。

```jsonc
{
  "policies": [
    { "action": "provider.use", "resource": "*", "effect": "deny" },
    { "action": "provider.use", "resource": "anthropic", "effect": "allow" },
    { "action": "tool.use", "resource": "shell:git push *", "effect": "deny" },
  ],
}
```

有关匹配、跨配置文件的优先级以及 Console 管理的策略，请参阅[策略指南](../policies/index.md)。

### Agents

覆盖内置 agent 或定义具有自己的模型、指令、模式和权限的专用 agent。

```jsonc
{
  "agents": {
    "reviewer": {
      "description": "Review changes without editing files",
      "mode": "subagent",
      "system": "Focus on correctness, security, and missing tests.",
      "permissions": [{ "action": "edit", "resource": "*", "effect": "deny" }],
    },
  },
}
```

有关所有 agent 选项和基于文件的 agent，请参阅 [agent 指南](../agents/index.md)。

### 快照

启用或禁用用于撤销和还原行为的文件系统快照。

```jsonc
{
  "snapshots": false,
}
```

有关撤销和重做行为，请参阅[快照指南](../snapshots/index.md)。

### 监视器

忽略不应触发文件系统更新的文件和目录。

```jsonc
{
  "watcher": {
    "ignore": ["dist/**", "coverage/**"],
  },
}
```

### 格式化工具

在 `write`、`edit` 或 `patch` 工具更改文件后格式化文件。将 `formatter` 设置为 `true` 以启用可用的内置格式化工具。

```jsonc
{
  "formatter": true,
}
```

有关内置和自定义格式化工具，请参阅[格式化工具指南](../formatters/index.md)。

### 媒体

控制 `read` 工具加载的过大图像在发送到模型之前如何调整大小或被拒绝。

```jsonc
{
  "media": {
    "image": {
      "auto_resize": true,
      "max_width": 2000,
      "max_height": 2000,
      "max_base64_bytes": 5242880,
    },
  },
}
```

有关图像处理和限制，请参阅[附件指南](../attachments/index.md)。

### 输出

设置从工具结果中保留的最大行数和字节数。

```jsonc
{
  "tool_output": {
    "max_lines": 2000,
    "max_bytes": 51200,
  },
}
```

### 搜索

选择 OpenCode 搜索网页的方式。使用 `"random"` 自动选择一个可用的 provider。

```jsonc
{
  "websearch": {
    "provider": "random",
  },
}
```

有关 provider、凭据、选择、速率限制和禁用搜索，请参阅[网页搜索指南](../websearch/index.md)。

### MCP

配置本地和远程 Model Context Protocol 服务器。全局 `mcp.timeout` 值应用于配置文件中定义的服务器；每个服务器的 `timeout` 会覆盖它们。

```jsonc
{
  "mcp": {
    "servers": {
      "playwright": {
        "type": "local",
        "command": ["bunx", "@playwright/mcp"],
      },
    },
  },
}
```

有关远程服务器、OAuth、环境变量和超时，请参阅 [MCP 指南](../mcp-servers/index.md)。

### 压缩

控制自动上下文压缩以及它保留多少最近上下文。

```jsonc
{
  "compaction": {
    "auto": true,
    "keep": {
      "tokens": 15000,
    },
    "buffer": "15%",
  },
}
```

`buffer` 是在自动压缩开始之前保持空闲的模型上下文窗口份额。

本地摘要仍是默认值。通过 provider 或模型策略为自动和手动请求选择原生 provider 压缩：

```jsonc
{
  "providers": {
    "openai": {
      "settings": { "compaction": { "type": "native" } },
      "models": {
        "gpt-6.1-sol": { "settings": { "compaction": { "type": "summary" } } },
      },
    },
  },
}
```

模型设置会覆盖 provider 设置。自动压缩使用所选模型的可用输入预算。Provider 检查点在相同的 `compaction.keep.tokens` 预算内保留最近的用户消息，本地摘要使用该预算来保留尾部。顶层 `compaction.auto: false` 会禁用新的自动压缩，但不会丢弃已安装的检查点。有关预算和溢出恢复，请参阅[压缩指南](../compaction/index.md)。

### 预热

通过定期瞬态请求保持最近活跃的模型会话处于预热状态。预热默认禁用；将其设置为 `true` 以在每个模型缓存过期前进行预热，最长 30 分钟。

```jsonc
{
  "warming": {
    "prompt": "Do not perform any work. Reply with exactly: OK",
    "interval": "auto",
    "duration": "30 minutes",
  },
}
```

Provider 或模型的 `settings.cache.warming` 会覆盖它，而 `settings.cache.ttl` 设置 provider 保留缓存的时间。有关请求行为、自定义和成本考虑，请参阅[预热指南](../warming/index.md)，有关 `cache.ttl`，请参阅[缓存生命周期](../models/index.md#cache-lifetime)。

### 技能

添加 OpenCode 应搜索 agent 技能的目录或 URL。

```jsonc
{
  "skills": ["./team-skills", "https://example.com/.well-known/skills/"],
}
```

有关技能结构以及在 `.opencode/skills/` 下的自动发现，请参阅[技能指南](../skills/index.md)。

### 命令

将可重用的斜杠命令定义为命名提示词模板。

```jsonc
{
  "commands": {
    "review": {
      "description": "Review the current changes",
      "template": "Review the current diff for correctness and missing tests.",
    },
  },
}
```

有关参数、模型、agent 和基于文件的命令，请参阅[命令指南](../commands/index.md)。

### 指令

声明额外的指令文件、glob 或 HTTP(S) URL。OpenCode 会加载它们以及发现的 `AGENTS.md` 文件。

```jsonc
{
  "instructions": ["CONTRIBUTING.md", "docs/guidelines/*.md"],
}
```

有关项目指令和 `AGENTS.md`，请参阅[指令指南](../instructions/index.md)。

### 引用

将本地目录或 Git 仓库作为命名的支持上下文提供。

```jsonc
{
  "references": {
    "docs": {
      "path": "../product-docs",
      "description": "Product behavior and terminology",
    },
    "effect": {
      "repository": "Effect-TS/effect",
      "branch": "main",
    },
  },
}
```

有关简写、可见性和路径解析，请参阅[引用指南](../references/index.md)。

### Worktrees

设置新本地 worktree 的父目录。OpenCode 会附加请求的或生成的 worktree 名称。

```jsonc
{
  "worktree": {
    "directory": "../worktrees",
  },
}
```

相对路径基于项目保存的规范检出进行解析。这同样适用于全局和项目配置；绝对路径按原样使用，`~/` 基于用户主目录解析。

例如，此全局配置将新 worktree 放在每个项目自己的 `.lane/trees/` 目录下：

```jsonc
{
  "worktree": {
    "directory": ".lane/trees",
  },
}
```

如果没有此设置，创建操作会使用服务器数据目录下的 `worktree/<first-six-project-ID-characters>`。Worktree 创建和刷新会从项目保存的规范检出加载配置，包括其他克隆共享其项目 ID 的情况。更改它不会移动现有的 worktree。

Git 是内置默认值。注册策略的[插件](../build/plugins/server/index.md#worktrees)会自动成为该插件运行时中的默认值。项目操作使用规范检出的运行时。特定于策略的选项属于该插件，而不是 `worktree` 配置对象。
### 插件

从包或本地插件目录加载插件。当插件接受选项时，使用对象形式。

```jsonc
{
  "plugins": [
    "opencode-example-plugin",
    {
      "package": "./plugins/local",
      "options": {
        "enabled": true,
      },
    },
  ],
}
```

有关插件加载和配置，请参阅[插件指南](../plugins/index.md)。

### Provider

配置 provider，并添加或覆盖其模型、请求设置、请求头和模型变体。

```jsonc
{
  "providers": {
    "openai": {
      "models": {
        "gpt-6.1-sol-custom": {
          "modelID": "gpt-6.1-sol",
          "name": "GPT-6.1 Sol Custom",
          "limit": {
            "context": 200000,
            "output": 32000,
          },
        },
      },
    },
  },
}
```

Provider 的 `settings.transport: "websocket"` 会选择其会话 WebSocket。

有关凭据、自定义端点、provider 包、WebSocket 传输和模型配置，请参阅 [provider 指南](../providers/index.md)。

## 变量

你可以在配置文件中使用变量替换来引用环境变量和文件内容。将引用放在 JSON 字符串内。

### 环境变量

使用 `{env:VARIABLE_NAME}` 替换环境变量：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "model": "{env:OPENCODE_MODEL}",
  "providers": {
    "anthropic": {
      "settings": {
        "apiKey": "{env:ANTHROPIC_API_KEY}",
      },
    },
  },
}
```

如果未设置该环境变量，它将被替换为空字符串。

### 文件

使用 `{file:path/to/file}` 替换文件内容：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "openai": {
      "settings": {
        "apiKey": "{file:~/.secrets/openai-key}",
      },
    },
  },
}
```

文件路径可以是：

- 相对于配置文件目录
- 绝对路径，或以 `~/` 开头表示你的主目录

如果文件不存在，它将被替换为空字符串。

它们适用于：

- 将 API 密钥等敏感数据保存在单独的文件中。
- 在多个配置文件之间共享通用配置片段。

## 实验性

<Callout type="warning">
  实验性设置可能在任何版本中变更、失效或被移除，且不另行通知。不要依赖它们来实现稳定的
  工作流。
</Callout>

所有实验性设置都位于 `experimental` 键下：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "experimental": {
    "todo": true,
    "subagent_depth": 2,
    "image_generate": { "model": "openai/gpt-image-2" },
    "location_idle_timeout": "4 hours",
  },
}
```

### 待办事项

将 `todo` 设置为 `true`，为 agent 提供 `todowrite` 工具以跟踪多步骤工作。默认为 `false`。

### 子 agent 深度

`subagent_depth` 设置子 agent 能够启动自身子 agent 的深度。默认为 `1`，因此子 agent 不能
启动另一个子 agent。

### 图像生成

`image_generate` 为 [`generate_image`](../tools/index.md#image-generate) 工具设置默认模型，格式为
`providerID/modelID`，可选带 `#variant`。当该模型不可用或无法处理请求时，OpenCode
会自动选择另一个图像模型。

```jsonc
{
  "experimental": {
    "image_generate": {
      "model": "openai/gpt-image-2",
    },
  },
}
```

### 位置空闲超时

`location_idle_timeout` 控制项目位置在没有会话活动的情况下可以空闲多久，之后 OpenCode 会卸载
其服务。它接受 `"2 hours"` 之类的时长，默认值为 `"60 minutes"`。运行中的会话和后台
任务会使位置保持加载状态。将其设置为 `false` 可使空闲位置永不卸载。项目配置可以覆盖全局
值。

```jsonc
{
  "experimental": {
    "location_idle_timeout": false,
  },
}
```

### 已弃用的策略

`experimental.policies` 已弃用。请改用顶层的 [`policies`](../policies/index.md)。旧键仍然有效，并会
合并到 `policies` 中。
