---
source_url: https://omp.sh/docs/providers
source_hash: sha256:77703cb18bbd0b7aebb7c62b2bb66352ace7e5e13fbd8ae2ff58957e0bae38a4
translated_at: 2026-12-03T10:41:24+08:00
translation_version: 1
---

# Provider

> 连接账号、API key、本地引擎或自定义端点，让 omp 能在上面运行模型。

**provider** 是提供请求服务的账号或后端，例如 `anthropic`、`openai-codex` 或 `ollama`。**模型**以 `provider/model-id` 的形式选择，例如 `anthropic/claude-opus-5-5`。

对多数人来说，连接 provider 最快的方式是在会话里：

1. 启动 `omp`。
2. 运行 `/model`。
3. 选择一个标记为 **not configured** 的 provider，若它有登录流程，按 `Enter` 启动。
4. 登录完成后挑一个模型。

你也可以先在自己的 shell 里登录，再启动会话：

```sh
omp login
omp models
```

## 选择适合的接入方式

| 接入方式 | 最适合 | 第一步 |
|---|---|---|
| OAuth 或编程订阅 | ChatGPT Plus/Pro、Claude Pro/Max、Google AI Ultra、GitHub Copilot、Kiro、Kimi Code 等套餐 | 运行 `/login`（或 `/login <provider>`），使用套餐的 provider ID，而不是 API provider ID |
| API key | 按量计费的 API、CI、非交互式 shell | 导出该 provider 的环境变量，或在支持引导式输入 key 时运行 `/login <provider>` |
| 本地引擎 | 用 Ollama、llama.cpp、LM Studio 或 Apple Foundation Models 做私有或离线推理 | 启动引擎；omp 无需登录即可自动发现 |
| 自定义端点 | 团队网关、自托管 API 和未内置的 provider | 把端点加入 `~/.omp/agent/models.yml` |

账号订阅和开发者 API 常常是不同产品，provider ID 也不同。Google、OpenAI 和 Anthropic 各自在下面有专门一节。

## Google

Google 有四种接入方式。每种有自己的 provider ID，因此模型的 `provider` 前缀决定由哪条路服务它。

| 接入方式 | Provider ID | 设置 | 默认模型 |
|---|---|---|---|
| Google AI Ultra 套餐 | `google-ai-ultra` | `/login google-ai-ultra` | `gemini-4-neon` |
| Gemini API key | `google` | `GEMINI_API_KEY`，或 `/login google` | `gemini-4-neon` |
| Antigravity CLI | `antigravity-cli` | `/login antigravity-cli` | `gemini-4-carbon` |
| Vertex AI | `google-vertex` | Google Cloud 凭据、项目和位置 | `gemini-4-neon` |

在 `/login` 里，套餐和 API key 共用同一个条目：**Google (Google AI Ultra plan or Gemini API key)**。

### Google AI Ultra 套餐

用你的 Google 账号登录，在你的 Google AI Ultra 套餐上运行 Gemini。请求按该套餐每日的逐模型限额计算，而不是按 token 计费，模型浏览器会把该套餐包含的模型标记为 **included**。你登录所用的账号需要有生效的 Google AI Ultra 订阅。

**登录**

1. 运行 `/login`，选择 **Google (Google AI Ultra plan or Gemini API key)**，然后选 **Sign in with Google (AI Ultra)**。`/login google-ai-ultra` 可直接到达；在 shell 里运行 `omp login google-ai-ultra`。
2. 在浏览器里挑选拥有该套餐的 Google 账号并批准访问。如果 Google 单独列出权限，保持勾选 Gemini 那项：没有它你仍处于登录状态，但套餐是关闭的。
3. omp 最多等待 10 分钟，给你时间在 Google 那边升级套餐。登录成功后，它会提示请求遵循 Gemini API Unpaid Services Terms。
4. 用 `/model google-ai-ultra/gemini-4-neon` 选择套餐模型，或以 `omp --model google-ai-ultra/gemini-4-neon` 启动。

