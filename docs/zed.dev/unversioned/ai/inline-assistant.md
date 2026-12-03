---
source_url: https://zed.dev/docs/ai/inline-assistant
source_hash: sha256:c732158a03fefbb7cd6be45ccd4b4089c529e042cfb5627ea9abcf6369d08905
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 行内助手

## 用法概览

使用 <kbd class="keybinding">ctrl-enter&#124;ctrl-enter</kbd> 在编辑器、频道笔记和终端面板中打开行内助手。

行内助手会把你的当前选区（或当前行）发送给语言模型，并用返回结果替换它。

## 快速上手

如果你是第一次使用行内助手，需要至少配置一个 [LLM 提供方](./llm-providers.md)。
你可以通过以下方式做到：

1. [使用 Zed 托管的模型](../account/zed-hosted-models.md)，这样你就能访问通过 Zed 计费的模型
2. [使用 API 访问](./use-api-access.md)，可以来自 Anthropic 这样的模型提供方，或 OpenRouter 这样的模型网关。

如果你已经配置了 LLM 提供方来使用[智能体面板](./agent-panel.md#getting-started)，那么该配置对行内助手同样有效。

[外部智能体](./external-agents.md)运行在智能体会话中，但它们不适用于行内助手的生成。行内助手使用 Zed 配置的 [LLM 提供方](./llm-providers.md)，包括 Zed 托管的模型、提供方 API 密钥、网关、[本地模型](./use-a-local-model.md)以及受支持的订阅。

## 添加上下文

你可以像在[智能体面板](./agent-panel.md#adding-context)中那样在行内助手中添加上下文：

- @ 提及文件、目录、过去的会话、指令文件和符号
- 粘贴复制在剪贴板中的图片

你也可以在智能体面板中创建一个会话，然后在行内助手中用 `@thread` 引用它。这让你可以细化来自更大会话中的某个具体改动，而无需重新解释上下文。

## 并行生成

行内助手可以一次生成多处修改：

### 多光标

使用多光标时，按 <kbd class="keybinding">ctrl-enter&#124;ctrl-enter</kbd> 会把相同的提示词发送到每个光标位置，在所有位置同时生成修改。

这与[多重缓冲区](../multibuffers.md)中的摘要配合得很好。

### 多个模型

你可以使用行内助手把相同的提示词同时发送给多个模型。

以下是如何自定义你的设置文件（[如何编辑](https://zed.dev/docs/configuring-zed#settings-files)）以添加此功能：

```json 
{
  "agent": {
    "default_model": {
      "provider": "zed.dev",
      "model": "claude-sonnet-4-5"
    },
    "inline_alternatives": [
      {
        "provider": "zed.dev",
        "model": "gpt-5-mini"
      }
    ]
  }
}
```

配置了多个模型后，你会在行内助手 UI 中看到一些按钮，用于在每个模型生成的输出之间循环切换。

你在这里指定的模型总是在行内助手主模型之外_额外_使用。主模型是 [`agent.inline_assistant_model`](./agent-settings.md) 中设置的模型，或者在你未配置行内助手模型时使用的 `agent.default_model`。

例如，以下配置会为每次辅助生成三个输出。
一个来自 Claude Sonnet 4.5（默认模型），另一个来自 GPT-5-mini，还有一个来自 Gemini 3 Flash。

```json 
{
  "agent": {
    "default_model": {
      "provider": "zed.dev",
      "model": "claude-sonnet-4-5"
    },
    "inline_alternatives": [
      {
        "provider": "zed.dev",
        "model": "gpt-5-mini"
      },
      {
        "provider": "zed.dev",
        "model": "gemini-3-flash"
      }
    ]
  }
}
```

## 行内助手与编辑预测

两个功能都会生成行内代码，但它们的工作方式不同：

- **行内助手**：你编写提示词并选择要转换的内容。你掌控上下文。
- **[编辑预测](./edit-prediction.md)**：Zed 根据你最近的修改、访问过的文件和光标位置自动建议编辑。无需提示词。

关键区别：行内助手是显式的、由提示词驱动的；编辑预测是自动的、由上下文推断的。

## 预填提示词

要创建一个预填提示词的自定义快捷键，你可以在键位映射中添加以下格式：

```json 
[
  {
    "context": "Editor && mode == full",
    "bindings": {
      "ctrl-shift-enter": [
        "assistant::InlineAssist",
        { "prompt": "Build a snake game" }
      ]
    }
  }
]
```
