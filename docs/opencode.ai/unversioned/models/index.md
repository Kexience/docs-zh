---
source_url: https://opencode.ai/docs/models/
source_hash: sha256:cf3627891951113b9854f9ce89b095f7bd7f13afdb5be954180e835779ccd54d
translated_at: 2026-11-29T10:21:28+08:00
translation_version: 3
---

# 模型

使用 `/models` 为当前会话选择模型：

```text
/models
```

OpenCode 会列出 [models.dev](https://models.dev) 中的模型、provider 集成以及你的配置中的模型。选择器只显示已启用且其 provider 在当前项目中可用的模型。请在 [Providers](../providers/index.md) 中连接 provider。

## 选择

从 `/models` 中挑选一个条目，而不是猜测其 provider 或模型 ID。选择仅应用于当前会话，不会更改你的配置。

```text
anthropic/claude-sonnet-5-5
```

可用性因项目而异：

- 模型必须已启用。
- 其 provider 必须在当前项目中可用。
- 来自其他项目的凭证和配置不会自动带入。

## 运行

使用 `--model` 为单次命令行运行选择模型，而不更改配置的默认值：

```bash
opencode run --model anthropic/claude-sonnet-5-5 "Refactor parseToken"
```

Agent 和命令也可以选择自己的模型。参见 [Agents](../agents/index.md) 和 [Commands](../commands/index.md)。

## 默认值

在 `opencode.json` 或 `opencode.jsonc` 中设置 `model`，为新工作选择默认模型：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "model": "anthropic/claude-sonnet-5-5",
}
```

当配置的模型已启用且其 provider 可用时，它将成为目录默认值。否则，OpenCode 会回退到最新的可用受支持模型。

- 已为某个会话选择的模型优先于配置的默认值。
- 切换会话的模型不会重写配置文件。
- 根级 `model` 目前仅保留默认 provider 和模型，不保留 variant。

有关配置位置和优先级，参见 [Config](../config/index.md)。

## 免费模型

在服务器进程上设置 `OPENCODE_DISABLE_FREE_MODELS=1`（或 `true`）以隐藏[免费 OpenCode 模型](../console/models/index.md#free-models)：

```bash
OPENCODE_DISABLE_FREE_MODELS=1 opencode serve
```

对于共享的后台服务器：

```bash
opencode service set env OPENCODE_DISABLE_FREE_MODELS 1
```

免费是指输入价格为 0 的 `opencode` 或 `opencode-go` 模型。这些模型会从目录和默认值中消失；显式选择它们会失败并报 `Model unavailable`。在未登录状态下，`opencode` provider 不存在，直到你连接 OpenCode Console 账户或设置 `OPENCODE_API_KEY`，这会恢复其付费模型。

若要为组织中的所有人屏蔽免费模型，请改用策略。参见 [Enterprise](https://opencode.ai/enterprise#block-free-models)。

## Variant

Variant 是某个模型的命名选项，通常用于推理强度或 token 预算。在为一次运行、会话、agent 或命令选择时，添加 `#variant`：

```bash
opencode run --model openai/gpt-6.1-sol#high "Review this migration plan"
```

Variant 名称来自所选模型当前的目录元数据。诸如 `low`、`high` 和 `max` 之类的名称并非每个模型都可用，未知的 variant 会产生模型解析错误。

