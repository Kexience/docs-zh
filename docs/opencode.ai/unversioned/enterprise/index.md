---
source_url: https://opencode.ai/docs/enterprise
source_hash: sha256:7d1cd652869793c201f29f44c055f8a68235ae96122f599e4c9b27e791830db8
translated_at: 2026-11-29T10:21:45+08:00
translation_version: 1
---

# 企业部署

用[策略](../policies/index.md)控制 OpenCode 在组织内机器上能使用什么，并把它放进受管配置，使用户和项目都无法更改。

## 部署

把策略放进系统配置文件：

| 平台    | 文件                                                  |
| ------- | ----------------------------------------------------- |
| macOS   | `/Library/Application Support/opencode/opencode.json` |
| Linux   | `/etc/opencode/opencode.json`                         |
| Windows | `%ProgramData%\opencode\opencode.json`                |

在 macOS 上，你也可以用 MDM 以 `ai.opencode.managed` 域的受管偏好设置部署它们。参见[配置文件位置](../config/index.md#locations)。

```jsonc title="/etc/opencode/opencode.json"
{
  "$schema": "https://opencode.ai/config.json",
  "policies": [{ "action": "integration.use", "resource": "opencode", "effect": "deny" }],
}
```

这些文件中的策略优先于用户和项目配置，因此用户或仓库无法放行你拒绝的内容。参见[优先级](../policies/index.md#precedence)。

## 屏蔽免费模型

拒绝未登录的免费档。其他一切仍然可用，用户可以连接自己的 provider 和账号。

```jsonc
{
  "policies": [{ "action": "integration.use", "resource": "opencode", "effect": "deny" }],
}
```

免费档是未关联账号的 `opencode` 集成。已登录的 Console 账号是 `opencode#<account>`，因此这条声明不影响它们。

Console 工作区也可能提供免费模型。要屏蔽它们：

- 在你自己的工作区中，关闭 Console 的 Models 标签页上的 **Free models**。参见 [OpenCode 模型](../console/providers/index.md#opencode-models)。
- 要在所有账号中隐藏免费模型，请在 OpenCode 服务上设置 `OPENCODE_DISABLE_FREE_MODELS=1`。参见[免费模型](../models/index.md#free-models)。

## 只允许使用你的 Console 工作区

只允许连接你组织的 Console 工作区，其他任何东西都无法连接或使用。

```jsonc
{
  "policies": [
    { "action": "integration.connect", "resource": "*", "effect": "deny" },
    { "action": "integration.connect", "resource": "opencode", "effect": "allow" },
    { "action": "integration.use", "resource": "*", "effect": "deny" },
    { "action": "integration.use", "resource": "opencode#org_01M3CAP8H43Z49CER6NT0Y3ZF1", "effect": "allow" },
  ],
}
```

- `/connect` 只列出 OpenCode Console，因此用户可以登录。
- 只有你的工作区可用。免费档、个人 Console 账号、其他组织、来自环境变量的 API key，以及 `opencode.json` 中的 provider 都会被阻止。
- 你工作区的模型、MCP 服务器和 web 搜索可用。在 Console 中修改它们，无需重新部署策略。

把 `org_01M3CAP8H43Z49CER6NT0Y3ZF1` 替换为你工作区的组织 ID。若要同时在工作区中屏蔽免费模型，请在 Console 中关闭 **Free models**。

## 只允许经过批准的 provider

拒绝所有 provider，然后放行你批准的那些。这个示例只允许一个内部的 OpenAI 兼容网关。

```jsonc
{
  "providers": {
    "company-ai": {
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": { "baseURL": "https://ai.company.example/v1" },
    },
  },
  "policies": [
    { "action": "provider.use", "resource": "*", "effect": "deny" },
    { "action": "provider.use", "resource": "company-ai", "effect": "allow" },
  ],
}
```

即使某人拥有某个 provider 的凭证，被拒绝的 provider 也会被移除。参见 [provider](../policies/index.md#providers)。

## 限制 MCP 服务器和工具

只允许经过批准的 MCP 服务器，并阻止你不希望 agent 运行的工具。

```jsonc
{
  "policies": [
    { "action": "mcp.use", "resource": "*", "effect": "deny" },
    { "action": "mcp.use", "resource": "github", "effect": "allow" },
    { "action": "tool.use", "resource": "shell:git push *", "effect": "deny" },
    { "action": "tool.use", "resource": "read:*/.ssh/*", "effect": "deny" },
  ],
}
```

参见 [MCP 服务器、技能与插件](../policies/index.md#mcp-servers-skills-and-plugins)和[工具](../policies/index.md#tools)。

## 验证是否生效

- 以用户身份运行 `/connect` 和 `/models`，确认只出现你允许的内容。
- 检查服务端日志中的警告。校验失败的声明会被丢弃，其余声明仍然生效。
- 被阻止的工具调用会以 `Blocked by configuration policy` 失败。

## 版本

| 动作                                                                    | 需要版本 |
| ----------------------------------------------------------------------- | -------- |
| `integration.connect`、`integration.use`、`mcp.use`、`skill.use`、`plugin.use` | 2.2.3    |
| `websearch.use`                                                         | 2.2.6    |

较旧的客户端会忽略这些声明。