登录后，omp 把该账号列为 **Google AI Ultra plan**，并在套餐模型服务会话期间显示 **Using your Google AI Ultra plan**。

**模型**

| 模型 | 选择器 | 思考级别 | 默认级别 |
|---|---|---|---|
| Gemini 4 Neon | `google-ai-ultra/gemini-4-neon` | `low`、`medium`、`high`、`xhigh` | `high` |
| Gemini 4 Hydrogen | `google-ai-ultra/gemini-4-hydrogen` | `low`、`medium`、`high`、`xhigh` | `high` |
| Gemini 4 Carbon | `google-ai-ultra/gemini-4-carbon` | `low`、`medium`、`high` | `medium` |
| Gemini 3.5 Flash-Lite | `google-ai-ultra/gemini-3.5-flash-lite` | `minimal`、`low`、`medium`、`high` | `low` |

每个模型都接受文本和图片，上下文窗口 1,048,576 token，输出最多 65,536 token。Flash-Lite 无法关闭思考。该套餐只提供这四个模型；其他模型请用 Gemini API key。

当没有更早的 `smol` 默认值时，后台工作跑在套餐的 Flash-Lite 上，把 Gemini 4 的额度留给你的主会话。

**每日限额**

每个模型有各自的每日配额。某个用尽时，omp 会说：

> You've reached today's per-user quota limit for `<model>`; it resets in `<time>`.

换用另一个套餐模型（配额各自独立）；登录另一个拥有该套餐的 Google 账号，omp 会在它们之间轮换；改用 Gemini API key；或者等重置。Google 不公布该套餐的用量数字，因此 `/usage` 对它无可显示。

**套餐与 API key 并用**

