---
source_url: https://docs.pi.dev/latest/models-configuration
source_hash: sha256:cfc99eab9eb60002b1384443ec86cf48f48d1bda09f9811cfd35ca4f305c4cf0
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

<!-- 本文件由 TypeScript 源码生成。请勿手动编辑；请运行 npm run generate:references。 -->

# 模型配置 [#models-configuration]

本参考列出 `models.json` 的字段。示例见[配置兼容端点](models.md#configure-a-compatible-endpoint)，文件位置见[配置](configuration.md#agent-directory)。

把 `"$schema": "https://pi.dev/schemas/models.schema.json"` 加入 `models.json` 可获得编辑器校验与补全。

## 提供商 [#providers]

`providers` 下的每个键都是提供商 ID。内置提供商 ID 会更改该提供商。其他 ID 会添加提供商，需要 `baseUrl` 以及提供商级或模型级的 `api`。

| 字段 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `name` | string |  | 显示名。 |
| `baseUrl` | string |  | API 基础 URL。也作用于该提供商的内置模型。 |
| `apiKey` | string |  | 字面量密钥、`$NAME` 环境变量插值，或 `!command` 输出。 |
| `api` | string |  | 该提供商模型使用的 API，如 `openai-completions`、`openai-responses`、`anthropic-messages` 或 `google-generative-ai`。 |
| `oauth` | `"radius"` |  | OAuth 登录流程。需要 baseUrl。 |
| `headers` | object |  | 请求头。值的解析方式与 apiKey 相同。 |
| `compat` | [object](#compatibility) |  | 提供商与模型兼容性覆盖。 |
| `authHeader` | boolean | `false` | 是否把解析后的 API 密钥作为 Authorization: Bearer 发送。 |
| `models` | [`object[]`](#models) |  |  |
| `modelOverrides` | [object](#model-overrides) |  |  |

## 模型 [#models]

每个 `models` 条目为该提供商添加一个模型。`id` 与现有模型相同的条目会替换它。

| 字段 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `id` | string |  | 必需。发送给 API 的模型 ID。 |
| `name` | string |  | 显示名，也参与 --model 模式匹配。 |
| `api` | string |  | 覆盖提供商的 api。 |
| `baseUrl` | string |  | 覆盖提供商的 baseUrl。 |
| `reasoning` | boolean | `false` | 模型是否支持思考。 |
| `thinkingLevelMap` | object |  | 为每个思考级别发送的提供商值。字符串会发送给提供商；null 隐藏该级别。省略的级别从 off 到 high 使用提供商的默认值；xhigh 和 max 需要显式启用，仅在映射为字符串时提供。 |
| `input` | `("text" \| "image")[]` | `["text"]` |  |
| `inputLimits` | [object](#input-limits) |  |  |
| `cost` | object |  |  |
| `cost.input` | number |  | 必需。输入费用，美元/百万令牌。 |
| `cost.output` | number |  | 必需。输出费用，美元/百万令牌。 |
| `cost.cacheRead` | number |  | 必需。缓存读取费用，美元/百万令牌。 |
| `cost.cacheWrite` | number |  | 必需。缓存写入费用，美元/百万令牌。 |
| `cost.imageOutput` | number |  | 图像输出费用，美元/百万令牌，用于生成图像的模型。图像输出令牌使用该费率，其余输出（文本和推理）使用 `output`。未设置表示图像令牌按 `output` 计费。 |
| `cost.tiers` | `object[]` |  | 请求级定价分层。匹配的最高输入阈值适用于整个请求。 |
| `cost.tiers[].inputTokensAbove` | number |  | 必需。当请求总输入超过该令牌数时使用此层。 |
| `cost.tiers[].input` | number |  | 必需。输入费用，美元/百万令牌。 |
| `cost.tiers[].output` | number |  | 必需。输出费用，美元/百万令牌。 |
| `cost.tiers[].cacheRead` | number |  | 必需。缓存读取费用，美元/百万令牌。 |
| `cost.tiers[].cacheWrite` | number |  | 必需。缓存写入费用，美元/百万令牌。 |
| `promptCache` | object |  | 短、长保留层级下尽力而为的提示词缓存生命周期（秒）。Pi 只预热已知生命周期的层级。 |
| `contextWindow` | number | `128000` | 上下文窗口（令牌）。 |
| `maxTokens` | number | `16384` | 最大输出令牌数。 |
| `samplingParams` | object |  | 合并到每个请求体的字段。仅适用于 OpenAI 兼容 API。 |
| `samplingParamsByThinkingLevel` | object |  | 按思考级别的 samplingParams，合并到 samplingParams 之上。 |
| `headers` | object |  | 请求头。值的解析方式与 apiKey 相同。 |
| `compat` | [object](#compatibility) |  | 提供商与模型兼容性覆盖。 |

## 模型覆盖 [#model-overrides]

每个 `modelOverrides` 键是内置或扩展模型的 ID。未知 ID 会被忽略。对象字段（如 `cost`）会与模型的值逐字段合并；其他字段会替换它。

| 字段 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `name` | string |  | 显示名，也参与 --model 模式匹配。 |
| `reasoning` | boolean |  | 模型是否支持思考。 |
| `thinkingLevelMap` | object |  | 为每个思考级别发送的提供商值。字符串会发送给提供商；null 隐藏该级别。省略的级别从 off 到 high 使用提供商的默认值；xhigh 和 max 需要显式启用，仅在映射为字符串时提供。 |
| `input` | `("text" \| "image")[]` |  |  |
| `inputLimits` | [object](#input-limits) |  |  |
| `cost` | object |  |  |
| `cost.input` | number |  | 输入费用，美元/百万令牌。 |
| `cost.output` | number |  | 输出费用，美元/百万令牌。 |
| `cost.cacheRead` | number |  | 缓存读取费用，美元/百万令牌。 |
| `cost.cacheWrite` | number |  | 缓存写入费用，美元/百万令牌。 |
| `cost.imageOutput` | number |  | 图像输出费用，美元/百万令牌，用于生成图像的模型。图像输出令牌使用该费率，其余输出（文本和推理）使用 `output`。未设置表示图像令牌按 `output` 计费。 |
| `cost.tiers` | `object[]` |  | 请求级定价分层。匹配的最高输入阈值适用于整个请求。 |
| `cost.tiers[].inputTokensAbove` | number |  | 必需。当请求总输入超过该令牌数时使用此层。 |
| `cost.tiers[].input` | number |  | 必需。输入费用，美元/百万令牌。 |
| `cost.tiers[].output` | number |  | 必需。输出费用，美元/百万令牌。 |
| `cost.tiers[].cacheRead` | number |  | 必需。缓存读取费用，美元/百万令牌。 |
| `cost.tiers[].cacheWrite` | number |  | 必需。缓存写入费用，美元/百万令牌。 |
| `promptCache` | object |  | 短、长保留层级下尽力而为的提示词缓存生命周期（秒）。Pi 只预热已知生命周期的层级。 |
| `contextWindow` | number |  | 上下文窗口（令牌）。 |
| `maxTokens` | number |  | 最大输出令牌数。 |
| `samplingParams` | object |  | 合并到每个请求体的字段。仅适用于 OpenAI 兼容 API。 |
| `samplingParamsByThinkingLevel` | object |  | 按思考级别的 samplingParams，合并到 samplingParams 之上。 |
| `headers` | object |  | 请求头。值的解析方式与 apiKey 相同。 |
| `compat` | [object](#compatibility) |  | 提供商与模型兼容性覆盖。 |

## 输入限制 [#input-limits]

见[描述模型输入与缓存](models.md#describe-model-input-and-caching)。

| 字段 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `maxRequestBytes` | integer |  | 序列化后的提供商请求最大字节数。 |
| `images` | object |  |  |
| `images.resize` | object |  | 新图片进入对话历史之前应用的缓存安全缩放配置。 |
| `images.resize.maxWidth` | integer |  |  |
| `images.resize.maxHeight` | integer |  |  |
| `images.resize.maxBytes` | integer |  | base64 编码后载荷的最大字节数。 |
| `images.resize.jpegQuality` | integer |  |  |
| `images.maxPerMessage` | integer |  | 单条提供商消息接受的最大图片数。 |
| `images.maxPerRequest` | integer |  | 单个提供商请求接受的最大图片数。 |

## 兼容性 [#compatibility]

`compat` 描述与某个 API 标准请求/响应行为之间已验证的差异。模型值按字段覆盖提供商值。适用的字段取决于模型的 `api`。

### `openai-completions` [#openai-completions]

| 字段 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `supportsStore` | boolean |  | 提供商是否支持 store 字段。默认：从 URL 自动检测。 |
| `supportsDeveloperRole` | boolean |  | 是否以 developer 角色而非 system 发送推理模型的系统消息（系统提示词和对话中途的系统消息）。默认：仅对 api.openai.com 为 true。 |
| `supportsReasoningEffort` | boolean |  | 提供商是否支持 reasoning_effort。默认：从 URL 自动检测。 |
| `supportsUsageInStreaming` | boolean | `true` | 提供商是否支持 stream_options.include_usage 以在流式回复中报告令牌用量。 |
| `supportsFinishReason` | boolean | `true` | 流式回复是否包含 finish_reason。为 false 时，pi 在流结束时推断 stop 或 toolUse。 |
| `maxTokensField` | `"max_completion_tokens" \| "max_tokens"` |  | 用于最大令牌数的字段。默认：从 URL 自动检测。 |
| `requiresToolResultName` | boolean |  | 工具结果是否需要 name 字段。默认：从 URL 自动检测。 |
| `requiresAssistantAfterToolResult` | boolean |  | 工具结果之后的用户消息是否需要在中间插入助手消息。默认：从 URL 自动检测。 |
| `requiresNonNullAssistantContent` | boolean |  | 重放的、无文本的助手消息（例如仅工具调用的消息）是否必须发送 `""` 而非 null 内容。默认：false。 |
| `requiresToolsWithToolHistory` | boolean |  | 当对话包含工具调用或工具结果时，不带工具的请求是否必须发送 `"tools": []`。Anthropic 前面的一些代理（如旧版 LiteLLM）需要它。默认：false，省略该字段。 |
| `requiresThinkingAsText` | boolean |  | 思考块是否必须转换为带 &lt;thinking> 分隔符的文本块。默认：从 URL 自动检测。 |
| `requiresReasoningContentOnAssistantMessages` | boolean |  | 启用推理时，所有重放的助手消息是否必须包含空的 reasoning_content 字段。默认：从 URL 自动检测。 |
| `thinkingFormat` | `"openai" \| "openrouter" \| "deepseek" \| "ant-ling" \| "together" \| "baseten" \| "zai" \| "qwen" \| "chat-template" \| "qwen-chat-template" \| "string-thinking"` |  | 推理或思考参数的格式。省略时，Pi 从提供商 URL 自动检测。`openai` 使用 reasoning_effort，`openrouter` 使用 reasoning.effort，`deepseek`（废弃别名：`ant-ling`）使用 thinking.type，并在受支持时加 reasoning_effort，`together` 使用 reasoning.enabled 并在受支持时加 reasoning_effort，`baseten` 使用可配置的 chat_template_args 并在受支持时加 reasoning_effort，`zai` 使用 thinking.type，`qwen` 使用顶层 enable_thinking，`qwen-chat-template` 使用 chat_template_kwargs.enable_thinking 和 preserve_thinking，`chat-template` 使用可配置的 chat_template_kwargs，`string-thinking` 使用顶层 thinking。 |
| `chatTemplateKwargs` | object |  | thinkingFormat 为 `chat-template` 时作为 chat_template_kwargs 发送的 Kwargs。用 `$var` 配合 `thinking.enabled`、`thinking.effort` 或 `thinking.budget` 表示 pi 控制的值。 |
| `chatTemplateArgs` | object |  | thinkingFormat 为 `baseten` 时作为 chat_template_args 发送的参数。用 `$var` 配合 `thinking.enabled`、`thinking.effort` 或 `thinking.budget` 表示 pi 控制的值。 |
| `openRouterRouting` | object |  | OpenRouter 提供商路由偏好。控制 OpenRouter 把请求路由到哪些上游提供商。以 OpenRouter API 请求体中的 provider 字段发送。见 https://openrouter.ai/docs/guides/routing/provider-selection。 |
| `vercelGatewayRouting` | object |  | Vercel AI Gateway 路由偏好。控制网关把请求路由到哪些上游提供商。见 https://vercel.com/docs/ai-gateway/models-and-providers/provider-options。 |
| `zaiToolStream` | boolean | `false` | z.ai 是否支持用于流式工具调用增量的顶层 tool_stream。 |
| `thinkingTokenBudgetField` | `"thinking_token_budget" \| "thinking_budget" \| "thinking_budget_tokens"` |  | 用于限制 thinkingBudgets 推理令牌的顶层请求字段。在这些端点上推理和答案共享 max_tokens。`thinking_token_budget` 是 vLLM，`thinking_budget` 是 Qwen、DashScope 或 SGLang，`thinking_budget_tokens` 是 llama.cpp。默认关闭，且不在生成的目录中设置。 |
| `supportsThinkingTokenBudget` | boolean | `false` | thinkingTokenBudgetField 的别名：`thinking_token_budget`（vLLM）。优先使用 thinkingTokenBudgetField。 |
| `supportsOpenAIGrammarTools` | boolean | `false` | 提供商是否支持使用 Lark 或 regex 语法格式的 OpenAI 自定义工具。为 false 时，受语法约束的工具会回退为普通函数工具。生成的目录为有能力支持的模型启用它。 |
| `supportsMidConvoSystemMessages` | boolean | `false` | 具体模型是否接受对话开始之后的 system 或 developer 消息。为 false 时，后续系统消息会并入开头那条。生成的目录为已验证的模型启用它。 |
| `supportsMidConvoToolAdditions` | boolean | `false` | 系统消息是否能在对话中途引入额外工具。需要 supportsMidConvoSystemMessages。生成的目录为有能力支持的模型启用它。 |
| `supportsStrictMode` | boolean | `false` | 提供商是否支持工具定义中的 strict 字段。生成的有能力模型会显式启用。 |
| `cacheControlFormat` | `"anthropic"` |  | 提示词缓存的缓存控制约定。Anthropic 会把 cache_control 标记应用到系统提示词、最后一个工具定义，以及最后一段用户、助手或工具结果文本内容。 |
| `sendSessionAffinityHeaders` | boolean |  | 是否从 options.sessionId 发送会话亲和性数据。默认：OpenRouter 端点为 true，其他为 false。 |
| `sessionAffinityFormat` | `"openai" \| "openai-nosession" \| "openrouter"` |  | 会话亲和性头格式。openai 发送 session_id、x-client-request-id 和 x-session-affinity；openai-nosession 发送 x-client-request-id 和 x-session-affinity；openrouter 发送 x-session-id。不影响 prompt_cache_key。默认：自动检测。 |
| `promptCacheKeyMode` | `"auto" \| "enabled" \| "disabled"` |  | 控制 prompt_cache_key 请求字段。auto 会发送给 api.openai.com，或在 supportsLongCacheRetention 为 true 时配合长缓存保留；enabled 在缓存活跃时总是发送，适用于兼容代理；disabled 从不发送。默认：auto。 |
| `supportsLongCacheRetention` | boolean |  | 提供商是否支持长提示词缓存保留（取决于格式：prompt_cache_retention: `"24h"` 或 Anthropic 风格的 cache_control.ttl: `"1h"`）。默认：从提供商和 URL 自动检测。 |
| `vllmPriority` | number |  | 作为顶层 priority 请求字段发送的 vLLM 调度器优先级。值越低越早处理，服务器默认为 0。仅在 --scheduling-policy priority 时有意义。默认关闭，且不在生成的目录中设置。 |

### `openai-responses` [#openai-responses]

也适用于 `azure-openai-responses` 和 `openai-codex-responses`。

| 字段 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `supportsDeveloperRole` | boolean | `true` | 提供商是否支持 developer 角色替代 system 角色。 |
| `supportsMidConvoSystemMessages` | boolean | `false` | 具体模型是否接受对话开始之后的 developer 或 system 消息。为 false 时，后续系统消息会并入开头那条。生成的目录为已验证的模型启用它。 |
| `sessionAffinityFormat` | `"openai" \| "openai-nosession" \| "openrouter"` |  | 会话亲和性头格式。openai 发送 session-id 和 x-client-request-id；openai-nosession 发送 x-client-request-id；openrouter 发送 x-session-id。不影响 prompt_cache_key。默认：自动检测。 |
| `promptCacheKeyMode` | `"auto" \| "enabled" \| "disabled"` |  | 控制 prompt_cache_key 请求字段。auto 和 enabled 在缓存活跃时总是发送；disabled 从不发送，适用于会拒绝它的兼容代理。默认：auto。 |
| `supportsLongCacheRetention` | boolean | `true` | 提供商是否支持长提示词缓存保留。它在 GPT-5.6+ 上使用 prompt_cache_options.ttl: `"30m"`，在更早的模型上使用 prompt_cache_retention: `"24h"`。 |
| `supportsStrictMode` | boolean |  | 提供商是否支持严格的 JSON-schema 函数工具。默认值因 API 而异；生成的 OpenAI 模型会显式启用。 |
| `supportsOpenAIGrammarTools` | boolean | `false` | 是否发出使用 Lark 或 regex 语法格式的 OpenAI 自定义工具。为 false 时，受语法约束的工具会回退为普通函数工具。生成的目录为有能力支持的模型启用它。 |
| `supportsAdditionalTools` | boolean | `false` | 模型是否支持锚定在消息上的 additional_tools 输入项。 |
| `supportsToolSearch` | boolean | `false` | 模型是否支持客户端执行的工具搜索以锚定在转录上的添加。 |
| `supportsExplicitPromptCacheMode` | boolean | `false` | 模型是否接受 prompt_cache_options。较旧的 OpenAI 模型会拒绝该参数。 |
| `supportsMidConvoEffort` | boolean | `false` | 思考级别变化是否以 configuration_update 输入项发送，而不是修改 reasoning.effort，使变更保留提示词缓存。由 openai-responses 和 openai-codex-responses API 使用，在 openai 提供商上使用 ChatGPT 登录时会被忽略。 |
| `supportsMaxOutputTokens` | boolean | `true` | 提供商是否接受 max_output_tokens。一些 Codex 协议网关会拒绝它。 |

### `anthropic-messages` [#anthropic-messages]

| 字段 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `supportsEagerToolInputStreaming` | boolean | `true` | 提供商是否接受每个工具的 eager_input_streaming。为 false 时，Anthropic 提供商会省略 tools[].eager_input_streaming，并为启用工具的请求发送旧版 fine-grained-tool-streaming-2025-05-14 beta 头。 |
| `supportsLongCacheRetention` | boolean | `true` | 提供商是否通过 cache_control.ttl 支持 Anthropic 长缓存保留。 |
| `sendSessionAffinityHeaders` | boolean |  | 启用缓存时是否从 options.sessionId 发送 x-session-affinity。使用会话亲和性进行提示词缓存路由的提供商（如 Fireworks）需要它；发往同一副本的请求可最大化缓存命中。默认：OpenRouter 端点为 true，其他为 false。 |
| `sessionAffinityFormat` | `"openrouter"` |  | 会话亲和性格式。openrouter 发送 x-session-id；未设置时发送 x-session-affinity。 |
| `supportsCacheControlOnTools` | boolean | `true` | 提供商是否支持在工具定义上使用 Anthropic 风格的 cache_control 标记。为 false 时，工具参数中会省略 cache_control。一些 Anthropic 兼容提供商（如 Fireworks）不支持工具上的该字段，可能拒绝或忽略它。 |
| `supportsTemperature` | boolean | `true` | 模型是否接受 Anthropic temperature 请求字段。Claude Opus 4.7+ 会拒绝非默认值。 |
| `forceAdaptiveThinking` | boolean | `false` | 是否无论模型 ID 都强制自适应思考（thinking.type: adaptive 加 output_config.effort）。需要自适应思考的内置模型在生成的元数据中设置它。自定义 Anthropic 兼容提供商可为上游要求自适应格式的任何模型将其设为 true。在被覆盖的内置模型上设为 false 可退出。 |
| `allowEmptySignature` | boolean | `false` | 是否重放空的思考签名，而不是把思考转换为文本。 |
| `supportsStrictTools` | boolean | `false` | 提供商是否支持 Anthropic 严格工具 schema。生成的 Anthropic 模型会显式启用。 |
| `supportsMidConvoEffort` | boolean | `false` | 具体模型传输是否支持仅 effort 的系统消息和思考绑定控制。 |
| `supportsMidConvoSystemMessages` | boolean | `false` | 具体模型是否接受对话内部的 system 角色消息。为 false 时，后续系统消息会并入顶层系统提示词。 |
| `supportsMidConvoToolChanges` | boolean | `false` | 具体模型是否接受对话中途的 tool_addition 和 tool_removal 块。需要 supportsMidConvoSystemMessages。 |
| `supportsMessageThreads` | boolean |  | 端点是否支持 Anthropic 消息线程，它让带会话 ID 的请求只发送新消息并从上一回复继续。默认：baseUrl 在 api.anthropic.com 上为 true，其他为 false。对转发该线程请求字段的网关请设为 true。 |
| `allowedFallbackModels` | `object[]` |  | Anthropic 在服务端拒绝回退时接受的模型，并附带返回回退回复的本地定价元数据。缺失或为空时，调用方必须省略 fallbacks；对于没有允许回退目标的模型，Anthropic 会拒绝该字段。 |

### `bedrock-converse-stream` [#bedrock-converse-stream]

| 字段 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `supportsStrictMode` | boolean | `false` | 模型是否支持 Bedrock 严格工具 schema。 |
| `supportsReasoningReplay` | boolean | `true` | 模型是否接受较早助手消息中的推理块。为 false 时，不把较早的推理发回。生成的目录为 Kimi K3 模型禁用该选项，因为它们在发送时会于 Converse 失败。 |

### `mistral-conversations` [#mistral-conversations]

| 字段 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `supportsMidConvoSystemMessages` | boolean | `false` | 具体模型是否接受对话开始之后的系统消息。为 false 时，后续系统消息会并入开头那条。 |
| `supportsStrictMode` | boolean | `false` | 模型是否支持严格（受 schema 约束的）函数工具。 |

### `google-generative-ai` [#google-generative-ai]

也适用于 `google-vertex`。

| 字段 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `supportsStrictMode` | boolean |  | 模型是否通过 Gemini 的 VALIDATED 函数调用模式强制执行严格工具。默认：模型 ID 包含 gemini-3 或更高版本（如 gemini-3-pro 或 vendor-gemini-4-argon）时为 true，否则为 false。对以不含版本号的 ID 提供的 Gemini 3+ 模型请设为 true。 |

### `typesafe-system-one` [#typesafe-system-one]

也适用于 `cloudflare-workers-ai-system-one`。

| 字段 | 类型 | 默认值 | 说明 |
|---|---|---|---|
| `imageInput` | `"assets" \| "images" \| "state-image-urls"` |  | 服务如何接收分类器图片。`assets` 发送 TypeSafe 的 assets 映射（PNG 和 JPEG）并从状态中引用图片，符合 TypeSafe 和 Workers AI 上 Jev 的期望。`images` 发送 Clef 的 data URL 图片列表（PNG、JPEG 和 WebP，最多四张），符合 Workers AI 上 Clef 的期望。`state-image-urls` 把 image_url 部分放在状态之前，符合 OpenRouter 的期望；OpenRouter 会不报错地丢弃 assets。从提供商、baseUrl 和模型 ID 自动检测。分类器模型从提供商级 compat 读取它；models 和 modelOverrides 条目只作用于聊天模型。 |
| `sendImageOptInHeader` | boolean |  | 带图片的请求是否发送 TypeSafe-Danger-Zone-Images: true 头，TypeSafe 自己的 API 要求它用于其实验性图像输入。typesafe-system-one API 默认为 true，除非模型被检测为 OpenRouter。 |
