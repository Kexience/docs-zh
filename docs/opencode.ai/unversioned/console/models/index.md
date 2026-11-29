---
source_url: https://opencode.ai/docs/console/models/
source_hash: sha256:f638f613219e5a2e1a383919f9448f3b9617e021a39c595369d9e04c66ef763a
translated_at: 2026-11-29T10:21:28+08:00
translation_version: 3
---

# Console 模型

OpenCode Console 提供了一系列由 OpenCode 团队测试并验证的模型。登录、添加额度并获取 API key，即可将它们与 OpenCode 或其他编码 agent 搭配使用。

Console 的用法与 OpenCode 中的其他 provider 相同。它**完全可选**，你也可以改用任何其他 provider。如需包含用量的订阅，请参阅 [OpenCode Go](../go/index.md)。

## 工作原理

1. 登录 [console](../index.md)，添加账单信息和额度，然后复制你的 API key。
2. 在 TUI 中运行 `/connect`，选择 OpenCode 按量付费 provider，然后粘贴你的 API key。

   ```text
   /connect
   ```

3. 运行 `/models` 查看可用模型并选择一个。

   ```text
   /models
   ```

系统会按请求计费，你可以向账户中添加额度。
## 端点

你也可以直接通过以下 API 端点访问这些模型。免费层级的聊天模型需要 OpenCode；其他客户端请使用付费模型或 [Go](../go/index.md)。

