---
source_url: https://zed.dev/docs/ai/use-an-existing-subscription
source_hash: sha256:ae45965c33f62da2bea4d1c3f63e138a6e0add0f074420b5675fa4fed9f1ee96
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 使用已有订阅

当你已经为某个 AI 产品付费并想了解它如何融入 Zed 时，请使用本页。

有些订阅可以作为 Zed 的模型提供方使用。另一些则通过外部智能体或终端 CLI 使用。

| 订阅                          | Zed AI 功能                                            | 通过 ACP 的外部智能体                   | 终端会话                       | 备注                                                             |
| ----------------------------- | ---------------------------------------------------- | ------------------------------------- | ------------------------------ | ---------------------------------------------------------------- |
| Zed Pro、Business 或 Student  | [Zed 托管的模型](../account/zed-hosted-models.md)     | 否                                    | 否                             | 通过 Zed 计费                                                    |
| ChatGPT Plus / Pro            | ChatGPT Subscription                                  | 在受支持处使用 Codex                  | Codex CLI                      | 在 Zed 中用 OpenAI 登录；与 OpenAI API 密钥相互独立              |
| Claude Pro / Max              | 无直接的 Zed LLM 提供方路径                            | Claude Agent                          | Claude Code                    | 与 Anthropic API 密钥相互独立                                    |
| GitHub Copilot                | GitHub Copilot Chat；Copilot 编辑预测                  | 在受支持处使用 Copilot 智能体          | 在受支持处使用 CLI             | 需要 Copilot/Copilot Chat 认证                                   |
| OpenCode Zen / Go             | OpenCode 提供方                                       | 在受支持处使用 OpenCode 智能体         | `opencode` CLI                 | 需要 OpenCode API 密钥；订阅影响可用模型                         |
| Cursor 订阅                   | 无 Zed LLM 提供方路径                                 | 在受支持处使用 Cursor 外部智能体       | 在受支持处使用 Cursor CLI/TUI  | 请使用智能体/CLI 路径，而非 Zed LLM 提供方设置                   |

## ChatGPT Plus / Pro {#chatgpt}

ChatGPT Plus 和 Pro 可以通过 Zed 的 ChatGPT Subscription 提供方使用。在 Zed 中用 OpenAI 登录即可；无需单独的 OpenAI API 密钥。

OpenAI API 访问是独立的。如果你有 OpenAI API 额度或 API 账单，请使用[使用 API 访问](./use-api-access.md#openai)。

## Claude Pro / Max {#claude}

Claude Pro 和 Max 订阅与 Anthropic API 额度是独立的。如果你想获得由订阅支撑的 Claude 行为，请在受支持的地方使用 Claude Agent 或 Claude Code。

如需 Anthropic API 访问，请使用[使用 API 访问](./use-api-access.md#anthropic)。

更多背景见 [What Anthropic's New Claude Billing Means for Zed Users](https://zed.dev/blog/anthropic-subscription-changes)。

## GitHub Copilot {#github-copilot}

在受支持的地方，GitHub Copilot 可以作为 Copilot Chat 模型提供方用于 Zed AI 功能。Copilot 也可以用于[编辑预测](./edit-prediction.md)。

如果你使用 Copilot 智能体或 CLI，那套设置由 Copilot 掌管。见[外部智能体](./external-agents.md)和[终端会话](./terminal-threads.md)。

### GitHub Copilot Enterprise {#copilot-enterprise}

要用你的企业实例进行 Copilot Chat 和编辑预测，请把以下内容添加到你的设置文件（[如何编辑](https://zed.dev/docs/configuring-zed#settings-files)）：

```json 
{
  "copilot": {
    "enterprise_uri": "https://your.enterprise.domain"
  }
}
```

把 `"https://your.enterprise.domain"` 替换为你的 GitHub Enterprise 管理员提供的 URL（例如 `https://foo.ghe.com`）。

该设置也控制 [Copilot 编辑预测](./edit-prediction.md#using-github-copilot-enterprise)。

## OpenCode Zen / Go {#opencode}

OpenCode 是 Zed 中的一等语言模型提供方。如果你把 Zen 或 Go 视为你的 OpenCode 订阅，Zed 的设置路径仍然是[使用 API 访问](./use-api-access.md#opencode)：输入 OpenCode API 密钥，然后选择要显示哪些 OpenCode 模型。Zed 不会用 OAuth 登录 OpenCode，也不会直接检测你的订阅。

## Cursor {#cursor}

Cursor 订阅不会配置 Zed 的 LLM 提供方设置。请在受支持的地方使用 Cursor 外部智能体或 Cursor CLI/TUI。

## 通过智能体运行框架使用的订阅 {#agent-harnesses}

有些运行框架、CLI 和外部智能体可以通过它们自己的流程认证 ChatGPT、Claude、Copilot 或其他订阅。在这些情况下，Zed 承载外部智能体或终端会话，而由该运行框架掌管认证和模型行为。

Pi Coding Agent 就是一个例子：Pi 是运行框架，而不是订阅。请在 Pi 中配置提供方认证。

## DeepSeek {#deepseek}

DeepSeek 的付费使用、充值和 API 账单在 Zed 中属于 API 访问，而不是订阅登录。请使用[使用 API 访问](./use-api-access.md#deepseek)。
