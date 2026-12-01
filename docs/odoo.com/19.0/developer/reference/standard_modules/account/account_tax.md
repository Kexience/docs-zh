---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/account/account_tax.html
source_hash: sha256:9cd3916b01d96dc6917c30c55f15665a2033ca25257249546d6b67a047e961a8
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

<a id="taxes"></a>

# 税

## 来自`account`的原始定义

`model odoo.addons.account.models.account_tax.AccountTax(env: Environment, ids: tuple[IdType, ...], prefetch_ids: Reversible[IdType])`

`_name = account.tax`

`name: str`

- **必填**
- **名称** — 税名称

`type_tax_use: str`

- **必填**
- **名称** — 税类型
- **选择** — `sale`：销售`purchase`：采购`none`：无
- **默认值** — sale

确定税的可选位置。注意：“无”表示税不能单独使用，但仍可在税组中使用。“adjustment”用于执行税调整。

`tax_scope: str`

- **名称** — 税范围
- **选择** — `service`：服务`consu`：商品

`amount_type: str`

- **必填**
- **名称** — 税计算
- **选择** — `group`：税组`fixed`：固定金额`percent`：百分比`division`：含税百分比
- **默认值** — percent

- `Group of Taxes: The tax is a set of sub taxes.`
  - 固定金额：无论价格如何，税额都保持不变。
  - `Percentage: The tax amount is a % of the price:`
    例如100 * (1 + 10%) = 110（价格不含税）例如110 / (1 + 10%) = 100（价格含税）
  - `Percentage Tax Included: The tax amount is a division of the price:`
    例如180 / (1 - 10%) = 200（价格不含税）例如200 * (1 - 10%) = 180（价格含税）

`active: bool`

- **名称** — 有效
- **默认值** — True

将有效设为假即可隐藏税而不删除它。

`children_tax_ids: Sequence[odoo.orm.commands.Command]`

- **名称** — 子税
- **关联模型** — [account.tax](#model-account-tax)

`sequence: int`

- **必填**
- **名称** — 顺序
- **默认值** — 1

顺序字段用于定义税行应用的顺序。

`amount: float`

- **必填**
- **名称** — 金额
- **默认值** — 0.0

`description: str`

- **名称** — 描述

`price_include: bool`

- **名称** — 价格含税
- **只读** — 此字段不应／无法手动设置
- **存储** — 此字段仅出于技术原因存在

确定您在产品和发票上使用的价格是否包含此税。

`include_base_amount: bool`

- **名称** — 影响后续税的计税基数
- **默认值** — False

如果设置，则顺序高于此税的税将受其影响，前提是它们接受影响。

`is_base_affected: bool`

- **名称** — 计税基数受先前税影响
- **默认值** — True

如果设置，则顺序较低的税可能会影响此税，前提是它们尝试这样做。

`analytic: bool`

- **名称** — 计入分析成本

如果设置，则此税计算的金额将分配到与发票行相同的分析科目（如有）

`invoice_repartition_line_ids: Sequence[odoo.orm.commands.Command]`

- **名称** — 发票的分配
- **关联模型** — [account.tax.repartition.line](./account_tax_repartition.md#model-account-tax-repartition-line)

在发票上使用税时的分配

`refund_repartition_line_ids: Sequence[odoo.orm.commands.Command]`

- **名称** — 退款发票的分配
- **关联模型** — [account.tax.repartition.line](./account_tax_repartition.md#model-account-tax-repartition-line)

在退款上使用税时的分配

`tax_group_id: int`

- **必填**
- **名称** — 税组
- **关联模型** — account.tax.group

`tax_exigibility: str`

- **名称** — 税应税时间
- **选择** — `on_invoice`：基于发票`on_payment`：基于付款
- **默认值** — on_invoice

基于发票：发票一经验证，税即到期。基于付款：收到发票付款后，税即到期。

`cash_basis_transition_account_id: int`

- **名称** — 收付实现制过渡科目
- **关联模型** — [account.account](./account_account.md#model-account-account)

用于过渡收付实现制税的税额的科目。只要原始发票尚未对账，该科目将包含税额；在对账时，此金额将在该科目上冲销并记入常规税科目。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/account/account_tax.html
