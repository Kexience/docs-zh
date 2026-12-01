---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/generic_attribute_class.html
source_hash: sha256:4365919953c195d12602c29e56f8a1966cb08f0b04c5f7a5b4a5354a2bed7cd9
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

`class`

要在生成的元素上设置的[HTML类](https://en.wikipedia.org/wiki/HTML_attribute)。

样式使用[Bootstrap](https://getbootstrap.com)框架和[UI图标](../icons.md#reference-user-interface-ui-icons)。常见的Odoo类包括：

- `oe_inline`：防止字段后通常的换行，并限制其跨度；
- `oe_left`、`oe_right`：将元素[浮动](https://developer.mozilla.org/en-US/docs/Web/CSS/float)到相应方向；
- `oe_read_only`、`oe_edit_only`：仅在相应的表单模式下显示元素；
- `oe_avatar`：对于图像字段，将图像显示为“头像”（最大90x90正方形）；
- `oe_stat_button`：定义特定渲染，以便动态显示信息，同时可点击以触发动作。

> **示例**
> ```xml
<field name="fname" class="oe_inline oe_left oe_avatar"/>
```

> **示例**
> ```xml
<button type="object" name="ACTION" class="oe_stat_button" icon="FONT_AWESOME" help="HELP">
   <div class="o_field_widget o_stat_info">
      <span class="o_stat_value"><FIELD/></span>
      <span class="o_stat_text">TEXT</span>
   </div>
</button>
```

- **要求** — 可选
- **类型** — [str](https://docs.python.org/3/library/stdtypes.html#str)
- **默认值** — `''`

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/user_interface/view_architectures/generic_attribute_class.html
