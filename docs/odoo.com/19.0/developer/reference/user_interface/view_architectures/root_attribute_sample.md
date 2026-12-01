---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/root_attribute_sample.html
source_hash: sha256:c216808499f1173a6f320484d5b847f0f36822bffb333b206df4a7b07195003e
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

`sample`

如果当前模型未找到记录，视图是否应填充一组示例记录。

这些虚假记录针对特定字段名称／模型具有启发式规则。例如，模型`res.users`上的字段`display_name`将填充示例人名，而`email`字段将采用`firstname.lastname@sample.demo`形式。

用户无法与这些数据交互，一旦执行动作（创建记录、添加列等），它们将被丢弃。

- **要求** — 可选
- **类型** — [布尔值](https://docs.python.org/3/library/functions.html#bool)
- **默认值** — `False`

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/root_attribute_sample.html
