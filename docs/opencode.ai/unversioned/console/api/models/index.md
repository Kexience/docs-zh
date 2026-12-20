---
source_url: https://opencode.ai/docs/console/api/models
source_hash: sha256:8e8c4ff7e416f4be76dcb714c7014d17bc0a148ef8f1721c203ef5fc407fdcd7
translated_at: 2026-12-20T10:22:50+08:00
translation_version: 3
---

# 模型列表 API

模型列表有两种。[Console 列表](#console-模型列表)返回工作区能使用的一切，包括它连接的 provider。[推理列表](#推理模型列表)以 OpenAI 的列表结构返回公开的 OpenCode Models 与 Go 目录。

| 列表                                                | 返回内容                                                                    | Key    |
| --------------------------------------------------- | --------------------------------------------------------------------------- | ------ |
| [`/console/api/v1/models`](#console-模型列表)       | 调用者可用的每个 provider 和模型，已应用工作区的修改。                      | 必需   |
| [`/inference/v1/models`](#推理模型列表)             | OpenCode Models。不带 key 时返回每个公开模型；带 key 时返回其工作区可用的模型。 | 可选   |
| [`/inference/go/v1/models`](#推理模型列表)          | [Go](../../go/index.md)模型，结构相同。                                     | 可选   |

当你的客户端应提供与 OpenCode 相同的模型（包括已连接的 provider）时，使用 Console 列表。当你只需要 OpenCode Models 或 Go，或还没有 key 想先看公开目录时，使用推理列表。

## Console 模型列表

`GET https://opencode.ai/console/api/v1/models` 返回调用者可用的每个 provider，以及每个 provider 下可调用的模型。

```bash
curl --fail-with-body "https://opencode.ai/console/api/v1/models" \
  --header "Authorization: Bearer ***"
```

任何工作区成员都可以调用它：浏览器会话、OpenCode 登录、[个人 API key](../index.md#personal-api-keys)，或具备 **Models › Read** 的[服务账号 key](../index.md#service-accounts)。它遵循 Console 生成的 OpenCode 配置相同的规则，因此该列表与 OpenCode 中 `/models` 显示的内容一致。响应从不缓存（`Cache-Control: private, no-store`）。

### Provider

响应是一个以 provider ID 为键的对象，该 ID 即 OpenCode 使用的 ID。

| Provider ID                 | Provider                                                                                                                         |
| --------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| `opencode`                  | [OpenCode Models](../../models/index.md)，从工作区余额中计费。                                                                    |
| `opencode-go`               | [Go](../../go/index.md)模型。仅在订阅 Go 时出现。                                                                                |
| `console-<connection slug>` | 工作区添加的[连接](../../providers/index.md)，例如 `console-openai`、`console-anthropic` 或 `console-aws-bedrock`。              |

每个 provider 都有 `id`、`name` 和 `models`。`name` 是 OpenCode 显示的名称，通常是工作区名称后接 provider 名称。`models` 是一个以模型 ID 为键的对象。

### 示例

裁剪为一个 provider 和一个模型：

```json
{
  "opencode": {
    "id": "opencode",
    "name": "Acme Inc. / OpenCode",
    "models": {
      "claude-sonnet-5-5": {
        "type": "chat",
        "id": "claude-sonnet-5-5",
        "canonical_id": "anthropic/claude-sonnet-5-5",
        "name": "Claude Sonnet 5.5",
        "description": "Fast Claude model for everyday coding, agents, and knowledge work",
        "family": "claude-sonnet",
        "open_weights": false,
        "knowledge": "2026-06",
        "release_date": "2026-09-28",
        "last_updated": "2026-09-28",
        "modalities": {
          "input": ["text", "image/jpeg", "image/png", "application/pdf"],
          "output": ["text"]
        },
        "capabilities": {
          "tools": { "supported": true },
          "reasoning": {
            "supported": true,
            "effort": ["low", "medium", "high", "xhigh", "max"]
          }
        },
        "limit": {
          "context": 1000000,
          "output": 128000
        },
        "cost": {
          "text": {
            "input": {
              "price": 2,
              "cache": { "read": 0.1, "write": 2.5 }
            },
            "output": { "price": 10 }
          }
        },
        "api": {
          "messages": {
            "base_url": "https://opencode.ai/inference/anthropic/v1",
            "sdk": {
              "aisdk": "@ai-sdk/anthropic",
              "opencodeai": "@opencode/ai/providers/anthropic"
            }
          }
        }
      }
    }
  }
}
```

### 字段

每个模型都是 [models.dev](https://models.dev) 的 v2 条目，并应用了工作区的修改，因此字段就是 [models.dev 发布的那些](https://models.dev/experimental/v2.0/api.json)。被禁用的模型，以及 models.dev 标记为已弃用的模型不会出现。

| 字段           | 含义                                                                                                                                                                                                                |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `type`         | 模型种类，例如 `chat`、`embedding`、`image`、`video`、`transcription`、`speech` 或 `decision`。                                                                                                                                                         |
| `id`           | 请求中要发送的模型 ID。它也是 `models` 中的键。                                                                                                                                                                    |
| `name`         | 显示名称。                                                                                                                                                                                                          |
| `limit`        | `context` 是上下文窗口。`input` 在模型设置了输入上限时限制请求的输入。`output` 限制响应。                                                                                                                           |
| `cost`         | 美元价格。`text.input.price`、`text.input.cache.read`、`text.input.cache.write` 和 `text.output.price` 为每 1M tokens 的价格。转写模型使用带 `unit: "minute"` 的 `audio.input`，按字符计费的语音模型使用带 `unit: "character"` 的 `text.input`，均按每 1M 字符计价。`0` 表示免费。缺失的缓存字段表示该模型没有缓存价格。部分模型会带上 `cost.multipliers`，在它们指定的时段提高价格。 |
| `capabilities` | 模型能做什么，例如工具调用和推理力度。                                                                                                                                                                              |
| `modalities`   | 接受的输入类型，例如 `text`、`image/png` 或 `application/pdf`，以及输出类型。                                                                                                                                       |
| `api`          | 该模型要使用的 Console URL 和 SDK。参见[模型 API](#模型-api)。                                                                                                                                                      |

### 模型 API

`api` 只有一个条目，以模型使用的协议为键：OpenAI Chat Completions 为 `chat-completions`，OpenAI Responses 为 `responses`，Anthropic Messages 为 `messages`，Gemini 为 `generate-content`，[OpenAI Embeddings](../../models/index.md#embedding-models)为 `embeddings`，[OpenAI Transcriptions](../inference/index.md#speech-to-text)为 `transcriptions`，[OpenAI Speech](../inference/index.md#text-to-speech)为 `speech`。它是该协议在 models.dev 中的条目，把厂商 URL 换成了 Console 的 URL，并去掉了其他协议。

| 字段             | 含义                                                                                                                                                                                                                                                |
| ---------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `base_url`       | 为该模型发送请求的位置。OpenCode Models 使用 `https://opencode.ai/inference/...`，Go 使用 `https://opencode.ai/inference/go/...`，连接使用其 Console API URL，即 `https://opencode.ai/inference/custom/<connection_id>`。                          |
| `sdk.aisdk`      | 该协议的 AI SDK 包，与[模型端点](../../models/index.md#端点)表中的相同。                                                                                                                                                                      |
| `sdk.opencodeai` | OpenCode 加载的对应 provider 模块。                                                                                                                                                                                                                 |

你添加的连接上的模型看起来像这样。按 [Providers API](../providers/index.md#端点)中所述，追加该协议的路由，例如 `/chat/completions` 或 `/responses`。

```json
"api": {
  "responses": {
    "base_url": "https://opencode.ai/inference/custom/conn_...",
    "sdk": {
      "aisdk": "@ai-sdk/openai",
      "opencodeai": "@opencode/ai/providers/openai/responses"
    }
  }
}
```

## 推理模型列表

`GET https://opencode.ai/inference/v1/models` 列出 OpenCode Models，`GET https://opencode.ai/inference/go/v1/models` 列出 Go 模型。两者都返回 OpenAI 的列表结构。

```bash
curl https://opencode.ai/inference/v1/models
```

裁剪为一个模型及其常见字段：

```json
{
  "object": "list",
  "data": [
    {
      "id": "claude-sonnet-5-5",
      "object": "model",
      "created": 1795006281,
      "owned_by": "opencode",
      "name": "Claude Sonnet 5.5",
      "type": "chat",
      "limit": { "context": 1000000, "output": 128000 },
      "cost": {
        "text": {
          "input": { "price": 2, "cache": { "read": 0.1, "write": 2.5 } },
          "output": { "price": 10 }
        }
      }
    }
  ]
}
```

不带 key 时，列表包含每个公开模型。带 key 时，只包含该 key 所属工作区可用的模型，因此服务账号 key 需要 **Models › Read**。请在 `Authorization: Bearer` 或 `x-api-key` 中发送它。私有或已弃用的模型不会出现。

每一项先有 OpenAI 的 `id`、`object`、`created` 和 `owned_by`，然后是 [Console 列表](#字段)使用的相同 models.dev 字段：`name`、`type`、`limit`、`cost`、`capabilities`、`modalities`、`api`、`family`、`release_date` 等。与 Console 列表不同，推理列表不包含工作区的连接。如果 models.dev 数据暂时不可用，条目仍会出现，但只有 OpenAI 的字段，且 `name` 等于该 ID。

每个 Go 模型还有 `go`：它在各套餐上的月度用量上限（`monthly_usage`）、是否用请求进行训练（`training`）、是否不保留你的任何数据（`zdr`），以及是否有部分国家无法使用（`limited_regions`）。

## 错误

| 状态  | 含义                                                                     |
| ----- | ------------------------------------------------------------------------ |
| `401` | 没有凭证，或 key 已过期或被吊销。                                        |
| `403` | 该 key 无法列出模型。服务账号和 **自定义** key 需要 **Models › Read**。 |
