---
source_url: https://opencode.ai/docs/console/go/
source_hash: sha256:8140c87d16b45673705507310883c938b40fde02cf340362933744b89b6af567
translated_at: 2026-12-13T10:35:32+08:00
translation_version: 4
---

# Go

OpenCode Go 为你提供对热门开放编程模型的可靠访问，包含三种方案：

| 方案         | 价格                                  | 包含的用量                                                             |
| ------------ | -------------------------------------- | -------------------------------------------------------------------------- |
| **Go**       | **$10/月**                          | 以较低成本访问下方模型                                      |
| **Go Plus**  | **$40/月**                          | 下方模型的使用限额更高                                |
| **Go Teams** | **$20/成员/月** | 每位成员拥有各自的限额，每个模型比 Go 高 $5/月 |

Go 和 Go Plus 还提供 3 个月、6 个月和 12 个月的期限，每月最多便宜 10%。参见[计费周期](#计费周期)。

Go 的运作方式与 OpenCode 中的任何其他 provider 相同。你订阅 OpenCode Go 并获得 API key。它**完全可选**，使用 OpenCode 并不需要它。

该服务主要面向国际用户设计，提供稳定的全球访问。

## 工作原理

1. 登录 [OpenCode Console](../index.md)，订阅 Go、Go Plus 或 Go Teams，并添加账单信息。
2. 在 TUI 中运行 `/connect`，选择 **OpenCode**，然后用你的 OpenCode 账户登录。

   ```text
   /connect
   ```

3. 运行 `/models` 选择通过 Go 提供的模型。

   ```text
   /models
   ```

<Callout>
  Go 和 Go Plus 覆盖订阅的成员以及工作区的 API keys。你邀请的其他成员使用免费模型
  或工作区余额。任一方都可以随时升级到 Go Teams。当月未使用的份额，以及期限内每个未开始月份已付的月度费用
  将计入抵扣。Go Teams 覆盖工作区的每位成员，价格为每人每月 $20，从一位成员起。
  在周期中途加入的成员将被收取 $20 并获得完整的月度额度。服务账号不在 Go Teams 的覆盖范围内。
</Callout>

参见[当前模型列表](index.md#models)。随着我们测试和添加新模型，该列表可能会变化。

### 启用受限模型

工作区隐私设置适用于 Go。默认情况下，会阻止基于请求数据训练的付费端点，
允许的区域为**欧洲和美国**。没有保存隐私设置的工作区还允许来自中国的请求使用**全球**。

在 **Settings › Privacy** 中，所有者或管理员可以启用：

- **DeepSeek V4.1 Flash 和 V4 Pro：**在 **Regions** 下选择 **Global**。
- **LongCat 2.5：**在 **Regions** 下选择 **Global**。
- **Muse Spark 1.3 Contributor 和 Muse Spark 1.2 Contributor：**打开 **Allow paid endpoints that train on request data**。
- **Beam Contributor：**打开 **Allow paid endpoints that train on request data**。

各模型的训练和保留条款参见[隐私](../../README.md#privacy)。

## 计费周期

Go Teams 仅提供月度订阅。Go 和 Go Plus 还提供 3 个月、6 个月和 12 个月的期限，比按月付费分别便宜 5%、7.5% 和 10%：

| 方案        | 1 个月 | 3 个月            | 6 个月            | 12 个月       |
| ----------- | ------ | ----------------- | ----------------- | ------------- |
| **Go**      | $10    | $28.50 ($9.50/月) | $55.50 ($9.25/月) | $108 ($9/月)  |
| **Go Plus** | $40    | $114 ($38/月)     | $222 ($37/月)     | $432 ($36/月) |

- 你的使用限额每月重置，因此更长的期限不会改变限额。
- 你可以随时切换计费周期长度。新的长度从当前已付期限结束时开始。
- 取消会停止下一次续费，并保留访问权限直到已付期限结束。
- 升级到 Go Plus 或 Go Teams 会将当月未使用的份额，以及期限内每个未开始月份已付的月度费用计入抵扣。
- 在印度，6 个月或 12 个月的 Go Plus 期限含税后超过 UPI AutoPay 的 ₹15,000 上限，因此你需一次性付款，且期限不会自动续费。
- 在巴西，Pix 按你的期限每月、每季度、每半年或每年续费。
- 月度续费前 3 天、3 个月或 6 个月续费前 7 天、12 个月续费前 30 天，我们会发送提醒邮件。

## 使用余额支付

所有者和管理员可以使用工作区的余额支付 Go，包括续订和升级。订阅时选择 **Credit** 作为
支付方式，或稍后在 **Manage subscription** 中选择。这与
[Extra Usage](../../README.md#usage-beyond-limits) 是分开的，后者用于支付超出限额的用量。

- 全额价格从你的余额中扣除。如果余额不足，你可以先充值。
- 续订会在周期结束时从你的余额中扣除价格。如果余额不足，Go 会保持活跃，并在周期结束后
  第 1、3、7 天重试续订，一旦余额充足也会立即重试。如果最后一次重试失败，Go 将终止。
- 使用[发票账单](../billing/index.md#invoiced-billing)的工作区无法使用余额支付 Go。
- 使用余额支付的 Go 款项退款将退回你的余额，并终止该 Go 周期。

## 我可以在哪里使用它？

OpenCode Go 专为 [OpenCode](../../README.md) 和其他会产生类似类型请求的编程 agent 设计。
流量会被监控，以发现会降低其他用户体验的滥用行为。

你的客户端应该：

1. 发送典型的编程 agent 流量
2. 使用自己的 user agent 标识自身，例如 `my-coding-agent/1.0`，而不是
   通用的 SDK 或 HTTP 库名称。
3. 为每个对话在 `x-opencode-session` 中发送稳定的 session ID，以便我们优化路由和
   提示词缓存。

[决策](#决策模型)和[嵌入](#嵌入模型)请求不需要 `x-opencode-session`，因此任何客户端，例如 RAG 库、记忆 provider 或脚本，都可以用你的 Go key 调用它们。

参见 [Harnesses](../harnesses/index.md) 了解如何在 Claude Code、Codex、Hermes、OpenClaw、Pi 和 Raycast 中设置 Go。

### 已验证的客户端

除 OpenCode 外，以下客户端已验证可与 OpenCode Go 正常工作，
尽管我们不保证它们在未来会继续可用。

| 客户端            | 会话支持                                                                                                                                                                                                                             |
| ----------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Hermes**        | 更新到 **v0.21.6 或更高版本**，它会在主要的和辅助的 OpenCode 请求上发送该 header（[PR #101864](https://github.com/NousResearch/hermes-agent/pull/101864)）。                                                                    |
| **Claude Code**   | Go 识别其原生 session header。无需自定义 header 包装器。                                                                                                                                                                |
| **Codex**         | Go 识别其原生 session header。某些版本和代理设置仍会遗漏它；转发请求时请保留 session header。                                                                                                |
| **ZCode**         | Go 识别其原生 session header。我们关于 [`x-opencode-session` 的请求](https://github.com/zai-org/feedback/issues/492)仍然开放，但已不再需要发送该特定 header。                                   |
| **Pi**            | 当前构建会为 OpenCode 发送 session 信息。请更新较旧的安装。                                                                                                                                                           |
| **jcode**         | 更新到 **v0.81.6 或更高版本**，其中包含[session header 修复](https://github.com/1jehuang/jcode/issues/1167)。                                                                                                                     |
| **OpenClaw**      | 当前构建会在 Go 请求中发送 `x-opencode-session`。浏览器登录需要 **2026.11.7 或更高版本**。                                                                                                                                  |
| **Kilo Code CLI** | 包含 [PR #13752](https://github.com/Kilo-Org/kilocode/pull/13752) 的构建恢复了 OpenCode session headers。此修复覆盖 CLI，而非 VS Code 扩展。参见 [issue #13723](https://github.com/Kilo-Org/kilocode/issues/13723)。 |
| **MiMo Code**     | 更新到 **v0.1.16 或更高版本**，它会在 Go 请求中发送 `x-opencode-session`（[PR #2655](https://github.com/XiaomiMiMo/MiMo-Code/pull/2655)）。                                                                                  |

### 已知有问题的客户端

在我们调查的版本中，这些客户端的会话支持缺失或不完整。链接的报告跟踪修复和变通方法。

| 客户端                  | 状态和跟踪                                                                                                                                                                                                                                    |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **DeepSeek Harness**    | 某些模型路径上会到达 session 信息，但其他路径上缺失。我们识别其原生 header；剩余工作是在所有适配器上发送它。[Discussion #5495](https://github.com/deepseek-ai/deepseek-harness/discussions/5495)。 |
| **GitHub Copilot Chat** | 自动 session header 支持已在 [VS Code issue #334186](https://github.com/microsoft/vscode/issues/334186) 中请求。                                                                                                                           |
| **Kimi Code**           | [issue #3506](https://github.com/MoonshotAI/kimi-code/issues/3506) 中的 session header 请求已关闭，原因是未计划。                                                                                                                            |

## 使用限额

你在 Go 上使用的付费模型共享同一个额度。在 Go Teams 上，每位成员在各模型上拥有自己的额度。

- **5 小时限额**为你月度额度的 20%。该窗口从你首次使用额度时开始，持续五小时。
- **每周限额**为你月度额度的 50%。它在周一 00:00 UTC 重置。
- 你的**月度额度**在每个计费周期的每月重置。

切换模型会从同一额度中扣除。如果你达到限额，你可以使用免费模型或开启
[Extra Usage](../../README.md#usage-beyond-limits)，在额度恢复之前使用你的 Console 余额。

每个模型的[月度限额](index.md#limits)显示如果你整月只使用该模型，你的方案覆盖多少用量。
例如，在一个限额为 $15 的模型上使用 $1.50 的用量会消耗你月度额度的 10%。在一个限额为 $60 的模型上使用 $6 也是如此。
Go 响应会报告每个请求在 [`opencode.allowance`](../api/inference/index.md#cost) 中计入了多少。

[Token 价格](index.md#pricing)为每 1M tokens 的价格，并且对于 Go、Go Plus 和 Go Teams 都相同。

[Decision](#decision-models) 和 [embedding](#embedding-models) 模型按标价计费，没有 Go 折扣：其月度限额等于你支付的金额，Go 为 $10，Go Plus 为 $40。在 Go Teams 上为 $15，与其他模型一样比 Go 高 $5。

**Beam Contributor：**免费。在安哥拉、白俄罗斯、柬埔寨、中国（包括香港和澳门）、古巴、刚果民主共和国、赤道几内亚、伊朗、伊拉克、老挝、利比亚、尼日利亚、朝鲜、俄罗斯、叙利亚、土库曼斯坦、乌兹别克斯坦、委内瑞拉，或乌克兰的克里米亚、顿涅茨克和卢甘斯克地区不可用。

**SubQ Savant 1.4 Free：**限时免费。

**Muse Ember 1.1 Free：**限时免费。仅在 Meta [地理使用政策](https://ai.developer.meta.com/legal/geographic-use-policy)允许的地区可用。

### 预估请求数

Console 的 Go 页面[按 5 小时预估请求数](index.md#limits)，基于
典型的 Go 使用模式。实际用量会有所不同。

你可以在 [console](../index.md) 中跟踪当前用量，或使用[用量端点](../../README.md#usage)。

<Callout type="tip">如果你达到使用限额，你可以继续使用免费模型。</Callout>

使用限额可能会随着我们从早期用量和反馈中学习而改变。

---

### 超出限额的用量

如果你的 Console 余额中也有余额，你可以在 **Go** 页面开启 **Extra Usage**。
启用后，Go 会在你达到使用限额后回退到你的[按量付费余额](../models/index.md#pricing)，
而不是阻止请求。

Go Teams 默认开启 **Extra Usage**，你可以在 **Go** 页面关闭或重新开启它。

### 为什么某些模型的使用量较低

使用 Go，包含的月度用量因模型而异。

对于大多数模型，我们通过批量折扣和预留 GPU 容量来实现这一点。然后我们将这些节省以更高月度用量的形式传递给你。

对于某些模型，我们没有机会协商折扣或以较低成本托管它们，要么是因为模型较新，要么是因为其公开定价已经打折。

对于这些模型，你仍然比直接向模型 provider 支付略多一些；这就是它们包含的月度用量较低的原因。

## 端点

你也可以通过 `https://opencode.ai/inference/go` 的 API 访问 Go 模型。参见每个模型的
[ID、路径和 AI SDK 包](index.md#api)。每个模型都以其原生 API 列出，但每个
文本模型也可以通过其他 API 工作，Console 会进行转换。参见
[Base URLs](../harnesses/index.md#base-urls) 了解完整集合。

这些 AI SDK 包适用于直接调用 Go 的应用程序。要在 OpenCode 中使用 Go，请通过 `/connect` 连接并使用
格式 `opencode-go/<model-id>` 设置[模型](../../models/index.md)：

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "model": "opencode-go/kimi-k3",
}
```

### 模型

从 models 端点获取可用模型及其元数据的完整列表：

```bash
curl https://opencode.ai/inference/go/v1/models
```

参见[模型列表 API](../api/models/index.md)了解响应中的每个字段，包括 Go 的月度使用限额。

### 决策模型

决策模型不生成文本，而是回答关于 `state` 的类型化问题。用你的 Go key 把与 [Console 模型](../models/index.md#jev)相同的 System One 请求发到 `https://opencode.ai/inference/go/systemone/v1/systemone`：

```bash
curl https://opencode.ai/inference/go/systemone/v1/systemone \
  -H "Authorization: Bearer ***" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "jev-1.14",
    "state": "My payments have failed for three days and I am losing sales.",
    "questions": {
      "is_urgent": {
        "type": "noul",
        "instructions": "Does this request require urgent attention?"
      }
    }
  }'
```

| 模型 | 模型 ID | 输入 | 输出 | 缓存读取 | 缓存写入 |
| --- | --- | --- | --- | --- | --- |
| Jev 1.14 | jev-1.14 | $0.042 | 免费 | - | - |
| Gemini Decision 1 | gemini-decision-1 | $0.10 | 免费 | - | - |
| GPT 6 Luna Decision（≤ 272K tokens） | gpt-6-luna-decision | $0.10 | 免费 | $0.01 | $0.125 |
| GPT 6 Luna Decision（> 272K tokens） | gpt-6-luna-decision | $0.20 | 免费 | $0.02 | $0.25 |

- 价格按每 1M tokens 计。
- OpenAI 的 Decisions 格式请求可在 `https://opencode.ai/inference/go/openai/v1/decisions` 使用。
- 问题类型见 [Jev](../models/index.md#jev)，`state` 中的图像、音频、视频和 PDF 见 [GPT 6 Luna Decision 与 Gemini Decision 1](../models/index.md#gpt-6-luna-decision-与-gemini-decision-1)。

### 嵌入模型

嵌入模型把文本转换为向量。用你的 Go key 在 OpenAI 的 Embeddings API 上调用它们：`https://opencode.ai/inference/go/openai/v1/embeddings`：

```bash
curl https://opencode.ai/inference/go/openai/v1/embeddings \
  -H "Authorization: Bearer ***" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "text-embedding-3-small",
    "input": ["hello world", "goodbye"]
  }'
```

| 模型 | 模型 ID | 输入 |
| --- | --- | --- |
| text-embedding-3-small | text-embedding-3-small | $0.02 |
| Qwen3 Embedding 8B | qwen3-embedding-8b | $0.01 |
| Gemini Embedding 2 | gemini-embedding-2 | $0.20 |

- 价格按每 1M 输入 tokens 计。
- 请求还接受 `dimensions` 和 `encoding_format`。参见[嵌入模型](../models/index.md#embedding-models)。

### 用法

查看你的[用量限制](../../README.md#usage-limits)已使用了多少，例如在你自己的客户端中展示它们：

```bash
curl https://opencode.ai/inference/go/v1/usage \
  -H "Authorization: Bearer <token>"
```

使用你用于 Go 的同一个密钥。在 Go 和 Go Plus 上，即订阅者的[个人 API 密钥](../build/api/index.md#personal-api-keys)或[服务账号密钥](../build/api/index.md#service-accounts)。在 Go Teams 上，即任意成员的个人 API 密钥。

响应中每个限制对应一个计量项：5 小时限制为 `rolling`，此外还有 `weekly` 和 `monthly`。

```json
{
  "usage": {
    "rolling": { "status": "ok", "percent": 30, "resetsAt": "2026-11-21T15:00:00.000Z" },
    "weekly": { "status": "rate-limited", "percent": 100, "resetsAt": "2026-11-23T00:00:00.000Z" },
    "monthly": { "status": "ok", "percent": 50, "resetsAt": "2026-12-01T00:00:00.000Z" }
  }
}
```

| Field      | Meaning                                                                                                    |
| ---------- | ---------------------------------------------------------------------------------------------------------- |
| `status`   | `ok`，或在限制用尽后为 `rate-limited`。                                                                    |
| `percent`  | 已使用的限制比例，为 `0` 到 `100` 的整数。                                                                 |
| `resetsAt` | 限制重置的时间，采用 ISO 8601 格式。在 5 小时窗口开始之前，`rolling` 会在从现在起五小时后重置。            |

没有有效密钥的请求返回 HTTP `401`。Go 不覆盖的密钥返回 HTTP `403`，并附带说明原因的提示信息，例如当工作区没有有效的 Go 订阅时。

```json
{ "type": "error", "error": { "type": "EntitlementError", "message": "OpenCode Go subscription required." } }
```

## 隐私

查看每个模型是否会[在你的数据上训练](index.md#privacy)。

| Model                      | Data retention |
| -------------------------- | -------------- |
| Grok 4.7                   | 30 天          |
| GPT 6 Luna                 | 30 天          |
| GPT 5.6 Luna               | 30 天          |
| Claude Haiku 5.5           | 30 天          |
| Gemini 4 Argon             | 55 天          |
| GLM-5.3-Flash              | 0 天           |
| GLM-5.4                    | 0 天           |
| GLM-5.3                    | 0 天           |
| Kimi K3.1 Pro              | 0 天           |
| Kimi K3                    | 0 天           |
| LongCat 2.5                | 0 天           |
| MiMo-V2.6-Pro              | 0 天           |
| MiMo-V2.6-Flash            | 0 天           |
| Qwen4 Max                  | 0 天           |
| Qwen3.8 Max                | 0 天           |
| Qwen3.8 Flash              | 0 天           |
| Qwen3.7 Plus               | 0 天           |
| MiniMax M4                 | 0 天           |
| MiniMax M3.1 Flash         | 0 天           |
| MiniMax M3                 | 0 天           |
| Muse Spark 1.3 Contributor | 非 ZDR         |
| Muse Spark 1.2 Contributor | 非 ZDR         |
| DeepSeek V4.1 Flash        | 0 天\*         |
| DeepSeek V4 Pro            | 0 天\*         |
| Hy4                        | 0 天           |
| Step 5                     | 0 天           |
| Beam Contributor           | 30 天          |
| Iceman Contributor Free    | 非 ZDR         |
| SubQ Savant 1.4 Free       | 非 ZDR         |
| Muse Ember 1.1 Free        | 30 天          |
| Hy4 flash                  | 0 天           |

- **Grok 4.7：** ZDR 会禁用依赖存储数据的重要 API 功能，包括有状态的 Responses API、Files and Collections，以及 Batch API。[了解更多](https://docs.x.ai/developers/faq/security#what-is-zero-data-retention-zdr)。
- **GPT 6 Luna / GPT 5.6 Luna：** 所有 API 功能的使用都会生成滥用监控日志，并保留最多 30 天。[了解更多](https://developers.openai.com/api/docs/guides/your-data#data-retention-controls-for-abuse-monitoring)。
- **Claude Haiku 5.5：** 请求会依据 [Anthropic 的数据政策](https://docs.anthropic.com/en/docs/claude-code/data-usage)保留 30 天。
- **Gemini 4 Argon：** 为进行滥用监控，请求会依据 [Google 的 Gemini API 条款](https://ai.google.dev/gemini-api/terms)保留最多 55 天。
- **Muse Spark 1.3 Contributor：** 大幅折扣的 token 定价，以换取使用你的提示词和补全内容来训练未来的 Meta 模型。可用性仅限于 Meta [地理使用政策](https://ai.developer.meta.com/legal/geographic-use-policy)允许的地区。[了解更多](https://dev.meta.ai/docs/pricing-rate-limits#contributor-tier)。
- **Muse Spark 1.2 Contributor：** 大幅折扣的 token 定价，以换取使用你的提示词和补全内容来训练未来的 Meta 模型。可用性仅限于 Meta [地理使用政策](https://ai.developer.meta.com/legal/geographic-use-policy)允许的地区。[了解更多](https://dev.meta.ai/docs/pricing-rate-limits#contributor-tier)。
- **Iceman Contributor Free：** 限时免费，以换取使用你的提示词和补全内容来改进模型。
- **SubQ Savant 1.4 Free：** 限时免费。不进行数据训练：你的提示词和补全内容不会被用于训练模型，但请求会被保留，provider 可能查看以发现滥用。
- **Muse Ember 1.1 Free：** 限时免费。不进行数据训练：你的提示词和补全内容不会被用于训练模型。数据保留 30 天。仅在 Meta [地理使用政策](https://ai.developer.meta.com/legal/geographic-use-policy)允许的地区可用。
- **Beam Contributor：** 免费，以换取使用你的提示词和补全内容来训练模型。数据依据 [Reflection 的服务条款](https://reflection.ai/legal/commercial-terms-of-service)保留 30 天。
- **LongCat 2.5：** 托管在中国。需要在工作区隐私设置中选择 **Global** 区域。
- **DeepSeek：** ZDR 协议每月续签。当前协议有效期至 2026 年 12 月 31 日。

## 背景

开源模型已经变得非常出色。它们在编程任务上的性能如今已接近专有模型。由于许多 provider 能以有竞争力的价格提供这些模型，它们通常要便宜得多。

然而，要获得可靠、低延迟的访问可能并不容易。各 provider 的质量和可用性参差不齐。

<Callout type="tip">我们测试了一组经过挑选、与 OpenCode 配合良好的模型和 provider。</Callout>

为解决这个问题，我们做了几件事：

1. 我们测试了一组经过挑选的开源模型，并与它们的团队交流了如何最好地运行这些模型。
2. 我们与几家 provider 合作，确保这些模型被正确地提供。
3. 我们对模型/provider 的组合进行了基准测试，并整理出一份我们愿意推荐的列表。

Go、Go Plus 和 Go Teams 都提供对这些模型的访问；选择适合你使用量的方案，或用 Go Teams 覆盖你的整个团队。

## 目标

我们创建 OpenCode Go 是为了：

1. 通过低成本订阅让更多人**能够使用** AI 编程。
2. 为最好的开源编程模型提供**可靠**的访问。
3. 精心挑选经过**测试和基准评估**、适合编程 agent 使用的模型。
4. 通过允许你在 OpenCode 中同时使用任何其他 provider，实现**无锁定**。
