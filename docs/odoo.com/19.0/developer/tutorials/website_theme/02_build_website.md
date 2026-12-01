---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/website_theme/02_build_website.html
source_hash: sha256:53f993a952ce3ab5ac79559fd9601dc3e02eb2d03ddd6d0e69c7dd3bcb76e9ca
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第2章——构建您的网站

<a id="create-a-page"></a>

## 创建页面

现在主题已设置完毕，让我们继续创建内容。

首先，开始创建您的第一个主题页面：主页。目前，仅在页面中以“Hello”作为内容进行标示。

您需要停用默认主页。

> **另见**
> 请参阅参考文档，了解如何[停用默认页面](../../howtos/website_themes/pages.md#website-themes-pages-default)以及如何[开始新页面](../../howtos/website_themes/pages.md#website-themes-pages-theme-pages)。

解决方案

<a id="id1"></a>

`/website_airproof/__manifest__.py`

```python
'data': [
   # Pages
   'data/pages/home.xml',
]
```

<a id="id2"></a>

`/website_airproof/data/pages/home.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo noupdate="1">
   <!-- Deactivate default homepage -->
   <record id="website.homepage" model="ir.ui.view">
      <field name="active" eval="False"/>
   </record>
   <!-- Home -->
   <record id="page_home" model="website.page">
      <field name="name">Home</field>
      <field name="is_published" eval="True"/>
      <field name="is_homepage" eval="True" />
      <field name="key">website_airproof.page_home</field>
      <field name="url">/</field>
      <field name="type">qweb</field>
      <field name="website_id" eval="1"/>
      <field name="arch" type="xml">
         <t t-name="website_airproof.page_home">
            <t t-call="website.layout">
               <!-- Title -->
               <t t-set="additional_title">One step beyond the horizon | Airproof</t>
               <!-- Content -->
               <div id="wrap" class="oe_structure">
                  <p>Hello</p>
               </div>
            </t>
         </t>
      </field>
   </record>
</odoo>
```

<a id="add-a-media"></a>

## 添加媒体

如果您希望客户能够重复使用您将要在网站上添加的某些图片，则必须将它们添加到图片库中。

为了进行测试，请声明无人机图片以将其添加到库中。您可以在[此处找到无人机图片](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/img/content/drone-robin.png)。

> **另见**
> 请参阅参考文档，了解如何[添加媒体](../../howtos/website_themes/media.md#website-themes-media-images)。

前往网站构建器，双击徽标，您将在库中看到无人机图片。

解决方案

要完成本练习，您需要：

1. 将您的PNG放入正确的图片文件夹中。
2. 创建您的`images.xml`文件。您可以在我们示例模块的[images.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/data/images.xml)文件中找到所有必要信息。
3. 在`__manifest__.py`中声明您的文件。

<a id="add-building-blocks"></a>

## 添加构建块

现在，让我们进入实际工作。开始向页面添加内容。

在Odoo网站中，我们使用构建块创建页面的内容。这些构建块可比作用户在网站构建器中可编辑的代码片段。任何代码片段的标准主容器都是`section`。

根据Airproof设计，向主页添加以下元素：

- 使用大框构建块创建一个包含3个框的部分。
  - 对于此部分，您不希望未来用户能够通过网站构建器对其进行编辑。
  - 在3个框的背景图片上放置不透明度滤镜。
- 使用网格系统创建另一个包含标题和图标的部分。

您可以使用这些[图片](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/img/content)和[图标](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/img/content/icons)。

> **另见**
> 请参阅参考文档，了解如何[编写标准构建块](../../howtos/website_themes/building_blocks.md#website-themes-building-blocks-layout)以及如何使用[网格布局](../../howtos/website_themes/building_blocks.md#website-themes-building-blocks-layout-grid)。

![Airproof构建块列布局。](https://www.odoo.com/documentation/19.0/_images/building-block-column.png)

![Airproof构建块网格布局。](https://www.odoo.com/documentation/19.0/_images/building-block-grid.png)

要确定创建构建块所需的代码：

- 编辑器HTML/SCSS
- 您还可以在Odoo中找到原始构建块代码：`odoo/addons/website/views/snippets/**.xml`。

解决方案

在我们Airproof示例的[home.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/data/pages/home.xml)中找到解决方案。

<a id="navigation"></a>

## 导航

目前，客户对默认页眉表示满意，但要求进行一些导航调整。

客户要求进行以下更改：

- 添加[Airproof徽标](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/img/content/branding/airproof-logo.svg)。同时，设置网站的名称和网站图标。
- 删除指向主页和商店的菜单项。
- 添加指向未来“关于我们”页面的菜单项。
- 将默认博客项替换为下拉菜单，以显示不同的博客：“我们的最新消息”和“教程”。
- 添加巨型菜单“防水无人机”以显示不同的产品。

> **另见**
> - 了解如何设置[网站设置](../../howtos/website_themes/theming.md#theming-module-website)（包括徽标）。
> - 您可以在Odoo中找到原始巨型菜单模板代码：[odoo/addons/website/views/snippets/s_mega_menu_**.xml](https://github.com/odoo/odoo/blob/19.0/addons/website/views/snippets)
> - 请参阅参考文档，了解如何修改[导航](../../howtos/website_themes/navigation.md)。

![Aiproof巨型菜单。](https://www.odoo.com/documentation/19.0/_images/mega-menu.png)

- 确保已安装博客应用，并在后端中创建两个不同的博客。
- 通过后端创建不同的产品。您可以使用我们示例模块中使用的[产品图片](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/img/content)。

> **注意**
> - 如果您希望徽标在媒体对话框中可用，则必须添加记录图片。
> - 在导航上放置[noupdate](../../howtos/website_themes/pages.md#website-themes-pages-theme-pages-noupdate)可能会很有用，这样，如果您必须更新模块，您的客户稍后所做的更改将不会被覆盖。

解决方案

要完成本练习，您需要：

1. 在正确的文件夹中添加徽标和网站图标。
2. 将网站记录放入`website.xml`文件中：
   <a id="id3"></a>
   `/website_airproof/data/website.xml`
   ```xml
<record id="website.default_website" model="website">
   <field name="name">Airproof</field>
   <field name="logo" type="base64" file="website_airproof/static/src/img/content/branding/airproof-logo.svg"/>
   <field name="favicon" type="base64" file="website_airproof/static/description/airproof-favicon.png"/>
</record>
```
3. 在`__manifest__.py`中声明您的`website.xml`文件。
4. 按照我们Airproof示例中的[menu.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/data/menu.xml)创建您的菜单。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/website_theme/02_build_website.html
