---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/generic_attribute_column_invisible.html
source_hash: sha256:434a228e52f1cd233a6071b5c7edb9f98d5bbe1fbcb01b47a4569cc9fcb9b260
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

`column_invisible`

列是否可见（`False`）或隐藏（`True`），作为求值为布尔值的Python表达式。

与`invisible`不同，它会影响整个列，并且在求值时不包含子树值。

> **示例**
> ```xml
<field name="product_is_late" column_invisible="parent.has_late_products == False"/>
<button type="object" name="action_confirm" column_invisible="context.get('hide_confirm')"/>
```

- **要求** — 可选
- **类型** — [Python表达式](../view_architectures.md#reference-view-architectures-python-expression)
- **默认值** — `False`

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/generic_attribute_column_invisible.html
