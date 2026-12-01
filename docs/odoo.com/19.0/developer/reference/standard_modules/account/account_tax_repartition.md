---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/account/account_tax_repartition.html
source_hash: sha256:29e9eee4596ec3fcb8d8bbb718770e40b7f5cfff7cf70332967c05e05061bb45
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 税分配

## 来自`account`的原始定义

`model odoo.addons.account.models.account_tax.AccountTaxRepartitionLine(env: Environment, ids: tuple[IdType, ...], prefetch_ids: Reversible[IdType])`

`_name = account.tax.repartition.line`

`factor_percent: float`

- **必填**
- **名称** — %
- **默认值** — 100

要应用于从此分配行生成的会计分录行的系数，以百分比表示。

`repartition_type: str`

- **必填**
- **名称** — 基于
- **选项** — `base`：基数`tax`：税额
- **默认值** — tax

将应用该系数的基准。

`document_type: str`

- **必填**
- **名称** — 相关单据
- **选项** — `invoice`：发票`refund`：退款

`account_id: int`

- **名称** — 科目
- **关联模型** — [account.account](./account_account.md#model-account-account)

用于过账税额的科目。

`tax_id: int`

- **名称** — 税
- **关联模型** — [account.tax](./account_tax.md#model-account-tax)

`tag_ids: Sequence[odoo.orm.commands.Command]`

- **名称** — 税网格
- **关联模型** — [account.account.tag](./account_account_tag.md#model-account-account-tag)

`use_in_tax_closing: bool`

- **名称** — 税关账分录

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/account/account_tax_repartition.html
