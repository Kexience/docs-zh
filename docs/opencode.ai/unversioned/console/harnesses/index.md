---
source_url: https://opencode.ai/docs/console/harnesses/
source_hash: sha256:56af2f4a8dc31b0465156d8d7eb94cf2fe14347e5669ed71622e731fbc913654
translated_at: 2026-11-29T10:21:28+08:00
translation_version: 3
---

# 运行框架

Console 可与 OpenCode 之外的其他编码 agent 配合使用。使用 API 密钥将运行框架指向 Console 网关，即可使用任何付费模型或 Go 模型，用量会像其他请求一样计入你的工作区账单。

| Harness                                       | Pay-as-you-go | Go        | MCP |
| --------------------------------------------- | ------------- | --------- | --- |
| [Claude Code](claude-code/index.md) | 是            | 是        | 是  |
| [Codex](codex/index.md)             | 是            | 是        | 是  |
| [Hermes](hermes/index.md)           | 内置          | 内置      | 是  |
| [OpenClaw](openclaw/index.md)       | 插件          | 内置      | 是  |
| [Pi](pi/index.md)                   | 内置          | 内置      | 是  |
| [Raycast](raycast/index.md)         | 扩展          | 扩展      | 是  |

免费套餐的聊天模型只能在 OpenCode 内使用。其他运行框架即使持有 Console API 密钥，访问这些模型也会收到 HTTP `403`。请使用付费模型或 Go 订阅。

## Console CLI

[Console CLI](https://github.com/anomalyco/opencode-console-cli) 可通过一条命令将运行框架连接到你的工作区。它需要 Node.js 22 或更高版本。

| Harness          | Command                                        |
| ---------------- | ---------------------------------------------- |
| Claude Code      | `npx @opencode/console setup claude-code`      |
| Codex            | `npx @opencode/console setup codex`            |
| Hermes           | `npx @opencode/console setup hermes`           |
| OpenClaw         | `npx @opencode/console setup openclaw`         |
| Pi               | `npx @opencode/console setup pi`               |
| DeepSeek Harness | `npx @opencode/console setup deepseek-harness` |

浏览器会打开 Console，你可在其中批准登录并选择工作区。随后，运行框架会获得

- 工作区的模型，通过 Console 提供
- 工作区的策略，在每次工具调用前检查
- 工作区的 MCP 服务器、技能和指令

CLI 会让运行框架与工作区保持同步，并会自我更新。

如需保留运行框架自身的登录和模型（例如 Claude 或 ChatGPT 订阅），请添加 `--keep-provider`。该运行框架仍会获得工作区的策略、MCP 服务器、技能和指令。此功能适用于 Claude Code、Codex、Hermes 和 OpenClaw。

```bash
npx @opencode/console setup codex --keep-provider
```

如需手动设置运行框架，或设置 CLI 未覆盖的运行框架，请使用 API 密钥和下面的基础 URL。

## 获取 API 密钥

运行框架使用 Console API 密钥进行身份验证。最快的方式是使用[个人 API 密钥](../api/index.md#personal-api-keys)，它会以你的身份调用模型。

1. 在 [Console](../index.md) 的账户菜单中打开 **Account**。
2. 在 **Personal API keys** 下，点击 **Add API key**。
3. 选择工作区，为密钥命名，然后点击 **Create**。
4. 复制密钥。它只显示一次。

```text
oc_sk_1a2b3c4d5e6f_...
```

用量会计入你的[成员预算](../budgets/index.md#member-budgets)。按量付费请使用来自有额度工作区的密钥；使用 Go 时，请使用来自已订阅 [Go](../go/index.md) 的工作区的密钥。

对于共享机器或 CI，所有者和管理员可以改为创建[服务账户](../api/index.md#service-accounts)密钥，这样用量就不会与某个人绑定。

## 基础 URL

按量付费和 Go 使用不同的基础 URL 提供服务。请使用与你的套餐相匹配的那个。

| Plan          | Base URL                           |
| ------------- | ---------------------------------- |
| Pay-as-you-go | `https://opencode.ai/inference`    |
| Go            | `https://opencode.ai/inference/go` |

在基础 URL 后追加运行框架所用 API 的路径。每个 API 都可为所有付费和 Go 文本模型提供服务：当模型支持该 API 时，Console 会将请求发送到模型自己的端点，否则会进行转换。

| API                     | Path                                            |
| ----------------------- | ----------------------------------------------- |
| OpenAI Responses        | `/openai/v1/responses`                          |
| OpenAI Chat Completions | `/openai/v1/chat/completions`                   |
| Anthropic Messages      | `/anthropic/v1/messages`                        |
| Gemini                  | `/google/v1beta/models/<model>:generateContent` |

```text
https://opencode.ai/inference/go/openai/v1/chat/completions
```

## 会话

每次请求都发送稳定的会话 ID，以便 Console 一致地路由对话并复用其提示词缓存。Go [要求提供它](../go/index.md#where-can-i-use-it)。

```text
x-opencode-session: ses_...
```

Console 也可识别 Claude Code、Codex、Hermes 和 Pi 发送的原生会话标头，而 OpenClaw 自己就会发送 `x-opencode-session`，因此它们都无需额外配置。

## Console MCP

支持 MCP 的运行框架可以通过 Console MCP 服务器管理你的工作区。它使用带动态客户端注册的 OAuth，因此你只需在浏览器中登录，而无需粘贴密钥。

```text
https://opencode.ai/console/mcp
```

每个运行框架页面都会说明如何添加它。当你的工作区启用该服务器时，OpenCode 会自动将其添加为 `opencode_console`，并在首次使用时要求你从浏览器登录。
