---
source_url: https://opencode.ai/docs/console/harnesses/pi/
source_hash: sha256:6b02e92baf80ab00223960b331db908e82079c7dea7d06fe2dfd906e8eb2c2b8
translated_at: 2026-11-22T10:22:17+08:00
translation_version: 2
---

# Pi

[Pi](https://pi.dev) 内置 OpenCode provider，支持按量付费和 Go。它会为每个付费模型或 Go 模型选择正确的 API。免费额度聊天模型需要 OpenCode，Pi 会返回 HTTP `403`。

<Callout>
  [Console CLI](../index.md#console-cli) 用一条命令即可完成 Pi 的配置，包括工作区的策略、MCP 服务器、技能和指令。运行 `npx @opencode/console setup pi`。以下步骤为手动配置方式。
</Callout>

| Provider      | Plan          |
| ------------- | ------------- |
| `opencode`    | Pay-as-you-go |
| `opencode-go` | Go            |

## 配置

两个 provider 都从 `OPENCODE_API_KEY` 读取密钥。请先创建一个[个人 API 密钥](../index.md#get-an-api-key)。

```bash
export OPENCODE_API_KEY="oc_sk_..."
pi --model opencode/claude-sonnet-5-5
```

也可以在 Pi 中运行 `/login` 并选择 provider。Pi 会将密钥保存在 `~/.pi/agent/auth.json`。

```text
/login opencode
```

## Go

使用 `opencode-go` provider，密钥需来自订阅了 [Go](../../go/index.md) 的工作区。

```bash
pi --model opencode-go/kimi-k3
```

## 模型

按 `<provider>/<model-id>` 的形式选择模型，ID 取自 [Console](../../models/index.md#endpoints) 或 [Go](../../go/index.md#endpoints) 表格。用 `--list-models` 列出 Pi 已知的模型。

```bash
pi --list-models opencode-go
```

在 `~/.pi/agent/settings.json` 中设置默认值，或在 `/model` 选择器中按 `Ctrl+S`。

```json title="~/.pi/agent/settings.json"
{
  "defaultProvider": "opencode-go",
  "defaultModel": "kimi-k3"
}
```

当新的 Console 模型尚未出现时，运行 `pi update --models`。

## Console MCP

Pi v0.99.0 及更高版本支持 MCP。添加 [Console MCP](../index.md#console-mcp) 服务器，然后在浏览器中登录。

```bash
pi mcp add opencode-console --url https://opencode.ai/console/mcp
pi mcp login opencode-console
```
