---
source_url: https://zed.dev/docs/ai/use-a-gateway
source_hash: sha256:3d0fbccd4cbba349fc50d9cf2ed4df3dcaeb2f3c8834cd3a5d4eb31b215f753e
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 使用网关

当你的模型请求经由 OpenRouter、Vercel AI Gateway、Amazon Bedrock 或其他兼容 OpenAI 的服务等平台路由时，请使用网关。

| 网关                      | Zed AI 功能 | [外部智能体](./external-agents.md)      | 终端会话         | 备注                                         |
| ------------------------- | --------------- | --------------------------------------- | ---------------- | -------------------------------------------- |
| OpenRouter                | 是              | 独立配置                                | 独立配置         | 使用 OpenRouter API 访问                     |
| Vercel AI Gateway         | 是              | 独立配置                                | 独立配置         | 使用 Vercel AI Gateway API 访问              |
| Amazon Bedrock            | 是              | 独立配置                                | 独立配置         | 使用 AWS 凭证或 Bedrock bearer token         |
| 兼容 OpenAI 的网关        | 是              | 独立配置                                | 独立配置         | 配置 base URL、模型和密钥                    |

## OpenRouter {#openrouter}

当你希望通过 OpenRouter 路由 Zed AI 功能时，请使用 OpenRouter。

