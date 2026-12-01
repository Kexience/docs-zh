---
source_url: https://www.odoo.com/documentation/19.0/developer/reference/backend/reports.html
source_hash: sha256:415861e5e3118e7a978c699eb82ee06d0162f1a6fd518a2b00b2826d0d042e19
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# QWeb报表

报表是用HTML／QWeb编写的，如同Odoo中的网站视图。您可以使用常用的[QWeb控制流工具](../frontend/qweb.md#reference-qweb)。PDF渲染本身由[wkhtmltopdf](https://wkhtmltopdf.org)执行。

报表是使用[报表动作](./actions.md#reference-actions-report)声明的，以及供该动作使用的[报表模板](#reference-reports-templates)。

如果有用或必要，可以为报表报表指定[纸张格式](#reference-reports-paper-formats)。

<a id="report-template"></a>

## 报表模板

报表模板将始终提供以下变量：

`time`

对来自Python标准库的[`time`](https://docs.python.org/3/library/time.html#module-time)的引用

`user`

打印该报表的用户的`res.user`记录

`res_company`

当前`user`公司的记录

`website`

当前网站对象（如果有）（此项可能存在但为`None`）

`web_base_url`

网络服务器的基本网址

`context_timestamp`

一个函数，接受UTC[1](#unzoned)中的[`datetime.datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime)并将其转换为打印该报表的用户的时区

### 最小可行模板

最小模板如下所示：

```xml
<template id="report_invoice">
    <t t-call="web.html_container">
        <t t-foreach="docs" t-as="o">
            <t t-call="web.external_layout">
                <div class="page">
                    <h2>Report title</h2>
                    <p>This object's name is <span t-field="o.name"/></p>
                </div>
            </t>
        </t>
    </t>
</template>
```

调用`external_layout`将在您的报表上添加默认页眉和页脚。PDF正文将是`<div class="page">`内的内容。模板的`id`必须是报表声明中指定的名称；例如上述报表的`account.report_invoice`。由于这是一个QWeb模板，您可以访问模板接收的`docs`对象的所有字段。

默认情况下，渲染上下文还将公开以下项目：

`docs`

当前报表的记录

`doc_ids`

`docs`记录的标识列表

`doc_model`

`docs`记录的模型

如果您希望在模板中访问其他记录／模型，您将需要[自定义报表](#reference-reports-custom-reports)，但在这种情况下，如果您需要上述项目，则必须自行提供这些项目。

### 可翻译模板

如果您希望翻译报表（例如翻译为业务伙伴的语言），您需要定义两个模板：

- 主报表模板
- 可翻译单据

然后，您可以使用属性`t-lang`从主模板调用可翻译单据，将其设置为语言代码（例如`fr`或`en_US`）或记录字段。如果您使用可翻译的字段（如国家名称、销售条件等），您还需要使用适当的上下文重新浏览相关记录。

> **警告**
> 如果您的报表模板未使用可翻译记录字段，则*无需*以另一种语言重新浏览记录，这样做会影响性能。

例如，让我们看一下销售模块中的销售订单报表：

```xml
<!-- Main template -->
<template id="report_saleorder">
    <t t-call="web.html_container">
        <t t-foreach="docs" t-as="doc">
            <t t-call="sale.report_saleorder_document" t-lang="doc.partner_id.lang"/>
        </t>
    </t>
</template>

<!-- Translatable template -->
<template id="report_saleorder_document">
    <!-- Re-browse of the record with the partner lang -->
    <t t-set="doc" t-value="doc.with_context(lang=doc.partner_id.lang)" />
    <t t-call="web.external_layout">
        <div class="page">
            <div class="oe_structure"/>
            <div class="row">
                <div class="col-6">
                    <strong t-if="doc.partner_shipping_id == doc.partner_invoice_id">Invoice and shipping address:</strong>
                    <strong t-if="doc.partner_shipping_id != doc.partner_invoice_id">Invoice address:</strong>
                    <div t-field="doc.partner_invoice_id" t-options="{&quot;no_marker&quot;: True}"/>
                <...>
            <div class="oe_structure"/>
        </div>
    </t>
</template>
```

主模板使用`doc.partner_id.lang`作为`t-lang`参数调用可翻译模板，因此它将以业务伙伴的语言呈现。这样，每个销售订单将以相应客户的语言打印。如果您只希望翻译单据正文，但将页眉和页脚保留为默认语言，您可以按以下方式调用报表的外部布局：

```xml
<t t-call="web.external_layout" t-lang="en_US">
```

请注意，这仅在调用外部模板时有效，您无法通过在除`t-call`之外的xml节点上设置`t-lang`属性来翻译单据的一部分。如果您希望翻译模板的一部分，您可以使用此部分模板创建一个外部模板，并使用`t-lang`属性从主模板调用它。

<a id="barcodes"></a>

### 条形码

条形码是由控制器返回的图像，借助QWeb语法可以轻松嵌入报表中（例如参见[属性](../frontend/qweb.md#reference-qweb-attributes)）：

```html
<img t-att-src="'/report/barcode/QR/%s' % 'My text in qr code'"/>
```

更多参数可以作为查询字符串传递

```html
<img t-att-src="'/report/barcode/?
    barcode_type=%s&amp;value=%s&amp;width=%s&amp;height=%s'%('QR', 'text', 200, 200)"/>
```

### 实用说明

- Twitter Bootstrap和FontAwesome类可用于您的报表模板中
- 本地CSS可以直接放入模板中
- 全局CSS可以通过继承主报表布局模板并插入您的CSS来添加：

```xml
<template id="report_saleorder_style" inherit_id="report.style">
  <xpath expr=".">
    <t>
      .example-css-class {
        background-color: red;
      }
    </t>
  </xpath>
</template>
```

- 如果您的PDF报表似乎缺少样式，请查看[这些说明](../../tutorials/backend.md#reference-backend-reporting-printed-reports-pdf-without-styles)。

<a id="paper-format"></a>

## 纸张格式

纸张格式是`report.paperformat`的记录，可以包含以下属性：

`name (mandatory)`

仅在某种列表中查找报表时用作报表的助记／描述

`description`

您的格式的简短描述

`format`

预定义格式（A0至A9、B0至B10、Legal、Letter、Tabloid等）或`custom`；默认为A4。如果定义了页面尺寸，则不能使用非自定义格式。

`dpi`

输出DPI；默认为90

`margin_top, margin_bottom, margin_left, margin_right`

以毫米为单位的边距尺寸

`page_height, page_width`

以毫米为单位的页面尺寸

`orientation`

横向或纵向

`header_line`

是否显示页眉线的布尔值

`header_spacing`

以毫米为单位的页眉间距

示例：

```xml
<record id="paperformat_frenchcheck" model="report.paperformat">
    <field name="name">French Bank Check</field>
    <field name="default" eval="True"/>
    <field name="format">custom</field>
    <field name="page_height">80</field>
    <field name="page_width">175</field>
    <field name="orientation">Portrait</field>
    <field name="margin_top">3</field>
    <field name="margin_bottom">3</field>
    <field name="margin_left">3</field>
    <field name="margin_right">3</field>
    <field name="header_line" eval="False"/>
    <field name="header_spacing">3</field>
    <field name="dpi">80</field>
</record>
```

<a id="custom-reports"></a>

## 自定义报表

默认情况下，报表系统根据通过`model`字段指定的目标模型构建渲染值。

但是，它将首先查找名为`report.{module.report_name}`的模型，并调用该模型的`_get_report_values(doc_ids, data)`，以便为模板准备渲染数据。

这可用于包含在渲染模板时要使用或显示的任意项目，例如来自其他模型的数据：

```python
from odoo import api, models

class ParticularReport(models.AbstractModel):
    _name = 'report.module.report_name'

    def _get_report_values(self, docids, data=None):
        # get the report action back as we will need its data
        report = self.env['ir.actions.report']._get_report_from_name('module.report_name')
        # get the records selected for this rendering of the report
        obj = self.env[report.model].browse(docids)
        # return a custom rendering context
        return {
            'lines': docids.get_lines()
        }
```

> **警告**
> 使用自定义报表时，将*不*包含“默认”单据相关项目（`doc_ids`、`doc_model`和`docs`）。如果需要它们，您必须自行包含它们。
>
> 在上述示例中，渲染上下文将包含“全局”值以及我们放入其中的`lines`，但不包含其他内容。

<a id="custom-fonts"></a>

## 自定义字体

如果要使用自定义字体，您需要将自定义字体和相关的less／CSS添加到`web.reports_assets_common`资源包中。将自定义字体添加到`web.assets_common`或`web.assets_backend`不会使您的字体在QWeb报表中可用。

示例：

```xml
<template id="report_assets_common_custom_fonts" name="Custom QWeb fonts" inherit_id="web.report_assets_common">
    <xpath expr="." position="inside">
        <link href="/your_module/static/src/less/fonts.less" rel="stylesheet" type="text/less"/>
    </xpath>
</template>
```

您需要在该less文件中定义`@font-face`，即使您已在另一个资源包（`web.reports_assets_common`除外）中使用过它。

示例：

```xml
@font-face {
    font-family: 'MonixBold';
    src: local('MonixBold'), local('MonixBold'), url(/your_module/static/fonts/MonixBold-Regular.otf) format('opentype');
}

.h1-title-big {
    font-family: MonixBold;
    font-size: 60px;
    color: #3399cc;
}
```

将less添加到资源包后，您可以在自定义QWeb报表中使用这些类——在此示例中为`h1-title-big`。

<a id="reports-are-web-pages"></a>

## 报表即网页

报表由报表模块动态生成，可以通过网址直接访问：

例如，您可以通过访问http://<server-address>/report/html/sale.report_saleorder/38以html模式访问销售订单报表

或者，您可以在http://<server-address>/report/pdf/sale.report_saleorder/38访问pdf版本

[1]无论`python:datetime`对象实际处于什么时区（包括没有时区），其时区都将无条件地*设置*为UTC，然后再调整为用户的

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/reference/backend/reports.html
