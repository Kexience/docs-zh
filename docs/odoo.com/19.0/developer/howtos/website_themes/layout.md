---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/layout.html
source_hash: sha256:224a03a30113e6c6954f54cae6b5bbc93cf8fdd675b214ed7a1f450a03efd277
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 布局

在本章中，您将学习如何：

- 创建自定义页眉。
- 创建自定义页脚。
- 修改标准模板。
- 添加版权部分。
- 改进网站的响应能力。

<a id="default"></a>

## 默认

Odoo页面结合了跨页面元素和独特元素。跨页面元素在每个页面上都相同，而独特元素仅与特定页面相关。默认情况下，页面有两个跨页面元素，即页眉和页脚，以及一个包含该页面特定内容的独特主元素。

```xml
<div id="wrapwrap">
   <header/>
      <main>
         <div id="wrap" class="oe_structure">
            <!-- Page Content -->
         </div>
      </main>
   <footer/>
</div>
```

任何Odoo XML文件都以编码声明开头。在此之后，您必须将代码写在`<odoo>`标签内。

```xml
<?xml version="1.0" encoding="utf-8" ?>
<odoo>
   ...
</odoo>
```

> **注意**
> 使用精确的模板名称对于快速查找所有模块中的信息非常重要。模板名称应仅包含小写字母数字字符和下划线。
>
> 始终在文件末尾添加一个空行。这可以通过配置您的IDE自动完成。

## XPath

XPath（XML路径语言）是一种表达式语言，使您能够轻松浏览XML文档中的元素和属性。XPath用于扩展标准Odoo模板。

视图按以下方式编码。

```xml
<template id="..." inherit_id="..." name="...">
   <!-- Content -->
</template>
```

| 属性 | 描述 |
|---|---|
| id | 已修改视图的ID |
| inherited_id | 标准视图的ID（使用以下模式：`module.template`） |
| name | 已修改视图的人可读名称 |

对于每个XPath，您需要修改两个属性：**expression**和**position**。

> **示例**
> <a id="id3"></a>
>
> `/website_airproof/views/website_templates.xml`
>
> ```xml
<template id="layout" inherit_id="website.layout" name="Welcome Message">
   <xpath expr="//header" position="before">
      <!-- Content -->
   </xpath>
</template>
```
>
> 此XPath在页面内容正前方添加一条欢迎消息。

> **警告**
> 替换默认元素的属性时请小心。由于您的主题扩展了默认主题，您的更改将优先于任何未来的Odoo更新。

> **注意**
> - 每次创建新模板或记录时，都应更新您的模块。
> - 继承视图的*XML IDs*应使用与原始记录相同的*ID*。这有助于一目了然地找到所有继承关系。由于最终的*XML IDs*带有创建它们的模块的前缀，因此不存在重叠。

<a id="expressions"></a>

### 表达式

XPath使用路径表达式来选择XML文档中的节点。在表达式内部使用选择器来定位正确的元素。最有用的选择器列在下面。

| 后代选择器 | 描述 |
|---|---|
| / | 从根节点开始选择。 |
| // | 从当前节点开始选择文档中与选择匹配的节点，无论它们位于何处。 |

| 属性选择器 | 描述 |
|---|---|
| * | 选择任何XML标签。如果选择需要更精确，可以将`*`替换为特定标签。 |
| *[@id=”id”] | 选择特定ID。 |
| *[hasclass(“class”)] | 选择特定类。 |
| *[@name=”name”] | 选择具有特定名称的标签。 |
| *[@t-call=”t-call”] | 选择特定t-call。 |

<a id="position"></a>

### 位置

位置定义代码在模板内的放置位置。可能的值列在下面：

| 位置 | 描述 |
|---|---|
| replace | 将目标节点替换为XPath内容。 |
| inside | 在目标节点内添加XPath内容。 |
| before | 在目标节点之前添加XPath内容。 |
| after | 在目标节点之后添加XPath内容。 |
| attributes | 在属性内添加XPath内容。 |