在模型的 `variants` 数组中定义新的 variant，或替换具有相同 ID 的目录 variant：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "openai": {
      "models": {
        "gpt-6.1-sol": {
          "settings": {
            "reasoningEffort": "medium",
          },
          "variants": [
            {
              "id": "fast",
              "settings": {
                "reasoningEffort": "low",
              },
            },
            {
              "id": "deep",
              "settings": {
                "reasoningEffort": "high",
                "reasoningSummary": "auto",
              },
            },
          ],
        },
      },
    },
  },
}
```

每个 variant 可以包含 `settings`、`headers` 和 `body`。其值在 provider 和模型值之后应用。

若要替换模型的推理 variant，请使用 [models.dev](https://models.dev) v2 形态在 `capabilities.reasoning` 中描述其推理控制项。OpenCode 会根据这些描述为该模型的包构建 variant：

```jsonc title="opencode.jsonc"
{
  "providers": {
    "openai": {
      "models": {
        "gpt-6.1-sol": {
          "capabilities": {
            "reasoning": {
              "supported": true,
              "effort": ["low", "medium", "high"],
            },
          },
        },
      },
    },
  },
}
```

| 字段        | 用途                                                                       |
| ----------- | -------------------------------------------------------------------------- |
| `supported` | 模型是否进行推理。`false`，或 `true` 但不含控制项，不会添加任何 variant。 |
| `toggle`    | 添加一个 `none` variant 以关闭推理。                                       |
| `effort`    | 要提供的强度级别。`default` 保留 provider 默认值且不添加 variant。        |
| `budget`    | 可选的 `min` 和 `max` 思考 token 数。设置 `effort` 时忽略。               |

`variants` 中列出的 variant 会应用在由 `capabilities.reasoning` 构建的 variant 之上。

## 选项

Provider 和模型条目可以使用 `settings`、`headers` 和 `body` 来自定义请求：

```jsonc title="opencode.jsonc"
{
  "providers": {
    "openai": {
      "settings": {
        "baseURL": "https://api.example.com/v1",
      },
      "headers": {
        "X-Team": "platform",
      },
      "models": {
        "gpt-6.1-sol": {
          "settings": {
            "reasoningEffort": "high",
          },
          "body": {
            "store": false,
          },
        },
      },
    },
  },
}
```

| 字段       | 用途                                                               |
| ---------- | ------------------------------------------------------------------ |
| `settings` | Provider 包选项，例如 `baseURL` 或 `reasoningEffort`。             |
| `headers`  | 额外的 HTTP 请求头。                                               |
| `body`     | Provider 特定的请求体字段。                                        |

OpenCode 首先应用 provider 值，其次应用模型值，最后应用所选 variant。

- 嵌套的 `settings` 和 `body` 对象会被合并。
- 后续的数组和标量值会替换先前的值。
- 请求头名称按大小写不敏感匹配。
- 选项是 provider 特定的，可能会被另一个 provider 包忽略或拒绝。

## 别名

使用 `modelID` 为 API 模型提供一个更友好的目录 ID：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "model": "openai/coding-default",
  "providers": {
    "openai": {
      "models": {
        "coding-default": {
          "modelID": "gpt-6.1-sol",
          "name": "Coding default",
          "capabilities": {
            "tools": true,
            "freeform": ["text", "lark"],
            "input": ["text", "image"],
            "output": ["text"],
          },
          "limit": {
            "context": 200000,
            "output": 32000,
          },
        },
      },
    },
  },
}
```

这里，`openai/coding-default` 是可选择的引用，而 `gpt-6.1-sol` 会被发送给 provider。对于尚不在目录中的模型，OpenCode 假设：

- 支持 JSON 工具、文本和图像输入以及文本输出。除非 `capabilities.freeform` 列出格式，否则不支持自由格式工具输入。
- 200,000 token 的上下文限制和 32,000 token 的输出限制。
- 未指定的输入限制。

OpenCode 识别 `text`、`regex` 和 `lark`。来自 models.dev 的其他格式名称会被忽略，但不会丢弃模型或其工具。如果位于目录模型前面的代理拒绝自由格式工具，请将该模型的 `capabilities.freeform` 设置为 `[]`。

