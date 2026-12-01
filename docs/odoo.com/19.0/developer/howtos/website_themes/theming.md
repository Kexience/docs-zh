---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/theming.html
source_hash: sha256:bc408dbf8775a17d7aed07217a4324c8ff77c0c75f92523db6f121c206ba83eb
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 主题制作

在开发环境完全设置好后，您可以开始构建主题模块的骨架。在本章中，您将了解如何：

- 启用／禁用网站构建器的标准选项和模板。
- 定义设计要使用的颜色和字体。
- 充分利用Bootstrap变量。
- 添加自定义样式和JavaScript。

## 主题模块

Odoo附带一个提供最小结构和布局的默认主题。创建新主题时，您是在扩展默认主题。

在开发环境中运行Odoo时，记得将包含模块的目录添加到`addons-path`命令行参数中。

<a id="technical-naming"></a>

### 技术命名

第一步是创建一个新目录。

```xml
website_airproof
```

> **注意**
> 以`website_`为前缀，并仅使用小写ASCII字母数字字符和下划线。
>
> 在本文档中，我们将使用**Airproof**（虚构项目）作为示例。

<a id="file-structure"></a>

### 文件结构

主题与任何Odoo模块一样打包。即使您正在设计一个基本网站，也需要将其主题像模块一样打包。

```
website_airproof
├── data
├── i18n
├── static
│   ├── description
│   ├── fonts
│   ├── lib
│   ├── image_shapes // Shapes for images
│   ├── shapes // Shapes for background
│   └── src
│       ├── img
│       │   ├── content // For those used in the pages of your website
│       │   └── wbuilder // For those used in the builder
│       ├── js
│       ├── scss // Theme specific styles
│       ├── snippets // Custom snippets
│       └── website_builder // Options for the Website Builder
├── views
├── __init__.py
└── __manifest__.py
```

| 文件夹 | 描述 |
|---|---|
| data | 预设、菜单、页面、图片、形状……（`*.xml`） |
| i18n | 翻译（`*.po`、`*.pot`） |
| lib | 外部库（`*.js`） |
| static | 自定义资源（`*.jpg`、`*.gif`、`*.png`、`*.svg`、`*.pdf`、`*.scss`、`*.js`） |
| views | 自定义视图和模板（`*.xml`） |

<a id="initialization"></a>

### 初始化

Odoo模块也是一个Python包，其`__init__.py`文件包含模块中各种Python文件的导入说明。该文件目前可以保持为空。

<a id="declaration"></a>

### 声明

Odoo模块由其清单文件声明。该文件将Python包声明为Odoo模块，并指定模块的元数据。它必须至少包含`name`字段，该字段始终是必需的。它通常包含更多信息。

<a id="id1"></a>

`/website_airproof/__manifest__.py`

```python
{
   'name': 'Airproof Theme',
   'description': '...',
   'category': 'Website/Theme',
   'version': '19.0.0',
   'author': '...',
   'license': '...',
   'depends': ['website'],
   'data': [
      # ...
   ],
   'assets': {
      # ...
   },
}
```

