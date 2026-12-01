---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/field_attribute_required.html
source_hash: sha256:f747ed0c3c52377c24e9abda2e0d1933925b36038e7505719666096d6a74adbb
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

`required`

该字段可以留空（`False`）还是必须设置（`True`），作为求值为布尔值的Python表达式。

> **示例**
> ```xml
<field name="fname_a" required="True"/>
<field name="fname_b" required="fname_c != 3"/>
```

- **必要性** — 可选
- **类型** — [Python表达式](../view_architectures.md#reference-view-architectures-python-expression)
- **默认值** — `False`

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/field_attribute_required.html
