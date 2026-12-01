---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/account/account_account.html
source_hash: sha256:4fbe2aed0439121a3059f543d80718409be213695e060620ff9e442665c9c6bd
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 会计科目

## 来自`account`的原始定义

`model odoo.addons.account.models.account_account.AccountAccount(env: Environment, ids: tuple[IdType, ...], prefetch_ids: Reversible[IdType])`

`_name = account.account`

`name: str`

- **必填**
- **名称** — 科目名称

`currency_id: int`

- **名称** — 科目货币
- **关联模型** — res.currency
- **可能的值** — [odoo/addons/base/data/res_currency_data.xml](https://github.com/odoo/odoo/blob/19.0/odoo/addons/base/data/res_currency_data.xml)

强制此科目中的所有日记账分录具有特定货币（即银行日记账）。如果未设置货币，分录可以使用任何货币。

`code: str`

- **名称** — 编码
- **存储** — 此字段仅出于技术原因存在

`account_type: str`

- **必填**
- **名称** — 类型
- **选项** — `asset_receivable`：应收账款`asset_cash`：银行和现金`asset_current`：流动资产`asset_non_current`：非流动资产`asset_prepayments`：预付款项`asset_fixed`：固定资产`liability_payable`：应付账款`liability_credit_card`：信用卡`liability_current`：流动负债`liability_non_current`：非流动负债`equity`：权益`equity_unaffected`：本年利润`income`：收入`income_other`：其他收入`expense`：费用`expense_other`：其他费用`expense_depreciation`：折旧`expense_direct_cost`：收入成本`off_balance`：表外项目

科目类型用于信息目的，用于生成特定国家的法定报表，并设置关闭财政年度和生成期初分录的规则。

`reconcile: bool`

- **名称** — 允许对账

如果此科目允许日记账分录的发票与付款匹配，请勾选此框。

`note: str`

- **名称** — 内部备注

`tax_ids: Sequence[odoo.orm.commands.Command]`

- **名称** — 默认税
- **关联模型** — [account.tax](./account_tax.md#model-account-tax)

`tag_ids: Sequence[odoo.orm.commands.Command]`

- **名称** — 标签
- **关联模型** — [account.account.tag](./account_account_tag.md#model-account-account-tag)

您可能希望为自定义报表分配的可选标签

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/account/account_account.html
