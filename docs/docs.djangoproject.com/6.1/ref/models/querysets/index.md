---
source_url: https://docs.djangoproject.com/en/6.1/ref/models/querysets/
source_hash: sha256:b79b827d1ffec18a04a03241b053392f4905b189d9b77960b54cb40a8c2c4abf
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# `QuerySet` API 参考

本文档详述 `QuerySet` API。它以[模型](../../../topics/db/models/index.md)和[数据库查询](../../../topics/db/queries/index.md)指南中给出的材料为基础，因此在阅读本文之前，你大概应当先阅读并理解那两份文档。

在本参考中，我们将一直使用[数据库查询指南](../../../topics/db/queries/index.md)中给出的[示例博客模型](../../../topics/db/aggregation/index.md#queryset-model-example)。

## `QuerySet` 何时被求值

在内部，`QuerySet` 可以被构造、过滤、切片，并且大体上可以到处传递，而不会真正访问数据库。在你做某些事情来对查询集求值之前，实际的数据库活动不会发生。

你可以通过以下方式对 `QuerySet` 求值：

- **迭代。** `QuerySet` 是可迭代的，它在你第一次迭代它时执行其数据库查询。例如，下面这段代码会打印数据库中所有条目的标题：

  ```python
  for e in Entry.objects.all():
      print(e.headline)
  ```

  注意：如果你只是想确定是否至少存在一个结果，不要使用这种做法。使用 [`exists()`](#django.db.models.query.QuerySet.exists) 效率更高。
- **异步迭代。** `QuerySet` 也可以使用 `async for` 进行迭代：

  ```python
  async for e in Entry.objects.all():
      results.append(e)
  ```

  查询集的同步迭代器和异步迭代器共享同一个底层缓存。
- **切片。** 正如[限制查询集](../../../topics/db/queries/index.md#limiting-querysets)中所解释的，`QuerySet` 可以使用 Python 的数组切片语法进行切片。对未求值的 `QuerySet` 进行切片通常返回另一个未求值的 `QuerySet`，但如果你使用切片语法的“步长”参数，Django 将执行数据库查询并返回一个列表。对已求值的 `QuerySet` 进行切片同样返回一个列表。

  还要注意，尽管对未求值的 `QuerySet` 切片会返回另一个未求值的 `QuerySet`，但进一步修改它（例如添加更多过滤器，或修改排序）是不允许的，因为这不能很好地转换为 SQL，也不会有明确的含义。
- **序列化/缓存。** 关于[序列化查询集](#pickling-querysets)时涉及哪些内容的细节，请参阅下一节。对本节而言重要的一点是，结果是从数据库读取的。
- **repr()。** 当你对 `QuerySet` 调用 `repr()` 时，它会被求值。这是为了在 Python 交互式解释器中提供方便，这样你在交互式使用 API 时可以立即看到结果。
- **len()。** 当你对 `QuerySet` 调用 `len()` 时，它会被求值。正如你所料，这会返回结果列表的长度。

  注意：如果你只需要确定集合中的记录数（而不需要实际的对象），在数据库层面使用 SQL 的 `SELECT COUNT(*)` 来处理计数要高效得多。Django 正是为此提供了一个 [`count()`](#django.db.models.query.QuerySet.count) 方法。
- **list()。** 通过对 `QuerySet` 调用 `list()` 来强制求值。例如：

  ```python
  entry_list = list(Entry.objects.all())
  ```
- **bool()。** 在布尔上下文中测试 `QuerySet`，例如使用 `bool()`、`or`、`and` 或 `if` 语句，将导致查询被执行。如果至少有一个结果，`QuerySet` 为 `True`，否则为 `False`。例如：

  ```python
  if Entry.objects.filter(headline="Test"):
      print("There is at least one Entry with the headline Test")
  ```

  注意：如果你只想确定是否至少存在一个结果（而不需要实际的对象），使用 [`exists()`](#django.db.models.query.QuerySet.exists) 效率更高。

### 序列化 `QuerySet`

如果你对一个 `QuerySet` 执行 [`pickle`](https://docs.python.org/3/library/pickle.html#module-pickle)，这会强制在序列化之前把所有结果加载到内存中。序列化通常被用作缓存的前置步骤，而当缓存的查询集被重新加载时，你希望结果已经就位、可以直接使用（从数据库读取可能耗时，从而违背缓存的初衷）。这意味着当你反序列化一个 `QuerySet` 时，它包含的是它被序列化那一刻的结果，而不是数据库中当前的结果。

如果你只想序列化日后从数据库重建 `QuerySet` 所必需的信息，可以序列化 `QuerySet` 的 `query` 属性。然后你就可以使用类似下面这样的代码重建原来的 `QuerySet`（不加载任何结果）：

```pycon
>>> import pickle
>>> query = pickle.loads(s)  # Assuming 's' is the pickled string.
>>> qs = MyModel.objects.all()
>>> qs.query = query  # Restore the original 'query'.
```

`query` 属性是一个不透明的对象。它代表查询构造的内部细节，不属于公开 API 的一部分。不过，按照这里描述的方式对该属性的内容进行序列化和反序列化是安全的（且完全受支持）。

> **对 `QuerySet.values_list()` 的限制**
>
> 如果你使用序列化后的 `query` 属性重建 [`QuerySet.values_list()`](#django.db.models.query.QuerySet.values_list)，它会被转换为 [`QuerySet.values()`](#django.db.models.query.QuerySet.values)：
>
> ```pycon
> >>> import pickle
> >>> qs = Blog.objects.values_list("id", "name")
> >>> qs
> <QuerySet [(1, 'Beatles Blog')]>
> >>> reloaded_qs = Blog.objects.all()
> >>> reloaded_qs.query = pickle.loads(pickle.dumps(qs.query))
> >>> reloaded_qs
> <QuerySet [{'id': 1, 'name': 'Beatles Blog'}]>
> ```

> **不能在不同版本之间共享 pickle**
>
> `QuerySet` 对象的 pickle 只对生成它的那个 Django 版本有效。如果你用 Django 版本 N 生成一个 pickle，并不能保证该 pickle 在 Django 版本 N+1 下可读。pickle 不应当作为长期归档策略的一部分使用。
>
> 由于 pickle 兼容性错误可能难以诊断（例如对象被静默损坏），当你尝试在与生成该 pickle 时不同的 Django 版本中反序列化查询集时，会引发 `RuntimeWarning`。

## `QuerySet` API

以下是 `QuerySet` 的正式声明：

**class QuerySet(*model=None*, *query=None*, *using=None*, *hints=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/query.py#L364)**

通常你与 `QuerySet` 打交道时，是通过[链式调用过滤器](../../../topics/db/queries/index.md#chaining-filters)来使用它的。为了做到这一点，大多数 `QuerySet` 方法都返回新的查询集。这些方法将在本节稍后详细说明。

`QuerySet` 类有以下可用于自省的公开属性：

**ordered[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/query.py#L2036)**

如果 `QuerySet` 是有序的——即有 [`order_by()`](#django.db.models.query.QuerySet.order_by) 子句或模型上有默认排序——则为 `True`，否则为 `False`。

**totally_ordered[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/query.py#L2057)**

Django 6.1 中新增。

如果 `QuerySet` 是有序的，且排序是确定性的，则返回 `True`。这要求排序中包含一个（或一组）唯一且不可为空的字段。

对于涉及 `GROUP BY` 子句的查询，模型的默认排序会被忽略。通过 `.extra(order_by=...)` 指定的排序也会被忽略。

**db[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/query.py#L2131)**

如果现在执行这个查询，将会使用的数据库。

> **备注**
>
> [`QuerySet`](#django.db.models.query.QuerySet) 的 `query` 参数之所以存在，是为了让专门的查询子类能够重建内部的查询状态。该参数的取值是那种查询状态的不透明表示，不属于公开 API。

### 返回新 `QuerySet` 的方法

Django 提供了一系列 `QuerySet` 精化方法，它们会修改 `QuerySet` 返回结果的类型，或修改其 SQL 查询的执行方式。

> **备注**
>
> 这些方法不运行数据库查询，因此**在异步代码中运行是安全的**，也没有单独的异步版本。

#### `filter()`

**filter(**args*, ***kwargs*)**

返回一个新的 `QuerySet`，其中包含与给定查找参数匹配的对象。

查找参数（`**kwargs`）应当采用下面[字段查找](#id4)中描述的格式。多个参数在底层 SQL 语句中通过 `AND` 连接。

如果你需要执行更复杂的查询（例如带有 `OR` 语句的查询），可以使用 [Q() 对象](#q-objects)（`*args`）。

> **`NULL` 值与三值逻辑**
>
> 当把 `QuerySet` 传给 [`in`](#std-fieldlookup-in) 查找时，请确保子查询不会返回 `NULL` 值。详情参见[这条备注](#null-and-three-valued-logic)。

#### `exclude()`

**exclude(**args*, ***kwargs*)**

返回一个新的 `QuerySet`，其中包含*不*与给定查找参数匹配的对象。

查找参数（`**kwargs`）应当采用下面[字段查找](#id4)中描述的格式。多个参数在底层 SQL 语句中通过 `AND` 连接，整个表达式被包在 `NOT()` 中。

这个例子排除所有 `pub_date` 晚于 2005-1-3 **且** `headline` 为 “Hello” 的条目：

```python
Entry.objects.exclude(pub_date__gt=datetime.date(2005, 1, 3), headline="Hello")
```

用 SQL 表述，它被求值为：

```sql
SELECT ...
WHERE NOT (pub_date > '2005-1-3' AND headline = 'Hello')
```

这个例子排除所有 `pub_date` 晚于 2005-1-3 **或** headline 为 “Hello” 的条目：

```python
Entry.objects.exclude(pub_date__gt=datetime.date(2005, 1, 3)).exclude(headline="Hello")
```

用 SQL 表述，它被求值为：

```sql
SELECT ...
WHERE NOT pub_date > '2005-1-3'
AND NOT headline = 'Hello'
```

注意第二个例子的限制更严格。

如果你需要执行更复杂的查询（例如带有 `OR` 语句的查询），可以使用 [`Q 对象`](#django.db.models.Q)（`*args`）。

> **`NULL` 值与三值逻辑**
>
> 当把 `QuerySet` 传给 [`in`](#std-fieldlookup-in) 查找时，请确保子查询不会返回 `NULL` 值。详情参见[这条备注](#null-and-three-valued-logic)。

#### `annotate()`

**annotate(**args*, ***kwargs*)**

用提供的[查询表达式](../expressions/index.md)或 [Q() 对象](#q-objects)列表为 `QuerySet` 中的每个对象添加注解。每个对象可以被注解为：

- 一个简单值，通过 `Value()`；
- 对模型（或任何关联模型）上某个字段的引用，通过 `F()`；
- 一个布尔值，通过 `Q()`；或
- 一个聚合表达式的结果（平均值、总和等），该表达式基于与 `QuerySet` 中对象相关联的对象计算得出。

`annotate()` 的每个参数都是一个注解，会被添加到返回的 `QuerySet` 中每个对象上。

Django 提供的聚合函数在下面的[聚合函数](#id6)中说明。

使用关键字参数指定的注解会用该关键字作为注解的别名。匿名参数会根据聚合函数的名称和被聚合的模型字段为其生成别名。只有引用单个字段的聚合表达式才可以作为匿名参数。其他一切都必须是关键字参数。

例如，如果你在处理一组博客，可能想知道每个博客中已经创建了多少条目：

```pycon
>>> from django.db.models import Count
>>> q = Blog.objects.annotate(Count("entry"))
# The name of the first blog
>>> q[0].name
'Blogasaurus'
# The number of entries on the first blog
>>> q[0].entry__count
42
```

`Blog` 模型本身并没有定义 `entry__count` 属性，但通过使用关键字参数指定聚合函数，你可以控制注解的名称：

```pycon
>>> q = Blog.objects.annotate(number_of_entries=Count("entry"))
# The number of entries on the first blog, using the name provided
>>> q[0].number_of_entries
42
```

关于聚合的深入讨论，参见[聚合主题指南](../../../topics/db/aggregation/index.md)。

#### `alias()`

**alias(**args*, ***kwargs*)**

与 [`annotate()`](#django.db.models.query.QuerySet.annotate) 相同，但它不为 `QuerySet` 中的对象添加注解，而是保存该表达式以便之后与其他 `QuerySet` 方法复用。当表达式本身的结果并不需要，但它被用于筛选、排序或作为复杂表达式的一部分时，这很有用。不选取未使用的值可以省去数据库中的冗余工作，从而带来更好的性能。

例如，如果你想找出条目多于 5 个的博客，但并不关心条目的确切数量，可以这样做：

```pycon
>>> from django.db.models import Count
>>> blogs = Blog.objects.alias(entries=Count("entry")).filter(entries__gt=5)
```

`alias()` 可以与 [`annotate()`](#django.db.models.query.QuerySet.annotate)、[`exclude()`](#django.db.models.query.QuerySet.exclude)、[`filter()`](#django.db.models.query.QuerySet.filter)、[`order_by()`](#django.db.models.query.QuerySet.order_by) 和 [`update()`](#django.db.models.query.QuerySet.update) 一起使用。若要在其他方法（例如 [`aggregate()`](#django.db.models.query.QuerySet.aggregate)）中使用带别名的表达式，必须把它提升为注解：

```python
Blog.objects.alias(entries=Count("entry")).annotate(
    entries=F("entries"),
).aggregate(Sum("entries"))
```

[`filter()`](#django.db.models.query.QuerySet.filter) 和 [`order_by()`](#django.db.models.query.QuerySet.order_by) 可以直接接收表达式，但表达式的构造和使用往往不在同一个地方发生（例如，`QuerySet` 方法构造表达式，供稍后在视图中使用）。`alias()` 允许逐步构建复杂表达式（可能跨越多个方法和模块），通过别名引用表达式的各个部分，并且只在最终结果上使用 [`annotate()`](#django.db.models.query.QuerySet.annotate)。

#### `order_by()`

**order_by(**fields*)**

默认情况下，`QuerySet` 返回的结果按照模型 `Meta` 中 `ordering` 选项给出的排序元组排序。你可以使用 `order_by` 方法在单个 `QuerySet` 上覆盖它。

示例：

```python
Entry.objects.filter(pub_date__year=2005).order_by("-pub_date", "headline")
```

上面的结果将先按 `pub_date` 降序排列，再按 `headline` 升序排列。`"-pub_date"` 前面的负号表示*降序*。升序是隐含的。要随机排序，请使用 `"?"`，如下所示：

```python
Entry.objects.order_by("?")
```

注意：`order_by('?')` 查询可能会很昂贵且很慢，具体取决于你所使用的数据库后端。

要按照另一个模型中的字段排序，请使用与跨模型关联查询时相同的语法。也就是说，字段名后面跟一个双下划线（`__`），再跟新模型中的字段名，依此类推，你可以连接任意多个模型。例如：

```python
Entry.objects.order_by("blog__name", "headline")
```

如果你尝试按一个指向另一个模型的关系字段排序，Django 会使用关联模型上的默认排序；如果没有指定 [`Meta.ordering`](../options/index.md#django.db.models.Options.ordering)，则按关联模型的主键排序。例如，因为 `Blog` 模型没有指定默认排序：

```python
Entry.objects.order_by("blog")
```

……等同于：

```python
Entry.objects.order_by("blog__id")
```

如果 `Blog` 有 `ordering = ['name']`，那么第一个查询集等同于：

```python
Entry.objects.order_by("blog__name")
```

你还可以通过在表达式上调用 [`asc()`](../expressions/index.md#django.db.models.Expression.asc) 或 [`desc()`](../expressions/index.md#django.db.models.Expression.desc) 来按[查询表达式](../expressions/index.md)排序：

```python
Entry.objects.order_by(Coalesce("summary", "headline").desc())
```

[`asc()`](../expressions/index.md#django.db.models.Expression.asc) 和 [`desc()`](../expressions/index.md#django.db.models.Expression.desc) 带有参数（`nulls_first` 和 `nulls_last`），用于控制空值如何排序。

如果你同时使用了 [`distinct()`](#django.db.models.query.QuerySet.distinct)，那么按关联模型中的字段排序时要小心。关于关联模型排序如何改变预期结果，请参见 [`distinct()`](#django.db.models.query.QuerySet.distinct) 中的备注。

> **备注**
>
> 允许指定一个多值字段来对结果排序（例如 [`ManyToManyField`](../fields/index.md#django.db.models.ManyToManyField) 字段，或 [`ForeignKey`](../fields/index.md#django.db.models.ForeignKey) 字段的反向关系）。
>
> 考虑这种情况：
>
> ```python
> class Event(Model):
>     parent = models.ForeignKey(
>         "self",
>         on_delete=models.CASCADE,
>         related_name="children",
>     )
>     date = models.DateField()
>
>
> Event.objects.order_by("children__date")
> ```
>
> 这里，每个 `Event` 可能会有多条排序数据；每个有多个 `children` 的 `Event` 都会在 `order_by()` 创建的新 `QuerySet` 中被返回多次。换言之，在 `QuerySet` 上使用 `order_by()` 返回的条目数可能比你一开始处理的还多——这大概既不是预期的，也没有什么用处。
>
> 因此，使用多值字段对结果排序时要当心。**如果**你能确定你排序的每个条目都只会有一条排序数据，这种方法不会带来问题。如果不能确定，请确保结果是符合预期的。

无法指定排序是否区分大小写。在大小写敏感性方面，Django 会按照你的数据库后端通常的排序方式来排序结果。

你可以按通过 [`Lower`](../database-functions/index.md#django.db.models.functions.Lower) 转换为小写的字段排序，从而实现大小写一致的排序：

```python
Entry.objects.order_by(Lower("headline").desc())
```

如果你不想对查询应用任何排序，甚至不想应用默认排序，请不带参数调用 [`order_by()`](#django.db.models.query.QuerySet.order_by)。

你可以通过检查 [`QuerySet.ordered`](#django.db.models.query.QuerySet.ordered) 属性来判断查询是否有序，如果 `QuerySet` 以任何方式排序过，该属性为 `True`。

每次调用 `order_by()` 都会清除之前的排序。例如，这个查询将按 `pub_date` 排序，而不是按 `headline`：

```python
Entry.objects.order_by("headline").order_by("pub_date")
```

> **警告**
>
> 排序不是免费的操作。你添加到排序中的每个字段都会给数据库带来开销。你添加的每个外键也会隐含地包含它的所有默认排序。
>
> 如果查询没有指定排序，结果以未指定的顺序从数据库返回。只有当按一组能唯一标识结果中每个对象的字段排序时，特定顺序才有保证。例如，如果 `name` 字段不唯一，按它排序并不能保证名称相同的对象总是以相同顺序出现。

#### `reverse()`

**reverse()**

使用 `reverse()` 方法反转查询集元素返回的顺序。第二次调用 `reverse()` 会把顺序恢复为正常方向。

要获取查询集中的“最后”五个条目，可以这样做：

```python
my_queryset.reverse()[:5]
```

注意这与 Python 中从序列末尾切片并不完全相同。上面的例子会先返回最后一个条目，然后倒数第二个，依此类推。如果我们有一个 Python 序列并查看 `seq[-5:]`，我们会先看到倒数第五个条目。Django 不支持那种访问方式（从末尾切片），因为在 SQL 中无法高效地做到这一点。

另外注意，通常只应在已经定义了排序的 `QuerySet` 上调用 `reverse()`（例如，在针对定义了默认排序的模型查询时，或在使用 [`order_by()`](#django.db.models.query.QuerySet.order_by) 时）。如果给定的 `QuerySet` 没有定义这样的排序，对它调用 `reverse()` 并没有实际效果（调用 `reverse()` 之前排序是未定义的，调用之后仍然未定义）。

#### `distinct()`

**distinct(**fields*)**

返回一个新的 `QuerySet`，其 SQL 查询中使用 `SELECT DISTINCT`。这会消除查询结果中的重复行。

默认情况下，`QuerySet` 不会消除重复行。在实践中这很少成为问题，因为像 `Blog.objects.all()` 这样的简单查询不会引入重复结果行的可能性。然而，如果你的查询跨越多个表，`QuerySet` 求值时就有可能得到重复结果。这时你就该使用 `distinct()`。

> **备注**
>
> [`order_by()`](#django.db.models.query.QuerySet.order_by) 调用中用到的任何字段都会被包含在 SQL `SELECT` 列中。当与 `distinct()` 一起使用时，这有时会导致意外结果。如果你按关联模型中的字段排序，那些字段会被添加到选取的列中，可能使本来重复的行看起来像是不同的。由于额外列不出现在返回结果中（它们只是为了支持排序），有时看起来像是返回了未去重的结果。
>
> 同样，如果你使用 [`values()`](#django.db.models.query.QuerySet.values) 查询来限制选取的列，任何 [`order_by()`](#django.db.models.query.QuerySet.order_by)（或模型的默认排序）中用到的列仍然会被涉及，并可能影响结果的唯一性。
>
> 这里的教训是：如果你使用 `distinct()`，就要小心按关联模型排序。同样，当同时使用 `distinct()` 和 [`values()`](#django.db.models.query.QuerySet.values) 时，要小心按不在 [`values()`](#django.db.models.query.QuerySet.values) 调用中的字段排序。

仅在 PostgreSQL 上，你可以传入位置参数（`*fields`）来指定 `DISTINCT` 应作用于哪些字段名。这会转换为 `SELECT DISTINCT ON` SQL 查询。下面是二者的区别。对于普通的 `distinct()` 调用，数据库在判断哪些行不同时会比较每一行中的*每个*字段。对于指定了字段名的 `distinct()` 调用，数据库只比较指定的字段名。

> **备注**
>
> 当你指定字段名时，*必须*在 `QuerySet` 中提供 `order_by()`，并且 `order_by()` 中的字段必须以相同顺序、从 `distinct()` 中的字段开始。
>
> 例如，`SELECT DISTINCT ON (a)` 会给出列 `a` 中每个值的第一行。如果你不指定排序，就会得到某个任意的行。

示例（第一个之后的示例仅在 PostgreSQL 上可用）：

```pycon
>>> Author.objects.distinct()
<QuerySet [...]>
>>> Entry.objects.order_by("pub_date").distinct("pub_date")
<QuerySet [...]>
>>> Entry.objects.order_by("blog").distinct("blog")
<QuerySet [...]>
>>> Entry.objects.order_by("author", "pub_date").distinct("author", "pub_date")
<QuerySet [...]>
>>> Entry.objects.order_by("blog__name", "mod_date").distinct("blog__name", "mod_date")
<QuerySet [...]>
>>> Entry.objects.order_by("author", "pub_date").distinct("author")
<QuerySet [...]>
```

> **备注**
>
> 请记住，[`order_by()`](#django.db.models.query.QuerySet.order_by) 会使用已定义的任何默认关联模型排序。你可能必须显式地按关系 `_id` 或所引用的字段排序，以确保 `DISTINCT ON` 中的表达式与 `ORDER BY` 子句开头的一致。例如，如果 `Blog` 模型定义了按 `name` 的 [`ordering`](../options/index.md#django.db.models.Options.ordering)：
>
> ```python
> Entry.objects.order_by("blog").distinct("blog")
> ```
>
> ……就不会生效，因为查询会按 `blog__name` 排序，从而与 `DISTINCT ON` 表达式不匹配。你必须显式地按关系 `_id` 字段（此例中是 `blog_id`）或它所引用的字段（`blog__pk`）排序，以确保两个表达式匹配。

#### `values()`

**values(**fields*, ***expressions*)**

返回一个 `QuerySet`，当被当作可迭代对象使用时，它返回字典而不是模型实例。

这些字典每个表示一个对象，其键与模型对象的属性名相对应。

这个例子把 `values()` 得到的字典与普通模型对象进行比较：

```pycon
# This list contains a Blog object.
>>> Blog.objects.filter(name__startswith="Beatles")
<QuerySet [<Blog: Beatles Blog>]>

# This list contains a dictionary.
>>> Blog.objects.filter(name__startswith="Beatles").values()
<QuerySet [{'id': 1, 'name': 'Beatles Blog', 'tagline': 'All the latest Beatles news.'}]>
```

`values()` 方法接受可选的位置参数 `*fields`，用于指定 `SELECT` 应限定为哪些字段名。如果你指定了字段，每个字典将只包含你所指定字段的键和值。如果你不指定字段，每个字典将包含数据库表中每个字段的键和值。

示例：

```pycon
>>> Blog.objects.values()
<QuerySet [{'id': 1, 'name': 'Beatles Blog', 'tagline': 'All the latest Beatles news.'}]>
>>> Blog.objects.values("id", "name")
<QuerySet [{'id': 1, 'name': 'Beatles Blog'}]>
```

`values()` 方法还接受可选的关键字参数 `**expressions`，它们会被传递给 [`annotate()`](#django.db.models.query.QuerySet.annotate)：

```pycon
>>> from django.db.models.functions import Lower
>>> Blog.objects.values(lower_name=Lower("name"))
<QuerySet [{'lower_name': 'beatles blog'}]>
```

你可以在排序中使用内置查找和[自定义查找](../../../howto/custom-lookups/index.md)。例如：

```pycon
>>> from django.db.models import CharField
>>> from django.db.models.functions import Lower
>>> CharField.register_lookup(Lower)
>>> Blog.objects.values("name__lower")
<QuerySet [{'name__lower': 'beatles blog'}]>
```

`values()` 子句中的聚合会在同一个 `values()` 子句中的其他参数之前应用。如果你需要按另一个值分组，请把它添加到更早的 `values()` 子句中。例如：

```pycon
>>> from django.db.models import Count
>>> Blog.objects.values("entry__authors", entries=Count("entry"))
<QuerySet [{'entry__authors': 1, 'entries': 20}, {'entry__authors': 1, 'entries': 13}]>
>>> Blog.objects.values("entry__authors").annotate(entries=Count("entry"))
<QuerySet [{'entry__authors': 1, 'entries': 33}]>
```

有几点细微之处值得一提：

- 如果你有一个名为 `foo` 的字段，它是 [`ForeignKey`](../fields/index.md#django.db.models.ForeignKey)，默认的 `values()` 调用会返回一个名为 `foo_id` 的字典键，因为这是存储实际值的隐藏模型属性的名称（而 `foo` 属性指向关联模型）。当你调用 `values()` 并传入字段名时，可以传 `foo` 或 `foo_id`，得到的结果相同（字典键会与你传入的字段名一致）。

  例如：

  ```pycon
  >>> Entry.objects.values()
  <QuerySet [{'blog_id': 1, 'headline': 'First Entry', ...}, ...]>

  >>> Entry.objects.values("blog")
  <QuerySet [{'blog': 1}, ...]>

  >>> Entry.objects.values("blog_id")
  <QuerySet [{'blog_id': 1}, ...]>
  ```
- 当把 `values()` 与 [`distinct()`](#django.db.models.query.QuerySet.distinct) 一起使用时，要注意排序会影响结果。详情参见 [`distinct()`](#django.db.models.query.QuerySet.distinct) 中的备注。
- 如果你在 [`extra()`](#django.db.models.query.QuerySet.extra) 调用之后使用 `values()` 子句，那么 [`extra()`](#django.db.models.query.QuerySet.extra) 中由 `select` 参数定义的任何字段都必须显式包含在 `values()` 调用中。而在 `values()` 调用之后做出的任何 [`extra()`](#django.db.models.query.QuerySet.extra) 调用，其额外选取的字段都会被忽略。
- 在 `values()` 之后调用 [`only()`](#django.db.models.query.QuerySet.only) 和 [`defer()`](#django.db.models.query.QuerySet.defer) 没有意义，因此这样做会引发 `TypeError`。
- 组合变换和聚合需要使用两次 [`annotate()`](#django.db.models.query.QuerySet.annotate) 调用，可以显式调用，也可以作为 [`values()`](#django.db.models.query.QuerySet.values) 的关键字参数。如上所述，如果该变换已在相关字段类型上注册，则可以省略第一次 [`annotate()`](#django.db.models.query.QuerySet.annotate)，因此下面两个例子是等价的：

  ```pycon
  >>> from django.db.models import CharField, Count
  >>> from django.db.models.functions import Lower
  >>> CharField.register_lookup(Lower)
  >>> Blog.objects.values("entry__authors__name__lower").annotate(entries=Count("entry"))
  <QuerySet [{'entry__authors__name__lower': 'test author', 'entries': 33}]>
  >>> Blog.objects.values(entry__authors__name__lower=Lower("entry__authors__name")).annotate(
  ...     entries=Count("entry")
  ... )
  <QuerySet [{'entry__authors__name__lower': 'test author', 'entries': 33}]>
  >>> Blog.objects.annotate(entry__authors__name__lower=Lower("entry__authors__name")).values(
  ...     "entry__authors__name__lower"
  ... ).annotate(entries=Count("entry"))
  <QuerySet [{'entry__authors__name__lower': 'test author', 'entries': 33}]>
  ```

当你确定只需要少量可用字段的值，并且不需要模型实例对象的功能时，这很有用。只选取你需要使用的字段更高效。

最后注意，你可以在 `values()` 调用之后调用 `filter()`、`order_by()` 等，也就是说下面两次调用是相同的：

```python
Blog.objects.values().order_by("id")
Blog.objects.order_by("id").values()
```

创建 Django 的人更喜欢把所有影响 SQL 的方法放在前面，然后（可选地）跟任何影响输出的方法（例如 `values()`），不过其实这并不重要。这是你尽情彰显个性的机会。

你还可以通过 `OneToOneField`、`ForeignKey` 和 `ManyToManyField` 属性引用关联模型上的字段及其反向关系：

```pycon
>>> Blog.objects.values("name", "entry__headline")
<QuerySet [{'name': 'My blog', 'entry__headline': 'An entry'},
     {'name': 'My blog', 'entry__headline': 'Another entry'}, ...]>
```

> **警告**
>
> 因为 [`ManyToManyField`](../fields/index.md#django.db.models.ManyToManyField) 属性和反向关系可能有多行关联记录，包含它们会对结果集的大小产生乘数效应。如果你的 `values()` 查询中包含多个这样的字段，这一点会尤其明显，此时会返回所有可能的组合。

> **SQLite 上 `JSONField` 的特殊值**
>
> 由于在 SQLite 上 `JSON_EXTRACT` 和 `JSON_TYPE` SQL 函数的实现方式，以及缺少 `BOOLEAN` 数据类型，对于 [`JSONField`](../fields/index.md#django.db.models.JSONField) 键变换，`values()` 会返回 `True`、`False` 和 `None`，而不是 `"true"`、`"false"` 和 `"null"` 字符串。

#### `values_list()`

**values_list(**fields*, *flat=False*, *named=False*)**

这与 `values()` 类似，只是它在迭代时返回元组而不是字典。每个元组包含传入 `values_list()` 调用中各个字段或表达式的值——因此第一项是第一个字段，依此类推。例如：

```pycon
>>> Entry.objects.values_list("id", "headline")
<QuerySet [(1, 'First entry'), ...]>
>>> from django.db.models.functions import Lower
>>> Entry.objects.values_list("id", Lower("headline"))
<QuerySet [(1, 'first entry'), ...]>
```

如果你只传入一个字段，还可以传入 `flat` 参数。如果为 `True`，这意味着返回的结果是单个值，而不是一元组。一个例子应该能让区别更清楚：

```pycon
>>> Entry.objects.values_list("id").order_by("id")
<QuerySet[(1,), (2,), (3,), ...]>

>>> Entry.objects.values_list("id", flat=True).order_by("id")
<QuerySet [1, 2, 3, ...]>
```

当字段多于一个时传入 `flat` 是错误的。

你可以传入 `named=True` 把结果作为 [`namedtuple()`](https://docs.python.org/3/library/collections.html#collections.namedtuple) 返回：

```pycon
>>> Entry.objects.values_list("id", "headline", named=True)
<QuerySet [Row(id=1, headline='First entry'), ...]>
```

使用命名元组可以让结果更易读，代价是把结果转换为命名元组会带来轻微的性能开销。

如果你没有向 `values_list()` 传入任何值，它会按声明顺序返回模型中的所有字段。

一个常见需求是获取某个模型实例的特定字段值。要做到这一点，使用 `values_list()` 后跟一个 `get()` 调用：

```pycon
>>> Entry.objects.values_list("headline", flat=True).get(pk=1)
'First entry'
```

`values()` 和 `values_list()` 都是为特定用例做的优化：在不创建模型实例的开销下取回一部分数据。当涉及多对多及其他多值关系（例如反向外键的一对多关系）时，这个比喻就不成立了，因为“一行一个对象”的假设不再成立。

例如，注意跨 [`ManyToManyField`](../fields/index.md#django.db.models.ManyToManyField) 查询时的行为：

```pycon
>>> Author.objects.values_list("name", "entry__headline")
<QuerySet [('Noam Chomsky', 'Impressions of Gaza'),
 ('George Orwell', 'Why Socialists Do Not Believe in Fun'),
 ('George Orwell', 'In Defence of English Cooking'),
 ('Don Quixote', None)]>
```

有多个条目的作者会出现多次，而没有任何条目的作者其条目标题为 `None`。

类似地，当查询反向外键时，对于没有任何作者的条目会出现 `None`：

```pycon
>>> Entry.objects.values_list("authors")
<QuerySet [('Noam Chomsky',), ('George Orwell',), (None,)]>
```

> **SQLite 上 `JSONField` 的特殊值**
>
> 由于在 SQLite 上 `JSON_EXTRACT` 和 `JSON_TYPE` SQL 函数的实现方式，以及缺少 `BOOLEAN` 数据类型，对于 [`JSONField`](../fields/index.md#django.db.models.JSONField) 键变换，`values_list()` 会返回 `True`、`False` 和 `None`，而不是 `"true"`、`"false"` 和 `"null"` 字符串。

#### `dates()`

**dates(*field*, *kind*, *order='ASC'*)**

返回一个 `QuerySet`，它求值为一个 [`datetime.date`](https://docs.python.org/3/library/datetime.html#datetime.date) 对象列表，表示 `QuerySet` 内容中某个特定类型的所有可用日期。

`field` 应当是你的模型中某个 `DateField` 的名称。`kind` 应当是 `"year"`、`"month"`、`"week"` 或 `"day"` 之一。结果列表中的每个 [`datetime.date`](https://docs.python.org/3/library/datetime.html#datetime.date) 对象都会被“截断”到给定的 `type`。

- `"year"` 返回该字段所有不同的年份值列表。
- `"month"` 返回该字段所有不同的年/月值列表。
- `"week"` 返回该字段所有不同的年/周值列表。所有日期都会是星期一。
- `"day"` 返回该字段所有不同的年/月/日值列表。

`order` 默认为 `'ASC'`，应当是 `'ASC'` 或 `'DESC'`。它指定如何对结果排序。

示例：

```pycon
>>> Entry.objects.dates("pub_date", "year")
[datetime.date(2005, 1, 1)]
>>> Entry.objects.dates("pub_date", "month")
[datetime.date(2005, 2, 1), datetime.date(2005, 3, 1)]
>>> Entry.objects.dates("pub_date", "week")
[datetime.date(2005, 2, 14), datetime.date(2005, 3, 14)]
>>> Entry.objects.dates("pub_date", "day")
[datetime.date(2005, 2, 20), datetime.date(2005, 3, 20)]
>>> Entry.objects.dates("pub_date", "day", order="DESC")
[datetime.date(2005, 3, 20), datetime.date(2005, 2, 20)]
>>> Entry.objects.filter(headline__contains="Lennon").dates("pub_date", "day")
[datetime.date(2005, 3, 20)]
```

#### `datetimes()`

**datetimes(*field_name*, *kind*, *order='ASC'*, *tzinfo=None*)**

返回一个 `QuerySet`，它求值为一个 [`datetime.datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 对象列表，表示 `QuerySet` 内容中某个特定类型的所有可用日期。

`field_name` 应当是你的模型中某个 `DateTimeField` 的名称。

`kind` 应当是 `"year"`、`"month"`、`"week"`、`"day"`、`"hour"`、`"minute"` 或 `"second"` 之一。结果列表中的每个 [`datetime.datetime`](https://docs.python.org/3/library/datetime.html#datetime.datetime) 对象都会被“截断”到给定的 `type`。

`order` 默认为 `'ASC'`，应当是 `'ASC'` 或 `'DESC'`。它指定如何对结果排序。

`tzinfo` 定义在截断之前把日期时间转换到哪个时区。确实，给定的日期时间会根据所用的时区而具有不同的表示。该参数必须是 [`datetime.tzinfo`](https://docs.python.org/3/library/datetime.html#datetime.tzinfo) 对象。如果为 `None`，Django 会使用[当前时区](../../../topics/i18n/timezones/index.md#default-current-time-zone)。当 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `False` 时它不起作用。

> **备注**
>
> 这个函数直接在数据库中执行时区转换。因此，你的数据库必须能够解释 `tzinfo.tzname(None)` 的值。这转换为以下要求：
>
> - SQLite：无要求。转换在 Python 中执行。
> - PostgreSQL：无要求（参见[时区](https://www.postgresql.org/docs/current/datatype-datetime.html#DATATYPE-TIMEZONES)）。
> - Oracle：无要求（参见[选择时区文件](https://docs.oracle.com/en/database/oracle/oracle-database/18/nlspg/datetime-data-types-and-time-zone-support.html#GUID-805AB986-DE12-4FEA-AF56-5AABCD2132DF)）。
> - MySQL：用 [mysql_tzinfo_to_sql](https://dev.mysql.com/doc/refman/en/mysql-tzinfo-to-sql.html) 加载时区表。

#### `none()`

**none()**

调用 `none()` 会创建一个永不返回任何对象的查询集，访问结果时也不会执行任何查询。`qs.none()` 查询集是 `EmptyQuerySet` 的实例。

示例：

```pycon
>>> Entry.objects.none()
<QuerySet []>
>>> from django.db.models.query import EmptyQuerySet
>>> isinstance(Entry.objects.none(), EmptyQuerySet)
True
```

#### `all()`

**all()**

返回当前 `QuerySet`（或 `QuerySet` 子类）的*副本*。在你可能想传入模型管理器或 `QuerySet`，并对结果做进一步筛选的情况下，这很有用。对任一对象调用 `all()` 之后，你必定会得到一个可供操作的 `QuerySet`。

当 `QuerySet` [被求值](#when-querysets-are-evaluated)时，它通常会缓存自己的结果。如果数据库中的数据在 `QuerySet` 求值之后可能已经改变，你可以对先前求值过的 `QuerySet` 调用 `all()`，从而得到同一查询的最新结果。

#### `union()`

**union(**other_qs*, *all=False*)**

使用 SQL 的 `UNION` 运算符来合并两个或多个 `QuerySet` 的结果。例如：

```python
>>> qs1.union(qs2, qs3)
```

默认情况下，`UNION` 运算符只选取不同的值。要允许重复值，请使用 `all=True` 参数。

`union()`、`intersection()` 和 `difference()` 返回第一个 `QuerySet` 类型的模型实例，即使参数是其他模型的 `QuerySet`。只要所有 `QuerySet` 中的 `SELECT` 列表相同（至少类型相同，名称无关紧要，只要类型顺序一致），传入不同的模型也是可行的。在这种情况下，在应用于结果 `QuerySet` 的 `QuerySet` 方法中，你必须使用第一个 `QuerySet` 的列名。例如：

```pycon
>>> qs1 = Author.objects.values_list("name")
>>> qs2 = Entry.objects.values_list("headline")
>>> qs1.union(qs2).order_by("name")
```

此外，对结果 `QuerySet` 只允许使用 `LIMIT`、`OFFSET`、`COUNT(*)`、`ORDER BY` 以及指定列（即切片、[`count()`](#django.db.models.query.QuerySet.count)、[`exists()`](#django.db.models.query.QuerySet.exists)、[`order_by()`](#django.db.models.query.QuerySet.order_by) 和 [`values()`](#django.db.models.query.QuerySet.values)/[`values_list()`](#django.db.models.query.QuerySet.values_list)）。此外，数据库对合并查询中允许的操作也有限制。例如，大多数数据库不允许在合并查询中使用 `LIMIT` 或 `OFFSET`。

#### `intersection()`

**intersection(**other_qs*)**

使用 SQL 的 `INTERSECT` 运算符返回两个或多个 `QuerySet` 的共有元素。例如：

```pycon
>>> qs1.intersection(qs2, qs3)
```

部分限制参见 [`union()`](#django.db.models.query.QuerySet.union)。

#### `difference()`

**difference(**other_qs*)**

使用 SQL 的 `EXCEPT` 运算符，只保留存在于该 `QuerySet` 中但不存在于其他某些 `QuerySet` 中的元素。例如：

```pycon
>>> qs1.difference(qs2, qs3)
```

部分限制参见 [`union()`](#django.db.models.query.QuerySet.union)。

#### `fetch_mode()`

Django 6.1 中新增。

**fetch_mode(*mode*)**

返回一个 `QuerySet`，为该 `QuerySet` 创建的所有模型实例设置给定的获取模式（fetch mode）。获取模式控制访问字段时的按需加载，例如外键和延迟字段。例如，要使用 [`FETCH_PEERS`](../../../topics/db/fetch-modes/index.md#django.db.models.FETCH_PEERS) 模式在首次访问时批量加载所有关联对象：

```python
from django.db import models

books = Book.objects.fetch_mode(models.FETCH_PEERS)
```

更多内容参见[获取模式主题指南](../../../topics/db/fetch-modes/index.md)。

#### `select_related()`

**select_related(**fields*)**

返回一个 `QuerySet`，它会在执行查询时连接指定的外键关系，并选取额外的关联对象。这个方法可以提升性能：提前获取数据，而不是通过模型实例的[获取模式](../../../topics/db/fetch-modes/index.md)触发按需加载，代价是初始查询更复杂。

下面的例子说明普通查找与 `select_related()` 查找的区别。这是标准查找：

```python
# Hits the database.
e = Entry.objects.get(id=5)

# Hits the database again to get the related Blog object.
b = e.blog
```

这是 `select_related` 查找：

```python
# Hits the database.
e = Entry.objects.select_related("blog").get(id=5)

# Doesn't hit the database, because e.blog has been prepopulated
# in the previous query.
b = e.blog
```

你可以对任何查询集使用 `select_related()`。与其他方法链式调用的顺序并不重要。例如，这些查询集是等价的：

```python
Entry.objects.filter(pub_date__gt=timezone.now()).select_related("blog")
Entry.objects.select_related("blog").filter(pub_date__gt=timezone.now())
```

你可以用类似查询的方式来追踪外键。如果你有以下模型：

```python
from django.db import models

class City(models.Model):
    # ...
    pass

class Person(models.Model):
    # ...
    hometown = models.ForeignKey(
        City,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
    )

class Book(models.Model):
    # ...
    author = models.ForeignKey(Person, on_delete=models.CASCADE)
```

那么调用 `Book.objects.select_related('author__hometown').get(id=4)` 会缓存关联的 `Person` *以及*关联的 `City`：

```python
# Hits the database with joins to the author and hometown tables.
b = Book.objects.select_related("author__hometown").get(id=4)
p = b.author  # Doesn't hit the database.
c = p.hometown  # Doesn't hit the database.

# Without select_related()...
b = Book.objects.get(id=4)  # Hits the database.
p = b.author  # Hits the database.
c = p.hometown  # Hits the database.
```

你可以在传给 `select_related()` 的字段列表中引用任何 [`ForeignKey`](../fields/index.md#django.db.models.ForeignKey) 或 [`OneToOneField`](../fields/index.md#django.db.models.OneToOneField) 关系。

你还可以在传给 `select_related` 的字段列表中引用 [`OneToOneField`](../fields/index.md#django.db.models.OneToOneField) 的反向方向——也就是说，你可以沿着 [`OneToOneField`](../fields/index.md#django.db.models.OneToOneField) 回溯到定义该字段的对象。这时不要指定字段名，而应使用关联对象上该字段的 [`related_name`](../fields/index.md#django.db.models.ForeignKey.related_name)。

如果你需要清除先前对 `QuerySet` 调用 `select_related` 所添加的关联字段列表，可以传入 `None` 作为参数：

```pycon
>>> without_relations = queryset.select_related(None)
```

链式调用 `select_related` 的工作方式与其他方法类似——也就是说 `select_related('foo', 'bar')` 等价于 `select_related('foo').select_related('bar')`。

有些情况下你可能希望用大量关联对象调用 `select_related()`，或者你并不知道所有关系。在这些情况下，可以不带参数调用 `select_related()`。这会追踪它能找到的所有非空外键——可为空的外键必须显式指定。在大多数情况下不推荐这样做，因为它很可能使底层查询比实际需要的更复杂，并返回更多数据。

自 6.1 版起弃用：不带参数调用 `select_related()` 已被弃用，对它的支持将在 Django 2028 中移除。请改为指定要获取的字段。

#### `prefetch_related()`

**prefetch_related(**lookups*)**

返回一个 `QuerySet`，它会自动检索给定的查找，每个查找都在一次额外的批量查询中完成。预取是一种优化数据库访问的方式：当你知道稍后会访问关联对象时，就可以避免触发模型实例[获取模式](../../../topics/db/fetch-modes/index.md)的按需加载行为。

这个方法与 [`select_related()`](#django.db.models.query.QuerySet.select_related) 目的相似，两者都是为了尽早获取关联对象。不过它们的工作方式不同。

`select_related` 通过创建 SQL 连接并把关联对象的字段包含进 `SELECT` 语句来工作。因此，`select_related` 在同一次数据库查询中获取关联对象。然而，为了避免跨“多”关系连接所导致的庞大结果集，`select_related` 被限制为只能用于单值关系——外键和一对一。

另一方面，`prefetch_related` 会为每个关系做一次单独的查找，并在 Python 中完成“连接”。这使得它能够预取多对多、多对一和 [`GenericRelation`](../../contrib/contenttypes/index.md#django.contrib.contenttypes.fields.GenericRelation) 对象（这些无法用 `select_related` 完成），此外还能预取 `select_related` 所支持的外键和一对一关系。它还支持预取 [`GenericForeignKey`](../../contrib/contenttypes/index.md#django.contrib.contenttypes.fields.GenericForeignKey)，不过每个 `ContentType` 的查询集必须在 [`GenericPrefetch`](../../contrib/contenttypes/index.md#django.contrib.contenttypes.prefetch.GenericPrefetch) 的 `querysets` 参数中提供。

例如，假设你有这些模型：

```python
from django.db import models

class Topping(models.Model):
    name = models.CharField(max_length=30)

class Pizza(models.Model):
    name = models.CharField(max_length=50)
    toppings = models.ManyToManyField(Topping)

    def __str__(self):
        return "%s (%s)" % (
            self.name,
            ", ".join(topping.name for topping in self.toppings.all()),
        )
```

然后运行：

```pycon
>>> Pizza.objects.all()
<QuerySet [<Pizza: Hawaiian (ham, pineapple)>, <Pizza: Seafood (prawns, smoked salmon)>, ...]>
```

这样做的问题在于，每次 `Pizza.__str__()` 请求 `self.toppings.all()` 时都必须查询数据库，因此 `Pizza.objects.all()` 会为 Pizza `QuerySet` 中的**每一个**条目在 Toppings 表上运行一次查询。

我们可以使用 `prefetch_related` 把查询减少到两次：

```pycon
>>> Pizza.objects.prefetch_related("toppings")
```

这意味着为每个 `Pizza` 执行一次 `self.toppings.all()`；现在每次调用 `self.toppings.all()` 时，不必再去数据库取这些条目，而是会从一个预取的 `QuerySet` 缓存中找到它们，该缓存是在一次查询中填充的。

也就是说，所有相关的 toppings 都会在一次查询中获取，并用于构造那些已预先填好相关结果缓存的 `QuerySet` 实例；这些实例随后在 `self.toppings.all()` 调用中使用。

`prefetch_related()` 中的额外查询会在 `QuerySet` 开始求值、主查询执行之后执行。

注意，没有任何机制能防止在主查询与额外查询执行之间发生的另一次数据库查询改变这些条目，这可能产生不一致的结果。例如，如果某个 `Pizza` 在主查询执行之后被删除，它的 toppings 就不会在额外查询中返回，看起来就像这个披萨没有配料：

```pycon
>>> Pizza.objects.prefetch_related("toppings")
#  "Hawaiian" Pizza was deleted in another shell.
<QuerySet [<Pizza: Hawaiian ()>, <Pizza: Seafood (prawns, smoked salmon)>]>
```

如果你有一个模型实例的可迭代对象，可以使用 [`prefetch_related_objects()`](#django.db.models.prefetch_related_objects) 函数在这些实例上预取关联属性。

注意，主 `QuerySet` 以及所有指定的关联对象的结果缓存随后会被完整加载到内存中。这改变了 `QuerySet` 的典型行为——通常即使数据库中的查询已经执行，它也会尽量避免在需要之前把所有对象都加载到内存中。

> **备注**
>
> 请记住，与 `QuerySet` 对象一贯的行为一样，任何后续链式方法如果意味着不同的数据库查询，都会忽略先前缓存的结果，并用一次全新的数据库查询来获取数据。所以，如果你这样写：
>
> ```pycon
> >>> pizzas = Pizza.objects.prefetch_related("toppings")
> >>> [list(pizza.toppings.filter(spicy=True)) for pizza in pizzas]
> ```
>
> ……那么 `pizza.toppings.all()` 已被预取这一点帮不上你。`prefetch_related('toppings')` 隐含的是 `pizza.toppings.all()`，而 `pizza.toppings.filter()` 是一个新的、不同的查询。预取的缓存在这里没用；事实上它还有害性能，因为你做了一次并未使用的数据库查询。所以要谨慎使用这个特性！
>
> 另外，如果你在 [`RelatedManager`](../relations/index.md#django.db.models.fields.related.RelatedManager) 上调用会修改数据库的方法 [`add()`](../relations/index.md#django.db.models.fields.related.RelatedManager.add)、[`create()`](../relations/index.md#django.db.models.fields.related.RelatedManager.create)、[`remove()`](../relations/index.md#django.db.models.fields.related.RelatedManager.remove)、[`clear()`](../relations/index.md#django.db.models.fields.related.RelatedManager.clear) 或 [`set()`](../relations/index.md#django.db.models.fields.related.RelatedManager.set)，该关系的任何预取缓存都会被清除。

你也可以使用普通的连接语法来获取关联字段的关联字段。假设在上面的例子中我们还有一个额外的模型：

```python
class Restaurant(models.Model):
    pizzas = models.ManyToManyField(Pizza, related_name="restaurants")
    best_pizza = models.ForeignKey(
        Pizza, related_name="championed_by", on_delete=models.CASCADE
    )
```

下面这些写法都是合法的：

```pycon
>>> Restaurant.objects.prefetch_related("pizzas__toppings")
```

这会预取属于餐馆的所有披萨，以及属于这些披萨的所有 toppings。结果总共会执行 3 次数据库查询——一次取餐馆，一次取披萨，一次取 toppings。

```pycon
>>> Restaurant.objects.prefetch_related("best_pizza__toppings")
```

这会为每个餐馆获取最好的披萨以及该披萨的所有 toppings。这会在 3 次数据库查询中完成——一次取餐馆，一次取“最好的披萨”，一次取 toppings。

`best_pizza` 关系也可以使用 `select_related` 来获取，从而把查询次数减少到 2：

```pycon
>>> Restaurant.objects.select_related("best_pizza").prefetch_related("best_pizza__toppings")
```

由于预取在主查询（其中包含 `select_related` 所需的连接）之后执行，它能够检测到 `best_pizza` 对象已经被获取过，从而跳过再次获取它们。

链式调用 `prefetch_related` 会累积要预取的查找。要清除任何 `prefetch_related` 行为，请传入 `None` 作为参数：

```pycon
>>> non_prefetched = qs.prefetch_related(None)
```

使用 `prefetch_related` 时要注意一个区别：查询创建的对象可以在与它们相关的不同对象之间共享，也就是说，单个 Python 模型实例可能出现在返回的对象树中的多个位置。这通常发生在​​外键关系上。通常这种行为不会成为问题，实际上还能节省内存和 CPU 时间。

虽然 `prefetch_related` 支持预取 `GenericForeignKey` 关系，但查询次数取决于数据。由于 `GenericForeignKey` 可以引用多个表中的数据，因此需要为每个被引用的表执行一次查询，而不是为所有条目执行一次查询。如果相关的行尚未被获取，可能还会在 `ContentType` 表上产生额外查询。

大多数情况下，`prefetch_related` 会使用带 ‘IN’ 运算符的 SQL 查询来实现。这意味着对于大型 `QuerySet` 可能会生成很大的 ‘IN’ 子句，视数据库而定，这在解析或执行 SQL 查询时可能带来自身的性能问题。一定要针对你的用例做性能分析！

如果你使用 `iterator()` 来运行查询，那么只有在提供了 `chunk_size` 值时，`prefetch_related()` 调用才会生效。

你可以使用 [`Prefetch`](#django.db.models.Prefetch) 对象进一步控制预取操作。

在其最简单的形式中，`Prefetch` 等价于传统的基于字符串的查找：

```pycon
>>> from django.db.models import Prefetch
>>> Restaurant.objects.prefetch_related(Prefetch("pizzas__toppings"))
```

你可以通过可选的 `queryset` 参数提供自定义查询集。这可用于改变查询集的默认排序：

```pycon
>>> Restaurant.objects.prefetch_related(
...     Prefetch("pizzas__toppings", queryset=Toppings.objects.order_by("name"))
... )
```

或者在适用时调用 [`select_related()`](#django.db.models.query.QuerySet.select_related)，以进一步减少查询次数：

```pycon
>>> Pizza.objects.prefetch_related(
...     Prefetch("restaurants", queryset=Restaurant.objects.select_related("best_pizza"))
... )
```

你还可以通过可选的 `to_attr` 参数把预取结果赋给自定义属性。结果会直接存储在列表中。

这允许用不同的 `QuerySet` 多次预取同一个关系；例如：

```pycon
>>> vegetarian_pizzas = Pizza.objects.filter(vegetarian=True)
>>> Restaurant.objects.prefetch_related(
...     Prefetch("pizzas", to_attr="menu"),
...     Prefetch("pizzas", queryset=vegetarian_pizzas, to_attr="vegetarian_menu"),
... )
```

用自定义 `to_attr` 创建的查找仍然可以像平常一样被其他查找穿越：

```pycon
>>> vegetarian_pizzas = Pizza.objects.filter(vegetarian=True)
>>> Restaurant.objects.prefetch_related(
...     Prefetch("pizzas", queryset=vegetarian_pizzas, to_attr="vegetarian_menu"),
...     "vegetarian_menu__toppings",
... )
```

当你要对预取结果做进一步筛选时，推荐使用 `to_attr`，因为相比把筛选后的结果存进关联管理器的缓存，它歧义更少：

```pycon
>>> queryset = Pizza.objects.filter(vegetarian=True)
>>>
>>> # Recommended:
>>> restaurants = Restaurant.objects.prefetch_related(
...     Prefetch("pizzas", queryset=queryset, to_attr="vegetarian_pizzas")
... )
>>> vegetarian_pizzas = restaurants[0].vegetarian_pizzas
>>>
>>> # Not recommended:
>>> restaurants = Restaurant.objects.prefetch_related(
...     Prefetch("pizzas", queryset=queryset),
... )
>>> vegetarian_pizzas = restaurants[0].pizzas.all()
```

自定义预取也适用于单值关联关系，例如正向的 `ForeignKey` 或 `OneToOneField`。通常你会想对这类关系使用 [`select_related()`](#django.db.models.query.QuerySet.select_related)，但有不少情况下用自定义 `QuerySet` 预取很有用：

- 你想使用一个会对关联模型做进一步预取的 `QuerySet`。
- 你只想预取关联对象的一个子集。
- 你想使用延迟字段之类的性能优化技术，例如通过 [`defer()`](#django.db.models.query.QuerySet.defer) 或 [`only()`](#django.db.models.query.QuerySet.only)：

  ```pycon
  >>> queryset = Pizza.objects.only("name")
  >>>
  >>> restaurants = Restaurant.objects.prefetch_related(
  ...     Prefetch("best_pizza", queryset=queryset)
  ... )
  ```

在使用多个数据库时，`Prefetch` 会遵循你所选择的数据库。如果内层查询没有指定数据库，它会使用外层查询所选的数据库。下面这些写法都是有效的：

```pycon
>>> # Both inner and outer queries will use the 'replica' database
>>> Restaurant.objects.prefetch_related("pizzas__toppings").using("replica")
>>> Restaurant.objects.prefetch_related(
...     Prefetch("pizzas__toppings"),
... ).using("replica")
>>>
>>> # Inner will use the 'replica' database; outer will use 'default' database
>>> Restaurant.objects.prefetch_related(
...     Prefetch("pizzas__toppings", queryset=Toppings.objects.using("replica")),
... )
>>>
>>> # Inner will use 'replica' database; outer will use 'cold-storage' database
>>> Restaurant.objects.prefetch_related(
...     Prefetch("pizzas__toppings", queryset=Toppings.objects.using("replica")),
... ).using("cold-storage")
```

> **备注**
>
> 查找的顺序很重要。
>
> 看下面的例子：
>
> ```pycon
> >>> prefetch_related("pizzas__toppings", "pizzas")
> ```
>
> 尽管它是无序的，但这仍然可行，因为 `'pizzas__toppings'` 已经包含所有需要的信息，因此第二个参数 `'pizzas'` 实际上是多余的。
>
> ```pycon
> >>> prefetch_related("pizzas__toppings", Prefetch("pizzas", queryset=Pizza.objects.all()))
> ```
>
> 这会引发 `ValueError`，因为试图为先前见过的查找重新定义查询集。注意，为了在 `'pizzas__toppings'` 查找中穿越 `'pizzas'`，已经创建了一个隐式查询集。
>
> ```pycon
> >>> prefetch_related("pizza_list__toppings", Prefetch("pizzas", to_attr="pizza_list"))
> ```
>
> 这会触发 `AttributeError`，因为在处理 `'pizza_list__toppings'` 时 `'pizza_list'` 还不存在。
>
> 这一考虑并不限于使用 `Prefetch` 对象。某些高级技术可能要求按特定顺序执行查找以避免创建额外查询；因此建议始终仔细排列 `prefetch_related` 的参数顺序。

#### `extra()`

**extra(*select=None*, *where=None*, *params=None*, *tables=None*, *order_by=None*, *select_params=None*)**

有时，Django 的查询语法本身难以表达复杂的 `WHERE` 子句。对于这些边缘情况，Django 提供了 `extra()` 这个 `QuerySet` 修饰符——它是把特定子句注入 `QuerySet` 所生成 SQL 的钩子。

> **把此方法作为最后的手段**
>
> 这是一个旧的 API，我们打算在将来某个时候弃用它。只有在你无法用其他查询集方法表达查询时才使用它。如果你确实需要使用它，请用你的用例[提交一个工单](https://code.djangoproject.com/newticket)（请先检查已有工单列表），并使用 [QuerySet.extra 关键字](https://code.djangoproject.com/query?keywords=~QuerySet.extra)，以便我们能够增强 QuerySet API，从而可以移除 `extra()`。我们不再为这个方法改进或修复缺陷。
>
> 例如，下面这个 `extra()` 的用法：
>
> ```pycon
> >>> qs.extra(
> ...     select={"val": "select col from sometable where othercol = %s"},
> ...     select_params=(someparam,),
> ... )
> ```
>
> 等价于：
>
> ```pycon
> >>> qs.annotate(val=RawSQL("select col from sometable where othercol = %s", (someparam,)))
> ```
>
> 使用 [`RawSQL`](../expressions/index.md#django.db.models.expressions.RawSQL) 的主要好处是你可以按需设置 `output_field`。主要缺点是，如果你在原始 SQL 中引用了查询集的某个表别名，那么 Django 有可能改变那个别名（例如，当该查询集被用作另一个查询的子查询时）。

> **警告**
>
> 任何时候使用 `extra()` 都应当非常小心。每次使用时，你都应当用 `params` 转义任何用户可控制的参数，以防 SQL 注入攻击。
>
> 此外，你绝不能在 SQL 字符串中给占位符加引号。下面这个例子由于 `%s` 周围有引号，容易受到 SQL 注入攻击：
>
> ```sql
> SELECT col FROM sometable WHERE othercol = '%s'  # unsafe!
> ```
>
> 你可以进一步了解 Django 的 [SQL 注入防护](../../../topics/security/index.md#sql-injection-protection)是如何工作的。

从定义上说，这些额外的查找可能无法移植到不同的数据库引擎（因为你是在显式编写 SQL 代码），并且违反 DRY 原则，因此应尽可能避免使用它们。

指定 `params`、`select`、`where` 或 `tables` 中的一个或多个。这些参数都不是必需的，但你至少应使用其中一个。

- `select`

  `select` 参数让你可以把额外字段放入 `SELECT` 子句。它应当是一个字典，把属性名映射到用于计算该属性的 SQL 子句。

  示例：

  ```python
  Entry.objects.extra(select={"is_recent": "pub_date > '2006-01-01'"})
  ```

  结果是，每个 `Entry` 对象都会有一个额外属性 `is_recent`，它是一个布尔值，表示该条目的 `pub_date` 是否晚于 2006 年 1 月 1 日。

  Django 会把给定的 SQL 片段直接插入 `SELECT` 语句，因此上面例子生成的 SQL 大概是这样：

  ```sql
  SELECT blog_entry.*, (pub_date > '2006-01-01') AS is_recent
  FROM blog_entry;
  ```

  下一个例子更高级；它执行一个子查询，给每个结果 `Blog` 对象一个 `entry_count` 属性，即关联 `Entry` 对象的整数计数：

  ```python
  Blog.objects.extra(
      select={
          "entry_count": "SELECT COUNT(*) FROM blog_entry WHERE blog_entry.blog_id = blog_blog.id"
      },
  )
  ```

  在这个特定情形中，我们利用了该查询的 `FROM` 子句里已经包含 `blog_blog` 表这一点。

  上面例子生成的 SQL 将是：

  ```sql
  SELECT blog_blog.*, (SELECT COUNT(*) FROM blog_entry WHERE blog_entry.blog_id = blog_blog.id) AS entry_count
  FROM blog_blog;
  ```

  注意，大多数数据库引擎要求子查询外面带括号，而在 Django 的 `select` 子句中并不需要。

  在少数情况下，你可能想向 `extra(select=...)` 中的 SQL 片段传递参数。为此请使用 `select_params` 参数。

  例如，这样是可以的：

  ```python
  Blog.objects.extra(
      select={"a": "%s", "b": "%s"},
      select_params=("one", "two"),
  )
  ```

  如果你需要在 select 字符串中使用字面的 `%s`，请使用序列 `%%s`。
- `where` / `tables`

  你可以使用 `where` 定义显式的 SQL `WHERE` 子句——也许是为了执行非显式的连接。你可以使用 `tables` 手动把表加入 SQL `FROM` 子句。

  `where` 和 `tables` 都接受字符串列表。所有 `where` 参数都会用 “AND” 与其他任何查询条件连接。

  示例：

  ```python
  Entry.objects.extra(where=["foo='a' OR bar = 'a'", "baz = 'a'"])
  ```

  ……（大致）转换为以下 SQL：

  ```sql
  SELECT * FROM blog_entry WHERE (foo='a' OR bar='a') AND (baz='a')
  ```

  如果使用 `tables` 参数指定已经在查询中用到的表，要小心。当你通过 `tables` 参数添加额外的表时，如果该表已被包含，Django 会假定你想再包含一次。这会造成问题，因为表名随后会被赋予一个别名。如果一个表在 SQL 语句中出现多次，那么第二个及后续的 occurrences 必须使用别名，以便数据库能区分它们。如果你在额外的 `where` 参数中引用你添加的那张额外表，就会导致错误。

  通常情况下，你只会添加尚未出现在查询中的额外表。然而，如果上面描述的情况确实发生了，有几种解决办法。首先，看看能否不包含那张额外的表，而使用查询中已有的那张。如果做不到，就把你的 `extra()` 调用放在查询集构造的最前面，使你的表成为该表的第一次使用。最后，如果都不行，就查看生成的查询，并重写你的 `where` 附加内容，改用给你的额外表指定的别名。只要你以相同方式构造查询集，别名每次都会相同，因此你可以依赖该别名名称不发生改变。
- `order_by`

  如果你需要用在 `extra()` 中包含的某些新字段或新表来排序结果查询集，请使用 `extra()` 的 `order_by` 参数并传入一个字符串序列。这些字符串要么是模型字段（如同查询集上普通的 [`order_by()`](#django.db.models.query.QuerySet.order_by) 方法），形式为 `table_name.column_name`，要么是你在 `extra()` 的 `select` 参数中为某一列指定的别名。

  例如：

  ```python
  q = Entry.objects.extra(select={"is_recent": "pub_date > '2006-01-01'"})
  q = q.extra(order_by=["-is_recent"])
  ```

  这会把所有 `is_recent` 为真的条目排到结果集的最前面（在降序排列中 `True` 排在 `False` 之前）。

  顺便说一下，这也说明你可以多次调用 `extra()`，其行为会如你所愿（每次都添加新约束）。
- `params`

  上面描述的 `where` 参数可以使用标准的 Python 数据库字符串占位符——`'%s'` 表示数据库引擎应自动为其加引号的参数。`params` 参数是一个列表，包含要替换进去的所有额外参数。

  示例：

  ```python
  Entry.objects.extra(where=["headline=%s"], params=["Lennon"])
  ```

  始终使用 `params`，而不要把值直接嵌入 `where`，因为 `params` 会确保值按你特定后端的要求正确加引号。例如，引号会被正确转义。

  错误做法：

  ```python
  Entry.objects.extra(where=["headline='Lennon'"])
  ```

  正确做法：

  ```python
  Entry.objects.extra(where=["headline=%s"], params=["Lennon"])
  ```

> **警告**
>
> 如果你在 MySQL 上执行查询，要注意当混合类型时，MySQL 的静默类型转换可能导致意外结果。如果你对一个字符串类型的列做查询，但使用的是整数值，MySQL 会在执行比较之前把表中所有值转换为整数。例如，如果你的表中包含 `'abc'`、`'def'` 这样的值，而你查询 `WHERE mycolumn=0`，两行都会匹配。要避免这种情况，请在查询中使用该值之前进行正确的类型转换。

#### `defer()`

**defer(**fields*)**

在某些复杂的数据建模情形中，你的模型可能包含大量字段，其中一些可能包含大量数据（例如文本字段），或者需要昂贵的处理才能转换为 Python 对象。如果你在某个场景中使用查询集的结果，而你在最初获取数据时并不确定是否需要那些特定的字段，你可以告诉 Django 不要从数据库中检索它们。

这是通过把不加载的字段名传给 `defer()` 来实现的：

```python
Entry.objects.defer("headline", "body")
```

带有延迟字段的查询集仍然会返回模型实例。当你访问某个延迟字段时，该字段会从数据库中检索（一次一个，而不是一次加载所有延迟字段）。

> **备注**
>
> 从异步代码中访问延迟字段时，它们不会像这样惰性加载。相反，你会得到 `SynchronousOnlyOperation` 异常。如果你在编写异步代码，就不应尝试访问任何你用 `defer()` 延迟的字段。

你可以多次调用 `defer()`。每次调用都会向延迟集合中添加新字段：

```python
# Defers both the body and headline fields.
Entry.objects.defer("body").filter(rating=5).defer("headline")
```

字段被添加到延迟集合的顺序无关紧要。用已经延迟过的字段名调用 `defer()` 是无害的（该字段仍会被延迟）。

你可以使用标准的双下划线记法分隔关联字段，从而延迟加载关联模型中的字段（前提是关联模型通过 [`select_related()`](#django.db.models.query.QuerySet.select_related) 加载）：

```python
Blog.objects.select_related().defer("entry__headline", "entry__body")
```

如果你想清除延迟字段的集合，请向 `defer()` 传入 `None` 作为参数：

```python
# Load all fields immediately.
my_queryset.defer(None)
```

模型中的某些字段不会延迟，即使你要求这样做。你永远无法延迟加载主键。如果你使用 [`select_related()`](#django.db.models.query.QuerySet.select_related) 检索关联模型，就不应延迟加载从主模型连接到关联模型的字段，这样做会导致错误。

同样，调用 `defer()`（或与之对应的 [`only()`](#django.db.models.query.QuerySet.only)）时包含来自聚合的参数（例如使用 [`annotate()`](#django.db.models.query.QuerySet.annotate) 的结果）没有意义：这样做会引发异常。聚合值总会被取到结果查询集中。

> **备注**
>
> `defer()` 方法（以及它的近亲，下面的 [`only()`](#django.db.models.query.QuerySet.only)）只适用于高级用例。它们提供了一种优化手段，适用于你已经仔细分析过自己的查询、*确切*知道需要哪些信息，并且已经衡量出返回所需字段与返回模型全部字段之间的差异会很显著的情况。
>
> 即使你认为自己处在高级用例的情形中，也**只在你无法在查询集加载时确定是否需要那些额外字段时**才使用 `defer()`。如果你频繁地加载并使用某一特定子集数据，你能做的最好选择是对模型进行规范化，把不加载的数据放到单独的模型（和数据库表）中。如果由于某种原因这些列*必须*留在同一张表中，就创建一个带 `Meta.managed = False` 的模型（参见 [`managed`](../options/index.md#django.db.models.Options.managed) 文档），其中只包含你通常需要加载的字段，并在原本可能调用 `defer()` 的地方使用它。这让你的代码对读者更明确，速度略快，而且在 Python 进程中消耗的内存略少。
>
> 例如，下面两个模型使用同一张底层数据库表：
>
> ```python
> class CommonlyUsedModel(models.Model):
>     f1 = models.CharField(max_length=10)
>
>     class Meta:
>         managed = False
>         db_table = "app_largetable"
>
>
> class ManagedModel(models.Model):
>     f1 = models.CharField(max_length=10)
>     f2 = models.CharField(max_length=10)
>
>     class Meta:
>         db_table = "app_largetable"
>
>
> # Two equivalent QuerySets:
> CommonlyUsedModel.objects.all()
> ManagedModel.objects.defer("f2")
> ```
>
> 如果有很多字段需要在非托管模型中重复，最好的做法可能是创建一个包含共享字段的抽象模型，然后让非托管模型和托管模型都继承该抽象模型。

> **备注**
>
> 对带有延迟字段的实例调用 [`save()`](../instances/index.md#django.db.models.Model.save) 时，只会保存已加载的字段。详情参见 [`save()`](../instances/index.md#django.db.models.Model.save)。

#### `only()`

**only(**fields*)**

`only()` 方法本质上是 [`defer()`](#django.db.models.query.QuerySet.defer) 的反面。查询集求值时，只有传入此方法且*尚未*被指定为延迟的字段才会被立即加载。

如果你有一个几乎所有字段都需要延迟的模型，使用 `only()` 指定互补的字段集可以得到更简洁的代码。

假设你有一个带 `name`、`age` 和 `biography` 字段的模型。就延迟字段而言，下面两个查询集是相同的：

```python
Person.objects.defer("age", "biography")
Person.objects.only("name")
```

每当你调用 `only()` 时，它都会*替换*立即加载的字段集。方法名很形象：**只有**那些字段会被立即加载，其余字段都被延迟。因此，连续调用 `only()` 时只有最后的字段会被考虑：

```python
# This will defer all fields except the headline.
Entry.objects.only("body", "rating").only("headline")
```

由于 `defer()` 是增量作用的（把字段加入延迟列表），你可以组合调用 `only()` 和 `defer()`，行为会合乎逻辑：

```python
# Final result is that everything except "headline" is deferred.
Entry.objects.only("headline", "body").defer("body")

# Final result loads headline immediately.
Entry.objects.defer("body").only("headline", "body")
```

[`defer()`](#django.db.models.query.QuerySet.defer) 文档备注中的所有告诫同样适用于 `only()`。请谨慎使用它，并且只在用尽其他选择之后使用。

使用 `only()` 而又省略通过 [`select_related()`](#django.db.models.query.QuerySet.select_related) 请求的字段同样是一种错误。另一方面，不带任何参数调用 `only()` 会返回查询集获取的每个字段（包括注解）。

与 `defer()` 一样，你无法从异步代码中访问未加载的字段并期望它们被加载。相反，你会得到 `SynchronousOnlyOperation` 异常。请确保你可能访问的所有字段都在你的 `only()` 调用中。

> **备注**
>
> 对带有延迟字段的实例调用 [`save()`](../instances/index.md#django.db.models.Model.save) 时，只会保存已加载的字段。详情参见 [`save()`](../instances/index.md#django.db.models.Model.save)。

> **备注**
>
> 在 `only()` 之后使用 [`defer()`](#django.db.models.query.QuerySet.defer) 时，对于同时列在两者中的字段，[`defer()`](#django.db.models.query.QuerySet.defer) 中的字段会覆盖 `only()`。

#### `using()`

**using(*alias*)**

如果你使用多个数据库，这个方法用于控制 `QuerySet` 将在哪个数据库上求值。该方法只接受一个参数，即 [`DATABASES`](../../settings/index.md#std-setting-DATABASES) 中定义的数据库别名。

例如：

```pycon
# queries the database with the 'default' alias.
>>> Entry.objects.all()

# queries the database with the 'backup' alias
>>> Entry.objects.using("backup")
```

#### `select_for_update()`

**select_for_update(*nowait=False*, *skip_locked=False*, *of=()*, *no_key=False*)**

返回一个查询集，它会锁定这些行直到事务结束，在支持的数据库上生成 `SELECT ... FOR UPDATE` SQL 语句。

例如：

```python
from django.db import transaction

entries = Entry.objects.select_for_update().filter(author=request.user)
with transaction.atomic():
    for entry in entries:
        ...
```

当查询集被求值时（本例中是 `for entry in entries`），所有匹配的条目都会被锁定，直到事务块结束，这意味着其他事务将被阻止更改它们或获取对它们的锁。

通常，如果另一个事务已经获取了所选行中某一行的锁，查询会阻塞，直到该锁被释放。如果这不是你想要的行为，请调用 `select_for_update(nowait=True)`。这会使该调用变为非阻塞的。如果另一个事务已经获取了冲突的锁，那么在查询集求值时将引发 [`DatabaseError`](../../exceptions/index.md#django.db.DatabaseError)。你也可以改用 `select_for_update(skip_locked=True)` 来忽略被锁定的行。`nowait` 和 `skip_locked` 互斥，同时启用两者调用 `select_for_update()` 会引发 [`ValueError`](https://docs.python.org/3/builtins/exceptions.html#ValueError)。

默认情况下，`select_for_update()` 会锁定查询所选取的所有行。例如，除了查询集模型的行之外，[`select_related()`](#django.db.models.query.QuerySet.select_related) 中指定的关联对象的行也会被锁定。如果不希望这样，请使用与 [`select_related()`](#django.db.models.query.QuerySet.select_related) 相同的字段语法，在 `select_for_update(of=(...))` 中指定你想要锁定的关联对象。使用值 `'self'` 来指代查询集的模型。

> **在 `select_for_update(of=(...))` 中锁定父模型**
>
> 如果你想在使用[多表继承](../../../topics/db/models/index.md#multi-table-inheritance)时锁定父模型，必须在 `of` 参数中指定父链接字段（默认是 `<parent_model_name>_ptr`）。例如：
>
> ```python
> Restaurant.objects.select_for_update(of=("self", "place_ptr"))
> ```

> **将 `select_for_update(of=(...))` 与指定字段一起使用**
>
> 如果你想锁定模型并指定选取的字段，例如使用 [`values()`](#django.db.models.query.QuerySet.values)，那么你必须在 `of` 参数中为每个模型至少选取一个字段。没有选取字段的模型不会被锁定。

仅在 PostgreSQL 上，你可以传入 `no_key=True` 以获取更弱的锁，这种锁在持有期间仍允许创建仅仅引用被锁定行的行（例如通过外键引用）。PostgreSQL 文档中有关于[行级锁模式](https://www.postgresql.org/docs/current/explicit-locking.html#LOCKING-ROWS)的更多细节。

你不能在可为空的关系上使用 `select_for_update()`：

```pycon
>>> Person.objects.select_related("hometown").select_for_update()
Traceback (most recent call last):
...
django.db.utils.NotSupportedError: FOR UPDATE cannot be applied to the nullable side of an outer join
```

要避开这个限制，如果你不在意那些空对象，可以把它们排除掉：

```pycon
>>> Person.objects.select_related("hometown").select_for_update().exclude(hometown=None)
<QuerySet [<Person: ...>, ...]>
```

`postgresql`、`oracle` 和 `mysql` 数据库后端支持 `select_for_update()`。不过，MariaDB 只支持 `nowait` 和 `skip_locked` 参数，MySQL 支持 `nowait`、`skip_locked` 和 `of` 参数。`no_key` 参数仅在 PostgreSQL 上支持。

在不支持这些选项的数据库后端（例如 MySQL）上向 `select_for_update()` 传入 `nowait=True`、`skip_locked=True`、`no_key=True` 或 `of`，会引发 [`NotSupportedError`](../../exceptions/index.md#django.db.NotSupportedError)。这可以防止代码意外阻塞。

在支持 `SELECT ... FOR UPDATE` 的后端上以自动提交模式对带 `select_for_update()` 的查询集求值，会引发 [`TransactionManagementError`](../../exceptions/index.md#django.db.transaction.TransactionManagementError) 错误，因为在这种情况下行不会被锁定。如果允许这样做，会助长数据损坏，而且很容易由那些期望在事务中运行的调用代码却处于事务之外而引起。

在不支持 `SELECT ... FOR UPDATE` 的后端（例如 SQLite）上使用 `select_for_update()` 不会有效果。`SELECT ... FOR UPDATE` 不会被加入查询，而且在自动提交模式下使用 `select_for_update()` 也不会引发错误。

> **警告**
>
> 尽管 `select_for_update()` 在自动提交模式下通常会失败，但由于 [`TestCase`](../../../topics/testing/tools/index.md#django.test.TestCase) 会自动把每个测试包裹在事务中，因此在 `TestCase` 中即使是在 [`atomic()`](../../../topics/db/transactions/index.md#django.db.transaction.atomic) 块之外调用 `select_for_update()`，也会（也许出乎意料地）通过而不引发 `TransactionManagementError`。要正确测试 `select_for_update()`，你应当使用 [`TransactionTestCase`](../../../topics/testing/tools/index.md#django.test.TransactionTestCase)。

> **某些表达式可能不被支持**
>
> PostgreSQL 不支持 `select_for_update()` 与 [`Window`](../expressions/index.md#django.db.models.expressions.Window) 表达式一起使用。

#### `raw()`

**raw(*raw_query*, *params=()*, *translations=None*, *using=None*)**

接收一个原始 SQL 查询，执行它，并返回一个 `django.db.models.query.RawQuerySet` 实例。这个 `RawQuerySet` 实例可以像普通 `QuerySet` 一样被迭代，以提供对象实例。

更多信息参见[执行原始 SQL 查询](../../../topics/db/sql/index.md)。

> **警告**
>
> `raw()` 总是触发一次新查询，不会考虑先前的筛选。因此，通常应当从 `Manager` 或全新的 `QuerySet` 实例上调用它。

### 返回新 `QuerySet` 的运算符

组合的查询集必须使用相同的模型。

#### AND（`&`）

以类似链式筛选的方式，使用 SQL `AND` 运算符组合两个 `QuerySet`。

下面两者等价：

```python
Model.objects.filter(x=1) & Model.objects.filter(y=2)
Model.objects.filter(x=1).filter(y=2)
```

SQL 等价形式：

```sql
SELECT ... WHERE x=1 AND y=2
```

#### OR（`|`）

使用 SQL `OR` 运算符组合两个 `QuerySet`。

下面两者等价：

```python
Model.objects.filter(x=1) | Model.objects.filter(y=2)
from django.db.models import Q

Model.objects.filter(Q(x=1) | Q(y=2))
```

SQL 等价形式：

```sql
SELECT ... WHERE x=1 OR y=2
```

`|` 不是可交换运算，因为可能生成不同（尽管等价）的查询。

#### XOR（`^`）

使用 SQL `XOR` 运算符组合两个 `QuerySet`。`XOR` 表达式匹配被奇数个操作数匹配的行。

下面两者等价：

```python
Model.objects.filter(x=1) ^ Model.objects.filter(y=2)
from django.db.models import Q

Model.objects.filter(Q(x=1) ^ Q(y=2))
```

SQL 等价形式：

```sql
SELECT ... WHERE x=1 XOR y=2
```

> **备注**
>
> `XOR` 在 MariaDB 和 MySQL 上原生支持。在其他数据库上，`x ^ y ^ ... ^ z` 会被转换为等价的：
>
> ```sql
> (x OR y OR ... OR z) AND
> 1=MOD(
>     (CASE WHEN x THEN 1 ELSE 0 END) +
>     (CASE WHEN y THEN 1 ELSE 0 END) +
>     ...
>     (CASE WHEN z THEN 1 ELSE 0 END),
>     2
> )
> ```

### 不返回 `QuerySet` 的方法

下面的 `QuerySet` 方法会对 `QuerySet` 求值，并返回*不是* `QuerySet` 的东西。

这些方法不使用缓存（参见[缓存与查询集](../../../topics/db/queries/index.md#caching-and-querysets)）。相反，它们每次被调用时都会查询数据库。

因为这些方法会对 QuerySet 求值，所以它们是阻塞调用，因此其主要（同步）版本不能从异步代码中调用。为此，每个方法都有对应的带 `a` 前缀的异步版本——例如，你可以 `await aget(…)` 而不是 `get(…)`。

除了异步性质之外，行为通常没有差别，任何差异都会在各方法下方注明。

#### `get()`

**get(**args*, ***kwargs*)**

**aget(**args*, ***kwargs*)**

*异步版本*：`aget()`

返回与给定查找参数匹配的对象，查找参数应当采用[字段查找](#id4)中描述的格式。你应当使用能保证唯一的查找，例如主键或唯一约束中的字段。例如：

```python
Entry.objects.get(id=1)
Entry.objects.get(Q(blog=blog) & Q(entry_number=1))
```

如果你预期某个查询集本就只返回一行，可以不带任何参数使用 `get()` 来返回该行对应的对象：

```python
Entry.objects.filter(pk=1).get()
```

如果 `get()` 没有找到任何对象，它会引发 [`Model.DoesNotExist`](../class/index.md#django.db.models.Model.DoesNotExist) 异常：

```python
Entry.objects.get(id=-999)  # raises Entry.DoesNotExist
```

如果 `get()` 找到多于一个对象，它会引发 [`Model.MultipleObjectsReturned`](../class/index.md#django.db.models.Model.MultipleObjectsReturned) 异常：

```python
Entry.objects.get(name="A Duplicated Name")  # raises Entry.MultipleObjectsReturned
```

这两个异常类都是模型类的属性，并且专属于该模型。如果你想处理针对不同模型的多次 `get()` 调用所引发的这类异常，可以使用它们的通用基类。例如，你可以使用 [`django.core.exceptions.ObjectDoesNotExist`](../../exceptions/index.md#django.core.exceptions.ObjectDoesNotExist) 来处理来自多个模型的 [`DoesNotExist`](../class/index.md#django.db.models.Model.DoesNotExist) 异常：

```python
from django.core.exceptions import ObjectDoesNotExist

try:
    blog = Blog.objects.get(id=1)
    entry = Entry.objects.get(blog=blog, entry_number=1)
except ObjectDoesNotExist:
    print("Either the blog or entry doesn't exist.")
```

#### `create()`

**create(***kwargs*)**

**acreate(***kwargs*)**

*异步版本*：`acreate()`

一个便捷方法，用于一步创建并保存对象。因此：

```python
p = Person.objects.create(first_name="Bruce", last_name="Springsteen")
```

与：

```python
p = Person(first_name="Bruce", last_name="Springsteen")
p.save(force_insert=True)
```

是等价的。

[force_insert](../instances/index.md#ref-models-force-insert) 参数在其他地方有文档说明，它只是意味着总会创建一个新对象。通常你不需要担心这一点。然而，如果你的模型包含你设置的手动主键值，而该值已存在于数据库中，那么调用 `create()` 会因 [`IntegrityError`](../../exceptions/index.md#django.db.IntegrityError) 而失败，因为主键必须唯一。如果你使用手动主键，请做好处理该异常的准备。

#### `get_or_create()`

**get_or_create(*defaults=None*, ***kwargs*)**

**aget_or_create(*defaults=None*, ***kwargs*)**

*异步版本*：`aget_or_create()`

一个便捷方法，用于按给定的 `kwargs` 查找对象（如果你的模型对所有字段都有默认值，也可以为空），必要时创建一个。

返回一个 `(object, created)` 元组，其中 `object` 是检索到或创建的对象，`created` 是一个布尔值，指明是否创建了新对象。

这旨在防止在并行发起请求时创建重复对象，并作为样板代码的捷径。例如：

```python
try:
    obj = Person.objects.get(first_name="John", last_name="Lennon")
except Person.DoesNotExist:
    obj = Person(first_name="John", last_name="Lennon", birthday=date(1940, 10, 9))
    obj.save()
```

在这里，对于并发请求，可能会多次尝试用相同参数保存一个 `Person`。为避免这种竞态条件，上面的例子可以改用 `get_or_create()` 重写如下：

```python
obj, created = Person.objects.get_or_create(
    first_name="John",
    last_name="Lennon",
    defaults={"birthday": date(1940, 10, 9)},
)
```

传给 `get_or_create()` 的任何关键字参数——*除了*一个名为 `defaults` 的可选参数——都会被用于 [`get()`](#django.db.models.query.QuerySet.get) 调用。如果找到了对象，`get_or_create()` 返回该对象与 `False` 组成的元组。

> **警告**
>
> 假设数据库对关键字参数强制唯一性（参见 [`unique`](../fields/index.md#django.db.models.Field.unique) 或 [`unique_together`](../options/index.md#django.db.models.Options.unique_together)），则此方法是原子的。如果关键字参数中使用的字段没有唯一性约束，那么对该方法的并发调用可能导致插入多行参数相同的记录。

你可以通过把 `get_or_create()` 与 `filter()` 链式调用并使用 [Q() 对象](#q-objects)，为所检索的对象指定更复杂的条件。例如，要检索 Robert 或 Bob Marley（如果其中之一存在），否则创建后者：

```python
from django.db.models import Q

obj, created = Person.objects.filter(
    Q(first_name="Bob") | Q(first_name="Robert"),
).get_or_create(last_name="Marley", defaults={"first_name": "Bob"})
```

如果找到多个对象，`get_or_create()` 会引发 [`MultipleObjectsReturned`](../../exceptions/index.md#django.core.exceptions.MultipleObjectsReturned)。如果*没有*找到对象，`get_or_create()` 会实例化并保存一个新对象，返回新对象与 `True` 组成的元组。新对象大致按以下算法创建：

```python
params = {k: v for k, v in kwargs.items() if "__" not in k}
params.update({k: v() if callable(v) else v for k, v in defaults.items()})
obj = self.model(**params)
obj.save()
```

用白话来说，就是从任何不包含双下划线（双下划线表示非精确查找）的非 `'defaults'` 关键字参数开始。然后添加 `defaults` 的内容，必要时覆盖已有的键，并把结果用作模型类的关键字参数。如果 `defaults` 中有任何可调用对象，就对它们求值。如上所暗示，这是所用算法的简化版本，但它包含了所有相关细节。内部实现比这有更多的错误检查，并处理了一些额外的边缘情况；如果你有兴趣，可以阅读相关代码。

如果你有一个名为 `defaults` 的字段，并且想在 `get_or_create()` 中把它用作精确查找，请使用 `'defaults__exact'`，如下所示：

```python
Foo.objects.get_or_create(defaults__exact="bar", defaults={"defaults": "baz"})
```

当你使用手动指定的主键时，`get_or_create()` 方法的错误行为与 [`create()`](#django.db.models.query.QuerySet.create) 类似。如果需要创建一个对象，而该键已存在于数据库中，则会引发 [`IntegrityError`](../../exceptions/index.md#django.db.IntegrityError)。

最后，关于在 Django 视图中使用 `get_or_create()` 说一句。请确保只在 `POST` 请求中使用它，除非你有充分的理由不这样做。`GET` 请求不应对数据产生任何影响。相反，只要对页面的请求会对数据产生副作用，就应使用 `POST`。更多内容参见 HTTP 规范中的[**安全方法**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-9.2.1)。

> **警告**
>
> 你可以通过 [`ManyToManyField`](../fields/index.md#django.db.models.ManyToManyField) 属性和反向关系使用 `get_or_create()`。在这种情况下，你会把查询限制在该关系的上下文中。如果你不一致地使用它，这可能导致一些完整性方面的问题。
>
> 假设有以下模型：
>
> ```python
> class Chapter(models.Model):
>     title = models.CharField(max_length=255, unique=True)
>
>
> class Book(models.Model):
>     title = models.CharField(max_length=256)
>     chapters = models.ManyToManyField(Chapter)
> ```
>
> 你可以通过 Book 的 chapters 字段使用 `get_or_create()`，但它只会在该 book 的上下文中查找：
>
> ```pycon
> >>> book = Book.objects.create(title="Ulysses")
> >>> book.chapters.get_or_create(title="Telemachus")
> (<Chapter: Telemachus>, True)
> >>> book.chapters.get_or_create(title="Telemachus")
> (<Chapter: Telemachus>, False)
> >>> Chapter.objects.create(title="Chapter 1")
> <Chapter: Chapter 1>
> >>> book.chapters.get_or_create(title="Chapter 1")
> # Raises IntegrityError
> ```
>
> 出现这种情况是因为它试图通过 book “Ulysses” 获取或创建 “Chapter 1”，但两者都做不到：该关系无法获取那一章，因为它与那本书没有关联；而它也无法创建它，因为 `title` 字段应当唯一。

#### `update_or_create()`

**update_or_create(*defaults=None*, *create_defaults=None*, ***kwargs*)**

**aupdate_or_create(*defaults=None*, *create_defaults=None*, ***kwargs*)**

*异步版本*：`aupdate_or_create()`

一个便捷方法，用于按给定的 `kwargs` 更新对象，必要时创建一个新的。`create_defaults` 和 `defaults` 都是（字段，值）对的字典。`create_defaults` 和 `defaults` 中的值都可以是可调用对象。`defaults` 用于更新对象，而 `create_defaults` 用于创建操作。如果没有提供 `create_defaults`，就会用 `defaults` 执行创建操作。

返回一个 `(object, created)` 元组，其中 `object` 是创建或更新后的对象，`created` 是一个布尔值，指明是否创建了新对象。

`update_or_create` 方法会尝试根据给定的 `kwargs` 从数据库获取对象。如果找到匹配项，就更新 `defaults` 字典中传入的字段。

这旨在作为样板代码的捷径。例如：

```python
defaults = {"first_name": "Bob"}
create_defaults = {"first_name": "Bob", "birthday": date(1940, 10, 9)}
try:
    obj = Person.objects.get(first_name="John", last_name="Lennon")
    for key, value in defaults.items():
        setattr(obj, key, value)
    obj.save()
except Person.DoesNotExist:
    new_values = {"first_name": "John", "last_name": "Lennon"}
    new_values.update(create_defaults)
    obj = Person(**new_values)
    obj.save()
```

随着模型中字段数量的增加，这种模式会变得相当笨重。上面的例子可以改用 `update_or_create()` 重写如下：

```python
obj, created = Person.objects.update_or_create(
    first_name="John",
    last_name="Lennon",
    defaults={"first_name": "Bob"},
    create_defaults={"first_name": "Bob", "birthday": date(1940, 10, 9)},
)
```

关于 `kwargs` 中传入的名称如何解析的详细说明，参见 [`get_or_create()`](#django.db.models.query.QuerySet.get_or_create)。

如上面在 [`get_or_create()`](#django.db.models.query.QuerySet.get_or_create) 中所述，这个方法容易受到竞态条件影响：如果数据库层面没有强制唯一性，就可能同时插入多行。

与 [`get_or_create()`](#django.db.models.query.QuerySet.get_or_create) 和 [`create()`](#django.db.models.query.QuerySet.create) 类似，如果你使用手动指定的主键，且需要创建一个对象但该键已存在于数据库中，则会引发 [`IntegrityError`](../../exceptions/index.md#django.db.IntegrityError)。

#### `bulk_create()`

**bulk_create(*objs*, *batch_size=None*, *ignore_conflicts=False*, *update_conflicts=False*, *update_fields=None*, *unique_fields=None*)**

**abulk_create(*objs*, *batch_size=None*, *ignore_conflicts=False*, *update_conflicts=False*, *update_fields=None*, *unique_fields=None*)**

*异步版本*：`abulk_create()`

这个方法以高效的方式（通常只有 1 条查询，无论有多少个对象）把所提供的对象列表插入数据库，并以列表形式返回创建的对象，顺序与提供时相同：

```pycon
>>> objs = Entry.objects.bulk_create(
...     [
...         Entry(headline="This is a test"),
...         Entry(headline="This is only a test"),
...     ]
... )
```

不过它有一些注意事项：

- 模型的 `save()` 方法[不会被调用](../../../topics/db/models/index.md#methods-not-called-on-bulk-operations)，`pre_save` 和 `post_save` 信号也不会被发送。
- 它不能用于多表继承场景中的子模型。
- 如果模型的主键是 [`AutoField`](../fields/index.md#django.db.models.AutoField) 或具有 [`db_default`](../fields/index.md#django.db.models.Field.db_default) 值，且 `ignore_conflicts` 为 `False`，那么主键属性只能在某些数据库上取回（目前是 PostgreSQL、MariaDB 和 SQLite）。在其他数据库上，它不会被设置。
- 它不能用于多对多关系。
- 它会把 `objs` 转换为列表，如果 `objs` 是一个生成器，这会完整求值它。这个转换允许检查所有对象，从而可以先插入任何手动设置了主键的对象。如果你想分批插入对象而又不想一次性求值整个生成器，只要对象没有手动设置的主键，就可以使用这个技巧：

  ```python
  from itertools import islice

  batch_size = 100
  objs = (Entry(headline="Test %s" % i) for i in range(1000))
  while True:
      batch = list(islice(objs, batch_size))
      if not batch:
          break
      Entry.objects.bulk_create(batch, batch_size)
  ```

`batch_size` 参数控制在单条查询中创建多少个对象。默认是在一个批次中创建数据库所允许的尽可能多的对象。（SQLite 和 Oracle 会限制查询中的参数数量。）

在支持它的数据库上（除 Oracle 之外的所有数据库），把 `ignore_conflicts` 参数设为 `True` 会告诉数据库忽略那些因违反约束（例如重复的唯一值）而插入失败的行。

在支持它的数据库上（除 Oracle 之外的所有数据库），把 `update_conflicts` 参数设为 `True` 会告诉数据库：当插入行因冲突失败时更新 `update_fields`。在 PostgreSQL 和 SQLite 上，除了 `update_fields` 之外，还必须提供一个可能发生冲突的 `unique_fields` 列表。

启用 `ignore_conflicts` 参数会禁用为每个模型实例设置主键（如果数据库通常支持这样做）。

> **警告**
>
> 在 MySQL 和 MariaDB 上，把 `ignore_conflicts` 参数设为 `True` 会把某些类型的错误（重复键以外的错误）变成警告。即使启用了严格模式也是如此。例如：无效值或非空约束违反。详情参见 [MySQL 文档](https://dev.mysql.com/doc/refman/en/sql-mode.html#ignore-strict-comparison)和 [MariaDB 文档](https://mariadb.com/kb/en/ignore/)。

#### `bulk_update()`

**bulk_update(*objs*, *fields*, *batch_size=None*)**

**abulk_update(*objs*, *fields*, *batch_size=None*)**

*异步版本*：`abulk_update()`

这个方法高效地更新所提供的模型实例上给定的字段，通常只用一条查询，并返回被更新的对象数量：

```pycon
>>> objs = [
...     Entry.objects.create(headline="Entry 1"),
...     Entry.objects.create(headline="Entry 2"),
... ]
>>> objs[0].headline = "This is entry 1"
>>> objs[1].headline = "This is entry 2"
>>> Entry.objects.bulk_update(objs, ["headline"])
2
```

由于使用 [`QuerySet.update()`](#django.db.models.query.QuerySet.update) 保存更改，这比遍历模型列表并对每个模型调用 `save()` 更高效，但它有几个注意事项：

- 你不能更新模型的主键。
- 每个模型的 `save()` 方法[不会被调用](../../../topics/db/models/index.md#methods-not-called-on-bulk-operations)，[`pre_save`](../../signals/index.md#django.db.models.signals.pre_save) 和 [`post_save`](../../signals/index.md#django.db.models.signals.post_save) 信号也不会被发送。
- 如果要在大量行中更新大量列，生成的 SQL 可能会非常大。通过指定合适的 `batch_size` 来避免这一点。
- 当更新大量对象时，要注意 `bulk_update()` 会在执行任何查询之前，为所有批次中的每个对象准备好所有 `WHEN` 子句。这可能需要比预期更多的内存。要减少内存占用，可以使用这样的做法：

  ```python
  from itertools import islice

  batch_size = 100
  ids_iter = iter(range(1000))
  while ids := list(islice(ids_iter, batch_size)):
      batch = Entry.objects.filter(id__in=ids)
      for entry in batch:
          entry.headline = f"Updated headline {entry.pk}"
      Entry.objects.bulk_update(batch, ["headline"], batch_size=batch_size)
  ```
- 更新定义在多表继承祖先上的字段会为每个祖先额外产生一次查询。
- 当单个批次中包含重复项时，只有该批次中的第一个实例会导致更新。
- 函数返回的更新对象数量可能少于传入的对象数量。这可能是因为传入的重复对象在同一批次中被更新，或是因为竞态条件导致对象已不在数据库中。

`batch_size` 参数控制在单条查询中保存多少个对象。默认在一个批次中更新所有对象，SQLite 和 Oracle 除外，因为它们对查询中使用的变量数量有限制。

#### `count()`

**count()**

**acount()**

*异步版本*：`acount()`

返回一个整数，表示数据库中与 `QuerySet` 匹配的对象数量。

示例：

```python
# Returns the total number of entries in the database.
Entry.objects.count()

# Returns the number of entries whose headline contains 'Lennon'
Entry.objects.filter(headline__contains="Lennon").count()
```

`count()` 调用在幕后执行 `SELECT COUNT(*)`，因此你应始终使用 `count()`，而不是把所有记录加载到 Python 对象中再对结果调用 `len()`（除非你本来就需要把对象加载进内存，那样 `len()` 会更快）。

注意，如果你想要 `QuerySet` 中的条目数量，同时又要从中检索模型实例（例如通过迭代它），那么使用 `len(queryset)` 可能更高效，因为它不会像 `count()` 那样产生额外的数据库查询。

如果查询集已经被完整检索过，`count()` 会使用该长度，而不再执行额外的数据库查询。

#### `in_bulk()`

**in_bulk(*id_list=None*, ***, *field_name='pk'*)**

**ain_bulk(*id_list=None*, ***, *field_name='pk'*)**

*异步版本*：`ain_bulk()`

接收一个字段值列表（`id_list`）以及这些值对应的 `field_name`，返回一个字典，把每个值映射到具有该字段值的对象实例。`in_bulk` 永远不会引发 [`django.core.exceptions.ObjectDoesNotExist`](../../exceptions/index.md#django.core.exceptions.ObjectDoesNotExist) 异常；也就是说，任何不匹配任何实例的 `id_list` 值都会被直接忽略。如果没有提供 `id_list`，则返回查询集中的所有对象。`field_name` 必须是唯一字段或去重字段（如果 [`distinct()`](#django.db.models.query.QuerySet.distinct) 中只指定了一个字段）。`field_name` 默认是主键。

示例：

```pycon
>>> Blog.objects.in_bulk([1])
{1: <Blog: Beatles Blog>}
>>> Blog.objects.in_bulk([1, 2])
{1: <Blog: Beatles Blog>, 2: <Blog: Cheddar Talk>}
>>> Blog.objects.in_bulk([])
{}
>>> Blog.objects.in_bulk()
{1: <Blog: Beatles Blog>, 2: <Blog: Cheddar Talk>, 3: <Blog: Django Weblog>}
>>> Blog.objects.in_bulk(["beatles_blog"], field_name="slug")
{'beatles_blog': <Blog: Beatles Blog>}
>>> Blog.objects.distinct("name").in_bulk(field_name="name")
{'Beatles Blog': <Blog: Beatles Blog>, 'Cheddar Talk': <Blog: Cheddar Talk>, 'Django Weblog': <Blog: Django Weblog>}
```

如果你传给 `in_bulk()` 一个空列表，就会得到一个空字典。

Django 6.1 中的变更：

新增了对 [`values()`](#django.db.models.query.QuerySet.values) 或 [`values_list()`](#django.db.models.query.QuerySet.values_list) 之后链式调用 `in_bulk()` 的支持。

#### `iterator()`

**iterator(*chunk_size=None*)**

**aiterator(*chunk_size=None*)**

*异步版本*：`aiterator()`

对 `QuerySet` 求值（通过执行查询），并返回结果的[迭代器](https://docs.python.org/3/glossary.html#term-iterator)；如果你调用其异步版本 `aiterator`，则返回[异步迭代器](https://docs.python.org/3/glossary.html#term-asynchronous-iterator)。

`QuerySet` 通常会在内部缓存结果，这样重复求值不会产生额外查询。相比之下，`iterator()` 会直接读取结果，不在 `QuerySet` 层面做任何缓存。对于返回大量对象的 `QuerySet`，而你只需要访问一次，这可以带来更好的性能和显著的内存节省。

注意，对已经求值过的 `QuerySet` 使用 `iterator()` 会强制它再次求值，重复执行查询。

只要提供了 `chunk_size`，`iterator()` 就与先前的 `prefetch_related()` 调用兼容。更大的值会让完成预取所需的查询更少，代价是内存使用更多。

在某些数据库上（例如 Oracle、[SQLite](https://www.sqlite.org/limits.html#max_variable_number)），SQL `IN` 子句中的项数上限可能有限制。因此应使用低于此限制的值。（特别是在跨两个或多个关系预取时，`chunk_size` 应当足够小，以使每个预取关系预期的结果数量仍低于该限制。）

只要 QuerySet 不预取任何关联对象，不给 `chunk_size` 提供值时，Django 会使用隐含的默认值 2000。

视数据库后端而定，查询结果要么一次性全部加载，要么使用服务端游标从数据库流式读取。

##### 使用服务端游标

Oracle 和 [PostgreSQL](../../databases/index.md#postgresql-server-side-cursors) 使用服务端游标来流式读取数据库结果，而不把整个结果集加载到内存中。

Oracle 数据库驱动总是使用服务端游标。

使用服务端游标时，`chunk_size` 参数指定在数据库驱动层面缓存的结果数量。抓取更大的数据块会减少数据库驱动与数据库之间的往返次数，但代价是内存。

在 PostgreSQL 上，只有当 [`DISABLE_SERVER_SIDE_CURSORS`](../../settings/index.md#std-setting-DATABASE-DISABLE_SERVER_SIDE_CURSORS) 配置为 `False` 时才会使用服务端游标。如果你使用的是以事务池模式配置的连接池，请阅读[事务池与服务端游标](../../databases/index.md#transaction-pooling-server-side-cursors)。当服务端游标被禁用时，行为与不支持服务端游标的数据库相同。

##### 不使用服务端游标

MySQL 不支持流式读取结果，因此 Python 数据库驱动会把整个结果集加载到内存中。然后数据库适配器使用 [**PEP 249**](https://peps.python.org/pep-0249/) 中定义的 `fetchmany()` 方法把结果集转换为 Python 行对象。

SQLite 可以使用 `fetchmany()` 分批获取结果，但由于 SQLite 不提供连接内各查询之间的隔离，在写入正被迭代的表时要小心。更多信息参见[使用 QuerySet.iterator() 时的隔离](../../databases/index.md#sqlite-isolation)。

`chunk_size` 参数控制 Django 从数据库驱动处获取的批次大小。更大的批次会减少与数据库驱动通信的开销，代价是内存消耗略有增加。

只要 QuerySet 不预取任何关联对象，不给 `chunk_size` 提供值时，Django 会使用隐含的默认值 2000，该值源自 [psycopg 邮件列表上的一个计算](https://www.postgresql.org/message-id/4D2F2C71.8080805%40dndg.it)：

> 假设每行有 10 到 20 列，文本与数值数据混杂，2000 会抓取不到 100KB 的数据，这在传输的行数与提前退出循环时所丢弃的数据之间似乎是个不错的折中。

#### `latest()`

**latest(**fields*)**

**alatest(**fields*)**

*异步版本*：`alatest()`

基于给定字段返回表中最新（latest）的对象。

这个例子按 `pub_date` 字段返回表中最新的 `Entry`：

```python
Entry.objects.latest("pub_date")
```

你也可以基于多个字段选择最新的对象。例如，当两条条目的 `pub_date` 相同时，选出 `expire_date` 最早的 `Entry`：

```python
Entry.objects.latest("pub_date", "-expire_date")
```

`'-expire_date'` 中的负号表示按*降序*排列 `expire_date`。由于 `latest()` 取最后一个结果，因此会选中 `expire_date` 最早的 `Entry`。

如果你的模型的 [Meta](../../../topics/db/models/index.md#meta-options) 指定了 [`get_latest_by`](../options/index.md#django.db.models.Options.get_latest_by)，那么可以省略 `earliest()` 或 `latest()` 的任何参数。默认会使用 [`get_latest_by`](../options/index.md#django.db.models.Options.get_latest_by) 中指定的字段。

与 [`get()`](#django.db.models.query.QuerySet.get) 一样，如果没有符合给定参数的对象，`earliest()` 和 `latest()` 会引发 [`DoesNotExist`](../class/index.md#django.db.models.Model.DoesNotExist)。

注意，`earliest()` 和 `latest()` 的存在纯粹是为了方便和可读性。

> **`earliest()` 和 `latest()` 可能返回日期为空的实例。**
>
> 由于排序被委托给数据库，如果你使用不同的数据库，对允许为空值的字段的排序结果可能不同。例如，PostgreSQL 和 MySQL 把空值当作比非空值更大来排序，而 SQLite 则相反。
>
> 你可能想把空值筛选掉：
>
> ```python
> Entry.objects.filter(pub_date__isnull=False).latest("pub_date")
> ```

#### `earliest()`

**earliest(**fields*)**

**aearliest(**fields*)**

*异步版本*：`aearliest()`

其他方面与 [`latest()`](#django.db.models.query.QuerySet.latest) 相同，只是方向相反。

#### `first()`

**first()**

**afirst()**

*异步版本*：`afirst()`

返回查询集匹配的第一个对象；如果没有匹配的对象，则返回 `None`。如果 `QuerySet` 没有定义排序（并且没有通过不带参数调用 [`order_by()`](#django.db.models.query.QuerySet.order_by) 强制清除排序），那么查询集会按主键自动排序。这会影响聚合结果，如[与 order_by() 的交互](../../../topics/db/aggregation/index.md#aggregation-ordering-interaction)中所述。

示例：

```python
p = Article.objects.order_by("title", "pub_date").first()
```

注意，`first()` 是一个便捷方法，下面这段代码等价于上面的例子：

```python
try:
    p = Article.objects.order_by("title", "pub_date")[0]
except IndexError:
    p = None
```

Django 6.1 中的变更：

当通过不带参数调用 [`order_by()`](#django.db.models.query.QuerySet.order_by) 强制清除排序后，`first()` 和 [`last()`](#django.db.models.query.QuerySet.last) 不再按主键排序。

#### `last()`

**last()**

**alast()**

*异步版本*：`alast()`

工作方式与 [`first()`](#django.db.models.query.QuerySet.first) 类似，但返回查询集中的最后一个对象。

#### `aggregate()`

**aggregate(**args*, ***kwargs*)**

**aaggregate(**args*, ***kwargs*)**

*异步版本*：`aaggregate()`

返回一个字典，包含在 `QuerySet` 上计算出的聚合值（平均值、总和等）。`aggregate()` 的每个参数都指定一个要包含在返回字典中的值。

Django 提供的聚合函数在下面的[聚合函数](#id6)中说明。由于聚合也是[查询表达式](../expressions/index.md)，你可以把聚合与其他聚合或值组合，以创建复杂的聚合。

使用关键字参数指定的聚合会用该关键字作为注解的名称。匿名参数会根据聚合函数的名称和被聚合的模型字段为其生成名称。复杂聚合不能使用匿名参数，必须指定关键字参数作为别名。

例如，当你处理博客条目时，可能想知道有多少位作者贡献过博客条目：

```pycon
>>> from django.db.models import Count
>>> Blog.objects.aggregate(Count("entry__authors"))
{'entry__authors__count': 16}
```

通过使用关键字参数指定聚合函数，你可以控制返回的聚合值的名称：

```pycon
>>> Blog.objects.aggregate(number_of_authors=Count("entry__authors"))
{'number_of_authors': 16}
```

关于聚合的深入讨论，参见[聚合主题指南](../../../topics/db/aggregation/index.md)。

#### `exists()`

**exists()**

**aexists()**

*异步版本*：`aexists()`

如果 [`QuerySet`](#django.db.models.query.QuerySet) 包含任何结果则返回 `True`，否则返回 `False`。它会尝试以最简单、最快的方式执行查询，但它*确实*会执行与普通 [`QuerySet`](#django.db.models.query.QuerySet) 查询几乎相同的查询。

[`exists()`](#django.db.models.query.QuerySet.exists) 适用于查找与 [`QuerySet`](#django.db.models.query.QuerySet) 中是否存在任何对象有关的场景，尤其是在大型 [`QuerySet`](#django.db.models.query.QuerySet) 的上下文中。

要判断查询集是否包含任何条目：

```python
if some_queryset.exists():
    print("There is at least one object in some_queryset")
```

这会比下面这样更快：

```python
if some_queryset:
    print("There is at least one object in some_queryset")
```

……但快不了多少（因此需要大型查询集才能体现出效率收益）。

此外，如果 `some_queryset` 尚未求值，但你知道它迟早会求值，那么使用 `some_queryset.exists()` 总体上会做更多工作（一次查询用于存在性检查，外加一次稍后检索结果的查询），不如使用 `bool(some_queryset)`——后者会检索结果，然后检查是否返回了任何内容。

#### `contains()`

**contains(*obj*)**

**acontains(*obj*)**

*异步版本*：`acontains()`

如果 [`QuerySet`](#django.db.models.query.QuerySet) 包含 `obj` 则返回 `True`，否则返回 `False`。它会尝试以最简单、最快的方式执行查询。

[`contains()`](#django.db.models.query.QuerySet.contains) 适用于检查某个对象是否为 [`QuerySet`](#django.db.models.query.QuerySet) 的成员，尤其是在大型 [`QuerySet`](#django.db.models.query.QuerySet) 的上下文中。

要检查某个查询集是否包含特定条目：

```python
if some_queryset.contains(obj):
    print("Entry contained in queryset")
```

这会比下面这种需要求值并遍历整个查询集的做法更快：

```python
if obj in some_queryset:
    print("Entry contained in queryset")
```

与 [`exists()`](#django.db.models.query.QuerySet.exists) 一样，如果 `some_queryset` 尚未求值，但你知道它迟早会求值，那么使用 `some_queryset.contains(obj)` 会产生一次额外的数据库查询，通常会导致整体性能更慢。

#### `update()`

**update(***kwargs*)**

**aupdate(***kwargs*)**

*异步版本*：`aupdate()`

对指定字段执行 SQL 更新查询，并返回匹配的行数（如果某些行已经是新值，该数可能不等于实际更新的行数）。

例如，要关闭 2010 年发布的所有博客条目的评论功能，可以这样做：

```pycon
>>> Entry.objects.filter(pub_date__year=2010).update(comments_on=False)
```

（这里假设你的 `Entry` 模型有 `pub_date` 和 `comments_on` 字段。）

你可以更新多个字段——数量没有限制。例如，这里我们更新 `comments_on` 和 `headline` 字段：

```pycon
>>> Entry.objects.filter(pub_date__year=2010).update(
...     comments_on=False, headline="This is old"
... )
```

`update()` 方法会立即生效，对它所更新的 [`QuerySet`](#django.db.models.query.QuerySet) 的唯一限制是：它只能更新模型主表中的列，不能更新关联模型上的列。例如，你不能这样做：

```pycon
>>> Entry.objects.update(blog__name="foo")  # Won't work!
```

不过，基于关联字段进行筛选仍然是可行的：

```pycon
>>> Entry.objects.filter(blog__id=1).update(comments_on=True)
```

你不能对已经被切片、或因其他原因无法再筛选的 [`QuerySet`](#django.db.models.query.QuerySet) 调用 `update()`。

`update()` 方法返回受影响的行数：

```pycon
>>> Entry.objects.filter(id=64).update(comments_on=True)
1

>>> Entry.objects.filter(slug="nonexistent-slug").update(comments_on=True)
0

>>> Entry.objects.filter(pub_date__year=2010).update(comments_on=False)
132
```

如果你只是更新一条记录，并且不需要对模型对象做任何处理，最高效的做法是调用 `update()`，而不是把模型对象加载到内存中。例如，不要这样做：

```python
e = Entry.objects.get(id=10)
e.comments_on = False
e.save()
```

……而应这样做：

```python
Entry.objects.filter(id=10).update(comments_on=False)
```

使用 `update()` 还能避免一种竞态条件：在加载对象与调用 `save()` 之间的短暂时间里，数据库中的某些内容可能已经改变。

> **MySQL 不支持自选择更新**
>
> 在 MySQL 上，当基于关联表筛选时，`QuerySet.update()` 可能执行一次 `SELECT` 再执行一次 `UPDATE`，而不是单条 `UPDATE`；如果这些查询之间发生并发更改，就可能引入竞态条件。要确保原子性，请考虑使用事务，或在 MySQL 上避免这类筛选条件。

最后要意识到，`update()` 是在 SQL 层面执行更新，因此该方法[不会调用](../../../topics/db/models/index.md#methods-not-called-on-bulk-operations)模型上的任何 `save()` 方法，也不会发出 [`pre_save`](../../signals/index.md#django.db.models.signals.pre_save) 或 [`post_save`](../../signals/index.md#django.db.models.signals.post_save) 信号（这些信号是调用 [`Model.save()`](../instances/index.md#django.db.models.Model.save) 的结果）。如果你想为带有自定义 [`save()`](../instances/index.md#django.db.models.Model.save) 方法的模型更新一批记录，请遍历它们并调用 [`save()`](../instances/index.md#django.db.models.Model.save)，如下所示：

```python
for e in Entry.objects.filter(pub_date__year=2010):
    e.comments_on = False
    e.save()
```

##### 有序查询集

把 `order_by()` 与 `update()` 链式调用仅在 MariaDB 和 MySQL 上支持，在其他数据库上会被忽略。这适用于按指定顺序更新唯一字段而不产生冲突。例如：

```python
Entry.objects.order_by("-number").update(number=F("number") + 1)
```

> **备注**
>
> 如果 `order_by()` 子句包含注解、继承字段或跨关系的查找，它会被忽略。

#### `delete()`

**delete()**

**adelete()**

*异步版本*：`adelete()`

对 [`QuerySet`](#django.db.models.query.QuerySet) 中的所有行执行 SQL 删除查询，返回被删除的对象数量以及一个按对象类型统计删除数量的字典。如果 Django 是通过 Python 的 [`on_delete`](../fields/index.md#django.db.models.ForeignKey.on_delete) 变体来模拟级联行为，返回值会统计关联模型中的实例。否则，对于诸如 [`DB_CASCADE`](../fields/index.md#django.db.models.DB_CASCADE) 这样的数据库变体，返回值只报告 [`QuerySet`](#django.db.models.query.QuerySet) 所属模型的实例。

`delete()` 会立即生效。你不能对已经被切片、或因其他原因无法再筛选的 [`QuerySet`](#django.db.models.query.QuerySet) 调用 `delete()`。

例如，要删除某个博客中的所有条目：

```pycon
>>> b = Blog.objects.get(pk=1)

# Delete all the entries belonging to this Blog.
>>> Entry.objects.filter(blog=b).delete()
(4, {'blog.Entry': 2, 'blog.Entry_authors': 2})
```

默认情况下，Django 的 [`ForeignKey`](../fields/index.md#django.db.models.ForeignKey) 会模拟 SQL 约束 `ON DELETE CASCADE`——也就是说，任何通过外键指向将被删除对象的对象都会被一并删除。例如：

```pycon
>>> blogs = Blog.objects.all()

# This will delete all Blogs and all of their Entry objects.
>>> blogs.delete()
(5, {'blog.Blog': 1, 'blog.Entry': 2, 'blog.Entry_authors': 2})
```

这种级联行为可以通过 [`ForeignKey`](../fields/index.md#django.db.models.ForeignKey) 的 [`on_delete`](../fields/index.md#django.db.models.ForeignKey.on_delete) 参数自定义。

`delete()` 方法执行批量删除，[不会调用](../../../topics/db/models/index.md#methods-not-called-on-bulk-operations)模型上的任何 `delete()` 方法。不过，它会为所有被删除的对象（包括级联删除）发出 [`pre_delete`](../../signals/index.md#django.db.models.signals.pre_delete) 和 [`post_delete`](../../signals/index.md#django.db.models.signals.post_delete) 信号。使用 `DB_CASCADE` 时不会发送信号。此外，`delete()` 不会返回关于通过 [`on_delete`](../fields/index.md#django.db.models.ForeignKey.on_delete) 参数的数据库变体（`DB_*`），例如 `DB_CASCADE`，而被删除对象的信息。

在以下情况下，Django 删除对象时不需要把它们取回内存：

1. 如果关联字段使用 `DB_*` 选项。
2. 如果没有任何级联，也没有任何删除信号的接收者。

在这些情况下，Django 可能走快速路径，在不取回对象的情况下删除它们，从而显著降低内存占用并减少执行的查询数。

被设置为 [`on_delete`](../fields/index.md#django.db.models.ForeignKey.on_delete) 为 `DO_NOTHING` 的外键不会阻止在删除时走快速路径。

注意，对象删除时所生成的查询属于实现细节，可能发生变化。

Django 6.1 中的变更：

新增了对 `on_delete` 属性 `DB_*` 变体的支持。

#### `as_manager()`

**classmethod as_manager()**

类方法，返回一个带有 `QuerySet` 方法副本的 [`Manager`](../../../topics/db/managers/index.md#django.db.models.Manager) 实例。更多细节参见[用 QuerySet 方法创建管理器](../../../topics/db/managers/index.md#create-manager-with-queryset-methods)。

注意，与本节其他条目不同，它没有异步变体，因为它不执行查询。

#### `explain()`

**explain(*format=None*, ***options*)**

**aexplain(*format=None*, ***options*)**

*异步版本*：`aexplain()`

返回 `QuerySet` 执行计划的字符串，其中详细说明数据库将如何执行查询，包括会用到的任何索引或连接。了解这些细节可能有助于你改善慢查询的性能。

例如，在使用 PostgreSQL 时：

```pycon
>>> print(Blog.objects.filter(title="My Blog").explain())
Seq Scan on blog  (cost=0.00..35.50 rows=10 width=12)
  Filter: (title = 'My Blog'::bpchar)
```

输出在不同数据库之间差异很大。

除 Oracle 之外，所有内置数据库后端都支持 `explain()`，因为在 Oracle 上并不容易实现。

`format` 参数会把输出格式从数据库的默认格式（通常基于文本）改为其他格式。PostgreSQL 支持 `'TEXT'`、`'JSON'`、`'YAML'` 和 `'XML'` 格式。MariaDB 和 MySQL 支持 `'TEXT'`（也称为 `'TRADITIONAL'`）和 `'JSON'` 格式。MySQL 8.0.16+ 还支持改进的 `'TREE'` 格式，它类似于 PostgreSQL 的 `'TEXT'` 输出，并在支持时默认使用。

有些数据库接受可以返回更多查询信息的标志。请把这些标志作为关键字参数传入。例如，在使用 PostgreSQL 时：

```pycon
>>> print(Blog.objects.filter(title="My Blog").explain(verbose=True, analyze=True))
Seq Scan on public.blog  (cost=0.00..35.50 rows=10 width=12) (actual time=0.004..0.004 rows=10 loops=1)
  Output: id, title
  Filter: (blog.title = 'My Blog'::bpchar)
Planning time: 0.064 ms
Execution time: 0.058 ms
```

在某些数据库上，标志可能导致查询被执行，这可能对你的数据库产生不利影响。例如，MariaDB、MySQL 和 PostgreSQL 支持的 `ANALYZE` 标志，如果存在触发器或调用了函数，即使是 `SELECT` 查询也可能导致数据发生改变。

### `Field` 查找

字段查找是你指定 SQL `WHERE` 子句实质内容的方式。它们以关键字参数的形式传给 `QuerySet` 方法 [`filter()`](#django.db.models.query.QuerySet.filter)、[`exclude()`](#django.db.models.query.QuerySet.exclude) 和 [`get()`](#django.db.models.query.QuerySet.get)。

入门介绍参见[模型与数据库查询文档](../../../topics/db/queries/index.md#field-lookups-intro)。

下面列出 Django 的内置查找。也可以为模型字段编写[自定义查找](../../../howto/custom-lookups/index.md)。

为方便起见，当没有提供查找类型时（例如 `Entry.objects.get(id=14)`），查找类型会被假定为 [`exact`](#std-fieldlookup-exact)。

#### `exact`

精确匹配。如果用于比较的值是 `None`，它会被解释为 SQL `NULL`（详情参见 [`isnull`](#std-fieldlookup-isnull)）。[`键与索引查找`](../../../topics/db/queries/index.md#std-fieldlookup-jsonfield.key)是例外：它们把 `None` 解释为 JSON `null`。

示例：

```python
Entry.objects.get(id__exact=14)
Entry.objects.get(id__exact=None)
```

SQL 等价形式：

```sql
SELECT ... WHERE id = 14;
SELECT ... WHERE id IS NULL;
```

> **MySQL 比较**
>
> 在 MySQL 中，数据库表的“排序规则”（collation）设置决定 `exact` 比较是否区分大小写。这是数据库设置，*不是* Django 设置。可以把你的 MySQL 表配置为使用区分大小写的比较，但会涉及一些取舍。更多信息参见[数据库](../../databases/index.md)文档中的[排序规则一节](../../databases/index.md#mysql-collation)。

#### `iexact`

不区分大小写的精确匹配。如果用于比较的值是 `None`，它会被解释为 SQL `NULL`（详情参见 [`isnull`](#std-fieldlookup-isnull)）。

示例：

```python
Blog.objects.get(name__iexact="beatles blog")
Blog.objects.get(name__iexact=None)
```

SQL 等价形式：

```sql
SELECT ... WHERE name ILIKE 'beatles blog';
SELECT ... WHERE name IS NULL;
```

注意第一个查询会匹配 `'Beatles Blog'`、`'beatles blog'`、`'BeAtLes BLoG'` 等。

> **SQLite 用户**
>
> 使用 SQLite 后端和非 ASCII 字符串时，请记住关于字符串比较的[数据库备注](../../databases/index.md#sqlite-string-matching)。SQLite 对非 ASCII 字符串不做不区分大小写的匹配。

#### `contains`

区分大小写的包含测试。

示例：

```python
Entry.objects.get(headline__contains="Lennon")
```

SQL 等价形式：

```sql
SELECT ... WHERE headline LIKE '%Lennon%';
```

（确切的 SQL 语法因每个数据库引擎而异。）

注意这会匹配标题 `'Lennon honored today'`，但不会匹配 `'lennon
honored today'`。

> **SQLite 用户**
>
> SQLite 不支持区分大小写的 `LIKE` 语句；对 SQLite 来说，`contains` 的作用类似于 `icontains`。更多信息参见[数据库备注](../../databases/index.md#sqlite-string-matching)。

#### `icontains`

不区分大小写的包含测试。

示例：

```python
Entry.objects.get(headline__icontains="Lennon")
```

SQL 等价形式：

```sql
SELECT ... WHERE headline ILIKE '%Lennon%';
```

（确切的 SQL 语法因每个数据库引擎而异。）

> **SQLite 用户**
>
> 使用 SQLite 后端和非 ASCII 字符串时，请记住关于字符串比较的[数据库备注](../../databases/index.md#sqlite-string-matching)。

#### `in`

在给定的可迭代对象中；通常是列表、元组或查询集。这不是常见用例，但字符串（作为可迭代对象）也被接受。

示例：

```python
Entry.objects.filter(id__in=[1, 3, 4])
Entry.objects.filter(headline__in="abc")
```

SQL 等价形式：

```sql
SELECT ... WHERE id IN (1, 3, 4);
SELECT ... WHERE headline IN ('a', 'b', 'c');
```

你也可以使用查询集来动态求值一列值，而不是提供字面值列表：

```python
inner_qs = Blog.objects.filter(name__contains="Cheddar")
entries = Entry.objects.filter(blog__in=inner_qs)
```

这个查询集会被求值为子选择语句：

```sql
SELECT ... WHERE blog.id IN (SELECT id FROM ... WHERE NAME LIKE '%Cheddar%')
```

如果你把 `values()` 或 `values_list()` 产生的 `QuerySet` 作为值传给 `__in` 查找，需要确保结果中只提取一个字段。例如，这样可以工作（按博客名称筛选）：

```python
inner_qs = Blog.objects.filter(name__contains="Ch").values("name")
entries = Entry.objects.filter(blog__name__in=inner_qs)
```

下面这个例子会引发异常，因为内层查询试图提取两个字段值，而这里只期望一个：

```python
# Bad code! Will raise a TypeError.
inner_qs = Blog.objects.filter(name__contains="Ch").values("name", "id")
entries = Entry.objects.filter(blog__name__in=inner_qs)
```

> **`NULL` 值与三值逻辑**
>
> 当在 `__in` 查找右侧使用子查询（`QuerySet`）时，如果子查询返回任何 `NULL` 值，由于 SQL 的三值逻辑，可能产生意外结果。
>
> 例如，使用 `exclude(field__in=subquery)` 时，如果子查询返回哪怕一个 `NULL` 值，SQL `NOT IN` 比较对所有行都会求值为 `UNKNOWN`，结果得到一个空查询集。
>
> 要避免这种情况，请把子查询中的 `NULL` 值筛选掉：
>
> ```python
> inner_qs = Blog.objects.filter(name__isnull=False).values("pk")
> entries = Entry.objects.exclude(blog__in=inner_qs)
> ```
>
> 或者，重写查询，使用对 NULL 安全的 [`Exists`](../expressions/index.md#django.db.models.Exists) 子查询。

> **性能考虑**
>
> 使用嵌套查询时要谨慎，并了解数据库服务器的性能特征（如有疑问，请做基准测试！）。某些数据库后端（尤其是 MySQL）对嵌套查询的优化并不好。在这些情况下，更高效的做法是先取出一列值，再把它传给第二个查询。也就是说，执行两次查询而不是一次：
>
> ```python
> values = Blog.objects.filter(name__contains="Cheddar").values_list("pk", flat=True)
> entries = Entry.objects.filter(blog__in=list(values))
> ```
>
> 注意 Blog `QuerySet` 外面的 `list()` 调用，它强制求值第一个查询。如果没有它，就会执行嵌套查询，因为[查询集是惰性的](../../../topics/db/queries/index.md#querysets-are-lazy)。

#### `gt`

大于。

示例：

```python
Entry.objects.filter(id__gt=4)
```

SQL 等价形式：

```sql
SELECT ... WHERE id > 4;
```

#### `gte`

大于或等于。

#### `lt`

小于。

#### `lte`

小于或等于。

#### `startswith`

区分大小写的以……开头。

示例：

```python
Entry.objects.filter(headline__startswith="Lennon")
```

SQL 等价形式：

```sql
SELECT ... WHERE headline LIKE 'Lennon%';
```

（确切的 SQL 语法因每个数据库引擎而异。）

SQLite 不支持区分大小写的 `LIKE` 语句；对 SQLite 来说，`startswith` 的作用类似于 `istartswith`。

#### `istartswith`

不区分大小写的以……开头。

示例：

```python
Entry.objects.filter(headline__istartswith="Lennon")
```

SQL 等价形式：

```sql
SELECT ... WHERE headline ILIKE 'Lennon%';
```

（确切的 SQL 语法因每个数据库引擎而异。）

> **SQLite 用户**
>
> 使用 SQLite 后端和非 ASCII 字符串时，请记住关于字符串比较的[数据库备注](../../databases/index.md#sqlite-string-matching)。

#### `endswith`

区分大小写的以……结尾。

示例：

```python
Entry.objects.filter(headline__endswith="Lennon")
```

SQL 等价形式：

```sql
SELECT ... WHERE headline LIKE '%Lennon';
```

（确切的 SQL 语法因每个数据库引擎而异。）

> **SQLite 用户**
>
> SQLite 不支持区分大小写的 `LIKE` 语句；对 SQLite 来说，`endswith` 的作用类似于 `iendswith`。更多内容参见[数据库备注](../../databases/index.md#sqlite-string-matching)文档。

#### `iendswith`

不区分大小写的以……结尾。

示例：

```python
Entry.objects.filter(headline__iendswith="Lennon")
```

SQL 等价形式：

```sql
SELECT ... WHERE headline ILIKE '%Lennon';
```

（确切的 SQL 语法因每个数据库引擎而异。）

> **SQLite 用户**
>
> 使用 SQLite 后端和非 ASCII 字符串时，请记住关于字符串比较的[数据库备注](../../databases/index.md#sqlite-string-matching)。

#### `range`

范围测试（包含两端）。

示例：

```python
import datetime

start_date = datetime.date(2005, 1, 1)
end_date = datetime.date(2005, 3, 31)
Entry.objects.filter(pub_date__range=(start_date, end_date))
```

SQL 等价形式：

```sql
SELECT ... WHERE pub_date BETWEEN '2005-01-01' and '2005-03-31';
```

凡是在 SQL 中可以使用 `BETWEEN` 的地方，你都可以使用 `range`——用于日期、数字甚至字符。

> **警告**
>
> 用日期筛选 `DateTimeField` 不会包含最后一天的条目，因为边界被解释为“给定日期凌晨 0 点”。如果 `pub_date` 是 `DateTimeField`，上面的表达式会被转换为这样的 SQL：
>
> ```sql
> SELECT ... WHERE pub_date BETWEEN '2005-01-01 00:00:00' and '2005-03-31 00:00:00';
> ```
>
> 一般来说，你不能混用日期和日期时间。

#### `date`

对于日期时间字段，把值转换为日期。允许链式追加其他字段查找。接受一个日期值。

示例：

```python
Entry.objects.filter(pub_date__date=datetime.date(2005, 1, 1))
Entry.objects.filter(pub_date__date__gt=datetime.date(2005, 1, 1))
```

（这里没有包含等价的 SQL 代码片段，因为相关查询的实现因不同数据库引擎而异。）

当 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True` 时，字段会在筛选之前被转换到当前时区。这需要[数据库中的时区定义](#database-time-zone-definitions)。

#### `year`

对于日期和日期时间字段，精确匹配年份。允许链式追加其他字段查找。接受整数年份。

示例：

```python
Entry.objects.filter(pub_date__year=2005)
Entry.objects.filter(pub_date__year__gte=2005)
```

SQL 等价形式：

```sql
SELECT ... WHERE pub_date BETWEEN '2005-01-01' AND '2005-12-31';
SELECT ... WHERE pub_date >= '2005-01-01';
```

（确切的 SQL 语法因每个数据库引擎而异。）

当 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True` 时，日期时间字段会在筛选之前被转换到当前时区。这需要[数据库中的时区定义](#database-time-zone-definitions)。

#### `iso_year`

对于日期和日期时间字段，精确匹配 ISO 8601 周编号年份。允许链式追加其他字段查找。接受整数年份。

示例：

```python
Entry.objects.filter(pub_date__iso_year=2005)
Entry.objects.filter(pub_date__iso_year__gte=2005)
```

（确切的 SQL 语法因每个数据库引擎而异。）

当 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True` 时，日期时间字段会在筛选之前被转换到当前时区。这需要[数据库中的时区定义](#database-time-zone-definitions)。

#### `month`

对于日期和日期时间字段，精确匹配月份。允许链式追加其他字段查找。接受 1（一月）到 12（十二月）的整数。

示例：

```python
Entry.objects.filter(pub_date__month=12)
Entry.objects.filter(pub_date__month__gte=6)
```

SQL 等价形式：

```sql
SELECT ... WHERE EXTRACT('month' FROM pub_date) = '12';
SELECT ... WHERE EXTRACT('month' FROM pub_date) >= '6';
```

（确切的 SQL 语法因每个数据库引擎而异。）

当 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True` 时，日期时间字段会在筛选之前被转换到当前时区。这需要[数据库中的时区定义](#database-time-zone-definitions)。

#### `day`

对于日期和日期时间字段，精确匹配日期中的天。允许链式追加其他字段查找。接受整数天数。

示例：

```python
Entry.objects.filter(pub_date__day=3)
Entry.objects.filter(pub_date__day__gte=3)
```

SQL 等价形式：

```sql
SELECT ... WHERE EXTRACT('day' FROM pub_date) = '3';
SELECT ... WHERE EXTRACT('day' FROM pub_date) >= '3';
```

（确切的 SQL 语法因每个数据库引擎而异。）

注意这会匹配 pub_date 处于当月第三天的任何记录，例如 1 月 3 日、7 月 3 日等。

当 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True` 时，日期时间字段会在筛选之前被转换到当前时区。这需要[数据库中的时区定义](#database-time-zone-definitions)。

#### `week`

对于日期和日期时间字段，返回按 [ISO-8601](https://en.wikipedia.org/wiki/ISO-8601) 计算的周数（1 到 52 或 53），即每周从星期一开始，第一周包含该年的第一个星期四。

示例：

```python
Entry.objects.filter(pub_date__week=52)
Entry.objects.filter(pub_date__week__gte=32, pub_date__week__lte=38)
```

（这里没有包含等价的 SQL 代码片段，因为相关查询的实现因不同数据库引擎而异。）

当 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True` 时，日期时间字段会在筛选之前被转换到当前时区。这需要[数据库中的时区定义](#database-time-zone-definitions)。

#### `week_day`

对于日期和日期时间字段，匹配“星期几”。允许链式追加其他字段查找。

接受一个整数值，表示从 1（星期日）到 7（星期六）的星期几。

示例：

```python
Entry.objects.filter(pub_date__week_day=2)
Entry.objects.filter(pub_date__week_day__gte=2)
```

（这里没有包含等价的 SQL 代码片段，因为相关查询的实现因不同数据库引擎而异。）

注意这会匹配 `pub_date` 落在星期一的任何记录（一周的第 2 天），无论它出现在哪个月或哪一年。星期几的索引中，第 1 天是星期日，第 7 天是星期六。

当 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True` 时，日期时间字段会在筛选之前被转换到当前时区。这需要[数据库中的时区定义](#database-time-zone-definitions)。

#### `iso_week_day`

对于日期和日期时间字段，精确匹配 ISO 8601 的星期几。允许链式追加其他字段查找。

接受一个整数值，表示从 1（星期一）到 7（星期日）的星期几。

示例：

```python
Entry.objects.filter(pub_date__iso_week_day=1)
Entry.objects.filter(pub_date__iso_week_day__gte=1)
```

（这里没有包含等价的 SQL 代码片段，因为相关查询的实现因不同数据库引擎而异。）

注意这会匹配 `pub_date` 落在星期一的任何记录（一周的第 1 天），无论它出现在哪个月或哪一年。星期几的索引中，第 1 天是星期一，第 7 天是星期日。

当 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True` 时，日期时间字段会在筛选之前被转换到当前时区。这需要[数据库中的时区定义](#database-time-zone-definitions)。

#### `quarter`

对于日期和日期时间字段，匹配“季度”。允许链式追加其他字段查找。接受 1 到 4 之间的整数值，表示一年中的季度。

检索第二季度（4 月 1 日到 6 月 30 日）条目的示例：

```python
Entry.objects.filter(pub_date__quarter=2)
```

（这里没有包含等价的 SQL 代码片段，因为相关查询的实现因不同数据库引擎而异。）

当 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True` 时，日期时间字段会在筛选之前被转换到当前时区。这需要[数据库中的时区定义](#database-time-zone-definitions)。

#### `time`

对于日期时间字段，把值转换为时间。允许链式追加其他字段查找。接受一个 [`datetime.time`](https://docs.python.org/3/library/datetime.html#datetime.time) 值。

示例：

```python
Entry.objects.filter(pub_date__time=datetime.time(14, 30))
Entry.objects.filter(pub_date__time__range=(datetime.time(8), datetime.time(17)))
```

（这里没有包含等价的 SQL 代码片段，因为相关查询的实现因不同数据库引擎而异。）

当 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True` 时，字段会在筛选之前被转换到当前时区。这需要[数据库中的时区定义](#database-time-zone-definitions)。

#### `hour`

对于日期时间和时间字段，精确匹配小时。允许链式追加其他字段查找。接受 0 到 23 之间的整数。

示例：

```python
Event.objects.filter(timestamp__hour=23)
Event.objects.filter(time__hour=5)
Event.objects.filter(timestamp__hour__gte=12)
```

SQL 等价形式：

```sql
SELECT ... WHERE EXTRACT('hour' FROM timestamp) = '23';
SELECT ... WHERE EXTRACT('hour' FROM time) = '5';
SELECT ... WHERE EXTRACT('hour' FROM timestamp) >= '12';
```

（确切的 SQL 语法因每个数据库引擎而异。）

当 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True` 时，日期时间字段会在筛选之前被转换到当前时区。这需要[数据库中的时区定义](#database-time-zone-definitions)。

#### `minute`

对于日期时间和时间字段，精确匹配分钟。允许链式追加其他字段查找。接受 0 到 59 之间的整数。

示例：

```python
Event.objects.filter(timestamp__minute=29)
Event.objects.filter(time__minute=46)
Event.objects.filter(timestamp__minute__gte=29)
```

SQL 等价形式：

```sql
SELECT ... WHERE EXTRACT('minute' FROM timestamp) = '29';
SELECT ... WHERE EXTRACT('minute' FROM time) = '46';
SELECT ... WHERE EXTRACT('minute' FROM timestamp) >= '29';
```

（确切的 SQL 语法因每个数据库引擎而异。）

当 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True` 时，日期时间字段会在筛选之前被转换到当前时区。这需要[数据库中的时区定义](#database-time-zone-definitions)。

#### `second`

对于日期时间和时间字段，精确匹配秒。允许链式追加其他字段查找。接受 0 到 59 之间的整数。

示例：

```python
Event.objects.filter(timestamp__second=31)
Event.objects.filter(time__second=2)
Event.objects.filter(timestamp__second__gte=31)
```

SQL 等价形式：

```sql
SELECT ... WHERE EXTRACT('second' FROM timestamp) = '31';
SELECT ... WHERE EXTRACT('second' FROM time) = '2';
SELECT ... WHERE EXTRACT('second' FROM timestamp) >= '31';
```

（确切的 SQL 语法因每个数据库引擎而异。）

当 [`USE_TZ`](../../settings/index.md#std-setting-USE_TZ) 为 `True` 时，日期时间字段会在筛选之前被转换到当前时区。这需要[数据库中的时区定义](#database-time-zone-definitions)。

#### `isnull`

接受 `True` 或 `False`，分别对应 SQL 查询 `IS NULL` 和 `IS NOT NULL`。

示例：

```python
Entry.objects.filter(pub_date__isnull=True)
```

SQL 等价形式：

```sql
SELECT ... WHERE pub_date IS NULL;
```

#### `regex`

区分大小写的正则表达式匹配。

正则表达式语法是所用数据库后端的语法。在 SQLite 的情况下，它没有内置的正则表达式支持，该特性由（Python）用户自定义的 REGEXP 函数提供，因此正则表达式语法是 Python `re` 模块的语法。

示例：

```python
Entry.objects.get(title__regex=r"^(An?|The) +")
```

SQL 等价形式：

```sql
SELECT ... WHERE title REGEXP BINARY '^(An?|The) +'; -- MySQL

SELECT ... WHERE REGEXP_LIKE(title, '^(An?|The) +', 'c'); -- Oracle

SELECT ... WHERE title ~ '^(An?|The) +'; -- PostgreSQL

SELECT ... WHERE title REGEXP '^(An?|The) +'; -- SQLite
```

建议使用原始字符串（例如用 `r'foo'` 而不是 `'foo'`）来传入正则表达式语法。

#### `iregex`

不区分大小写的正则表达式匹配。

示例：

```python
Entry.objects.get(title__iregex=r"^(an?|the) +")
```

SQL 等价形式：

```sql
SELECT ... WHERE title REGEXP '^(an?|the) +'; -- MySQL

SELECT ... WHERE REGEXP_LIKE(title, '^(an?|the) +', 'i'); -- Oracle

SELECT ... WHERE title ~* '^(an?|the) +'; -- PostgreSQL

SELECT ... WHERE title REGEXP '(?i)^(an?|the) +'; -- SQLite
```

### 聚合函数

Django 在 `django.db.models` 模块中提供以下聚合函数。关于如何使用这些聚合函数的细节，参见[聚合主题指南](../../../topics/db/aggregation/index.md)。要了解如何创建你自己的聚合，参见 [`Aggregate`](../expressions/index.md#django.db.models.Aggregate) 文档。

> **警告**
>
> SQLite 无法开箱即用地处理日期/时间字段上的聚合。这是因为 SQLite 中没有原生的日期/时间字段，而 Django 目前使用文本字段来模拟这些特性。在 SQLite 中尝试对日期/时间字段使用聚合会引发 `NotSupportedError`。

> **空查询集或空分组**
>
> 聚合函数与空 `QuerySet` 或空分组一起使用时返回 `None`。例如，如果 `QuerySet` 不包含任何条目，或者对于非空 `QuerySet` 中的任何空分组，`Sum` 聚合函数会返回 `None` 而不是 `0`。若要改为返回其他值，请定义 `default` 参数。`Count` 是此行为的例外；如果 `QuerySet` 为空，它会返回 `0`，因为 `Count` 不支持 `default` 参数。

所有聚合都有以下共同参数：

#### `expressions`

引用模型上字段、字段变换或[查询表达式](../expressions/index.md)的字符串。

#### `output_field`

一个可选参数，表示返回值的[模型字段](../fields/index.md)。

> **备注**
>
> 在组合多个字段类型时，只有当所有字段都是同一类型时，Django 才能确定 `output_field`。否则，你必须自己提供 `output_field`。

#### `filter`

一个可选的 [Q 对象](#q-objects)，用于筛选被聚合的行。

示例用法参见[条件聚合](../conditional-expressions/index.md#conditional-aggregation)和[对注解进行筛选](../../../topics/db/aggregation/index.md#filtering-on-annotations)。

#### `default`

一个可选参数，允许指定当查询集（或分组）不包含任何条目时使用的默认值。

#### `**extra`

关键字参数，可以为聚合生成的 SQL 提供额外的上下文。

#### `AnyValue`

Django 6.0 中新增。

**class AnyValue(*expression*, *output_field=None*, *filter=None*, *default=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/aggregates.py#L226)**

从非空输入值中返回任意一个值。

- 默认别名：`<field>__anyvalue`
- 返回类型：与输入字段相同；如果提供了 `output_field`，则与其相同。如果查询集或分组为空，则返回 `default`。

用法示例：

```pycon
>>> # Get average rating for each year along with a sample headline
>>> # from that year.
>>> from django.db.models import AnyValue, Avg, F, Q
>>> sample_headline = AnyValue("headline")
>>> Entry.objects.values(
...     pub_year=F("pub_date__year"),
... ).annotate(
...     avg_rating=Avg("rating"),
...     sample_headline=sample_headline,
... )

>>> # Get a sample headline from each year with rating greater than 4.5.
>>> sample_headline = AnyValue(
...     "headline",
...     filter=Q(rating__gt=4.5),
... )
>>> Entry.objects.values(
...     pub_year=F("pub_date__year"),
... ).annotate(
...     avg_rating=Avg("rating"),
...     sample_headline=sample_headline,
... )
```

在 SQLite、MySQL、Oracle 和 PostgreSQL 16+ 上受支持。

> **启用了 `ONLY_FULL_GROUP_BY` 的 MySQL**
>
> 当 MySQL 上启用 `ONLY_FULL_GROUP_BY` SQL 模式时，如果某个聚合混合了聚合函数和非聚合函数，可能有必要使用 `AnyValue`。当数据库无法确定某个非聚合函数在功能上依赖于 [group by](https://dev.mysql.com/doc/refman/8.4/en/group-by-handling.html) 子句中的列时，使用 `AnyValue` 可以让该非聚合函数在 select 列表中被引用。更多细节参见[聚合文档](../../../topics/db/aggregation/index.md#aggregation-mysql-only-full-group-by)。

#### `Avg`

**class Avg(*expression*, *output_field=None*, *distinct=False*, *filter=None*, *default=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/aggregates.py#L240)**

返回给定表达式的平均值，除非你指定了不同的 `output_field`，否则该表达式必须是数值。

- 默认别名：`<field>__avg`
- 返回类型：如果输入是 `int` 则为 `float`，否则与输入字段相同；如果提供了 `output_field`，则与其相同。如果查询集或分组为空，则返回 `default`。

**distinct**

可选。如果 `distinct=True`，`Avg` 返回唯一值的平均值。这在 SQL 中等价于 `AVG(DISTINCT <field>)`。默认值为 `False`。

#### `BitAnd`

**class BitAnd(*expression*, *filter=None*, *default=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/aggregates.py#L280)**

Django 6.1 中新增。

返回所有非空输入值按位 `AND` 的结果（`int`）；如果所有值都为空，则返回 `default`。

MariaDB、MySQL 和 Oracle 不支持 `default` 参数。

#### `BitOr`

**class BitOr(*expression*, *filter=None*, *default=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/aggregates.py#L285)**

Django 6.1 中新增。

返回所有非空输入值按位 `OR` 的结果（`int`）；如果所有值都为空，则返回 `default`。

MariaDB、MySQL 和 Oracle 不支持 `default` 参数。

#### `BitXor`

**class BitXor(*expression*, *filter=None*, *default=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/aggregates.py#L290)**

Django 6.1 中新增。

返回所有非空输入值按位 `XOR` 的结果（`int`）；如果所有值都为空，则返回 `default`。

MariaDB、MySQL 和 Oracle 不支持 `default` 参数。

#### `Count`

**class Count(*expression*, *distinct=False*, *filter=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/aggregates.py#L295)**

返回通过所提供表达式关联的对象数量。`Count('*')` 等价于 SQL 中的 `COUNT(*)` 表达式。

- 默认别名：`<field>__count`
- 返回类型：`int`

**distinct**

可选。如果 `distinct=True`，计数只会包含唯一的实例。这在 SQL 中等价于 `COUNT(DISTINCT <field>)`。默认值为 `False`。

> **备注**
>
> 不支持 `default` 参数。

#### `Max`

**class Max(*expression*, *output_field=None*, *filter=None*, *default=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/aggregates.py#L328)**

返回给定表达式的最大值。

- 默认别名：`<field>__max`
- 返回类型：与输入字段相同；如果提供了 `output_field`，则与其相同。如果查询集或分组为空，则返回 `default`。

#### `Min`

**class Min(*expression*, *output_field=None*, *filter=None*, *default=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/aggregates.py#L334)**

返回给定表达式的最小值。

- 默认别名：`<field>__min`
- 返回类型：与输入字段相同；如果提供了 `output_field`，则与其相同。如果查询集或分组为空，则返回 `default`。

#### `StdDev`

**class StdDev(*expression*, *output_field=None*, *sample=False*, *filter=None*, *default=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/aggregates.py#L340)**

返回所提供表达式中数据的标准差。

- 默认别名：`<field>__stddev`
- 返回类型：如果输入是 `int` 则为 `float`，否则与输入字段相同；如果提供了 `output_field`，则与其相同。如果查询集或分组为空，则返回 `default`。

**sample**

可选。默认情况下，`StdDev` 返回总体标准差。不过，如果 `sample=True`，返回值将是样本标准差。

#### `Sum`

**class Sum(*expression*, *output_field=None*, *distinct=False*, *filter=None*, *default=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/aggregates.py#L452)**

计算给定表达式所有值的总和。

- 默认别名：`<field>__sum`
- 返回类型：与输入字段相同；如果提供了 `output_field`，则与其相同。如果查询集或分组为空，则返回 `default`。

**distinct**

可选。如果 `distinct=True`，`Sum` 返回唯一值的总和。这在 SQL 中等价于 `SUM(DISTINCT <field>)`。默认值为 `False`。

#### `Variance`

**class Variance(*expression*, *output_field=None*, *sample=False*, *filter=None*, *default=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/aggregates.py#L459)**

返回所提供表达式中数据的方差。

- 默认别名：`<field>__variance`
- 返回类型：如果输入是 `int` 则为 `float`，否则与输入字段相同；如果提供了 `output_field`，则与其相同。如果查询集或分组为空，则返回 `default`。

**sample**

可选。默认情况下，`Variance` 返回总体方差。不过，如果 `sample=True`，返回值将是样本方差。

#### `StringAgg`

Django 6.0 中新增。

**class StringAgg(*expression*, *delimiter*, *output_field=None*, *distinct=False*, *filter=None*, *order_by=None*, *default=None*, ***extra*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/aggregates.py#L371)**

返回把输入值拼接成的字符串，各值之间用 `delimiter` 字符串分隔；如果没有值，则返回 `default`。

- 默认别名：`<field>__stringagg`
- 返回类型：`string`；如果提供了 `output_field`，则与其相同。如果查询集或分组为空，则返回 `default`。

**delimiter**

一个 `Value` 或表达式，表示用于分隔各个值的字符串。例如 `Value(",")`。（在 SQLite 上，字面分隔符 `Value(",")` 是与 `distinct=True` 兼容的唯一分隔符。）

Django 6.1 中的变更：

新增了在 SQLite 上把 `distinct=True` 与 `Value(",")` 分隔符一起使用的支持。

## 与查询相关的工具

本节为其他地方没有说明的与查询相关的工具提供参考资料。

### `Q()` 对象

**class Q[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/query_utils.py#L41)**

`Q()` 对象表示一个可在数据库相关操作中使用的 SQL 条件。这类似于 [`F()`](../expressions/index.md#django.db.models.F) 对象表示模型字段或注解的值。它们使定义和复用条件成为可能。这些条件可以使用 `~`（`NOT`）运算符取反，并使用 `|`（`OR`）、`&`（`AND`）和 `^`（`XOR`）等运算符组合。参见[用 Q 对象进行复杂查找](../../../topics/db/queries/index.md#complex-lookups-with-q)。

### `Prefetch()` 对象

**class Prefetch(*lookup*, *queryset=None*, *to_attr=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/query.py#L2570)**

`Prefetch()` 对象可用于控制 [`prefetch_related()`](#django.db.models.query.QuerySet.prefetch_related) 的操作。

`lookup` 参数描述要遵循的关联，其工作方式与传给 [`prefetch_related()`](#django.db.models.query.QuerySet.prefetch_related) 的基于字符串的查找相同。例如：

```pycon
>>> from django.db.models import Prefetch
>>> Question.objects.prefetch_related(Prefetch("choice_set")).get().choice_set.all()
<QuerySet [<Choice: Not much>, <Choice: The sky>, <Choice: Just hacking again>]>
# This will only execute two queries regardless of the number of Question
# and Choice objects.
>>> Question.objects.prefetch_related(Prefetch("choice_set"))
<QuerySet [<Question: What's up?>]>
```

`queryset` 参数为给定的查找提供一个基础 `QuerySet`。这有助于进一步筛选预取操作，或从预取的关联中调用 [`select_related()`](#django.db.models.query.QuerySet.select_related)，从而进一步减少查询次数：

```pycon
>>> voted_choices = Choice.objects.filter(votes__gt=0)
>>> voted_choices
<QuerySet [<Choice: The sky>]>
>>> prefetch = Prefetch("choice_set", queryset=voted_choices)
>>> Question.objects.prefetch_related(prefetch).get().choice_set.all()
<QuerySet [<Choice: The sky>]>
```

`to_attr` 参数把预取操作的结果设置为自定义属性：

```pycon
>>> prefetch = Prefetch("choice_set", queryset=voted_choices, to_attr="voted_choices")
>>> Question.objects.prefetch_related(prefetch).get().voted_choices
[<Choice: The sky>]
>>> Question.objects.prefetch_related(prefetch).get().choice_set.all()
<QuerySet [<Choice: Not much>, <Choice: The sky>, <Choice: Just hacking again>]>
```

> **备注**
>
> 使用 `to_attr` 时，预取的结果会存储在列表中。相比把缓存结果存储在 `QuerySet` 实例中的传统 `prefetch_related` 调用，这可以带来显著的速度提升。

### `prefetch_related_objects()`

**prefetch_related_objects(*model_instances*, **related_lookups*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/query.py#L2646)**

**aprefetch_related_objects(*model_instances*, **related_lookups*)**

*异步版本*：`aprefetch_related_objects()`

在模型实例的可迭代对象上预取给定的查找。这在接收到的是模型实例列表而不是 `QuerySet` 的代码中很有用；例如，从缓存中获取模型或手动实例化它们时。

传入一个模型实例的可迭代对象（必须全部属于同一个类，并且能够被多次迭代）以及你想要预取的查找或 [`Prefetch`](#django.db.models.Prefetch) 对象。例如：

```pycon
>>> from django.db.models import prefetch_related_objects
>>> restaurants = fetch_top_restaurants_from_cache()  # A list of Restaurants
>>> prefetch_related_objects(restaurants, "pizzas__toppings")
```

在多数据库环境下使用 `prefetch_related_objects` 时，预取查询会使用与模型实例关联的数据库。这可以通过在关联查找中使用自定义查询集来覆盖。

### `FilteredRelation()` 对象

**class FilteredRelation(*relation_name*, ***, *condition=Q()*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/models/query_utils.py#L520)**

**relation_name**

你想要在其上筛选关联的字段的名称。

**condition**

一个用于控制筛选的 [Q 对象](#q-objects)。

`FilteredRelation` 与 [`annotate()`](#django.db.models.query.QuerySet.annotate) 一起使用，在执行 `JOIN` 时创建 `ON` 子句。它作用的不是默认的关系，而是注解名称（下面示例中的 `pizzas_vegetarian`）。

例如，要找出有名称中包含 `'mozzarella'` 的素食披萨的餐馆：

```pycon
>>> from django.db.models import FilteredRelation, Q
>>> Restaurant.objects.annotate(
...     pizzas_vegetarian=FilteredRelation(
...         "pizzas",
...         condition=Q(pizzas__vegetarian=True),
...     ),
... ).filter(pizzas_vegetarian__name__icontains="mozzarella")
```

如果披萨数量很多，这个查询集的性能会优于：

```pycon
>>> Restaurant.objects.filter(
...     pizzas__vegetarian=True,
...     pizzas__name__icontains="mozzarella",
... )
```

因为第一个查询集在 `WHERE` 子句中的筛选只会作用于素食披萨。

`FilteredRelation` 不支持：

- [`QuerySet.only()`](#django.db.models.query.QuerySet.only) 和 [`prefetch_related()`](#django.db.models.query.QuerySet.prefetch_related)。
- 从父模型继承的 [`GenericForeignKey`](../../contrib/contenttypes/index.md#django.contrib.contenttypes.fields.GenericForeignKey)。
