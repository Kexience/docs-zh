---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/08_compute_onchange.html
source_hash: sha256:555b77bc97fc40a953d50c5bb49380d3a84518f0b9407fd13b7e9f8bcd6d04fe
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第8章：计算字段与Onchange

[模型之间的关系](./07_relations.md)是任何Odoo模块的关键组成部分。它们对于任何业务场景的建模都是必要的。然而，我们可能希望在给定模型内的字段之间建立关联。有时，一个字段的值由其他字段的值决定，而有时我们希望帮助用户进行数据录入。

这些情况可以通过计算字段和Onchange的概念来支持。虽然本章在技术上并不复杂，但这两个概念的语义非常重要。这也是我们第一次编写Python逻辑。到目前为止，除了类定义和字段声明之外，我们还没有编写过其他内容。

<a id="computed-fields"></a>

## 计算字段

**参考**：与本主题相关的文档可以在[计算字段](../../reference/backend/orm.md#reference-fields-compute)中找到。

> **注意**
> **目标**：在本节结束时：
>
> - 在房产模型中，应计算总面积和最高报价：
>
> ![计算字段](https://www.odoo.com/documentation/19.0/_images/compute.gif)
>
> - 在房产报价模型中，应计算有效期日期，且该日期可以更新：
>
> ![带反向函数的计算字段](https://www.odoo.com/documentation/19.0/_images/compute_inverse.gif)

在我们的房地产模块中，我们已经定义了居住面积以及花园面积。因此，将总面积定义为这两个字段之和是很自然的。我们将为此使用计算字段的概念，即给定字段的值将根据其他字段的值计算得出。

到目前为止，字段都是直接存储到数据库中并直接从数据库中检索的。字段也可以是*计算*的。在这种情况下，字段的值不是从数据库中检索的，而是通过调用模型的方法实时计算得出的。

要创建计算字段，请创建一个字段并将其属性`compute`设置为某个方法的名称。计算方法应为`self`中的每条记录设置计算字段的值。

按照约定，`compute`方法是私有的，这意味着它们不能从表示层调用，只能从业务层调用（请参阅[第1章：架构概述](./01_architecture.md#tutorials-server-framework-101-01-architecture)）。私有方法的名称以下划线`_`开头。

<a id="dependencies"></a>

### 依赖

计算字段的值通常取决于所计算记录中其他字段的值。ORM要求开发者使用装饰器[`depends()`](../../reference/backend/orm.md#odoo.api.depends)在计算方法上指定这些依赖。当其某些依赖发生修改时，ORM会使用给定的依赖来触发该字段的重新计算：

```
from odoo import api, fields, models

class TestComputed(models.Model):
    _name = "test.computed"

    total = fields.Float(compute="_compute_total")
    amount = fields.Float()

    @api.depends("amount")
    def _compute_total(self):
        for record in self:
            record.total = 2.0 * record.amount
```

> **注意**
> `self`是一个集合。
>
> 对象`self`是一个*记录集*，即记录的有序集合。它支持对集合的标准Python操作，例如`len(self)`和`iter(self)`，以及额外的集合操作，例如`recs1 | recs2`。
>
> 对`self`进行迭代会逐条给出记录，其中每条记录本身都是大小为1的集合。你可以使用点表示法访问／设置单条记录上的字段，例如`record.name`。

在Odoo中可以找到许多计算字段的示例。[此处](https://github.com/odoo/odoo/blob/713dd3777ca0ce9d121d5162a3d63de3237509f4/addons/account/models/account_move.py#L3420-L3423)有一个简单的示例。

> **练习**
> 计算总面积。
>
> - 将`total_area`字段添加到`estate.property`。它被定义为`living_area`与`garden_area`之和。
> - 如本节**目标**的第一张图片所示，将该字段添加到表单视图中。

对于关系字段，可以使用经过某个字段的路径作为依赖：

```
description = fields.Char(compute="_compute_description")
partner_id = fields.Many2one("res.partner")

@api.depends("partner_id.name")
def _compute_description(self):
    for record in self:
        record.description = "Test for partner %s" % record.partner_id.name
```

该示例是使用[`Many2one`](../../reference/backend/orm.md#odoo.fields.Many2one)给出的，但它对[`Many2many`](../../reference/backend/orm.md#odoo.fields.Many2many)或[`One2many`](../../reference/backend/orm.md#odoo.fields.One2many)同样有效。可以在[此处](https://github.com/odoo/odoo/blob/713dd3777ca0ce9d121d5162a3d63de3237509f4/addons/account/models/account_reconcile_model.py#L248-L251)找到一个示例。

让我们在我们的模块中通过以下练习来尝试一下！

> **练习**
> 计算最高报价。
>
> - 将`best_price`字段添加到`estate.property`。它被定义为报价的`price`中的最高值（即最大值）。
> - 如本节**目标**的第一张图片所示，将该字段添加到表单视图中。
>
> 提示：你可能想尝试使用`mapped()`方法。请参阅[此处](https://github.com/odoo/odoo/blob/f011c9aacf3a3010c436d4e4f408cd9ae265de1b/addons/account/models/account_payment.py#L686)以获取一个简单的示例。

<a id="inverse-function"></a>

### 反向函数

你可能已经注意到，计算字段默认是只读的。这是预期的，因为用户不应设置值。

在某些情况下，能够直接设置值可能仍然有用。在我们的房地产示例中，我们可以为报价定义有效期时长并设置有效期日期。我们希望能够设置时长或日期中的任一个，而其中一个会影响另一个。

为了支持这一点，Odoo提供了使用`inverse`函数的能力：

```
from odoo import api, fields, models

class TestComputed(models.Model):
    _name = "test.computed"

    total = fields.Float(compute="_compute_total", inverse="_inverse_total")
    amount = fields.Float()

    @api.depends("amount")
    def _compute_total(self):
        for record in self:
            record.total = 2.0 * record.amount

    def _inverse_total(self):
        for record in self:
            record.amount = record.total / 2.0
```

可以在[此处](https://github.com/odoo/odoo/blob/2ccf0bd0dcb2e232ee894f07f24fdc26c51835f7/addons/crm/models/crm_lead.py#L308-L317)找到一个示例。

计算方法设置字段，而反向方法设置字段的依赖。

请注意，`inverse`方法在保存记录时被调用，而`compute`方法在每次其依赖发生变化时被调用。

> **练习**
> 为报价计算有效期日期。
>
> - 将以下字段添加到`estate.property.offer`模型：
>
> | 字段 | 类型 | 默认值 |
> |---|---|---|
> | validity | Integer | 7 |
> | date_deadline | Date |  |
>
> 其中，`date_deadline`是一个计算字段，它被定义为报价中两个字段之和：`create_date`和`validity`。定义一个适当的反向函数，以便用户可以设置日期或有效期中的任一个。
>
> 提示：`create_date`仅在创建记录时才会被填充，因此你将需要一个回退以防止在创建时崩溃。
>
> - 如本节**目标**的第二张图片所示，将这些字段添加到表单视图和列表视图中。

<a id="additional-information"></a>

### 附加信息

计算字段默认**不存储**在数据库中。因此，除非定义了`search`方法，否则**不可能**在计算字段上进行搜索。本主题超出了本培训的范围，因此我们不会涉及。可以在[此处](https://github.com/odoo/odoo/blob/f011c9aacf3a3010c436d4e4f408cd9ae265de1b/addons/event/models/event_event.py#L188)找到一个示例。

另一种解决方案是使用`store=True`属性来存储字段。虽然这通常很方便，但请注意添加到模型的潜在计算负载。让我们重用我们的示例：

```
description = fields.Char(compute="_compute_description", store=True)
partner_id = fields.Many2one("res.partner")

@api.depends("partner_id.name")
def _compute_description(self):
    for record in self:
        record.description = "Test for partner %s" % record.partner_id.name
```

每次业务伙伴的`name`发生更改时，所有引用它的**所有记录**的`description`都会自动重新计算！当数百万条记录需要重新计算时，这很快就会变得难以承受。

还值得注意的是，计算字段可以依赖于另一个计算字段。ORM足够智能，能够以正确的顺序重新计算所有依赖……但有时会以降低性能为代价。

一般来说，在定义计算字段时必须始终牢记性能。字段越复杂，计算所需的时间就越长（例如，具有大量依赖，或者当计算字段依赖于其他计算字段时）。始终花一些时间预先评估计算字段的成本。大多数时候，只有当你的代码到达生产服务器时，你才会意识到它拖慢了整个流程。这可不好:-(

## Onchange

**参考**：与本主题相关的文档可以在[`onchange()`](../../reference/backend/orm.md#odoo.api.onchange)中找到：

> **注意**
> **目标**：在本节结束时，启用花园将设置默认面积10和朝向北。
>
> ![Onchange](https://www.odoo.com/documentation/19.0/_images/onchange.gif)

在我们的房地产模块中，我们还希望帮助用户进行数据录入。当设置了“garden”字段时，我们希望为花园面积以及朝向提供默认值。此外，当取消设置“garden”字段时，我们希望花园面积重置为零并移除朝向。在这种情况下，给定字段的值会修改其他字段的值。

“onchange”机制提供了一种方式，使客户端界面能够在用户填写字段值时更新表单，而无需向数据库保存任何内容。为实现这一点，我们定义一个方法，其中`self`表示表单视图中的记录，并使用[`onchange()`](../../reference/backend/orm.md#odoo.api.onchange)对其进行装饰，以指定它由哪个字段触发。你对`self`所做的任何更改都将反映在表单上：

```
from odoo import api, fields, models

class TestOnchange(models.Model):
    _name = "test.onchange"

    name = fields.Char(string="Name")
    description = fields.Char(string="Description")
    partner_id = fields.Many2one("res.partner", string="Partner")

    @api.onchange("partner_id")
    def _onchange_partner_id(self):
        self.name = "Document for %s" % (self.partner_id.name)
        self.description = "Default description for %s" % (self.partner_id.name)
```

在此示例中，更改业务伙伴还将更改名称和描述的值。之后是否更改名称和描述的值由用户决定。另请注意，我们没有对`self`进行循环，这是因为该方法仅在表单视图中触发，其中`self`始终是单条记录。

> **练习**
> 设置花园面积和朝向的值。
>
> 在`estate.property`模型中创建一个`onchange`，以便在garden设置为True时为花园面积（10）和朝向（北）设置值。取消设置时，清空这些字段。

<a id="id1"></a>

### 附加信息

Onchange方法还可以返回非阻塞警告消息（[示例](https://github.com/odoo/odoo/blob/cd9af815ba591935cda367d33a1d090f248dd18d/addons/payment_authorize/models/payment.py#L34-L36)）。

<a id="how-to-use-them"></a>

## 如何使用它们？

对于计算字段和Onchange的使用没有严格的规则。

在许多情况下，计算字段和Onchange都可用于实现相同的结果。始终优先选择计算字段，因为它们也会在表单视图上下文之外被触发。永远不要使用Onchange向模型添加业务逻辑。这是一个**非常糟糕**的想法，因为Onchange在以编程方式创建记录时不会自动触发；它们仅在表单视图中触发。

计算字段和Onchange的常见陷阱是试图通过添加太多逻辑来表现得“过于聪明”。这可能会产生与预期相反的结果：最终用户会对所有的自动化感到困惑。

计算字段往往更容易调试：这样的字段由给定方法设置，因此很容易跟踪值何时被设置。另一方面，Onchange可能会令人困惑：很难知道Onchange的影响范围。由于多个Onchange方法可能设置相同的字段，因此很容易变得难以跟踪值来自何处。

在使用已存储的计算字段时，请密切注意依赖。当计算字段依赖于其他计算字段时，更改一个值可能会触发大量重新计算。这会导致性能不佳。

在[下一章](./09_actions.md)中，我们将了解如何在单击按钮时触发一些业务逻辑。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/08_compute_onchange.html
