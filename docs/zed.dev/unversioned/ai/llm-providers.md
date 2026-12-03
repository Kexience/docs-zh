---
source_url: https://zed.dev/docs/ai/llm-providers
source_hash: sha256:cadc8ceca6189f9e8881606b844a1d70849d524b506a17d875890d1868e3e2ce
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# LLM 提供方

使用本页选择由哪些模型为 [Zed 智能体](./zed-agent.md)以及其他 Zed 自有的 AI 功能提供支持，包括[行内助手](./inline-assistant.md)、Git 提交信息生成、会话摘要以及类似的模型驱动功能。

模型访问路径不会配置[外部智能体](./external-agents.md)或[终端会话](./terminal-threads.md)。外部智能体和终端会话通常各自掌管其模型访问、认证和配置。

## 选择模型访问路径 {#choose-a-model-access-path}

| 模型访问路径                                                      | 最适合                                                                    | 事实来源                              |
| ----------------------------------------------------------------- | --------------------------------------------------------------------- | ------------------------------------- |
| [使用 Zed 托管的模型](../account/zed-hosted-models.md)            | 你希望模型通过 Zed 计费                                                   | Account & Billing > Zed-Hosted Models |
| [使用 API 访问](./use-api-access.md)                              | 你有提供方的 API 访问权限、额度或按用量计费                                 | Use API Access                        |
| [使用已有订阅](./use-an-existing-subscription.md)                 | 你已经在为 ChatGPT、Claude、Copilot 或其他订阅付费                        | Use an Existing Subscription          |
| [使用网关](./use-a-gateway.md)                                    | 你通过 OpenRouter、Bedrock、Vercel 或类似平台路由请求                      | Use a Gateway                         |
| [使用本地模型](./use-a-local-model.md)                            | 你在本地运行或自托管模型                                                   | Use a Local Model                     |

提供方专属的细节见各设置页面。关于 Zed 智能体、外部智能体和终端会话之间的区别，见[智能体](./agents.md)。

## 编辑预测 {#edit-prediction}

[编辑预测](./edit-prediction.md)在 `edit_predictions` 下有自己独立的提供方设置。本页的 LLM 提供方适用于由模型驱动的 Zed AI 功能，例如 Zed 智能体、行内助手、Git 提交信息生成和会话摘要。

## 兼容 Anthropic 的提供方 {#anthropic-api-compatible}

兼容 Anthropic 的提供方设置已移至[使用 API 访问](./use-api-access.md#anthropic-compatible)。

## 兼容 OpenAI 的提供方 {#openai-api-compatible}

兼容 OpenAI 的提供方设置已移至[使用 API 访问](./use-api-access.md#openai-compatible)。
