---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/navigation.html
source_hash: sha256:9edca96798865412e2c6383bbac9579fc3c27365426aa6a01f58519c85c7bb86
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

<a id="navigation"></a>

# 导航

您可以使用网站构建器轻松修改导航，以满足您的需求。

在本章中，您将学习如何：

- 删除和创建菜单项。
- 创建下拉菜单。
- 创建巨型菜单。

<a id="default"></a>

## 默认

Odoo会根据您安装的应用自动生成一些基本菜单项。例如，网站应用会向主菜单添加两个项目。这些项目链接到页面，这些页面也会自动创建。

删除默认菜单项。

<a id="id1"></a>

`/website_airproof/data/menu.xml`

```xml
<!-- Delete: Contact us and Shop menu items -->
<delete
   model="website.menu"
   search="[('url','in', ['/contactus', '/shop']), ('website_id', '=', 1)]" />
```

## 菜单项

**声明**

<a id="id2"></a>

`/website_airproof/data/menu.xml`

```xml
<record id="menu_about_us" model="website.menu">
    <field name="name">About us</field>
    <field name="url">/about-us</field>
    <field name="parent_id" search="[
        ('url', '=', '#'),
        ('website_id', '=', 1)]" />
    <field name="website_id">1</field>
    <field name="sequence" type="int">10</field>
</record>
```

| 字段 | 描述 |
|---|---|
| name | 链接文本 |
| url | href属性的值 |
| parent_id | 将添加该项目的菜单。 |
| website_id | 将添加该项目的网站。 |
| sequence | 定义链接在顶部菜单中的位置。 |

<a id="new-window"></a>

### 新窗口

在新标签页中打开链接的网址。

```xml
<record id="..." model="website.menu">
    <field name="new_window" eval="True" />
</record>
```

<a id="external-links"></a>

### 外部链接

添加指向外部网站的链接。

```xml
<record id="..." model="website.menu">
    <field name="url">https://www.odoo.com</field>
</record>
```

<a id="anchor"></a>

### 锚点

链接到页面的特定部分。

```xml
<record id="..." model="website.menu">
    <field name="url">/about-us#our-team</field>
</record>
```

<a id="dropdown-menu"></a>

## 下拉菜单

**声明**

<a id="id3"></a>

`/website_airproof/data/menu.xml`

```xml
<record id="menu_services" model="website.menu">
    <field name="name">Services</field>
    <field name="website_id">1</field>
    <field name="parent_id" search="[
        ('url', '=', '#'),
        ('website_id', '=', 1)]" />
    <field name="sequence" type="int">...</field>
</record>
```

向下拉菜单添加项目。

```xml
<record id="menu_services_item_1" model="website.menu">
    <field name="name">Item 1</field>
    <field name="url">/dropdown/item-1</field>
    <field name="website_id">1</field>
    <field name="parent_id" ref="website_airproof.menu_services" />
    <field name="sequence" type="int">...</field>
</record>
```

| 字段 | 描述 |
|---|---|
| parent_id | 将添加该项目的下拉菜单。 |

## 巨型菜单

巨型菜单是不仅仅是链接列表、具有更多可能性的下拉菜单。在巨型菜单中，您可以使用任何类型的内容（文本、图片、图标……）。

在Odoo中，您可以在列表中选择巨型菜单模板。如果您不需要自定义布局，您可以像使用任何静态内容一样重复使用`mega_menu_content`字段中的模板结构。

**声明**

`/website_airproof/data/menu.xml`