> **示例**
> 此XPath删除带有`.breadcrumb`类的第一个元素。
>
> ```xml
<xpath expr="//*[hasclass('breadcrumb')]" position="replace"/>
```
>
> 此XPath在`<ul>`元素的最后一个子元素之后添加一个额外的`<li>`元素。
>
> ```xml
<xpath expr="//ul" position="inside">
   <li>Last element of the list</li>
</xpath>
```
>
> 此XPath在作为`<header>`直接子元素的`<nav>`之前添加一个`<div>`。
>
> ```xml
<xpath expr="//header/nav" position="before">
   <div>Some content before the header</div>
</xpath>
```
>
> 此XPath删除页眉的类属性中的`x_airproof_header`。在这种情况下，您无需使用`separator`属性。
>
> ```xml
<xpath expr="//header" position="attributes">
   <attribute name="class" remove="x_airproof_header" />
</xpath>
```
>
> 此XPath在页眉的类属性中添加`x_airproof_header`。您还需要定义一个`separator`属性，以便在您添加的类之前添加一个空格。
>
> ```xml
<xpath expr="//header" position="attributes">
   <attribute name="class" add="x_airproof_header" separator=" " />
</xpath>
```
>
> `This XPath moves the element with .o_footer_scrolltop_wrapper class before the element with the`
>
> `footer` ID attribute.
>
> ```xml
<xpath expr="//div[@id='footer']" position="before">
   <xpath expr="//div[@id='o_footer_scrolltop_wrapper']" position="move" />
</xpath>
```

在另一个XPath内使用`move`指令会迫使您仅使用这种指令。

> **示例**
> ```xml
<xpath expr="//*[hasclass('o_wsale_products_main_row')]" position="before">
   <xpath expr="//t[@t-if='opt_wsale_categories_top']" position="move" />
</xpath>
<xpath expr="//*[hasclass('o_wsale_products_main_row')]" position="before">
   <div><!-- Content --></div>
</xpath>
```
>
> ```xml
<xpath expr="//*[hasclass('o_wsale_products_main_row')]" position="before">
   <xpath expr="//t[@t-if='opt_wsale_categories_top']" position="move" />
   <div><!-- Content --></div>
</xpath>
```

