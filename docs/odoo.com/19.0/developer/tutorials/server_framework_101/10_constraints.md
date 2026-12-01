---
source_url: https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/10_constraints.html
source_hash: sha256:40034261738ff3b562b2a820f38635a91ac4b0db67923c62c825f80522d9b790
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 第10章：约束

[上一章](./09_actions.md)介绍了向我们的模型添加一些业务逻辑的能力。我们现在可以将按钮链接到业务代码，但如何防止用户输入不正确的数据？例如，在我们的房地产模块中，没有任何机制可以阻止用户设置负的预期价格。

Odoo提供了两种设置自动验证不变量的方法：[`Python constraints`](../../reference/backend/orm.md#odoo.api.constrains)和`SQL constraints`。

<a id="sql"></a>

## SQL

**参考**：与本主题相关的文档可以在[模型](../../reference/backend/orm.md#reference-orm-models)和[PostgreSQL文档](https://www.postgresql.org/docs/12/ddl-constraints.html)中找到。

> **注意**
> **目标**：在本节结束时：
>
> - 金额应为（严格）正数
>
> ![金额上的约束](https://www.odoo.com/documentation/19.0/_images/sql_01.gif)
>
> - 房产类型和标签应具有唯一名称
>
> ![名称上的约束](https://www.odoo.com/documentation/19.0/_images/sql_02.gif)

SQL对象通过`Constraint`属性定义。

简单示例：

```python
_check_percentage = models.Constraint(
    'CHECK(percentage >= 0 AND percentage <= 100)',
    'The percentage of an analytic distribution should be between 0 and 100.',
)
```

> **练习**
> 添加SQL约束。
>
> 向其相应的模型添加以下约束：
>
> - 房产预期价格必须严格为正
> - 房产售价必须为正
> - 报价价格必须严格为正
> - 房产标签名称和房产类型名称必须唯一
>
> 提示：在Odoo代码库中搜索`unique`关键字以查找唯一名称的示例。

使用`-u estate`选项重启服务器以查看结果。请注意，您可能拥有会阻止设置SQL约束的数据。可能会弹出类似以下内容的错误消息：

```text
ERROR rd-demo odoo.schema: Table 'estate_property_offer': unable to add constraint 'estate_property_offer_check_price' as CHECK(price > 0)
```

例如，如果某些报价的价格为零，则无法应用该约束。您可以删除有问题的数据以应用新的约束。

<a id="python"></a>

## Python

**参考**：与本主题相关的文档可以在[`constrains()`](../../reference/backend/orm.md#odoo.api.constrains)中找到。

> **注意**
> **目标**：在本节结束时，将无法接受低于预期价格90%的报价。
>
> ![Python约束](https://www.odoo.com/documentation/19.0/_images/python.gif)

SQL约束是确保数据一致性的有效方法。但可能需要进行更复杂的检查，这需要Python代码。在这种情况下，我们需要Python约束。

Python约束被定义为使用[`constrains()`](../../reference/backend/orm.md#odoo.api.constrains)装饰的方法，并在记录集上调用。该装饰器指定约束中涉及哪些字段。当修改这些字段中的任何一个时，会自动评估该约束。如果其不变量未得到满足，该方法应引发异常：

```
from odoo.exceptions import ValidationError

...

@api.constrains('date_end')
def _check_date_end(self):
    for record in self:
        if record.date_end < fields.Date.today():
            raise ValidationError("The end date cannot be set in the past")
    # all records passed the test, don't return anything
```

可以在[此处](https://github.com/odoo/odoo/blob/274dd3bf503e1b612179db92e410b336bfaecfb4/addons/stock/models/stock_quant.py#L239-L244)找到一个简单示例。

> **练习**
> 添加Python约束。
>
> 添加约束，使售价不能低于预期价格的90%。
>
> 提示：在报价被验证之前，售价为零。您需要微调检查以将此考虑在内。
>
> > **警告**
> > 在处理浮点数时，始终使用来自`odoo.tools.float_utils`的`float_compare()`和`float_is_zero()`方法！
>
> 确保每次更改售价或预期价格时都会触发该约束！

SQL约束通常比Python约束更高效。当性能很重要时，始终优先选择SQL约束而非Python约束。

我们的房地产模块开始看起来不错了。我们添加了一些业务逻辑，现在我们确保数据是一致的。然而，用户界面仍然有点粗糙。让我们看看如何在[下一章](./11_sprinkles.md)中改进它。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/tutorials/server_framework_101/10_constraints.html
