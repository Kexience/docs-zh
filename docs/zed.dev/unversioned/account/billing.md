---
source_url: https://zed.dev/docs/account/billing
source_hash: sha256:5d607a81bb49bf8d303b9667598f02d27376a3db6cedc49a153fd15e56bf7493
translated_at: 2026-12-03T16:08:44+08:00
translation_version: 1
---

# 账单

Zed 使用 Stripe 处理支付。所有需要付费的套餐都通过信用卡或其他受支持的支付方式付款。个人 Pro 订阅还使用 Orb 进行开票和计量。

关于每个套餐包含的内容以及 token 用量如何计算的细节，见[套餐与定价](./plans-and-pricing.md)。

## 个人账单 {#individual}

### 账单信息 {#settings}

从你的 [Zed 仪表板](https://dashboard.zed.dev)访问账单信息和设置。
该页面嵌入了我们开票和计量合作伙伴 Orb 的数据。

### 账单周期 {#billing-cycles}

Zed 按月计费，以你最初订阅的日期为基准。在你订阅 Zed Pro 的每个月，你都会收到 _至少_ 一张 Zed 发票；如果你使用的[托管模型](./zed-hosted-models.md)超出每月包含的 token 额度，可能会收到多于一张发票。

### Zed Pro 阈值账单 {#threshold-billing}

对于个人 Zed Pro 订阅，Zed 使用阈值账单以确保及时收款。阈值账单控制在当月何时就已经允许的 token 用量开票；你的[每月支出限额](./plans-and-pricing.md#usage-spend-limits)仍然控制托管模型用量何时停止。

阈值发票从 10 美元的税前增量 token 支出开始。对于更高的 token 用量，Zed 可能以 10 美元为步长自动提高你的税前开票阈值，最高到 100 美元，这样你收到的周期内发票更少。一旦提高，开票阈值在同一订阅期内不会自动降低。

关于 Zed Business 账单，见[组织账单](#organization)。

例如，

- 你在 2 月 1 日订阅。你的第一张发票为 10 美元。
- 你在 2 月使用了 12 美元的增量 token，其中前 10 美元花在 2 月 15 日。你会在 2 月 15 日收到一张 10 美元的发票。
- 在 3 月 1 日，你会收到下一张月度订阅发票，加上 2 月尚未开票的剩余 token 支出。

### 支付失败 {#payment-failures}

如果某张发票支付失败，Zed 会阻止使用我们的托管模型，直到支付完成。请发邮件至 [billing-support@zed.dev](mailto:billing-support@zed.dev) 寻求帮助。

### 发票历史 {#invoice-history}

你可以在 [dashboard.zed.dev](https://dashboard.zed.dev) 的 Billing 页面中，点击嵌入的 Orb 门户内的 `Invoice history` 访问发票历史。

如果你需要历史 Stripe 发票，请发邮件至 [billing-support@zed.dev](mailto:billing-support@zed.dev)。

## 组织账单 {#organization}

Zed Business 合并你团队的费用。付费 Business 席位和成员 AI 用量出现在一张账单上，不会为每个成员单独开票。完整的功能概览见 [Zed Business](../business/overview.md)。

### 账单仪表板 {#dashboard}

所有者、管理员和账单管理员可以在 [dashboard.zed.dev](https://dashboard.zed.dev) 访问账单信息。仪表板显示当前套餐，并提供更新账单详情、税号信息和支付信息的链接。你也可以通过 Orb 账单门户访问发票历史。

对于需要账单访问权限但不需要付费 Business 席位的人，请使用账单管理员角色。账单管理员可以查看订阅用量、更新账单详情和支付方式，以及访问发票历史。他们不能管理成员、更改组织设置、取消订阅，也不能通过 Business 订阅使用 Zed 托管 AI 模型和编辑预测。完整的权限列表见[角色](../roles.md#role-billing-manager)。

### AI 用量 {#ai-usage}

组织内的 AI 用量按 token 计量，费率与个人 Pro 订阅相同。费率细节见[套餐与定价](./plans-and-pricing.md#usage)。

管理员可以在组织仪表板的 Data & Privacy 页面设置组织范围的 AI 支出限额。该限额从 0 美元开始，因此必须先提高，成员才能使用任何托管模型。一旦达到限额，成员在尝试使用托管模型时会看到错误。

### 发票历史 {#org-invoice-history}

所有者、管理员和账单管理员可以在 [dashboard.zed.dev](https://dashboard.zed.dev) 的 Billing 页面中，点击嵌入的 Orb 门户内的 `Invoice history` 访问组织的发票历史。

如果你需要历史 Stripe 发票，请发邮件至 [billing-support@zed.dev](mailto:billing-support@zed.dev)。

## 更新账单信息 {#updating-billing-info}

在 _Billing_ 页面中，所有者、管理员和账单管理员可以更新账单名称、地址、税号信息和支付方式。

账单信息的更改**仅**影响未来的发票。我们无法修改历史发票。如有任何疑问，请发邮件至 [billing-support@zed.dev](mailto:billing-support@zed.dev)。

## 销售税 {#sales-tax}

Zed 与 [Sphere](https://www.getsphere.com/) 合作，根据客户所在地和所售产品计算发票的间接税率。税费在发票上作为单独的行项目列出，优先依据你的账单地址，其次依据 Stripe 已知的卡发卡国。

如果你有税号（例如 VAT 或 GST 号），可以在结账时添加，或之后在 Billing 页面更新。请勾选标明你是企业的复选框。

税号和地址的更改**仅**影响未来的发票。我们无法修改历史发票。

如有任何税务问题，请发邮件至 [billing-support@zed.dev](mailto:billing-support@zed.dev)。
