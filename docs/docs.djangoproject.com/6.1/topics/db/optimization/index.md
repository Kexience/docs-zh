---
source_url: https://docs.djangoproject.com/en/6.1/topics/db/optimization/
source_hash: sha256:c7d684da15fd272138f7a183561720873200ee28000b002a011b9f1ecbab3dd4
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 数据库访问优化

Django 的数据库层提供了多种方式，帮助开发者最大限度地利用数据库。本文档汇集了相关文档的链接，并补充了各种技巧，它们按若干标题组织，勾勒出尝试优化数据库使用时应采取的步骤。

## 先做性能剖析

作为通用的编程实践，这一点无需多言。弄清[你在执行哪些查询，以及它们让你付出了什么代价](https://docs.djangoproject.com/en/6.1/faq/models/#faq-see-raw-sql-queries)。使用 [`QuerySet.explain()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.explain) 了解特定的 `QuerySet` 在数据库中是如何执行的。你可能还想使用 [django-debug-toolbar](https://pypi.org/project/django-debug-toolbar/) 之类的外部项目，或者直接监控数据库的工具。

请记住，根据你的需求，你可能是在为速度或内存、或两者同时做优化。有时为其中一个优化会损害另一个，但有时它们会互相帮助。此外，数据库进程所做的工作，与你 Python 进程中完成同样多的工作相比，代价（对你而言）未必相同。你的优先级是什么、平衡点在哪里，都由你决定；并且需要根据情况对所有这些进行剖析，因为这取决于你的应用和服务器。

对于下文的一切，请记住在每次改动之后都做剖析，以确保该改动确实有益，并且在你的代码可读性下降的代价下收益足够大。下面**所有**建议都有一个前提：在你的具体情况下，一般原则可能并不适用，甚至可能正好相反。

## 使用标准的数据库优化技术

……包括：

- [索引](https://en.wikipedia.org/wiki/Database_index)。这是第一优先事项，*前提是*你已经通过剖析确定应该添加哪些索引。使用 [`Meta.indexes`](https://docs.djangoproject.com/en/6.1/ref/models/options/#django.db.models.Options.indexes) 或 [`Field.db_index`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.db_index) 从 Django 添加它们。考虑为你频繁使用 [`filter()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.filter)、[`exclude()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.exclude)、[`order_by()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.order_by) 等查询的字段添加索引，因为索引有助于加快查找。注意，确定最佳索引是一个复杂的、依赖数据库的话题，取决于你的具体应用。维护索引的开销可能超过查询速度上的任何收益。

- 恰当使用字段类型。

我们将假定你已经完成了上面列出的事情。本文档的其余部分聚焦于如何以不做多余工作的方式使用 Django。本文档也没有涉及适用于所有昂贵操作的其他优化技术，例如[通用缓存](../../cache/index.md)。

## 理解 `QuerySet`

理解 [QuerySet](https://docs.djangoproject.com/en/6.1/ref/models/querysets/) 对于用简单的代码获得良好性能至关重要。特别是：

### 理解 `QuerySet` 的求值

为避免性能问题，理解以下几点很重要：

- [QuerySet 是惰性的](../queries/index.md#querysets-are-lazy)。
- [它们何时被求值](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#when-querysets-are-evaluated)。
- [数据如何保存在内存中](../queries/index.md#caching-and-querysets)。

### 理解缓存属性

除了对整个 `QuerySet` 的缓存之外，ORM 对象上属性的结果也会被缓存。一般来说，不可调用的属性会被缓存。例如，假设使用[示例博客模型](../aggregation/index.md#queryset-model-example)：

```pycon
>>> entry = Entry.objects.get(id=1)
>>> entry.blog  # Blog object is retrieved at this point
>>> entry.blog  # cached version, no DB access
```

但一般来说，可调用属性每次都会导致数据库查询：

```pycon
>>> entry = Entry.objects.get(id=1)
>>> entry.authors.all()  # query performed
>>> entry.authors.all()  # query performed again
```

阅读模板代码时要小心 —— 模板系统不允许使用圆括号，但会自动调用可调用对象，从而隐藏上述区别。

当心你自己的自定义属性 —— 需要时是否实现缓存由你决定，例如使用 [`cached_property`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.functional.cached_property) 装饰器。

### 使用 `with` 模板标签

要利用 `QuerySet` 的缓存行为，你可能需要使用 [`with`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-with) 模板标签。

### 使用 `iterator()`

当你有很多对象时，`QuerySet` 的缓存行为可能导致占用大量内存。在这种情况下，[`iterator()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.iterator) 可能会有帮助。

### 使用 `explain()`

[`QuerySet.explain()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.explain) 为你提供数据库如何执行查询的详细信息，包括所使用的索引和连接。这些细节可能帮助你找出可以改写得更高效的查询，或识别出可为提升性能而添加的索引。

## 在数据库中而不是在 Python 中做数据库工作

例如：

- 在最基本的层面上，使用[过滤和排除](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#queryset-api)在数据库中完成过滤。
- 使用 [F() 表达式](https://docs.djangoproject.com/en/6.1/ref/models/expressions/#f-expressions)基于同一模型内的其他字段进行过滤。
- 使用[在数据库中进行聚合的 annotate](../aggregation/index.md)。

如果这些还不足以生成你需要的 SQL：

### 使用 `RawSQL`

一种可移植性较差但更强大的方法是 [`RawSQL`](https://docs.djangoproject.com/en/6.1/ref/models/expressions/#django.db.models.expressions.RawSQL) 表达式，它允许把一些 SQL 显式添加到查询中。如果这仍然不够强大：

### 使用原始 SQL

编写你自己的[自定义 SQL 来获取数据或填充模型](../sql/index.md)。使用 `django.db.connection.queries` 弄清 Django 为你写了什么，并从那里开始。

## 使用唯一且带索引的列来获取单个对象

使用 [`get()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.get) 获取单个对象时，使用带 [`unique`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.unique) 或 [`db_index`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.db_index) 的列有两个理由。第一，由于底层的数据库索引，查询会更快。此外，如果有多个对象匹配查找，查询可能运行得慢得多；列上的唯一约束保证这永远不会发生。

因此，使用[示例博客模型](../aggregation/index.md#queryset-model-example)时：

```pycon
>>> entry = Entry.objects.get(id=10)
```

会比下面这样更快：

```pycon
>>> entry = Entry.objects.get(headline="News Item Title")
```

因为 `id` 被数据库索引，并被保证唯一。

做下面这样则可能相当慢：

```pycon
>>> entry = Entry.objects.get(headline__startswith="News")
```

首先，`headline` 没有索引，这会让底层数据库的获取更慢。

其次，该查找可能返回多个结果。即使 Django 在使用 [`get()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.get) 时施加了 21 个对象的限制，数据库仍可能需要扫描所有内容来求值一个非唯一条件。事先缩小查询范围更高效。

## 高效地获取关联对象

一般来说，为获取同一份“数据集合”的不同部分而多次访问数据库，不如用一次查询全部获取。如果你的查询在循环中执行，因而在只需要一次查询的情况下最终可能执行许多次数据库查询，这一点尤为重要。下面是一些为提升效率而合并查询的技术。

### 使用 `FETCH_PEERS` 获取模式

使用 [`FETCH_PEERS`](../fetch-modes/index.md#django.db.models.FETCH_PEERS) 获取模式，通过批量获取让按需的字段访问更高效。用[自定义管理器](../fetch-modes/index.md#fetch-modes-custom-manager)为你的模型的所有使用场景启用它。

这种获取模式比用 [`select_related()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.select_related) 或 [`prefetch_related()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.prefetch_related) 声明要获取的字段更容易，尤其是在难以预测会访问哪些字段的时候。

### 使用 `QuerySet.select_related()` 和 `prefetch_related()`

当 [`FETCH_PEERS`](../fetch-modes/index.md#django.db.models.FETCH_PEERS) 获取模式不合适或不够高效时，请使用 [`select_related()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.select_related) 和 [`prefetch_related()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.prefetch_related)。彻底理解它们的文档，并在需要的地方应用它们。

把这些方法应用在[管理器和默认管理器](../managers/index.md)中可能很有用。要注意你的管理器何时被使用、何时不被使用；例如，关联对象访问[使用基础管理器](../managers/index.md#managers-for-related-objects)，而不是默认管理器。

### 使用 `prefetch_related_objects()`

如果查询集已经被求值之后 [`prefetch_related`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.prefetch_related) 才有用，请使用 [`prefetch_related_objects()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.prefetch_related_objects) 执行一次额外的预取。

## 不要获取你不需要的东西

### 使用 `QuerySet.values()` 和 `values_list()`

当你只需要值的 `dict` 或 `list`、不需要 ORM 模型对象时，请恰当地使用 [`values()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.values)。它们在模板代码中替换模型对象时很有用 —— 只要你提供的字典具有模板中使用的相同属性，就没问题。

### 使用 `QuerySet.defer()` 和 `only()`

如果你知道某些数据库列不会用到（或在大多数情况下不会用到），请使用 [`defer()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.defer) 和 [`only()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.only) 来避免加载它们。注意，如果你*确实*用到了它们，ORM 将不得不在另一次查询中取回它们，因此不恰当地使用反而会降低性能。

在没有做剖析的情况下不要过于激进地延迟字段，因为即使结果中某一行最终只用到少数几列，数据库也必须为这一行从磁盘读取大部分非文本、非 `VARCHAR` 的数据。当你能避免加载大量文本数据，或避免那些转换回 Python 可能需要大量处理的字段时，`defer()` 和 `only()` 方法最有用。一如既往，先剖析，再优化。

### 使用 `QuerySet.contains(obj)`

……如果你只想知道 `obj` 是否在查询集中，而不是用 `if obj in queryset`。

### 使用 `QuerySet.count()`

……如果你只需要计数，而不是使用 `len(queryset)`。

### 使用 `QuerySet.exists()`

……如果你只想知道是否至少存在一个结果，而不是用 `if queryset`。

但是：

### 不要过度使用 `contains()`、`count()` 和 `exists()`

如果你之后还需要从该 QuerySet 中获取其他数据，请立即对它求值。

例如，假设有一个与 `User` 存在多对多关系的 `Group` 模型，下面的代码是最优的：

```python
members = group.members.all()

if display_group_members:
    if members:
        if current_user in members:
            print("You and", len(members) - 1, "other users are members of this group.")
        else:
            print("There are", len(members), "members in this group.")

        for member in members:
            print(member.username)
    else:
        print("There are no members in this group.")
```

它之所以最优，是因为：

1. 由于 QuerySet 是惰性的，如果 `display_group_members` 为 `False`，这不会执行任何数据库查询。
2. 把 `group.members.all()` 存到 `members` 变量中，使其结果缓存可以被复用。
3. 行 `if members:` 会调用 `QuerySet.__bool__()`，从而在数据库上运行 `group.members.all()` 查询。如果没有结果，它返回 `False`，否则返回 `True`。
4. 行 `if current_user in members:` 检查用户是否在结果缓存中，因此不会发出额外的数据库查询。
5. 使用 `len(members)` 会调用 `QuerySet.__len__()`，复用结果缓存，所以同样不会发出数据库查询。
6. `for member` 循环遍历结果缓存。

总的来说，这段代码会执行一次或零次数据库查询。唯一有意进行的优化就是使用 `members` 变量。把 `QuerySet.exists()` 用于 `if`、`QuerySet.contains()` 用于 `in`，或 `QuerySet.count()` 用于计数，都会各自导致额外的查询。

### 使用 `QuerySet.update()` 和 `delete()`

与其取出一堆对象、设置一些值再逐个保存它们，不如通过 [QuerySet.update()](../queries/index.md#topics-db-queries-update) 使用一条批量 SQL UPDATE 语句。同样，尽可能进行[批量删除](../queries/index.md#topics-db-queries-delete)。

不过请注意，这些批量更新方法无法调用单个实例的 `save()` 或 `delete()` 方法，这意味着你为这些方法添加的任何自定义行为都不会被执行，包括由常规数据库对象[信号](https://docs.djangoproject.com/en/6.1/ref/signals/)驱动的任何行为。

### 直接使用外键值

如果你只需要一个外键值，请使用你手上对象已有的外键值，而不是获取整个关联对象再取它的主键。也就是说，这样做：

```python
entry.blog_id
```

而不是：

```python
entry.blog.id
```

### 如果你不在意，就不要对结果排序

排序不是免费的；每个用于排序的字段都是数据库必须执行的一项操作。如果模型有默认排序（[`Meta.ordering`](https://docs.djangoproject.com/en/6.1/ref/models/options/#django.db.models.Options.ordering)）而你并不需要它，可以通过不带参数调用 [`order_by()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.order_by) 在 `QuerySet` 上去掉它。

向数据库添加索引可能有助于改善排序性能。

## 使用批量方法

使用批量方法减少 SQL 语句的数量。

### 批量创建

创建对象时，尽可能使用 [`bulk_create()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.bulk_create) 方法减少 SQL 查询次数。例如：

```python
Entry.objects.bulk_create(
    [
        Entry(headline="This is a test"),
        Entry(headline="This is only a test"),
    ]
)
```

……比下面这样更可取：

```python
Entry.objects.create(headline="This is a test")
Entry.objects.create(headline="This is only a test")
```

注意 [`bulk_create()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.bulk_create) 有几个注意事项，所以请确保它适合你的使用场景。

### 批量更新

更新对象时，尽可能使用 [`bulk_update()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.bulk_update) 方法减少 SQL 查询次数。给定一个对象列表或查询集：

```python
entries = Entry.objects.bulk_create(
    [
        Entry(headline="This is a test"),
        Entry(headline="This is only a test"),
    ]
)
```

下面这个例子：

```python
entries[0].headline = "This is not a test"
entries[1].headline = "This is no longer a test"
Entry.objects.bulk_update(entries, ["headline"])
```

……比下面这样更可取：

```python
entries[0].headline = "This is not a test"
entries[0].save()
entries[1].headline = "This is no longer a test"
entries[1].save()
```

注意 [`bulk_update()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.bulk_update) 有几个注意事项，所以请确保它适合你的使用场景。

### 批量插入

当向 [`ManyToManyFields`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ManyToManyField) 插入对象时，请用 [`add()`](https://docs.djangoproject.com/en/6.1/ref/models/relations/#django.db.models.fields.related.RelatedManager.add) 一次传入多个对象，以减少 SQL 查询次数。例如：

```python
my_band.members.add(me, my_friend)
```

……比下面这样更可取：

```python
my_band.members.add(me)
my_band.members.add(my_friend)
```

……其中 `Band` 和 `Artist` 是具有多对多关系的模型。

当向 [`ManyToManyField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ManyToManyField) 插入不同的对象对，或定义了自定义 [`through`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ManyToManyField.through) 表时，请使用 [`bulk_create()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.bulk_create) 方法减少 SQL 查询次数。例如：

```python
PizzaToppingRelationship = Pizza.toppings.through
PizzaToppingRelationship.objects.bulk_create(
    [
        PizzaToppingRelationship(pizza=my_pizza, topping=pepperoni),
        PizzaToppingRelationship(pizza=your_pizza, topping=pepperoni),
        PizzaToppingRelationship(pizza=your_pizza, topping=mushroom),
    ],
    ignore_conflicts=True,
)
```

……比下面这样更可取：

```python
my_pizza.toppings.add(pepperoni)
your_pizza.toppings.add(pepperoni, mushroom)
```

……其中 `Pizza` 和 `Topping` 具有多对多关系。注意[这个方法有若干注意事项](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.bulk_create)，所以请确保它适合你的使用场景。

### 批量移除

当从 [`ManyToManyFields`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ManyToManyField) 移除对象时，请用 [`remove()`](https://docs.djangoproject.com/en/6.1/ref/models/relations/#django.db.models.fields.related.RelatedManager.remove) 一次传入多个对象，以减少 SQL 查询次数。例如：

```python
my_band.members.remove(me, my_friend)
```

……比下面这样更可取：

```python
my_band.members.remove(me)
my_band.members.remove(my_friend)
```

……其中 `Band` 和 `Artist` 是具有多对多关系的模型。

当移除涉及关联模型多个实例的多个多对多关系时，请在该字段 [`through`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ManyToManyField.through) 模型的过滤后查询集上使用 [`delete()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.delete) 方法。通过用 [Q() 对象](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#q-objects)组合多个条件，你可以在一次查询中删除多个关系。例如：

```python
from django.db.models import Q

PizzaToppingRelationship = Pizza.toppings.through
PizzaToppingRelationship.objects.filter(
    Q(pizza=my_pizza, topping=pepperoni)
    | Q(pizza=your_pizza, topping=pepperoni)
    | Q(pizza=your_pizza, topping=mushroom)
).delete()
```

……比下面这样更可取：

```python
my_pizza.toppings.remove(pepperoni)
your_pizza.toppings.remove(pepperoni, mushroom)
```

……其中 `Pizza` 和 `Topping` 具有多对多关系。
