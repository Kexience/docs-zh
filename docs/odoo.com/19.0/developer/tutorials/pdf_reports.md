---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/pdf_reports.html
source_hash: sha256:65af112c1892ae9e0ed8da0483696c5cd89d3f5c846222bed52ec54db714a474
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 构建PDF报表

> **重要**
> 本教程是[服务端框架101](./server_framework_101.md)教程的扩展。请确保您已完成该教程，并使用您已构建的`estate`模块作为本教程练习的基础。

我们之前已[接触过QWeb](./server_framework_101/14_qwebintro.md)，当时它被用于构建看板视图。现在，我们将扩展QWeb的另一个主要用途：创建PDF报表。常见的业务需求是能够创建发送给客户的文档以及内部使用的文档。这些报表可用于以有组织的模板汇总和展示信息，从而以不同方式支持业务。Odoo只需极少的额外工作，即可在我们的报表中添加公司的页眉和页脚。

与本主题相关的文档可以在[QWeb模板](../reference/frontend/qweb.md#reference-qweb)、[QWeb报表](../reference/backend/reports.md#reference-reports-report)以及动作参考的[报表动作（ir.actions.report）](../reference/backend/actions.md#reference-actions-report)部分中找到。

<a id="file-structure"></a>

## 文件结构

PDF报表的主体是其QWeb模板。它通常还需要相应的`ir.actions.report`，以便将报表纳入模块的业务逻辑。对于文件名或其位置没有严格规定，但这两部分通常存储在模块目录顶层的`report`文件夹中的2个单独文件中。如果某个模块有许多或多个较长的报表模板，则通常会按逻辑将它们组织在以其包含的报表命名的不同文件中。所有报表的动作通常都存储在同一个以`_reports.xml`结尾的文件中，无论其包含多少报表。

因此，您的工作树应如下所示：

```bash
estate
├── models
│   ├── *.py
│   └── __init__.py
├── report
│   ├── estate_property_templates.xml
│   └── estate_property_reports.xml
├── security
│   └── ir.model.access.csv
├── views
│   └── *.xml
├── __init__.py
└── __manifest__.py
```

不要忘记将模板和动作视图所在的任何文件添加到`__manifest__.py`中。在这种情况下，您需要将这些文件添加到`data`列表中，并记住清单文件中列出的文件是按顺序加载的！

## 基础报表

> **注意**
> **目标**：在本节结束时，我们将能够打印显示某处房产所有报价的报表。
>
> ![简单PDF报表](https://www.odoo.com/documentation/19.0/_images/simple_report.png)

在我们的房地产示例中，有许多可以创建的有用报表。我们可以创建的一个简单报表是显示某处房产所有报价的报表。

<a id="report-data"></a>

### 报表数据

在做任何事情之前，我们首先需要一些数据来填充我们的报表，否则本教程将没什么意思。在创建报表时，您需要一些数据来测试报表代码，并检查生成的效果是否符合预期。最好使用能覆盖大多数或全部预期用例的数据进行测试。对于我们的简单报表，一组有代表性的数据是：

- 至少3处房产，其中1处为“已售”，1处为“已收到报价”，1处为“新建”。
- 我们的“已售”和“已收到报价”房产至少各有2-3个报价。

如果您还没有这样一组数据，您可以：

- 完成[定义模块数据](./define_module_data.md)教程（如果尚未完成），并将额外情形添加到演示数据中（您可能需要创建新数据库以加载演示数据）。
- 在数据库中手动创建数据。
- 将此[数据文件](https://github.com/odoo/technical-training-solutions/blob/19.0-J_reports/estate/data/estate_demo.xml)复制到estate模块中的新目录（data）中，并将[这些行](https://github.com/odoo/technical-training-solutions/blob/19.0-J_reports/estate/__manifest__.py#L21-L23)复制到__manifest__.py文件中（您可能需要创建新数据库以加载演示数据）。

在继续之前，请在数据库中浏览您的数据，并确保数据符合预期。当然，您也可以在编写完报表代码后再添加数据，但这样您就无法在编写代码时逐步测试部分代码。对于复杂的报表，从长远来看，这会使检查错误和调试代码变得更加困难。

<a id="minimal-template"></a>

### 最小模板

在[报表模板](../reference/backend/reports.md#reference-reports-templates)文档的“最小可行模板”部分可以查看最小可行模板。我们可以修改此示例来构建最小房产报价模板文件：

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<odoo>
    <template id="report_property_offers">
        <t t-foreach="docs" t-as="property">
            <t t-call="web.html_container">
                <t t-call="web.external_layout">
                    <div class="page">
                        <h2>
                            <span t-field="property.name"/>
                        </h2>
                        <div>
                            <strong>Expected Price: </strong>
                            <span t-field="property.expected_price"/>
                        </div>
                        <table class="table">
                            <thead>
                                <tr>
                                    <th>Price</th>
                                </tr>
                            </thead>
                            <tbody>
                                <t t-set="offers" t-value="property.mapped('offer_ids')"/>
                                <tr t-foreach="offers" t-as="offer">
                                    <td>
                                        <span t-field="offer.price"/>
                                    </td>
                                </tr>
                            </tbody>
                        </table>
                    </div>
                </t>
            </t>
        </t>
    </template>
</odoo>
```

我们文件中大多数Odoo特有（即非HTML）项目已在最小可行模板部分中解释。我们的模板中的一些其他功能包括：

- 使用`class="table"`属性，使我们的表格具有美观的格式。在报表模板中可以使用Twitter Bootstrap（在本例中我们使用的是其表格类）和Font Awesome（可用于添加图标）类。
- 使用`t-set`、`t-value`、`t-foreach`和`t-as`，以便循环遍历所有`offer_ids`。

如果您已经熟悉网站模板引擎，那么QWeb指令（即`t-`命令）可能不需要太多解释，您只需查看其[文档](../reference/frontend/qweb.md#reference-qweb)并跳到下一小节即可。

否则，建议您阅读更多相关内容（[维基百科](https://en.wikipedia.org/wiki/Template_processor)有很好的高层次描述），但总体思路是QWeb提供了基于Odoo数据和简单命令动态生成网页代码的能力。即QWeb可以访问记录集数据（和方法），并处理简单的编程操作，例如设置和访问临时变量。例如，在上述示例中：

- `t-set`创建一个名为“offers”的临时变量，其值由`t-value`设置为当前`estate.property`记录集的`offer_ids`。
- `t-foreach`和`t-as`的用法等同于以下Python代码：

```Python
for offer in offers:
```

<a id="report-action"></a>

### 报表动作

现在我们有了模板，需要通过`ir.actions.report`使其可在我们的应用中访问。`ir.actions.report`的一个实际示例[在此](https://github.com/odoo/odoo/blob/0e12fa135882cd5095dbf15fe2f64231c6a84336/addons/event/report/event_event_reports.xml#L20-L30)，对应于[此模板](https://github.com/odoo/odoo/blob/0e12fa135882cd5095dbf15fe2f64231c6a84336/addons/event/report/event_event_templates.xml#L5)。其内容已在[该文档](../reference/backend/actions.md#reference-actions-report)中全部解释。

`ir.actions.report`主要通过模型的视图的打印菜单使用。在实际示例中，`binding_model_id`指定报表应显示在哪个模型的视图中，Odoo会自动为您添加。报表动作的另一个常见用例是将其链接到按钮，正如我们在[第9章：准备好采取行动了吗？](./server_framework_101/09_actions.md)中学到的那样。这对于仅在特定条件下才有意义的报表很方便。例如，如果我们想制作“最终销售”报表，可以将其链接到仅在房产为“已售”时才显示在表单视图中的“打印销售信息”按钮。

![打印菜单按钮](https://www.odoo.com/documentation/19.0/_images/print_menu.png)

您可能已经注意到或想知道为什么我们的报表模板要循环遍历记录集。当我们的模板被传入多条记录时，它可以为所有记录生成一份PDF报表。在列表视图中选择多条记录后使用打印菜单将演示这一点。

<a id="make-a-report"></a>

### 制作报表

最后，您现在知道了在哪里创建文件以及文件内容应是什么样子。祝您制作报表愉快！

> **练习**
> 制作报表。
>
> - 将最小模板小节中的房产报价报表添加到房产视图的打印菜单中。
> - 通过添加更多数据来改进报表。请参考本节的**目标**，查看可以添加哪些其他数据，并可随意添加更多。
> - 加分项：通过添加一些逻辑制作更灵活的报表，以便当房产没有报价时，我们不创建表格，而是写一些关于尚无报价的内容。提示：您需要使用`t-if`和`t-else`。
>
> 记得检查PDF报表是否与您的数据相符。

<a id="sub-templates"></a>

## 子模板

> **注意**
> **目标**：在本节结束时，我们将拥有一个在2个报表中使用的子模板。
>
> ![使用子模板的报表](https://www.odoo.com/documentation/19.0/_images/report_subtemplate.png)

使用子模板有两个主要原因。一是在处理超长或复杂的模板时使代码更易于阅读。二是尽可能重用代码。我们的简单房产报价报表很有用，但列出房产报价信息的作用不止限于一个报表模板。一个示例是列出某个销售人员所有房产报价的报表。

看看您是否能通过阅读关于它的[文档](../reference/frontend/qweb.md#reference-qweb-sub-templates)和／或查看[示例](https://github.com/odoo/odoo/blob/0e12fa135882cd5095dbf15fe2f64231c6a84336/addons/portal/static/src/xml/portal_chatter.xml#L147-L160)来理解如何调用子模板（请记住，无论是用于Odoo中的报表还是视图，QWeb都使用相同的控制流。）

> **练习**
> 创建并使用子模板。
>
> - 将报价的表格部分拆分为其自己的模板。记得之后检查原始报表是否仍能正确打印。
> - 为`res.users`添加新报表，以便打印在其表单视图（即“设置”应用中）中可见的所有房地产房产。在同一报表中包含这些销售人员每处房产的报价。提示：由于此情况下的`binding_model_id`不在estate模块内，您需要使用`ref="base.model_res_users"`。
>   最终结果应类似于本节**目标**中的图片。
>
> 记得检查报表是否与您的数据相符！

<a id="report-inheritance"></a>

## 报表继承

> **注意**
> **目标**：在本节结束时，我们将在`estate_account`模块中继承房产报表。
>
> ![继承的报表](https://www.odoo.com/documentation/19.0/_images/inherited_report.png)

QWeb中的继承使用与[视图继承](../reference/user_interface/view_records.md#reference-view-records-inheritance)相同的`xpath`元素。不过，QWeb模板以不同的方式引用其父模板。只需将`inherit_id`属性添加到`template`元素并将其设置为*module.parent_template_id*，操作起来甚至更简单。

我们没有在`estate_account`中的任何estate模型中添加新字段，但我们仍然可以向现有房产报表添加信息。例如，我们知道任何“已售”房产都已为其创建了发票，因此我们可以将此信息添加到报表中。

> **练习**
> 继承报表。
>
> - 扩展房产报表以包含一些关于发票的信息。您可以查看本节的**目标**以获取灵感（即当房产为已完成时打印一行，否则不打印任何内容）。
>
> 同样，记得检查报表是否与您的数据相符！

## 其他功能

以下所有额外功能都在[QWeb报表](../reference/backend/reports.md#reference-reports-report)文档中有进一步描述，包括如何实现其中每一项。

<a id="translations"></a>

### 翻译

我们都知道，得益于自动和手动翻译，Odoo被用于多种语言。QWeb报表也不例外！请注意，如果模板的文本内容中有不必要的空格，有时翻译无法正常工作，因此请尽量避免它们（尤其是前导空格）。

<a id="reports-are-web-pages"></a>

### 报表即网页

您可能已经听腻了QWeb会创建HTML，但我们还要再说一次！用QWeb编写报表的一个巧妙功能是它们可以在网页浏览器中查看。如果您想嵌入指向特定报表的超链接，这会很有用。请注意，通常的安全检查仍将适用，以防止未授权用户访问报表。

<a id="barcodes"></a>

### 条形码

Odoo内置了条形码图像创建器，允许在报表中嵌入条形码。查看相应的[代码](https://github.com/odoo/odoo/blob/0e12fa135882cd5095dbf15fe2f64231c6a84336/addons/web/controllers/main.py#L2044-L2046)以了解所有支持的条形码类型。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/pdf_reports.html
