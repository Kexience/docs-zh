---
source_url: https://opencode.ai/docs/console/harnesses/codex/
source_hash: sha256:b4a06f95bb75b1fb1c14222b6ef295784f28955472f89d41e310d98ffca1210c
translated_at: 2026-11-22T10:22:17+08:00
translation_version: 2
---

# Codex

Codex 使用 OpenAI Responses API。将其指向 Console，即可使用任何付费模型或 Go 模型，包括 Claude、Gemini 和开放模型。对于不接受 Responses 的模型，Console 会转换请求。

<Callout>
  [Console CLI](../index.md#console-cli) 可通过一条命令完成 Codex 的设置，包括工作区的策略、MCP 服务器、技能和指令。运行 `npx @opencode/console setup codex`。以下步骤将手动完成设置。
</Callout>

## 配置

在 `~/.codex/config.toml` 中将 Console 添加为模型 provider，并将其设为默认。

```toml title="~/.codex/config.toml"
model = "gpt-6.1-sol"
model_provider = "opencode"

[model_providers.opencode]
name = "OpenCode Console"
base_url = "https://opencode.ai/inference/openai/v1"
env_key = "OPENCODE_API_KEY"
wire_api = "responses"
```

Codex 会在 base URL 后追加 `/responses`，并从 `env_key` 读取密钥。创建一个[个人 API 密钥](../index.md#get-an-api-key)，然后将其导出。

```bash
export OPENCODE_API_KEY="oc_sk_..."
codex
```

<Callout>
  Codex 仅从 `~/.codex/config.toml` 读取模型 provider。项目的 `.codex/config.toml` 无法设置它们。
</Callout>

## Go

使用 Go 的 base URL，以及来自具有 [Go](../../go/index.md) 订阅的工作区的密钥。

```toml title="~/.codex/config.toml"
model = "kimi-k3"
model_provider = "opencode-go"

[model_providers.opencode-go]
name = "OpenCode Go"
base_url = "https://opencode.ai/inference/go/openai/v1"
env_key = "OPENCODE_API_KEY"
wire_api = "responses"
```

## 模型

将 `model` 设置为 [Console](../../models/index.md#endpoints) 或 [Go](../../go/index.md#endpoints) 表格中的任意模型 ID。可使用 `--model` 在单次运行中覆盖它。

```bash
codex --model claude-sonnet-5-5
```

对于其自有目录之外的模型，Codex 不知道其上下文窗口或推理设置。它会为这些模型使用通用默认值，并输出警告；你可以忽略该警告。

## 配置档案

通过配置档案，可让按量付费和 Go 并存。在 `~/.codex/config.toml` 中定义两个 provider，然后添加一个用于切换到 Go 的配置档案文件。

```toml title="~/.codex/go.config.toml"
model = "kimi-k3"
model_provider = "opencode-go"
```

```bash
codex --profile go
```

## Console MCP

添加 [Console MCP](../index.md#console-mcp) 服务器，并从浏览器登录。

```bash
codex mcp add opencode-console --url https://opencode.ai/console/mcp
```

如果登录没有自动开始，请自行运行。

```bash
codex mcp login opencode-console
```
