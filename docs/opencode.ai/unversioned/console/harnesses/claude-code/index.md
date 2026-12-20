---
source_url: https://opencode.ai/docs/console/harnesses/claude-code/
source_hash: sha256:821fe2d741ab44e308178263438068a507433d0cbce56a56f2f6a86511f883ea
translated_at: 2026-12-13T10:35:32+08:00
translation_version: 3
---

# Claude Code

Claude Code 使用 Anthropic Messages API。通过两个环境变量将它指向 Console，即可使用任意付费模型或 Go 模型，包括 GPT、Gemini 和开源模型。对于不接受 Anthropic Messages 的模型，Console 会转换请求。

<Callout>
  [Console CLI](../index.md#console-cli) 只需一条命令即可完成 Claude Code 的配置，包括工作区的策略、MCP 服务器、技能和指令。运行 `npx @opencode/console setup claude-code`，在 Go 工作区上加上 `--go`，让所有别名都留在 Go 上。下面的步骤是手动配置方式。
</Callout>

```bash
export ANTHROPIC_BASE_URL="https://opencode.ai/inference/anthropic"
export ANTHROPIC_AUTH_TOKEN="oc_sk_..."
claude --model claude-sonnet-5-5
```

将 `oc_sk_...` 替换为[个人 API 密钥](../index.md#get-an-api-key)。

## 配置

在 `~/.claude/settings.json` 中设置这些变量，即可在每个会话中使用 Console。将 `opus`、`sonnet` 和 `haiku` 别名映射到 Console 模型，以便 `/model` 和后台任务使用它们。

```json title="~/.claude/settings.json"
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://opencode.ai/inference/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "oc_sk_...",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "claude-opus-5-5",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "claude-sonnet-5-5",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-5-5"
  }
}
```

Claude Code 会在 base URL 后面追加 `/v1/messages`，因此不要写这个路径。运行 `/status` 确认 base URL 和 token 已生效。

<Callout>
  请使用 `ANTHROPIC_AUTH_TOKEN`，而非 `ANTHROPIC_API_KEY`。如果你已登录某个 Claude 账户，请先运行 `/logout`，以免 Claude Code 将该登录凭据发送到 Console。
</Callout>

## Go

使用 Go 的 base URL，以及来自具有 [Go](../../go/index.md) 订阅的工作区的密钥，并让所有别名都指向 [Go 的模型](../../go/index.md#模型)。Claude Code 会在 `haiku` 别名上运行后台任务，因此请给它配一个额度较大的 Go 模型。某个模型的每月 Go 额度用完后，它的请求会被拒绝；若开启了[使用余额](../../go/index.md)，则改为从余额扣费。

```json title="~/.claude/settings.json"
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://opencode.ai/inference/go/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "oc_sk_...",
    "ANTHROPIC_MODEL": "glm-5.3",
    "ANTHROPIC_DEFAULT_OPUS_MODEL": "glm-5.3",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "kimi-k3.1-pro",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "hy4-flash"
  }
}
```

[Console CLI](../index.md#console-cli) 用 `npx @opencode/console setup claude-code --go` 设置相同的别名。

## 模型

使用 [Console](../../models/index.md#端点) 或 [Go](../../go/index.md#端点) 表格中的任意模型 ID。在会话中用 `/model` 切换模型，或为单次运行指定一个模型。

```bash
claude --model kimi-k3
```

## Console MCP

为你的所有项目添加 [Console MCP](../index.md#console-mcp) 服务器。

```bash
claude mcp add --transport http --scope user opencode-console https://opencode.ai/console/mcp
```

在 Claude Code 中运行 `/mcp`，选择 `opencode-console`，然后在浏览器中登录。
