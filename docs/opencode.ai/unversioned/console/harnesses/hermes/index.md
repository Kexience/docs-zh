---
source_url: https://opencode.ai/docs/console/harnesses/hermes/
source_hash: sha256:04989d79843ea29bf8076e59d9b82b921a72bd47e2c9ff2d1f3072bc10fc1d78
translated_at: 2026-11-22T10:22:17+08:00
translation_version: 2
---

# Hermes

[Hermes Agent](https://hermes-agent.nousresearch.com) 内置 OpenCode provider，支持按需付费与 Go 两种方案。它会为每个付费模型或 Go 模型自动选择正确的 API。免费档聊天模型必须使用 OpenCode，从 Hermes 调用会返回 HTTP `403`。

<Callout>
  [Console CLI](../index.md#console-cli) 可通过一条命令完成 Hermes 配置，包括工作区的策略、MCP 服务器、技能和指令。运行 `npx @opencode/console setup hermes`。以下步骤为手动配置方式。
</Callout>

| Provider       | Plan          | Key variable           |
| -------------- | ------------- | ---------------------- |
| `opencode-zen` | Pay-as-you-go | `OPENCODE_ZEN_API_KEY` |
| `opencode-go`  | Go            | `OPENCODE_GO_API_KEY`  |

## 配置

运行模型设置，按需付费选择 **OpenCode Zen**，Go 方案选择 **OpenCode Go**。

```bash
hermes model
```

粘贴[个人 API 密钥](../index.md#get-an-api-key)，然后选择模型。Hermes 会将密钥保存到 `~/.hermes/.env`，将所选配置保存到 `~/.hermes/config.yaml`。

```yaml title="~/.hermes/config.yaml"
model:
  provider: opencode-go
  default: kimi-k3
```

<Callout>Go 方案要求每个请求都携带会话 ID。Hermes v0.21.6 及更高版本会自动发送。</Callout>

## 模型

使用 [Console](../../models/index.md#endpoints) 或 [Go](../../go/index.md#endpoints) 表格中的模型 ID，无需添加前缀。可在会话中用 `/model` 切换模型，或为单次运行指定模型。

```bash
hermes chat --provider opencode-zen --model claude-sonnet-5-5
```

## Console MCP

通过 OAuth 添加 [Console MCP](../index.md#console-mcp) 服务器，然后在浏览器中登录。

```bash
hermes mcp add opencode-console --url https://opencode.ai/console/mcp --auth oauth
hermes mcp login opencode-console
```

或者将其添加到 `~/.hermes/config.yaml`，并在会话中运行 `/reload-mcp`。

```yaml title="~/.hermes/config.yaml"
mcp_servers:
  opencode-console:
    url: https://opencode.ai/console/mcp
    auth: oauth
```
