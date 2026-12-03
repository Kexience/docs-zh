---
source_url: https://zed.dev/docs/ai/use-api-access
source_hash: sha256:b164ec181d366233ab55bfef5968c6d0f4c068695e5ccd05b1680829108484b0
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 使用 API 访问

当提供方向你提供 API 密钥、API 额度、充值或按用量计费时，请使用 API 访问。

付费 API 额度、按用量计费和充值都属于 API 访问，即使你是直接向提供方付款。当提供方给你 API 密钥时，请走这条路径。

## 支持的 API 提供方 {#providers}

Zed 为模型驱动的 Zed AI 功能支持以下一等 API 提供方：

- [Anthropic](#anthropic)
  - [自定义 Anthropic 模型](#anthropic-custom-models)
- [OpenAI API](#openai)
  - [自定义 OpenAI 模型](#openai-custom-models)
- [Google AI](#google-ai)
  - [自定义 Google AI 模型](#google-ai-custom-models)
- [Mistral](#mistral)
  - [自定义 Mistral 模型](#mistral-custom-models)
- [DeepSeek](#deepseek)
  - [自定义 DeepSeek 模型](#deepseek-custom-models)
- [xAI](#xai)
  - [自定义 xAI 模型](#xai-custom-models)
- [OpenCode API](#opencode)
  - [自定义 OpenCode 模型](#opencode-custom-models)
- [兼容 Anthropic 的端点](#anthropic-compatible)
- [兼容 OpenAI 的端点](#openai-compatible)

## API 访问适用于什么 {#support}

API 访问用于 Zed 智能体、行内助手、Git 提交信息生成、会话摘要以及类似的 Zed 自有 AI 功能。

外部智能体和终端会话通常在智能体或 CLI 自身中配置模型访问。关于智能体路径与模型访问路径之间的区别，见[智能体](./agents.md)。

## API 密钥与环境变量 {#api-keys}

大多数 API 访问提供方可以在 **Settings → AI → LLM Providers** 页面上用 <code class="hljs">agent: open settings</code> 配置。通过 Zed 保存的密钥存储在系统钥匙串中，而不是 `settings.json` 中。

Zed 也会读取提供方专属的环境变量。非空的[环境变量](../environment.md)优先于钥匙串中的值。如果某个密钥来自环境变量，请取消设置该变量并重启 Zed 以停止使用它。

| 提供方            | 环境变量                                              |
| ----------------- | ----------------------------------------------------- |
| Anthropic         | `ANTHROPIC_API_KEY`                                   |
| OpenAI            | `OPENAI_API_KEY`                                      |
| Google AI         | `GEMINI_API_KEY`，回退到 `GOOGLE_AI_API_KEY`          |
| Mistral           | `MISTRAL_API_KEY`                                     |
| DeepSeek          | `DEEPSEEK_API_KEY`                                    |
| xAI               | `XAI_API_KEY`                                         |
| OpenCode          | `OPENCODE_API_KEY`                                    |
| OpenRouter        | `OPENROUTER_API_KEY`                                  |
| Vercel AI Gateway | `VERCEL_AI_GATEWAY_API_KEY`                           |
| Ollama            | `OLLAMA_API_KEY`                                      |
| LM Studio         | `LMSTUDIO_API_KEY`                                    |

兼容 OpenAI 的提供方的环境变量由所配置的提供方 ID 转换为大写蛇形命名并加上 `_API_KEY` 生成。例如，提供方 ID `my-gateway` 使用 `MY_GATEWAY_API_KEY`。

## 自定义请求头 {#custom-headers}

你可以为 Zed 向受支持的基于 HTTP 的提供方发出的每个请求附加额外的 HTTP 请求头。这在对企业环境或可观测性工具中很有用。

用 `language_models.<provider>.custom_headers` 配置它们：

```json 
{
  "language_models": {
    "openai": {
      "custom_headers": {
        "Fancy-Auth": "Bearer <your-fancy-key>",
        "X-My-Tag": "zed"
      }
    }
  }
}
```

`custom_headers` 受 Amazon Bedrock、Anthropic、DeepSeek、Google AI、LM Studio、Mistral、Ollama、OpenAI、兼容 OpenAI 的提供方、OpenCode、OpenRouter、[Vercel AI Gateway](./use-a-gateway.md)和 xAI 支持。

Zed 为每个提供方管理的请求头，例如 `Authorization`、`Content-Type`、`Accept` 以及提供方专属的认证请求头，如果你尝试覆盖它们，会被忽略并给出警告。

## 远程项目 {#remote-projects}

用于 Zed AI 功能的 Zed LLM 提供方在本地 Zed 应用中初始化。在 SSH、开发容器和其他远程项目中，Zed 中保存的 API 密钥从本地系统钥匙串读取，提供方环境变量从本地 Zed 进程环境读取。

外部智能体和终端会话可能运行自己的进程并使用它们自己的远程或本地环境。见[外部智能体](./external-agents.md)和[终端会话](./terminal-threads.md)。

## 提供方说明 {#provider-notes}

### Anthropic {#anthropic}

当你拥有 Anthropic API 密钥或 API 额度时，请使用 Anthropic API 访问。Claude Pro 和 Max 订阅是独立的；见[使用已有订阅](./use-an-existing-subscription.md#claude)。

1. 注册 Anthropic 并[创建 API 密钥](https://console.anthropic.com/settings/keys)。
2. 确保你的 Anthropic 账户有 API 额度。
3. 用 <code class="hljs">agent: open settings</code> 打开智能体设置并前往 Anthropic 部分。
4. 输入你的 Anthropic API 密钥。

Zed 也会从本地 Zed 进程的环境变量中读取 `ANTHROPIC_API_KEY`。

#### 自定义 Anthropic 模型 {#anthropic-custom-models}

当你需要替代的模型 ID、显示名称、上下文窗口、输出限制、工具覆盖或思考模式时，在设置中添加自定义 Anthropic 模型。

```json 
{
  "language_models": {
    "anthropic": {
      "available_models": [
        {
          "name": "claude-3-5-sonnet-20240620",
          "display_name": "Sonnet 2024-June",
          "max_tokens": 128000,
          "max_output_tokens": 2560,
          "tool_override": "some-model-that-supports-toolcalling"
        }
      ]
    }
  }
}
```

对于支持扩展思考的 Anthropic 模型，添加 `mode` 配置：

```json 
{
  "language_models": {
    "anthropic": {
      "available_models": [
        {
          "name": "claude-sonnet-4-latest",
          "display_name": "claude-sonnet-4-thinking",
          "max_tokens": 200000,
          "mode": {
            "type": "thinking",
            "budget_tokens": 4096
          }
        }
      ]
    }
  }
}
```

### OpenAI API {#openai}

当你拥有 OpenAI API 密钥或 API 账单时，请使用 OpenAI API 访问。ChatGPT Plus 和 Pro 订阅使用不同的设置路径；见[使用已有订阅](./use-an-existing-subscription.md#chatgpt)。

1. 访问 OpenAI 平台并[创建 API 密钥](https://platform.openai.com/account/api-keys)。
2. 确保你的 OpenAI 账户有额度或已启用计费。
3. 用 <code class="hljs">agent: open settings</code> 打开智能体设置并前往 OpenAI 部分。
4. 输入你的 OpenAI API 密钥。

Zed 也会从本地 Zed 进程的环境变量中读取 `OPENAI_API_KEY`。

#### 自定义 OpenAI 模型 {#openai-custom-models}

当你需要替代的模型 ID、预览版发布或自定义请求参数时，在你的设置文件中添加自定义 OpenAI 模型。

```json 
{
  "language_models": {
    "openai": {
      "available_models": [
        {
          "name": "gpt-5.2",
          "display_name": "gpt-5.2 high",
          "reasoning_effort": "high",
          "max_tokens": 272000,
          "max_completion_tokens": 20000
        }
      ]
    }
  }
}
```

你必须在 `max_tokens` 中提供该模型的上下文窗口。对于侧重推理的模型，请设置 `max_completion_tokens` 以避免高昂的推理 token 成本。

### Google AI {#google-ai}

当你拥有 Gemini API 密钥时，请使用 Google AI API 访问。

1. 前往 Google AI Studio 并[创建 API 密钥](https://aistudio.google.com/app/apikey)。
2. 用 <code class="hljs">agent: open settings</code> 打开[智能体设置](./agent-settings.md)并前往 Google AI 部分。
3. 输入你的 Google AI API 密钥。

Zed 会从本地 Zed 进程的环境变量中读取 `GEMINI_API_KEY`，回退到 `GOOGLE_AI_API_KEY`。

#### 自定义 Google AI 模型 {#google-ai-custom-models}

当你需要特定的 Gemini 模型版本（包括实验性模型）或思考模式配置时，添加自定义 Google AI 模型。

```json 
{
  "language_models": {
    "google": {
      "available_models": [
        {
          "name": "gemini-3.1-pro-preview",
          "display_name": "Gemini 3.1 Pro",
          "max_tokens": 1000000,
          "mode": {
            "type": "thinking",
            "budget_tokens": 24000
          }
        },
        {
          "name": "gemini-3-flash-preview",
          "display_name": "Gemini 3 Flash (Thinking)",
          "max_tokens": 1000000,
          "mode": {
            "type": "thinking",
            "budget_tokens": 24000
          }
        }
      ]
    }
  }
}
```

### Mistral {#mistral}

当你拥有 Mistral API 密钥时，请使用 Mistral API 访问。

1. 访问 Mistral 平台并[创建 API 密钥](https://console.mistral.ai/api-keys/)。
2. 用 <code class="hljs">agent: open settings</code> 打开智能体设置并前往 Mistral 部分。
3. 输入你的 Mistral API 密钥。

Zed 也会从本地 Zed 进程的环境变量中读取 `MISTRAL_API_KEY`。

#### 自定义 Mistral 模型 {#mistral-custom-models}

当你需要替代的模型 ID、自定义限制、工具支持、图像支持或自定义端点时，添加自定义 Mistral 模型。

```json 
{
  "language_models": {
    "mistral": {
      "api_url": "https://api.mistral.ai/v1",
      "available_models": [
        {
          "name": "mistral-tiny-latest",
          "display_name": "Mistral Tiny",
          "max_tokens": 32000,
          "max_output_tokens": 4096,
          "max_completion_tokens": 1024,
          "supports_tools": true,
          "supports_images": false
        }
      ]
    }
  }
}
```

### DeepSeek {#deepseek}

当你拥有付费 API 用量、充值或 API 密钥时，请使用 DeepSeek API 访问。在 Zed 中，DeepSeek 属于 API 访问，而不是订阅登录。

1. 访问 DeepSeek 平台并[创建 API 密钥](https://platform.deepseek.com/api_keys)。
2. 用 <code class="hljs">agent: open settings</code> 打开智能体设置并前往 DeepSeek 部分。
3. 输入你的 DeepSeek API 密钥。

Zed 也会从本地 Zed 进程的环境变量中读取 `DEEPSEEK_API_KEY`。

#### 自定义 DeepSeek 模型 {#deepseek-custom-models}

当你需要替代的模型 ID、自定义 token 限制或自定义端点时，添加自定义 DeepSeek 模型。

```json 
{
  "language_models": {
    "deepseek": {
      "api_url": "https://api.deepseek.com/v1",
      "available_models": [
        {
          "name": "deepseek-flash",
          "display_name": "DeepSeek V4.1 Flash",
          "max_tokens": 1000000,
          "max_output_tokens": 384000
        },
        {
          "name": "deepseek-v4-pro",
          "display_name": "DeepSeek V4 Pro",
          "max_tokens": 1000000,
          "max_output_tokens": 384000
        }
      ]
    }
  }
}
```

### xAI {#xai}

当你拥有 xAI API 密钥时，请使用 xAI API 访问。

1. [在 xAI Console 中创建 API 密钥](https://console.x.ai/team/default/api-keys)。
2. 用 <code class="hljs">agent: open settings</code> 打开智能体设置并前往 xAI 部分。
3. 输入你的 xAI API 密钥。

Zed 也会从本地 Zed 进程的环境变量中读取 `XAI_API_KEY`。

#### 自定义 xAI 模型 {#xai-custom-models}

当你需要替代的 Grok 模型 ID、自定义限制、图像支持或自定义端点时，添加自定义 xAI 模型。

```json 
{
  "language_models": {
    "x_ai": {
      "api_url": "https://api.x.ai/v1",
      "available_models": [
        {
          "name": "grok-1.5",
          "display_name": "Grok 1.5",
          "max_tokens": 131072,
          "max_output_tokens": 8192
        },
        {
          "name": "grok-1.5v",
          "display_name": "Grok 1.5V (Vision)",
          "max_tokens": 131072,
          "max_output_tokens": 8192,
          "supports_images": true
        }
      ]
    }
  }
}
```

### OpenCode API {#opencode}

当你拥有 OpenCode API 密钥时，请使用 OpenCode API 访问。OpenCode Zen 和 Go 影响哪些 OpenCode 模型可用。

Zed 不会用 OAuth 登录 OpenCode，也不会检测你的 OpenCode 订阅；它使用保存在系统钥匙串中的 OpenCode API 密钥或 `OPENCODE_API_KEY`。

1. 访问 [OpenCode Console](https://opencode.ai/auth) 并创建一个账户。
2. 要使用 Zen 或 Go 模型，请确保你有足够的额度或一个有效的
   订阅。在 Zed 的智能体中将 OpenCode 作为提供方使用时，OpenCode Free 模型不可用。你可以在 Zed 中通过把 OpenCode 作为
   [通过 ACP 的外部智能体](https://zed.dev/acp/agent/opencode)运行来使用它们。
3. 从 OpenCode Console 的 API Keys 部分生成 API 密钥。
4. 用 <code class="hljs">agent: open settings</code> 打开智能体设置并前往 OpenCode 部分。
5. 输入你的 OpenCode API 密钥。

Zed 也会从本地 Zed 进程的环境变量中读取 `OPENCODE_API_KEY`。

Zed 会从 OpenCode 获取可用的 Zen 和 Go 模型及其能力。由于 OpenCode Free 模型只允许在 OpenCode 内部使用，它们会被排除。

默认情况下，Zen 和 Go 模型都会显示。你可以通过把以下内容添加到设置文件来隐藏 Zen 或 Go 模型：

```json 
{
  "language_models": {
    "opencode": {
      "show_zen_models": true,
      "show_go_models": true
    }
  }
}
```

#### 自定义 OpenCode 模型 {#opencode-custom-models}

添加自定义 OpenCode 模型以使用自定义端点，或配置发现结果未包含的模型。自定义条目会覆盖同 `name` 与 `subscription` 的已获取模型。

在你的设置文件中添加自定义模型：

```json 
{
  "language_models": {
    "opencode": {
      "available_models": [
        {
          "name": "my-custom-model",
          "display_name": "My Custom Model",
          "max_tokens": 123456,
          "max_output_tokens": 98765,
          "protocol": "openai_chat",
          "reasoning_effort_levels": ["low", "medium", "high", "max"],
          "interleaved_reasoning": false,
          "subscription": "go",
          "custom_model_api_url": "https://example.com/zen"
        }
      ]
    }
  }
}
```

自定义 OpenCode 模型可用的配置选项如下：

- `name`（必填）：OpenCode 使用的模型 ID，例如 `glm-9000`
- `display_name`（可选）：UI 中显示的人类可读模型名，例如 `Custom GLM 9000`
- `max_tokens`（必填）：模型上下文窗口最大值，例如 `1000000`
- `max_output_tokens`（可选）：模型可生成的最大 token 数，例如 `64000`
- `protocol`（可选，默认 `"openai_chat"`）：模型 API 协议，取值为 `"anthropic"`、`"openai_responses"`、`"openai_chat"` 或 `"google"` 之一
- `reasoning_effort_levels`（可选）：支持的推理力度级别列表，例如 `["none", "low", "medium", "high", "xhigh", "max"]`。列表中的最后一个值用作默认值
- `interleaved_reasoning`（可选，默认 `false`）：思考 token 是否作为专用的 `reasoning_content` 字段发送。仅在使用 `openai_chat` 协议时适用
- `subscription`（可选）：`"zen"` 或 `"go"`；默认为 `"zen"`
- `custom_model_api_url`（可选）：用来替代默认 OpenCode API 的自定义 API base URL

自定义 OpenCode 模型会列在智能体面板的模型下拉菜单中。

### 兼容 Anthropic 的端点 {#anthropic-compatible}

当某个服务实现了 Anthropic 的 [Messages API](https://docs.anthropic.com/en/api/messages)（`/v1/messages`），并为你提供自定义 base URL、模型 ID 和 API 密钥时，请使用兼容 Anthropic 的端点。

你可以用 <code class="hljs">agent: open settings</code> 从智能体设置添加兼容 Anthropic 的自定义提供方。在 [LLM 提供方](./llm-providers.md)部分寻找 `Add Provider`，选择 `Anthropic`，然后填写提供方名称、API URL、模型 ID 和上下文窗口。

你也可以在设置文件中配置该提供方：

```json 
{
  "language_models": {
    "anthropic_compatible": {
      "Some Provider": {
        "api_url": "https://api.someprovider.com",
        "custom_headers": {
          "X-Some-Header": "some-value"
        },
        "available_models": [
          {
            "name": "some-model",
            "display_name": "Some Model",
            "max_tokens": 200000,
            "max_output_tokens": 32000,
            "capabilities": {
              "tools": true,
              "images": false,
              "prompt_caching": false
            }
          }
        ]
      }
    }
  }
}
```

默认情况下，兼容 Anthropic 的模型继承以下能力：

- `tools`：`true`
- `images`：`false`
- `prompt_caching`：`false`

启用 `prompt_caching` 可为[提示词缓存](https://docs.anthropic.com/en/docs/build-with-claude/prompt-caching)发送显式的 `cache_control` 断点；如果提供方拒绝包含它们的请求，请保持禁用。

可选的 `custom_headers` 映射会为每个请求附加额外请求头，有些提供方需要这样。Zed 管理的请求头（例如 `X-Api-Key` 和 `Anthropic-Version`）无法被覆盖。

模型还支持可选的 `default_temperature`、`extra_beta_headers`（作为 `anthropic-beta` 请求头发送）、`mode` 和 `tool_override` 字段，它们的行为与[自定义 Anthropic 模型](#anthropic-custom-models)中的相同。

在提供方设置 UI 中输入 API 密钥，或设置生成的环境变量（`<PROVIDER_NAME>_API_KEY`；在上面的示例中为 `SOME_PROVIDER_API_KEY`）。不要把 API 密钥放在 `settings.json` 中。

### 兼容 OpenAI 的端点 {#openai-compatible}

当你拥有自定义 base URL、模型 ID 和 API 密钥时，请使用兼容 OpenAI 的端点。

你可以用 <code class="hljs">agent: open settings</code> 从智能体设置添加兼容 OpenAI 的自定义提供方。在 LLM 提供方部分寻找 `Add Provider`，然后填写提供方名称、API URL、模型 ID 和上下文窗口。

你也可以在设置文件中配置该提供方：

```json 
{
  "language_models": {
    "openai_compatible": {
      "my-provider": {
        "api_url": "https://example.com/v1",
        "available_models": [
          {
            "name": "my-model",
            "display_name": "My Model",
            "max_tokens": 128000
          }
        ]
      }
    }
  }
}
```

默认情况下，兼容 OpenAI 的模型继承以下能力：

- `tools`：`true`
- `images`：`false`
- `parallel_tool_calls`：`false`
- `prompt_cache_key`：`false`
- `chat_completions`：`true`
- `interleaved_reasoning`：`false`
- `max_tokens_parameter`：`false`

如果某个模型只能配合 Responses API 使用，请把 `capabilities.chat_completions` 设为 `false`。Zed 会为该模型使用 Responses 端点。

对于推理模型（例如 GPT-5），把 `reasoning_effort` 设为你的端点所支持的、非 `none` 的力度级别。这会在智能体面板中启用思考，并告诉 Zed 在启用思考时发送哪个力度。添加兼容 OpenAI 的提供方时，提供方设置 UI 可以配置此项。Zed 在 chat-completions 请求中发送 OpenAI 风格的 `reasoning_effort`。

如果该模型需要 Responses API 来保存推理状态，请把 `capabilities.chat_completions` 设为 `false`：

```json 
{
  "language_models": {
    "openai_compatible": {
      "my-provider": {
        "api_url": "https://example.com/v1",
        "available_models": [
          {
            "name": "gpt-5",
            "max_tokens": 272000,
            "reasoning_effort": "high",
            "capabilities": {
              "tools": true,
              "images": false,
              "parallel_tool_calls": false,
              "prompt_cache_key": false,
              "chat_completions": false,
              "interleaved_reasoning": false,
              "max_tokens_parameter": false
            }
          }
        ]
      }
    }
  }
}
```

有效的设置值为 `"none"`、`"minimal"`、`"low"`、`"medium"`、`"high"`、`"xhigh"` 和 `"max"`。当你需要为某个端点强制关闭推理时，在 `settings.json` 中使用 `"none"`；提供方设置 UI 会为支持思考的模型暴露非 `none` 的取值。对于应通过专用 `reasoning_content` 字段接收先前思考内容的 chat-completions 端点，还要把 `capabilities.interleaved_reasoning` 设为 `true`。如果端点期望以 `max_tokens` 而非 `max_completion_tokens` 给出输出 token 限制，请把 `capabilities.max_tokens_parameter` 设为 `true`。

例如，一个具有最大 OpenAI 风格推理力度、流式思考以及 `max_tokens` 输出限制的 chat-completions 端点可以这样配置：

```json 
{
  "language_models": {
    "openai_compatible": {
      "my-reasoning-provider": {
        "api_url": "https://example.com/v1",
        "available_models": [
          {
            "name": "reasoning-model",
            "max_tokens": 1000000,
            "max_output_tokens": 128000,
            "reasoning_effort": "max",
            "capabilities": {
              "tools": true,
              "images": false,
              "parallel_tool_calls": false,
              "prompt_cache_key": false,
              "chat_completions": true,
              "interleaved_reasoning": true,
              "max_tokens_parameter": true
            }
          }
        ]
      }
    }
  }
}
```

在提供方设置 UI 中输入 API 密钥，或设置生成的环境变量。不要把 API 密钥放在 `settings.json` 中。
