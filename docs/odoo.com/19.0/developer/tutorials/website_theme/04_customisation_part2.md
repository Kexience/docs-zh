---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/website_theme/04_customisation_part2.html
source_hash: sha256:1ab932b4f9bf853c0b43326ae4fdf43eb502a428ad4b849801765f52db3d8260
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第4章 - 定制，第二部分

<a id="create-a-custom-background-shape"></a>

## 创建自定义背景形状

形状是可以应用于背景或图片的装饰元素。它们是可以制作动画并使用不同颜色进行自定义的SVG文件。

1. 为了更好地契合网站期望的氛围，请创建一个客户可以在不同区块上重复使用的自定义背景形状。
   使用以下设置创建自定义形状：
   - 声明形状。你可以在此处找到原始[此处的SVG形状](https://github.com/odoo/tutorials/blob/19.0/website_airproof/shape-waves.svg)。
   - 将形状的基色设置为主题的绿色，并将其添加到可用形状列表中。

> **另见**
> 请参阅参考文档，了解如何添加[自定义背景形状](../../howtos/website_themes/shapes.md#website-themes-shapes-bg-custom)。

![../../../_images/shape.png](https://www.odoo.com/documentation/19.0/_images/shape.png)

#CEF8A1

#3AADAA

解决方案

在我们的Airproof示例中找到以下内容的解决方案：

- 在[shapes.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/data/shapes.xml)上的形状声明（在SVG已添加到正确的形状文件夹后）。
- 通过[primary_variable.scss](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/scss/primary_variables.scss)文件的形状样式。
- 通过新文件[background_shapes_option_plugin.js](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/website_builder/background_shapes_option_plugin.js)将形状添加到形状列表中。不要忘记在`website.website_builder_assets`部分中的[__manifest__.py](https://github.com/odoo/tutorials/blob/19.0/website_airproof/__manifest__.py)中声明它。

1. 根据Airproof设计，将你刚刚添加的形状应用于主页上的`Text-Image`构件：
   - 确保形状处于正确的位置。
   - 将其颜色设置为主题的浅蓝色。

> **另见**
> 请参阅参考文档，了解如何使用[背景形状](../../howtos/website_themes/shapes.md#website-themes-shapes-bg-custom-use)。

![../../../_images/shape-section.png](https://www.odoo.com/documentation/19.0/_images/shape-section.png)

与通过网站构建器应用的形状不同，我们不使用类`o_html_builder_xxx`。你必须将`html_builder`替换为你在主要变量中为形状设置的名称。

解决方案

<a id="id1"></a>

`/website_airproof/data/pages/home.xml`

```xml
<!-- Text-image block & Background shape -->
<section class="s_text_image o_cc o_cc3 o_colored_level pt120 pb96"
data-snippet="s_image_text" data-name="Image - Text" style="background-color: rgb(41, 128, 187);"
data-oe-shape-data="{'shape': 'website_airproof/waves/01', 'colors': {'c1': '#BBE1FA'}, 'flip': ['x']}">
   <div class="o_we_shape o_website_airproof_waves_01 o_we_flip_x" style="background-image:
   url('/html_editor/shape/website_airproof%2Fwaves%2F01.svg?c1=%23BBE1FA');
   background-position: 100% 100%;"/>
   [...]
</section>
```

<a id="create-a-custom-image-shape"></a>

## 创建自定义图片形状

同样，为图片创建一个自定义形状。部分工作已通过创建你可以重复使用的[形状](https://github.com/odoo/tutorials/blob/19.0/website_airproof/shape-duo.svg)为你完成。

现在首先将形状集成到你的主题中。为此，只需按照以下几个步骤操作：

1. 为网站构建器创建预览。
2. 将主题中的深蓝色应用于垂直线。
3. 要通过网站构建器使用它，请添加将未来用户上传的图片链接到此形状的标签。
4. 最后，将形状添加到可通过网站构建器使用的图片形状列表中。

> **另见**
> 请参阅参考文档，了解如何创建[自定义图片形状](../../howtos/website_themes/shapes.md#website-themes-shapes-img-custom)。

![../../../_images/img-shape.png](https://www.odoo.com/documentation/19.0/_images/img-shape.png)

解决方案

在我们的Airproof示例中找到解决方案：

- 在将形状添加到正确的文件夹后，用形状预览补全此文件。

<a id="id2"></a>

`/website_airproof/static/image_shapes/duo/01.svg`

```xml
<svg viewBox="0 0 1 1" id="preview" preserveAspectRatio="none">
   <use xlink:href="#filterPath" fill="darkgrey"/>
</svg>
```

- 调整垂直线的颜色：

<a id="id3"></a>

`/website_airproof/static/image_shapes/duo/01.svg`

```xml
<svg viewBox="0 0 1 1" preserveAspectRatio="none">
  <rect class="background" x="0.494" y="0.325" width="0.0125" height="0.35" rx="0.00625" ry="0.00625"
  fill="#7C6576"/>
</svg>
```

- 添加图片标签

`/website_airproof/static/image_shapes/duo/01.svg`

```xml
<image xlink:href="" clip-path="url(#clip-path)">
   <animateMotion dur="1ms" repeatCount="indefinite"/>
</image>
```

- 使用此JS文件[image_shapes_option_plugin.js](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/website_builder/image_shapes_option_plugin.js)将其添加到图片形状列表中。

完成此操作后，将此形状应用于你为上一个练习创建的构件的图片。并将绿色应用于形状的垂直线。

> **另见**
> 请参阅参考文档，了解如何[使用图片形状](../../howtos/website_themes/shapes.md#website-themes-shapes-img-custom-use)。

![../../../_images/img-shape-section.png](https://www.odoo.com/documentation/19.0/_images/img-shape-section.png)

解决方案

`/website_airproof/data/pages/home.xml`

```xml
<img src="/html_editor/image_shape/website_airproof.img_drone_flying/website_airproof/duo/01.svg"
   class="img img-fluid" alt="Drone flying"
   data-shape="website_airproof/duo/01" data-shape-colors=";#BBE1FA;;;"
   data-mimetype="image/svg+xml"
   data-mimetype-before-conversion="image/webp"
   data-original-src="website_airproof/static/src/img/content/drone-flying.webp"
   data-file-name="drone-flying.svg"/>
```

<a id="create-a-custom-gradient"></a>

## 创建自定义渐变

接下来，让我们为背景添加渐变。为了增强页面的动感，请将从蓝色`rgb(11, 142, 230)`到深蓝色`rgb(41, 128, 187)`的渐变应用于你的“*最新产品*”区块。但在此之前，请将渐变添加到网站构建器，以便客户可以轻松重复使用它。

> **另见**
> 请参阅参考文档，了解如何应用[渐变](../../howtos/website_themes/gradients.md)以及如何创建[自定义渐变](../../howtos/website_themes/gradients.md#website-themes-gradients-custom)。

解决方案

- 创建[color_picker_gradient_tab.js](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/website_builder/color_picker_gradient_tab.js)文件，以创建自定义渐变并将其添加到网站构建器选项中。
- 在你的`manifest`中声明你的文件。
  > **警告**
  > 不要忘记，与网站构建器选项行为相关的文件是在资源包`website.website_builder_assets`中声明的。
- 将其应用于[主页](https://github.com/odoo/tutorials/blob/19.0/website_airproof/data/pages/home.xml)上“*最新产品*”部分的背景。
  > `/website_airproof/data/pages/home.xml`
  >
  > ```xml
<!-- Latest products section -->
<section data-snippet="s_dynamic_snippet_products"
   data-name="Products"
   class="..."
   data-custom-template-data="{}"
   data-number-of-records="16"
   data-product-category-id="all"
   data-show-variants="true"
   data-filter-id="3"
   data-template-key="website_airproof.dynamic_filter_template_product_product_airproof"
   data-carousel-interval="5000"
   data-number-of-elements="4"
   data-number-of-elements-small-devices="2"
   style="background-image: linear-gradient(0deg, rgb(41, 128, 187) 0%, rgb(11, 142, 230) 100%) !important;
   --o-wsale-products-grid-gap: 16px;">
   [...]
</section>
```

<a id="animations"></a>

## 动画

客户喜欢整体设计，但觉得页面有点静态。使用诸如`fade-in`、`rotate`、`bounce`等动画增强页面的交互性。这些动画可以应用于列、图片、文本、按钮……

根据airproof设计，为以下元素添加动画：

- 轮播第一张幻灯片的文本。
- 第一张幻灯片中的贴纸和无人机照片。
- 带图标的4列。

调整动画延迟，以实现更平滑的过渡。

> **另见**
> 请参阅参考文档，了解如何应用[动画](../../howtos/website_themes/animations.md)。

![../../../_images/animations.gif](https://www.odoo.com/documentation/19.0/_images/animations.gif)

解决方案

在[home.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/data/pages/home.xml)上的我们的Airproof示例中找到解决方案。

图片动画

```xml
<img src="/web/image/website_airproof.img_sticker" class="img img-fluid position-absolute
x_sticker o_animate o_anim_rotate_in o_visible" style="animation-delay: 0.8s;
--wanim-intensity: 30;"/>

<img src="/web/image/website_airproof.img_drone" class="img img-fluid o_animate
o_anim_zoom_out o_visible" alt="Drone"/>
```

文本动画

```xml
<span class="o_animated_text o_animate o_anim_fade_in o_anim_from_bottom o_visible">One
step</span>
```

列动画

```xml
<div class="o_grid_item o_colored_level g-height-7 g-col-lg-3 col-lg-3 text-center
o_anim_fade_in o_animate o_anim_from_bottom o_visible" style="z-index: 2;
grid-area: 6 / 1 / 12 / 4; --wanim-intensity: 15;">
</div>
```

<a id="forms"></a>

## 表单

Odoo中的表单非常强大。它们可以直接向个人收件箱发送电子邮件，或直接与其他Odoo应用集成。这非常好，因为客户的主要优先事项之一是售后服务。因此，必须正确配置联系表单。

根据airproof设计，创建一个联系页面。记住禁用默认页面，并将新页面链接添加到菜单中。客户对其联系表单有以下要求：

- *姓名*和*电子邮件地址*字段。
- *公司名称*字段。
- 仅在填写*公司名称*时显示的*条件增值税*字段。
- 除*公司名称*外，所有字段都应为必填项。
- 表单提交必须触发一封电子邮件。
- 表单提交后，`thank-you message`应保持在联系页面上可见。

> **另见**
> 请参阅参考文档，了解如何：
>
> > - [停用默认页面](../../howtos/website_themes/pages.md#website-themes-pages-default)，
> > - [创建新页面](../../howtos/website_themes/pages.md#website-themes-pages-theme-pages)，
> > - [添加菜单项](../../howtos/website_themes/navigation.md#website-themes-navigation-menu)，
> > - [创建表单](../../howtos/website_themes/forms.md)。

要确定表单的正确代码：

- 编辑器HTML/SCSS
- 你还可以在Odoo中找到原始构件代码：[odoo/addons/website/views/snippets/s_website_form.xml](https://github.com/odoo/odoo/blob/19.0/addons/website/views/snippets/s_website_form.xml)。

解决方案

在[contact.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/data/pages/contact.xml)上的我们的Airproof示例中找到解决方案。

<a id="create-a-page-template"></a>

## 创建页面模板

你没有时间为客户创建所有服务页面。别担心！创建一个客户可用于构建自己的服务页面的模板页面。

此页面应按如下方式组成：

- 一个视差构件，
- 一个关键优势构件，标题替换为“*发现我们的服务*”，
- 一个行动号召构件，
- 你的自定义轮播片段。

> **另见**
> 请参阅参考文档，了解如何创建[页面模板](../../howtos/website_themes/pages.md#website-themes-pages-theme-pages-page-templates)。

![../../../_images/page-template.png](https://www.odoo.com/documentation/19.0/_images/page-template.png)

解决方案

1. 创建你的`new_page_template_templates.xml`文件，并在我们的[Airproof示例](https://github.com/odoo/tutorials/blob/19.0/website_airproof/views/new_page_template_templates.xml)中查看其内容。
2. 不要忘记在`__manifest__.py`文件中声明你的文件，并定义模板页面的内容。
   `/website_airproof/__manifest__.py`
   ```python
'data': [
   # ...
   'views/new_page_template_templates.xml',
],
'assets': {
   # ...
},
'new_page_templates': {
   'airproof': {
      'services': ['s_parallax', 's_airproof_key_benefits_h2', 's_call_to_action',
      's_airproof_carousel']
   }
},
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/website_theme/04_customisation_part2.html
