---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/09_actions.html
source_hash: sha256:9bb2a53b5bba60515136c3ef0c41fcad49c4c02f1160454828997d77fbca924d
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第9章：准备好迎接一些动作了吗？

到目前为止，我们主要通过声明字段和视图来构建我们的模块。我们刚刚在[上一章](./08_compute_onchange.md)中借助计算字段和onchange引入了业务逻辑。在任何真实的业务场景中，我们都希望将一些业务逻辑关联到动作按钮。在我们的房地产示例中，我们希望能够：

- 取消房产或将房产设为已售
- 接受或拒绝报价

有人可能会说，我们已经可以通过手动更改状态来完成这些操作，但这并不是很方便。此外，我们还想添加一些额外的处理：当报价被接受时，我们想为该房产设置售价和买家。

<a id="object-type"></a>

## 对象类型

**参考**：与本主题相关的文档可以在[动作](../../reference/backend/actions.md)和[错误管理](../../reference/backend/orm.md#reference-exceptions)中找到。

> **注意**
> **目标**：在本节结束时：
>
> - 您应该能够取消房产或将房产设为已售：
>
> ![取消并设为已售](https://www.odoo.com/documentation/19.0/_images/property.gif)
>
> 已取消的房产无法出售，已售的房产无法取消。为了清晰起见，已在视图上添加了`state`字段。
>
> - 您应该能够接受或拒绝报价：
>
> ![接受或拒绝报价](https://www.odoo.com/documentation/19.0/_images/offer_01.gif)
>
> - 一旦报价被接受，应设置售价和买家：
>
> ![接受报价](https://www.odoo.com/documentation/19.0/_images/offer_02.gif)

在我们的房地产模块中，我们希望将业务逻辑与一些按钮关联起来。最常见的方法是：

- 在视图中添加一个按钮，例如在视图的`header`中：

```xml
<form>
    <header>
        <button name="action_do_something" type="object" string="Do Something"/>
    </header>
    <sheet>
        <field name="name"/>
    </sheet>
</form>
```

- 并将此按钮关联到业务逻辑：

```python
from odoo import fields, models

class TestAction(models.Model):
    _name = "test.action"

    name = fields.Char()

    def action_do_something(self):
        for record in self:
            record.name = "Something"
        return True
```

通过为我们的按钮指定`type="object"`，Odoo框架将在给定的模型上执行带有`name="action_do_something"`的Python方法。

第一个需要注意的重要细节是，我们的方法名没有以下划线（`_`）为前缀。这使我们的方法成为**公共**方法，可以直接从Odoo界面调用（通过RPC调用）。到目前为止，我们创建的所有方法（compute、onchange）都是在内部调用的，因此我们使用了以下划线为前缀的**私有**方法。除非需要从用户界面调用，否则应始终将方法定义为私有。

另请注意，我们在`self`上循环。始终假设方法可以在多条记录上调用；这更有利于重用。

最后，公共方法应始终返回一些内容，以便可以通过XML-RPC调用。如有疑问，只需`return True`。

Odoo源代码中有数百个示例。一个示例是此[视图中的按钮](https://github.com/odoo/odoo/blob/55cccddeb12a2096730e4fadc84c52fa838b1aec/addons/crm/views/crm_lead_views.xml#L9-L11)及其[相应的Python方法](https://github.com/odoo/odoo/blob/cd9af815ba591935cda367d33a1d090f248dd18d/addons/crm/models/crm_lead.py#L746-L760)

> **练习**
> 取消房产并将其设为已售。
>
> - 将‘Cancel’和‘Sold’按钮添加到`estate.property`模型。已取消的房产不能设为已售，已售的房产不能取消。
>   请参考**目标**的第一张图片以了解预期结果。
>   提示：为了引发错误，您可以使用[UserError](../../reference/backend/orm.md#reference-exceptions)函数。Odoo源代码中有很多示例；-）
> - 将‘Accept’和‘Refuse’按钮添加到`estate.property.offer`模型。
>   请参考**目标**的第二张图片以了解预期结果。
>   提示：要将图标用作按钮，请查看[此示例](https://github.com/odoo/odoo/blob/cd9af815ba591935cda367d33a1d090f248dd18d/addons/event/views/event_views.xml#L521)。
> - 当报价被接受时，为相应的房产设置买家和售价。
>   请参考**目标**的第三张图片以了解预期结果。
>   请注意：在现实生活中，给定房产只能接受一个报价！

<a id="action-type"></a>

## 动作类型

在[第5章：终于有了可以体验的界面](./05_firstui.md)中，我们创建了一个关联到菜单的动作。您可能想知道是否可以将动作关联到按钮。好消息是，可以！其中一种方法是：

```xml
<button type="action" name="%(test.test_model_action)d" string="My Action"/>
```

我们使用`type="action"`，并在`name`中引用[外部标识符](../../glossary.md#term-external-identifier)。

在[下一章](./10_constraints.md)中，我们将了解如何在Odoo中防止录入不正确的数据。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/09_actions.html