`google-ai-ultra/*` 模型走套餐，`google/*` 模型走你的 API key。omp 绝不会自行把套餐请求转到你的 key 上。若想允许这样做，添加[重试兜底链](roles.md#配置重试兜底链)：

```yaml
retry:
  fallbackChains:
    "google-ai-ultra/*":
      - google/*
```

**从另一台电脑登录**

Google 会把浏览器重定向回运行浏览器那台电脑上的 `127.0.0.1`。当 omp 跑在别处（例如通过 SSH）时，那个页面打不开，这是正常的。复制该页面的完整地址，粘贴到提示 **Paste the address from your browser (or the code it shows)** 处。提示也接受只粘贴 code。

Google 会把每次登录绑定到登录那台电脑上创建的密钥。因此登录信息留在那台电脑的 `agent.db` 里，即使用 auth broker 也是如此，复制过来的登录不可用。请在每台电脑上分别登录。

**保持登录**

当 Google 结束某个登录时，omp 会登出该账号并要求你重新登录：

> Sign in with Google (AI Ultra) account `<email>` was signed out automatically. Run /login to sign in again.

**登出或断开连接**

运行 `/logout google-ai-ultra` 并选择账号：

- **Sign out on this device**（`Enter`）只从本机移除登录。
- **Disconnect Google Account**（`F5`）还会在所有设备上撤销 omp 在 Google 的访问权限。
- **Google Account Connections**（`F6`）打开 Google 的页面，你也可以在那里移除 omp。

如果 Google 当时无法撤销访问，omp 仍会移除登录，并指给你 Google Account Connections。

**错误**

| omp 提示 | 怎么办 |
|---|---|
| Using your Google AI Ultra plan in omp requires an active Google AI Ultra subscription. | 确认你用了正确的账号登录，通过 omp 给出的链接升级，或改用 Gemini API key。 |
| Your Google AI Ultra plan is off for this Google account | 登录时拒绝了 Gemini 权限，或在 Google Account Connections 里被移除了。运行 `/login google-ai-ultra` 并批准。 |
| Model `<model>` is not supported for per-user quota requests | 该套餐对这个模型没有每日额度。换一个套餐模型或改用 Gemini API key。 |
| Google has turned off Gemini access for this sign-in right now | 重新登录也没用。稍后再试，或改用 Gemini API key。 |

**隐私**

登录信息留在你的电脑上，密封在 `agent.db` 里，有 OS 钥匙串密钥时用它加密，omp 把套餐请求直接发给 Google。套餐请求遵循 Google 的 [Gemini API Unpaid Services Terms](https://ai.google.dev/gemini-api/terms#unpaid-services)；付费服务的数据条款请用 Gemini API key。[隐私政策](https://stencil.so/legal/privacy)说明了 omp 如何处理 Google 用户数据。

### Gemini API key

1. 在 [Google AI Studio](https://aistudio.google.com/apikey) 创建 key。
2. 导出 `GEMINI_API_KEY`，或运行 `/login`，选择 **Google (Google AI Ultra plan or Gemini API key)**，然后选 **Gemini API key** 并粘贴 key。`/login google` 可直接到达。
3. 用 `omp models google` 检查这条路线。

omp 保存粘贴的 key 时不做测试请求，所以打错的 key 会在第一次请求时暴露。有 key 时，omp 会拉取 Google 当前的模型列表，因此新的 Gemini 模型无需更新 omp 就会出现。

### Antigravity CLI

`antigravity-cli` 通过 Agent Client Protocol 用你的 Antigravity 登录运行 Google 的 Antigravity CLI（`agy`），从而提供你的 Antigravity 账号可用的 Gemini、Claude 和 GPT-OSS 模型。用 `omp models antigravity-cli` 列出它们。

- `/login antigravity-cli` 会先显示关于 Google 对第三方智能体指引的提示。接受它，用 Google 登录，然后粘贴 code 或回调 URL。
- omp 从 Google 下载 `agy` 并保持它更新；设置 `PI_AGY_PATH` 可使用你自己的二进制。`PATH` 上必须有 `nc`（netcat）。
- omp 保持自己的 `agy` 登录，与你的 Antigravity 安装所用登录分开。

### Vertex AI

`google-vertex` 计费到你的 Google Cloud 项目。它需要凭据、项目和位置：

- 凭据：`GOOGLE_APPLICATION_CREDENTIALS`、`gcloud auth application-default login`，或 GCE / Cloud Run 服务账号。`GOOGLE_CLOUD_API_KEY` 可替代这三者。
- 项目：`GOOGLE_CLOUD_PROJECT`。位置：`GOOGLE_CLOUD_LOCATION`。

目录可能在凭据生效之前就列出 Vertex 模型，所以用 `omp models google-vertex` 验证。Vertex 也提供 Claude 模型。所有可接受的变量名见[环境变量](env.md)。

## OpenAI

| 接入方式 | Provider ID | 设置 | 默认模型 |
|---|---|---|---|
| ChatGPT 订阅 | `openai-codex` | `/login openai-codex` | `gpt-5.5` |
| ChatGPT，无头登录 | `openai-codex-device`，存储为 `openai-codex` | `/login openai-codex-device` | `gpt-5.5` |
| API key | `openai` | `OPENAI_API_KEY` | `gpt-5.5` |
| Azure OpenAI | `azure` | `AZURE_OPENAI_API_KEY` 加一个端点 | `gpt-5.5` |

### ChatGPT 订阅

1. 运行 `/login` 并选择 **ChatGPT Plus/Pro (Codex Subscription)**，或运行 `/login openai-codex`。
2. 在浏览器里登录并选择工作区。
3. 浏览器会回到 `localhost:1455`。OpenAI 只接受这个地址，所以该端口必须空闲；若被占用，omp 会在打开浏览器之前停下。

在远程机器上，或浏览器回调失败时，用设备登录：选择 **ChatGPT Plus/Pro (Codex, headless/device)**，或运行 `/login openai-codex-device`，打开 `https://auth.openai.com/codex/device`，输入 omp 显示的 code。它存储的是同一个 `openai-codex` 账号。

有些模型需要付费套餐（不是 Free 或 Go），`-spark` 模型需要 Pro。有多个账号时，omp 会把每个模型发给套餐允许它的账号。

**多个工作区。** 每个 ChatGPT 工作区都是一个独立账号。再运行一次 `/login openai-codex` 并挑另一个工作区；某个账号到达限额时 omp 会轮换到下一个。Spark 模型有独立的计量表，用完不会挡住其他模型。

**用量与限额**

- 达到套餐限额时，omp 会说：**You have hit your ChatGPT usage limit (plus plan). Try again in ~N min.**
- `/usage` 和 `omp usage` 显示 5 小时与每周窗口、Spark 计量表，以及你的工作区设有支出上限时的上限。
- `omp usage reset` 列出每个账号已保存的限流重置；`omp usage reset codex/<id>` 消耗一次。
- `/fast` 和 `/ultrafast` 在模型提供时请求 OpenAI 更快的服务层级；它们会更快消耗你的套餐额度。如果服务该轮的账号拒绝该层级，omp 会用标准速度重试该轮。

`/logout openai-codex` 从本机移除登录。

### API key

导出 `OPENAI_API_KEY`；`openai` 没有 `/login` 条目。`OPENAI_BASE_URL` 覆盖 base URL。

### Azure OpenAI

设置 `AZURE_OPENAI_API_KEY` 和一个端点：

- `AZURE_OPENAI_BASE_URL`，或 `AZURE_OPENAI_RESOURCE_NAME`，后者会拼出 `https://<resource>.openai.azure.com/openai/v1`。
- `AZURE_OPENAI_DEPLOYMENT_NAME_MAP`，例如 `gpt-5.5=my-deployment`，用于部署名与模型 ID 不同的情况。
- 需要 `v1` 以外的版本时用 `AZURE_OPENAI_API_VERSION`。

没有端点时，omp 会以 **Azure OpenAI base URL is required.** 停下。用 `omp models azure` 检查这条路线。

## Anthropic

| 接入方式 | Provider ID | 设置 |
|---|---|---|
| Claude 订阅 | `anthropic` | `/login anthropic` |
| Claude 订阅，1 年 token | `anthropic-long-lived`，存储为 `anthropic` | `/login anthropic-long-lived` |
| API key | `anthropic` | `ANTHROPIC_API_KEY` |
| Microsoft Foundry | `anthropic` | `CLAUDE_CODE_USE_FOUNDRY=1`、`ANTHROPIC_FOUNDRY_API_KEY` 和 `FOUNDRY_BASE_URL` |
| Amazon Bedrock | `amazon-bedrock` | AWS 凭据和区域 |
| Vertex AI | `google-vertex` | Google Cloud 凭据，见 Google 一节 |

`anthropic` 上的默认模型是 `claude-opus-5-5`。

### Claude 订阅

使用 Claude Pro、Max、Team 或 Enterprise 套餐。

1. 运行 `/login` 并选择 **Anthropic (Claude Pro/Max)**，或运行 `/login anthropic`。
2. 在浏览器里批准访问。如果你属于多个组织，在同意页上挑一个。
3. 如果浏览器无法访问本机，在 omp 询问时粘贴最终重定向 URL 或授权码。

浏览器会回到本机的 54545 端口；`PI_ANTHROPIC_OAUTH_CALLBACK_PORT` 可以改。

**保持登录。** Anthropic 会在登录 30 天后结束订阅登录，刷新不会延长。`omp usage` 会在最后 7 天给出警告；之后再运行 `/login anthropic`。想要持续一年的登录，改选 **Anthropic (Claude Pro/Max, 1-year token)**。它从不刷新，也不能通过 Anthropic 的 Files API 上传文件。两种登录互相替换。

**多个账号。** 每个组织是独立账号，因此同一邮箱上的 Team 席位和个人 Max 套餐算两个。再运行一次 `/login anthropic` 并选另一个组织。omp 会按剩余额度在账号间分摊工作，`/logout` 会连同组织名列出每一个。

**用量与限额**

- `/usage` 和 `omp usage` 显示你的套餐（例如 Max 20x），含 5 小时、每周、逐模型每周和额外用量计量表。
- `omp usage reset` 列出每个账号已保存的限流重置；`omp usage reset <provider>/<id>` 消耗一次。
- `/slow on` 在你订阅达到会话限额且 Anthropic 提供该能力时，让你以低优先级继续工作。每周限额仍然生效，响应可能在等待空闲容量时暂停。
- `/fast` 为受支持的 Claude 模型打开 Anthropic 的快速模式。它在 Bedrock 或 Vertex 上不适用。

`/logout anthropic` 从本机移除登录。

### API key

导出 `ANTHROPIC_API_KEY`。`/login anthropic` 只做订阅登录，没有 key 输入。`ANTHROPIC_OAUTH_TOKEN` 可以代替订阅 token，并优先于 API key。已存储的订阅登录优先于这两个变量，而钉在 `models.yml` 里的 key 优先于登录；见[凭据与密钥](secrets.md#哪个凭据优先)。

### Microsoft Foundry

设置 `CLAUDE_CODE_USE_FOUNDRY=1`，把 Foundry key 放进 `ANTHROPIC_FOUNDRY_API_KEY`，并让 `FOUNDRY_BASE_URL` 指向你的 Foundry 端点。使用双向 TLS 时，同时设置 `CLAUDE_CODE_CLIENT_CERT` 和 `CLAUDE_CODE_CLIENT_KEY`；`NODE_EXTRA_CA_CERTS` 可添加 CA。见[环境变量](env.md)。

## 连接其他 provider

### 用 OAuth 或编程套餐登录

在会话里运行 `/login` 浏览所有支持登录的 provider。有多个套餐或区域的厂商共用一个菜单条目（例如 **Kimi** 下包含 Kimi Code Global、Kimi Code China 和 Moonshot API）。也可以直接跳到某个 provider：

```text
/login kiro
```

在 shell 里运行 `omp login`（或 `omp login <provider>`）。如果浏览器回调无法到达远程主机，omp 会提示你以 `/login <value>` 形式粘贴最终重定向 URL 或 code。再运行一次 `/login <provider>` 可添加更多账号或工作区；omp 会自动在它们之间轮换。

登录后验证并选择模型：

```sh
omp models kiro
omp --model kiro/auto
```

用 `/logout` 或 `/logout <provider>` 移除已保存的凭据。

### 使用 API key

在启动 omp 前导出该 provider 的 key：

```sh
OPENROUTER_API_KEY=sk-or-... omp --model openrouter/openai/gpt-5.5
```

许多基于 key 的 provider 也出现在 `/login` 里，提供引导式 key 输入与校验。为了不改动 shell 启动文件，可以把 key 放进 `.env` 文件（`<project>/.env`、`~/.omp/agent/.env`、`~/.omp/.env` 或 `~/.env`）。绝不要提交带密钥的 `.env` 文件。

当你为同一个 provider 有多个凭据时（例如既有 `/login` 会话又有环境变量），omp 遵循固定的优先顺序。完整的优先规则、`.env` 加载顺序和凭据存储见[凭据与密钥](secrets.md#哪个凭据优先)。

### 使用本地引擎

omp 无需登录或配置文件就会自动探测这些本地运行时：

| Provider ID | 默认端点 | 覆盖方式 | 说明 |
|---|---|---|---|
| `ollama` | `http://127.0.0.1:11434` | `OLLAMA_BASE_URL`，其次 `OLLAMA_HOST` | 默认无需 key |
| `llama.cpp` | `http://127.0.0.1:8080` | `LLAMA_CPP_BASE_URL` | 除非服务器要求认证，否则无需 key |
| `lm-studio` | `http://127.0.0.1:1234/v1` | `LM_STUDIO_BASE_URL` | 默认无需 key |
| `apple` | macOS arm64 上进程内 | — | 启用 Apple Intelligence 时提供 `apple/on-device`；用 `--model apple/on-device` 或 `/model` 选择启用 |

先启动本地引擎并加载模型，然后查看 omp 发现了什么：

```sh
omp models ollama
omp --model ollama/<model-id>
```

`vllm` 也是内置的；如果你的服务器不能作为无需认证的本地端点暴露，请配置或认证它。在 `models.yml` 里添加同 ID 的 provider 会替换自动发现。

### 添加自定义端点

把 OpenAI 兼容、Anthropic 兼容或自托管端点加入 `~/.omp/agent/models.yml`：

```yaml
providers:
  my-gateway:
    baseUrl: https://gateway.example.com/v1
    api: openai-completions
    apiKey: MY_GATEWAY_API_KEY
    models:
      - id: fast-chat
        name: Fast Chat
        contextWindow: 128000
        maxTokens: 8192
```

`apiKey` 先按该名称读取环境变量，取不到则当作字面文本；前缀 `!` 会执行 shell 命令。无需 key 的端点用 `auth: none`。传输协议、动态发现、请求头和模型覆盖见[自定义与本地模型](custom-models.md)。

## 隐藏或限制 provider

把 provider ID 列进 `~/.omp/agent/config.yml` 或 `<project>/.omp/config.yml` 的 `disabledProviders`，即可隐藏这些 provider 的所有模型而不删除它们的凭据：

```yaml
disabledProviders:
  - ollama
  - path: ~/work/client-a
    providers:
      - openrouter
```

项目的 `disabledProviders` 数组会整体替换全局数组，而不是追加；如果你两处都要，请在项目文件里重复全局条目。

> **注意：** `disabledProviders` 与配置发现来源（`native`、`claude`、`codex`、`agents`、`opencode`）共用同一份 ID 列表。禁用 `claude` 会停止发现 `.claude/` 文件，而不是禁用 Anthropic 模型（`anthropic`）。

检查可用模型时常用：

```sh
omp models                 # all currently selectable models
omp models find sonnet     # search by provider, model ID, or name
omp models refresh         # force fresh online discovery
```

## 支持的 provider

登录后运行 `omp models` 查看你机器上的实时清单。所有内置模型 provider ID 分组如下：

| 类别 | Provider ID | 典型设置 |
|---|---|---|
| 主要 API | `anthropic`、`openai`、`google`、`deepseek`、`groq`、`mistral`、`openrouter`、`xai` | API key；`anthropic`、`google`、`mistral`、`openrouter`、`deepseek` 和 `xai` 也有 `/login` 流程 |
| 订阅与 OAuth | `openai-codex`、`google-ai-ultra`、`antigravity-cli`、`github-copilot`、`cursor`、`kiro`、`devin`、`factory-droid`、`cline-pass`、`commandcode`、`firepass`、`kimi-code-global`、`kimi-code`、`muse-code`、`ollama-cloud`、`qwen-portal`、`xai-oauth` | `/login <provider>`（部分也接受 API key；见下面注意事项） |
| 编程与 token 套餐 | `aiand`、`alibaba-coding-plan`、`alibaba-token-plan`、`minimax-code`、`minimax-code-cn`、`umans`、`xiaomi`、`xiaomi-token-plan-ams`、`xiaomi-token-plan-cn`、`xiaomi-token-plan-sgp`、`zai`、`zhipu-coding-plan` | `/login <provider>` 或该套餐的环境变量 |
| Git 托管助手 | `gitlab-duo`、`gitlab-duo-agent` | `/login <provider>` 或 `GITLAB_TOKEN` |
| 托管推理 API | `abliteration`、`aimlapi`、`arkanecloud`、`baseten`、`cerebras`、`charm-hyper`、`chutes`、`coralbricks`、`coreweave`、`deepinfra`、`fireworks`、`gmi-cloud`、`helmcode`、`huggingface`、`inception`、`meta`、`minimax`、`modal`、`modular`、`moonshot`、`nanogpt`、`novita`、`nvidia`、`otari`、`qianfan`、`refuseless`、`sakana`、`sambanova`、`scaleway`、`siliconflow`、`siliconflow-cn`、`singularityapi-dev`、`singularityapi-tech`、`snowflake`、`stepfun`、`synthetic`、`together`、`venice`、`verda`、`wafer-serverless`、`yolo-auto` | provider API key；多数也支持引导式 `/login <provider>` |
| 判定（judge）provider | `cloudflare-workers-ai`、`liquid`、`nace`、`typesafe` | `/login <provider>` 或 API key；把模型分配给 `judge` 角色 |
| 网关与聚合器 | `bifrost`、`cloudflare-ai-gateway`、`kilo`、`litellm`、`opencode-go`、`opencode-zen`、`vercel-ai-gateway`、`zenmux` | 网关 key 加上所需的 base URL 或账号/网关 ID |
| 云身份路线 | `amazon-bedrock`、`bedrock-mantle`、`azure`、`google-vertex` | 云凭据加上区域、项目或端点变量 |
| 本地与端上 | `apple`、`llama.cpp`、`lm-studio`、`ollama`、`vllm` | 启动本地运行时（或在 macOS arm64 上选择 `apple/on-device`） |

每个 provider 确切的环境变量名见[环境变量](env.md)。

## Provider 注意事项

| Provider 或类别 | 需要知道的事 |
|---|---|
| Kimi / Moonshot | 三条独立路线，key 也独立：`kimi-code-global`（Kimi Code 全球，`KIMI_CODE_GLOBAL_API_KEY` 或设备登录）、`kimi-code`（中国大陆，`KIMI_API_KEY` 或设备登录）和 `moonshot`（Moonshot API，`MOONSHOT_API_KEY`）。三者在 `/login` 里都出现在 **Kimi** 下。 |
| Kiro | `/login kiro` 支持 AWS IAM Identity Center（含 GovCloud）、AWS Builder ID、Google/GitHub 设备登录（可通过 SSH 使用）以及 `ksk_…` API key（`KIRO_API_KEY`）。如果 API key 无法自动解析到某个区域，设置 `KIRO_API_REGION`。模型按账号发现；默认选择器是 `kiro/auto`。 |
| Devin | `/login` 把浏览器登录（`devin`）、CLI 凭据（`devin-cli`）和 Windsurf Enterprise（`devin-windsurf`）归在一起。每个组织算独立账号。 |
| Mistral | `MISTRAL_API_KEY` 使用按量付费的控制台额度。`/login mistral` 走浏览器登录，并签发一个绑定你 Mistral Vibe Code 套餐配额的 key。 |
| xAI | `xai` 是付费 API key 路线（`XAI_API_KEY`）。`xai-oauth` 是 SuperGrok / X Premium+ 账号路线（`XAI_OAUTH_TOKEN` 或 `/login xai-oauth`）。 |
| GitHub Copilot | 使用 GitHub 的设备流。企业用户必须针对自己的 Enterprise 主机认证；omp 会把该主机与凭据一起存储。 |
| GitLab Duo | `gitlab-duo` 是非智能体路线；`gitlab-duo-agent` 是 Duo Agent 路线。两者都接受 `GITLAB_TOKEN`，但目录和请求路径不同。 |
| Z.AI / Zhipu | `/login zai` 校验全球编程套餐 key；`zai-coding-plan` 把签发的凭据存在 `zai` 下（`zai/<model>`）。`zhipu-coding-plan` 是国内编程套餐。标准 BigModel 账户余额 key（`https://open.bigmodel.cn/api/paas/v4`）请在 `models.yml` 里定义自定义 provider。 |
| SingularityAPI | `singularityapi-dev` 是按量付费网关（`SINGULARITYAPI_DEV_API_KEY`）。`singularityapi-tech` 是预留的 DeepSeek 通道网关（`SINGULARITYAPI_TECH_API_KEY`），没有生效的预留槽位时返回 `403`。两边的 key 不可互换。 |
| Amazon Bedrock | `amazon-bedrock` 使用 AWS 凭据链和区域（或 `AWS_BEARER_TOKEN_BEDROCK`）。`bedrock-mantle` 是独立路线，接受 `AWS_BEARER_TOKEN_BEDROCK` 或 SigV4 凭据。 |
| Snowflake | `/login snowflake` 用你的账号标识走浏览器 OAuth。用环境变量认证时，同时设置 `SNOWFLAKE_PAT` 和 `SNOWFLAKE_ACCOUNT`。 |
| Cloudflare | `cloudflare-ai-gateway` 需要网关 token、`CLOUDFLARE_ACCOUNT_ID` 和 `CLOUDFLARE_GATEWAY_ID`（`/login cloudflare-ai-gateway` 会存下这三者）。`cloudflare-workers-ai` 提供 Clef `judge` 模型，需要 `CLOUDFLARE_API_TOKEN` 加 `CLOUDFLARE_ACCOUNT_ID`。 |
| Factory Droid | 只支持设备码登录（`/login factory-droid`）；没有环境变量 API key。 |
| ClinePass 与 Command Code | `/login cline-pass`（`CLINE_API_KEY`）发现免费与订阅模型，并在 `/usage` 里报告配额窗口。`/login commandcode`（`COMMAND_CODE_API_KEY`）自动把 Claude、GPT 等模型路由到对应的传输端点。 |
| 本地引擎 | 如果同一 provider ID 已在 `models.yml` 里配置，或被列在 `disabledProviders` 里，就会跳过自动发现。`apple/on-device` 从不被自动选中，因为它的上下文窗口小于完整的默认提示词。 |

## 故障排查

| 症状 | 解决方式 |
|---|---|
| provider 被锁定或在 `omp models` 里缺失 | 在 `/login` 里核对凭据，并检查 `omp config get disabledProviders`。被禁用的 provider 即使认证有效也会隐藏。 |
| 登录成功但模型缺失或过期 | 运行 `omp models refresh`，然后运行 `omp models <provider>`。动态目录因套餐、工作区和区域而异。 |
| 使用了错误的 key 或账号 | 检查[凭据优先级](secrets.md#哪个凭据优先)：`models.yml` 里的 key 或已保存的 `/login` 账号优先于环境变量。用 `/logout <provider>` 移除已存账号。 |
| `Kiro API key did not resolve to one region` | 导出 `KIRO_API_REGION`（例如 `us-east-1`），然后运行 `/login kiro` 并选 **API key**。 |
| 本地引擎没有返回模型 | 确认服务器在预期 URL 上监听（`OLLAMA_BASE_URL`、`LLAMA_CPP_BASE_URL` 或 `LM_STUDIO_BASE_URL`），至少加载一个模型，然后运行 `omp models refresh`。 |
| `models.yml` 里的自定义 provider 没有加载 | 运行 `omp models` 查看校验错误。带 `models` 的自定义 provider 需要 `baseUrl`、一个 `api` 值和 `apiKey`（或 `auth: none`）。 |

## 相关

- [模型与角色](roles.md)：把模型分配到角色、设置思考力度、保存预设并配置兜底链。
- [凭据与密钥](secrets.md)：凭据优先级、`.env` 加载、加密存储和 auth broker。
- [自定义与本地模型](custom-models.md)：配置 `models.yml` provider、传输 API 和本地引擎。
- [环境变量](env.md)：provider API key 与端点环境变量的完整列表。
