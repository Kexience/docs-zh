---
source_url: https://docs.pi.dev/latest/subscriptions
source_hash: sha256:91b3b81b9c12eabbc82734939d199463400ad6f312f2f5c4e1f38fa8a3e12bcb
translated_at: 2026-12-03T10:53:52+08:00
translation_version: 1
---

# 订阅 [#subscriptions]

多家 AI 提供商允许你用在已经付费的方案（plan）来使用 Pi，而不是通过其 API 按次付费。用量会计入方案的限制。

根据提供商不同，Pi 以两种方式之一连接到方案：

- 用你的账号登录：Pi 打开一个浏览器页面，或显示一个需要在提供商网站输入的代码。
- 使用方案的 API 密钥：你在提供商网站为该方案创建密钥并提供给 Pi。

[下表](#supported-subscriptions)显示每个方案使用哪种方式。

## 用你的账号登录 [#sign-in-with-your-account]

在 Pi 中运行 `/login`，选择 **Sign in with an account**，然后选择订阅。

Pi 会打开浏览器页面，或显示一个需要在提供商网站输入的代码。登录后，Pi 把凭据保存在 [`auth.json`](configuration.md#agent-directory) 中，并在提供商允许的情况下自行续期。然后用 `/model` 选择模型。每个订阅的模型都带有其提供商 ID 作为标签，例如 `[openai-codex]`。

在远程或无头机器上，可在任何有浏览器的机器上打开登录链接。如果浏览器之后无法访问 Pi，请把浏览器地址栏中的最终 URL（或它显示的代码）粘贴到 Pi 中。

要登出，运行 `/logout`。这只会从本机移除凭据，不会在提供商处取消访问；如需取消请在提供商的账号设置中操作。

## 使用方案的 API 密钥 [#use-the-plans-api-key]

在提供商网站为该方案创建 API 密钥。有些提供商为方案提供独立的密钥，与按次付费的密钥不同；请使用方案的密钥。

在 Pi 中运行 `/login`，选择 **Sign in with an API key**，选择方案，然后粘贴密钥。Pi 会把它保存在 [`auth.json`](configuration.md#agent-directory)。

## 支持的订阅 [#supported-subscriptions]

| 订阅 | 提供商 ID | 连接方式 |
|---|---|---|
| [ChatGPT 方案](#chatgpt-plan) | `openai`、`openai-codex` | 登录 |
| [GitHub Copilot](#github-copilot) | `github-copilot` | 登录 |
| [Kimi Code](#kimi-code) | `kimi-coding` | 登录或 API 密钥 |
| [Meta Muse](#meta-muse) | `meta` | 登录 |
| [SuperGrok 或 X Premium](#supergrok-or-x-premium) | `xai` | 登录 |
| [OpenCode Go](#opencode-go) | `opencode-go` | API 密钥 |
| [Z.AI GLM 编码方案](#zai-glm-coding-plan) | `zai`、`zai-coding-cn` | API 密钥 |
| [Qwen 令牌方案](#qwen-token-plan) | `qwen-token-plan`、`qwen-token-plan-individual` 及其 `-cn` 变体 | API 密钥 |
| [小米 MiMo 令牌方案](#xiaomi-mimo-token-plan) | `xiaomi-token-plan-ams`、`xiaomi-token-plan-sgp`、`xiaomi-token-plan-cn` | API 密钥 |

各提供商自行决定哪些方案包含 API 使用、你能获得哪些模型以及用量多少。请查阅提供商自己的条款。

### ChatGPT 方案 [#chatgpt-plan]

使用 ChatGPT 方案有两种方式：

- 用 ChatGPT 登录（`openai`）：运行 `/login openai` 并选择 **Sign in with ChatGPT**。Pi 使用你 ChatGPT 方案中的 OpenAI API 模型。适用于 Go、Plus、Pro 和 Business 方案。这种登录方式不提供决策模型。
- Codex（`openai-codex`）：运行 `/login openai-codex` 并选择 **Sign in with an account**。Pi 通过 ChatGPT 使用 Codex 模型，与 Codex 应用所用的服务相同，受你方案的 Codex 限制约束。见 OpenAI 的[在 ChatGPT 方案中使用 Codex](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)。

ChatGPT Business 工作区有自己的用量限制；达到限制时，请让工作区管理员提高。

### GitHub Copilot [#github-copilot]

运行 `/login github-copilot`。Pi 会询问 GitHub Enterprise 域名（github.com 留空），然后显示一个需要在 GitHub 输入的代码。模型列表取决于你的 Copilot 方案包含的内容。

### Kimi Code [#kimi-code]

运行 `/login kimi-coding` 并选择 **Sign in with Kimi Code**。Pi 会显示一个需要在 kimi.com 输入的代码。或者使用你 Kimi Code 会员的 API 密钥：`/login kimi-coding`、**Sign in with an API key**，或设置 `KIMI_API_KEY`。

### Meta Muse [#meta-muse]

运行 `/login meta` 并选择 **Sign in with Meta**。Pi 会显示一个需要在 meta.com 输入的代码。Meta 的登录无法自动续期：失效后 Pi 会要求你重新登录。

### SuperGrok 或 X Premium [#supergrok-or-x-premium]

运行 `/login xai` 并选择 **Sign in with SuperGrok or X Premium**。Pi 会显示一个需要在 x.ai 输入的代码。

### OpenCode Go [#opencode-go]

在 [opencode.ai](https://opencode.ai) 创建密钥，然后使用 `/login opencode-go` 或设置 `OPENCODE_API_KEY`。同一变量也用于 OpenCode Zen（`opencode`），后者按次付费而非方案。

### Z.AI GLM 编码方案 [#zai-glm-coding-plan]

为 GLM Coding Plan 创建密钥（不是按次付费密钥）。全球服务使用 `zai` 和 `ZAI_API_KEY`，中国服务使用 `zai-coding-cn` 和 `ZAI_CODING_CN_API_KEY`。

### Qwen 令牌方案 [#qwen-token-plan]

Token Plan 有个人版和团队版。中国以外通过 [QwenCloud](https://docs.qwencloud.com/token-plan/overview) 销售；中国通过阿里云百炼销售。订阅后，在 Token Plan 页面生成该方案自己的 API 密钥（QwenCloud 密钥以 `sk-sp-` 开头）。按次付费密钥不可用。根据你的版本和购买地点选择提供商：

| 方案 | 提供商 ID | 环境变量 |
|---|---|---|
| 团队版 | `qwen-token-plan` | `QWEN_TOKEN_PLAN_TEAM_API_KEY` |
| 团队版（中国） | `qwen-token-plan-cn` | `QWEN_TOKEN_PLAN_TEAM_CN_API_KEY` |
| 个人版 | `qwen-token-plan-individual` | `QWEN_TOKEN_PLAN_INDIVIDUAL_API_KEY` |
| 个人版（中国） | `qwen-token-plan-individual-cn` | `QWEN_TOKEN_PLAN_INDIVIDUAL_CN_API_KEY` |

### 小米 MiMo 令牌方案 [#xiaomi-mimo-token-plan]

订阅后，从 [Token Plan 页面](https://platform.xiaomimimo.com/#/console/plan-manage)复制方案的 API 密钥（以 `tp-` 开头，团队方案为 `ttp-`）。按次付费密钥（`sk-`）不可用。同一页面显示你方案的 Base URL；选择区域与之匹配的提供商：

| 区域 | 提供商 ID | 环境变量 |
|---|---|---|
| 欧洲（`token-plan-ams`） | `xiaomi-token-plan-ams` | `XIAOMI_TOKEN_PLAN_AMS_API_KEY` |
| 新加坡（`token-plan-sgp`） | `xiaomi-token-plan-sgp` | `XIAOMI_TOKEN_PLAN_SGP_API_KEY` |
| 中国（`token-plan-cn`） | `xiaomi-token-plan-cn` | `XIAOMI_TOKEN_PLAN_CN_API_KEY` |