1. 访问 [OpenRouter](https://openrouter.ai) 并创建一个账户。
2. 从你的 [OpenRouter 密钥页面](https://openrouter.ai/keys)生成一个 API 密钥。
3. 用 <code class="hljs">agent: open settings</code> 打开 **Settings → AI → LLM Providers**，找到 OpenRouter 一行。
4. 输入你的 OpenRouter API 密钥。

Zed 也会从本地 Zed 进程的环境变量中读取 `OPENROUTER_API_KEY`。

当使用 OpenRouter 作为你的助手提供方时，请在设置中显式选择一个模型：

```json 
{
  "agent": {
    "default_model": {
      "provider": "openrouter",
      "model": "openrouter/auto"
    }
  }
}
```

`openrouter/auto` 模型会把请求路由到由 OpenRouter 选出的可用模型。你也可以指定通过 OpenRouter API 可用的任何模型。

### OpenRouter 自定义模型 {#openrouter-custom-models}

你可以在设置中向 OpenRouter 提供方添加自定义模型：

```json 
{
  "language_models": {
    "open_router": {
      "api_url": "https://openrouter.ai/api/v1",
      "available_models": [
        {
          "name": "google/gemini-2.0-flash-thinking-exp",
          "display_name": "Gemini 2.0 Flash (Thinking)",
          "max_tokens": 200000,
          "max_output_tokens": 8192,
          "supports_tools": true,
          "supports_images": true,
          "mode": {
            "type": "thinking",
            "budget_tokens": 8000
          }
        }
      ]
    }
  }
}
```

自定义模型条目支持 `name`、`display_name`、`max_tokens`、`max_output_tokens`、`max_completion_tokens`、`supports_tools`、`supports_images` 和 `mode` 等字段。

### OpenRouter 提供方路由 {#openrouter-provider-routing}

你可以通过每个模型条目上的 `provider` 对象，控制 OpenRouter 在上游提供方之间如何路由自定义模型的请求。

支持的字段包括 `order`、`allow_fallbacks`、`require_parameters`、`data_collection`、`only`、`ignore`、`quantizations` 和 `sort`。

```json 
{
  "language_models": {
    "open_router": {
      "available_models": [
        {
          "name": "openrouter/auto",
          "display_name": "Auto Router",
          "max_tokens": 2000000,
          "supports_tools": true,
          "provider": {
            "order": ["anthropic", "openai"],
            "allow_fallbacks": true,
            "require_parameters": true,
            "data_collection": "allow"
          }
        }
      ]
    }
  }
}
```

## Vercel AI Gateway {#vercel-ai-gateway}

当你希望通过 Vercel 路由 Zed AI 功能时，请使用 Vercel AI Gateway。

1. 从你的 Vercel AI Gateway 密钥页面创建一个 API 密钥。
2. 用 <code class="hljs">agent: open settings</code> 打开 **Settings → AI → LLM Providers**，找到 Vercel AI Gateway 一行。
3. 输入你的 Vercel AI Gateway API 密钥。

Zed 也会从本地 Zed 进程的环境变量中读取 `VERCEL_AI_GATEWAY_API_KEY`。

你可以在设置中为 Vercel AI Gateway 设置自定义端点：

```json 
{
  "language_models": {
    "vercel_ai_gateway": {
      "api_url": "https://ai-gateway.vercel.sh/v1"
    }
  }
}
```

## Amazon Bedrock {#amazon-bedrock}

当你希望通过 AWS 获得模型访问时，请使用 Amazon Bedrock。Zed 会列出在你的区域中拥有[推理配置档](https://docs.aws.amazon.com/bedrock/latest/userguide/inference-profiles.html)的模型。

Bedrock 支持具备流式工具调用能力的模型。见 [Amazon Bedrock 的工具使用文档](https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference-supported-models-features.html)。

你的 AWS 凭证需要以下权限：

- `bedrock:InvokeModelWithResponseStream`
- `bedrock:InvokeModel`
- `bedrock:ListInferenceProfiles`
- `bedrock:ListFoundationModels`

如果没有这两个 `List` 权限，Zed 会提供 [models.dev](https://models.dev) 为你的区域列出的模型。

Bedrock 支持带 Zed 前缀的 AWS 环境变量，这样 Zed 就不会覆盖或消耗你常规的 AWS 凭证：

- `ZED_ACCESS_KEY_ID`
- `ZED_SECRET_ACCESS_KEY`
- `ZED_SESSION_TOKEN`
- `ZED_AWS_REGION`
- `ZED_BEDROCK_BEARER_TOKEN`

### Bedrock 认证 {#bedrock-authentication}

你可以使用命名配置档、静态凭证或 Bedrock API 密钥进行认证。

对于命名配置档，在设置中配置 Bedrock：

```json 
{
  "language_models": {
    "bedrock": {
      "authentication_method": "named_profile",
      "region": "your-aws-region",
      "profile": "your-profile-name"
    }
  }
}
```

对于静态凭证，用 <code class="hljs">agent: open settings</code> 打开[智能体设置](./agent-settings.md)，前往 Amazon Bedrock 部分，输入访问密钥 ID、私有访问密钥和区域。

对于 Bedrock API 密钥，选择 API 密钥认证：

```json 
{
  "language_models": {
    "bedrock": {
      "authentication_method": "api_key",
      "region": "your-aws-region"
    }
  }
}
```

API 密钥本身存储在系统钥匙串中，而不是 `settings.json` 中。

### Bedrock 跨区域推理 {#bedrock-cross-region-inference}

Zed 会尽力为 Bedrock 使用[跨区域推理](https://docs.aws.amazon.com/bedrock/latest/userguide/cross-region-inference.html)。

默认情况下，Zed 使用区域推理配置档。要选用全局配置档，请添加 `allow_global`：

```json 
{
  "language_models": {
    "bedrock": {
      "authentication_method": "named_profile",
      "region": "your-aws-region",
      "profile": "your-profile-name",
      "allow_global": true
    }
  }
}
```

只有部分模型支持全局推理配置档。当前列表见 AWS Bedrock 受支持模型的文档。

### Bedrock Guardrails {#bedrock-guardrails}

有些 AWS 环境要求每次 Bedrock API 调用都带 guardrail。添加 `guardrail_identifier` 即可为所有 Bedrock 请求应用 guardrail：

```json 
{
  "language_models": {
    "bedrock": {
      "guardrail_identifier": "arn:aws:bedrock:us-east-1:123456789012:guardrail/abc123",
      "guardrail_version": "DRAFT"
    }
  }
}
```

### 自定义 Bedrock 模型 {#bedrock-custom-models}

用 `available_models` 添加 Zed 未列出的模型。把 Bedrock 模型 ID 作为 `name`，当你需要特定的推理配置档时包含区域前缀：

```json 
{
  "language_models": {
    "bedrock": {
      "available_models": [
        {
          "name": "arn:aws:bedrock:us-east-1:123456789012:application-inference-profile/abcdef123456",
          "display_name": "Grok 4.3 (ARN)",
          "max_tokens": 500000,
          "max_output_tokens": 131072,
          "supports_tools": true,
          "supports_images": true,
          "thinking": true
        },
        {
          "name": "us.moonshotai.kimi-k3",
          "display_name": "Kimi K3",
          "max_tokens": 1000000,
          "max_output_tokens": 64000,
          "supports_tools": true,
          "supports_images": true,
          "thinking": {
            "adaptive": true,
            "has_xhigh": true,
            "budget_tokens": 5000
          }
        }
      ]
    }
  }
}
```

`name` 会作为模型 ID 发送给 Bedrock。请使用完整 ID，在模型需要时包含地理前缀或 ARN（例如 `us.anthropic.claude-sonnet-4-7` 或 `us.xai.grok-4.6`）。为支持相应功能的模型设置 `supports_tools` 和 `supports_images`。把 `thinking` 设为 `true` 可启用思考，或设为包含 `"adaptive": true`、可选的 `"has_xhigh": true` 和可选 `budget_tokens` 的对象。对于拒绝 temperature 字段的模型（例如 xAI 和 MoonshotAI 的模型），请不要设置 `default_temperature`。

### Bedrock 自定义端点 {#bedrock-custom-endpoints}

要把 Bedrock Converse 请求发送到代理或网关而不是 AWS，请设置 `endpoint_url`：

```json 
{
  "language_models": {
    "bedrock": {
      "endpoint_url": "https://gateway.example.com/bedrock",
      "region": "us-east-1",
      "authentication_method": "api_key"
    }
  }
}
```

[Mantle 模型](#bedrock-mantle-models)通过另一项服务调用，请求结构也不同，因此它们会忽略 `endpoint_url` 并直接发往 AWS。

如果你的网关通过 Converse API 提供其中某个模型，请把它添加为[自定义 Bedrock 模型](#bedrock-custom-models)，让 Zed 通过 `endpoint_url` 调用它。把网关期望的模型 ID 作为 `name`：

```json 
{
  "language_models": {
    "bedrock": {
      "endpoint_url": "https://gateway.example.com/bedrock",
      "available_models": [
        {
          "name": "us.openai.gpt-5.6-luna",
          "display_name": "GPT-5.6 Luna (Gateway)",
          "max_tokens": 1000000,
          "max_output_tokens": 128000,
          "supports_tools": true,
          "supports_images": true
        }
      ]
    }
  }
}
```

不要使用 `mantle_available_models` 中某个模型已经用作 `name` 的 ID。ID 相同的 Mantle 模型会替换该自定义模型，请求因此会发往 AWS 而不是你的网关。

### Bedrock Mantle 模型 {#bedrock-mantle-models}

`bedrock-mantle` 是 AWS 兼容 OpenAI 的推理端点。Zed 没有内置的 Mantle 模型。

Mantle 模型需要针对 `bedrock-mantle` 端点的 IAM 权限（例如通过 `AmazonBedrockMantleInferenceAccess` 托管策略），此外还需要你现有 Bedrock 凭证已有的权限，并且 `bedrock-mantle` 仅在[部分 AWS 区域](https://docs.aws.amazon.com/bedrock/latest/userguide/bedrock-mantle.html#regions)可用。如果你尝试在这些区域之外使用 Mantle 模型，Zed 会报错并指出当前区域和受支持的区域。

#### 自定义 Bedrock Mantle 模型 {#bedrock-mantle-custom-models}

你可以用 `mantle_available_models` 添加通过 `bedrock-mantle` 提供的自定义模型：

```json 
{
  "language_models": {
    "bedrock": {
      "mantle_available_models": [
        {
          "name": "openai.gpt-oss-120b",
          "display_name": "GPT-OSS 120B",
          "max_tokens": 128000,
          "protocol": "chat_completions",
          "supports_tools": true,
          "supports_images": false,
          "supports_thinking": true
        }
      ]
    }
  }
}
```

`protocol` 选择通过哪个兼容 OpenAI 的 API 调用该模型，必须是 `chat_completions` 或 `responses`。对于接受 OpenAI 推理力度参数的自定义 Mantle 模型，把 `supports_thinking` 设为 `true`；Zed 随后会在思考力度选择器中提供 `low`、`medium`、`high` 和 `xhigh`，而禁用思考时会发送 `none`。

## 兼容 OpenAI 的网关 {#openai-compatible}

如果你的网关提供兼容 OpenAI 的 API，请按[使用 API 访问](./use-api-access.md#openai-compatible)进行配置。