每个模型都按其原生 API 列出，但所有文本模型也可通过其他 API 使用，Console 会对其进行转换。完整列表请参阅 [Base URLs](../harnesses/index.md#base-urls)。

<div class="docs-table-scroll" role="region" aria-label="Console model endpoints" tabIndex={0}>

| 模型                        | 模型 ID                     | 端点                                                                                        | AI SDK 包                   |
| --------------------------- | --------------------------- | ------------------------------------------------------------------------------------------- | --------------------------- |
| GPT 6.2 Astra               | gpt-6.2-astra               | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 6.2 Sol                 | gpt-6.2-sol                 | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 6 Astra                 | gpt-6-astra                 | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 6 Sol                   | gpt-6-sol                   | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 6.1 Sol                 | gpt-6.1-sol                 | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 6 Luna                  | gpt-6-luna                  | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5.6 Sol                 | gpt-5.6-sol                 | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5.6 Terra               | gpt-5.6-terra               | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5.6 Luna                | gpt-5.6-luna                | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5.5                     | gpt-5.5                     | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5.5 Pro                 | gpt-5.5-pro                 | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5.4                     | gpt-5.4                     | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5.4 Pro                 | gpt-5.4-pro                 | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5.4 Mini                | gpt-5.4-mini                | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5.4 Nano                | gpt-5.4-nano                | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5.3 Codex               | gpt-5.3-codex               | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5.3 Codex Spark         | gpt-5.3-codex-spark         | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5.2                     | gpt-5.2                     | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5.2 Codex               | gpt-5.2-codex               | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5.1                     | gpt-5.1                     | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5.1 Codex               | gpt-5.1-codex               | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5.1 Codex Max           | gpt-5.1-codex-max           | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5.1 Codex Mini          | gpt-5.1-codex-mini          | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5                       | gpt-5                       | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5 Codex                 | gpt-5-codex                 | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| GPT 5 Nano                  | gpt-5-nano                  | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| Claude Fable 5.2            | claude-fable-5-2            | `https://opencode.ai/inference/anthropic/v1/messages`                                       | `@ai-sdk/anthropic`         |
| Claude Fable 5.1            | claude-fable-5-1            | `https://opencode.ai/inference/anthropic/v1/messages`                                       | `@ai-sdk/anthropic`         |
| Claude Fable 5              | claude-fable-5              | `https://opencode.ai/inference/anthropic/v1/messages`                                       | `@ai-sdk/anthropic`         |
| Claude Opus 5.5             | claude-opus-5-5             | `https://opencode.ai/inference/anthropic/v1/messages`                                       | `@ai-sdk/anthropic`         |
| Claude Opus 5               | claude-opus-5               | `https://opencode.ai/inference/anthropic/v1/messages`                                       | `@ai-sdk/anthropic`         |
| Claude Opus 4.8             | claude-opus-4-8             | `https://opencode.ai/inference/anthropic/v1/messages`                                       | `@ai-sdk/anthropic`         |
| Claude Opus 4.7             | claude-opus-4-7             | `https://opencode.ai/inference/anthropic/v1/messages`                                       | `@ai-sdk/anthropic`         |
| Claude Opus 4.6             | claude-opus-4-6             | `https://opencode.ai/inference/anthropic/v1/messages`                                       | `@ai-sdk/anthropic`         |
| Claude Opus 4.5             | claude-opus-4-5             | `https://opencode.ai/inference/anthropic/v1/messages`                                       | `@ai-sdk/anthropic`         |
| Claude Sonnet 5.5           | claude-sonnet-5-5           | `https://opencode.ai/inference/anthropic/v1/messages`                                       | `@ai-sdk/anthropic`         |
| Claude Sonnet 5             | claude-sonnet-5             | `https://opencode.ai/inference/anthropic/v1/messages`                                       | `@ai-sdk/anthropic`         |
| Claude Sonnet 4.6           | claude-sonnet-4-6           | `https://opencode.ai/inference/anthropic/v1/messages`                                       | `@ai-sdk/anthropic`         |
| Claude Sonnet 4.5           | claude-sonnet-4-5           | `https://opencode.ai/inference/anthropic/v1/messages`                                       | `@ai-sdk/anthropic`         |
| Claude Haiku 5.5            | claude-haiku-5-5            | `https://opencode.ai/inference/anthropic/v1/messages`                                       | `@ai-sdk/anthropic`         |
| Claude Haiku 4.5            | claude-haiku-4-5            | `https://opencode.ai/inference/anthropic/v1/messages`                                       | `@ai-sdk/anthropic`         |
| Gemini 4 Neon               | gemini-4-neon               | `https://opencode.ai/inference/google/v1beta/models/gemini-4-neon`                          | `@ai-sdk/google`            |
| Gemini 4 Carbon             | gemini-4-carbon             | `https://opencode.ai/inference/google/v1beta/models/gemini-4-carbon`                        | `@ai-sdk/google`            |
| Gemini 4 Argon              | gemini-4-argon              | `https://opencode.ai/inference/google/v1beta/models/gemini-4-argon`                         | `@ai-sdk/google`            |
| Gemini 4 Hydrogen           | gemini-4-hydrogen           | `https://opencode.ai/inference/google/v1beta/models/gemini-4-hydrogen`                      | `@ai-sdk/google`            |
| Gemini 3.8 Flash            | gemini-3.8-flash            | `https://opencode.ai/inference/google/v1beta/models/gemini-3.8-flash`                       | `@ai-sdk/google`            |
| Gemini 3.7 Flash            | gemini-3.7-flash            | `https://opencode.ai/inference/google/v1beta/models/gemini-3.7-flash`                       | `@ai-sdk/google`            |
| Gemini 3.6 Flash            | gemini-3.6-flash            | `https://opencode.ai/inference/google/v1beta/models/gemini-3.6-flash`                       | `@ai-sdk/google`            |
| Gemini 3.5 Flash            | gemini-3.5-flash            | `https://opencode.ai/inference/google/v1beta/models/gemini-3.5-flash`                       | `@ai-sdk/google`            |
| Gemini 3.5 Flash Lite       | gemini-3.5-flash-lite       | `https://opencode.ai/inference/google/v1beta/models/gemini-3.5-flash-lite`                  | `@ai-sdk/google`            |
| Grok 4.7                    | grok-4.7                    | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| Grok 4.6                    | grok-4.6                    | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| Grok 4.5                    | grok-4.5                    | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| Grok Build 0.1              | grok-build-0.1              | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| Muse Ember 1.0              | muse-ember-1.0              | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| Muse Wonder 1.0             | muse-wonder-1.0             | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| Muse Spark 1.3              | muse-spark-1.3              | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| Muse Spark 1.2              | muse-spark-1.2              | `https://opencode.ai/inference/openai/v1/responses`                                         | `@ai-sdk/openai`            |
| Qwen3.8 Max                 | qwen3.8-max                 | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| Qwen3.8 Flash               | qwen3.8-flash               | `https://opencode.ai/inference/anthropic/v1/messages`                                       | `@ai-sdk/anthropic`         |
| Qwen3.6 Plus                | qwen3.6-plus                | `https://opencode.ai/inference/anthropic/v1/messages`                                       | `@ai-sdk/anthropic`         |
| Qwen3.5 Plus                | qwen3.5-plus                | `https://opencode.ai/inference/anthropic/v1/messages`                                       | `@ai-sdk/anthropic`         |
| DeepSeek V4.1 Flash         | deepseek-v4.1-flash         | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| DeepSeek V4 Pro             | deepseek-v4-pro             | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| MiniMax M3                  | minimax-m3                  | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| MiniMax M2.7                | minimax-m2.7                | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| MiniMax M2.5                | minimax-m2.5                | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| GLM 5.3 Flash               | glm-5.3-flash               | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| GLM 5.3                     | glm-5.3                     | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| Kimi K2.5                   | kimi-k2.5                   | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| Kimi K2.6                   | kimi-k2.6                   | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| Kimi K2.7 Code              | kimi-k2.7-code              | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| Kimi K3                     | kimi-k3                     | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| Kimi K3.1 Pro               | kimi-k3.1-pro               | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| Mistral Large 4             | mistral-large-4             | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| GPT 6 Luna Decision         | gpt-6-luna-decision         | `https://opencode.ai/inference/systemone/v1/systemone`                                      | -                           |
| Gemini Decision 1           | gemini-decision-1           | `https://opencode.ai/inference/systemone/v1/systemone`                                      | -                           |
| Jev 1.14                    | jev-1.14                    | `https://opencode.ai/inference/systemone/v1/systemone`                                      | -                           |
| Jev 1.13                    | jev-1.13                    | `https://opencode.ai/inference/systemone/v1/systemone`                                      | -                           |
| Jev 1.13 Free               | jev-1.13-free               | `https://opencode.ai/inference/systemone/v1/systemone`                                      | -                           |
| GPT Image 2.5 Sunburst      | gpt-image-2.5-sunburst      | `https://opencode.ai/inference/openai/v1/images/generations`                                | `@ai-sdk/openai`            |
| Nano Banana 2.1             | gemini-nano-banana-2.1      | `https://opencode.ai/inference/google/v1beta/models/gemini-nano-banana-2.1:generateContent` | `@ai-sdk/google`            |
| Grok Imagine Image 2.0      | grok-imagine-image-2.0      | `https://opencode.ai/inference/xai/v1/images/generations`                                   | `@ai-sdk/xai`               |
| text-embedding-3-small      | text-embedding-3-small      | `https://opencode.ai/inference/openai/v1/embeddings`                                        | `@ai-sdk/openai-compatible` |
| text-embedding-3-large      | text-embedding-3-large      | `https://opencode.ai/inference/openai/v1/embeddings`                                        | `@ai-sdk/openai-compatible` |
| Gemini Embedding 2          | gemini-embedding-2          | `https://opencode.ai/inference/openai/v1/embeddings`                                        | `@ai-sdk/openai-compatible` |
| Gemini Embedding 001        | gemini-embedding-001        | `https://opencode.ai/inference/openai/v1/embeddings`                                        | `@ai-sdk/openai-compatible` |
| Codestral Embed             | codestral-embed             | `https://opencode.ai/inference/openai/v1/embeddings`                                        | `@ai-sdk/openai-compatible` |
| Mistral Embed               | mistral-embed               | `https://opencode.ai/inference/openai/v1/embeddings`                                        | `@ai-sdk/openai-compatible` |
| Embed 5 Pro                 | cohere-embed-v5-pro         | `https://opencode.ai/inference/openai/v1/embeddings`                                        | `@ai-sdk/openai-compatible` |
| Embed 5 Fast                | cohere-embed-v5-fast        | `https://opencode.ai/inference/openai/v1/embeddings`                                        | `@ai-sdk/openai-compatible` |
| voyage-4                    | voyage-4                    | `https://opencode.ai/inference/openai/v1/embeddings`                                        | `@ai-sdk/openai-compatible` |
| voyage-code-4               | voyage-code-4               | `https://opencode.ai/inference/openai/v1/embeddings`                                        | `@ai-sdk/openai-compatible` |
| Qwen3 Embedding 8B          | qwen3-embedding-8b          | `https://opencode.ai/inference/openai/v1/embeddings`                                        | `@ai-sdk/openai-compatible` |
| BGE M3                      | bge-m3                      | `https://opencode.ai/inference/openai/v1/embeddings`                                        | `@ai-sdk/openai-compatible` |
| Big Pickle                  | big-pickle                  | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| Tidepool Alpha Free         | tidepool-alpha-free         | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| Seaglass Alpha Free         | seaglass-alpha-free         | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| Iceman Free                 | iceman-free                 | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| DeepSeek V4.1 Flash Free    | deepseek-v4.1-flash-free    | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| Beam Free                   | beam-free                   | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| Flint 40B Free              | flint-40b-free              | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| Hy4 flash Free              | hy4-flash-free              | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| MiMo-V2.6-Flash Free        | mimo-v2.6-flash-free        | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| Nemotron 3.5 Lightning Free | nemotron-3.5-lightning-free | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |
| Nemotron 3.5 Super VL Free  | nemotron-3.5-super-vl-free  | `https://opencode.ai/inference/openai/v1/chat/completions`                                  | `@ai-sdk/openai-compatible` |

</div>

这些 AI SDK 包适用于直接调用这些端点的应用程序。要在 OpenCode 中选择 [模型](../../models/index.md)，请使用格式 `opencode/<model-id>`：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "model": "opencode/gpt-6.1-sol",
}
```
### 模型列表

从 models 端点获取可用模型的完整列表及其元数据：

```bash
curl https://opencode.ai/inference/v1/models
```

有关响应中的每个字段，以及包含你的工作区已连接 provider 的 Console 列表，请参阅 [model list API](https://opencode.ai/console/api/models)。

### Jev

Jev 是来自 TypeSafe AI 的 System One 模型，用于快速做出结构化决策。它不生成文本，而是根据类型化问题评估 `state`，并返回你的代码可以直接使用的值和概率。它支持是/否（`noul`）、多项选择（`choice`）和基于评分标准（`score`）的问题。

使用你的 OpenCode Console API key 调用 `https://opencode.ai/inference/systemone/v1/systemone` 端点。以下示例检查一个支持请求是否紧急：

