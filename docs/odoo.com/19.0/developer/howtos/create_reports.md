---
source_url: https://www.odoo.com/documentation/19.0/developer/howtos/create_reports.html
source_hash: sha256:e84218d396c925dc0c41180af89cd2b4fa952f2caeb2cf84db6c137a3a44b843
translated_at: 2026-12-01T11:01:49+08:00
translation_version: 1
---

# 创建自定义报表

SQL视图是一种用于创建自定义报表以显示无法通过现有模型的字段和视图显示的数据的技术。换句话说，该技术有助于避免仅为数据分析目的而不必要地创建和计算额外字段。

<a id="create-a-model"></a>

## 创建模型

SQL视图的创建方式与标准模型类似：

```python
from odoo import fields, models


class ModuleReport(models.Model):
    _name = 'module.report'
    _description = "Module Report"
    _rec_name = 'module_field'
    _auto = False
```

其中属性：

- `_auto = False`表示我们不想将模型存储在数据库中
- `_rec_name`表示模型的哪个字段代表记录的名称（即打开记录的表单视图时将在导航面包屑中使用的名称）

其字段的定义方式与标准模型相同，只是每个字段都标记为`readonly=True`。

> **注意**
> 别忘了将新模型添加到安全文件中。

<a id="populate-the-model"></a>

## 填充模型

有两种方式可以填充SQL视图的表：

- 重写`BaseModel.init()`方法，
- 设置`_table_query`属性。

无论使用哪种方式，都将执行SQL查询来填充模型。因此，可以使用任何SQL命令来收集和/或计算所需数据，并且您应牢记您正在绕过ORM（即，如果您尚未阅读[Odoo中的安全](../reference/backend/security.md#reference-security)，最好通读一遍）。从`SELECT`返回的列将填充模型的字段，因此请确保列名与字段名匹配，或使用匹配的别名。

BaseModel.init()

_table_query

在大多数情况下，重写`BaseModel.init()`方法是标准且更优的选择。它需要导入`tools`，通常按如下方式编写：

```python
def init(self):
    tools.drop_view_if_exists(self.env.cr, self._table)
    self.env.cr.execute("""CREATE or REPLACE VIEW %s as (
                           SELECT
                              %s
                           FROM
                              %s
        )""" % (self._table, self._select(), self._from()))
```

`tools.drop_view_if_exists`确保在执行SQL查询时不会创建冲突的视图。将查询的不同部分分开以便更轻松地扩展模型是标准做法。查询究竟如何在各方法之间拆分并没有统一标准，但至少`_select`和`_from`方法是常见的，当然，所有这些方法都将返回字符串。

> **另见**
> [使用BaseModel.init()重写的SQL视图示例](https://github.com/odoo/odoo/blob/19.0/addons/project/report/project_report.py)

当视图依赖于上下文时，将使用`_table_query`属性。通常按如下方式编写：

```python
@property
def _table_query(self):
    return 'SELECT %s FROM %s' % (self._select(), self._from())
```

并且遵循与`BaseModel.init()`相同的`_select`和`_from`方法标准。

应该使用该属性而不是重写`BaseModel.init()`的一个示例是在多公司和多币种环境中，当用户在公司之间切换时，需要使用货币汇率转换与货币相关的金额。

> **另见**
> [使用_table_query的SQL视图示例](https://github.com/odoo/odoo/blob/19.0/addons/account/report/account_invoice_report.py)

<a id="use-the-model"></a>

## 使用模型

SQL视图的视图和菜单项的创建和使用方式与任何其他Odoo模型相同。您已准备好开始使用SQL视图。祝您使用愉快！

<a id="extra-tips"></a>

## 额外提示

SQL视图中的一个常见错误是没有考虑由于表JOIN导致某些数据重复。这在使用字段的`aggregator`和/或透视表视图时可能导致计数错误。最好使用足够的数据测试SQL视图，以确保生成的字段值符合预期。

如果您有一个不想用作度量（即在透视表或图表视图中）的字段，请向其添加`store=False`，它将不会显示。

---

本文档译自 Odoo 19.0 官方开发者文档：https://www.odoo.com/documentation/19.0/developer/howtos/create_reports.html