> **另见**
> 您可以在此[备忘单](https://devhints.io/xpath)中找到有关XPath的更多信息。

<a id="qweb"></a>

## QWeb

QWeb是Odoo使用的主要模板引擎。它是一种XML模板引擎，主要用于生成HTML片段和页面。

`t-call`指令可以接收参数：

```xml
<!-- Old way -->
<t t-call="portal.user_dropdown">
   <t t-set="_icon" t-value="True" />
   <t t-set="_item_class" t-valuef="dropdown" />
</t>

<t t-call="website.layout">
   <t t-set="additional_title">My page title</t>
</t>

<!-- New way (Parametric) -->
<t t-call="portal.user_dropdown"
   _icon="true"
   _item_class.f="dropdown" />

<t t-call="website.layout"
   additional_title.translate="My page title" />
```

| 属性（示例） | 描述 |
|---|---|
| `_icon="true"` | 传递原始值（此处为设置为`true`的布尔值） |
| `_item_class.f="dropdown"` | 以字符串形式传递值 |
| `additional_title.translate="My page title"` | 以字符串形式传递值 |

> **另见**
> [QWeb模板文档](../../reference/frontend/qweb.md)。

## 自定义字段

根据您的需求，您可以创建自定义字段以将数据保存在数据库中。

<a id="declaration"></a>

### 声明

首先，创建一个记录来声明该字段。此字段必须链接到现有模型。

`/website_airproof/data/fields.xml`

```xml
<record id="x_post_category" model="ir.model.fields">
   <field name="name">x_post_category</field>
   <field name="field_description">...</field>
   <field name="ttype">html</field>
   <field name="state">manual</field>
   <field name="index">0</field>
   <field name="model_id" ref="website_blog.model_blog_post" />
</record>
```

> **注意**
> 也可以（建议）通过[使用Python的模型](https://www.odoo.com/documentation/19.0/developer/tutorials/getting_started/04_basicmodel.html#model-fields)创建字段。

<a id="back-end"></a>

### 后端

通过XPath将该字段添加到相关视图中。因此，用户可以在界面中看到该字段并随后填写。

`/website_airproof/views/backend/website_blog_views.xml`

```xml
<record id="view_blog_post_form_category" model="ir.ui.view">
   <field name="name">view_blog_post_form_category</field>
   <field name="model">blog.post</field>
   <field name="inherit_id" ref="website_blog.view_blog_post_form" />
   <field name="arch" type="xml">
      <xpath expr="//field[@name='blog_id']" position="before">
         <field name="x_post_category" string="..." placeholder="..." />
      </xpath>
   </field>
</record>
```

<a id="front-end"></a>

### 前端

字段值可以通过像这样调用`model_name.field_name`显示在页面的某处：

`/website_airproof/views/website_blog_templates.xml`

```xml
<h1 t-field="blog_post.x_post_category" />
```

## 背景

您可以将颜色或图像定义为网站的背景。

<a id="colors"></a>

### 颜色

`/website_airproof/static/src/scss/primary_variables.scss`

```scss
$o-color-palettes: map-merge($o-color-palettes,
   (
      'airproof': (
         'o-cc1-bg':                     'o-color-5',
         'o-cc5-bg':                     'o-color-1',
      ),
    )
);
```

<a id="image-pattern"></a>

### 图像／图案

`/website_airproof/static/src/scss/primary_variables.scss`

```scss
$o-website-values-palettes: (
   (
      'body-image': '/website_airproof/static/src/img/background-lines.svg',
      'body-image-type': 'image' or 'pattern'
   )
);
```

## 页眉

默认情况下，页眉包含两个不同的模板（桌面端和移动端），显示主导航、公司徽标和其他可选元素（行动号召、语言选择器等）。根据情况，选择使用标准模板启用／禁用现有元素，或构建全新的自定义模板。

<a id="standard"></a>

### 标准

Odoo网站构建器区分桌面端模板和移动端模板，以便于根据设备调整用户体验。

<a id="desktop-template"></a>

#### 桌面端模板

启用其中一个页眉默认模板。

> **重要**
> 不要忘记您可能需要先禁用活动的页眉模板。
>
> > **示例**
> > `/website_aiproof/data/presets.xml`
> >
> > ```xml
<record id="website.template_header_default" model="ir.ui.view">
   <field name="active" eval="False" />
</record>
```

在`primary_variables.scss`文件中明确设置所需的模板。

`/website_airproof/static/src/scss/primary_variables.scss`

```scss
$o-website-values-palettes: (
   (
      'header-template': 'stretch',
   ),
);
```

`/website_airproof/data/presets.xml`

```xml
<record id="website.template_header_stretch" model="ir.ui.view">
   <field name="active" eval="True" />
</record>
```

<a id="mobile-template"></a>

#### 移动端模板

每个页眉模板都附带`template_header_mobile`模板，以确保在所有设备上获得无缝的用户体验。

> **另见**
> [Odoo的Git仓库上的移动端页眉模板](https://github.com/odoo/odoo/blob/e9c9f0ca0a54b9ca966451d12b7eecc6b9a7d6e0/addons/website/views/website_templates.xml#L383)

<a id="custom"></a>

### 自定义

创建您自己的模板并将其添加到列表中。

> **重要**
> 不要忘记在启用自定义模板之前，您可能需要先禁用活动的页眉模板。

**选项**

使用以下代码在网站构建器上为您的新自定义页眉添加一个选项。

`/website_airproof/static/src/website_builder/header_template_option.xml`

```xml
<t t-name="website_airproof.HeaderTemplateOption" t-inherit="website.HeaderTemplateOption" t-inherit-mode="extension">
   <xpath expr="//BuilderRow[@label.translate='Template']//BuilderSelect" position="inside">
      <BuilderSelectItem
         id="'header_airproof_opt'"
         title.translate="Airproof"
         actionParam="[
            {
               action: 'websiteConfig',
               actionParam: {
                  views: ['website_airproof.header'],
                  vars: { 'header-template': 'airproof' },
                  checkVars: false,
               },
            },
         ]">
         <Img src="'/website_airproof/static/src/img/wbuilder/template-header-opt.svg'" attrs="{ style: 'width: calc(100% - 0.5rem);' }" />
      </BuilderSelectItem>
   </xpath>
 </t>
```

| 属性 | 描述 |
|---|---|
| views | 要启用的模板 |
| vars | 赋予变量的名称（与`primary_variables.scss`中使用的名称相同） |
| checkVars | 确定是否比较`vars`以设置选项状态。 |
| src (in `Img`) | 在网站构建器的模板选择中显示的自定义模板的缩略图 |

现在将此文件添加到`__manifest__.py`中的资源包`website.website_builder_assets`中，并在Odoo SASS变量中明确将自定义模板定义为页眉模板。

`/website_airproof/static/src/scss/primary_variables.scss`

```scss
$o-website-values-palettes: (
   (
      'header-template': 'airproof',
   ),
);
```

**模板**

`/website_airproof/views/website_templates.xml`

```xml
<template id="header" inherit_id="website.layout" name="Airproof - Header" active="True">
   <xpath expr="//header//nav" position="replace">
      <!-- Static Content -->
      <!-- Components -->
      <!-- Editable areas -->
   </xpath>
</template>
```

不要忘记相应地调整`template_header_mobile`，以保持桌面端和移动端之间的一致性：

`website_airproof/views/website_templates.xml`

```xml
<template id="template_header_mobile" inherit_id="website.template_header_mobile" name="Airproof - Template Header Mobile">
   <!-- Xpaths -->
</template>
```

### 组件

在自定义页眉中，您可以使用来自QWeb的`t-call`指令调用多个子模板：

<a id="logo"></a>

#### 徽标

```xml
<t t-call="website.placeholder_header_brand"
   _link_class.f="..." />
```

> **重要**
> 不要忘记在数据库中[创建网站徽标的记录](./media.md#website-themes-media-images-use-logo)徽标。

<a id="menu"></a>

#### 菜单

```xml
<t t-foreach="website.menu_id.child_id" t-as="submenu">
   <t t-call="website.submenu"
      item_class.f="nav-item"
      link_class.f="nav-link" />
</t>
```

<a id="sign-in"></a>

#### 登录

```xml
<t t-call="portal.placeholder_user_sign_in"
   _item_class.f="nav-item"
   _link_class.f="nav-link" />
```

<a id="user-dropdown"></a>

#### 用户下拉菜单

```xml
<t t-call="portal.user_dropdown"
   _user_name="true"
   _icon="false"
   _avatar="false"
   _item_class.f="nav-item dropdown"
   _link_class.f="nav-link"
   _dropdown_menu_class.f="..." />
```

<a id="language-selector"></a>

#### 语言选择器

```xml
<t t-call="website.placeholder_header_language_selector"
   _div_classes.f="..." />
```

<a id="call-to-action"></a>

#### 行动号召

```xml
<t t-call="website.placeholder_header_call_to_action"
   _div_classes.f="..." />
```

<a id="navbar-toggler"></a>

#### 导航栏切换器

```xml
<t t-call="website.navbar_toggler"
   _toggler_class.f="..." />
```

> **另见**
> 您可以添加[页眉叠加](./pages.md#website-themes-pages-theme-pages-header-overlay)以将页眉定位在页面内容之上。这必须在每个页面上单独完成。

## 页脚

默认情况下，页脚包含一个带有一些静态内容的部分。您可以轻松添加新元素或创建自己的模板。

<a id="website-themes-layout-footer-standard"></a>

### 标准

启用其中一个默认页脚模板。

> **重要**
> 不要忘记您可能需要先禁用活动的页脚模板。
>
> > **示例**
> > `/website_aiproof/data/presets.xml`
> >
> > ```xml
<record id="website.footer_custom" model="ir.ui.view">
   <field name="active" eval="False" />
</record>
```

`/website_airproof/static/src/scss/primary_variables.scss`

```scss
$o-website-values-palettes: (
   (
      'footer-template': 'Links',
   ),
);
```

`/website_airproof/data/presets.xml`

```xml
<record id="website.template_footer_links" model="ir.ui.view">
   <field name="active" eval="True" />
</record>
```

<a id="website-themes-layout-footer-custom"></a>

### 自定义

创建您自己的模板并将其添加到列表中。不要忘记您可能需要先禁用活动的页脚模板。

**选项**

`/website_airproof/static/src/website_builder/footer_option_plugin.js`

```js
import { Plugin } from "@html_editor/plugin";
import { registry } from "@web/core/registry";
import { _t } from "@web/core/l10n/translation";
import { FooterTemplateChoice } from "@website/builder/plugins/options/footer_template_option";

export class AirproofFooterOptionPlugin extends Plugin {
   static id = "airproofFooterOption";
   resources = {
      footer_templates_providers: () => [
         {
            key: "airproof",
            Component: FooterTemplateChoice,
            props: {
               title: _t("Airproof"),
               view: "website_airproof.footer",
               varName: "airproof",
               imgSrc: "/website_airproof/static/src/img/wbuilder/template-footer-opt.svg",
            },
         },
      ],
   };
}

registry.category("website-plugins").add(AirproofFooterOptionPlugin.id, AirproofFooterOptionPlugin);
```

| 属性 | 描述 |
|---|---|
| title | 模板的显示标题 |
| view | 已启用的模板。 |
| varName | 在`primary_variables.scss`中`footer-template`下使用的值。 |
| imgSrc | 在网站构建器的模板选择中显示的自定义模板的缩略图 |

将其添加到`__manifest__.py`中的资源包`website.website_builder_assets`中。

**声明**

`/website_airproof/static/src/scss/primary_variables.scss`

```scss
$o-website-values-palettes: (
   (
      'footer-template': 'airproof',
   ),
);
```

**模板**

`/website_airproof/views/website_templates.xml`

```xml
 <template id="footer" inherit_id="website.layout" name="Airproof - Footer" active="True">
   <xpath expr="//div[@id='footer']" position="replace">
      <div id="footer" class="oe_structure oe_structure_solo" t-ignore="true" t-if="not no_footer">
         <!-- Content -->
      </div>
   </xpath>
 </record>
```

<a id="copyright"></a>

## 版权

目前版权栏仅有一个可用模板。

要替换内容或修改其结构，您可以将自己的代码添加到以下XPath中。

`/website_airproof/views/website_templates.xml`

```xml
<template id="copyright" inherit_id="website.layout">
   <xpath expr="//div[hasclass('o_footer_copyright')]" position="replace">
      <div class="o_footer_copyright" data-name="Copyright">
         <!-- Content -->
      </div>
   </xpath>
</template>
```

<a id="drop-zone"></a>

## 拖放区

您无需定义页面的完整布局，而是可以创建构建块（片段），并让用户选择将其拖放到何处，从而自行创建页面布局。我们称之为*模块化设计*。

您可以定义一个用户可以用片段填充的空区域。

```xml
<div id="oe_structure_layout_01" class="oe_structure" />
```

| 类 | 描述 |
|---|---|
| oe_structure | 为用户定义拖放区。 |
| oe_structure_solo | 此区域中只能放置一个片段。 |
| oe_structure_not_nearest | 如果将构建块放置在具有此类的拖放区之外，则该块将被移动到最近的拖放区中。 |

您还可以用您的内容填充现有的拖放区。

```xml
<template id="oe_structure_layout_01" inherit_id="..." name="...">
   <xpath expr="//*[@id='oe_structure_layout_01']" position="replace">
      <div id="oe_structure_layout_01" class="oe_structure oe_structure_solo">
         <!-- Content -->
      </div>
   </xpath>
</template>
```

## 响应式

Odoo总体上依赖于Bootstrap框架，该框架简化了网站在桌面端和移动端的响应能力。您主要可以在3个方面采取措施：

1. 根据设备自动计算的字体大小
2. 桌面端的列大小（列在移动端会自动堆叠）
3. 可见性条件（在桌面端／移动端显示／隐藏某些内容）

> **另见**
> - [关于显示属性的Bootstrap文档](https://getbootstrap.com/docs/5.3/utilities/display/)

<a id="font-sizes"></a>

### 字体大小

在Bootstrap 5中，默认启用响应式字体大小，允许文本在不同设备和视口大小之间更自然地缩放（依赖于`$enable-rfs`变量）。

> **另见**
> - [关于响应式字体大小的Bootstrap文档](https://getbootstrap.com/docs/5.3/getting-started/rfs/)

<a id="column-sizes"></a>

### 列大小

Bootstrap使用由行和列组成的网格来布局页面。得益于此结构，列在移动端和桌面端可以具有不同的大小。在此版本中，网站构建器允许设置移动端大小（例如`col-12`）和桌面端大小（例如`col-lg-4`），但不允许设置中等断点（例如`col-md-4`）。

> **警告**
> 可以设置中等大小，但最终用户无法在网站构建器中编辑它们。

> **另见**
> - [关于响应式断点的Bootstrap文档](https://getbootstrap.com/docs/5.3/layout/breakpoints/)
> - [关于网格的Bootstrap文档](https://getbootstrap.com/docs/5.3/layout/grid/)

<a id="visibility-conditions"></a>

### 可见性条件

`In the Odoo Website Builder, entire sections or specific columns can be hidden on mobile or desktop.`

此功能利用Bootstrap以及Odoo特定类：

- `o_snippet_mobile_invisible`
- `o_snippet_desktop_invisible`

在桌面端隐藏一个部分：

```xml
<section
   class="s_text_block o_cc o_cc1 o_colored_level pt16 pb16 d-lg-none o_snippet_desktop_invisible"
   data-snippet="s_text_block"
   data-name="Text">
   <!-- Content -->
</section>
```

在移动端隐藏一列：

```xml
<section
   class="s_text_block o_cc o_cc1 o_colored_level pt16 pb16"
   data-snippet="s_text_block"
   data-name="Text">
   <div class="container s_allow_columns">
      <div class="row">
         <div class="col-12 col-lg-6 d-none d-lg-block o_snippet_mobile_invisible">
            Column 1
         </div>
         <div class="col-12 col-lg-6">
            Column 2
         </div>
      </div>
   </div>
</section>
```

| 类 | 描述 |
|---|---|
| o_snippet_mobile_invisible | 它告诉网站构建器该元素已隐藏并正在使用可见性条件选项。 |
| o_snippet_desktop_invisible | 它告诉网站构建器该元素已隐藏**在桌面端**并正在使用可见性条件选项。 |
| d-none | 在所有情况下隐藏该元素。 |
| d-lg-block | 从“large”断点开始（在桌面端）显示该元素。 |

> **重要**
> `o_snippet_mobile_invisible / o_snippet_desktop_invisible classes have to be specified to keep`
>
> 可见性条件选项才能正常工作。即使某个元素在桌面端隐藏，网站构建器也会显示这些元素的列表，允许最终用户强制显示该元素并对其进行编辑，而无需在移动端和桌面端模式之间切换。
>
> ![在当前设备上强制显示隐藏的元素。](https://www.odoo.com/documentation/19.0/_images/screenshot-visibility.png)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/layout.html
