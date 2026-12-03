---
source_url: https://zed.dev/docs/ai/use-a-local-model
source_hash: sha256:f6045bc52ae2d417e103465270e31b0df0bfc31d0f14e5274be0f7987abd3ed3
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 使用本地模型

当你在自己的机器或你掌控的基础设施上运行模型时，请使用本地模型。

| 本地路径                          | Zed AI 功能          | 外部智能体      | 终端会话         | 备注                                               |
| --------------------------------- | -------------------- | --------------- | ---------------- | -------------------------------------------------- |
| llama.cpp                         | 是                   | 独立配置        | 独立配置         | 为 Zed AI 功能配置 llama.cpp 服务器                 |
| LM Studio                         | 是                   | 独立配置        | 独立配置         | 为 Zed AI 功能配置 LM Studio                        |
| Ollama                            | 是                   | 独立配置        | 独立配置         | 为 Zed AI 功能配置 Ollama                           |
| 本地兼容 OpenAI 的服务器          | 是                   | 独立配置        | 独立配置         | 按需配置 base URL、模型和密钥                       |
| 本地/自托管编辑预测               | 仅编辑预测           | 否              | 否               | 使用[编辑预测](./edit-prediction.md)设置             |

## llama.cpp {#llama-cpp}

使用 [llama.cpp](https://llama.app) 及其内置服务器，为 Zed 智能体、行内助手以及类似的模型驱动 Zed AI 功能提供本地模型。

1. 从 [llama.app](https://llama.app) 安装 llama.cpp。
2. 以[路由模式](https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md)启动服务器：

   ```sh
   llama serve
   ```

   它会按需从 llama.cpp 缓存加载模型。要一步完成下载并运行指定模型，传入 `-hf`：

   ```sh
   llama serve -hf unsloth/gemma-4-26B-A4B-it-GGUF:BF16
   ```

3. 在 Zed 中，从模型下拉菜单选择一个 llama.cpp 模型。

Zed 会自动发现所提供服务的模型及其上下文长度和工具/视觉能力。在路由模式下，模型加载后这些信息会通过服务器的 `/models/sse` 流进一步细化（这需要较新的 llama.cpp 构建）。如果你希望自己列出模型，请把 `auto_discover` 设为 `false`：

```json 
{
  "language_models": {
    "llama.cpp": {
      "api_url": "http://localhost:8080",
      "auto_discover": false,
      "available_models": [
        {
          "name": "gemma-4-12b-it-GGUF:BF16",
          "display_name": "gemma-4-12b-it-GGUF:BF16",
          "max_tokens": 32768,
          "supports_tools": true,
          "supports_images": false
        }
      ]
    }
  }
}
```

### llama.cpp 上下文长度 {#llama-cpp-context}

Zed 使用服务器报告的上下文长度（`/props`）。可以用 `context_window` 为所有模型覆盖它，或在 `available_models` 中用 `max_tokens` 为单个模型覆盖：

```json 
{
  "language_models": {
    "llama.cpp": {
      "context_window": 8192
    }
  }
}
```

如果你的 llama.cpp 服务器需要密钥，请在提供方 UI 中输入，或设置 `LLAMACPP_API_KEY`。对于远程服务器，把 API URL 设为它的端点并提供密钥（在服务器上用 `--api-key` 设置）。

## Ollama {#ollama}

使用 Ollama 为 Zed 智能体、行内助手以及类似的模型驱动 Zed AI 功能提供本地模型。

1. 从 [ollama.com/download](https://ollama.com/download) 下载并安装 Ollama。
2. 拉取一个模型：

   ```sh
   ollama pull mistral
   ```

3. 确保 Ollama 服务器正在运行。在 macOS 上打开 Ollama.app。在 Linux 上或从 shell 运行：

   ```sh
   ollama serve
   ```

4. 在 Zed 中，从模型下拉菜单选择一个 Ollama 模型。

Zed 会自动发现 Ollama 已拉取的模型。要禁用自动发现并自己列出模型，请配置 `auto_discover`：

```json 
{
  "language_models": {
    "ollama": {
      "api_url": "http://localhost:11434",
      "auto_discover": false,
      "available_models": [
        {
          "name": "qwen2.5-coder",
          "display_name": "qwen 2.5 coder",
          "max_tokens": 32768,
          "supports_tools": true,
          "supports_thinking": true,
          "supports_images": true
        }
      ]
    }
  }
}
```

### Ollama 上下文长度 {#ollama-context}

Zed 发往 Ollama 的请求会把上下文长度作为 `num_ctx` 参数。默认情况下，Zed 使用 `4096` 个 token。

为所有 Ollama 模型设置上下文长度：

```json 
{
  "language_models": {
    "ollama": {
      "context_window": 8192
    }
  }
}
```

你也可以在 `available_models` 中用 `max_tokens` 为单个模型配置上下文长度。

如果你的 Ollama 服务器需要密钥，请在提供方 UI 中输入密钥，或设置 `OLLAMA_API_KEY`。对于 Ollama Turbo 之类的远程 Ollama 服务，把 API URL 设为远程端点并提供 API 密钥。

## LM Studio {#lm-studio}

使用 LM Studio 为 Zed 智能体、行内助手以及类似的模型驱动 Zed AI 功能提供本地模型。

1. 下载并安装 [LM Studio](https://lmstudio.ai/download)。
2. 在 LM Studio 中至少下载一个模型，或使用 LM Studio CLI：

   ```sh
   lms get qwen2.5-coder-7b
   ```

3. 启动 LM Studio API 服务器：

   ```sh
   lms server start
   ```

4. 在 Zed 中，从模型下拉菜单选择一个 LM Studio 模型。

如果你的 LM Studio 服务器需要密钥，请在提供方 UI 中输入密钥，或设置 `LMSTUDIO_API_KEY`。

## 本地兼容 OpenAI 的服务器 {#openai-compatible}

对于提供兼容 OpenAI API 的本地或自托管服务器，请使用[兼容 OpenAI 的端点](./use-api-access.md#openai-compatible)。

## 本地编辑预测 {#edit-prediction}

编辑预测有自己独立的提供方设置。本地和自托管的编辑预测选项见[编辑预测](./edit-prediction.md)。

## 智能体路径边界 {#agent-path-boundaries}

本页介绍在 Zed 中配置的本地模型。[外部智能体](./external-agents.md)和终端 CLI 可能有自己的本地模型设置；请在这些智能体或 CLI 中配置。
