---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/account/account_fiscal_position.html
source_hash: sha256:433c962419aedd5459c4f41138f702b9264f6e491bf54abc4786f22214c104d5
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 财税立场

## 来自`account`的原始定义

`model odoo.addons.account.models.partner.AccountFiscalPosition(env: Environment, ids: tuple[IdType, ...], prefetch_ids: Reversible[IdType])`

`_name = account.fiscal.position`

`sequence: int`

- **名称** — 序列

`name: str`

- **必填**
- **名称** — 财税立场

`account_ids: Sequence[odoo.orm.commands.Command]`

- **名称** — 科目映射
- **关联模型** — account.fiscal.position.account

`tax_ids: Sequence[odoo.orm.commands.Command]`

- **名称** — 税
- **关联模型** — [account.tax](./account_tax.md#model-account-tax)

`note: str`

- **名称** — 备注

必须打印在发票上的法律声明。

`auto_apply: bool`

- **名称** — 自动检测

如果满足匹配标准（增值税／国家），则自动在发票上应用税和科目映射。

`vat_required: bool`

- **名称** — 需要增值税

仅在业务伙伴有增值税号时应用。

`country_id: int`

- **名称** — 国家
- **关联模型** — res.country
- **可选值** — [odoo/addons/base/data/res_country_data.xml](https://github.com/odoo/odoo/blob/19.0/odoo/addons/base/data/res_country_data.xml)

仅在交货国家匹配时应用。

`country_group_id: int`

- **名称** — 国家分组
- **关联模型** — res.country.group

仅在交货国家与分组匹配时应用。

`state_ids: Sequence[odoo.orm.commands.Command]`

- **名称** — 联邦州
- **关联模型** — res.country.state

`zip_from: str`

- **名称** — 邮编范围起始

`zip_to: str`

- **名称** — 邮编范围结束

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/account/account_fiscal_position.html
