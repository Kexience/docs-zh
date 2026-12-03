---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/constraints/
source_hash: sha256:76b9963c0ab7a57bab535fa5ddfe202bc38184d169761d4a6a5fc9e165bbfa4e
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# PostgreSQL 特有的数据库约束

PostgreSQL 支持额外的数据完整性约束，可从 `django.contrib.postgres.constraints` 模块获得。它们通过模型的 [`Meta.constraints`](../../../models/options/index.md#django.db.models.Options.constraints) 选项添加。

## `ExclusionConstraint`

**class ExclusionConstraint(***, *name*, *expressions*, *index_type=None*, *condition=None*, *deferrable=None*, *include=None*, *violation_error_code=None*, *violation_error_message=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/constraints.py#L22)**

在数据库中创建排他约束。在内部，PostgreSQL 使用索引实现排他约束。默认索引类型是 [GiST](https://www.postgresql.org/docs/current/gist.html)。要使用它们，你需要在 PostgreSQL 上激活 [btree_gist 扩展](https://www.postgresql.org/docs/current/btree-gist.html)。可以使用 [`BtreeGistExtension`](../operations/index.md#django.contrib.postgres.operations.BtreeGistExtension) 迁移操作安装它。

如果你尝试插入与已有行冲突的新行，会抛出 [`IntegrityError`](../../../exceptions/index.md#django.db.IntegrityError)。更新与已有行冲突时同样如此。

排他约束在[模型验证](../../../models/instances/index.md#validating-objects)期间检查。

### `name`

**ExclusionConstraint.name**

参见 [`BaseConstraint.name`](../../../models/constraints/index.md#django.db.models.BaseConstraint.name)。

### `expressions`

**ExclusionConstraint.expressions**

一个由二元组组成的可迭代对象。第一个元素是表达式或字符串。第二个元素是以字符串表示的 SQL 运算符。为避免拼写错误，可以使用 [`RangeOperators`](../fields/index.md#django.contrib.postgres.fields.RangeOperators)，它把运算符映射为字符串。例如：

```python
expressions = [
    ("timespan", RangeOperators.ADJACENT_TO),
    (F("room"), RangeOperators.EQUAL),
]
```

> **运算符限制。**
>
> 排他约束中只能使用可交换的运算符。

可以使用 [`OpClass()`](../indexes/index.md#django.contrib.postgres.indexes.OpClass) 表达式为约束表达式指定自定义的[运算符类](https://www.postgresql.org/docs/current/indexes-opclass.html)。例如：

```python
expressions = [
    (OpClass("circle", name="circle_ops"), RangeOperators.OVERLAPS),
]
```

会使用 `circle_ops` 在 `circle` 上创建一个排他约束。

### `index_type`

**ExclusionConstraint.index_type**

约束的索引类型。可接受的值为 `GiST`、`Hash` 或 `SPGiST`。匹配时不区分大小写。如果未提供，默认索引类型为 `GIST`。

Django 6.1 中的变更：

添加了对使用 Hash 索引的排他约束的支持。

### `condition`

**ExclusionConstraint.condition**

一个 [`Q`](../../../models/querysets/index.md#django.db.models.Q) 对象，用于指定把约束限制到部分行的条件。例如 `condition=Q(cancelled=False)`。

这些条件与 [`django.db.models.Index.condition`](../../../models/indexes/index.md#django.db.models.Index.condition) 具有相同的数据库限制。

### `deferrable`

**ExclusionConstraint.deferrable**

设置该参数可创建可延迟的排他约束。可接受的值为 `Deferrable.DEFERRED` 或 `Deferrable.IMMEDIATE`。例如：

```python
from django.contrib.postgres.constraints import ExclusionConstraint
from django.contrib.postgres.fields import RangeOperators
from django.db.models import Deferrable

ExclusionConstraint(
    name="exclude_overlapping_deferred",
    expressions=[
        ("timespan", RangeOperators.OVERLAPS),
    ],
    deferrable=Deferrable.DEFERRED,
)
```

默认情况下约束不延迟。延迟约束直到事务结束时才会强制执行。立即约束在每条命令之后立即强制执行。

> **警告**
>
> 延迟的排他约束可能导致[性能损失](https://www.postgresql.org/docs/current/sql-createtable.html#id-1.9.3.85.9.4)。

### `include`

**ExclusionConstraint.include**

一个列表或元组，包含要作为非键列纳入覆盖排他约束的字段名。这允许对只选择被包含字段（[`include`](#django.contrib.postgres.constraints.ExclusionConstraint.include)）且只按被索引字段（[`expressions`](#django.contrib.postgres.constraints.ExclusionConstraint.expressions)）过滤的查询使用仅索引扫描。

GiST 和 SP-GiST 索引支持 `include`。

### `violation_error_code`

**ExclusionConstraint.violation_error_code**

在[模型验证](../../../models/instances/index.md#validating-objects)期间抛出 `ValidationError` 时使用的错误码。默认为 `None`。

### `violation_error_message`

在[模型验证](../../../models/instances/index.md#validating-objects)期间抛出 `ValidationError` 时使用的错误消息。默认为 [`BaseConstraint.violation_error_message`](../../../models/constraints/index.md#django.db.models.BaseConstraint.violation_error_message)。

### 示例

下面的示例限制同一房间内的预订不得重叠，但不考虑已取消的预订：

```python
from django.contrib.postgres.constraints import ExclusionConstraint
from django.contrib.postgres.fields import DateTimeRangeField, RangeOperators
from django.db import models
from django.db.models import Q

class Room(models.Model):
    number = models.IntegerField()

class Reservation(models.Model):
    room = models.ForeignKey("Room", on_delete=models.CASCADE)
    timespan = DateTimeRangeField()
    cancelled = models.BooleanField(default=False)

    class Meta:
        constraints = [
            ExclusionConstraint(
                name="exclude_overlapping_reservations",
                expressions=[
                    ("timespan", RangeOperators.OVERLAPS),
                    ("room", RangeOperators.EQUAL),
                ],
                condition=Q(cancelled=False),
            ),
        ]
```

如果你的模型使用两个字段而不是 PostgreSQL 原生的范围类型来定义范围，你应该写出使用等效函数（例如 `TsTzRange()`）的表达式，并使用该字段的定界符。大多数情况下，定界符是 `'[)'`，表示下界包含、上界不包含。你可以使用 [`RangeBoundary`](../fields/index.md#django.contrib.postgres.fields.RangeBoundary)，它提供了针对[范围边界](https://www.postgresql.org/docs/current/rangetypes.html#RANGETYPES-INCLUSIVITY)的表达式映射。例如：

```python
from django.contrib.postgres.constraints import ExclusionConstraint
from django.contrib.postgres.fields import (
    DateTimeRangeField,
    RangeBoundary,
    RangeOperators,
)
from django.db import models
from django.db.models import Func, Q

class TsTzRange(Func):
    function = "TSTZRANGE"
    output_field = DateTimeRangeField()

class Reservation(models.Model):
    room = models.ForeignKey("Room", on_delete=models.CASCADE)
    start = models.DateTimeField()
    end = models.DateTimeField()
    cancelled = models.BooleanField(default=False)

    class Meta:
        constraints = [
            ExclusionConstraint(
                name="exclude_overlapping_reservations",
                expressions=[
                    (
                        TsTzRange("start", "end", RangeBoundary()),
                        RangeOperators.OVERLAPS,
                    ),
                    ("room", RangeOperators.EQUAL),
                ],
                condition=Q(cancelled=False),
            ),
        ]
```
