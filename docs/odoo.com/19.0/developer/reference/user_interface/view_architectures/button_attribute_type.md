---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/button_attribute_type.html
source_hash: sha256:d3cf8ff77578456b4a8edcaa03748e9f2eb94e33142d36f442c4b4185a3e988c
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

`type`

指示按钮行为方式的按钮类型。它可以有两个不同的值：

`object`

在视图的模型上调用方法。按钮的`name`是使用当前记录ID与当前`context`调用的方法。

`action`

加载并执行`ir.actions`动作记录。按钮的`name`是要加载的动作的XMLID。`context`通过视图的模型（作为`active_model`）和当前记录（作为`active_id`）进行扩展。

> **示例**
> ```xml
<button type="object" name="action_create_new" string="Create document"/>
<button type="action" name="addon.action_create_view" string="Create and Edit"/>
```

- **要求** — 如果未设置`special`属性，则为必填项
- **类型** — [字符串](https://docs.python.org/3/library/stdtypes.html#str)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/button_attribute_type.html
