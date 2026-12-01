---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/pages.html
source_hash: sha256:21a9d4b53d5b35bed01bb10013df52b23fc0c696e5f39ffe18fa1c8cddc78882
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 页面

在本章中，您将学习如何声明静态页面。

<a id="default-pages"></a>

## 默认页面

在Odoo中，网站附带一些默认静态页面（首页、联系我们、404等）。它们按以下方式构建。

<a id="id1"></a>

`/website/data/website_data.xml`

```xml
<template id="website.homepage" name="Home">
   <t t-call="website.layout"
      pageName.f="homepage">
      <div id="wrap" class="oe_structure oe_empty" />
   </t>
</template>
```

每个默认页面都是一个模板，其自身内容保存在一条记录中。这就是[自定义页面在记录内创建](#website-themes-pages-theme-pages)的原因。

`<t-call='website.layout'>`有一些可设置的变量：

定义元标题。

```xml
<t t-call="website.layout"
   additional_title.translate="My Page Title">
   <div id="wrap" class="oe_structure oe_empty" />
</t>
```

由于`t-call`接受参数，这些参数可以作为变量、字符串（`*.f`）或可翻译字符串（`*.translate`）传递。

定义元描述。

```xml
<t t-call="website.layout"
   meta_description.translate="This is the description of the page that will appear on Search
   Engines.">
   <div id="wrap" class="oe_structure oe_empty" />
</t>
```

向页面添加CSS类。

```xml
<t t-call="website.layout"
   pageName.f="homepage">
   <div id="wrap" class="oe_structure oe_empty" />
</t>
```

如有需要，停用默认页面。

<a id="id2"></a>

`/website_airproof/data/pages/home.xml`

```xml
<record id="website.homepage" model="ir.ui.view">
    <field name="active" eval="False" />
</record>
```

<a id="id3"></a>

`/website_airproof/data/pages/contactus.xml`

```xml
<record id="website.contactus" model="ir.ui.view">
    <field name="active" eval="False" />
</record>
```

或者，使用XPath替换这些页面的默认内容。

`/website_airproof/data/pages/404.xml`

```xml
<template id="404" inherit_id="http_routing.404">
   <!-- Change the meta title parameter through the t-call -->
   <xpath position="attributes" expr="//t[@t-call='web.frontend_layout">
      <attribute name="additional_title.translate">404 - Not found</attribute>
   </xpath>
   <!-- Replace the default content -->
   <xpath expr="//*[@id='wrap']" position="replace">
      <div id="wrap" class="oe_structure">
         <!-- Content -->
      </div>
   </xpath>
</template>
```

> **另见**
> - [Odoo搜索引擎优化文档](https://www.odoo.com/documentation/19.0/applications/websites/website/structure/seo.html)

## 主题页面

您可以向网站添加任意数量的页面。不要定义`<template>`，而是创建页面记录。

**声明**

`/website_airproof/data/pages/about_us.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo noupdate="1">
   <record id="page_about_us" model="website.page">
      <field name="name">About us</field>
      <field name="is_published" eval="True" />
      <field name="key">website_airproof.page_about_us</field>
      <field name="url">/about-us</field>
      <field name="website_id" eval="1" />
      <field name="type">qweb</field>
      <field name="arch" type="xml">
         <t t-name="website_airproof.page_about_us">
            <t t-call="website.layout">
               <div id="wrap" class="oe_structure">
                  <!-- Content -->
               </div>
            </t>
         </t>
      </field>
   </record>
</odoo>
```

要将该页面设为主页，请设置以下字段：

```xml
<field name="is_homepage" eval="True" />
```

页眉和页脚默认可见，但可以通过将`header_visible`和／或`footer_visible`字段设为`false`，在特定页面上隐藏它们。这样它们在视觉上被隐藏，但仍存在于DOM中。两者都可以通过网站构建器重新显示，就像任何隐藏在可见性条件下的隐藏元素一样。

```xml
<field name="header_visible" eval="False" />
<field name="footer_visible" eval="False" />
```

可以通过启用此视图，在所有页面上隐藏页眉（另见：[预设](./theming.md#theming-module-views-presets)）：

`/website_airproof/data/presets.xml`

```xml
<record id="website.option_layout_hide_header" model="ir.ui.view">
   <field name="active" eval="True" />
</record>
```

在模块上下文中，上面创建的记录默认在数据库中可用的每个网站上都可用。最好指定页面可被找到的网站的`website_id`。

| 字段 | 描述 |
|---|---|
| name | 页面名称（人类可读）。 |
| is_published | 定义页面是否已发布（访客可见）。 |
| key | 视图键（必须唯一） |
| url | 可访问该页面的相对路径。 |
| type | 视图类型 |
| arch | 视图架构（页面的标记） |

使用`<t t-call="website.layout">`，您可以在代码中使用Odoo默认页面布局。

<a id="noupdate-attribute"></a>

### `noupdate`属性

此属性可防止数据被覆盖。它可以添加到包裹要保护的若干记录的`data`标签上，也可以添加到`odoo`tag`上，以保护文件中声明的所有记录。

保护文件中的所有记录：

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo noupdate="1">
   <record id="menu_company" model="website.menu">
      <!-- Fields -->
   </record>
   <record id="menu_faq" model="website.menu">
      <!-- Fields -->
   </record>
</odoo>
```

保护文件中的特定记录：

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
   <record id="menu_company" model="website.menu">
      <!-- Fields -->
   </record>

   <data noupdate="1">
      <record id="menu_faq" model="website.menu">
         <!-- Fields -->
      </record>
      <record id="menu_legal" model="website.menu">
         <!-- Fields -->
      </record>
   </data>
</odoo>
```

**用例**

模块中创建了多个静态页面。该模块已安装在数据库上，最终用户已更新了其中一些页面。必须对静态页面应用一些错误修复，同时避免丢失最终用户所做的任何更改。

**问题**

如果在数据库上更新模块，模块中声明的每条记录都将覆盖数据库中已存在的记录，即使最终用户已更改了其中一些记录。

**解决方案**

通过将记录（或文件中声明的所有记录）包裹在`<data noupdate="1"></data>`标签中，所声明的记录在模块首次安装时创建，但在模块更新后不再更新。

如果记录已被手动删除（例如：菜单项），会发生什么？

系统会检测到该记录不存在，并将重新创建它。

这种方法仅对静态页面记录有效吗？

当然不是。从技术上讲，它可用于每种类型的记录。

<a id="header-overlay"></a>

### 页眉叠加

使页眉背景透明，并使其悬浮在页面内容之上。

```xml
<field name="header_overlay" eval="True"/>
```

![页眉叠加](https://www.odoo.com/documentation/19.0/_images/header-overlay.png)

> **注意**
> 要创建静态页面的内容，请使用Odoo的方式，以保持可通过网站构建器编辑。请注意，Odoo利用了Bootstrap框架（5.3）。
>
> 查找可用的类和组件：
>
> - [Bootstrap速查表](https://getbootstrap.com/docs/5.3/examples/cheatsheet/)
> - [Bootstrap文档](https://getbootstrap.com/docs/5.3/getting-started/introduction/)

<a id="page-templates"></a>

### 页面模板

创建可从新建页面对话框窗口中获得的预设静态页面模板。

**声明**

页面模板必须通过`new_page_templates`和`new_page_template_templates.xml`在模块的`__manifest__.py`中定义：

`/website_airproof/__manifest__.py`

```python
{
   'name': 'Airproof Theme',
   'description': '...',
   'category': 'Website/Theme',
   'version': '19.0.0.0',
   'author': '...',
   'license': '...',
   'depends': ['website'],
   'data': [
      # ...
      'views/new_page_template_templates.xml'
   ],
   'assets': {
      # ...
   },
   'new_page_templates': {
      'airproof': {
         'faq': ['s_airproof_text_block_h1', 's_title', 's_faq_collapse', 's_call_to_action']
   }
}
```

**模板**

然后，您必须使用基于`__manifest__.py`中层次结构的特定命名约定创建模板。在本例中，名称为`new_page_template_sections_airproof_faq`。此模板中调用的构建块与标准构建块完全相同，只是第一个已“即时”调整。

创建标准`s_text_block`的新实例（`primary`属性很重要）并应用一些调整：

`/website_airproof/views/new_page_template_templates.xml`

```xml
<template id="s_airproof_text_block_h1" inherit_id="website.s_text_block" primary="True">
   <xpath expr="//div[hasclass('container')]|//div[hasclass('o_container_small')]" position="replace">
      <div class="container s_allow_columns">
            <h1 class="display-1">FAQ - Help</h1>
      </div>
   </xpath>
</template>
```

为页面模板实例化每个构建块（无论是否修改）：

`/website_airproof/views/new_page_template_templates.xml`

```xml
<template id="new_page_template_airproof_faq_s_text_block_h1" inherit_id="website_airproof.s_airproof_text_block_h1" primary="True" />
<template id="new_page_template_airproof_faq_s_title" inherit_id="website.s_title" primary="True" />
<template id="new_page_template_airproof_faq_s_faq_collapse" inherit_id="website.s_faq_collapse" primary="True" />
<template id="new_page_template_airproof_faq_s_call_to_action" inherit_id="website.s_call_to_action" primary="True" />
```

然后，如上所述，使用`#wrap`内的一些`t-snippet-call`创建页面模板：

`/website_airproof/views/new_page_template_templates.xml`

```xml
<template id="new_page_template_sections_airproof_faq" name="Airproof - New Page Template FAQ">
   <div id="wrap">
      <t t-snippet-call="website_airproof.new_page_template_airproof_faq_s_text_block_h1" />
      <t t-snippet-call="website_airproof.new_page_template_airproof_faq_s_title" />
      <t t-snippet-call="website_airproof.new_page_template_airproof_faq_s_faq_collapse" />
      <t t-snippet-call="website_airproof.new_page_template_airproof_faq_s_call_to_action" />
   </div>
</template>
```

页面模板创建后，创建自定义分组并将其添加到现有分组中。在下方查找现有分组列表：

`/website/views/new_page_template_templates.xml`

```xml
<template id="new_page_template_groups">
   <div id="basic">Basic</div>
   <div id="about">About</div>
   <div id="landing">Landing Pages</div>
   <div id="gallery">Gallery</div>
   <div id="services">Services</div>
   <div id="pricing">Pricing Plans</div>
   <div id="team">Team</div>
</template>
```

可随意向列表中添加自定义分组：

`/website_airproof/views/new_page_template_templates.xml`

```xml
<template id="new_page_template_groups" inherit_id="website.new_page_template_groups" name="Airproof - New Page Template Groups">
   <xpath expr="//div[@id='custom']" position="after">
      <div id="airproof">Airproof</div>
   </xpath>
</template>
```

![现有静态页面模板列表](https://www.odoo.com/documentation/19.0/_images/new-page-template.png)

> **另见**
> [通过修改自定义模板的构建块进一步深入](https://github.com/odoo/odoo/blob/dce21789ec4c9e5accdc4de90a98c65444896207/addons/website/views/new_page_template_templates.xml#L38)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/pages.html