这些是回退假设，而非检测到的能力。已知时请设置准确的 `capabilities` 和 `limit` 值；显式值会替换回退值。自动压缩使用 `limit.input`，并以 `limit.context` 为界；参见[窗口](../compaction/index.md#窗口)。添加 `disabled: true` 可将模型从可用目录中隐藏：

```jsonc title="opencode.jsonc"
{
  "providers": {
    "openai": {
      "models": {
        "legacy-model": {
          "disabled": true,
        },
      },
    },
  },
}
```

## 推理

对于在自定义助手消息字段中流式传输推理的 OpenAI 兼容模型，设置 `compatibility.reasoningField`：

```jsonc title="opencode.jsonc"
{
  "providers": {
    "local": {
      "models": {
        "reasoner": {
          "compatibility": {
            "reasoningField": "reasoning_content",
          },
        },
      },
    },
  },
}
```

OpenCode 识别 `reasoning`、`reasoning_content` 和 `reasoning_text`，也接受其他 provider 特定的字符串。它会从该字段读取流式推理，并在将先前的助手消息发回模型时恢复该字段。有关相关的 `requireReasoning` 字段，参见 [Compatibility](../README.md#compatibility)。

## 提示词缓存

OpenCode 会在已知需要提示词缓存断点的路由上自动放置断点，例如 Anthropic。当 Claude 模型通过 LiteLLM 等 OpenAI 兼容代理提供时，OpenCode 无法判断它们需要 Anthropic 风格的 `cache_control` 断点。请在这些 Claude 模型上设置 `compatibility.cacheFormat`：

```jsonc title="opencode.jsonc"
{
  "providers": {
    "litellm": {
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": { "baseURL": "https://litellm.example.com/v1" },
      "models": {
        "claude-sonnet-5-5": {
          "compatibility": { "cacheFormat": "anthropic" },
        },
        "claude-opus-5-5": {
          "compatibility": { "cacheFormat": "anthropic" },
        },
        // Other models on the same proxy cache automatically and need no setting.
        "gpt-6.1-sol": {},
      },
    },
  },
}
```

然后 OpenCode 会用 `cache_control: { "type": "ephemeral" }` 标记最后一个工具定义、系统提示词和最新消息，这会使用端点的默认五分钟缓存生命周期。对于阿里云 Model Studio 模型，请使用 `"alibaba"`，它们接受相同的标记，但会忽略工具定义上的标记。当 provider 提供的所有模型都接受相同格式时，改为在 provider 上设置 `compatibility.cacheFormat`。有关其他字段，参见 [Compatibility](../README.md#compatibility)。

### 缓存生命周期

OpenCode 默认不发送缓存生命周期，因此每个 provider 使用自己的默认值，例如 Anthropic 上的五分钟。在 provider 或模型上设置 `settings.cache.ttl` 以请求不同的生命周期。模型设置会覆盖 provider 设置。

```jsonc title="opencode.jsonc"
{
  "providers": {
    "anthropic": {
      "settings": { "cache": { "ttl": "1h" } },
      "models": {
        "claude-haiku-5-5": { "settings": { "cache": { "ttl": "5m" } } },
      },
    },
  },
}
```

`ttl` 接受一个数字和一个单位：`ms`、`s`、`m`、`h` 或 `d`，例如 `"5m"`、`"1h"` 或 `"24h"`。OpenCode 会按原样发送，因此请使用 provider 接受的值：

| API                        | 生命周期传递位置                                                                             |
| -------------------------- | -------------------------------------------------------------------------------------------- |
| Anthropic Messages         | 每个缓存标记上的 `cache_control.ttl`。Anthropic 接受 `"5m"` 和 `"1h"`。                      |
| Bedrock Converse           | 每个 `cachePoint` 上的 `ttl`。仅缓存五分钟的较旧 Claude 模型会忽略 `"1h"`。                   |
| OpenAI Chat 与 Responses   | `"24h"` 会发送到 `prompt_cache_retention`；其他值会发送到 `prompt_cache_options.ttl`。       |

无需标记即可自动缓存的 provider（例如 Gemini）会忽略它。更长的生命周期通常写入成本更高：Anthropic 对一小时的缓存写入收取 2 倍输入价格，对五分钟的缓存写入收取 1.25 倍。

[预热](../warming/index.md)可以使用该生命周期，通过 `interval: "auto"` 来安排其请求的时间。
## 兼容性

`compatibility` 描述模型所经由 API 的请求与响应特殊行为，例如哪个字段承载推理内容，或端点是否接受 `prompt_cache_key`。每个模型都通过一个 API 提供，字段仅在该 API 读取它时才生效。其他字段会被忽略。

```jsonc title="opencode.jsonc"
{
  "providers": {
    "local": {
      "compatibility": { "streamUsage": false },
      "models": {
        "reasoner": {
          "compatibility": { "reasoningField": "reasoning_content", "maxTokensField": "max_tokens" },
        },
      },
    },
  },
}
```

Provider 的 `compatibility` 适用于该 provider 的所有模型。模型自身的 `compatibility` 会逐字段覆盖它：OpenCode 从 [models.dev](https://models.dev) 为该模型的 API 发布的值（`reasoningField`、`maxTokensField` 和 `mediaInput`，以及当 models.dev 将该 API 标记为支持时的 `supportsEffortUpdates` 和 `supportsSystemUpdates`）开始，然后应用模型的配置。未设置的字段保留 provider 包的内置默认值或检测结果。`supportsThinkingBlockBinding`、`supportsEffortUpdates` 和 `supportsSystemUpdates` 仅适用于模型级别。

| 字段 | 作用 | 读取方 | 取值与默认值 |
| --- | --- | --- | --- |
| `reasoningField` | 承载推理内容的 assistant 消息字段。读取流式推理时优先检查，并在回传先前的推理内容时使用。 | OpenAI Chat | 除 `role`、`content`、`refusal` 或 `tool_calls` 之外的任意字段名。未设置时使用流中出现的字段，否则使用 `reasoning_content`。 |
| `requireReasoning` | 在每条先前的 assistant 消息上发送推理字段，如果没有推理内容则发送空字符串。 | OpenAI Chat | `true` 或 `false`。当设置了 `reasoningField` 或模型为 DeepSeek 时默认为 `true`，否则为 `false`。 |
| `maxTokensField` | 承载输出 token 上限的请求体字段。 | OpenAI Chat | `max_completion_tokens` 或 `max_tokens`。未设置时，对需要它的 provider（如 DeepSeek、Moonshot、Together AI、Z.AI 和 Cerebras）检测为 `max_tokens`，否则为 `max_completion_tokens`。 |
| `requireFinishReason` | 将以缺少 `finish_reason` 结束的流视为不完整响应错误。`false` 表示将其接受为已完成。 | OpenAI Chat | `true` 或 `false`。默认为 `true`。 |
| `requireAssistantAfterTool` | 在工具结果与下一条用户消息之间插入一条 assistant 消息，用于那些拒绝该顺序的端点。 | OpenAI Chat | `true` 或 `false`。对于 Mistral 系列的模型 ID 默认为 `true`，否则为 `false`。 |
| `supportsPromptCacheKey` | 端点是否接受 `prompt_cache_key` 请求体字段。 | OpenAI Chat、OpenAI Responses、Mistral | `true` 或 `false`。OpenAI Chat 仅在为 `true` 时发送该键，某些 provider 包默认将其设为 `true`。其他 API 除非为 `false` 否则都会发送。 |
| `streamUsage` | 通过 `stream_options.include_usage` 在流中请求 token 用量。 | OpenAI Chat | `true` 或 `false`。默认为 `true`。 |
| `cacheFormat` | 端点接受的提示词缓存标记语法。覆盖 provider 的自动断点放置。`alibaba` 会跳过工具定义。 | 所有带提示词缓存标记的 API，包括 OpenAI Chat、Anthropic Messages 和 Bedrock Converse | `anthropic` 或 `alibaba`。未设置时使用 provider 默认值。参见 [提示词缓存](../README.md#prompt-caching)。 |
| `requireSignature` | 丢弃没有签名的先前思考块。设为 `false` 时，会以空签名把它们发回去，适用于接受未签名思考块的兼容端点。空思考块无论如何都会被丢弃。 | Anthropic Messages | `true` 或 `false`。未设置时，对 Moonshot、MiniMax、Alibaba 和 Z.AI Coding Plan provider 包、`anthropic/` 之外的 Vercel AI Gateway 模型、Kimi 与 Xiaomi MiMo provider、端点及模型 ID，以及以 `qwen` 或 `minimax-` 开头的模型 ID 默认为 `false`，其余默认为 `true`。 |
| `supportsThinkingBlockBinding` | 要求 API 丢弃先前上下文已发生变化的思考块，而不是拒绝请求。 | Anthropic Messages、Bedrock Converse | `true` 或 `false`。未设置时检测 Claude 5.1 及更高版本。 |
| `supportsEffortUpdates` | 将推理力度变化作为逐消息更新发送，从而保留提示词缓存。否则，该力度变化会对整个请求生效。 | Anthropic Messages、OpenAI Responses | `true` 或 `false`。未设置时检测 Claude Opus 5、Claude 5.1 及更高版本，以及 GPT-6 及更高版本。 |
| `supportsSystemUpdates` | 把对话中途添加的 system 消息作为原生 system 消息发送。否则它们会被包装成下一轮用户消息中的文本。 | Anthropic Messages | `true` 或 `false`。未设置时检测 Claude Opus 4.8 以及 Claude 5 及更高版本。 |
| `mediaInput` | 图片和其他媒体在决策请求中的位置。 | System One | `assets`（从状态引用的图片）、`state`（内联在状态中）或 `root`（顶层的 `images`、`audio` 和 `videos` 列表）。未设置时使用 provider 默认值。 |

## 本地

OpenCode 会自动从 Ollama、LM Studio 和 vLLM 的默认本地地址发现模型。你也可以手动配置任何 OpenAI 兼容的服务器。

```text
ollama/gemma3:4b
lmstudio/google/gemma-4-26b-a4b
vllm/Qwen/Qwen3-Coder-30B-A3B-Instruct
```

### Ollama

当 Ollama 监听 `http://127.0.0.1:11434` 时，使用 `ollama` provider ID 选择已发现的模型：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "model": "ollama/gemma3:4b",
}
```

OpenCode 会在后台刷新清单，并从 Ollama 读取上下文、视觉和工具使用能力。仅用于嵌入的模型会被排除。

对于其他主机或端口，设置 Ollama 的 OpenAI 兼容 URL。发现仍使用相同路径前缀下的原生 Ollama API：

```jsonc title="opencode.jsonc"
{
  "providers": {
    "ollama": {
      "settings": {
        "baseURL": "http://127.0.0.1:5678/v1",
        "apiKey": "{env:OLLAMA_API_KEY}",
      },
    },
  },
}
```

- 当端点不需要 bearer 认证时，省略 `apiKey`。
- 使用 `"plugins": ["-opencode.provider.ollama"]` 禁用发现。

### LM Studio

当 LM Studio 服务器在 `http://127.0.0.1:1234` 上无需认证时，使用 `lmstudio` provider ID 选择已发现的模型：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "model": "lmstudio/google/gemma-4-26b-a4b",
}
```

OpenCode 会在后台刷新清单，并从 LM Studio 读取上下文、视觉和工具使用能力。嵌入模型会被排除。

对于其他主机或端口，设置 OpenAI 兼容 URL。模型仍会被自动发现：

```jsonc title="opencode.jsonc"
{
  "providers": {
    "lmstudio": {
      "settings": {
        "baseURL": "http://127.0.0.1:5678/v1",
        "apiKey": "{env:LMSTUDIO_API_KEY}",
      },
    },
  },
}
```

- 当 LM Studio 认证被禁用时，省略 `apiKey`。
- 使用 `"plugins": ["-opencode.provider.lmstudio"]` 禁用发现。

### vLLM

当 vLLM 监听 `http://127.0.0.1:8000` 时，使用 `vllm` provider ID 选择已发现的模型：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "model": "vllm/Qwen/Qwen3-Coder-30B-A3B-Instruct",
}
```

OpenCode 会检查 `/health`，在后台刷新 `/v1/models`，将报告的 `max_model_len` 用作上下文上限，并且只包含 `vllm` 拥有的模型卡。

发现的模型声明文本输入和输出，但不声明视觉或工具。vLLM 通过 `--enable-auto-tool-choice` 和 `--tool-call-parser` 等服务器标志启用工具调用，而发现过程不会报告这些信息。

对于其他端点或需要认证的服务器，设置其 OpenAI 兼容 URL：

```jsonc title="opencode.jsonc"
{
  "providers": {
    "vllm": {
      "settings": {
        "baseURL": "http://127.0.0.1:9000/v1",
        "apiKey": "{env:VLLM_API_KEY}",
      },
    },
  },
}
```

- 当认证被禁用时，省略 `apiKey`。
- 使用 `"plugins": ["-opencode.provider.vllm"]` 禁用发现。
- 支持带路径前缀的代理。例如，`https://example.com/vllm/v1` 会检查 `/vllm/health` 并发现 `/vllm/v1/models`。

### 兼容

对于其他 OpenAI 兼容的服务器，定义其 provider 包、端点以及至少一个模型：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "model": "local/coder",
  "providers": {
    "local": {
      "name": "Local server",
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": {
        "baseURL": "http://127.0.0.1:1234/v1",
      },
      "models": {
        "coder": {
          "modelID": "model-name-on-server",
          "capabilities": {
            "tools": true,
            "input": ["text"],
            "output": ["text"],
          },
          "limit": {
            "context": 32768,
            "output": 8192,
          },
        },
      },
    },
  },
}
```

使用服务器真实的模型名称、限制、输入和输出类型以及工具支持。OpenCode 无法检测自定义模型的回退值是否准确。如果端点需要密钥，请通过环境变量替换在 `settings` 中添加 `apiKey`，例如 `"apiKey": "{env:LOCAL_API_KEY}"`；不要提交机密信息。

## 引用

模型选择器使用 `provider/model`，可带有可选的 `#variant`：

