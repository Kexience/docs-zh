---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/account/account_group.html
source_hash: sha256:3b468505f836bc721051fd08e2590fb9f200604b14097b31678f6c9e3b631965
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 科目组

## 来自`account`的原始定义

`model odoo.addons.account.models.account_account.AccountGroup(env: Environment, ids: tuple[IdType, ...], prefetch_ids: Reversible[IdType])`

`_name = account.group`

`parent_id: int`

- **名称**——上级
- **只读**——此字段不应／无法手动设置
- **关联模型**——[account.group](#model-account-group)

`name: str`

- **必填**
- **名称**——名称

`code_prefix_start: str`

- **名称**——编码前缀起始

`code_prefix_end: str`

- **名称**——编码前缀结束

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/standard_modules/account/account_group.html