```bash
curl https://opencode.ai/inference/systemone/v1/systemone \
  -H "Authorization: Bearer $OPENCODE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "jev-1.14",
    "state": "My payments have failed for three days and I am losing sales. Please help now.",
    "questions": {
      "is_urgent": {
        "type": "noul",
        "instructions": "Does this request require urgent attention?"
      }
    }
  }'
```

你可以在一个请求中提出多个问题。Jev 会并行评估这些问题，并在对应的问题 ID 下返回每个答案：

```bash
curl https://opencode.ai/inference/systemone/v1/systemone \
  -H "Authorization: Bearer $OPENCODE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "jev-1.14",
    "state": "My order arrived late and the item is damaged. I want a refund.",
    "questions": {
      "department": {
        "type": "choice",
        "instructions": "Which team should handle this request?",
        "criteria": {
          "returns": "Refunds, exchanges, or damaged items",
          "shipping": "Delivery delays or lost packages",
          "billing": "Charges, invoices, or payment problems"
        }
      },
      "frustration": {
        "type": "score",
        "instructions": "How frustrated is the customer?",
        "criteria": ["Calm", "Frustrated", "Very angry"]
      }
    }
  }'
```

使用 `jev-1.13-free` 可使用限时免费模型，它运行的是 Jev 1.13。有关问题类型和响应字段的详细信息，请参阅 [TypeSafe AI documentation](https://docs.typesafe.ai/)。

### GPT 6 Luna Decision 与 Gemini Decision 1

`gpt-6-luna-decision` 和 `gemini-decision-1` 在同一个端点上接收与 Jev 相同的 System One 请求。在 `state` 中以聊天式部件（`image_url`、`input_audio`、`video_url`、`file`）传入图像、音频、视频和 PDF。GPT 6 Luna Decision 接受文本和图像；Gemini Decision 1 还接受音频、视频和 PDF。

```bash
curl https://opencode.ai/inference/systemone/v1/systemone \
  -H "Authorization: Bearer $OPENCODE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gemini-decision-1",
    "state": "I was charged twice for my order.",
    "questions": {
      "refund": {
        "type": "noul",
        "instructions": "Is this a refund request?"
      }
    }
  }'
```

### 图像模型

`gpt-image-2.5-sunburst`、`gemini-nano-banana-2.1` 和 `grok-imagine-image-2.0` 用于生成和编辑图像。它们不是聊天模型，因此永远不会出现在 `/models` 或 models 端点中，`opencode/<model-id>` 也无法选择它们。使用 Console key 在它们的原生 API 上调用它们，或者通过设置 `experimental.image_generate.model`（例如 `opencode/gpt-image-2.5-sunburst`），让 OpenCode 的 [`generate_image`](../../tools/index.md#image-generate) 工具使用图像模型。

```bash
curl https://opencode.ai/inference/openai/v1/images/generations \
  -H "Authorization: Bearer $OPENCODE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-image-2.5-sunburst",
    "prompt": "A mountain at sunrise",
    "size": "1024x1024"
  }'
```

Google 使用其原生的 `contents` 和 `generationConfig`，xAI 使用其原生选项，例如 `resolution` 和 `quality`。OpenAI Images 和 xAI Images 还支持在 `/images/edits` 进行编辑。

### 嵌入模型

`text-embedding-3-small`、`qwen3-embedding-8b` 以及上表中的其他嵌入模型会将文本转换为向量。OpenCode 不会将它们用于聊天，因此它们永远不会出现在 `/models` 中，免费套餐也不包含它们。[Go](../go/index.md#embedding-models) 包含其中一部分。使用 Console key 在 OpenAI 的 Embeddings API 上调用它们。

```bash
curl https://opencode.ai/inference/openai/v1/embeddings \
  -H "Authorization: Bearer $OPENCODE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "text-embedding-3-small",
    "input": ["hello world", "goodbye"]
  }'
```

- `input` 接受字符串或字符串数组。`data` 会按相同顺序为每个输入返回一个向量。
- 在支持该参数的模型上，`dimensions` 会缩短向量，例如 `text-embedding-3-small`。
- `encoding_format: "base64"` 会返回 base64 编码的向量，而不是浮点数。
- 每个输入都必须符合模型的上下文窗口限制。
- 与任何推理请求一样，响应会报告 `usage.cost`。请参阅 [Cost](../api/inference/index.md#cost)。

来自不同模型的向量不可比较，因此请使用同一个模型嵌入文档和查询。一个 [connected provider](../api/providers/index.md#endpoints) 会在 `/embeddings` 提供其自己的嵌入模型。
## 定价

Console 采用按量付费（pay-as-you-go）定价。以下价格为**每 100 万 tokens** 的价格，图像模型在注明处按每张图片计价。

<div class="docs-table-scroll" role="region" aria-label="Console model pricing" tabIndex={0}>

| Model                               | Input           | Output            | Cached Read        | Cached Write |
| ----------------------------------- | --------------- | ----------------- | ------------------ | ------------ |
| Big Pickle                          | Free            | Free              | Free               | -            |
| Tidepool Alpha Free                 | Free            | Free              | Free               | -            |
| Seaglass Alpha Free                 | Free            | Free              | Free               | -            |
| Iceman Free                         | Free            | Free              | Free               | -            |
| DeepSeek V4.1 Flash Free            | Free            | Free              | Free               | -            |
| Beam Free                           | Free            | Free              | Free               | -            |
| Flint 40B Free                      | Free            | Free              | Free               | -            |
| Hy4 flash Free                      | Free            | Free              | Free               | -            |
| MiMo-V2.6-Flash Free                | Free            | Free              | Free               | -            |
| Nemotron 3.5 Lightning Free         | Free            | Free              | Free               | -            |
| Nemotron 3.5 Super VL Free          | Free            | Free              | Free               | -            |
| Jev 1.13 Free                       | Free            | Free              | -                  | -            |
| Jev 1.14                            | $0.042          | Free              | -                  | -            |
| Jev 1.13                            | $0.042          | Free              | -                  | -            |
| Gemini Decision 1                   | $0.10           | Free              | -                  | -            |
| GPT 6 Luna Decision (≤ 272K tokens) | $0.10           | Free              | $0.01              | $0.125       |
| GPT 6 Luna Decision (> 272K tokens) | $0.20           | Free              | $0.02              | $0.25        |
| MiniMax M3                          | $0.30           | $1.20             | $0.06              | -            |
| MiniMax M2.7                        | $0.30           | $1.20             | $0.06              | -            |
| MiniMax M2.5                        | $0.30           | $1.20             | $0.06              | -            |
| GLM 5.3 Flash                       | $0.15           | $0.50             | $0.03              | -            |
| GLM 5.3 (60% off)                   | ~~$1.40~~ $0.56 | ~~$4.40~~ $1.76   | ~~$0.26~~ $0.104   | -            |
| Kimi K2.7 Code                      | $0.95           | $4.00             | $0.19              | -            |
| Kimi K3.1 Pro                       | $2.00           | $10.00            | $0.20              | $2.00        |
| Kimi K3                             | $3.00           | $15.00            | $0.30              | $3.00        |
| Kimi K2.6                           | $0.95           | $4.00             | $0.16              | -            |
| Kimi K2.5                           | $0.60           | $3.00             | $0.10              | -            |
| Mistral Large 4 (50% off)           | ~~$1.36~~ $0.68 | ~~$4.18~~ $2.09   | ~~$0.14~~ $0.07    | -            |
| Qwen3.8 Max                         | $2.00           | $6.00             | $0.25              | $2.50        |
| Qwen3.8 Flash                       | $0.15           | $0.47             | $0.016             | $0.20        |
| Qwen3.6 Plus                        | $0.50           | $3.00             | $0.05              | $0.625       |
| Qwen3.5 Plus                        | $0.20           | $1.20             | $0.02              | $0.25        |
| DeepSeek V4.1 Flash (60% off)       | ~~$0.30~~ $0.12 | ~~$1.20~~ $0.48   | ~~$0.006~~ $0.0024 | -            |
| DeepSeek V4 Pro                     | $1.74           | $3.48             | $0.145             | -            |
| Claude Fable 5.2                    | $8.00           | $40.00            | $0.20              | $10.00       |
| Claude Fable 5.1                    | $10.00          | $50.00            | $0.25              | $12.50       |
| Claude Fable 5                      | $10.00          | $50.00            | $1.00              | $12.50       |
| Claude Opus 5.5                     | $4.00           | $20.00            | $0.20              | $5.00        |
| Claude Opus 5                       | $5.00           | $25.00            | $0.50              | $6.25        |
| Claude Opus 4.8                     | $5.00           | $25.00            | $0.50              | $6.25        |
| Claude Opus 4.7                     | $5.00           | $25.00            | $0.50              | $6.25        |
| Claude Opus 4.6                     | $5.00           | $25.00            | $0.50              | $6.25        |
| Claude Opus 4.5                     | $5.00           | $25.00            | $0.50              | $6.25        |
| Claude Sonnet 5.5                   | $2.00           | $10.00            | $0.10              | $2.50        |
| Claude Sonnet 5                     | $2.00           | $10.00            | $0.20              | $2.50        |
| Claude Sonnet 4.6                   | $3.00           | $15.00            | $0.30              | $3.75        |
| Claude Sonnet 4.5 (≤ 200K tokens)   | $3.00           | $15.00            | $0.30              | $3.75        |
| Claude Sonnet 4.5 (> 200K tokens)   | $6.00           | $22.50            | $0.60              | $7.50        |
| Claude Haiku 5.5 (≤ 100K tokens)    | $0.10           | $0.50             | $0.01              | $0.125       |
| Claude Haiku 5.5 (> 100K tokens)    | $0.50           | $2.50             | $0.05              | $0.625       |
| Claude Haiku 4.5                    | $1.00           | $5.00             | $0.10              | $1.25        |
| Gemini 4 Neon                       | $3.00           | $15.00            | $0.15              | -            |
| Gemini 4 Carbon (50% off)           | ~~$4.00~~ $2.00 | ~~$20.00~~ $10.00 | ~~$0.20~~ $0.10    | -            |
| Gemini 4 Argon (50% off)            | ~~$4.00~~ $2.00 | ~~$20.00~~ $10.00 | ~~$0.20~~ $0.10    | -            |
| Gemini 4 Hydrogen                   | $1.50           | $7.50             | $0.075             | -            |
| Gemini 3.8 Flash (50% off)          | ~~$1.50~~ $0.75 | ~~$7.50~~ $3.75   | ~~$0.15~~ $0.075   | -            |
| Gemini 3.7 Flash (50% off)          | ~~$1.50~~ $0.75 | ~~$7.50~~ $3.75   | ~~$0.15~~ $0.075   | -            |
| Gemini 3.6 Flash (50% off)          | ~~$1.50~~ $0.75 | ~~$7.50~~ $3.75   | ~~$0.15~~ $0.075   | -            |
| Gemini 3.5 Flash                    | $1.50           | $9.00             | $0.15              | -            |
| Gemini 3.5 Flash Lite               | $0.30           | $2.50             | $0.03              | -            |
| Grok 4.7 (≤ 200K tokens)            | $2.00           | $6.00             | $0.50              | -            |
| Grok 4.7 (> 200K tokens)            | $4.00           | $12.00            | $1.00              | -            |
| Grok 4.6 (≤ 200K tokens)            | $2.00           | $6.00             | $0.50              | -            |
| Grok 4.6 (> 200K tokens)            | $4.00           | $12.00            | $1.00              | -            |
| Grok 4.5 (≤ 200K tokens)            | $2.00           | $6.00             | $0.30              | -            |
| Grok 4.5 (> 200K tokens)            | $4.00           | $12.00            | $0.60              | -            |
| Grok Build 0.1                      | $1.00           | $2.00             | $0.20              | -            |
| Muse Ember 1.0 (≤ 200K tokens)      | $0.10           | $0.50             | $0.004             | -            |
| Muse Ember 1.0 (> 200K tokens)      | $0.30           | $1.50             | $0.012             | -            |
| Muse Wonder 1.0                     | $4.00           | $20.00            | $0.20              | -            |
| Muse Spark 1.3                      | $1.25           | $4.25             | $0.15              | -            |
| Muse Spark 1.2                      | $1.25           | $4.25             | $0.15              | -            |
| GPT 6.2 Astra (≤ 272K tokens)       | $8.00           | $40.00            | $0.40              | $10.00       |
| GPT 6.2 Astra (> 272K tokens)       | $16.00          | $60.00            | $0.80              | $20.00       |
| GPT 6.2 Sol (≤ 272K tokens)         | $2.00           | $10.00            | $0.10              | $2.50        |
| GPT 6.2 Sol (> 272K tokens)         | $4.00           | $15.00            | $0.20              | $5.00        |
| GPT 6 Astra (≤ 272K tokens)         | $10.00          | $50.00            | $1.00              | $12.50       |
| GPT 6 Astra (> 272K tokens)         | $20.00          | $75.00            | $2.00              | $25.00       |
| GPT 6 Sol (≤ 272K tokens)           | $2.00           | $10.00            | $0.20              | $2.50        |
| GPT 6 Sol (> 272K tokens)           | $4.00           | $15.00            | $0.40              | $5.00        |
| GPT 6.1 Sol (≤ 272K tokens)         | $2.00           | $10.00            | $0.10              | $2.50        |
| GPT 6.1 Sol (> 272K tokens)         | $4.00           | $15.00            | $0.20              | $5.00        |
| GPT 6 Luna (≤ 272K tokens)          | $0.10           | $0.50             | $0.01              | $0.125       |
| GPT 6 Luna (> 272K tokens)          | $0.20           | $0.75             | $0.02              | $0.25        |
| GPT 5.6 Sol (≤ 272K tokens)         | $4.00           | $20.00            | $0.40              | $5.00        |
| GPT 5.6 Sol (> 272K tokens)         | $8.00           | $30.00            | $0.80              | $10.00       |
| GPT 5.6 Terra (≤ 272K tokens)       | $2.00           | $12.00            | $0.20              | $2.50        |
| GPT 5.6 Terra (> 272K tokens)       | $4.00           | $18.00            | $0.40              | $5.00        |
| GPT 5.6 Luna (≤ 272K tokens)        | $0.20           | $1.20             | $0.02              | $0.25        |
| GPT 5.6 Luna (> 272K tokens)        | $0.40           | $1.80             | $0.04              | $0.50        |
| GPT 5.5 (≤ 272K tokens)             | $5.00           | $30.00            | $0.50              | -            |
| GPT 5.5 (> 272K tokens)             | $10.00          | $45.00            | $1.00              | -            |
| GPT 5.5 Pro                         | $30.00          | $180.00           | $30.00             | -            |
| GPT 5.4 (≤ 272K tokens)             | $2.50           | $15.00            | $0.25              | -            |
| GPT 5.4 (> 272K tokens)             | $5.00           | $22.50            | $0.50              | -            |
| GPT 5.4 Pro                         | $30.00          | $180.00           | $30.00             | -            |
| GPT 5.4 Mini                        | $0.75           | $4.50             | $0.075             | -            |
| GPT 5.4 Nano                        | $0.20           | $1.25             | $0.02              | -            |
| GPT 5.3 Codex Spark                 | $1.75           | $14.00            | $0.175             | -            |
| GPT 5.3 Codex                       | $1.75           | $14.00            | $0.175             | -            |
| GPT 5.2                             | $1.75           | $14.00            | $0.175             | -            |
| GPT 5.2 Codex                       | $1.75           | $14.00            | $0.175             | -            |
| GPT 5.1                             | $1.07           | $8.50             | $0.107             | -            |
| GPT 5.1 Codex                       | $1.07           | $8.50             | $0.107             | -            |
| GPT 5.1 Codex Max                   | $1.25           | $10.00            | $0.125             | -            |
| GPT 5.1 Codex Mini                  | $0.25           | $2.00             | $0.025             | -            |
| GPT 5                               | $1.07           | $8.50             | $0.107             | -            |
| GPT 5 Codex                         | $1.07           | $8.50             | $0.107             | -            |
| GPT 5 Nano                          | $0.05           | $0.40             | $0.005             | -            |

</div>

**Gemini 4 Carbon 和 Gemini 4 Argon：** 50% 折扣有效期至 2026 年 11 月 30 日。

**Gemini 3.8 Flash、Gemini 3.7 Flash 和 Gemini 3.6 Flash：** 50% 折扣有效期至 2026 年 12 月 31 日。

你可能会在使用记录中看到 [低成本模型](../../models/index.md)，例如 Haiku、Nano 或 Flash。OpenCode 使用这些模型来生成会话标题。

<Callout>
  每次购买额度会额外收取 4.6% + $0.31 的手续费，用于覆盖支付成本；除此之外我们不收取任何其他费用。
</Callout>
### 图片定价

| Model                  | Price                                | Notes                                                                                        |
| ---------------------- | ------------------------------------ | -------------------------------------------------------------------------------------------- |
| GPT Image 2.5 Sunburst | $1.00 / image                        | Plus $8 / $30 per 1M input / output tokens, and $2 per 1M cached input tokens.               |
| Nano Banana 2.1        | $1.50 / $7.50 / $30.00 per 1M tokens | Input / text output / image output. About $0.034 per 1K image, $0.050 per 2K, $0.113 per 4K. |
| Grok Imagine Image 2.0 | $0.04 / image                        | $0.01 per input image; quality and resolution can raise the output price to $0.05–$0.08.     |

### Embedding 定价

Embedding 模型仅对输入 token 计费。价格单位为**每 1M token**。

| Model                  | Input |
| ---------------------- | ----- |
| text-embedding-3-small | $0.02 |
| text-embedding-3-large | $0.13 |
| Gemini Embedding 2     | $0.20 |
| Gemini Embedding 001   | $0.15 |
| Codestral Embed        | $0.15 |
| Mistral Embed          | $0.10 |
| Embed 5 Pro            | $0.12 |
| Embed 5 Fast           | $0.08 |
| voyage-4               | $0.06 |
| voyage-code-4          | $0.12 |
| Qwen3 Embedding 8B     | $0.01 |
| BGE M3                 | $0.01 |

### 免费模型

- DeepSeek V4.1 Flash Free 在 OpenCode 上限时免费。其 provider 遵循零保留政策，不会将你的数据用于模型训练。
- MiMo-V2.6-Flash Free 在 OpenCode 上限时可用。团队正利用这段时间收集反馈。
- Nemotron 3.5 Lightning Free 在 OpenCode 上限时可用。团队正利用这段时间收集反馈并改进模型。
- Nemotron 3.5 Super VL Free 在 OpenCode 上限时可用。团队正利用这段时间收集反馈并改进模型。
- Big Pickle 是一款隐身模型，在 OpenCode 上限时免费。团队正利用这段时间收集反馈并改进模型。
- Tidepool Alpha Free 是一款隐身模型，在 OpenCode 上限时免费。团队正利用这段时间收集反馈并改进模型。
- Seaglass Alpha Free 是一款隐身模型，在 OpenCode 上限时免费。团队正利用这段时间收集反馈并改进模型。
- Iceman Free 是一款隐身模型，在 OpenCode 上限时免费。团队正利用这段时间收集反馈并改进模型。
- Beam Free 在 OpenCode 上限时免费。其 provider 不会将你的数据用于模型训练，并出于安全原因保留 30 天。该模型在安哥拉、白俄罗斯、柬埔寨、中国（包括香港和澳门）、古巴、刚果民主共和国、赤道几内亚、伊朗、伊拉克、老挝、利比亚、尼日利亚、朝鲜、俄罗斯、叙利亚、土库曼斯坦、乌兹别克斯坦、委内瑞拉，以及乌克兰的克里米亚、顿涅茨克和卢甘斯克地区不可用。
- Flint 40B Free 在 OpenCode 上限时免费。团队正利用这段时间收集反馈并改进模型。
- Hy4 flash Free 在 OpenCode 上限时免费。其 provider 遵循零保留政策，不会将你的数据用于模型训练。
- Jev 1.13 Free 在 OpenCode 上限时可用。

如需在 OpenCode 中隐藏免费模型，请设置 `OPENCODE_DISABLE_FREE_MODELS=1`。参见[免费模型](../../models/index.md#free-models)。

如有任何疑问，请[联系我们](mailto:help@anoma.ly)。

### 自动充值与预算

[自动充值](../billing/index.md#auto-recharge)会在余额不足时购买额度，[预算](../budgets/index.md)则会限制工作区及每位成员的月度支出。

### 已弃用的模型

| Model                   | Deprecation date  |
| ----------------------- | ----------------- |
| LongCat-2.0             | November 22, 2026 |
| GLM 5.2                 | November 19, 2026 |
| GLM 5.1                 | November 19, 2026 |
| Gemini 3.1 Pro          | November 17, 2026 |
| Gemini 3 Flash          | November 17, 2026 |
| DeepSeek V4 Flash       | October 26, 2026  |
| GPT 5.2 Codex           | July 23, 2026     |
| GPT 5.1 Codex           | July 23, 2026     |
| GPT 5.1 Codex Max       | July 23, 2026     |
| GPT 5.1 Codex Mini      | July 23, 2026     |
| GPT 5 Codex             | July 23, 2026     |
| Claude Opus 4.1         | August 5, 2026    |
| Claude Sonnet 4         | June 15, 2026     |
| Claude Haiku 3.5        | February 16, 2026 |
| Gemini 3 Pro            | March 9, 2026     |
| MiniMax M2.5            | August 5, 2026    |
| MiniMax M2.1            | March 15, 2026    |
| GLM 5                   | May 14, 2026      |
| GLM 4.7                 | March 15, 2026    |
| GLM 4.6                 | March 15, 2026    |
| Kimi K2.5               | August 5, 2026    |
| Kimi K2 Thinking        | March 6, 2026     |
| Kimi K2                 | March 6, 2026     |
| Qwen3 Coder 480B        | February 6, 2026  |

## 隐私

我们的所有模型均托管在美国和欧盟。我们的 provider 遵循零保留政策，不会将你的数据用于模型训练，但以下例外情况除外：

- Big Pickle：在免费期内，收集的数据可能用于改进模型。
- Tidepool Alpha Free：在免费期内，收集的数据会被保留并用于改进模型。
- Seaglass Alpha Free：在免费期内，收集的数据会被保留并用于改进模型。
- Iceman Free：在免费期内，收集的数据会被保留并用于改进模型。
- Flint 40B Free：在免费期内，收集的数据可能用于改进模型。数据保留 30 天。
- Nemotron 3.5 Lightning Free（NVIDIA 免费端点）：仅供试用，请勿提交个人或机密数据。你的使用情况会出于安全目的以及改进 NVIDIA 产品和服务的目的被记录。用于改进目的的会话日志数据不会与你的身份或任何持久标识符关联。有关我们数据处理实践的更多信息，请参阅我们的[隐私政策](https://assets.ngc.nvidia.com/products/api-catalog/legal/NVIDIA%20API%20Trial%20Terms%20of%20Service.pdf)。与此端点交互，即表示你同意我们收集、记录和使用此类信息，并同意 [NVIDIA API 试用服务条款](https://assets.ngc.nvidia.com/products/api-catalog/legal/NVIDIA%20API%20Trial%20Terms%20of%20Service.pdf)。
- Nemotron 3.5 Super VL Free（NVIDIA 免费端点）：仅供试用，请勿提交个人或机密数据。你的使用情况会出于安全目的以及改进 NVIDIA 产品和服务的目的被记录。用于改进目的的会话日志数据不会与你的身份或任何持久标识符关联。有关我们数据处理实践的更多信息，请参阅我们的[隐私政策](https://assets.ngc.nvidia.com/products/api-catalog/legal/NVIDIA%20API%20Trial%20Terms%20of%20Service.pdf)。与此端点交互，即表示你同意我们收集、记录和使用此类信息，并同意 [NVIDIA API 试用服务条款](https://assets.ngc.nvidia.com/products/api-catalog/legal/NVIDIA%20API%20Trial%20Terms%20of%20Service.pdf)。
- OpenAI API：请求会按照 [OpenAI 的数据政策](https://platform.openai.com/docs/guides/your-data)保留 30 天。
- Anthropic API：请求会按照 [Anthropic 的数据政策](https://docs.anthropic.com/en/docs/claude-code/data-usage)保留 30 天。
- Mistral API：提示词及其他输入不会用于训练。数据会按照 [Mistral 的数据保留政策](https://docs.mistral.ai/admin/monitor-comply/zero-data-retention)保留。
- Google API：请求会按照 [Google 的 Gemini API 条款](https://ai.google.dev/gemini-api/terms)保留最多 55 天，用于滥用监控。
- xAI API：请求会按照 [xAI 的隐私政策](https://x.ai/legal/privacy-policy)保留 30 天。
- Beam Free：提示词及其他输入不会用于训练。出于安全原因，数据会保留 30 天。

关于订阅模型，请参见 [Go 隐私](../go/index.md#privacy)。

## 面向团队

你可以从[工作区](../workspaces/index.md)与团队共享 Console 模型。所有者和管理员可以[邀请成员](../members/index.md)，在 **Models** 标签页中选择启用哪些模型，设置[预算](../budgets/index.md)，并连接[他们自己的 provider](../providers/index.md)。

## 背景

可用的模型有很多，但只有少数能很好地充当编码 agent。各 provider 在配置、性能和质量上也各不相同，因此通过 OpenRouter 这类网关访问的模型，表现可能有所不同。

<Callout type="tip">我们测试了一组精选的模型和 provider，它们与 OpenCode 配合良好。</Callout>

为构建这份目录，我们：

1. 测试了一组精选模型，并与它们的团队沟通如何以最佳方式运行它们。
2. 与各 provider 合作，确保模型被正确地提供服务。
3. 对每个模型/provider 组合进行基准测试，从而得出一份我们乐于推荐的清单。

Console 是一个 AI 网关，让你可以访问这些模型。

## 目标

我们构建 Console 是为了：

1. **基准测试**最适合编码 agent 的模型和 provider。
2. 提供**最高质量**的选项，不降级性能，也不路由到更便宜的 provider。
3. 通过按成本价销售来传递**降价**，仅加收覆盖处理费用的加价。
4. **不锁定**：Console 可与任何编码 agent 配合使用，你也可以在 OpenCode 中使用其他 provider。
