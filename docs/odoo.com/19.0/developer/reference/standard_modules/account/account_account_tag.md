---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/account/account_account_tag.html
source_hash: sha256:beb35159dee3e53009e600fe2df733a7c3e051a789e6962afc9364e846b543fc
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 科目标签

## 来自`account`的原始定义

`model odoo.addons.account.models.account_account_tag.AccountAccountTag(env: Environment, ids: tuple[IdType, ...], prefetch_ids: Reversible[IdType])`

`_name = account.account.tag`

`name: str`

- **必填**
- **名称**——标签名称

`applicability: str`

- **必填**
- **名称**——适用性
- **选项**——`accounts`：科目`taxes`：税`products`：产品
- **默认值**——accounts

`color: int`

- **名称**——颜色索引

`active: bool`

- **名称**——有效
- **默认值**——True

将有效设为假以隐藏科目标签而不将其删除。

`country_id: int`

- **名称**——国家
- **关联模型**——res.country
- **可能值**——[odoo/addons/base/data/res_country_data.xml](https://github.com/odoo/odoo/blob/19.0/odoo/addons/base/data/res_country_data.xml)

此标签在应用于税时可用的国家。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/account/account_account_tag.html