```text
openai/gpt-6.1-sol
openai/gpt-6.1-sol#high
openrouter/anthropic/claude-sonnet-5.5#high
```

| 部分       | 规则                                                       |
| ---------- | ---------------------------------------------------------- |
| Provider   | 在第一个 `/` 处结束；不能包含 `/` 或 `#`。          |
| Model      | 可以包含额外的 `/` 字符；不能包含 `#`。 |
| Variant    | 存在时跟在 `#` 之后。                                  |
| 大小写     | Provider 和模型 ID 区分大小写。                 |

使用目录 ID 而不是 provider 显示名称。根、agent 和命令的 `model` 字段接受上面的字符串形式或展开的对象：

```jsonc
{
  "model": {
    "providerID": "openrouter",
    "model": "anthropic/claude-sonnet-5.5",
  },
}
```

展开形式适用于生成的或程序化的配置。

## 注意事项

配置模型时请牢记以下规则：

```jsonc
{
  "model": "openai/gpt-6.1-sol"
}
```

- 选择器对象使用 `model`；provider 目录条目使用 `modelID` 表示发送给 provider 的 ID。
- 尽管根选择结构接受 variant，但 V2 目录默认值不会保留它。请改为在会话、运行、agent 或命令中选择 variant。
- 模型选项是 provider 特定的。其他 provider 包可能会忽略或拒绝它们。
- 目录数据、凭据和配置以位置为作用域。在一个项目中可用的模型在另一个项目中可能不可用。
- 配置文件通常会自动重新加载。已在进行的模型请求会保持其启动时的设置。
