---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/button_attribute_context.html
source_hash: sha256:969dbe8566a5f8a31ebcc2e8fb5615675a2dbd0e838bf7a4683dbda8b00a77e2
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

`context`

在执行按钮调用时合并到视图上下文中的上下文，作为求值为字典的Python表达式。

> **示例**
> ```xml
<button name="button_confirm" type="object" context="{'BUSINESS_KEY': ANY}" string="LABEL"/>
```

- **要求** — 可选
- **类型** — [Python表达式](../view_architectures.md#reference-view-architectures-python-expression)
- **默认值** — `{}`

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/button_attribute_context.html
