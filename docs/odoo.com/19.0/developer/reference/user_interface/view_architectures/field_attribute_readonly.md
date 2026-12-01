---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/field_attribute_readonly.html
source_hash: sha256:6bfeaf5d1dc1b883d09f1e88e79ce0fdf5e2ce5888894308c24a5a6f8ee528e7
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

`readonly`

作为求值为布尔值的Python表达式，指示该字段可由用户修改（`False`）还是只读（`True`）。

> **示例**
> ```xml
<field name="fname_a" readonly="True"/>
<field name="fname_b" readonly="name_a in [fname_b, parent.fname_d]"/>
```

- **要求** — 可选
- **类型** — [Python表达式](../view_architectures.md#reference-view-architectures-python-expression)
- **默认值** — `False`

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/field_attribute_readonly.html
