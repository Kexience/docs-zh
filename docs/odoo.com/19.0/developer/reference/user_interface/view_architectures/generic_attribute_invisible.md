---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/generic_attribute_invisible.html
source_hash: sha256:be313f13b3190d1d7c0f34d1e3bc4c31ec04555da71675779f81412c743ac255
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

`invisible`

元素是可见（`False`）还是隐藏（`True`），作为求值为布尔值的Python表达式。

> **注意**
> `invisible`属性有两种用途：
>
> - 可用性：根据内容，避免视图过载并使用户更易于阅读。
> - 技术性：字段必须存在于视图中（不可见即可），才能在Python表达式中使用。

> **示例**
> ```xml
<field name="fname_b" invisible="fname_c != 3 and fname_a == parent.fname_d"/>
<group invisible="fname_c != 4">
    <field name="fname_c"/>
    <field name="fname_d"/>
<group>
```

- **要求** — 可选
- **类型** — [Python表达式](../view_architectures.md#reference-view-architectures-python-expression)
- **默认值** — `False`

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/generic_attribute_invisible.html
