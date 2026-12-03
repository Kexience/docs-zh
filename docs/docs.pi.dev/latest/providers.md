---
source_url: https://docs.pi.dev/latest/providers
source_hash: sha256:078ce3e4de8b1e2295decdceef9a5ac39c36ed09f1fc52d02340f40e9b9c8b66
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 提供商 [#providers]

大多数托管提供商支持以下认证方法之一或两者：

- 通过浏览器或由 OAuth 支持的设备流程登录。
- 提供 API 密钥。

使用 `/login [provider]` 查看某个提供商支持的方法。Amazon Bedrock 和 Google Vertex AI 还可以使用环境中的云凭据。

要使用你已付费的方案，见[订阅](subscriptions.md)。

## 交互式认证 [#authenticate-interactively]

运行 `/login` 并选择提供商。Pi 会引导你完成其 OAuth 或 API 密钥流程，并把得到的凭据保存在 [`auth.json`](configuration.md#agent-directory)。

在远程或无头机器上，OAuth 回调可能无法到达本地进程。出现提示时，请把最终重定向 URL 或授权码粘贴回 Pi。

运行 `/logout` 并选择提供商可移除其存储的凭据。这不会取消环境变量、移除 `models.json` 中的认证，也不会在提供商处吊销凭据。

`auth.json` 可能包含 API 密钥和 OAuth 令牌。请妥善保管，不要提交到版本库。

## 从环境变量使用 API 密钥 [#use-an-api-key-from-the-environment]

环境变量在 CI 以及任何 Pi 不应存储密钥的地方都很有用。在启动 Pi 之前设置变量：

```bash
export ANTHROPIC_API_KEY=sk-ant-...
pi
```

本表涵盖只有单一主 API 密钥变量的提供商。需要额外配置或支持环境凭据的提供商见[提供商专用配置](#provider-specific-config)。

| 提供商 | 环境变量 |
|---|---|
| Anthropic | `ANTHROPIC_API_KEY` |
| Ant Ling | `ANT_LING_API_KEY` |
| OpenAI | `OPENAI_API_KEY` |
| DeepSeek | `DEEPSEEK_API_KEY` |
| NVIDIA NIM | `NVIDIA_API_KEY` |
| Google Gemini | `GEMINI_API_KEY` |
| GitHub Copilot | `COPILOT_GITHUB_TOKEN` |
| Mistral | `MISTRAL_API_KEY` |
| Groq | `GROQ_API_KEY` |
| Cerebras | `CEREBRAS_API_KEY` |
| xAI | `XAI_API_KEY` |
| OpenRouter | `OPENROUTER_API_KEY` |
| Vercel AI Gateway | `AI_GATEWAY_API_KEY` |
| ZAI Coding Plan（全球） | `ZAI_API_KEY` |
| ZAI Coding Plan（中国） | `ZAI_CODING_CN_API_KEY` |
| OpenCode Zen 与 Go | `OPENCODE_API_KEY` |
| Radius | `RADIUS_API_KEY` |
| TypeSafe（[决策模型](models.md#use-decision-models)） | `TYPESAFE_API_KEY` |
| Hugging Face | `HF_TOKEN` |
| Fireworks | `FIREWORKS_API_KEY` |
| Together AI | `TOGETHER_API_KEY` |
| Baseten | `BASETEN_API_KEY` |
| Kimi For Coding | `KIMI_API_KEY` |
| Meta | `META_API_KEY` |
| MiniMax | `MINIMAX_API_KEY` |
| MiniMax（中国） | `MINIMAX_CN_API_KEY` |
| Moonshot AI（全球与中国） | `MOONSHOT_API_KEY` |
| Qwen 令牌方案团队版 | `QWEN_TOKEN_PLAN_TEAM_API_KEY` |
| Qwen 令牌方案团队版（中国） | `QWEN_TOKEN_PLAN_TEAM_CN_API_KEY` |
| Qwen 令牌方案个人版 | `QWEN_TOKEN_PLAN_INDIVIDUAL_API_KEY` |
| Qwen 令牌方案个人版（中国） | `QWEN_TOKEN_PLAN_INDIVIDUAL_CN_API_KEY` |
| 小米 MiMo | `XIAOMI_API_KEY` |
| 小米 MiMo 令牌方案（中国） | `XIAOMI_TOKEN_PLAN_CN_API_KEY` |
| 小米 MiMo 令牌方案（阿姆斯特丹） | `XIAOMI_TOKEN_PLAN_AMS_API_KEY` |
| 小米 MiMo 令牌方案（新加坡） | `XIAOMI_TOKEN_PLAN_SGP_API_KEY` |

Anthropic 还把 `ANTHROPIC_OAUTH_TOKEN` 识别为 API 凭据，把 `ANTHROPIC_AUTH_TOKEN` 识别为 bearer 认证。

在未设置密钥或令牌时，若设置了 `ANTHROPIC_FEDERATION_RULE_ID`、`ANTHROPIC_ORGANIZATION_ID` 和 `ANTHROPIC_IDENTITY_TOKEN_FILE`，Anthropic 会使用工作负载身份联合：Anthropic SDK 用身份令牌换取短期访问令牌并自行刷新（会重新读取身份令牌文件，因此长会话请保持该文件不过期）。设置时，`ANTHROPIC_SERVICE_ACCOUNT_ID` 和 `ANTHROPIC_WORKSPACE_ID` 会一并传入。

## 从命令加载 API 密钥 [#load-an-api-key-from-a-command]

要在不把解析后的密钥写入磁盘的情况下使用密钥管理器，可把 `auth.json` 中提供商的 `key` 设为以 `!` 开头的命令：

```json
{
  "anthropic": {
    "type": "api_key",
    "key": "!security find-generic-password -ws 'anthropic'"
  }
}
```

Pi 在首次需要密钥时运行命令，并在进程生命周期内缓存其标准输出。输出为空、超时或非零退出会令密钥无法解析：`/login` 会把该提供商显示为 `stored key did not resolve`。要重试（例如登录密钥管理器之后），请在 `/login` 中再次输入相同的 `!command`，或重启 Pi。

## 提供商专用配置 [#provider-specific-config]

以下提供商需要额外设置、额外配置，或可使用其平台提供的凭据。

已存储的 API 密钥凭据可以包含 `env` 对象。其值对该提供商优先于进程环境：

```json
{
  "cloudflare-workers-ai": {
    "type": "api_key",
    "key": "...",
    "env": {
      "CLOUDFLARE_ACCOUNT_ID": "account-id"
    }
  }
}
```

### Radius [#radius]

Radius 是 Earendil Works（Pi 的构建者）为 Pi 打造的服务。它提供可定制的 AI 网关，内置组织级控制和分析，以及用于分享你用 Pi 创作的产物的功能。

开始使用时，在 Pi 中运行 `/login radius`。这会把 Radius 添加为提供商，其模型会像其他提供商的模型一样出现在 `/model`。

Radius 还提供 MCP 服务器，因此 Pi 可以为你管理 Radius。

Radius 目前处于早期 alpha，演进很快。更多信息见 [radius.earendil.com](https://radius.earendil.com)。

Radius 认证使用其网关目录，并缓存刷新后的模型元数据以便之后离线启动。在 `models.json` 中配置的自定义 Radius 网关使用自己的目录，而不继承公共的 `radius.pi.dev` 目录。

### OpenRouter [#openrouter]

用 `/login openrouter` 或 `OPENROUTER_API_KEY` 认证。

使用密钥时，Pi 只列出该密钥可用的 OpenRouter 聊天模型，并附带该密钥的上下文大小、最大输出和价格。这些信息来自 OpenRouter 的 `/models/user` 端点，反映了 OpenRouter 中设置的保护规则和提供商限制。图像模型和决策模型不会被过滤。

Pi 在交互模式下于启动时、打开 `/model` 时、`/login` 之后以及 `pi update --models` 时在后台刷新列表。最后一次列表会被保存，并在离线、`pi -p` 和 RPC 模式中使用。在 `/login` 之外切换密钥后，前一个密钥的列表会保留到下次刷新。

区域端点会把模型过滤到其区域。要使用它们，请在 [`models.json`](models.md#configure-a-compatible-endpoint) 中设置基础 URL：

```json
{
  "providers": {
    "openrouter": { "baseUrl": "https://us.openrouter.ai/api/v1" }
  }
}
```

如果该基础 URL 在 `/models/user` 处拒绝该密钥，或没有该端点（例如把代理配置为 OpenRouter 基础 URL），Pi 会列出所有 OpenRouter 模型。

### Azure OpenAI [#azure-openai]

提供商 ID 为 `azure`（原为 `azure-openai-responses`）。可在 `auth.json`、`models.json` 和 `settings.json` 中作为键使用，也可用于模型引用，如 `--model azure/gpt-5.4`。

`azure` 提供商通过 Responses API 提供 OpenAI 模型，通过 Chat Completions 提供 Microsoft Foundry 模型，例如 `azure/deepseek-v4-pro`。

设置 API 密钥，以及基础 URL 或资源名：

```bash
export AZURE_OPENAI_API_KEY=...
export AZURE_OPENAI_BASE_URL=https://your-resource.ai.azure.com
# Or:
export AZURE_OPENAI_RESOURCE_NAME=your-resource
```

`ai.azure.com`、`cognitiveservices.azure.com` 和 `openai.azure.com` 下的资源根 URL 会被规范化为 OpenAI API 路径。

Pi 把模型 ID 作为部署名发送。如果部署名不同，请用 `AZURE_OPENAI_DEPLOYMENT_NAME_MAP` 映射：

```bash
export AZURE_OPENAI_DEPLOYMENT_NAME_MAP=gpt-5.4=my-gpt-deployment,deepseek-v4-pro=my-deepseek
```

`AZURE_OPENAI_API_VERSION` 覆盖 OpenAI 模型的 API 版本（默认 `v1`）。

要使用 Pi 未包含的 Foundry 模型，请在 [`models.json`](models.md#configure-a-compatible-endpoint) 的 `azure` 下添加它，并使用 `api: "openai-completions"`。自定义模型需要 `baseUrl`；设置时 `AZURE_OPENAI_BASE_URL` 和 `AZURE_OPENAI_RESOURCE_NAME` 优先于它：

```json
{
  "providers": {
    "azure": {
      "baseUrl": "https://your-resource.services.ai.azure.com",
      "models": [
        { "id": "your-deployment", "api": "openai-completions" }
      ]
    }
  }
}
```

### Amazon Bedrock [#amazon-bedrock]

Bedrock 可以使用 bearer 令牌或环境中的 AWS 凭据来源：

```bash
# Named profile
export AWS_PROFILE=your-profile

# IAM keys
export AWS_ACCESS_KEY_ID=AKIA...
export AWS_SECRET_ACCESS_KEY=...
# Required for temporary credentials
export AWS_SESSION_TOKEN=...

# Bedrock bearer token
export AWS_BEARER_TOKEN_BEDROCK=...

# Region, when not supplied by the profile or AWS SDK configuration
export AWS_REGION=us-west-2
# AWS_DEFAULT_REGION is also supported
```

Pi 还通过标准的 `AWS_CONTAINER_CREDENTIALS_*` 和 `AWS_WEB_IDENTITY_TOKEN_FILE` 变量支持 ECS 任务凭据和 IRSA。

### Cloudflare AI Gateway [#cloudflare-ai-gateway]

该网关需要令牌、账号 ID 和网关 ID：

```bash
export CLOUDFLARE_API_KEY=...
export CLOUDFLARE_ACCOUNT_ID=...
export CLOUDFLARE_GATEWAY_ID=...
```

账号 ID 和网关 ID 可来自进程环境或 `auth.json` 中凭据的 `env` 对象。

`CLOUDFLARE_API_KEY` 用于 Pi 向网关认证。上游访问可以使用 Cloudflare 统一计费、存储在网关中的凭据，或在 `models.json` 中为该提供商配置的 `Authorization` 头。

### Cloudflare Workers AI [#cloudflare-workers-ai]

Workers AI 需要令牌和账号 ID：

```bash
export CLOUDFLARE_API_KEY=...
export CLOUDFLARE_ACCOUNT_ID=...
```

账号 ID 也可以保存在凭据的 `env` 对象中。

### Google Vertex AI [#google-vertex-ai]

使用 Google Cloud API 密钥：

```bash
export GOOGLE_CLOUD_API_KEY=...
```

要使用应用默认凭据，请配置项目和位置：

```bash
export GOOGLE_CLOUD_PROJECT=your-project
# GCLOUD_PROJECT is also supported
export GOOGLE_CLOUD_LOCATION=us-central1
```

然后认证：

```bash
gcloud auth application-default login
```

若要改用服务账号密钥文件，请设置 `GOOGLE_APPLICATION_CREDENTIALS` 并同时配置项目和位置。
