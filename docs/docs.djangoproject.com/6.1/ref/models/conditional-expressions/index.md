---
source_url: https://docs.djangoproject.com/en/6.1/ref/models/conditional-expressions/
source_hash: sha256:5d622fc18ce106d50f35077b806e4aa671c1937c7e94add9c1b10759da3e7c54
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 条件表达式

条件表达式让你可以在过滤、注解、聚合和更新中使用 [`if`](https://docs.python.org/3/reference/compound_stmts.html#if) … [`elif`](https://docs.python.org/3/reference/compound_stmts.html#elif) … [`else`](https://docs.python.org/3/reference/compound_stmts.html#else) 逻辑。条件表达式为表中的每一行依次求值一系列条件，并返回匹配的结果表达式。条件表达式也可以像其他[表达式](../expressions/index.md)一样组合和嵌套。

## 条件表达式类

在后续示例中我们将使用下面的模型：

```python
from django.db import models

class Client(models.Model):
    REGULAR = "R"
    GOLD = "G"
    PLATINUM = "P"
    ACCOUNT_TYPE_CHOICES = {
        REGULAR: "Regular",
        GOLD: "Gold",
        PLATINUM: "Platinum",
    }
    name = models.CharField(max_length=50)
    registered_on = models.DateField()
    account_type = models.CharField(
        max_length=1,
        choices=ACCOUNT_TYPE_CHOICES,
        default=REGULAR,
    )
```

### `When`

**class When(*condition=None*, *then=None*, ***lookups*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/expressions.py#L1638)**

`When()` 对象用于封装一个条件及其结果，以便在条件表达式中使用。使用 `When()` 对象类似于使用 [`filter()`](../querysets/index.md#django.db.models.query.QuerySet.filter) 方法。条件可以用[字段查找](../querysets/index.md#field-lookups)、[`Q`](../querysets/index.md#django.db.models.Q) 对象，或 `output_field` 为 [`BooleanField`](../fields/index.md#django.db.models.BooleanField) 的 [`Expression`](../expressions/index.md#django.db.models.Expression) 对象来指定。结果通过 `then` 关键字提供。

一些示例：

```pycon
>>> from django.db.models import F, Q, When
>>> # String arguments refer to fields; the following two examples are equivalent:
>>> When(account_type=Client.GOLD, then="name")
>>> When(account_type=Client.GOLD, then=F("name"))
>>> # You can use field lookups in the condition
>>> from datetime import date
>>> When(
...     registered_on__gt=date(2014, 1, 1),
...     registered_on__lt=date(2015, 1, 1),
...     then="account_type",
... )
>>> # Complex conditions can be created using Q objects
>>> When(Q(name__startswith="John") | Q(name__startswith="Paul"), then="name")
>>> # Condition can be created using boolean expressions.
>>> from django.db.models import Exists, OuterRef
>>> non_unique_account_type = (
...     Client.objects.filter(
...         account_type=OuterRef("account_type"),
...     )
...     .exclude(pk=OuterRef("pk"))
...     .values("pk")
... )
>>> When(Exists(non_unique_account_type), then=Value("non unique"))
>>> # Condition can be created using lookup expressions.
>>> from django.db.models.lookups import GreaterThan, LessThan
>>> When(
...     GreaterThan(F("registered_on"), date(2014, 1, 1))
...     & LessThan(F("registered_on"), date(2015, 1, 1)),
...     then="account_type",
... )
```

请记住，这些值中的每一个都可以是一个表达式。

> **注意**
>
> 由于 `then` 关键字参数保留给 `When()` 的结果，如果某个 [`Model`](../instances/index.md#django.db.models.Model) 有一个名为 `then` 的字段，就可能会产生冲突。这可以通过两种方式解决：
>
> ```pycon
> >>> When(then__exact=0, then=1)
> >>> When(Q(then=0), then=1)
> ```

### `Case`

**class Case(**cases*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/expressions.py#L1719)**

`Case()` 表达式就像 `Python` 中的 [`if`](https://docs.python.org/3/reference/compound_stmts.html#if) … [`elif`](https://docs.python.org/3/reference/compound_stmts.html#elif) … [`else`](https://docs.python.org/3/reference/compound_stmts.html#else) 语句。所提供的 `When()` 对象中的每个 `condition` 会按顺序求值，直到某个求值为真值为止。匹配的 `When()` 对象的 `result` 表达式会被返回。

一个示例：

```pycon
>>>
>>> from datetime import date, timedelta
>>> from django.db.models import Case, Value, When
>>> Client.objects.create(
...     name="Jane Doe",
...     account_type=Client.REGULAR,
...     registered_on=date.today() - timedelta(days=36),
... )
>>> Client.objects.create(
...     name="James Smith",
...     account_type=Client.GOLD,
...     registered_on=date.today() - timedelta(days=5),
... )
>>> Client.objects.create(
...     name="Jack Black",
...     account_type=Client.PLATINUM,
...     registered_on=date.today() - timedelta(days=10 * 365),
... )
>>> # Get the discount for each Client based on the account type
>>> Client.objects.annotate(
...     discount=Case(
...         When(account_type=Client.GOLD, then=Value("5%")),
...         When(account_type=Client.PLATINUM, then=Value("10%")),
...         default=Value("0%"),
...     ),
... ).values_list("name", "discount")
<QuerySet [('Jane Doe', '0%'), ('James Smith', '5%'), ('Jack Black', '10%')]>
```

`Case()` 接受任意数量的 `When()` 对象作为单独的参数。其他选项通过关键字参数提供。如果没有任何条件求值为 `TRUE`，则返回用 `default` 关键字参数给出的表达式。如果没有提供 `default` 参数，则使用 `None`。

如果我们想把前面的查询改成根据 `Client` 与我们合作的时间长短来获得折扣，可以用查找来实现：

```pycon
>>> a_month_ago = date.today() - timedelta(days=30)
>>> a_year_ago = date.today() - timedelta(days=365)
>>> # Get the discount for each Client based on the registration date
>>> Client.objects.annotate(
...     discount=Case(
...         When(registered_on__lte=a_year_ago, then=Value("10%")),
...         When(registered_on__lte=a_month_ago, then=Value("5%")),
...         default=Value("0%"),
...     )
... ).values_list("name", "discount")
<QuerySet [('Jane Doe', '5%'), ('James Smith', '0%'), ('Jack Black', '10%')]>
```

> **注意**
>
> 请记住条件是按顺序求值的，因此在上面的示例中，即使第二个条件同时匹配 Jane Doe 和 Jack Black，我们也能得到正确的结果。其工作方式与 `Python` 中的 [`if`](https://docs.python.org/3/reference/compound_stmts.html#if) … [`elif`](https://docs.python.org/3/reference/compound_stmts.html#elif) … [`else`](https://docs.python.org/3/reference/compound_stmts.html#else) 语句完全一样。

`Case()` 也可以在 `filter()` 子句中使用。例如，找出一个月前注册的金牌客户和一年前注册的白金客户：

```pycon
>>> a_month_ago = date.today() - timedelta(days=30)
>>> a_year_ago = date.today() - timedelta(days=365)
>>> Client.objects.filter(
...     registered_on__lte=Case(
...         When(account_type=Client.GOLD, then=a_month_ago),
...         When(account_type=Client.PLATINUM, then=a_year_ago),
...     ),
... ).values_list("name", "account_type")
<QuerySet [('Jack Black', 'P')]>
```

## 高级查询

条件表达式可用于注解、聚合、过滤、查找和更新。它们也可以与其他表达式组合和嵌套。这让你能够构造强大的条件查询。

### 条件更新

假设我们想按注册日期更改客户的 `account_type`。我们可以使用条件表达式和 [`update()`](../querysets/index.md#django.db.models.query.QuerySet.update) 方法做到这一点：

```pycon
>>> a_month_ago = date.today() - timedelta(days=30)
>>> a_year_ago = date.today() - timedelta(days=365)
>>> # Update the account_type for each Client from the registration date
>>> Client.objects.update(
...     account_type=Case(
...         When(registered_on__lte=a_year_ago, then=Value(Client.PLATINUM)),
...         When(registered_on__lte=a_month_ago, then=Value(Client.GOLD)),
...         default=Value(Client.REGULAR),
...     ),
... )
>>> Client.objects.values_list("name", "account_type")
<QuerySet [('Jane Doe', 'G'), ('James Smith', 'R'), ('Jack Black', 'P')]>
```

### 条件聚合

如果我们想知道每种 `account_type` 各有多少客户呢？我们可以使用[聚合函数](../querysets/index.md#aggregation-functions)的 `filter` 参数来实现：

```pycon
>>> # Create some more Clients first so we can have something to count
>>> Client.objects.create(
...     name="Jean Grey", account_type=Client.REGULAR, registered_on=date.today()
... )
>>> Client.objects.create(
...     name="James Bond", account_type=Client.PLATINUM, registered_on=date.today()
... )
>>> Client.objects.create(
...     name="Jane Porter", account_type=Client.PLATINUM, registered_on=date.today()
... )
>>> # Get counts for each value of account_type
>>> from django.db.models import Count
>>> Client.objects.aggregate(
...     regular=Count("pk", filter=Q(account_type=Client.REGULAR)),
...     gold=Count("pk", filter=Q(account_type=Client.GOLD)),
...     platinum=Count("pk", filter=Q(account_type=Client.PLATINUM)),
... )
{'regular': 2, 'gold': 1, 'platinum': 3}
```

在支持该语法的数据库上，这个聚合会生成使用 SQL 2003 `FILTER WHERE` 语法的查询：

```sql
SELECT count('id') FILTER (WHERE account_type=1) as regular,
       count('id') FILTER (WHERE account_type=2) as gold,
       count('id') FILTER (WHERE account_type=3) as platinum
FROM clients;
```

在其他数据库上，这通过 `CASE` 语句来模拟：

```sql
SELECT count(CASE WHEN account_type=1 THEN id ELSE null) as regular,
       count(CASE WHEN account_type=2 THEN id ELSE null) as gold,
       count(CASE WHEN account_type=3 THEN id ELSE null) as platinum
FROM clients;
```

这两条 SQL 语句在功能上等价，但更显式的 `FILTER` 可能性能更好。

### 条件过滤

当条件表达式返回布尔值时，可以直接在过滤器中使用它。这意味着它不会被添加到 `SELECT` 列中，但你仍然可以用它来过滤结果：

```pycon
>>> non_unique_account_type = (
...     Client.objects.filter(
...         account_type=OuterRef("account_type"),
...     )
...     .exclude(pk=OuterRef("pk"))
...     .values("pk")
... )
>>> Client.objects.filter(~Exists(non_unique_account_type))
```

用 SQL 的说法，这求值为：

```sql
SELECT ...
FROM client c0
WHERE NOT EXISTS (
  SELECT c1.id
  FROM client c1
  WHERE c1.account_type = c0.account_type AND NOT c1.id = c0.id
)
```
