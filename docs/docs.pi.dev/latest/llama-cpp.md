---
source_url: https://docs.pi.dev/latest/llama-cpp
source_hash: sha256:7b7ba737750819e6bc279ba06eca64d75e590009cef5c24d11dfd1ea8efabece
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 用 llama.cpp 运行本地模型 [#local-models-with-llamacpp]

Pi 支持 [llama.cpp](https://llama.app) 路由服务器。该路由器可发现多个 GGUF 模型，并按需加载或卸载。

## 安装 llama.cpp [#install-llamacpp]

在机器上安装 llama.cpp 很简单：

- **Mac 和 Windows**：安装 [Llama app](https://llama.app)，一个常驻系统托盘的极简桌面应用
- **Linux（或只想要命令行）**：单行安装命令：

```bash
curl -LsSf https://llama.app/install.sh | sh
```

验证安装：

```bash
llama --version
```

其他安装方式（包括包管理器和从源码构建）见[官方安装页](https://llama.app/docs/installation)。

## 启动路由器 [#start-the-router]

如果安装了桌面应用，`llama serve` 已在运行。可以浏览 [localhost:9931](http://localhost:9931/v1/models) 的模型列表确认。

如果没有，启动 `llama serve` 时不要带 `--model`、`-m` 或 `-hf`。传入模型会进入单模型模式而非路由器模式。路由器配置见 [llama.cpp 服务器指南](https://llama.app/docs/serve#serving-multiple-models-router-mode)。

有两种选择：
- 自动加载：默认情况下，模型按需加载。
- 手动加载：加上 `--no-models-autoload`，然后用 `/llama` 在选择模型前加载它。

若要自动加载，直接启动：

```bash
llama serve
```

大多数情况下不需要额外参数，默认值应当合理。进阶用法方面，以下是一些你可能感兴趣的参数示例：

- `-ngl all` 把所有层卸载到 GPU。省略它则使用自动 GPU 卸载。
- `-c 32768` 以令牌为单位设置上下文大小。使用 `-c 0` 可采用模型的完整上下文窗口，但可能需要多得多的内存。上下文由并行服务器槽位共享。
- `--models-dir ~/models` 从自定义本地目录发现 GGUF 文件。
- `--models-max 0` 控制可同时驻留内存的模型数量。

默认情况下，模型存放在 huggingface 的标准本地缓存目录。多模态与多分片模型开箱即支持：

```text
~/.cache/huggingface/hub/
├── models--google--gemma-4-E2B-it-qat-q4_0-gguf/
│   └── snapshots/<rev>/
│       ├── gemma-4-E2B_q4_0-it.gguf
│       └── gemma-4-E2B-it-mmproj.gguf
└── models--ggml-org--Inkling-2-Mini-GGUF/
    └── snapshots/<rev>/Inkling-2-Mini-IQ4_NL.gguf
```

路由器还支持通过 `--models-preset` 使用预设文件，详见[服务器指南](https://llama.app/docs/serve#serving-multiple-models-router-mode)。

如果更喜欢手动加载，在 `llama serve` 命令中加上 `--no-models-autoload`，并用 Pi 的 `/llama` 命令加载或卸载模型。

## 配置 Pi [#configure-pi]

启动 Pi 并配置提供商：

```text
/login llama.cpp
```

输入路由器 URL 和可选的 API 密钥。默认 URL 为 `http://127.0.0.1:9931`。

用 `/model` 为当前会话选择模型。如果关闭了自动加载，先用 `/llama` 加载它。

环境变量可配置相同的值，无需 `/login`：

```bash
export LLAMA_BASE_URL=http://127.0.0.1:9931
export LLAMA_API_KEY=optional-secret
pi
```

如果服务器使用 API 密钥，请用相同的 `--api-key` 值启动 `llama serve`。保留 `--host 127.0.0.1` 以仅限本地访问。

## 管理模型 [#manage-models]

运行：

```text
/llama
```

- 选择未加载的模型可加载它。
- 选择已加载的模型可卸载它。
- 选择 **Download model…**，搜索 Hugging Face，然后选择仓库和量化。直接输入精确的 `owner/repository[:quant]` 也可行。
- 加载或下载过程中按 Escape 可确认取消。

Hugging Face 搜索在设置了 `HF_TOKEN` 时使用它，随后依次检查 `$HF_TOKEN_PATH`、`$HF_HOME/token`、`$XDG_CACHE_HOME/huggingface/token` 和 `~/.cache/huggingface/token`。未认证时搜索也可用，但速率限制更低。下载受限（gated）仓库前 Pi 会警告并给出其申请页链接。下载由 llama.cpp 服务器执行，因此所选仓库需要授权时，该进程也必须拥有 `HF_TOKEN`。

如果已有其他模型加载，Pi 会询问是先卸载它们还是保留。Pi 不会静默卸载模型，也从不删除模型文件。路由器可能与其他客户端共享，因此 `/llama` 总是显示路由器的当前状态。

已加载和休眠的模型都会出现在 `/model`。休眠模型被选中时会自动唤醒。启用路由器自动加载时，未加载的预设模型也会出现并按需加载。

如果路由器断开，`/llama` 会显示 **Retry** 和 **Close**。Retry 会重新连接并刷新模型状态，但不会重放被中断的操作。

## 分类 [#classification]

决策模型针对 JSON 状态回答带类型的 `choice`、`bool` 和 `score` 问题，类似 TypeSafe 的 Jev 模型。模型可从 [`codemode`](cli.md#enable-codemode) 脚本访问它们，扩展可通过 `ctx.modelRegistry.classify()` 访问；见[使用决策模型](models.md#use-decision-models)。Pi 以两种方式把 llama.cpp 模型列在 `classifier` 模型类型下：

- **决策模型**，如 [Julia-1、Laya、Kev、lev 和 OpenJev](https://huggingface.co/collections/ggml-org/decision-models-6abf80cca3c83f127060a769)，通过 llama.cpp 的 `/v1/systemone` 端点原生作答。它们只出现在 `classifier` 模型类型下，使用 `typesafe-system-one` API，不出现在 `/model` 中。
- **聊天模型** 也会以相同 ID 列在 `classifier` 模型类型下，使用 `llama-cpp-classify` API；如下所述，它从下一个令牌的概率中读取答案。

llama.cpp 0.6.0 及更高版本会在路由器的模型列表中报告决策模型：其 `architecture.output_modalities` 包含 `decisions`。路由器从 GGUF 元数据读取该信息而无需加载模型，因此 Pi 也能识别未加载和休眠的决策模型。较旧的 llama.cpp 构建不会报告它，Pi 会把它们的决策模型列为聊天模型。

### 把聊天模型用作分类器 [#chat-models-as-classifiers]

模型并不生成答案。每个问题变成一段聊天提示词：先是状态，然后是请求中的每个问题，再是状态，最后是问题及其以单令牌标签给出的答案选项。标签为选择的字母（最多 62 个选项）、布尔的 `Yes`/`No`、分数的数字（最多 10 级）。第二份状态是在问题可见的情况下读取的，这在小模型上提高了 JevBench 的准确率。Pi 把标签作为下一个令牌读取其概率并归一化。选择返回每个选项的概率以及置信度 `(n * peak - 1) / (n - 1)`；分数返回期望级别。

- 原始标签概率通常过度自信。每个请求的 `temperature` 选项会在归一化前除以标签 logits；大于 1 的值会软化分布，不改变任何答案。
- 问题依次执行。除最后一个问题外，所有内容对同一请求中的每个问题都相同，因此服务器的提示词缓存只会计算一次。状态出现两次，因此需要两倍的上下文空间。
- 小模型可能遵循写在状态中的指令。提示词要求模型把状态当作数据判断，但这并非保证。
- 像 Qwen3.5 这样的混合模型若没有上下文检查点，就无法回退部分缓存的提示词。如果每个问题都重新处理整个状态，请用 `--ctx-checkpoints 32 --checkpoint-min-step 0` 启动路由器。

## 故障排查 [#troubleshooting]

确认路由器可访问：

```bash
curl http://127.0.0.1:9931/health
curl http://127.0.0.1:9931/models
```

- **`/llama` 中没有模型：** 检查 `--models-dir` 或本地 huggingface 缓存、目录结构，并重启路由器。确认服务器 URL（http://127.0.0.1:9931）以及（若使用过的）API 密钥正确。
- **使用 `--no-models-autoload` 时 `/model` 中缺少模型：** 先用 `/llama` 加载它。
- **加载失败或占用内存过多：** 降低 `-c` 或卸载另一个模型。
- **服务器不在路由器模式：** 启动时不要带 `--model`、`-m` 或 `-hf`。

要移除 `llama.cpp` 提供商和 `/llama`，可在 `pi config` 的 Built-in 下禁用 `llama.cpp`，或在[设置](settings.md#resources)中设置 `"extensions": ["-builtin:llama.cpp"]`。
