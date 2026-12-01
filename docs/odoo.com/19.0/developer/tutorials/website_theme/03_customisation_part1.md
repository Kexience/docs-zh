---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/website_theme/03_customisation_part1.html
source_hash: sha256:693dbeb800bcfccc5049e6b065c10bc0c20b8402949c28ac7dcaddec03876802
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第3章——定制，第一部分

<a id="add-custom-scss"></a>

## 添加自定义SCSS

您已调整Odoo和Bootstrap变量并设置了预设，但仍注意到您的网站与客户的设计之间存在差异。唯一的解决方案是加入自定义SCSS。

在相应的SCSS文件中，重现以下设计元素：

- 在活动导航项上添加**绿色下划线**。
- 修改可折叠导航项的**箭头**。
- 通过添加绿色背景并更改其设计，修改**圆角方框滑块的箭头**。

您可以在[此处找到各种媒体](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/img/content/icons)。

> **另见**
> 请参阅参考文档，了解如何[添加SCSS规则](../../howtos/website_themes/theming.md#theming-assets-styles)。

![../../../_images/menu.png](https://www.odoo.com/documentation/19.0/_images/menu.png)

![../../../_images/slider.png](https://www.odoo.com/documentation/19.0/_images/slider.png)

> **注意**
> #wrapwrap
>
> header
>
> footer
>
> main

解决方案

在我们的Airproof示例中的[header.scss](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/scss/layout/header.scss)和[carousel.scss](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/scss/snippets/carousel.scss)上找到解决方案。

<a id="add-custom-js"></a>

## 添加自定义JS

现在，让我们在网站上添加鼠标跟随器。此交互元素将增强浏览体验，使其更具吸引力和视觉吸引力。

![../../../_images/mouse-follower.gif](https://www.odoo.com/documentation/19.0/_images/mouse-follower.gif)

运用您的JavaScript技能来实现此功能。

> **另见**
> 请参阅参考文档，了解如何[添加Javascript代码](../../howtos/website_themes/theming.md#theming-assets-interactivity)。

解决方案

在我们的Airproof示例中的[mouse_follower.js](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/js/mouse_follower.js)和[mouse_follower.scss](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/scss/components/mouse_follower.scss)上找到解决方案。

<a id="create-a-custom-header"></a>

## 创建自定义页眉

在变量、预设和自定义SCSS就绪后，是时候优化布局并添加关键的跨页面元素了，从页眉开始。

1. 基于Airproof设计，创建包含以下元素的自定义页眉：
   - 自定义购物车图标。
   - 作为按钮的登录／用户。
   - 导航文本设为0.875rem。
   您可以在[购物车图标](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/img/content/icons/shopping.svg)和[模板插图](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/img/wbuilder/template-header-opt.svg)中找到它们。
2. 为了让客户能找到您之前为其创建的巨型菜单，请将其转变为可通过网站构建器找到的模板。
3. 将新页眉放置在首页内容之上。

> **另见**
> 请参阅参考文档，了解如何：
>
> - 创建[自定义页眉](../../howtos/website_themes/layout.md#website-themes-layout-header-custom)，
> - 执行[XPath](../../howtos/website_themes/layout.md#website-themes-layout-xpath)，
> - 创建[巨型菜单模板](../../howtos/website_themes/navigation.md#website-themes-navigation-mega-menu-custom)，
> - 创建[页眉叠加](../../howtos/website_themes/pages.md#website-themes-pages-theme-pages-header-overlay)。

![../../../_images/header.png](https://www.odoo.com/documentation/19.0/_images/header.png)

- 以现有页眉模板的代码为基础，您可以在[odoo/addons/website/views/website_templates.xml](https://github.com/odoo/odoo/blob/19.0/addons/website/views/website_templates.xml)中找到它们。
- 一个好的做法应该是创建不同的文件来管理自定义视图和模板。例如，与常规布局（页眉、页脚……）相关的一切放在`website_templates.xml`中，与博客相关的一切放在`website_blog_templates.xml`中，与活动相关的一切放在`website_event_templates.xml`中，等等。
- 要修改购物车图标，您可以使用XPath。
- 不要忘记继续通过`Bootstrap variables`和`primary variables`（字体、颜色、尺寸……）进行尽可能多的修改。您可以使用它们来帮助完成本练习。

> **注意**
> 确保在页眉中正确调用每个模板（如购物车、语言选择器、行动号召等），以便所有内容都可通过网站构建器编辑，且所有选项都可用。

解决方案

在我们的Airproof示例中找到以下内容的解决方案：

- 页眉和巨型菜单的XML结构，见[website_template.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/views/website_templates.xml)。
- 禁用默认页眉：
  `/website_airproof/data/presets.xml`
```xml
<!-- Disable default header -->
<record id="website.template_header_default" model="ir.ui.view">
   <field name="active" eval="False"/>
</record>
```
- 在[header_template_option.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/website_builder/header_template_option.xml)中将页眉添加到网站构建器的选项列表中。
- 在[mega_menu_option.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/website_builder/mega_menu_option.xml)中将巨型菜单添加到网站构建器的选项列表中。
- 通过[预设](https://github.com/odoo/tutorials/blob/19.0/website_airproof/data/presets.xml)禁用页眉中不需要的选项。
- 购物车图标，由于它与电子商务相关，请执行XPath并将其放置在名为[website_sale_templates.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/views/website_sale_templates.xml)的新文件中。
- 在`__manifest__.py`中声明`website_templates.xml`文件以及所有新文件。
  > **警告**
  > 不要忘记，与网站构建器选项行为相关的文件是在资源包`website.website_builder_assets`中声明的。
- 使用[primaries](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/scss/primary_variables.scss)，如`header-template`、`navbar-font`……正如您应该已使用变量`header-font-size`将导航设为0.875rem那样。
- 使用[bootstrap_overridden](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/scss/bootstrap_overridden.scss)，如`$navbar-light-color`、`$navbar-light-hover-color`、`$navbar-padding-y`……
- 添加一些[scss](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/scss/layout/header.scss)规则。
- 要将页眉放置在内容之上，请向首页添加正确的字段：
  `/website_airproof/data/pages/home.xml`
```xml
<!-- Home -->
<record id="page_home" model="website.page">
   <field name="header_overlay" eval="True"/>
```

<a id="create-a-custom-footer"></a>

## 创建自定义页脚

客户对新页眉非常满意，因为它与所提供的设计完全一致。现在，他想要一个相匹配的自定义页脚。

基于Airproof设计，创建包含以下元素的自定义页脚：

- 新闻通讯订阅部分。
- 版权和社交媒体部分。

您可以在[此处找到图标](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/img/content/icons)。

> **另见**
> 请参阅参考文档，了解如何创建[自定义页脚](../../howtos/website_themes/layout.md#website-themes-layout-footer-custom)并调整[版权](../../howtos/website_themes/layout.md#website-themes-layout-copyright)。

![../../../_images/footer.png](https://www.odoo.com/documentation/19.0/_images/footer.png)

- 您可以通过`presets`启用或禁用版权部分。
- 要使新闻通讯部分正常工作，您需要安装`website_mass_mailing`应用。

解决方案

要完成本练习，您需要：

- 将`mass mailing`添加到depends中：
  `/website_airproof/__manifest__.py`
```python
'depends': ['website_sale', 'website_sale_wishlist', 'website_blog',
'website_mass_mailing'],
```
- 在[website_template.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/views/website_templates.xml)中创建XML结构。
- 在[footer_option_plugin.js](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/website_builder/footer_option_plugin.js)中将模板添加到选项列表中。并将其添加到`manifest`中。
- 禁用默认页脚并启用版权：
  `/website_airproof/data/presets.xml`
```xml
<!-- Disable Default Footer -->
<record id="website.footer_custom" model="ir.ui.view">
   <field name="active" eval="False"/>
</record>
<!-- Enable Copyright -->
<record id="website.footer_no_copyright" model="ir.ui.view">
   <field name="active" eval="False"/>
</record>
```
- 使用[primaries](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/scss/primary_variables.scss)，如`footer-template`、`footer`、`o-cc4-link`……
- 为[newsletter](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/scss/snippets/newsletter.scss)部分添加一条小小的scss规则。

<a id="create-your-custom-building-blocks"></a>

## 创建自定义构建块

为了让客户进一步自定义其网站，请创建量身定制的构建块，他可以将其自由拖放到不同页面上。

基于Airproof设计，创建自定义轮播片段以展示无人机。然后，将其作为封面部分添加到首页上。

1. 创建片段模板。然后，将其添加到网站构建器中可用的构建块列表中。将其放在其自己的分组中。您可以在此处找到[图像](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/img/snippets/s_airproof_caroussel)和[片段插图](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/img/wbuilder/s-airproof-snippet.svg)。
   > **另见**
   > 请参阅参考文档，了解如何创建[自定义构建块](../../howtos/website_themes/building_blocks.md#website-themes-building-blocks-custom)。
   ![../../../_images/custom-building-block.png](https://www.odoo.com/documentation/19.0/_images/custom-building-block.png)
2. 在网站构建器中为气泡添加两个选项：
   - 允许用户仅在蓝色或绿色阴影之间进行选择。
   - 提供气泡之间一系列可能的边距。
   > **另见**
   > 请参阅参考文档，了解如何添加[片段选项](../../howtos/website_themes/building_blocks.md#website-themes-building-blocks-custom-options)。
   ![../../../_images/custom-building-block-option.png](https://www.odoo.com/documentation/19.0/_images/custom-building-block-option.png)
3. 将片段添加到首页上。

不要忘记始终在`__manifest__.py`中正确声明新文件，并遵循先前看到的良好[文件夹结构](../../howtos/website_themes/theming.md#theming-module-structure)。

解决方案

要完成本练习，您需要：

1. 创建模板。
   - 您可以在我们示例模块的[s_airproof_carousel.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/views/snippets/s_airproof_carousel.xml)文件和[s_airproof_carousel/000.scss](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/snippets/s_airproof_carousel/000.scss)文件中找到所有必要信息。
   - 在[images.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/data/images.xml)中记录图像。
   - 在[__manifest__.py](https://github.com/odoo/tutorials/blob/19.0/website_airproof/__manifest__.py)中声明文件。
   - 将其添加到构建块列表中。在我们的示例中，它如下所示：
     `/website_airproof/views/snippets/options.xml`
```xml
<!-- Add custom snippets to the builder -->
<template id="snippets" inherit_id="website.snippets" name="Airproof - Custom Snippets">
   <xpath expr="//snippets[@id='snippet_groups']/*[1]" position="before">
      <t snippet-group="airproof" t-snippet="website.s_snippet_group" string="Airproof"
      t-thumbnail="/website_airproof/static/src/img/wbuilder/s-airproof-snippet.svg"/>
   </xpath>
   <xpath expr="//snippets[@id='snippet_structure']/*[1]" position="before">
      <t t-snippet="website_airproof.s_airproof_carousel" string="Custom snippet"
      group="airproof">
        <keywords>Carousel block</keywords>
      </t>
   </xpath>
</template>
```
2. 添加2个选项以编辑气泡。在我们的示例中，它如下所示：
   - 首先在[airproof_carousel_option_plugin.js](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/website_builder/airproof_carousel_option_plugin.js)中定义选项组件，并将它们注册到构建器插件中。
   - 然后在[airproof_carousel_option.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/website_builder/airproof_carousel_option.xml)文件中定义在选项面板中呈现的XML模板。
   - 此外，在[s_airproof_carousel/000.scss](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/snippets/s_airproof_carousel/000.scss)文件中添加与气泡相关的SCSS。
   - 在[__manifest__.py](https://github.com/odoo/tutorials/blob/19.0/website_airproof/__manifest__.py)的`website.website_builder_assets`部分中声明文件。
3. 将片段添加到首页。您可以在我们示例模块的[home.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/data/pages/home.xml)文件中找到所有必要信息。

<a id="create-a-new-dynamic-snippets-template"></a>

## 创建新的动态片段模板

基于Airproof设计，创建自定义模板，您将把它应用于首页上的产品动态片段。

1. 首先，创建将添加到动态产品模板列表中的自定义模板。它必须包括以下元素：
   - 添加Discover more链接。
   - 在卡片上添加悬停效果。
   - 移动导航箭头。
   您可以在[此处找到图标](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/img/content/icons)。
   > **另见**
   > 请参阅参考文档，了解如何[为动态片段创建模板](../../howtos/website_themes/building_blocks.md#website-themes-building-blocks-custom-dynamic)。
   ![../../../_images/custom-template.png](https://www.odoo.com/documentation/19.0/_images/custom-template.png)
   您可以在网站构建器中验证模板是否出现在产品动态片段的可用模板列表中。
2. 然后，将带有刚创建的模板的产品动态片段添加到首页。
   > **另见**
   > 请参阅参考文档，了解如何[调用模板](../../howtos/website_themes/building_blocks.md#website-themes-building-blocks-custom-dynamic-call)。

解决方案

要完成本练习，您需要：

1. 创建片段模板。您可以在我们示例模块的[options.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/views/snippets/options.xml)文件、[carousel.scss](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/scss/snippets/carousel.scss)和[product_card.scss](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/scss/components/product_card.scss)（用于悬停效果）文件中找到所有必要信息。
2. 将模板应用于首页上的产品动态片段。您可以在我们示例模块的[home.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/data/pages/home.xml)文件中找到所有必要信息。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/website_theme/03_customisation_part1.html
