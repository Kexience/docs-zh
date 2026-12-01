---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/website_theme/01_theming.html
source_hash: sha256:abdd89ccdf034c27eef52ef74583c2482f0c207ad46f11727440e11543ada06a
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第1章——主题

现在，您已经安装了Odoo，并且服务器正在本地运行，是时候为网站创建自己的主题模块了。

<a id="setup"></a>

## 设置

网站

> **另见**
> 请参阅有关如何[运行Odoo](../../howtos/website_themes/setup.md#website-themes-setup-getting-started)的参考文档。

<a id="build-your-module-structure"></a>

## 构建模块结构

既然我们知道一切运行正常，让我们开始构建模块。

基于以下结构，开始创建将用作主题的模块。您将在此处添加XML页面、SCSS、JS……

> **另见**
> 请参阅有关如何构建[主题模块](../../howtos/website_themes/theming.md#theming-module)的参考文档。

/data

/img

/scss

/js

__init__.py

__manifest__.py

在`__manifest__.py`文件中，您可以使用以下信息声明模块：

- name (required)
- description
- category
- version
- author
- license
- depends

<a id="declare-odoo-variables"></a>

## 声明Odoo变量

在`primary_variables.scss`文件中，您可以重写默认的OdooSCSS变量以匹配您的设计。

基于Airproof设计，创建`primary_variables.scss`文件并定义以下元素：

- 标题字体系列：Space Grotesk
- 内容字体系列：Lato。为此，请使用以下[2个woff文件](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/fonts)。
- 调色板名称及构成它的5种主要颜色：`#000000`、`#BBE1FA`、`#CEF8A1`、`#FFFFFF`、`#0B8EE6`
- 页眉和页脚：暂时使用其中一个默认模板，稍后我们将创建自定义页眉。

> **另见**
> 请参阅有关如何使用[主变量](../../howtos/website_themes/theming.md#theming-module-variables)的参考文档，以及所有可用的[主变量](https://github.com/odoo/odoo/blob/19.0/addons/website/static/src/scss/primary_variables.scss)的列表。

为确保正确应用更改，请登录网站并检查调色板是否包含您指定的颜色。

要复刻Airproof设计，您需要重写更多变量。请记得在创建网站的过程中不断添加它们。

> **注意**
> 对于字体系列，您既可以通过网址使用[Google字体](https://fonts.google.com/)，也可以添加自己的[字体](../../howtos/website_themes/theming.md#theming-module-variables-fonts-custom)。

解决方案

要完成本练习，您需要执行以下操作：

1. 创建`primary_variables.scss`文件。您可以在示例模块的[primary_variables.scss](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/scss/primary_variables.scss)文件中找到所有必要信息。
2. 在[font.scss](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/scss/base/font.scss)文件中加载自定义字体。
3. 按照文档中的说明，在`__manifest__.py`中声明您刚刚创建的2个文件。
4. 通过脚本安装模块。在我们的示例中，脚本如下所示：

```xml
./odoo-bin --addons-path=../enterprise,addons,../myprojects --db-filter=theming -d theming
--without-demo=True -i website_airproof --dev=xml
```

<a id="declare-bootstrap-variables"></a>

## 声明Bootstrap变量

除了默认的Odoo变量外，您还可以重新定义Bootstrap变量。Bootstrap是一个默认包含在Odoo中的前端框架。

基于Airproof设计，定义以下元素：

- 标题字号：
  - h1：3.125rem
  - h2：2.5rem
  - h3：2rem
  - h4：1.75rem
  - h5：1.5rem
  - h6：1.25rem
  - Display 1：6.25rem（将用于您主页的主标题）
- 输入框边框圆角：0.625rem
- 输入框边框颜色：black
- 输入框边框宽度：1px
- 大按钮边框圆角：0px 10px 10px 10px

> **另见**
> - 请参阅有关如何使用[Bootstrap变量](../../howtos/website_themes/theming.md#theming-module-bootstrap)的参考文档。
> - Odoo使用的所有[Bootstrap变量](https://github.com/odoo/odoo/blob/19.0/addons/web/static/lib/bootstrap/scss/_variables.scss)的列表。
> - 以及[Bootstrap框架](https://getbootstrap.com/docs/5.3/getting-started/introduction/)官方文档。

- 要复刻Airproof设计，您需要重写更多变量。请记得在创建网站的过程中不断添加它们。
- 请养成习惯，定期在本地检查更改是否已成功应用且未导致任何错误。

解决方案

要完成本练习，您需要执行以下操作：

1. 创建`bootstrap_overridden.scss`文件。您可以在示例模块的[bootstrap_overridden.scss](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/scss/bootstrap_overridden.scss)文件中找到所有必要信息。
2. 按照文档中的说明，在`__manifest__.py`中声明该文件。

<a id="define-presets"></a>

## 定义预设

除了我们刚刚介绍的变量外，您还可以激活特定视图来修改设计。

添加`presets.xml`文件，并基于Airproof设计激活相应视图，以满足以下客户需求：

- 停用页眉中的行动号召。
- 停用商店中的心愿单功能，但在产品页面上激活该功能。
- 在商店页面上，仅在左侧激活按类别筛选。

> **另见**
> 预设
>
> 布局

- 要完成本练习，您需要安装**电子商务**（`website_sale`）和**心愿单**（`website_sale_whishlist`）应用。**请小心！**在代码中引用尚未安装的应用将导致错误。
- odoo/addons/website/views/**
  website_templates.xml
- 要查看预设的效果，请在数据库中添加一些**产品**（*Airproof Mini*、*Airproof Robin*、*Warranty*、*Charger cable*）并创建**电子商务类别**（*Warranties*、*Accessories*和*Drones*，其中包括*Camera drones*和*Waterproof drones*）。您可以在[这里找到产品图片](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/img/content)。
- 要复刻Airproof设计，您需要激活更多视图。请记得在创建网站的过程中不断添加它们。

解决方案

要停用行动号召：

1. 您需要查找的视图位于`odoo/addons/website/views/website_templates.xml`中，其`id="website.header_call_to_action"`
2. 使用正确的记录创建`presets.xml`文件
   <a id="id1"></a>
   `/website_airproof/data/presets.xml`
```xml
<?xml version="1.0" encoding="utf-8"?>
<odoo>
   <!-- Disable Call-to-action in header -->
   <record id="website.header_call_to_action" model="ir.ui.view">
      <field name="active" eval="False"/>
   </record>
</odoo>
```
3. 在清单文件中，添加2个应用并声明该文件。
   <a id="id2"></a>
   `/website_airproof/__manifest__.py`
```python
'depends': ['website_sale', 'website_sale_wishlist'],
'data': [
   # Options
   'data/presets.xml',
]
```

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/website_theme/01_theming.html
