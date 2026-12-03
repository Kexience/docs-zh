---
source_url: https://omp.sh/docs/custom-models
source_hash: sha256:38ab9bf78c00ffa47f1ab4525c1ddfb814171adf9e7af6e091b335676f3f9194
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# 自定义与本地模型

> 在本地模型服务器、公司网关或任何讲受支持 API 的端点上运行 omp。

omp 自带一份托管 provider 目录。本页讲目录之外的一切：跑在自己机器上的模型、网络里的 OpenAI 兼容服务器、托管 provider 前面的公司网关，或 omp 未列出的模型。

本地引擎通常无需配置。其他情况你在一个叫 `models.yml` 的文件里把端点描述一次。要登录内置 provider，请看 [Provider](providers.md)。

## 使用本地引擎

启动服务器，然后在 omp 里打开 `/model`。omp 会在默认端口上寻找这些引擎，并列出它们提供的模型：

| 引擎 | omp 在哪里找 | 用什么改地址 |
|---|---|---|
| Ollama | `http://127.0.0.1:11434` | `OLLAMA_BASE_URL` 或 `OLLAMA_HOST` |
| llama.cpp | `http://127.0.0.1:8080`，然后 `http://127.0.0.1:9931` | `LLAMA_CPP_BASE_URL` |
| LM Studio | `http://127.0.0.1:1234/v1` | `LM_STUDIO_BASE_URL` |
| Apple Foundation Models | 端上运行，需启用 Apple Intelligence 的 Apple 芯片 Mac | 不适用 |

不需要 key。在 `/model` 里挑一个模型，或直接在某个模型上启动 omp：

```sh
omp --model ollama/qwen3-coder:30b
```

从 shell 里查看 omp 发现了什么：

```sh
omp models ollama
```

各引擎的说明：

- **Ollama。** omp 从 Ollama 读取每个模型的上下文大小。设置 `OLLAMA_CONTEXT_LENGTH` 可以告诉 omp 另一个大小。这不会改变 Ollama 实际加载模型时用的上下文；那需要在 Ollama 里配置。
- **LM Studio 与 llama.cpp。** omp 读取模型加载时使用的上下文大小，并在第一次响应加载模型之后刷新。
- **Apple Foundation Models。** 模型显示为 `apple/on-device`。omp 绝不会替你选中它，因为它的上下文窗口可能小于 omp 自己的指令。请有意选择它。
- **其他 OpenAI 兼容的本地服务器。** 不是 LM Studio 但提供 `/v1/models` 的服务器可以占用 LM Studio 那个槽位：把 `LM_STUDIO_BASE_URL` 指向它的地址。

如果你的服务器需要 key，运行 `/login` 并选择该引擎，例如 **Ollama (Local OpenAI-compatible)**，然后粘贴 key。

### vLLM

vLLM 不会被自动探测。用以下方式之一：

- 运行 `/login`，选择 **vLLM (Local OpenAI-compatible)**，对无需认证的服务器把 key 留空。omp 使用 `http://127.0.0.1:8000/v1`。
- 服务器在别的地址时，把它加进 `models.yml`：

```yaml
providers:
  vllm:
    baseUrl: http://192.168.5.3:8085/v1
    auth: none
```

omp 列出服务器报告的模型，并使用 vLLM 宣称的上下文大小。

> **注意：** 小的本地模型常常应付不了 omp 的工具和长指令。如果某个模型在聊天里正常但在编程任务上失败，先换更大的模型，而不是改配置。

## 添加自定义 provider

创建 `~/.omp/agent/models.yml`。这是为一个实现 OpenAI Chat Completions API 且无需 key 的服务器所做的最小配置：

```yaml
providers:
  lab:
    baseUrl: http://127.0.0.1:8000/v1
    api: openai-completions
    auth: none
    models:
      - id: Qwen/Qwen2.5-Coder-32B-Instruct
```