| 字段 | 描述 |
|---|---|
| name | 模块的人类可读名称（必填） |
| description | 模块的扩展描述，采用[reStructuredText](https://en.wikipedia.org/wiki/ReStructuredText)编写 |
| category | Odoo中的分类类别 |
| version | 此模块所针对的Odoo版本 |
| author | 模块作者姓名 |
| license | 默认情况下，我们使用`LGPL-3`许可证。更多信息见[模块清单文件](../../reference/backend/module.md#reference-module-manifest)页面。 |
| depends | 必须在此模块之前加载的Odoo模块，因为此模块使用它们创建的功能或修改它们定义的资源 |
| data | XML文件列表 |
| assets | SCSS和JS文件列表 |

> **注意**
> > - 上述文件结构只是一个建议。我们可以根据需要在项目中添加任意其他文件夹，例如包含控制器的`/controllers`或用于后端视图的`/views/backend`等。
> > - 要创建网站主题，您只需安装网站应用。如果需要其他应用（博客、活动、电子商务……），也可以添加它们。
> > - Odoo版本和主版本号是必填项。但补丁号是可选的。如果要指定运行模块所需的Odoo版本，应使用五个参数的结构，使用前两个参数表示当前的Odoo版本（`* = 19.0`）。
>
> ![模块版本控制](https://www.odoo.com/documentation/19.0/_images/versioning.png)
>
> 示例：`19.0.1.0.0` `odoo_major.odoo_minor.module_major.module_minor.module_patch`

> **警告**
> 在Odoo SaaS数据库中，使用通配符表示法的自动文件包含`(ex.: /myfolder/*.scss)`不起作用。在这种情况下，请在清单文件中手动包含每个文件。

## 默认选项

首先，尝试使用Odoo的默认选项构建主题。这可以确保两点：

1. 您不会重新发明已存在的东西。例如，由于Odoo提供了在页脚添加边框的选项，您不应自己重新编码。相反，应先启用默认选项，然后在需要时进行扩展。
2. 用户仍然可以将Odoo的所有功能与您的主题一起使用。例如，如果您重新编码页脚边框，可能会破坏默认选项或使其无用，给用户带来不良体验。此外，您的重新编码可能不如默认选项有效，因为其他Odoo功能可能依赖于它。

- 每个缩进级别使用四个空格。
- 不要使用制表符。
- 切勿混用空格和制表符。

> **另见**
> [Odoo编码规范](https://www.odoo.com/documentation/19.0/contributing/development/coding_guidelines.html)

### Odoo变量

Odoo声明了许多CSS规则，大多可以通过重写相关的SCSS变量来完全自定义。为此，请创建`primary_variables.scss`文件并将其添加到`_assets_primary_variables`资源包中。

**声明**

<a id="id2"></a>

`/website_airproof/__manifest__.py`

```python
'assets': {
   'web._assets_primary_variables': [
      'website_airproof/static/src/scss/primary_variables.scss',
   ],
},
```

通过阅读源代码，可以很容易地发现与选项相关的变量。

```xml
<BuilderSelectItem
   id="'...'"
   title.translate="..."
   actionParam="[
      {
         action: 'websiteConfig',
         actionParam: {
             views: [...],
             vars: { 'header-template': 'sidebar' },
             checkVars: false,
         }
      }
   ]">
   <Img src="'/website_airproof/static/src/img/wbuilder/template-header-opt.svg'" class="'mw-100'" />
</BuilderSelectItem>
```

例如，可以通过`$o-website-value-palettes`映射重写这些变量。

<a id="global"></a>

#### 全局

**声明**

<a id="id3"></a>

`/website_airproof/static/src/scss/primary_variables.scss`

```scss
$o-website-values-palettes: (
   (
      // Templates
      // Colors
      // Fonts
      // Buttons
      // ...
   ),
);
```

该文件必须仅包含SCSS变量和混合的定义和重写。

> **另见**
> [主变量SCSS](https://github.com/odoo/odoo/blob/62cad846a5c8adf52fc0450bc3f5cfd0492d0622/addons/website/static/src/scss/primary_variables.scss#L2096)

#### 字体

您可以在网站上嵌入任何字体。网站构建器会自动使其在字体选择器中可用。

**声明**

`/website_airproof/static/src/scss/primary_variables.scss`

```scss
$o-theme-font-configs: (
   <font-name>: (
      'family': <CSS font family list>,
      'url' (optional): <related part of Google fonts URL>,
      'properties' (optional): (
         <font-alias>: (
            <website-value-key>: <value>,
            ...,
         ),
      ...,
   )
)
```

**使用**

`/website_airproof/static/src/scss/primary_variables.scss`

```scss
$o-website-values-palettes: (
   (
      'font':                             '<font-name>',
      'headings-font':                    '<font-name>',
      'navbar-font':                      '<font-name>',
      'buttons-font':                     '<font-name>',
   ),
);
```

<a id="google-fonts"></a>

##### Google字体

`/website_airproof/static/src/scss/primary_variables.scss`

```scss
$o-theme-font-configs: (
   'Poppins': (
      'family':                         ('Poppins', sans-serif),
      'url':                            'Poppins:400,500',
      'properties' : (
         'base': (
            'font-size-base':           1rem,
         ),
      ),
   ),
);
```

<a id="custom-fonts"></a>

##### 自定义字体

首先，创建一个特定的SCSS文件来声明自定义字体。

`/website_airproof/__manifest__.py`

```python
'assets': {
   'web.assets_frontend': [
      'website_airproof/static/src/scss/fonts.scss',
   ],
},
```

然后，使用`@font-face`规则以允许在网站上加载自定义字体。

`/website_airproof/static/src/scss/fonts.scss`

```scss
@font-face {
   font-family: "My Custom Font", Helvetica, Helvetica Neue, Arial, sans-serif;
   font-weight: 400;
   font-style: normal;
   src: url('/fonts/my-custom-font.woff') format('woff'),
        url('/fonts/my-custom-font.woff2') format('woff2');
}
```

`/website_airproof/static/src/scss/primary_variables.scss`

```scss
$o-theme-font-configs: (
   'Proxima Nova': (
      'family':                         ('Proxima Nova', sans-serif),
      'properties' : (
         'base': (
            'font-size-base':           1rem,
         ),
      ),
   ),
);
```

建议为字体使用`.woff`和／或`.woff2`格式。

<a id="colors"></a>

#### 颜色

网站构建器依赖由五个命名颜色组成的调色板。在主题中定义这些颜色可确保其保持一致。

| 颜色 | 描述 |
|---|---|
| o-color-1 | 主要 |
| o-color-2 | 次要 |
| o-color-3 | 额外（浅色） |
| o-color-4 | 偏白 |
| o-color-5 | 偏黑 |

![主题颜色](https://www.odoo.com/documentation/19.0/_images/theme-colors.png)

**声明**

`/website_airproof/static/src/scss/primary_variables.scss`

```scss
$o-color-palettes: map-merge($o-color-palettes,
   (
      'airproof': (
         'o-color-1':                    #bedb39,
         'o-color-2':                    #2c3e50,
         'o-color-3':                    #f2f2f2,
         'o-color-4':                    #ffffff,
         'o-color-5':                    #000000,
      ),
   )
);
```

将创建的调色板添加到网站构建器提供的调色板列表中。

```scss
$o-selected-color-palettes-names: append($o-selected-color-palettes-names, 'airproof');
```

**使用**

`/website_airproof/static/src/scss/primary_variables.scss`

```scss
$o-website-values-palettes: (
   (
      'color-palettes-name':              'airproof',
   ),
);
```

![Airproof主题颜色](https://www.odoo.com/documentation/19.0/_images/theme-colors-airproof.png)

**颜色组合**

基于先前定义的五色调色板，网站构建器会自动生成五个颜色组合，每个组合为背景、文本、标题、链接、主要按钮和次要按钮定义颜色。用户稍后可以自定义这些颜色。

![主题颜色](https://www.odoo.com/documentation/19.0/_images/theme-colors-big.png)

颜色组合中使用的颜色是可访问的，并且可以通过`$o-color-palettes`使用特定前缀（`o-cc`表示`color combination`）进行重写。

`/website_airproof/static/src/scss/primary_variables.scss`

```scss
$o-color-palettes: map-merge($o-color-palettes,
   (
      'airproof': (

         'o-cc*-bg':                     'o-color-*',
         'o-cc*-text':                   'o-color-*',
         'o-cc*-headings':               'o-color-*',
         'o-cc*-h2':                     'o-color-*',
         'o-cc*-h3':                     'o-color-*',
         'o-cc*-h4':                     'o-color-*',
         'o-cc*-h5':                     'o-color-*',
         'o-cc*-h6':                     'o-color-*',
         'o-cc*-link':                   'o-color-*',
         'o-cc*-btn-primary':            'o-color-*',
         'o-cc*-btn-primary-border':     'o-color-*',
         'o-cc*-btn-secondary':          'o-color-*',
         'o-cc*-btn-secondary-border':   'o-color-*',

      ),
   )
);
```

> **注意**
> 对于每个`o-cc*`，请将`*`替换为与所需颜色组合对应的数字（1-5）。
>
> 默认文本颜色为`o-color-5`。如果背景太暗，它将自动变为`o-color-4`颜色。

> **另见**
> [颜色组合SCSS](https://github.com/odoo/odoo/blob/944d7c8d5d6bf97cba71644b615e081e4fff6595/addons/html_editor/static/src/scss/html_editor.common.scss#L16)

网站构建器会自动生成一个页面来查看主题调色板的颜色组合：[http://localhost:8069/website/demo/color-combinations](http://localhost:8069/website/demo/color-combinations)

<a id="gradients"></a>

#### 渐变

您还可以直接在`primary_variables.scss`文件中为菜单、页眉、页脚和版权栏定义渐变。

**声明**

`/website_airproof/static/src/scss/primary_variables.scss`

```scss
$o-website-values-palettes: (
   (
      'menu-gradient': linear-gradient(135deg, rgb(203, 94, 238) 0%, rgb(75, 225, 236) 100%),
      'header-boxed-gradient': [your-gradient],
      'footer-gradient': [your-gradient],
      'copyright-gradient': [your-gradient],
   ),
);
```

### Bootstrap变量

Odoo默认包含Bootstrap。您可以使用该框架的所有变量和混合。

如果Odoo没有提供您要找的变量，可能存在允许这样做的Bootstrap变量。事实上，所有Odoo布局都遵循Bootstrap结构，并使用Bootstrap组件或其扩展。如果自定义Bootstrap变量，就是为整个用户网站添加通用样式。

使用添加到`_assets_frontend_helpers`资源包的专用文件来重写Bootstrap值，而*不是*`primary_variables.scss`文件。

**声明**

`/website_airproof/__manifest__.py`

```python
'assets': {
   'web._assets_frontend_helpers': [
      ('prepend', 'website_airproof/static/src/scss/bootstrap_overridden.scss'),
   ],
},
```

**使用**

`/website_airproof/static/src/scss/bootstrap_overridden.scss`

```scss
// Typography
$h1-font-size:                 4rem !default;

// Navbar
$navbar-nav-link-padding-x:    1rem!default;

// Buttons + Forms
$input-placeholder-color:      o-color('o-color-1') !default;

// Cards
$card-border-width:            0 !default;
```

该文件必须仅包含SCSS变量和混合的定义和重写。

> **警告**
> 不要重写依赖于Odoo变量的Bootstrap变量。否则，您可能会破坏用户使用网站构建器自定义它们的可能性。
>
> 当一个选项由`primary_variables.scss`中的变量和Bootstrap变量定义时，应始终选择通过主变量进行重写。只有当主变量中不存在任何内容时，才通过`bootstrap_overridden.scss`进行操作。

> **另见**
> [Bootstrap重写SCSS](https://github.com/odoo/odoo/blob/19.0/addons/web/static/lib/bootstrap/scss/_variables.scss)

[http://localhost:8069/website/demo/bootstrap](http://localhost:8069/website/demo/bootstrap)

<a id="font-sizes"></a>

#### 字号

Odoo具有CSS字号类，用于分离样式（字号）和语义（标签和一般样式）。两种逻辑可以结合使用以更加灵活。

> **另见**
> [关于展示标题的Bootstrap文档](https://getbootstrap.com/docs/5.3/content/typography/#display-headings)

<a id="text-style"></a>

##### 文本样式

Odoo的网站构建器允许为文本选择样式。有些仅与标签相关，例如没有任何额外CSS类的`Header`。其他则结合直接应用于其上的标签和样式，例如`Header 1 Display`。

![页眉样式](https://www.odoo.com/documentation/19.0/_images/font-styles.png)

```xml
<!-- h1 with display heading sizes -->
<h1 class="display-1">Heading 1 with Display Heading 1 size</h1>
<h1 class="display-2">Heading 1 with Display Heading 2 size</h1>
<h1 class="display-3">Heading 1 with Display Heading 3 size</h1>
<h1 class="display-4">Heading 1 with Display Heading 4 size</h1>

<!-- Lead text - named "Light" in the dropdown -->
<p class="lead">A text typically used as an introduction.</p>

<!-- Small text -->
<p class="o_small">Body text with a smaller size.</p>
```

##### 尺寸类

尺寸类被添加到目标元素内新创建的`span`标签上（见下面的示例）。

![尺寸类](https://www.odoo.com/documentation/19.0/_images/sizing.png)

<a id="heading-and-body-text"></a>

###### 标题和正文

假设这些类可以应用于任何文本元素，以下以`h2`为例：

```xml
<!-- h2 sized like an h1 -->
<h2><span class="h1-fs">Heading</span></h2>

<!-- h2 sized with other heading sizes -->
<h2><span class="h2-fs">Heading</span></h2>
<h2><span class="h3-fs">Heading</span></h2>
<h2><span class="h4-fs">Heading</span></h2>
<h2><span class="h5-fs">Heading</span></h2>
<h2><span class="h6-fs">Heading</span></h2>

<!-- h2 sized like a normal paragraph (base size, 16px by default) -->
<h2><span class="base-fs">Heading</span></h2>

<!-- h2 sized like a small text (14px by default) -->
<h2><span class="o_small-fs">Heading</span></h2>
```

<a id="display-headings"></a>

###### 展示标题

如果需要更大的标题，Odoo使用Bootstrap的展示标题类，从`display-1`到`6`。

```xml
<h2><span class="display-1-fs">Heading</span></h2>
<h2><span class="display-2-fs">Heading</span></h2>
<h2><span class="display-3-fs">Heading</span></h2>
<h2><span class="display-4-fs">Heading</span></h2>
```

> **注意**
> 网站构建器仅允许用户配置从`Display 1`到`Display 4`的尺寸。您可以设置其他尺寸（`5`和`6`）以在代码中使用它们，但用户无法在网站构建器界面中直接修改它们。

<a id="website-settings"></a>

### 网站设置

与网站相关的全局选项可以通过网站记录按以下结构进行设置。

**声明**

`/website_airproof/data/website.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo noupdate="1">
   <record id="website.default_website" model="website">
      <field name="name">Airproof</field>
      <field name="logo" type="base64" file="website_airproof/static/src/img/content/logo_airproof.png"/>
      <field name="favicon" type="base64" file="website_airproof/static/description/favicon.png" />
      <field name="shop_ppg">18</field>
      <field name="shop_ppr">3</field>
      <field name="shop_gap">16px</field>
      <field name="shop_opt_products_design_classes">
            o_wsale_products_opt_layout_catalog
            o_wsale_products_opt_design_cards
            o_wsale_products_opt_name_color_regular
            o_wsale_products_opt_thumb_cover
            o_wsale_products_opt_img_hover_zoom_out_light
            o_wsale_products_opt_has_cta
            o_wsale_products_opt_actions_onhover
            o_wsale_products_opt_wishlist_fixed
            o_wsale_products_opt_cc
            o_wsale_products_opt_cc1
            o_wsale_products_opt_rounded_2
            o_wsale_products_opt_actions_promote
            o_wsale_products_opt_actions_subtle
            o_wsale_products_opt_name_weight_bold
      </field>
      <field name="cookies_bar" eval="True" />
      <field name="contact_us_button_url">/contact-us</field>
      <field name="social_facebook">https://www.facebook.com/Airproof</field>
      <field name="social_instagram">https://www.instagram.com/airproof</field>
      <field name="social_linkedin">https://www.linkedin.com/company/airproof</field>
      <field name="social_youtube">https://www.youtube.com/c/airproof</field>
   </record>
</odoo>
```

> **另见**
> 来自电子商务应用的[网站模型](https://github.com/odoo/odoo/blob/51036f87a8753c9ecb9cd370342bd38e841c3d2c/addons/website_sale/models/website.py#L116)：
>
> - 以`shop_`为前缀的字段与`/shop`页面配置相关；
> - 以`product_page_`为前缀的字段与产品页面配置相关；
> - “[卡片设计](./building_blocks.md#website-themes-building-blocks-custom-dynamic-products-options)”类在`/shop`页面和动态产品代码片段之间共享。

| 字段 | 描述 |
|---|---|
| name | 网站名称（显示在浏览器中） |
| logo | 徽标路径（先前创建到记录中） |
| favicon | 网站图标路径（先前创建到记录中） |
| shop_ppg | 电子商务中每页显示的产品数量 |
| shop_ppr | 电子商务中每行（在一页中）显示的产品数量 |
| shop_gap | 用于分隔产品网格项目的间距值 |
| shop_opt_products_design_classes | 与产品设计选项相关的CSS类列表。 |
| cookies_bar | 启用／禁用Cookie栏 |
| contact_us_button_url | `Contact us`页面的网址（例如，用于标准页眉模板）。 |
| social_facebook | Facebook个人资料的网址 |
| social_instagram | Instagram个人资料的网址 |
| social_linkedin | LinkedIn公司资料的网址 |
| social_youtube | YouTube频道的网址 |

> **注意**
> `website.default_website`是在仅使用一个网站时始终使用的默认引用。如果数据库中有多个网站，此记录将引用默认网站（第一个）。

<a id="views"></a>

### 视图

对于某些选项，除了网站构建器变量外，还必须激活特定视图。

通过阅读源代码，可以很容易地找到与选项相关的模板。

```xml
<BuilderContext action="'websiteConfig'">
   <BuilderRow label.translate="...">
      <BuilderCheckbox actionParam="{views: ['website.show_website_info']}" />
   </BuilderRow>
</BuilderContext>
```

```xml
<template id="..." inherit_id="..." name="..." active="True"/>
<template id="..." inherit_id="..." name="..." active="False"/>
```

> **另见**
> 在这种情况下，在XML中定义记录时，应优先使用`<template id="...">`语法，而不是`<record id="..." model="ir.ui.view">`语法。
>
> 另见[模板](../../reference/backend/data.md#reference-data-template)，特别是关于`active`值的内容。

<a id="presets"></a>

#### 预设

为了将视图作为预设激活和停用，应将其包含在`presets.xml`文件中。

**使用**

`/website_airproof/data/presets.xml`

```xml
<record id="module.view" model="ir.ui.view">
   <field name="active" eval="False"/>
</record>
```

> **示例**
> **更改菜单项的水平对齐方式**
>
> `/website_airproof/data/presets.xml`
>
> ```xml
<record id="website.template_header_default_align_center" model="ir.ui.view">
   <field name="active" eval="True"/>
</record>
```
>
> 同样的逻辑也可用于其他Odoo应用。
>
> **电子商务-显示产品类别**
>
> `/website_airproof/data/presets.xml`
>
> ```xml
 <record id="website_sale.products_categories" model="ir.ui.view">
    <field name="active" eval="False"/>
 </record>
```
>
> **门户-禁用语言选择器**
>
> `/website_airproof/data/presets.xml`
>
> ```xml
<record id="portal.footer_language_selector" model="ir.ui.view">
   <field name="active" eval="False"/>
</record>
```

## 资源

对于本部分，我们将引用位于web模块中的`assets_frontend`资源包。该资源包指定了在网站前端（公共页面）上加载的资源列表，目标是将您的SCSS和JS文件添加到该资源包中。Website Builder使用其自己的资源包（例如：`website.website_builder_assets`和`website.assets_wysiwyg`）。

这是网站常用资源包的非详尽列表：

| 资源包 | 描述 |
|---|---|
| web._assets_primary_variables | 定义用作所有资源包主主题层的主要SCSS变量（颜色、字体、间距等）。主要用于`primary_variables.scss`文件。 |
| web._assets_secondary_variables | 定义依赖并扩展主要变量的次要SCSS变量。主要用于`secondary_variables.scss`文件。 |
| web._assets_frontend_helpers | 提供要在任何前端SCSS编译之前包含的特定于前端的Bootstrap覆盖。主要用于`bootstrap_overridden.scss`文件。 |
| web.assets_frontend | 提供呈现Odoo前端并与之交互所需的基础资源。您可以添加所有自定义SCSS、JS或客户端QWeb模板。 |
| website.website_builder_assets | 提供加载到Website Builder上下文中的资源，包括编辑模式样式、自定义构建块的自定义方法等）。 |
| web._assets_bootstrap | 如果您需要通过Bootstrap Utilities API扩展Boostrap，例如 |

<a id="styles"></a>

### 样式

Website Builder与Bootstrap一起非常适合定义网站的基本样式。但要设计独特的内容，您应该更进一步。为此，您可以轻松地将任何SCSS文件添加到主题中。

**声明**

/website_airproof/__manifest__.py

```python
'assets': {
   'web.assets_frontend': [
      'website_airproof/static/src/scss/theme.scss',
   ],
},
```

请随意在`theme.scss`文件中重用Bootstrap文件中的变量和Odoo使用的变量。

> **示例**
> `/website_airproof/static/src/scss/theme.scss`
>
> ```javascript
 blockquote {
   border-radius: $rounded-pill;
   color: o-color('o-color-3');
   font-family: o-website-value('headings-font');
 }
```

<a id="interactivity"></a>

### 交互性

Odoo支持三种不同类型的JavaScript文件：

- [纯JavaScript文件](../../reference/frontend/javascript_modules.md#frontend-modules-plain-js)（无模块系统）、
- [原生JavaScript模块](../../reference/frontend/javascript_modules.md#frontend-modules-native-js)和
- [Odoo模块](../../reference/frontend/javascript_modules.md#frontend-modules-odoo-module)（使用自定义模块系统）。

大多数新的Odoo JavaScript代码应使用原生JavaScript模块系统。它更简单，并带来了更好的开发者体验以及与IDE更好集成的优势。

**声明**

/website_airproof/__manifest__.py

```python
'assets': {
   'web.assets_frontend': [
      'website_airproof/static/src/js/theme.js',
   ],
},
```

> **注意**
> 如果您想包含来自外部库的文件，可以将它们添加到模块的`/lib`文件夹中。

- 使用代码检查工具（[ESLint](https://github.com/odoo/odoo/blob/19.0/addons/web/tooling/_eslintrc.json)，…）。
- 始终添加压缩后的JavaScript库
- 在您用JavaScript定位的元素上使用带`js_`前缀的CSS类。
- 变量和函数应使用*camelCased*（`myVariable`）而不是*snake_cased*（`my_variable`）。
- JavaScript类使用*PascalCase*（`MyClass`）。
- 不要将变量命名为`event`；请改用`ev`。这是为了避免在非Chrome浏览器上出现错误，因为Chrome会神奇地分配一个全局`event`变量（因此，如果您在未声明的情况下使用`event`变量，它在Chrome上可以正常工作，但在其他所有浏览器上都会崩溃）。
- 使用严格比较（`===`而不是`==`）。
- 对所有字符串使用双引号（例如`"Hello"`、`".x_nav_item"`）。
- 如果您正在使用原生标准JS函数（`start()`、`willStart()`、`cleanForSave()`等），请确保调用父实现（例如，`super.start(...arguments)`；检查在标准代码中是否有必要）。

> **另见**
> - [Odoo JavaScript编码指南](https://github.com/odoo/odoo/wiki/Javascript-coding-guidelines)
> - [Odoo JavaScript框架概述](../../reference/frontend/javascript_reference.md)
> - [Odoo Experience分享：像专业设计师一样使用Website Builder的最佳实践](https://www.youtube.com/watch?v=-YPy5GqmUbc&ab_channel=Odoo)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/theming.html
