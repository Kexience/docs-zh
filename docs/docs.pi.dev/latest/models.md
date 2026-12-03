---
source_url: https://docs.pi.dev/latest/models
source_hash: sha256:dcadfb363070b794293c9a5d71b553808321ab6a17d42aa8ed9a0ed67ffba374
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 选择模型 [#choose-a-model]

对于内置提供商，先运行 `/login`，然后用 `/model` 选择模型。只有当 Pi 尚未包含你需要的提供商或端点时，才使用自定义模型配置。

## 选择连接方式 [#choose-a-connection]

| 你拥有的 | 推荐设置 |
|---|---|
| 受支持的[订阅](subscriptions.md) | 通过 `/login` 登录 |
| 提供商 API 密钥 | 通过 `/login` 存储，或设置其环境变量 |
| 本地 GGUF 模型 | 把 Pi 连接到 llama.cpp 路由器 |
| OpenAI、Anthropic 或 Google 兼容端点 | 添加到 `models.json` |
| 使用自定义协议或认证流程的提供商 | 构建或安装提供商扩展 |

浏览[模型目录](https://pi.dev/models)了解当前提供商、模型 ID、能力、上下文限制和价格。Pi 以内置目录启动，并可以覆盖来自 pi.dev 的较新目录数据。缓存的目录数据可离线使用；运行 `pi update --models` 可强制刷新。

## 认证 [#authenticate]

运行 `/login` 并选择一个提供商。Pi 把凭据存放在 [`auth.json`](configuration.md#agent-directory)。运行 `/logout` 可移除某个提供商已存储的凭据。

也可以通过提供商的环境变量提供 API 密钥。这在 CI 以及其他 Pi 不应写入凭据的环境中很有用。[提供商](providers.md)列出了这些变量和提供商专用设置。

配置了多个凭据来源时，Pi 优先使用运行时 `--api-key`，然后是 `auth.json` 中存储的凭据、`models.json` 中的 `apiKey`，最后是提供商的环境变量或环境中的云凭据。提供商扩展可以定义自己的认证行为。

请妥善保管 `auth.json` 和任何凭据命令。在你信任某个项目后，项目设置和扩展可以在 Pi 进程内执行。从不受信任的目录加载配置之前，请先阅读[安全](security.md)。

## 选择模型 [#select-a-model]

运行 `/model` 搜索可用模型。选择器只显示提供商拥有可用认证的模型。在某个模型上按 `Ctrl+S` 可把它保存为新会话的默认模型。

运行 `/thinking` 选择当前模型的思考级别。在那里按 `Ctrl+S` 保存启动级别。Pi 会把选项限制为所选模型支持的级别。

`Ctrl+P` 在可用模型间循环。用 `/scoped-models` 控制该循环并保存选择，或通过[设置](settings.md#model-cycling)配置模型模式。

会话会记录模型和思考级别的变化。恢复会话会恢复这些设置，但不改变新会话的默认值。

## 连接本地模型 [#connect-local-models]

Pi 直接集成 llama.cpp 路由器。路由器发现 GGUF 文件并按需加载模型。Pi 的 `/llama` 命令管理路由器，而 `/model` 选择其已加载的模型之一。

服务器启动、模型布局、下载和连接故障排查请遵循[用 llama.cpp 运行本地模型](llama-cpp.md)。

对于 Ollama、LM Studio、vLLM、SGLang 及其他兼容服务器，请在 `models.json` 中[配置兼容端点](#configure-a-compatible-endpoint)。

## 配置兼容端点 [#configure-a-compatible-endpoint]

当某个端点使用 Pi 已支持的 API 时，使用 [`models.json`](configuration.md#agent-directory)。这包括大多数 Ollama、LM Studio、vLLM、SGLang 和代理部署。

```json
{
  "$schema": "https://pi.dev/schemas/models.schema.json",
  "providers": {
    "ollama": {
      "baseUrl": "http://localhost:11434/v1",
      "api": "openai-completions",
      "apiKey": "ollama",
      "models": [
        { "id": "qwen2.5-coder:7b" }
      ]
    }
  }
}
```

这个占位密钥让模型对 Pi 可用；Ollama 会忽略它。对于需要认证的端点，`apiKey` 和请求头的值可以使用 `$NAME` 或 `${NAME}` 环境变量插值、字面量值，或开头的 `!command`。`$$` 和 `$!` 分别产生字面量 `$` 和 `!`。`models.json` 中的命令在请求时运行，Pi 不会缓存它们。

打开 `/model` 会重新加载该文件。`models` 条目添加模型或替换该提供商下同 ID 的模型。用 `modelOverrides` 修改已有内置或扩展提供模型的元数据，而不替换提供商的模型列表。未知的覆盖 ID 会被忽略。

要让内置提供商走代理，只需设置其 `baseUrl`。其模型和认证保持不变：

```json
{
  "providers": {
    "anthropic": { "baseUrl": "https://proxy.example.com/v1" }
  }
}
```

所有字段见[模型配置](models-configuration.md)。

### 描述模型输入与缓存 [#describe-model-input-and-caching]

用 `inputLimits.images.resize` 控制 Pi 在把新图片附件、`read` 结果和工具结果图片存入对话历史之前如何编码它们：

```json
{
  "id": "vision-model",
  "input": ["text", "image"],
  "inputLimits": {
    "images": {
      "resize": {
        "maxWidth": 1568,
        "maxHeight": 1568,
        "maxBytes": 524288,
        "jpegQuality": 75
      }
    }
  }
}
```

`maxBytes` 限制 base64 编码后的载荷。省略的缩放字段使用保守默认值：2000×2000 像素、编码后 4.5 MiB、JPEG 质量 80。图片只编码一次；更换模型不会重写历史图片。目录也可以用 `inputLimits.maxRequestBytes`、`images.maxPerMessage` 和 `images.maxPerRequest` 描述硬性请求限制，但 Pi 目前还不会据此重写或拒绝历史。

<a id="prompt-cache-lifetimes"></a>

用 `promptCache` 声明提供商在 `short` 或 `long` 保留层级下尽力而为的缓存生命周期（秒）：

```json
{ "id": "claude-sonnet-5", "promptCache": { "short": 300, "long": 3600 } }
```

在公布的范围中选择保守的一端。对当前层级没有生命周期的模型不具备缓存预热资格。`modelOverrides` 条目可以为内置或扩展模型（包括通过经过验证的代理访问的模型）设置 `inputLimits` 或 `promptCache`。见 [`cacheWarming`](settings.md#model-and-thinking)。

### 映射思考级别 [#map-thinking-levels]

用 `thinkingLevelMap` 选择 `/thinking` 提供哪些思考级别，以及 Pi 为每个级别向提供商发送什么值：

```json
{
  "id": "reasoning-model",
  "reasoning": true,
  "thinkingLevelMap": { "minimal": null, "xhigh": "xhigh", "max": "max" }
}
```

字符串会作为 effort 值发送给提供商，`null` 则隐藏该级别。省略的级别从 `off` 到 `high` 使用提供商的默认值。`xhigh` 和 `max` 需要显式启用：只有当映射为它们提供字符串（且必须是提供商接受的值）时 Pi 才会提供。请在 `models.json` 中、自定义模型上，或内置模型的 `modelOverrides` 条目中设置该映射，而不是在 `settings.json` 中。

### 按思考级别配置采样 [#configure-sampling-by-thinking-level]

OpenAI 兼容 API 支持自由形式的 `samplingParams` 模型默认值和 `samplingParamsByThinkingLevel` 覆盖。后者使用 Pi 的思考级别键（`off`、`minimal`、`low`、`medium`、`high`、`xhigh` 和 `max`），而不是 `thinkingLevelMap` 中的提供商值：

```json
{
  "id": "qwen-thinking-model",
  "reasoning": true,
  "samplingParams": {
    "temperature": 1.0,
    "top_p": 0.95
  },
  "samplingParamsByThinkingLevel": {
    "off": {
      "temperature": 0.7,
      "top_p": 0.8
    },
    "high": {
      "top_k": 20
    }
  }
}
```

Pi 先钳制不支持的思考级别，然后按该顺序合并模型的 `samplingParams`、实际生效级别的覆盖以及请求级的 `samplingParams`。后面的值按键覆盖前面的。缺失的级别继承模型默认值。`modelOverrides` 会按级别、按键与基础模型合并条目。这些字段只适用于 `openai-completions`、`openai-responses` 和 `azure-openai-responses`；其他 API 会忽略它们。

兼容性设置应描述端点请求或响应行为中已验证的差异。不要仅因为端点声称与 OpenAI 或 Anthropic 兼容就启用它们。

<a id="use-classifier-models"></a>

## 使用决策模型 [#use-decision-models]

决策模型（在 Pi 的 API 中列于 `classifier` 模型类型下）不进行聊天。它们针对 JSON 状态回答带类型的问题：从多个选项中选一个、回答是或否，或给出分数，均附带概率。Pi 从以下提供商内置了 TypeSafe 的 Jev 模型、Cloudflare 的 Clef、Clef Flash 和 Clef Omni（来自 Workers AI 和 OpenRouter）、OpenAI 的 GPT-6 Luna（通过 [Decisions API](https://developers.openai.com/api/docs/guides/decisions)），以及经由 GitHub Copilot 的 GPT-6 Luna Decisions 和 Microsoft-Decision-1：

| 提供商 | 模型 ID | 认证 |
|---|---|---|
| `typesafe` | `jev-latest` | `TYPESAFE_API_KEY` |
| `openrouter` | `typesafe/jev-1.13`、`typesafe/jev-1.14`、`~typesafe/jev-latest`、`cloudflare/clef`、`cloudflare/clef-flash`、`cloudflare/clef-omni` | `OPENROUTER_API_KEY` 或 `/login` |
| `cloudflare-workers-ai` | `typesafe/jev`、`typesafe/jev-1.14.0`、`@cf/cloudflare/clef`、`@cf/cloudflare/clef-flash`、`@cf/cloudflare/clef-omni` | `CLOUDFLARE_API_KEY` 和 `CLOUDFLARE_ACCOUNT_ID` |
| `vercel-ai-gateway` | `typesafe-ai/jev` | `AI_GATEWAY_API_KEY` |
| `opencode` | `jev-1.13`、`jev-1.13-free` | `OPENCODE_API_KEY` |
| `openai` | `gpt-6-luna` | `OPENAI_API_KEY` |
| `github-copilot` | `gpt-6-luna-decisions`、`microsoft-decision-1` | `COPILOT_GITHUB_TOKEN` 或 `/login` |

[llama.cpp 路由器](llama-cpp.md#classification)上的聊天模型也会列在 `classifier` 模型类型下。

OpenAI 的 Decisions API 需要 API 密钥。用 ChatGPT 凭据登录对它无效，因此当 `openai` 已通过 `/login` 登录时，即使设置了 `OPENAI_API_KEY`，`gpt-6-luna` 也不会列为可用；请先登出 `openai` 再使用该密钥。该 API 拒绝超过 922K 令牌的输入，但运行超过约五秒的请求（目前大约超过 600K 输入令牌）会因网关超时而失败。

账号能使用哪些 GitHub Copilot 决策模型取决于其方案：Microsoft-Decision-1 仅限 Business 和 Enterprise，且组织可以关闭模型。使用 `/login` 时，Pi 只列出该账号 Copilot 模型目录中的决策模型。使用 `COPILOT_GITHUB_TOKEN` 时两者都会列出。

决策模型不会出现在 `/model` 中。模型通过 [`codemode`](cli.md#enable-codemode) 工具访问它们，除非 MCP 服务器开启，否则该工具关闭。在[设置](settings.md#tools)中用 `"defaultTools": ["+codemode"]` 启用它。随后脚本用 `models.getAvailableOfType("classifier")` 列出决策模型，并调用 `models.classify(model, { state, questions })`：

```js
const jev = await models.getModelOfType("classifier", "typesafe", "jev-latest");
const result = await models.classify(jev, {
  state: { message: "The change works, thanks." },
  questions: {
    approved: {
      type: "bool",
      instructions: "Does the user approve of the result?",
      criteria: { true: "Approval", false: "No approval" },
    },
  },
});
return result.answers;
```

[Codemode](codemode.md#classify)描述了问题和答案的类型。

`input` 包含 `"image"` 的决策模型也会判断通过 `images` 传入的图片；其他决策模型对其返回错误。图像输入适用于 GPT-6 Luna、来自 `typesafe` 和 `cloudflare-workers-ai` 的 Jev、来自 `cloudflare-workers-ai` 的 Clef，以及目录中列出图像输入的 OpenRouter 模型。Jev 接受 PNG 和 JPEG 图片，且图像输入在 TypeSafe 自己的 API 上仍属实验性。Clef 接受 PNG、JPEG 和 WebP 图片，每个请求最多四张。来自 `vercel-ai-gateway` 和 `opencode` 的 Jev 只接受文本。

每个 System One 服务以自己的请求格式接收图片，由模型的 `compat.imageInput` 设置。内置模型已设置它，因此覆盖提供商的 `baseUrl` 时会保留。代理其他服务决策模型的自定义提供商需在 `models.json` 的提供商级 `compat` 中设置它（见 [System One 兼容性](models-configuration.md#typesafe-system-one)）。特别是 OpenRouter 会以 TypeSafe 的格式应答请求而不报错，但会丢弃图片。

当服务报告令牌计数时（所有 System One 服务都会），`result.usage` 会携带它们及其费用。Pi 把脚本 `classify()` 调用的用量加到 `codemode` 工具结果中，因此会计入页脚和 `/session` 中的会话费用。费用使用模型的目录价格；没有价格的模型（如 TypeSafe 直接的 `jev-latest`）报告令牌但不计费用。

扩展通过 `ctx.modelRegistry.classify()` 调用决策模型，无需 codemode。[虚拟模型](virtual-models.md#route-requests)可用它们路由请求；见 `jev-router.ts` 示例。

## 使用图像模型 [#use-image-models]

图像模型根据提示词和可选的输入图片生成图像。Pi 列出 OpenRouter 的图像模型（如 `google/gemini-2.5-flash-image` 和 `black-forest-labs/flux.2-pro`）以及 Radius 的模型（组织启用时）；它们各自使用与其聊天模型相同的 API 密钥或 `/login` 凭据。

与决策模型一样，图像模型不出现在 `/model` 中；模型通过 [`codemode`](cli.md#enable-codemode) 工具访问它们。脚本用 `models.getAvailableOfType("image")` 列出它们，并调用 `models.generateImages(model, { input }, options?)`。结果的 `output` 包含 base64 图像块，`image()` 会把它们附加到 `codemode` 结果中，让模型看到：

```js
const painter = await models.getModelOfType("image", "openrouter", "google/gemini-2.5-flash-image");
const result = await models.generateImages(
  painter,
  { input: [{ type: "text", text: "A red fox in the snow, watercolor" }] },
  { aspectRatio: "16:9", size: "2K" },
);
if (result.stopReason !== "stop") return result.errorMessage;
for (const block of result.output) if (block.type === "image") image(block);
```

`input` 也可以包含 `{ type: "image", data, mimeType }` 块，用于编辑或作为参考。与分类器调用一样，Pi 把脚本图像调用的用量加到 `codemode` 工具结果中。生成的图片不会保存到磁盘。[Codemode](codemode.md#generate-images)描述了完整 API。

扩展通过 `ctx.modelRegistry.generateImages()` 生成图像，无需 codemode。

## 添加自定义提供商 [#add-a-custom-provider]

当提供商需要自定义流式传输、模型发现或认证行为时，使用扩展。扩展工作流见[自定义提供商](custom-provider.md)。

## 故障排查 [#troubleshooting]

### 模型没有出现 [#a-model-does-not-appear]

确认其提供商拥有可用认证。自定义模型可以从 `models.json` 加载，但在 Pi 能解析凭据之前于 `/model` 中仍不可用。对于 llama.cpp，只有路由器当前已加载的模型会出现。

### 认证只在一个 shell 中有效 [#authentication-works-in-one-shell-only]

检查密钥是否来自环境变量而非 `auth.json`。环境变量必须存在于启动 Pi 的进程中。

### 登录在远程机器上打开了浏览器 [#sign-in-opens-a-browser-on-a-remote-machine]

如可用，请完成提供商的无头认证流程。有些提供商允许你把最终重定向 URL 或授权码粘贴回 Pi。见[交互式认证](providers.md#authenticate-interactively)。

### 兼容端点拒绝请求 [#a-compatible-endpoint-rejects-requests]

检查 `models.json` 中的 API 类型和兼容性设置。上游服务器必须支持相应的请求字段与行为。
