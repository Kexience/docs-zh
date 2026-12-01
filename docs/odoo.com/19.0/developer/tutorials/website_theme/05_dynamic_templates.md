---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/website_theme/05_dynamic_templates.html
source_hash: sha256:6f3fede39ec5568a4a7177d8e1c52b9ad83024bb5e13d57f78f4e96829a9c5e8
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第5章-动态模板

<a id="adapt-the-shop-template"></a>

## 调整商店模板

现在，让我们调整网站的动态部分。如您所知，例如电子商务的某些页面是自动生成的。当安装`website_sale`应用程序时，商店、产品和结账等页面会自动生成。这些模板页面从后端提取其显示的信息。

要修改这些页面，我们需要编辑标准的Odoo模板。这可以通过SCSS、预设、设置，尤其是XPath来完成。找到要修改的标准Odoo模板，并使用XPath对其进行扩展。遵循Airproof设计，让我们从修改商店视图开始。

> - 添加横幅。
> - 显示类别标题。
> - 调整左侧的筛选。
> - 删除搜索栏。
> - 调整并移动面包屑。
> - 每行仅显示3个产品。
> - 为产品卡片创建相应的设计和信息。

![../../../_images/airproof-shop-page.png](https://www.odoo.com/documentation/19.0/_images/airproof-shop-page.png)

要启用属性／变体筛选，请在网站后端设置中激活[产品变体](https://www.odoo.com/documentation/19.0/applications/sales/sales/products_prices/products/variants.html)选项，并为产品[配置属性和变体](https://www.odoo.com/documentation/19.0/applications/websites/ecommerce/configuration/categories_variants.html#ecommerce-categories-variants-product-variants)。

要调整整个商店页面，请逐步操作：

1. 使用**预设**设置商店选项。
2. 使用`website.xml`中的**设置**自定义产品卡片的布局。您可以在[products_design_panel.xml](https://github.com/odoo/odoo/blob/19.0/addons/website_sale/static/src/website_builder/products_design_panel.xml)中找到所有可用类的概述。
3. 在Odoo中找到标准商店模板：website_sale‣templates.xml‣id=”products”。以此为基础，进行前2个步骤尚未能完成的重要更改。通过放置在`website_sale_templates.xml`文件中的**XPath**进行这些更改。
4. 使用一些**SCSS**完善您的设计。

解决方案

如前所述，这些修改已通过不同的方法完成：

- 得益于[bootstrap_overridden.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/scss/bootstrap_overridden.scss)中的Bootstrap变量，用于调整筛选复选框的外观。
- 得益于[presets.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/data/presets.xml)中的预设，用于筛选选项和搜索栏。
- 得益于[website.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/data/website.xml)中的设置，用于产品卡片布局的大部分内容。
- 得益于对[website_sale_templates.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/views/website_sale_templates.xml)中标准商店模板的调整。您可以在其中找到已添加的横幅、类别标题的显示、面包屑的重新定位以及Sort by按钮的外观。
- 为了更好地组织结构，我们创建了一个单独的文件[product_tile_templates.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/views/product_tile_templates.xml)，以在产品卡片上添加Discover more链接。
- 最后，得益于SCSS
  - 我们在[product_card.scss](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/scss/components/product_card.scss)中完善了产品卡片上的悬停效果。
  - 在[shop.scss](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/scss/pages/shop.scss)中，您将找到面包屑外观的修改，以及对Bootstrap变量（$breadcrumb-divider）的修改。还包括对Sort by按钮调整的延续。

<a id="adapt-the-product-page-template"></a>

## 调整产品页面模板

客户对商店的修改非常满意。接下来，让我们将我们的设计应用于产品页面。根据下面的Airproof设计，调整一些元素，包括：

- 移动面包屑。
- 为产品图片轮播设计适当的布局。
- 删除数量和对比选择器以及`Terms and Conditions`部分。
- 更新Add to cart按钮图标。
- 调整Add to whishlist按钮。
- 将产品规格放入手风琴中。并在此手风琴中添加“*More information*”项目。
- 在产品详细信息正下方实现一个新的放置区，该放置区在所有产品上均可见。作为用例，请使用网站构建器添加一个`Text-Image`构建块（例如：请参阅带有“*Six reasons to buy…*”的[Airproof产品页面](https://github.com/odoo/tutorials/blob/19.0/website_airproof/airproof-product-page.jpg)截图）。
- 调整标题，删除de文本，并将先前创建的产品模板应用于`Alternative products`部分（确保已在后端为产品分配了替代产品，以便显示此部分）。

> **另见**
> 请参阅有关如何创建[放置区](../../howtos/website_themes/layout.md#website-themes-layout-dropzone)的参考文档。

![../../../_images/airproof-product-page.png](https://www.odoo.com/documentation/19.0/_images/airproof-product-page.png)

- 使用预设、XPath和SCSS进行修改。请务必正确注释您的代码，以便您能找到方向。
- 关于手风琴的“More information”项目的小提示，它实际上是Odoo代码中存在的一个隐藏模板，您可以在ID为`accordion_more_information`下找到它。
- 在这种情况下，放置区将在所有产品上可见。要为每个产品创建特定的放置区，您需要在产品模型中添加一个新字段。

解决方案

在我们的Airproof示例中的[presets.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/data/presets.xml)、[website_sale_templates.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/views/website_sale_templates.xml)的*Product page*部分、[website_sale_wishlist_templates.xml](https://github.com/odoo/tutorials/blob/19.0/website_airproof/views/website_sale_wishlist_templates.xml)和[product_page.scss](https://github.com/odoo/tutorials/blob/19.0/website_airproof/static/src/scss/pages/product_page.scss)中找到解决方案。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/website_theme/05_dynamic_templates.html
