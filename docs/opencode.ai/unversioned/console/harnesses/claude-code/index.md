---
source_url: https://opencode.ai/docs/console/harnesses/claude-code/
source_hash: sha256:cbde644bf5600c3db48b9e6e34efd27ba2e53d2691d589e16a70c3a0155a2ed2
translated_at: 2026-11-22T10:22:17+08:00
translation_version: 2
---

# Claude Code

Claude Code 使用 Anthropic Messages API。通过两个环境变量将它指向 Console，即可使用任意付费模型或 Go 模型，包括 GPT、Gemini 和开源模型。对于不接受 Anthropic Messages 的模型，Console 会转换请求。

<Callout>
  [Console CLI](../index.md#console-cli) 只需一条命令即可完成 Claude Code 的配置，包括工作区的策略、MCP 服务器、技能和指令。运行 `npx @opencode/console setup claude-code`。下面的步骤是手动配置方式。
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

使用 Go 的 base URL，以及来自具有 [Go](../../go/index.md) 订阅的工作区的密钥。

```json title="~/.claude/settings.json"
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://opencode.ai/inference/go/anthropic",
    "ANTHROPIC_AUTH_TOKEN": "oc_sk_...",
    "ANTHROPIC_DEFAULT_SONNET_MODEL": "minimax-m3",
    "ANTHROPIC_DEFAULT_HAIKU_MODEL": "claude-haiku-5-5"
  }
}
```

## 模型

使用 [Console](../../models/index.md#endpoints) 或 [Go](../../go/index.md#endpoints) 表格中的任意模型 ID。在会话中用 `/model` 切换模型，或为单次运行指定一个模型。

```bash
claude --model gpt-6.1-sol
```

## Console MCP

为你的所有项目添加 [Console MCP](../index.md#console-mcp) 服务器。

```bash
claude mcp add --transport http --scope user opencode-console https://opencode.ai/console/mcp
```

在 Claude Code 中运行 `/mcp`，选择 `opencode-console`，然后在浏览器中登录。
