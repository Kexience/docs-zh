---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/12_inheritance.html
source_hash: sha256:8124d6bfbd1df8a81303c25e7c33a9977749b4b458cf485a69ca23696aadb75e
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第12章：继承

Odoo的一个强大之处在于其模块化。一个模块专注于一种业务需求，但模块之间也可以相互交互。这对于扩展现有模块的功能非常有用。例如，在我们的房地产场景中，我们希望直接在常规用户视图中显示销售人员的房产列表。

但在介绍具体的Odoo模块继承之前，让我们先看看如何更改标准CRUD（创建、读取、更新或删除）方法的行为。

<a id="python-inheritance"></a>

## Python继承

> **注意**
> **目标**：在本节结束时：
>
> - 不应删除状态不是新建或已取消的房产。
>
> ![删除](https://www.odoo.com/documentation/19.0/_images/unlink.gif)
>
> - 创建报价时，房产状态应变为“已收到报价”
> - 不应创建价格低于现有报价的报价
>
> ![创建](https://www.odoo.com/documentation/19.0/_images/create.gif)

在我们的房地产模块中，我们从未为了能够执行标准CRUD操作而开发任何特定的内容。Odoo框架提供了执行这些操作所需的工具。事实上，得益于经典的Python继承，此类操作已包含在我们的模型中：

```
from odoo import fields, models

class TestModel(models.Model):
    _name = "test_model"
    _description = "Test Model"

    ...
```

我们的`class TestModel`继承自[`Model`](../../reference/backend/orm.md#odoo.models.Model)，后者提供了[`create()`](../../reference/backend/orm.md#odoo.models.Model.create)、[`read()`](../../reference/backend/orm.md#odoo.models.Model.read)、[`write()`](../../reference/backend/orm.md#odoo.models.Model.write)和[`unlink()`](../../reference/backend/orm.md#odoo.models.Model.unlink)。

这些方法（以及在[`Model`](../../reference/backend/orm.md#odoo.models.Model)上定义的任何其他方法）都可以扩展，以添加特定的业务逻辑：

```
from odoo import fields, models

class TestModel(models.Model):
    _name = "test_model"
    _description = "Test Model"

    ...

    @api.model
    def create(self, vals_list):
        # Do some business logic, modify vals...
        ...
        # Then call super to execute the parent method
        return super().create(vals_list)
```

装饰器[`model()`](../../reference/backend/orm.md#odoo.api.model)对于[`create()`](../../reference/backend/orm.md#odoo.models.Model.create)方法是必需的，因为记录集`self`的内容在创建的上下文中不相关，但对于其他CRUD方法则不是必需的。

同样重要的是要注意，即使我们可以直接覆盖[`unlink()`](../../reference/backend/orm.md#odoo.models.Model.unlink)方法，您几乎总是希望改用带有装饰器[`ondelete()`](../../reference/backend/orm.md#odoo.api.ondelete)的新方法。带有此装饰器的方法将在[`unlink()`](../../reference/backend/orm.md#odoo.models.Model.unlink)期间被调用，并避免在直接覆盖[`unlink()`](../../reference/backend/orm.md#odoo.models.Model.unlink)时可能在卸载该模型的模块期间出现的一些问题。

在Python 3中，`super()`等同于`super(TestModel, self)`。当您需要使用修改后的记录集调用父方法时，可能需要使用后者。

> **危险**
> - 始终调用`super()`以避免中断流程，这一点非常重要。只有在极少数非常特殊的情况下，您才不想调用它。
> - 确保始终返回与父方法一致的数据。例如，如果父方法返回`dict()`，您的覆盖也必须返回`dict()`。

> **练习**
> 向CRUD方法添加业务逻辑。
>
> - 如果房产的状态不是“新建”或“已取消”，则阻止删除该房产
>
> 提示：使用装饰器[`ondelete()`](../../reference/backend/orm.md#odoo.api.ondelete)创建一个新方法，并记住`self`可以是包含多条记录的记录集。
>
> - 在创建报价时，将房产状态设置为“已收到报价”。如果用户尝试创建金额低于现有报价的报价，还应引发错误。
>
> 提示：`property_id`字段在`vals`中可用，但它是一个`int`。要实例化`estate.property`对象，请使用`self.env[model_name].browse(value)`（[示例](https://github.com/odoo/odoo/blob/136e4f66cd5cafe7df450514937c7218c7216c93/addons/gamification/models/badge.py#L57)）

<a id="model-inheritance"></a>

## 模型继承

**参考**：与本主题相关的文档可在[继承与扩展](../../reference/backend/orm.md#reference-orm-inheritance)中找到。

在我们的房地产模块中，我们希望直接在设置／用户与公司／用户表单视图中显示与销售人员关联的房产列表。为此，我们需要在`res.users`模型中添加一个字段，并调整其视图以显示该字段。

Odoo提供了两种*继承*机制，以模块化的方式扩展现有模型。

第一种继承机制允许模块通过以下方式修改在另一个模块中定义的模型的行为：

- 向模型添加字段，
- 覆盖模型中字段的定义，
- 向模型添加约束，
- 向模型添加方法，
- 覆盖模型中的现有方法。

第二种继承机制（委托）允许将模型的每条记录链接到父模型的记录，并提供对该父记录字段的透明访问。

![继承方法](https://www.odoo.com/documentation/19.0/_images/inheritance_methods1.png)

在Odoo中，第一种机制是迄今为止最常用的。在我们的示例中，我们希望向现有模型添加一个字段，这意味着我们将使用第一种机制。例如：

```
from odoo import fields, models

class InheritedModel(models.Model):
    _inherit = ["inherited.model"]

    new_field = fields.Char(string="New Field")
```

可在[此处](https://github.com/odoo/odoo/blob/60e9410e9aa3be4a9db50f6f7534ba31fea3bc29/addons/account_fleet/models/account_move.py#L39-L47)找到一个向模型添加两个字段的实际示例。

按照约定，每个被继承的模型都在其各自的Python文件中定义。在我们的示例中，该文件为`models/inherited_model.py`。

> **练习**
> 向用户添加字段。
>
> - 向`res.users`添加以下字段：
>
> | 字段 | 类型 |
> |---|---|
> | property_ids | 引用`estate.property`中销售人员的字段的One2many反向字段 |
>
> - 向该字段添加域，以便其仅列出可用的房产。

在下一节中，让我们将该字段添加到视图中，并检查一切是否正常！

<a id="view-inheritance"></a>

## 视图继承

**参考**：与本主题相关的文档可在[继承](../../reference/user_interface/view_records.md#reference-view-records-inheritance)中找到。

> **注意**
> **目标**：在本节结束时，与销售人员关联的可用房产列表应显示在其用户表单视图中
>
> ![用户](https://www.odoo.com/documentation/19.0/_images/users.png)

Odoo没有直接修改现有视图（通过覆盖它们），而是提供了视图继承，其中子“扩展”视图被应用在根视图之上。这些扩展既可以向其父视图添加内容，也可以从中删除内容。

扩展视图使用`inherit_id`字段引用其父视图。其`arch`字段并不包含单个视图，而是包含多个`xpath`元素，这些元素用于选择并更改其父视图的内容：

```xml
<record id="inherited_model_view_form" model="ir.ui.view">
    <field name="name">inherited.model.form.inherit.test</field>
    <field name="model">inherited.model</field>
    <field name="inherit_id" ref="inherited.inherited_model_view_form"/>
    <field name="arch" type="xml">
        <!-- find field description and add the field
             new_field after it -->
        <xpath expr="//field[@name='description']" position="after">
          <field name="new_field"/>
        </xpath>
    </field>
</record>
```

`expr`

选择父视图中单个元素的[XPath](https://w3.org/TR/xpath)表达式。如果未匹配到任何元素或匹配到多个元素，则会引发错误

`position`

要应用于匹配元素的操作：

`inside`

将`xpath`的主体追加到匹配元素的末尾

`replace`

用`xpath`的主体替换匹配的元素，并用原始元素替换新主体中出现的任何`$0`节点

`before`

将`xpath`的主体作为同级节点插入到匹配元素之前

`after`

将`xpaths`的主体作为同级节点插入到匹配元素之后

`attributes`

使用`xpath`主体中的特殊`attribute`元素更改匹配元素的属性

匹配单个元素时，可以直接在要查找的元素上设置`position`属性。下面的两种继承具有相同的结果。

```xml
<xpath expr="//field[@name='description']" position="after">
    <field name="idea_ids" />
</xpath>

<field name="description" position="after">
    <field name="idea_ids" />
</field>
```

可在[此处](https://github.com/odoo/odoo/blob/691d1f087040f1ec7066e485d19ce3662dfc6501/addons/account_fleet/views/account_move_views.xml#L3-L17)找到视图继承扩展的示例。

> **练习**
> 向用户视图添加字段。
>
> 在新的笔记本页面中，将`property_ids`字段添加到`base.view_users_form`。
>
> 提示：可在[此处](https://github.com/odoo/odoo/blob/691d1f087040f1ec7066e485d19ce3662dfc6501/addons/gamification/views/res_users_views.xml#L5-L14)找到用户视图继承的示例。

由于其模块化概念，继承在Odoo中被广泛使用。请随时阅读相应的文档以获取更多信息！

在[下一章](./13_other_module.md)中，我们将学习如何与其他模块交互。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/12_inheritance.html
