---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/user_interface/icons.html
source_hash: sha256:21f4720f9021970ed4e98574c0b400a6b2b6fcb4d6494590234598c3582fdff6
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# UI图标

Odoo的用户界面主要依赖于[FontAwesome4图标](https://fontawesome.com/v4/icons/)。

为弥补FontAwesome在特定功能图标方面的不足，我们设计了自己的图标：[Odoo UI图标](#ui-odoo-ui-icons)和[Odoo Spreadsheet图标](#ui-odoo-spreadsheet-icons)。

<a id="odoo-ui-icons"></a>

## Odoo UI图标

Odoo UI图标可以使用主`oi`类结合特定图标类来呈现。

> **示例**
> ```html
<i class="oi oi-odoo"/>
```

### RTL适配

方向性图标具有RTL适配，选择RTL语言时会将图标翻转180度。

<a id="odoo-spreadsheet-icons"></a>

## Odoo Spreadsheet图标

[Odoo Spreadsheet](https://github.com/odoo/odoo/blob/19.0/addons/spreadsheet/static/src/o_spreadsheet)图标被定义为`<svg>`元素，并使用QWeb[模板](https://github.com/odoo/owl/blob/master/doc/v2/reference/templates.md)进行呈现。

> **示例**
> ```html
<t t-name="o-spreadsheet-Icon.GLOBAL_FILTERS">
    <svg width="20" height="20" viewbox="0 0 20 20">
        <path fill="currentColor" d="M1 3h12L7 9M5.5 6h3v11l-3-3M14 4h4v2h-4m-3 3h7v2h-7m0 3h7v2h-7"/>
    </svg>
</t>
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/user_interface/icons.html
