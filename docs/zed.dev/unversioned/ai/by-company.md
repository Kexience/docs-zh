---
source_url: https://zed.dev/docs/ai/by-company
source_hash: sha256:6e8b291b7af57563393797d7f40b26a750fe47cfbbb072ba59483214fe5e8f5e
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 按公司查找 AI

当你知道想在 Zed 中使用哪家公司、哪种订阅、提供方、智能体或 CLI 时，使用本页。

详细配置请按 `Setup` 列中的链接操作。本页只回答"该走哪条路"的问题，不能替代各个配置页面。

## Zed {#zed}

| 路径                 | 支持级别      | 你能得到什么                      | 账户 / 账单             | 配置                                                 |
| -------------------- | ------------- | --------------------------------- | ----------------------- | ---------------------------------------------------- |
| Zed 托管模型         | 内置于 Zed    | 为 Zed AI 功能提供的托管模型      | 通过 Zed 计费           | [Zed 托管模型](../account/zed-hosted-models.md)     |
| Zeta 编辑预测        | 内置于 Zed    | 输入时的编辑预测                  | 由套餐额度包含          | [编辑预测](./edit-prediction.md)                     |

## OpenAI / ChatGPT / Codex {#openai-chatgpt-codex}

| 路径                 | 支持级别     | 你能得到什么                                          | 账户 / 账单           | 配置                                                                      |
| -------------------- | ------------ | ----------------------------------------------------- | --------------------- | ------------------------------------------------------------------------- |
| ChatGPT 订阅         | 在 Zed 中配置 | 由订阅支持、供 Zed AI 功能使用的 OpenAI 模型         | ChatGPT Plus 或 Pro   | [使用现有订阅](./use-an-existing-subscription.md#chatgpt)                 |
| OpenAI API           | 在 Zed 中配置 | 通过 API 访问的 OpenAI 模型                          | OpenAI API 账单       | [使用 API 访问](./use-api-access.md#openai)                               |
| 通过 ACP 的 Codex    | 在 Zed 中托管 | 外部智能体会话中的 Codex                             | 由 Codex/OpenAI 拥有  | [外部智能体](./external-agents.md#codex-cli)                              |
| Codex CLI            | 在终端中运行 | 终端会话中原生的 Codex CLI 体验                       | 由 Codex/OpenAI 拥有  | [终端会话](./terminal-threads.md)                                         |

## Anthropic / Claude / Claude Code {#anthropic-claude}

| 路径                 | 支持级别     | 你能得到什么                                        | 账户 / 账单                            | 配置                                                 |
| -------------------- | ------------ | --------------------------------------------------- | -------------------------------------- | ---------------------------------------------------- |
| Anthropic API        | 在 Zed 中配置 | 通过 API 访问的 Claude 模型                        | Anthropic API 账单                     | [使用 API 访问](./use-api-access.md#anthropic)       |
| 通过 ACP 的 Claude Agent | 在 Zed 中托管 | 外部智能体会话中的 Claude                      | 由 Claude/Anthropic 拥有               | [外部智能体](./external-agents.md#claude-agent)      |
| Claude Code CLI      | 在终端中运行 | 终端会话中原生的 Claude Code 体验                   | Claude 订阅或 Claude Code 认证         | [终端会话](./terminal-threads.md)                    |

Claude Pro 和 Max 订阅与 Anthropic API 额度是分开的。如果你想要 Claude 订阅额度那样的行为，请在受支持的地方使用 Claude Agent 或 Claude Code。见[使用现有订阅](./use-an-existing-subscription.md#claude)。

## Google / Gemini / Gemini CLI {#google-gemini}

| 路径          | 支持级别                         | 你能得到什么                                      | 账户 / 账单           | 配置                                                                                          |
| ------------- | -------------------------------- | ------------------------------------------------- | --------------------- | --------------------------------------------------------------------------------------------- |
| Google AI API | 在 Zed 中配置                    | 通过 API 访问的 Gemini 模型                      | Google AI API 账单    | [使用 API 访问](./use-api-access.md#google-ai)                                                |
| Gemini CLI    | 在 Zed 中托管或在终端中运行      | 作为外部智能体或原生 CLI/TUI 的 Gemini CLI        | 由 Gemini CLI 拥有    | [外部智能体](./external-agents.md#gemini-cli)、[终端会话](./terminal-threads.md)             |

## GitHub / Copilot {#github-copilot}

| 路径                    | 支持级别     | 你能得到什么                                          | 账户 / 账单                 | 配置                                                                             |
| ----------------------- | ------------ | ----------------------------------------------------- | --------------------------- | -------------------------------------------------------------------------------- |
| GitHub Copilot Chat     | 在 Zed 中配置 | 供 Zed AI 功能使用的 Copilot Chat 模型               | GitHub Copilot/Copilot Chat | [使用现有订阅](./use-an-existing-subscription.md#github-copilot)                 |
| Copilot 编辑预测        | 内置于 Zed    | 编辑预测提供方选项                                    | GitHub Copilot              | [编辑预测](./edit-prediction.md)                                                 |
| Copilot 外部智能体      | 在 Zed 中托管 | 在可用之处，外部智能体会话中的 Copilot                | 由 Copilot 拥有             | [外部智能体](./external-agents.md#copilot)                                       |
| Copilot CLI             | 在终端中运行 | 在可用之处，原生 CLI 体验                             | 由 Copilot 拥有             | [终端会话](./terminal-threads.md)                                                |

## OpenCode / Zen / Go {#opencode}

| 路径                    | 支持级别     | 你能得到什么                                            | 账户 / 账单                                          | 配置                                             |
| ----------------------- | ------------ | ------------------------------------------------------- | ---------------------------------------------------- | ------------------------------------------------ |
| OpenCode 提供方         | 在 Zed 中配置 | 供 Zed AI 功能使用的 OpenCode 模型                     | OpenCode API 密钥；Zen 或 Go 影响可用模型            | [使用 API 访问](./use-api-access.md#opencode)    |
| OpenCode 外部智能体     | 在 Zed 中托管 | 在可用之处，外部智能体会话中的 OpenCode                 | 由 OpenCode 拥有                                     | [外部智能体](./external-agents.md#opencode)      |
| `opencode` CLI          | 在终端中运行 | 原生的 OpenCode CLI 体验                                | 由 OpenCode 拥有                                     | [终端会话](./terminal-threads.md)                |

## Cursor {#cursor}

| 路径                  | 支持级别       | 你能得到什么                                             | 账户 / 账单                 | 配置                                           |
| --------------------- | -------------- | -------------------------------------------------------- | --------------------------- | ---------------------------------------------- |
| Cursor 外部智能体     | 在 Zed 中托管  | 在可用之处，外部智能体会话中的 Cursor                    | Cursor 账户/订阅            | [外部智能体](./external-agents.md#cursor)      |
| Cursor CLI/TUI        | 在终端中运行   | 在可用之处，原生的 Cursor 命令行体验                      | Cursor 账户/订阅            | [终端会话](./terminal-threads.md)              |

Cursor 订阅不会配置 Zed 的 LLM 提供方设置。如果你想在 Zed 中使用工作用的 Cursor 订阅，请在可用之处使用 Cursor 外部智能体或终端会话工作流。

## Pi Coding Agent {#pi}

| 路径            | 支持级别       | 你能得到什么                                        | 账户 / 账单     | 配置                                       |
| --------------- | -------------- | --------------------------------------------------- | --------------- | ------------------------------------------ |
| Pi Coding Agent | 在 Zed 中托管  | 在可用之处，外部智能体会话中的 Pi                    | 由 Pi 拥有      | [外部智能体](./external-agents.md#pi)      |
| Pi CLI/TUI      | 在终端中运行   | 在可用之处，原生的 Pi 命令行体验                     | 由 Pi 拥有      | [终端会话](./terminal-threads.md)          |

Pi 是一个智能体框架（harness），不是 Zed 的 LLM 订阅。Pi 可以通过自己的配置流程支持 ChatGPT、Claude 或 Copilot 等提供方认证。

## Poolside {#poolside}

| 路径                    | 支持级别       | 你能得到什么                         | 账户 / 账单                     | 配置                                             |
| ----------------------- | -------------- | ------------------------------------ | ------------------------------- | ------------------------------------------------ |
| Poolside 外部智能体     | 在 Zed 中托管  | 外部智能体会话中的 Poolside          | Poolside 或已配置的提供方       | [外部智能体](./external-agents.md#poolside)      |
| `pool` CLI              | 在终端中运行   | 原生的 Poolside Agent CLI 体验       | Poolside 或已配置的提供方       | [终端会话](./terminal-threads.md)                |

你可以从 ACP 注册表安装 Poolside，用 Poolside Agent CLI 配置 Zed，或把 Poolside 添加为自定义智能体。配置步骤和平台相关细节见[外部智能体](./external-agents.md#poolside)。

## DeepSeek {#deepseek}

| 路径         | 支持级别     | 你能得到什么                        | 账户 / 账单                                     | 配置                                           |
| ------------ | ------------ | ----------------------------------- | ----------------------------------------------- | ---------------------------------------------- |
| DeepSeek API | 在 Zed 中配置 | 供 Zed AI 功能使用的 DeepSeek 模型 | DeepSeek API 额度、充值或按用量计费             | [使用 API 访问](./use-api-access.md#deepseek)  |

在 Zed 中，付费的 DeepSeek 用量属于 API 访问，而不是订阅登录。

## 网关与云平台 {#gateways}

| 提供方            | 支持级别     | 你能得到什么                         | 账户 / 账单        | 配置                                                  |
| ----------------- | ------------ | ------------------------------------ | ------------------ | ----------------------------------------------------- |
| OpenRouter        | 在 Zed 中配置 | 通过网关访问多个提供方               | OpenRouter 账单    | [使用网关](./use-a-gateway.md#openrouter)             |
| Vercel AI Gateway | 在 Zed 中配置 | 通过 Vercel 的网关访问               | Vercel 账单        | [使用网关](./use-a-gateway.md#vercel-ai-gateway)      |
| Amazon Bedrock    | 在 Zed 中配置 | AWS 托管的模型访问                   | AWS 账单           | [使用网关](./use-a-gateway.md#amazon-bedrock)         |

## 本地模型 {#local-models}

| 工具                              | 支持级别     | 你能得到什么                           | 账户 / 账单       | 配置                                                          |
| --------------------------------- | ------------ | -------------------------------------- | ----------------- | ------------------------------------------------------------- |
| llama.cpp                         | 在 Zed 中配置 | 供 Zed AI 功能使用的本地模型           | 本地/自托管       | [使用本地模型](./use-a-local-model.md#llama-cpp)              |
| LM Studio                         | 在 Zed 中配置 | 供 Zed AI 功能使用的本地模型           | 本地/自托管       | [使用本地模型](./use-a-local-model.md#lm-studio)              |
| Ollama                            | 在 Zed 中配置 | 供 Zed AI 功能使用的本地模型           | 本地/自托管       | [使用本地模型](./use-a-local-model.md#ollama)                 |
| 本地 OpenAI 兼容服务器            | 在 Zed 中配置 | 本地或自托管的模型端点                 | 本地/自托管       | [使用本地模型](./use-a-local-model.md#openai-compatible)      |
| 本地/自托管的编辑预测             | 在 Zed 中配置 | 来自本地提供方的编辑预测               | 本地/自托管       | [编辑预测](./edit-prediction.md)                              |

## 其他 API 提供方 {#other-api-providers}

对于上面未列出的 Mistral、xAI 和 OpenAI 兼容端点，见[使用 API 访问](./use-api-access.md)。
