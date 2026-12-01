---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/11_sprinkles.html
source_hash: sha256:9c961c9bc0ccdc43c51fb0a4cc2364729b96e7b55c066418a0ed535f43688681
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第11章：添加点缀

我们的房地产模块现在从业务角度来看已经讲得通了。我们创建了[特定视图](./06_basicviews.md)，添加了几个[动作按钮](./09_actions.md)和[约束](./10_constraints.md)。然而我们的用户界面仍然有点粗糙。我们希望给列表视图添加一些颜色，并使某些字段和按钮按条件消失。例如，当房产已售出或已取消时，“Sold”和“Cancel”按钮应当消失，因为此时不再允许更改状态。

本章仅涵盖可在视图中实现的功能中非常小的一部分。请务必阅读参考文档以获得更完整的概述。

**参考**：与本章相关的文档可在[视图记录](../../reference/user_interface/view_records.md)和[视图架构](../../reference/user_interface/view_architectures.md)中找到。

<a id="inline-views"></a>

## 内联视图

> **注意**
> **目标**：在本节结束时，应将特定的房产列表添加到房产类型视图中：
>
> ![内联列表视图](https://www.odoo.com/documentation/19.0/_images/inline_view.png)

在房地产模块中，我们为房产添加了报价列表。我们只需通过以下方式添加字段`offer_ids`：

```xml
<field name="offer_ids"/>
```

该字段使用`estate.property.offer`的特定视图。在某些情况下，我们希望定义仅在表单视图上下文中使用的特定列表视图。例如，我们希望显示与房产类型关联的房产列表。然而，为了清晰起见，我们只想显示3个字段：名称、预期价格和状态。

为此，我们可以定义*内联*列表视图。内联列表视图直接在表单视图内部定义。例如：

```python
from odoo import fields, models

class TestModel(models.Model):
    _name = "test_model"
    _description = "Test Model"

    description = fields.Char()
    line_ids = fields.One2many("test_model_line", "model_id")


class TestModelLine(models.Model):
    _name = "test_model_line"
    _description = "Test Model Line"

    model_id = fields.Many2one("test_model")
    field_1 = fields.Char()
    field_2 = fields.Char()
    field_3 = fields.Char()
```

```xml
<form>
    <field name="description"/>
    <field name="line_ids">
        <list>
            <field name="field_1"/>
            <field name="field_2"/>
        </list>
    </field>
</form>
```

在`test_model`的表单视图中，我们为`test_model_line`定义了一个包含字段`field_1`和`field_2`的特定列表视图。

可在[此处](https://github.com/odoo/odoo/blob/0e12fa135882cd5095dbf15fe2f64231c6a84336/addons/event/views/event_tag_views.xml#L27-L33)找到示例。

> **练习**
> 添加内联列表视图。
>
> - 向`estate.property.type`模型添加`One2many`字段`property_ids`。
> - 如本节**目标**中所示，在`estate.property.type`表单视图中添加该字段。

<a id="widgets"></a>

## 微件

**参考**：与本节相关的文档可在[字段](../../reference/frontend/javascript_reference.md#reference-js-widgets)中找到。

> **注意**
> **目标**：在本节结束时，应使用特定微件显示房产的状态：
>
> ![状态条微件](https://www.odoo.com/documentation/19.0/_images/widget.png)
>
> 显示四个状态：New、Offer Received、Offer Accepted和Sold。

每当我们向模型添加字段时，我们（几乎）从不必担心这些字段在用户界面中的外观。例如，为`Date`字段提供了日期选择器，`One2many`字段会自动显示为列表。Odoo会根据字段类型选择合适的“微件”。

然而，在某些情况下，我们希望以特定方式呈现字段，这可以通过`widget`属性实现。当我们使用`widget="many2many_tags"`属性时，我们已经将其用于`tag_ids`字段。如果我们没有使用它，那么该字段将显示为列表。

每种字段类型都有一组可用于微调其显示的微件。某些微件还接受额外选项。详尽的列表可在[字段](../../reference/frontend/javascript_reference.md#reference-js-widgets)中找到。

> **练习**
> 使用状态条微件。
>
> 使用`statusbar`微件，以如本节**目标**中所示显示`estate.property`的`state`。
>
> 提示：可在[此处](https://github.com/odoo/odoo/blob/0e12fa135882cd5095dbf15fe2f64231c6a84336/addons/account/views/account_bank_statement_views.xml#L136)找到一个简单示例。

> **警告**
> 在视图中多次使用同一字段
>
> 仅向列表视图或表单视图添加**一次**字段。不支持多次添加。

## 列表排序

**参考**：与本节相关的文档可在[模型](../../reference/backend/orm.md#reference-orm-models)中找到。

> **注意**
> **目标**：在本节结束时，所有列表默认应按确定性顺序显示。房产类型可以手动排序。

在之前的练习中，我们创建了几个列表视图。然而，我们从未指定记录默认必须按何种顺序列出。这对许多业务场景来说非常重要。例如，在我们的房地产模块中，我们希望在列表顶部显示最高的报价。

<a id="model"></a>

### 模型

Odoo提供了多种设置默认排序的方法。最常见的方法是直接在模型中定义`_order`属性。这样，检索到的记录将遵循确定性顺序，该顺序在所有视图中都保持一致，包括以编程方式搜索记录时。默认情况下未指定排序，因此将根据PostgreSQL以非确定性顺序检索记录。

`_order`属性接受一个包含将用于排序的字段列表的字符串。它将被转换为SQL中的[order_by](https://www.postgresql.org/docs/12/queries-order.html)子句。例如：

```python
from odoo import fields, models

class TestModel(models.Model):
    _name = "test_model"
    _description = "Test Model"
    _order = "id desc"

    description = fields.Char()
```

我们的记录按`id`降序排列，意味着最大的排在最前面。

> **练习**
> 添加模型排序。
>
> 在其相应模型中定义以下排序：
>
> | 模型 | 排序 |
> |---|---|
> | `estate.property` | ID降序 |
> | `estate.property.offer` | 价格降序 |
> | `estate.property.tag` | 名称 |
> | `estate.property.type` | 名称 |

<a id="view"></a>

### 视图

可以在模型级别排序。这样做的优点是，在检索记录列表的任何地方都能保持一致的顺序。然而，也可以借助`default_order`属性直接在视图中定义特定排序（[示例](https://github.com/odoo/odoo/blob/892dd6860733c46caf379fd36f57219082331b66/addons/crm/report/crm_activity_report_views.xml#L30)）。

<a id="manual"></a>

### 手动

模型排序和视图排序在对记录排序时都提供了灵活性，但仍有一种情况需要涵盖：手动排序。用户可能希望根据业务逻辑对记录排序。例如，在我们的房地产模块中，我们希望手动对房产类型排序。确实，让最常用的类型出现在列表顶部很有用。如果我们的房地产中介主要销售房屋，那么让“House”出现在“Apartment”之前会更方便。

为此，`sequence`字段与`handle`微件结合使用。显然，`sequence`字段必须是`_order`属性中的第一个字段。

> **练习**
> 添加手动排序。
>
> - 添加以下字段：
>
> | 模型 | 字段 | 类型 |
> |---|---|---|
> | `estate.property.type` | 序号 | 整数 |
>
> - 使用正确的微件将序号添加到`estate.property.type`列表视图中。
>
> 提示：你可在此处找到示例：[模型](https://github.com/odoo/odoo/blob/892dd6860733c46caf379fd36f57219082331b66/addons/crm/models/crm_stage.py#L36)和[视图](https://github.com/odoo/odoo/blob/892dd6860733c46caf379fd36f57219082331b66/addons/crm/views/crm_stage_views.xml#L23)。

## 属性和选项

详细说明所有可用于微调视图外观的可用功能将过于繁琐。因此，我们将只介绍最常见的功能。

<a id="form"></a>

### 表单

> **注意**
> **目标**：在本节结束时，房产表单视图将具有：
>
> - 按钮和字段的条件显示
> - 标签颜色
>
> ![带点缀的表单视图](https://www.odoo.com/documentation/19.0/_images/form.gif)

在我们的房地产模块中，我们希望修改某些字段的行为。例如，我们不希望能够从表单视图创建或编辑房产类型。相反，我们希望在相应的菜单中管理类型。我们还希望为标签指定颜色。为了添加这些行为定制，我们可以向多个字段微件添加`options`属性。

> **练习**
> 添加微件选项。
>
> - 向`property_type_id`字段添加适当的选项，以防止从房产表单视图创建和编辑房产类型。更多信息请查看[Many2one微件文档](../../reference/frontend/javascript_reference.md#reference-js-widgets)。
> - 添加以下字段：
>
> | 模型 | 字段 | 类型 |
> |---|---|---|
> | `estate.property.tag` | 颜色 | 整数 |
>
> 然后向`tag_ids`字段添加适当的选项，以在标签上添加颜色选择器。更多信息请查看[FieldMany2ManyTags微件文档](../../reference/frontend/javascript_reference.md#reference-js-widgets)。

在[第5章：终于有了可以体验的用户界面](./05_firstui.md)中，我们看到保留字段用于特定行为。例如，`active`字段用于自动过滤掉非活动记录。我们还将`state`添加为保留字段。现在是使用它的时候了！`state`字段可与视图中的`invisible`属性结合使用，以按条件显示按钮。

> **练习**
> 添加按钮的条件显示。
>
> 使用`invisible`属性按条件显示标题按钮，如本节**目标**中所示（注意当状态修改时“Sold”和“Cancel”按钮如何变化）。
>
> 提示：请在Odoo的XML文件中搜索`invisible=`以查看一些示例。

更一般地，可以根据其他字段的值使字段`invisible`、`readonly`或`required`。请注意，`invisible`也可应用于视图的其他元素，例如`button`或`group`。

`invisible`、`readonly`和`required`可以将任何Python表达式作为值。该表达式给出了该属性适用的条件。例如：

```xml
<form>
    <field name="description" invisible="not is_partner"/>
</form>
```

这意味着当`is_partner`为`False`时，`description`字段不可见。

> **练习**
> 使用`invisible`。
>
> - 当没有花园时，使`estate.property`表单视图中的花园面积和朝向不可见。
> - 一旦报价状态已设置，使“Accept”和“Refuse”按钮不可见。
> - 当房产状态为“Offer Accepted”、“Sold”或“Cancelled”时，不允许添加报价。为此请使用`readonly`属性。

> **警告**
> 在视图中使用（条件）`readonly`属性有助于防止数据录入错误，但请记住，它不提供任何级别的安全性！没有在服务端完成检查，因此始终可以通过RPC调用写入该字段。

<a id="list"></a>

### 列表

> **注意**
> **目标**：在本节结束时，房产和报价列表视图应具有颜色装饰。此外，报价和标签将可直接在列表中编辑，可用日期将默认隐藏。
>
> ![带装饰和可选字段的列表视图](https://www.odoo.com/documentation/19.0/_images/decoration.png)
>
> ![可编辑列表](https://www.odoo.com/documentation/19.0/_images/editable_list.gif)

当模型只有几个字段时，直接通过列表视图编辑记录而不必打开表单视图会很有用。在房地产示例中，无需打开表单视图即可添加报价或创建新标签。这可以通过`editable`属性实现。

> **练习**
> 使列表视图可编辑。
>
> 使`estate.property.offer`和`estate.property.tag`列表视图可编辑。

另一方面，当模型有很多字段时，可能会忍不住在列表视图中添加太多字段，从而使其不清晰。一种替代方法是添加字段，但使其可选择隐藏。这可以通过`optional`属性实现。

> **练习**
> 使字段可选。
>
> 使`estate.property`列表视图上的字段`date_availability`可选并默认隐藏。

最后，颜色代码有助于在视觉上强调记录。例如，在房地产模块中，我们希望以红色显示被拒绝的报价，以绿色显示已接受的报价。这可以通过`decoration-{$name}`属性实现（完整列表请参阅[字段](../../reference/frontend/javascript_reference.md#reference-js-widgets)）：

```xml
<list decoration-success="is_partner==True">
    <field name="name"/>
</list>
```

其中`is_partner`为`True`的记录将以绿色显示。

> **练习**
> 添加一些装饰。
>
> 在`estate.property`列表视图上：
>
> - 收到报价的房产为绿色
> - 已接受报价的房产为绿色并加粗
> - 已售房产为灰暗色
>
> 在`estate.property.offer`列表视图上：
>
> - 被拒绝的报价为红色
> - 已接受的报价为绿色
> - 状态不应再可见
>
> 提示：
>
> - 请记住，属性中使用的**所有**字段都必须在视图中！
> - 如果你想测试“Offer Received”和“Offer Accepted”状态的颜色，请在表单视图中添加该字段并手动更改（我们稍后将实现此业务逻辑）。

<a id="search"></a>

### 搜索

**参考**：与本节相关的文档可在[搜索](../../reference/user_interface/view_architectures.md#reference-view-architectures-search)和[搜索默认值](../../reference/user_interface/view_architectures.md#reference-view-architectures-search-defaults)中找到。

> **注意**
> **目标**：在本节结束时，可用房产将默认被过滤，搜索居住面积将返回面积大于给定数字的结果。
>
> ![默认过滤器和域](https://www.odoo.com/documentation/19.0/_images/search.gif)

最后但同样重要的是，我们希望在搜索时应用一些调整。首先，我们希望在访问房产时默认应用“Available”过滤器。要实现这一点，我们需要使用`search_default_{$name}`动作上下文，其中`{$name}`是过滤器名称。这意味着我们可以在动作级别定义默认将激活哪些过滤器。

这里有一个[动作](https://github.com/odoo/odoo/blob/6decc32a889b46947db6dd4d42ef995935894a2a/addons/crm/report/crm_opportunity_report_views.xml#L115)及其[相应过滤器](https://github.com/odoo/odoo/blob/6decc32a889b46947db6dd4d42ef995935894a2a/addons/crm/report/crm_opportunity_report_views.xml#L68)的示例。

> **练习**
> 添加默认过滤器。
>
> 使“Available”过滤器在`estate.property`动作中默认被选中。

我们模块中另一个有用的改进是能够按居住面积高效搜索。实际上，用户会想要搜索“至少”为给定面积的房产。期望用户想要查找具有确切居住面积的房产是不现实的。始终可以进行自定义搜索，但那很不方便。

搜索视图`<field>`元素可以具有`filter_domain`，该域会覆盖为搜索给定字段而生成的域。在给定域中，`self`表示用户输入的值。在下面的示例中，它用于同时搜索`name`和`description`字段。

```xml
<search string="Test">
    <field name="description" string="Name and description"
           filter_domain="['|', ('name', 'ilike', self), ('description', 'ilike', self)]"/>
</search>
```

> **练习**
> 更改居住面积搜索。
>
> 向居住面积添加`filter_domain`，以包含面积等于或大于给定值的房产。

<a id="stat-buttons"></a>

## Stat按钮

> **注意**
> **目标**：在本节结束时，房产类型表单视图上将有一个Stat按钮，单击该按钮时会显示与给定类型房产相关的所有报价列表。
>
> ![Stat按钮](https://www.odoo.com/documentation/19.0/_images/stat_button.gif)

如果您已经使用过Odoo中的一些功能模块，您可能已经遇到过“Stat按钮”。这些按钮显示在表单视图的右上方，并可快速访问关联单据。在我们的房地产模块中，我们希望拥有一个快速链接，指向与给定房产类型相关的报价，如本节**目标**中所述。

在本教程的这一点上，我们已经看到了实现此功能的大多数概念。然而，并没有唯一的解决方案，如果您不知道从哪里开始，仍然可能会感到困惑。我们将在练习中逐步描述解决方案。通过查找`oe_stat_button`，在Odoo代码库中找到一些示例总是很有用的。

以下练习可能比之前的练习稍难一些，因为它假设您能够自行在源代码中搜索示例。如果您遇到困难，附近可能有人可以帮助您;-)

练习介绍了[关联字段](../../reference/backend/orm.md#reference-fields-related)的概念。理解它的最简单方法是将其视为计算字段的特定情况。`description`字段的以下定义：

```python
...

partner_id = fields.Many2one("res.partner", string="Partner")
description = fields.Char(related="partner_id.name")
```

等同于：

```python
...

partner_id = fields.Many2one("res.partner", string="Partner")
description = fields.Char(compute="_compute_description")

@api.depends("partner_id.name")
def _compute_description(self):
    for record in self:
        record.description = record.partner_id.name
```

每次更改业务伙伴名称时，描述都会被修改。

> **练习**
> 向房产类型添加Stat按钮。
>
> - 向`estate.property.offer`添加字段`property_type_id`。我们可以将其定义为`property_id.property_type_id`上的关联字段，并将其设置为已存储。
>
> 多亏了该字段，报价在创建时会链接到房产类型。您可以将该字段添加到报价列表视图以确保其正常工作。
>
> - 向`estate.property.type`添加字段`offer_ids`，该字段是上一步中定义的字段的One2many反向字段。
> - 向`estate.property.type`添加字段`offer_count`。它是一个计算字段，用于计算给定房产类型的报价数量（为此请使用`offer_ids`）。
>
> 在这一点上，您已拥有了解有多少报价链接到房产类型所需的全部信息。如有疑问，请将`offer_ids`和`offer_count`直接添加到视图。下一步是在单击Stat按钮时显示列表。
>
> - 在`estate.property.type`上创建一个指向`estate.property.offer`动作的Stat按钮。这意味着您应该使用`type="action"`属性（如果需要复习，请回到[第9章：准备好执行动作了吗？](./09_actions.md)的末尾）。
>
> 在这一点上，单击Stat按钮应显示所有报价。我们仍然需要筛选报价。
>
> - 在`estate.property.offer`动作上，添加一个将`property_type_id`定义为等于`active_id`的域（=当前记录，[示例如下](https://github.com/odoo/odoo/blob/df37ce50e847e3489eb43d1ef6fc1bac6d6af333/addons/event/views/event_views.xml#L162)）

看起来不错吗？如果不是，别担心，[下一章](./12_inheritance.md)不需要Stat按钮;-)

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/11_sprinkles.html