```xml
<record id="menu_mega_menu" model="website.menu">
   <field name="name">Mega Menu</field>
   <field name="parent_id" search="[
      ('url', '=', '#'),
      ('website_id', '=', 1)]" />
   <field name="website_id">1</field>
   <field name="sequence" type="int">..</field>
   <field name="is_mega_menu" eval="True" />
   <field name="mega_menu_classes">...</field>
   <field name="mega_menu_content" type="html">
      <section class="s_mega_menu_multi_menus py-4 o_colored_level o_cc o_cc1">
            <div class="container">
               <div class="row">
                  <div class="col-12 col-sm py-2 text-center">
                        <h4 class="o_default_snippet_text">First Menu</h4>
                        <nav class="nav flex-column">
                           <a href="#" class="nav-link o_default_snippet_text" data-name="Menu Item">Menu Item 1</a>
                           <a href="#" class="nav-link o_default_snippet_text" data-name="Menu Item">Menu Item 2</a>
                           <a href="#" class="nav-link o_default_snippet_text" data-name="Menu Item">Menu Item 3</a>
                        </nav>
                  </div>
                  <div class="col-12 col-sm py-2 text-center">
                        <h4 class="o_default_snippet_text">Second Menu</h4>
                        <nav class="nav flex-column">
                           <a href="#" class="nav-link o_default_snippet_text" data-name="Menu Item">Menu Item 1</a>
                           <a href="#" class="nav-link o_default_snippet_text" data-name="Menu Item">Menu Item 2</a>
                           <a href="#" class="nav-link o_default_snippet_text" data-name="Menu Item">Menu Item 3</a>
                        </nav>
                  </div>
                  <div class="col-12 col-sm py-2 text-center">
                        <h4 class="o_default_snippet_text">Third Menu</h4>
                        <nav class="nav flex-column">
                           <a href="#" class="nav-link o_default_snippet_text" data-name="Menu Item">Menu Item 1</a>
                           <a href="#" class="nav-link o_default_snippet_text" data-name="Menu Item">Menu Item 2</a>
                           <a href="#" class="nav-link o_default_snippet_text" data-name="Menu Item">Menu Item 3</a>
                        </nav>
                  </div>
                  <div class="col-12 col-sm py-2 text-center">
                        <h4 class="o_default_snippet_text">Last Menu</h4>
                        <nav class="nav flex-column">
                           <a href="#" class="nav-link o_default_snippet_text" data-name="Menu Item">Menu Item 1</a>
                           <a href="#" class="nav-link o_default_snippet_text" data-name="Menu Item">Menu Item 2</a>
                           <a href="#" class="nav-link o_default_snippet_text" data-name="Menu Item">Menu Item 3</a>
                        </nav>
                  </div>
               </div>
            </div>
      </section>
   </field>
</record>
```

| 字段 | 描述 |
|---|---|
| is_mega_menu | 启用巨型菜单功能。 |
| mega_menu_classes | 要添加到主元素的自定义类 |
| mega_menu_content | 巨型菜单的默认内容 |

除此之外，您可能需要使用自定义模板创建视觉效果更高级的内容。请随时查看Odoo源代码中的[标准模板](https://github.com/odoo/odoo/blob/19.0/addons/website/views/snippets/s_mega_menu_odoo_menu.xml)是如何构建的。

<a id="custom-template"></a>

### 自定义模板

创建您自己的模板并将其添加到列表中。

**布局**

`/website_airproof/views/website_templates.xml`

```xml
<template id="s_mega_menu_airproof" name="Airproof" groups="base.group_user">
   <section class="s_mega_menu_airproof o_cc o_cc1 pt40">
      <!-- Content -->
   </section>
</template>
```

**选项**

使用以下代码在网站构建器上为您的新自定义巨型菜单添加选项。

`/website_airproof/static/src/website_builder/mega_menu_option.xml`

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<templates xml:space="preserve">
   <t t-name="website_airproof.MegaMenuOption" t-inherit="website.MegaMenuOption" t-inherit-mode="extension">
      <xpath expr="//BuilderSelect[@id=&quot;'mega_menu_template_opt'&quot;]" position="inside">
         <BuilderSelectItem
            title.translate="Airproof"
            actionParam="{
               view: `website_airproof.s_mega_menu_airproof`,
               templateClass: 's_mega_menu_airproof',
            }">
            <Img class="'w-75 mx-auto my-3'" src="'/website_airproof/static/src/img/wbuilder/template-header-opt.svg'" />
         </BuilderSelectItem>
      </xpath>
   </t>
</templates>
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/navigation.html
