---
source_url: https://zed.dev/docs/account/plans-and-pricing
source_hash: sha256:a4a6ff3fe27706ee71c59ae4c2a00ca875b7819754948f6e090253917e937cbf
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 套餐与定价

关于费用和更多定价信息，请访问 [Zed 的定价页面](https://zed.dev/pricing)。

Zed 无需 AI 功能或订阅即可使用。编辑器本身不需要[认证](../authentication.md)。

## 套餐 {#plans}

|                                                          | 免费版 | Pro | 学生版 | Business |
| -------------------------------------------------------- | ---- | --------- | ------------- | --------- |
| Zed 托管 AI 模型                                          | —    | ✓         | 仅 GPT Luna   | ✓         |
| [通过自有 API 密钥使用 AI](../ai/use-api-access.md)       | ✓    | ✓         | ✓             | ✓         |
| [外部智能体](../ai/external-agents.md)                    | ✓    | ✓         | ✓             | ✓         |
| 编辑预测                                                 | —    | 不限量    | 不限量        | 不限量    |
| [组织级管理员控制](../business/admin-controls.md)          | —    | —         | —             | ✓         |
| 角色与权限                                               | —    | —         | —             | ✓         |
| 合并账单                                                 | —    | —         | —             | ✓         |

### Zed 免费版 {#free}

Zed 可免费使用。你可以通过[使用 API 访问](../ai/use-api-access.md)用自有 API 密钥配置 AI 智能体。Zed 的托管模型和[编辑预测](../ai/edit-prediction.md)需要 Pro、学生版或 Business 套餐。你仍然可以使用来自[其他提供方](../ai/edit-prediction.md#other-providers)的编辑预测，例如 GitHub Copilot 或本地模型。

### Zed Pro {#pro}

Zed Pro 包含对所有托管 AI 模型和编辑预测的访问权限。该套餐每月包含 5 美元的 token 额度；超出部分按 [Zed 托管模型](./zed-hosted-models.md) 中列出的费率计费。[Zed Pro 试用](#trials) 包含 5 美元的 GPT-6 Luna 用量和 14 天不限量编辑预测，从你开始试用时算起。

关于账单和支付的细节，见[个人账单](./billing.md)。

### Zed Business {#business}

Zed Business 让拥有付费 Business 席位的成员可以使用 Zed 的所有托管 AI 模型、不限量的编辑预测，并为管理员提供组织级控制：哪些 AI 功能可用、哪些数据会离开你的组织以及如何追踪 AI 支出。付费席位和 AI 用量合并为一张发票。

完整的功能概览见 [Zed Business](../business/overview.md)。账单细节见[账单](./billing.md#organization)。

### 学生版 {#student}

[Zed 学生版](https://zed.dev/education) 包含不限量[编辑预测](../ai/edit-prediction.md)以及每月 10 美元的[托管 AI 额度](./zed-hosted-models.md)，仅限 GPT Luna。经过验证的大学生可免费使用该套餐一年。目前暂停接受新的申请。

你仍然可以使用[自己的 API 密钥](../ai/use-api-access.md)或[外部智能体](../ai/external-agents.md)访问其他模型。这些不会消耗你学生版的额度。

## 用量 {#usage}

Zed 托管模型的用量按 token 计量，并按 [Zed 托管模型](./zed-hosted-models.md) 中列出的费率换算为美元（提供方标价 +10%）。

每月包含的额度在你的月度账单日重置。要查看当前用量，请前往 [dashboard.zed.dev](https://dashboard.zed.dev) 的 Billing 页面。我们计量服务提供方 Orb 的用量数据就嵌入在该页面中。

## 支出限额 {#usage-spend-limits}

### Zed Pro {#pro-spend-limits}

在你的 Billing 页面上会看到一个 `Monthly Spend Limit` 输入框。对于 Zed Pro，这里的美元金额指定你税前的 token 支出 _每月_ 限额，_不包含_ Pro 订阅每月包含的 5 美元。

Pro 用户的默认值为 10 美元，即与 Zed 的月度总支出为 20 美元（Pro 订阅 10 美元，增量 token 支出 10 美元）。可以设为 0 美元，把你的 Zed 支出精确限制在每月 10 美元。如果你把该限额调到 _高于_ 10 美元，并消耗了超过 10 美元的增量 token 支出，该用量可能在当月通过 [Zed Pro 阈值账单](./billing.md#threshold-billing) 计费。

一旦达到支出限额，我们会停止任何进一步用量，直到你的 token 支出限额重置。

### Zed Business {#business-spend-limits}

在 Zed Business 上，管理员在组织仪表板的 Data & Privacy 页面设置组织范围的税前支出限额。席位和 AI 用量合并到[组织账单](./billing.md#organization)中。一旦达到组织范围的支出限额，我们会停止成员的托管模型用量，直到限额重置或管理员提高限额。

> **注意：** 支出限额是 Zed Pro 和 Business 的功能。学生版用户无法配置支出限额；用量以每月包含的 10 美元额度为上限。

### 试用 {#trials}

试用包含 5 美元的 GPT-6 Luna 用量和 14 天不限量编辑预测，从你开始试用时算起。GPT-6 Luna 是试用期间唯一可用的托管模型。Zed 和 Delta 共用同一份 5 美元试用余额。无需信用卡。

试用结束时会自动转为 Zed 免费版。无需取消即可避免转为 Zed Pro。
