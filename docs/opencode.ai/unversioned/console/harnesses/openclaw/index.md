---
source_url: https://opencode.ai/docs/console/harnesses/openclaw
source_hash: sha256:b89f65d22c8d2fa74ee5b7aaeeb80f3324d924fab12c02e867f9e2660427447d
translated_at: 2026-11-29T10:21:45+08:00
translation_version: 1
---

# OpenClaw

[OpenClaw](https://openclaw.ai) 内置了 OpenCode 的按量付费与 Go provider。它会为每个付费或 Go 模型选择正确的 API，并在每次 Go 请求中发送 session ID。免费档的聊天模型需要 OpenCode，从 OpenClaw 调用会返回 HTTP `403`。

> **注意**：[Console CLI](../../harnesses/index.md#console-cli)可以用一条命令配置 OpenClaw，包括工作区的策略、MCP 服务器、技能和指令。运行 `npx @opencode/console setup openclaw`，然后执行 `openclaw gateway restart`。下面的步骤是手工配置。

| Provider      | 套餐          | 模型前缀          |
| ------------- | ------------- | ----------------- |
| `opencode`    | 按量付费      | `opencode/...`    |
| `opencode-go` | Go            | `opencode-go/...` |

Go provider 随 OpenClaw 一起提供。按量付费 provider 是一个插件；如果 `openclaw models list` 中没有它，请安装：

```bash
openclaw plugins install @openclaw/opencode-provider
```

## 登录

从浏览器登录，无需粘贴 key。这需要 OpenClaw 2026.11.7 或更高版本。

```bash
openclaw models auth login --provider opencode-go --method oauth
```

打开 OpenClaw 打印的链接，在 Console 中确认验证码，然后选择一个订阅了 [Go](../../go/index.md) 的工作区。OpenClaw 会自行保存并刷新登录状态。

每个 provider 分别登录。若要使用按量付费模型，也要登录 `opencode`。

```bash
openclaw models auth login --provider opencode --method oauth
```

你也可以在 `openclaw onboard` 过程中选择 **OpenCode Go（浏览器登录）**，或在聊天中使用 `/login`，或在 **Settings › Models › Add account** 中添加。

## 使用 API key

两个 provider 都从 `OPENCODE_API_KEY` 读取同一个 key。创建一个[个人 API key](../../harnesses/index.md#get-an-api-key)并传给 onboarding。

```bash
openclaw onboard --opencode-go-api-key "$OPENCODE_API_KEY"
```

或在 `~/.openclaw/openclaw.json` 中设置。

```json5 title="~/.openclaw/openclaw.json"
{
  env: { vars: { OPENCODE_API_KEY: "oc_sk_..." } },
  agents: { defaults: { model: { primary: "opencode-go/kimi-k3" } } },
}
```

没有订阅 Go 的工作区的 key 仍会列出 Go 的模型，但在该工作区订阅之前，请求这些模型会失败。

## 模型

用 `<provider>/<model-id>` 选择模型，ID 来自 [Console](../../models/index.md#端点)或 [Go](../../go/index.md#端点)表。OpenClaw 从 Console 读取模型列表，因此新模型无需更新即可出现。

```bash
openclaw models list --provider opencode-go
```

为你的 agent 设置默认模型。

```bash
openclaw config set agents.defaults.model.primary "opencode-go/kimi-k3"
```

## Console MCP

用 OAuth 添加 [Console MCP](../../harnesses/index.md#console-mcp)服务器，然后从浏览器登录。在 OpenClaw 2026.12.1 及更高版本上，`openclaw mcp login` 会在 Gateway 运行时执行（旧版本需先停止 Gateway，登录后再启动，或在 **Settings › MCP** 中登录）。

```bash
openclaw mcp set opencode-console '{"url":"https://opencode.ai/console/mcp","transport":"streamable-http","auth":"oauth"}'
openclaw mcp login opencode-console
```
