---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/13_other_module.html
source_hash: sha256:c3f0c102abc643459028d48da0daf8efe4890f7a57ced46af4cccb46a3248657
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第13章：与其他模块交互

在[上一章](./12_inheritance.md)中，我们使用继承修改了模块的行为。在我们的房地产场景中，我们希望更进一步，能够为客户生成发票。Odoo提供了一个开票模块，因此直接从我们的房地产模块创建发票会很方便，即一旦房产被设为“已售”，就会在开票应用中创建一张发票。

## 具体示例：Account Move

> **注意**
> **目标**：在本节结束时：
>
> - 应创建一个新模块`estate_account`
> - 当房产售出时，应为买方开具一张发票
>
> ![发票创建](https://www.odoo.com/documentation/19.0/_images/create_inv.gif)

每当我们与另一个模块交互时，我们都需要牢记模块化。如果我们打算将我们的应用销售给房地产中介机构，有些机构可能想要开票功能，但其他机构可能不想要它。

<a id="link-module"></a>

### 链接模块

对于此类用例，常见方法是创建一个“链接”模块。在我们的案例中，该模块将依赖于`estate`和`account`，并将包含房地产房产的发票创建逻辑。这样，房地产模块和会计模块可以独立安装。当两者都安装后，链接模块会提供新功能。

> **练习**
> 创建一个链接模块。
>
> 创建`estate_account`模块，该模块依赖于`estate`和`account`模块。目前，它将是一个空壳。
>
> 提示：你已经在[本教程开头](./02_newapp.md)做过此操作。过程非常相似。

当`estate_account`模块出现在列表中时，继续安装它！你会注意到开票应用也被安装了。这是预期的，因为你的模块依赖于它。如果你卸载开票应用，你的模块也会被卸载。

<a id="invoice-creation"></a>

### 发票创建

现在是生成发票的时候了。我们想要向`estate.property`模型添加功能，即我们想要为房产售出时添加一些额外逻辑。这听起来熟悉吗？如果不熟悉，最好回到[上一章](./12_inheritance.md)，因为你可能错过了一些内容；-)

作为第一步，我们需要扩展在房产上按下[“已售”按钮](./09_actions.md)时调用的动作。为此，我们需要在`estate_account`模块中为`estate.property`模型创建一个[模型继承](./12_inheritance.md)。目前，被重写的动作将仅返回`super`调用。也许一个示例会让事情更清楚：

```
from odoo import models

class InheritedModel(models.Model):
    _inherit = ["inherited.model"]

    def inherited_action(self):
        return super().inherited_action()
```

一个实际示例可以在[此处](https://github.com/odoo/odoo/blob/f1f48cdaab3dd7847e8546ad9887f24a9e2ed4c1/addons/event_sale/models/account_move.py#L7-L16)找到。

> **练习**
> 添加发票创建的第一步。
>
> - 在`estate_account`模块的正确文件夹中创建一个`estate_property.py`文件。
> - `_inherit`继承`estate.property`模型。
> - 重写`action_sold`方法（你可能将其命名为其他名称）以返回`super`调用。
>
> 提示：为确保其正常工作，请在重写的方法中添加一个`print`或调试器断点。

它正常工作吗？如果没有，请检查所有Python文件是否已正确导入。

如果重写正常工作，我们可以继续创建发票。不幸的是，没有简单的方法知道如何在Odoo中创建任何给定对象。大多数时候，有必要查看其模型以找到必需字段并提供适当的值。

一个好的学习方法是查看其他模块如何实现你想要做的事情。例如，销售的基本流程之一是从销售订单创建发票。这看起来是一个很好的起点，因为它正是我们想要做的事情。花一些时间阅读并理解[_create_invoices](https://github.com/odoo/odoo/blob/f1f48cdaab3dd7847e8546ad9887f24a9e2ed4c1/addons/sale/models/sale.py#L610-L717)方法。当你因为这个简单任务看起来极其复杂而哭完之后，我们可以在本教程中继续前进。

要创建发票，我们需要以下信息：

- 一个`partner_id`：客户
- 一个`move_type`：它有几个[可能的值](https://github.com/odoo/odoo/blob/f1f48cdaab3dd7847e8546ad9887f24a9e2ed4c1/addons/account/models/account_move.py#L138-L147)
- 一个`journal_id`：会计日记账

这足以创建一张空发票。

> **练习**
> 添加发票创建的第二步。
>
> 在`action_sold`方法的重写中创建一个空的`account.move`：
>
> - `partner_id`取自当前的`estate.property`
> - `move_type`应对应于“客户发票”
>
> 提示：
>
> - 要创建对象，请使用`self.env[model_name].create(values)`，其中`values`是一个`dict`。
> - `create`方法不接受记录集作为字段值。

当房产被设为“已售”时，你现在应该会在开票／客户／发票中看到一张新创建的客户发票。

显然，到目前为止我们还没有任何发票行。要创建发票行，我们需要以下信息：

- `name`：该行的描述
- `quantity`
- `price_unit`

此外，发票行需要链接到发票。将行链接到发票的最简单且最高效的方法是在发票创建时包含所有行。为此，在`account.move`创建中包含`invoice_line_ids`字段，该字段是一个[`One2many`](../../reference/backend/orm.md#odoo.fields.One2many)。One2many和Many2many使用特殊的“命令”，这些命令已通过[`Command`](../../reference/backend/orm.md#odoo.fields.Command)命名空间变得人类可读。该命名空间表示要在记录集上执行的三元组命令。三元组最初是执行这些命令的唯一选项，但现在标准做法是改用该命名空间。格式是将它们放在一个按顺序执行的列表中。以下是一个在创建`test_model`时包含One2many字段`line_ids`的简单示例：

```
from odoo import Command

def inherited_action(self):
    self.env["test_model"].create(
        {
            "name": "Test",
            "line_ids": [
                Command.create({
                    "field_1": "value_1",
                    "field_2": "value_2",
                })
            ],
        }
    )
    return super().inherited_action()
```

> **练习**
> 添加发票创建的第三步。
>
> 在创建`account.move`期间添加两个发票行。每个售出的房产将按以下条件开票：
>
> - 售价的6%
> - 来自管理费的额外100.00
>
> 提示：按照上面的示例在创建时添加`invoice_line_ids`。对于每一行，我们需要一个`name`、`quantity`和`price_unit`。

本章可能是迄今为止所涵盖的最难的章节之一，但它最接近实际中的Odoo开发。在[下一章](./14_qwebintro.md)中，我们将介绍Odoo中使用的模板机制。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/13_other_module.html
