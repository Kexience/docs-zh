---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/root_attribute_default_order.html
source_hash: sha256:e03290aaa1ee0454ea0a921bdea840e02ca903156255b0a8ae7740026599303b
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

`default_order`

以逗号分隔的字段名称列表，用于覆盖通过[`_order`](../../backend/orm.md#odoo.models.BaseModel._order)属性在模型上定义的排序。

要反转某个字段的排序顺序，请在其后附加`desc`，并用空格分隔。

> **示例**
```xml
<list default_order="sequence,name desc">
    ...
</list>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/root_attribute_default_order.html