- `lab` 是 provider 名称，由你决定。
- `id` 是服务器期望的确切模型 ID。
- `api` 说明服务器讲哪种协议。见 [API 类型](#api-类型)。

确认 omp 加载了它，然后发一条提示词：

```sh
omp models lab
omp -p --model lab/Qwen/Qwen2.5-Coder-32B-Instruct "Reply with only OK"
```

想每天使用这个模型，打开 `/model` 把它分配到某个角色。见[模型与角色](roles.md)。

### 让 omp 发现模型列表

如果服务器会列出自己的模型，就省略 `models` 段，让 omp 去拉列表：

```yaml
providers:
  lab:
    baseUrl: http://127.0.0.1:8000/v1
    api: openai-completions
    auth: none
    discovery:
      type: openai-models-list
```

运行 `omp models refresh lab` 立即拉取列表。

| `discovery.type` | 用于 |
|---|---|
| `openai-models-list` | 任何带 `/v1/models` 端点的 OpenAI 兼容服务器。 |
| `ollama` | 在非默认地址上的 Ollama 服务器。 |
| `llama.cpp` | 在非默认地址上的 llama.cpp 服务器。 |
| `lm-studio` | 在非默认地址上的 LM Studio 服务器。 |
| `litellm` | LiteLLM 网关。 |
| `openrouter` | 在自己的 URL 下提供 OpenRouter API 的网关。 |
| `proxy` | 同时提供 OpenAI 风格和 Anthropic 风格模型的代理。 |

不要对通用的 OpenAI 兼容服务器使用 `ollama`。Ollama 发现会调用 Ollama 自己的端点。

慢速或远程服务器可能需要更多时间。把 `discovery.timeoutMs` 设成更大的毫秒数。

### 添加 key

把 `apiKey` 指向一个环境变量：

```yaml
providers:
  myco:
    baseUrl: https://llm.internal.example/v1
    api: openai-completions
    apiKey: MYCO_LLM_API_KEY
    models:
      - id: myco-large
        name: MyCo Large
        reasoning: true
        input: [text, image]
        contextWindow: 200000
        maxTokens: 32000
```

omp 按这个顺序解析 `apiKey`：

1. 以 `!` 开头的值是 shell 命令，其输出即 key，例如 `apiKey: "!op read op://team/llm/key"`。
2. 否则 omp 查找同名环境变量。
3. 如果没有设置该变量，omp 把这段文本本身当作 key。

> **警告：** 因为有第 3 条规则，拼错或未设置的变量名会被当作 key 发给服务器。如果你收到 401，检查启动 omp 的那个 shell 是否导出了该变量。

| `auth` | 含义 |
|---|---|
| `apiKey`（默认） | 该 provider 需要 `apiKey`。 |
| `none` | 无需 key。用于不需要认证的本地服务器。 |

有些网关不论讲哪种 API 都要求 key 放在 `Authorization: Bearer` 头里。这类网关加上 `authHeader: true`。其他固定请求头放在 `headers` 下。

### 描述模型

只有 `id` 是必需的。omp 会为其余字段填默认值，但那只是猜测。设置真实值，上下文计量、压缩和成本显示才准确。

| 字段 | 作用 |
|---|---|
| `id` | 服务器期望的模型 ID。必需。 |
| `name` | 在 `/model` 里显示的标签。默认为 ID。 |
| `contextWindow` | 模型接受的 token 总数。 |
| `maxTokens` | 模型一次回复最多输出的 token 数。 |
| `input` | `[text]` 或 `[text, image]`。 |
| `reasoning` | 模型支持思考级别时为 `true`。 |
| `cost` | 每百万 token 的价格：`input`、`output`、`cacheRead`、`cacheWrite`。 |
| `maxContextWindow` | 该端点也接受的更大窗口。`/extended-context on` 会切过去。 |
| `api`、`baseUrl`、`headers` | 为该模型覆盖 provider 的值。 |

如果你没有说明模型是否支持思考，而 omp 又无法从模型名判断，omp 会在你第一次使用思考级别时试出来。它会发几个小的测试请求，其中只包含一道固定的算术题和你对话里的任何内容，然后记住结果。

## 修改内置 provider

不带 `models` 的 provider 条目用来调整 omp 已认识的 provider。可用它把内置 provider 路由到公司网关，或修正某个模型的细节：

```yaml
providers:
  openai:
    baseUrl: https://gateway.internal.example/v1
    apiKey: COMPANY_OPENAI_KEY
    headers:
      X-Team: coding
    modelOverrides:
      gpt-5.4:
        contextWindow: 400000
```

`modelOverrides` 接受与模型条目相同的字段（`id` 除外），只修改你列出的字段。

## API 类型

| `api` | 端点讲的协议 |
|---|---|
| `openai-completions` | OpenAI Chat Completions（`/v1/chat/completions`）。本地和第三方服务器最常见的选择。 |
| `openai-responses` | OpenAI Responses（`/v1/responses`）。 |
| `azure-openai-responses` | Azure OpenAI Responses。 |
| `anthropic-messages` | Anthropic Messages（`/v1/messages`）。 |
| `google-generative-ai` | Google Gemini API。 |
| `google-vertex` | Vertex AI 上的 Gemini。 |
| `bedrock-converse-stream` | Amazon Bedrock Converse。 |

在 provider 上设置 `api`，或在一个 provider 混合多种协议时在每个模型上设置。这些协议都不讲的端点需要一个扩展；见[编写扩展](extension-authoring.md)。

## 修复兼容性问题

“OpenAI 兼容”的服务器在小地方各有差异。omp 会自行识别多数差异。当请求以 400 失败时，找到对应的行，在 provider 或某个模型上把选项加到 `compat` 下：

```yaml
providers:
  lab:
    baseUrl: http://127.0.0.1:8000/v1
    api: openai-completions
    auth: none
    compat:
      maxTokensField: max_tokens
      supportsDeveloperRole: false
    models:
      - id: my-model
```

| 服务器 | 设置 |
|---|---|
| 拒绝 `max_completion_tokens` | `compat.maxTokensField: max_tokens` |
| 拒绝 `developer` 角色 | `compat.supportsDeveloperRole: false` |
| 拒绝 `tool_choice` | `compat.supportsToolChoice: false` |
| 拒绝 `store` | `compat.supportsStore: false` |
| 拒绝 `stream_options`，或不报告 token 用量 | `compat.supportsUsageInStreaming: false` |
| 拒绝 `reasoning_effort` | `compat.supportsReasoningEffort: false` |
| 期望另一种形状的思考内容 | `compat.thinkingFormat`：`openai`、`openrouter`、`zai`、`qwen` 或 `qwen-chat-template` |
| 在另一个字段里返回思考内容 | `compat.reasoningContentField`：`reasoning_content`、`reasoning` 或 `reasoning_text` |
| 每个请求都需要额外字段 | `compat.extraBody`，一个合并进请求体的映射 |
| 讲 Anthropic API 但拒绝工具上的 `strict` | 在 provider 上用 `disableStrictTools: true`（不在 `compat` 下） |
| 本地运行且无法解码 WebP 图片 | 在模型上用 `imageInputDecoder: stb`（不在 `compat` 下） |

一次只改一个选项，并且只为你见过的错误而改。从别处复制来的 `compat` 块可能关掉你服务器本已支持的功能。

模型的 `compat` 会合并覆盖其 provider 的。omp 不认识的键会产生一条点名该键的警告，文件其余部分仍会加载。

## 限制

- `models.yml` 是每用户的文件，没有项目级 `models.yml`。
- 它配置端点，不配置登录流程。需要浏览器登录的 provider 必须内置，或来自扩展。
- 角色分配和其他设置不属于这里，它们放在 `config.yml`；见[设置](settings.md)。
- 发现的细节只和服务器报告的一样可靠。如果上下文计量看起来不对，自己在模型条目或 `modelOverrides` 里设置 `contextWindow` 和 `maxTokens`。

## 故障排查

| 症状 | 解决方式 |
|---|---|
| **Warning: models.yml validation failed — custom providers disabled** | 文件里有错，内置 provider 仍正常工作。运行 `omp models` 看哪个字段失败。带 `models` 的 provider 需要 `baseUrl`、一个 `api`，以及 `apiKey` 或 `auth: none`。 |
| `/model` 里缺少本地引擎的模型 | 检查服务器是否在默认端口运行，或按上面的表设置地址变量。然后运行 `omp models refresh`。 |
| 你的 provider 没有出现 | 运行 `omp models <provider>`。检查顶层键是 `providers`，文件是 `~/.omp/agent/models.yml`。 |
| 请求返回 401 或 403 | key 没有解析出来。检查 `apiKey` 里指名的变量是否已导出。如果网关要求 Bearer 头，加上 `authHeader: true`。 |
| 请求返回 404 | `api` 和 `baseUrl` 与服务器不匹配。`openai-completions` 需要 Chat Completions 端点，base URL 通常以 `/v1` 结尾。 |
| 发现没有返回模型 | 确认服务器在运行且 `discovery.type` 与之匹配，然后运行 `omp models refresh <provider>`。慢服务器请调高 `discovery.timeoutMs`。 |
| 工具调用或思考以 400 失败 | 见[修复兼容性问题](#修复兼容性问题)。 |
| 模型过早耗尽上下文，或计量不准 | 设置真实的 `contextWindow` 和 `maxTokens`。对 Ollama，还要在 Ollama 自身调大上下文大小。 |

## 相关

- [Provider](providers.md)：登录内置 provider 和网关
- [模型与角色](roles.md)：把你的自定义模型分配到 `default`、`smol` 等角色
- [环境变量](env.md)：omp 读取的每个变量，包括本地引擎地址
- [哪些数据会离开你的机器](privacy.md)：本地模型把什么留在你的机器上，什么仍会发出去
