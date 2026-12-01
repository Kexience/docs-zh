---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/generic_attribute_groups.html
source_hash: sha256:58cf1bafa14b4713ebc6e91cc4e067e898b263099f9a8e849ec2f684e74e9503
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

`groups`

向其显示该元素的用户组的逗号分隔列表。不属于其中至少一个组的用户无法看到该元素。组可以使用否定`!`运算符作为前缀，以排除这些组。

> **示例**
> ```xml
<field name="FIELD_NAME" groups="base.group_no_one,!base.group_multi_company"/>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/generic_attribute_groups.html
