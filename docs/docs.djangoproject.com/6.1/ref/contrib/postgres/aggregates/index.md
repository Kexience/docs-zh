---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/aggregates/
source_hash: sha256:46cbdb477a046cf9e69eaab9d872f13bc798925b97d393dc96433ef5c80b8ed6
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# PostgreSQL 特有的聚合函数

这些函数可从 `django.contrib.postgres.aggregates` 模块导入。它们在 [PostgreSQL 文档](https://www.postgresql.org/docs/current/functions-aggregate.html)中有更详细的说明。

> **注意**
>
> 所有函数都没有默认别名，因此你必须显式提供一个。例如：
>
> ```pycon
> >>> SomeModel.objects.aggregate(arr=ArrayAgg("somefield"))
> {'arr': [0, 1, 2]}
> ```

> **通用聚合选项**
>
> 所有聚合都有 [filter](../../../models/querysets/index.md#aggregate-filter) 关键字参数，大多数还有 [default](../../../models/querysets/index.md#aggregate-default) 关键字参数。

## 通用聚合函数

### `ArrayAgg`

**class ArrayAgg(*expression*, *distinct=False*, *filter=None*, *default=None*, *order_by=()*, ***extra*)**

返回一个值的列表，包含 null，拼接为一个数组；如果没有值则返回 `default`。

**distinct**

一个可选的布尔参数，决定数组中的值是否去重。默认为 `False`。

**order_by**

一个可选的字符串，为字段名（可带 `"-"` 前缀表示降序），或者一个表达式（或字符串和/或表达式组成的元组或列表），用于指定结果列表中元素的顺序。

示例：

```python
from django.db.models import F

ArrayAgg("a_field", order_by="-some_field")
ArrayAgg("a_field", order_by=F("some_field").desc())
```

### `BitAnd`

**class BitAnd(*expression*, *filter=None*, *default=None*, ***extra*)**

返回所有非 null 输入值按位 `AND` 的结果，类型为 `int`；如果所有值都为 null 则返回 `default`。

自 6.1 版起弃用：该类已弃用，请改用通用可用的 [`BitAnd`](../../../models/querysets/index.md#django.db.models.BitAnd) 类。

### `BitOr`

**class BitOr(*expression*, *filter=None*, *default=None*, ***extra*)**

返回所有非 null 输入值按位 `OR` 的结果，类型为 `int`；如果所有值都为 null 则返回 `default`。

自 6.1 版起弃用：该类已弃用，请改用通用可用的 [`BitOr`](../../../models/querysets/index.md#django.db.models.BitOr) 类。

### `BitXor`

**class BitXor(*expression*, *filter=None*, *default=None*, ***extra*)**

返回所有非 null 输入值按位 `XOR` 的结果，类型为 `int`；如果所有值都为 null 则返回 `default`。

自 6.1 版起弃用：该类已弃用，请改用通用可用的 [`BitXor`](../../../models/querysets/index.md#django.db.models.BitXor) 类。

### `BoolAnd`

**class BoolAnd(*expression*, *filter=None*, *default=None*, ***extra*)**

如果所有输入值都为真，返回 `True`；如果所有值都为 null 或没有值，返回 `default`；否则返回 `False`。

用法示例：

```python
class Comment(models.Model):
    body = models.TextField()
    published = models.BooleanField()
    rank = models.IntegerField()
```

```pycon
>>> from django.db.models import Q
>>> from django.contrib.postgres.aggregates import BoolAnd
>>> Comment.objects.aggregate(booland=BoolAnd("published"))
{'booland': False}
>>> Comment.objects.aggregate(booland=BoolAnd(Q(rank__lt=100)))
{'booland': True}
```

### `BoolOr`

**class BoolOr(*expression*, *filter=None*, *default=None*, ***extra*)**

如果至少有一个输入值为真，返回 `True`；如果所有值都为 null 或没有值，返回 `default`；否则返回 `False`。

用法示例：

```python
class Comment(models.Model):
    body = models.TextField()
    published = models.BooleanField()
    rank = models.IntegerField()
```

```pycon
>>> from django.db.models import Q
>>> from django.contrib.postgres.aggregates import BoolOr
>>> Comment.objects.aggregate(boolor=BoolOr("published"))
{'boolor': True}
>>> Comment.objects.aggregate(boolor=BoolOr(Q(rank__gt=2)))
{'boolor': False}
```

### `JSONBAgg`

**class JSONBAgg(*expressions*, *distinct=False*, *filter=None*, *default=None*, *order_by=()*, ***extra*)**

把输入值作为一个 `JSON` 数组返回；如果没有值则返回 `default`。你可以使用[键和索引查找](../../../../topics/db/queries/index.md#std-fieldlookup-jsonfield.key)查询结果。

**distinct**

一个可选的布尔参数，决定数组中的值是否去重。默认为 `False`。

**order_by**

一个可选的字符串，为字段名（可带 `"-"` 前缀表示降序），或者一个表达式（或字符串和/或表达式组成的元组或列表），用于指定结果列表中元素的顺序。

示例与 [`ArrayAgg.order_by`](#django.contrib.postgres.aggregates.ArrayAgg.order_by) 相同。

用法示例：

```python
class Room(models.Model):
    number = models.IntegerField(unique=True)

class HotelReservation(models.Model):
    room = models.ForeignKey("Room", on_delete=models.CASCADE)
    start = models.DateTimeField()
    end = models.DateTimeField()
    requirements = models.JSONField(blank=True, null=True)
```

```pycon
>>> from django.contrib.postgres.aggregates import JSONBAgg
>>> Room.objects.annotate(
...     requirements=JSONBAgg(
...         "hotelreservation__requirements",
...         order_by="-hotelreservation__start",
...     )
... ).filter(requirements__0__sea_view=True).values("number", "requirements")
<QuerySet [{'number': 102, 'requirements': [
    {'parking': False, 'sea_view': True, 'double_bed': False},
    {'parking': True, 'double_bed': True}
]}]>
```

### `StringAgg`

**class StringAgg(*expression*, *delimiter*, *distinct=False*, *filter=None*, *default=None*, *order_by=()*)**

自 6.0 版起弃用：PostgreSQL 的 `StringAgg` 类已弃用，请改用通用可用的 [`StringAgg`](../../../models/querysets/index.md#django.db.models.StringAgg) 类。

把输入值拼接为一个字符串，以 `delimiter` 字符串分隔；如果没有值则返回 `default`。

**delimiter**

必需参数。一个字符串、[`Value`](../../../models/expressions/index.md#django.db.models.Value) 或表达式，表示用于分隔值的字符串。例如 `Value(",")`。

Django 6.0 中的新功能：

添加了提供 `Value` 或表达式而不是字符串的支持。

自 6.0 版起弃用：提供字符串的支持已弃用。

**distinct**

一个可选的布尔参数，决定拼接的值是否去重。默认为 `False`。

**order_by**

一个可选的字符串，为字段名（可带 `"-"` 前缀表示降序），或者一个表达式（或字符串和/或表达式组成的元组或列表），用于指定结果字符串中元素的顺序。

示例与 [`ArrayAgg.order_by`](#django.contrib.postgres.aggregates.ArrayAgg.order_by) 相同。

用法示例：

```python
class Publication(models.Model):
    title = models.CharField(max_length=30)

class Article(models.Model):
    headline = models.CharField(max_length=100)
    publications = models.ManyToManyField(Publication)
```

```pycon
>>> article = Article.objects.create(headline="NASA uses Python")
>>> article.publications.create(title="The Python Journal")
<Publication: Publication object (1)>
>>> article.publications.create(title="Science News")
<Publication: Publication object (2)>
>>> from django.contrib.postgres.aggregates import StringAgg
>>> Article.objects.annotate(
...     publication_names=StringAgg(
...         "publications__title",
...         delimiter=", ",
...         order_by="publications__title",
...     )
... ).values("headline", "publication_names")
<QuerySet [{
    'headline': 'NASA uses Python', 'publication_names': 'Science News, The Python Journal'
}]>
```

## 用于统计的聚合函数

### `y` 和 `x`

所有这些函数的参数 `y` 和 `x` 可以是字段名，也可以是返回数值数据的表达式。两者都是必需的。

### `Corr`

**class Corr(*y*, *x*, *filter=None*, *default=None*)**

返回相关系数，类型为 `float`；如果没有匹配的行则返回 `default`。

### `CovarPop`

**class CovarPop(*y*, *x*, *sample=False*, *filter=None*, *default=None*)**

返回总体协方差，类型为 `float`；如果没有匹配的行则返回 `default`。

**sample**

可选。默认情况下 `CovarPop` 返回一般总体协方差。但如果 `sample=True`，返回值将是样本总体协方差。

### `RegrAvgX`

**class RegrAvgX(*y*, *x*, *filter=None*, *default=None*)**

返回自变量（`sum(x)/N`）的平均值，类型为 `float`；如果没有匹配的行则返回 `default`。

### `RegrAvgY`

**class RegrAvgY(*y*, *x*, *filter=None*, *default=None*)**

返回因变量（`sum(y)/N`）的平均值，类型为 `float`；如果没有匹配的行则返回 `default`。

### `RegrCount`

**class RegrCount(*y*, *x*, *filter=None*)**

返回两个表达式都不为 null 的输入行数，类型为 `int`。

> **注意**
>
> 不支持 `default` 参数。

### `RegrIntercept`

**class RegrIntercept(*y*, *x*, *filter=None*, *default=None*)**

返回由 `(x, y)` 对确定的最小二乘拟合线性方程的 y 轴截距，类型为 `float`；如果没有匹配的行则返回 `default`。

### `RegrR2`

**class RegrR2(*y*, *x*, *filter=None*, *default=None*)**

返回相关系数的平方，类型为 `float`；如果没有匹配的行则返回 `default`。

### `RegrSlope`

**class RegrSlope(*y*, *x*, *filter=None*, *default=None*)**

返回由 `(x, y)` 对确定的最小二乘拟合线性方程的斜率，类型为 `float`；如果没有匹配的行则返回 `default`。

### `RegrSXX`

**class RegrSXX(*y*, *x*, *filter=None*, *default=None*)**

返回 `sum(x^2) - sum(x)^2/N`（自变量的“平方和”），类型为 `float`；如果没有匹配的行则返回 `default`。

### `RegrSXY`

**class RegrSXY(*y*, *x*, *filter=None*, *default=None*)**

返回 `sum(x*y) - sum(x) * sum(y)/N`（自变量与因变量之积的“乘积和”），类型为 `float`；如果没有匹配的行则返回 `default`。

### `RegrSYY`

**class RegrSYY(*y*, *x*, *filter=None*, *default=None*)**

返回 `sum(y^2) - sum(y)^2/N`（因变量的“平方和”），类型为 `float`；如果没有匹配的行则返回 `default`。

## 用法示例

我们将使用这个示例表：

```text
| FIELD1 | FIELD2 | FIELD3 |
|--------|--------|--------|
|    foo |      1 |     13 |
|    bar |      2 | (null) |
|   test |      3 |     13 |
```

下面是一些通用聚合函数的示例：

```pycon
>>> TestModel.objects.aggregate(result=StringAgg("field1", delimiter=";"))
{'result': 'foo;bar;test'}
>>> TestModel.objects.aggregate(result=ArrayAgg("field2"))
{'result': [1, 2, 3]}
>>> TestModel.objects.aggregate(result=ArrayAgg("field1"))
{'result': ['foo', 'bar', 'test']}
```

下一个示例展示了统计聚合函数的用法。其背后的数学原理不作描述（你可以在例如 [wikipedia](https://en.wikipedia.org/wiki/Regression_analysis) 上读到相关内容）：

```pycon
>>> TestModel.objects.aggregate(count=RegrCount(y="field3", x="field2"))
{'count': 2}
>>> TestModel.objects.aggregate(
...     avgx=RegrAvgX(y="field3", x="field2"), avgy=RegrAvgY(y="field3", x="field2")
... )
{'avgx': 2, 'avgy': 13}
```
