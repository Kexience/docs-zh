---
source_url: https://opencode.ai/docs/policies/
source_hash: sha256:d56bc1453ddd5e6d26d86efec6af16c273e5c4a29c1cbec11683d0331cb3196c
translated_at: 2026-12-13T10:35:32+08:00
translation_version: 4
---

# 策略

策略决定 OpenCode 是否可以针对命名资源执行某个操作。策略在 `policies` 下编写，也可以由已连接的 [OpenCode Console](../console/index.md) 工作区下发。

策略与[权限](../permissions/index.md)相互独立。权限是每个 agent 的工具规则，可以 `allow`、`deny` 或 `ask`。策略是二元的，从不提示，并且只会收紧权限和 provider 原本允许的范围。

## 配置

要全局拒绝某个 provider，请在 `opencode.jsonc` 中添加一条语句：

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "policies": [{ "action": "provider.use", "resource": "openai", "effect": "deny" }],
}
```

被拒绝的 provider 会从目录和模型选择中消失，即使它拥有有效凭据。

较早版本从 `experimental.policies` 读取策略。该键仍然有效，并会合并到 `policies`：

```jsonc
{
  "experimental": {
    "policies": [{ "action": "provider.use", "resource": "openai", "effect": "deny" }],
  },
}
```

## 语句

每条语句有三个字段：

| 字段       | 值                                                                                                                          | 含义                                    |
| ---------- | --------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- |
| `action`   | `provider.use`, `tool.use`, `integration.connect`, `integration.use`, `mcp.use`, `skill.use`, `plugin.use`, `websearch.use`, `experimental.server.pair` | 被控制的操作                            |
| `resource` | string or wildcard pattern                                                                                                  | 语句适用的对象；取决于 action           |
| `effect`   | `allow`, `deny`                                                                                                             | 该语句匹配时的决定                      |

未通过校验的语句会被丢弃，并在服务器日志中记录一条警告，列表中的其余语句仍然生效。编辑 `deny` 后请检查日志。

## 匹配

资源使用与权限相同的整值通配符：`*` 匹配零个或多个字符，`?` 匹配一个字符。

```jsonc
{
  "policies": [{ "action": "provider.use", "resource": "company-*", "effect": "deny" }],
}
```

这会拒绝 `company-us` 和 `company-eu`。以 ` *` 结尾的模式也会匹配不带参数的值，因此 `shell:git push *` 也覆盖单独的 `git push`。

## 顺序

当多条语句匹配时，最后一条生效。没有特异性规则，因此请将宽泛的语句放在前面，将例外放在后面。如果没有任何语句匹配，则允许该操作。

```jsonc
{
  "policies": [
    { "action": "provider.use", "resource": "*", "effect": "deny" },
    { "action": "provider.use", "resource": "anthropic", "effect": "allow" },
  ],
}
```

只有 Anthropic 保持可用。

## Provider

`provider.use` 控制 provider 是否可用。资源是 provider ID：`anthropic`、`openai`、`opencode`，或来自 [`providers`](../providers/index.md) 的自定义 ID。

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

`providers` 条目配置端点；这些语句使其成为 OpenCode 唯一会使用的 provider。无论 provider 是通过何种方式被识别——目录数据、环境变量、已保存账户、内置插件或配置——策略都会生效。

请使用 `provider.use`，而不要使用 V1 的 `enabled_providers` 和 `disabled_providers` 列表。V1 文件仍会加载；请参阅[从 V1 迁移](../migrate-v1/index.md#supported-fields-without-direct-native-equivalents)。

## 工具

`tool.use` 语句会硬拒绝[权限](../permissions/index.md)检查。资源是 `<action>:<value>`，会与工具检查的每个资源进行匹配。

```jsonc
{
  "policies": [
    { "action": "tool.use", "resource": "shell:git push *", "effect": "deny" },
    { "action": "tool.use", "resource": "edit:*.env", "effect": "deny" },
    { "action": "tool.use", "resource": "webfetch:*", "effect": "deny" },
  ],
}
```

被拒绝的检查会以 `Blocked by configuration policy` 失败，而不是弹出提示。它在 agent 规则和已保存的批准之后应用，因此会同时覆盖 `ask` 和“始终允许”批准。

| 模式                         | 阻止的操作                                  |
| ---------------------------- | ------------------------------------------- |
| `shell:*`                    | 每条 shell 命令                             |
| `read:*/.ssh/*`              | 读取 SSH 材料                               |
| `external_directory:*`       | 在 Location 或 worktree 之外的任何访问      |
| `subagent:general`           | 启动一个 subagent                           |
| `github_delete_repository:*` | 一个 MCP 工具                               |
| `*`                          | 所有尚未被拒绝的内容                        |

带 `allow` 的 `tool.use` 语句从不会授予访问权限。它只会解除先前更宽泛的 `deny`，之后由 agent 自身的规则决定。

```jsonc
{
  "policies": [
    { "action": "tool.use", "resource": "shell:*", "effect": "deny" },
    { "action": "tool.use", "resource": "shell:git status *", "effect": "allow" },
  ],
}
```

`git status` 会回退到 agent 的 `shell` 规则；其他所有命令都会被阻止。

## 集成

集成是你在 `/connect` 中连接的任何内容：OpenCode Console（`opencode`）、诸如 `anthropic` 的 provider、诸如 `exa` 的 Web 搜索服务，或诸如 `https://ai.acme.com` 的知名配置来源。登录 MCP 服务器不受集成策略影响；请使用 `mcp.use` 控制 MCP 服务器。

`integration.connect` 控制 `/connect` 列出哪些集成以及哪些集成可以连接。资源是集成 ID。

`integration.use` 控制集成提供的所有内容：其 provider 和模型、其 Web 搜索，以及 Console 工作区或知名来源下发的 MCP 服务器和配置。资源是 `<integration>#<account>`，其中 account 是已连接的组织或账户 ID，例如 `opencode#org_01M3CAP8H43Z49CER6NT0Y3ZF1`。没有已连接账户时，资源就是集成 ID 本身：未登录的免费层是 `opencode`，`ANTHROPIC_API_KEY` 环境变量是 `anthropic`，来自 `opencode.json` 的 provider 则是其 provider ID。

此 MDM 策略要求仅使用一个 Console 工作区，除此之外不允许其他内容。更多示例请参阅[企业版](https://opencode.ai/enterprise)：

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

`/connect` 仅提供 Console，以便成员登录。免费层、个人 Console 账户、其他组织、环境 API 密钥以及来自 `opencode.json` 的 provider 均不可用。该工作区的 provider、MCP 服务器和 Web 搜索可以正常工作，并且在 Console 中更改它们不需要新的 MDM 描述文件。

只有受管策略才能阻止集成下发 MCP 服务器和配置；无论是否阻止，集成自身的策略仍会继续生效。

## MCP 服务器、技能和插件

| 操作         | 资源                                                              |
| ------------ | ----------------------------------------------------------------- |
| `mcp.use`    | 按配置名称指定的 [MCP 服务器](../mcp-servers/index.md)                       |
| `skill.use`  | 按 ID 指定的[技能](../skills/index.md)                                       |
| `plugin.use` | 按不带版本号的包名或绝对路径指定的[插件](../plugins/index.md)                |

```jsonc
{
  "policies": [
    { "action": "mcp.use", "resource": "*", "effect": "deny" },
    { "action": "mcp.use", "resource": "github", "effect": "allow" },
    { "action": "plugin.use", "resource": "opencode-acme-cli", "effect": "deny" },
  ],
}
```

被拒绝的 MCP 服务器或技能会被移除，被拒绝的插件不会被加载，无论它们是如何配置的。

Git 插件或 URL 插件按其来源的精确写法放行，即 npm 记录的形式：`https://github.com/acme/plugin` 记录为 `git+https://github.com/acme/plugin.git`，`acme/plugin` 记录为 `github:acme/plugin`。通配符无法放行它们，因为覆盖 URL 的通配符不是安全的边界，只有单独的 `*` 可以。`file:` 或其他本地插件按绝对路径匹配，npm 别名按其安装的包匹配。`deny` 也会匹配配置中写下的插件写法。

### 从 `integration.use` 升级

在 OpenCode 2.2.3 之前，`integration.use` 通过 `mcp:`、`skill:` 或 `plugin:` 前缀覆盖 MCP 服务器、技能和插件。带前缀的语句仍会加载，并会转换为 `mcp.use`、`skill.use` 或 `plugin.use`。

不带上述任一前缀的语句（包括单独的 `*`）现在改为适用于集成。例如下面这种宽泛的拒绝：

```jsonc
{ "action": "integration.use", "resource": "*", "effect": "deny" }
```

不再阻止 MCP 服务器、技能或插件。相反，它会阻止所有 provider（包括免费层），除非后续语句允许某个集成。要保留旧含义，请将其替换为：

```jsonc
{
  "policies": [
    { "action": "mcp.use", "resource": "*", "effect": "deny" },
    { "action": "skill.use", "resource": "*", "effect": "deny" },
    { "action": "plugin.use", "resource": "*", "effect": "deny" },
  ],
}
```

例外也以相同方式迁移：`integration.use` `mcp:github` 变为 `mcp.use` `github`，`skill:team:review` 变为 `skill.use` `team:review`。

低于 2.2.3 的客户端会忽略 `integration.connect`、`integration.use`（按新含义）、`mcp.use`、`skill.use` 和 `plugin.use`，因此凡是要依赖这些功能的地方，请要求使用 2.2.3 或更高版本。

## Web 搜索

`websearch.use` 控制 `websearch` 工具可以使用的 Web 搜索 provider。资源是 provider ID：对于来自 Console 的 OpenCode Web Search，是 `opencode`；对于内置 provider，例如 `exa`、`firecrawl`、`parallel`、`tavily` 或 `tinyfish`；或者是插件添加的 provider 的 ID。

```jsonc
{
  "policies": [
    { "action": "websearch.use", "resource": "*", "effect": "deny" },
    { "action": "websearch.use", "resource": "opencode", "effect": "allow" },
  ],
}
```

被拒绝的 provider 会被移除，即使它们无需 API 密钥即可工作，例如 Exa 和 TinyFish。当所有 provider 都被拒绝时，将不再提供 `websearch` 工具。低于 2.2.6 的客户端会忽略 `websearch.use`。

## 远程访问

`experimental.server.pair` 搭配资源 `*` 和 `deny`，可关闭对后台服务的远程访问。OpenCode 会拒绝配对链接、已经配对的设备以及其他机器的连接，也不再启动 `opencode pair --remote` 的隧道。同一台机器上的 CLI、桌面应用和编辑器仍可正常工作。

```jsonc
{
  "policies": [{ "action": "experimental.server.pair", "resource": "*", "effect": "deny" }],
}
```

把它放进受管配置，可从服务启动那一刻起生效并阻止隧道启动。Console 工作区策略在启动后异步加载，因此加载后会拒绝配对、已配对会话和非回环连接，但不会阻止隧道启动。修改受管配置后运行 `opencode service restart`，以停掉正在运行的隧道并关闭已打开的连接。

## 优先级

普通设置中，最近的配置胜出。策略则相反：来自更宽泛配置的语句会更晚求值，因此会覆盖更窄的配置。受管配置和已连接的 Console 始终优先于用户和项目文件。

| 优先级      | 来源                                                                                                           |
| ----------- | -------------------------------------------------------------------------------------------------------------- |
| 1（最高）   | macOS 受管偏好设置（`/Library/Managed Preferences/ai.opencode.managed.plist`）                                 |
| 2           | 系统 `opencode.json(c)`（`/Library/Application Support/opencode`、`/etc/opencode`、`%ProgramData%\opencode`） |
| 3           | 已连接的 OpenCode Console 工作区                                                                               |
| 4           | 全局 `~/.config/opencode/opencode.json(c)`                                                                     |
| 5           | 直接 `opencode.json(c)`；外层目录优先于内层目录                                                                |
| 6（最低）   | `.opencode/opencode.json(c)`；外层目录优先于内层目录                                                           |

仓库无法重新启用你在全局拒绝的 provider：

```jsonc title="~/.config/opencode/opencode.jsonc"
{
  "policies": [{ "action": "provider.use", "resource": "openai", "effect": "deny" }],
}
```

```jsonc title="project/opencode.jsonc"
{
  "policies": [{ "action": "provider.use", "resource": "openai", "effect": "allow" }],
}
```

`openai` 仍保持被拒绝。在同一个文件中，语句保持书写顺序。
## Console

[OpenCode Console](../console/index.md) 上的工作区会把其 Providers 和 Tools 策略编译成工作区配置中的常规 `policies` 语句。OpenCode 合并该配置的方式，类似于对待一个权限仅次于托管首选项和系统文件的配置文件，因此组织的 `deny` 无法被仓库或用户的 `allow` 解除，而组织的 `allow` 可以解除权限更低的 `deny`。托管首选项和系统文件仍然会覆盖工作区。

这些语句产生的拒绝会指明工作区：

```text
Blocked by Acme's policy
```

语句跟随已连接的账户。

| 事件                        | 结果                                               |
| --------------------------- | -------------------------------------------------- |
| Console 策略变更            | 在下次获取时应用，大约每五分钟一次                 |
| 切换到另一个工作区          | 语句替换为该工作区的语句                           |
| 断开连接                    | 语句被清除                                         |
| Console 无法访问            | 该连接的最后一批语句继续保持生效                   |

Console 插件和 policy 插件无法通过 `plugins` 禁用；请参阅[插件控制](../plugins/index.md#control)。

<Callout type="note">
  策略不会配置端点或凭据，也无法让不可用的 provider 变得可用。策略同样不会对插件代码进行沙箱隔离：被拒绝的 provider 是在正常的 provider 和模型路径上被拦截的。
</Callout>
