---
source_url: https://docs.pi.dev/latest/custom-provider
source_hash: sha256:78e01e866af7969e2d8e70937988bc0fb7b4a2a43bc25aab665c3549e169971f
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 自定义提供商 [#custom-providers]

提供商扩展把 Pi 连接到需要自定义认证、模型发现、请求处理或流式传输的模型服务。如果该服务已经使用受支持的 API，请改为在 `models.json` 中配置。

提供商扩展在 Pi 内部运行，可以访问凭据、提示词、工具定义、模型回复和用量。请把它们视为受信任代码，避免记录机密或提供商载荷。

## 选择最小的集成方式 [#choose-the-smallest-integration]

| 需求 | 使用 |
|---|---|
| 在受支持的 API 后添加模型 | [`models.json`](models.md#configure-a-compatible-endpoint) |
| 修改现有提供商的端点或请求头 | `models.json` 或一个小的提供商扩展 |
| 动态发现模型 | 带 `refreshModels` 的提供商 |
| 添加 `/login` 流程 | 带原生或旧版 OAuth 配置的提供商 |
| 实现不受支持的线协议 | 带 `stream` 或 `streamSimple` 的提供商 |

提供商扩展是一种[扩展](extensions.md)，因此遵循相同的加载、信任、重载和错误行为。

## 注册提供商 [#register-a-provider]

在扩展工厂函数中调用 `pi.registerProvider()`。Pi 会在启动继续之前等待异步工厂函数，因此在其中注册的提供商可用于启动时的模型选择和 `pi --list-models`。

有两种注册形式：

- 从 `@earendil-works/pi-ai` 注册完整的 `Provider`，获得原生认证、过滤、发现、刷新和流式行为。
- 以 `ProviderConfig` 注册提供商名称，即现有扩展使用的旧版配置形式。

对于不只是静态端点与模型元数据的新集成，优先使用完整提供商。Pi 会把 `models.json` 中的覆盖组合在已注册的原生提供商之上。

只为一个现有提供商注册 `baseUrl` 或 `headers` 会保留其内置模型。以旧版形式提供 `models` 则会替换该提供商在聊天、图像和分类器操作中的模型。省略的 `type` 表示 `"chat"`；图像和分类器模型需要显式的判别字段，并通过 `images` 和 `classifiers` 字段按各自的 `api` 值提供实现。

### 重定向现有提供商 [#redirect-an-existing-provider]

只注册需要更改的字段。这样会保留提供商的内部目录、认证、API 实现和兼容性设置：

```typescript
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";

export default function (pi: ExtensionAPI) {
  pi.registerProvider("anthropic", {
    baseUrl: "https://gateway.example.com/anthropic",
    headers: {
      "X-Gateway-Key": "$GATEWAY_API_KEY",
    },
  });
}
```

这种形式适用于保留上游协议的代理或网关。不要把内置模型列表复制到扩展中，否则一个很小的端点覆盖就变成了可能发生漂移的目录替换。

### 注册兼容端点 [#register-a-compatible-endpoint]

当某个服务实现了受支持的协议但有自己的模型目录时，注册该端点以及服务实际暴露的模型：

```typescript
import type { ExtensionAPI } from "@earendil-works/pi-coding-agent";

export default function (pi: ExtensionAPI) {
  pi.registerProvider("acme", {
    name: "Acme AI",
    baseUrl: "https://api.acme.example/v1",
    apiKey: "$ACME_API_KEY",
    api: "openai-completions",
    models: [
      {
        type: "chat",
        id: "acme-chat",
        name: "Acme Chat",
        reasoning: false,
        input: ["text"],
        cost: { input: 0, output: 0, cacheRead: 0, cacheWrite: 0 },
        contextWindow: 128000,
        maxTokens: 8192,
      },
    ],
  });
}
```

如果不需要可执行的扩展行为，这种情况优先使用 `models.json`。当注册依赖运行时发现、自定义认证，或需要与其他扩展功能共享代码时，才使用扩展。

### 注册混合操作的模型 [#register-mixed-operation-models]

混合操作的提供商可以一并注册非聊天模型及其实现：

```typescript
pi.registerProvider("media-tools", {
  apiKey: "$MEDIA_TOOLS_API_KEY",
  models: [
    {
      type: "image",
      id: "image-v1",
      name: "Image V1",
      api: "media-images",
      baseUrl: "https://media.example.com/v1",
      input: ["text"],
      output: ["image"],
      cost: { input: 0, output: 0, cacheRead: 0, cacheWrite: 0 },
    },
    {
      type: "classifier",
      id: "classifier-v1",
      name: "Classifier V1",
      api: "media-classifier",
      baseUrl: "https://media.example.com/v1",
      input: ["text"],
      cost: { input: 0, output: 0, cacheRead: 0, cacheWrite: 0 },
      contextWindow: 64000,
    },
  ],
  images: {
    "media-images": { generateImages: async (model, context, options) => result },
  },
  classifiers: {
    "media-classifier": { classify: async (model, context, options) => result },
  },
});
```

模型级 `baseUrl` 优先于提供商端点。如果没有提供 `models` 列表，每种操作的内置模型都会保持注册。不同操作中相同的模型 ID 彼此独立，包括它们各自的模型专用请求头。

初始扩展加载之后发起的调用会立即生效。用 `pi.unregisterProvider()` 移除动态提供商，并恢复它曾替换的内置行为。

完整的注册示例参见仓库中的 [GitLab Duo 提供商](https://github.com/earendil-works/pi/tree/main/packages/coding-agent/examples/extensions/custom-provider-gitlab-duo/)，它把流式传输委派给内置 API 实现。

## 提供认证 [#provide-authentication]

静态提供商可以从字面量、环境变量插值或命令解析 API 密钥。这些值与 `models.json` 使用相同语法：

- `$NAME` 和 `${NAME}` 读取环境变量。
- 开头的 `!command` 使用命令输出。
- `$$` 输出字面量 `$`。
- `$!` 输出字面量开头的 `!`。

当集成需要保存凭据、自定义解析、提供商作用域的环境或多重登录方式时，使用原生提供商认证。

OAuth 提供商提供显示名称、登录流程、令牌刷新和访问令牌解析。注册后它会出现在 `/login` 中，Pi 把返回的凭据存放在 `~/.pi/agent/auth.json`。

OAuth 回调与 UI 无关。它们可以打开授权 URL、显示设备码、报告进度、请求输入或让用户选择登录方式。在网络请求中要遵守取消操作和传入的中止信号。

按 Enter（`tui.select.confirm`）可打开设备登录 URL 并复制代码，或手动登录。提供商可在 `onDeviceCode` 或原生 `AuthEvent` 通知中用 `openBrowserOnConfirm: false` 或 `copyCodeOnConfirm: false` 禁用其中任一操作。

切勿把访问令牌、刷新令牌、授权头或完整的提供商回复写入普通日志。

## 提供和刷新模型 [#supply-and-refresh-models]

每个模型都需要 ID、显示名、输入能力和成本元数据。聊天与分类器模型还需要上下文窗口；聊天模型需要输出上限和推理支持；图像模型要声明其输出模态。除非某个模型需要覆盖，请在提供商级别选择 API 实现。

当 Pi 应保持空闲提示词缓存热时，把 `promptCache.short` 或 `promptCache.long` 设为提供商尽力而为的缓存生命周期（秒）。不设置则禁用该保留层级的缓存预热。

兼容性标志描述的是原本受支持的 API 中已验证的差异。不要仅因为某个端点声称兼容就启用它们。

请对照实际服务器确认请求字段和响应行为。

当可用目录来自在线服务时，使用 `refreshModels`。把 `context.signal` 传给阻塞式 I/O，以便调用方取消刷新。

两种注册形式有不同的刷新约定：

- 完整 `Provider` 不返回任何值。它调用 `context.publish({ update })` 安装提供商自有的模型状态，之后其同步 `getModels()` 暴露最新列表。
- 旧版 `ProviderConfig.refreshModels` 返回混合操作的模型定义。Pi 用返回的列表替换该注册的在线模型，并应用所请求的持久化。

只有在目录数据应跨运行保留时才持久化它。像 llama.cpp 这样的在线服务可以在内存中更新列表而不持久化；远程目录可以保留快照以便离线启动。

## 复用受支持的流式 API [#reuse-a-supported-streaming-api]

只要提供商协议匹配，就使用 Pi AI 的某个 API 实现。

受支持的实现覆盖 Anthropic Messages、OpenAI Chat Completions 与 Responses、Google Generative AI 与 Vertex、Azure OpenAI Responses、Mistral Conversations 和 Bedrock Converse。

提供商仍可自定义认证、基础 URL、请求头、模型过滤和发现，同时把请求转换与流式传输委派给现有 API 实现。

这比复制流式实现更安全，因为它保留了 Pi 的消息转换、工具处理、用量统计、取消和兼容性行为。

## 实现自定义流式传输 [#implement-custom-streaming]

只有当没有任何现有 API 实现能表示该服务时才实现 `streamSimple`。请先研究 [`packages/ai/src/api`](https://github.com/earendil-works/pi/tree/main/packages/ai/src/api) 下的实现。

流接收规范化的 `TranscriptContext`。系统提示词和工具声明位于转录的系统消息中，因此请用 `getCurrentSystemPrompt(context.messages)` 和 `getCurrentTools(context.messages)` 读取它们，而不要指望 `context.systemPrompt` 或 `context.tools`。支持对话中途系统消息的模型可以原位收到它们；否则调用 `collapseSystemMessages(context)` 把后续系统消息并入开头那条。

自定义流必须：

1. 创建一条助手消息，包含提供商、模型、时间戳、待定停止原因、内容和清零的用量。
2. 请求设置成功后，在内容事件之前发出一个 `start` 事件。
3. 在发出配对的文本、思考和工具调用事件时更新该消息。
4. 最终确定用量、成本、内容和停止原因。
5. 恰好发出一个终止性的 `done` 或 `error` 事件并关闭流。
6. 把取消转换为已中止的结果。

请求设置可能在 `start` 之前失败；此时流可以直接以 `error` 终止。缺少请求认证也可能在返回流之前同步抛出。

内容索引指向助手消息中的块。先更新每个块，再发出其 `partial` 字段暴露该状态的事件。工具调用参数在 `toolcall_end` 之前必须包含有效的已解析输入。

流还必须遵守通过 `SimpleStreamOptions` 提供的请求插桩：

- 在发送提供商请求之前调用 `options.onPayload`，并使用它返回的任何替换载荷。
- 在收到响应之后、消费其主体之前调用 `options.onResponse`。
- 对每个已解析的提供商事件，在规范化之前 await `options.onProviderStreamEvent?.(providerEvent, model)`。
- 传递中止信号和提供商作用域的环境。

这些钩子支撑扩展的请求检查、响应头事件和提供商流观察。省略它们会让提供商的行为与 Pi 内置提供商不同。

## 报告失败与用量 [#report-failures-and-usage]

设置具体的终止停止原因。错误和中止的消息需要 `errorMessage`；成功的消息需要准确的输入、输出、缓存、总令牌和成本值。

Pi 可以在识别出上下文溢出错误后压缩并重试。如果服务使用了未知的消息，请在受保护的 `message_end` 处理器中只把该提供商的溢出响应规范化为 `context_length_exceeded`。

不要把速率限制或临时性提供商失败改写成上下文溢出。这些失败应使用 Pi 的正常重试行为。

## 测试集成 [#test-the-integration]

至少测试：

- 普通文本回复和空文本回复
- 工具调用与工具结果
- 在受支持时的图片输入和图片工具结果
- 用量与成本统计
- 中止行为
- 上下文溢出
- 格式错误或不完整的流
- Unicode 边界
- 跨提供商的会话交接
- 认证刷新与取消

[`packages/ai/test`](https://github.com/earendil-works/pi/tree/main/packages/ai/test) 下的提供商测试定义了内置提供商所期望的行为。请改编相关测试套件，而不要只依赖手动提示。

开发时直接运行扩展，然后把它移到可发现的扩展位置，或通过 [Pi 包](packages.md)分发。在活动会话中修改已发现的提供商扩展后，运行 `/reload`。
