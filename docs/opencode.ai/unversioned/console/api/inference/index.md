---
source_url: https://opencode.ai/docs/console/api/inference/
source_hash: sha256:a255d939dca5e80c812b19afa046fa9e641ac3bce2e9691c375df60a0587c532
translated_at: 2026-11-29T10:21:28+08:00
translation_version: 3
---

# Inference API

Console 推理服务从 `https://opencode.ai/inference` 提供兼容 OpenAI、Anthropic 和 Gemini 的 API。向与模型所属 API 系列匹配的端点发送 JSON `POST` 请求，或使用 [AI SDK](ai-sdk/index.md) provider。

要以折扣批量发送 Messages、Chat Completions、Responses 或 Embeddings 请求并稍后读取结果，请使用 [Batch API](batches/index.md)。

```bash
curl -X POST "https://opencode.ai/inference/openai/v1/chat/completions" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "kimi-k3",
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```

## 身份验证

将 `<token>` 替换为在 [Console](../../index.md) 中创建的[个人 API 密钥](../index.md#personal-api-keys)或[服务账号密钥](../index.md#service-accounts)。付费模型需要该请求头。免费层聊天模型仅在 OpenCode 内部可用；其他客户端即使携带 API 密钥也会收到 HTTP `403`。在其他客户端中请使用付费模型或 [Go](../../go/index.md) 订阅。

```text
Authorization: Bearer <token>
```

## 端点

| API                     | 路径                                                      |
| ----------------------- | --------------------------------------------------------- |
| OpenAI Chat Completions | `/inference/openai/v1/chat/completions`                   |
| OpenAI Responses        | `/inference/openai/v1/responses`                          |
| Anthropic Messages      | `/inference/anthropic/v1/messages`                        |
| Gemini                  | `/inference/google/v1beta/models/<model>:generateContent` |
| System One (decisions)  | `/inference/systemone/v1/systemone`                       |
| OpenAI Decisions        | `/inference/openai/v1/decisions`                          |
| OpenAI Embeddings       | `/inference/openai/v1/embeddings`                         |

每个模型由一个 API 系列提供服务。请参阅[模型端点](../../models/index.md#端点)表，或获取实时列表：

```bash
curl https://opencode.ai/inference/v1/models
```

[模型列表 API](https://opencode.ai/console/api/models) 解释了响应中的每个字段，以及包含你已连接 provider 的 Console 列表。

### OpenAI Chat Completions

开放模型（如 `kimi-k3`、`glm-5.3`、`minimax-m3`）以及免费模型使用 Chat Completions API。

```bash
curl -X POST "https://opencode.ai/inference/openai/v1/chat/completions" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "glm-5.3",
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```

### OpenAI Responses

GPT 模型使用 Responses API。

```bash
curl -X POST "https://opencode.ai/inference/openai/v1/responses" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-6.1-sol",
    "input": "Say hi"
  }'
```

### Anthropic Messages

Claude 和 Qwen 模型使用 Messages API。`max_tokens` 为必填项。

```bash
curl -X POST "https://opencode.ai/inference/anthropic/v1/messages" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "claude-sonnet-5-5",
    "max_tokens": 1024,
    "messages": [{ "role": "user", "content": "Say hi" }]
  }'
```

### Gemini

Gemini 模型在路径中接收模型和方法。将 `:generateContent` 替换为 `:streamGenerateContent` 以流式传输响应。

```bash
curl -X POST "https://opencode.ai/inference/google/v1beta/models/gemini-4-argon:generateContent" \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{ "parts": [{ "text": "Say hi" }] }]
  }'
```

### System One

`jev-1.14`、`gemini-decision-1` 和 `gpt-6-luna-decision` 等决策模型不生成文本，而是回答关于 `state` 的类型化问题。问题类型和媒体输入参见[决策模型](../../models/index.md#jev)。

```bash
curl -X POST "https://opencode.ai/inference/systemone/v1/systemone" \
  -H "Authorization: Bearer ***" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "jev-1.14",
    "state": "My card was charged twice and I need a refund today",
    "questions": { "urgent": { "type": "noul", "instructions": "Is this request urgent?" } }
  }'
```

这些模型也接受 OpenAI 的 Decisions 格式，端点为 `/inference/openai/v1/decisions`。

### OpenAI Embeddings

`text-embedding-3-small`、`qwen3-embedding-8b` 等嵌入模型使用 Embeddings API。全部模型和选项参见[嵌入模型](../../models/index.md#embedding-models)。

```bash
curl -X POST "https://opencode.ai/inference/openai/v1/embeddings" \
  -H "Authorization: Bearer ***" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-embedding-8b",
    "input": "How do I reset my password?"
  }'
```

[Go](../../go/index.md#端点)会在它包含的决策模型和嵌入模型上以 `/inference/go` 下的相同路径提供这些模型。

## 费用

每个响应都会在 API 已返回的用量信息旁报告本次请求的费用：OpenAI 和 Anthropic 在 `usage` 中，Gemini 在 `usageMetadata` 中。流式响应会在携带最终用量的事件中报告该费用：对于启用了 `stream_options.include_usage` 的 Chat Completions，是最终用量块；对于 Responses，是 `response.completed`；对于 Messages，是 `message_delta`；对于 Gemini，是最后一个块。

```json
"usage": {
  "prompt_tokens": 1200,
  "completion_tokens": 300,
  "cost": 0.00412,
  "opencode": {
    "billing_source": "balance",
    "list_cost": 0.00412,
    "tokens": { "input": 1200, "output": 300, "reasoning": 120, "cache_read": 8000, "cache_write_5m": 0, "cache_write_1h": 0 }
  }
}
```

| 字段                     | 含义                                                                                                                      |
| ------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `cost`                    | 从你的余额中扣除的美元金额。免费模型以及在限额内使用 [Go](../../go/index.md) 时为 `0`。使用你自己的 provider 密钥时，为你的 provider 收费的估算值，除非该 provider 自行报告；当模型没有价格时缺失。 |
| `opencode.billing_source` | `free`、`balance`、`go`、`go-plus` 或 `byok`（你自己的 provider 密钥）。                                                       |
| `opencode.list_cost`      | 按模型价格计算的美元金额，包含高峰时段和长上下文定价。                                              |
| `opencode.estimated`      | 当 `cost` 是按模型价格估算的金额而非 OpenCode 实际收取的金额时为 `true`。仅在使用你自己的 provider 密钥时设置。 |
| `opencode.allowance`      | 仅 Go：该请求计入你的[用量限额](../../go/index.md#usage-limits)的金额，以套餐月度限额的美元数表示。 |
| `opencode.tokens`         | 向你计费的 token。`input` 不包含缓存读取和写入；`output` 包含 `reasoning`。                      |

图像生成会在响应上报告相同字段，并在流式响应中每张完成的图像上报告截至当时的费用。费用在响应结束时确定，早于你的余额或 Go 用量更新。如果请求期间你的余额或 Go 限额耗尽，实际扣费可能少于报告金额，但绝不会更多。
