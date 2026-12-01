---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/gradients.html
source_hash: sha256:f0677be2fe3d821d7825ed1407af7f807e134214aef166c432fd3087d495f18c
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

<a id="gradients"></a>

# 渐变

在本章中，您将了解如何：

- 向版块或标题添加渐变。
- 向Website Builder调色板添加自定义渐变。

<a id="standard"></a>

## 标准

在标准主题中，可以直接从Website Builder中选择多种渐变。但是，对于自定义主题，必须直接在`section`标签中使用`style`属性添加渐变。

**用法**

```xml
<section
   class="s_text_image"
   data-snippet="s_text_image"
   data-name="Text - Image"
   style="background-image: linear-gradient(135deg, rgb(255, 204, 51) 0%, rgb(226, 51, 255) 100%) !important;">
   <!-- Content -->
</section>
```

要将渐变应用于文本，请使用带有`text-gradient`类的`font`标签。

```xml
<h2>
   <font
      class="text-gradient"
      style="background-image: linear-gradient(135deg, rgb(203, 94, 238) 0%, rgb(75, 225, 236) 100%);">
      A Section Subtitle
   </font>
</h2>
```

<a id="custom"></a>

## 自定义

将自定义渐变添加到Website Builder。这样，用户无需手动重新创建即可轻松使用它们。

<a id="id1"></a>

`/website_airproof/static/src/website_builder/gradients.js`

```javascript
import { ColorPickerGradientTab } from "@html_editor/main/font/color_picker_gradient_tab";
import { registry } from "@web/core/registry";
import { _t } from "@web/core/l10n/translation";

export class AirproofColorPickerGradientTab extends ColorPickerGradientTab {
   setup() {
      super.setup();
      this.DEFAULT_GRADIENT_COLORS = [
         ...this.DEFAULT_GRADIENT_COLORS,
         "linear-gradient(0deg, rgb(41, 128, 187) 0%, rgb(11, 142, 230) 100%)",
      ];
   }
}

const colorPickerTabs = registry.category("color_picker_tabs");

colorPickerTabs.remove("html_editor.gradient");
colorPickerTabs.add(
   "html_editor.gradient",
   {
      id: "gradient",
      name: _t("Gradient"),
      component: AirproofColorPickerGradientTab,
   },
   { sequence: 60 }
);
```

> **注意**
> 将JavaScript文件添加到`website.website_builder_assets`资源包，以便编辑器加载它。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/gradients.html
