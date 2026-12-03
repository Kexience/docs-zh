---
source_url: https://docs.djangoproject.com/en/6.1/topics/db/aggregation/
source_hash: sha256:5053953e49be8683a36bcee9b1123eefd167bf04e04278ee092ccf99eee5a42e
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 聚合

关于 [Django 数据库抽象 API](../queries/index.md) 的专题指南描述了如何使用 Django 查询来创建、获取、更新和删除单个对象。然而，有时你需要获取通过对一组对象进行汇总或*聚合*而派生出的值。本专题指南介绍通过 Django 查询生成并返回聚合值的方式。

在整个指南中，我们将引用以下模型。这些模型用于跟踪一系列网上书店的库存：

```python
from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

class Publisher(models.Model):
    name = models.CharField(max_length=300)

class Book(models.Model):
    name = models.CharField(max_length=300)
    pages = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    rating = models.FloatField()
    authors = models.ManyToManyField(Author)
    publisher = models.ForeignKey(Publisher, on_delete=models.CASCADE)
    pubdate = models.DateField()

class Store(models.Model):
    name = models.CharField(max_length=300)
    books = models.ManyToManyField(Book)
```

## 速查表

赶时间？假设使用上面的模型，以下是进行常见聚合查询的方式：

```pycon
# Total number of books.
>>> Book.objects.count()
2452

# Total number of books with publisher=BaloneyPress
>>> Book.objects.filter(publisher__name="BaloneyPress").count()
73

# Average price across all books, provide default to be returned instead
# of None if no books exist.
>>> from django.db.models import Avg
>>> Book.objects.aggregate(Avg("price", default=0))
{'price__avg': 34.35}

# Max price across all books, provide default to be returned instead of
# None if no books exist.
>>> from django.db.models import Max
>>> Book.objects.aggregate(Max("price", default=0))
{'price__max': Decimal('81.20')}

# Difference between the highest priced book and the average price of all books.
>>> from django.db.models import FloatField
>>> Book.objects.aggregate(
...     price_diff=Max("price", output_field=FloatField()) - Avg("price")
... )
{'price_diff': 46.85}

# All the following queries involve traversing the Book<->Publisher
# foreign key relationship backwards.

# Each publisher, each with a count of books as a "num_books" attribute.
>>> from django.db.models import Count
>>> pubs = Publisher.objects.annotate(num_books=Count("book"))
>>> pubs
<QuerySet [<Publisher: BaloneyPress>, <Publisher: SalamiPress>, ...]>
>>> pubs[0].num_books
73

# Each publisher, with a separate count of books with a rating above and below 5
>>> from django.db.models import Q
>>> above_5 = Count("book", filter=Q(book__rating__gt=5))
>>> below_5 = Count("book", filter=Q(book__rating__lte=5))
>>> pubs = Publisher.objects.annotate(below_5=below_5).annotate(above_5=above_5)
>>> pubs[0].above_5
23
>>> pubs[0].below_5
12

# The top 5 publishers, in order by number of books.
>>> pubs = Publisher.objects.annotate(num_books=Count("book")).order_by("-num_books")[:5]
>>> pubs[0].num_books
1323
```

## 在 `QuerySet` 上生成聚合

Django 提供两种生成聚合的方式。第一种是在整个 `QuerySet` 上生成汇总值。例如，假设你想计算所有在售图书的平均价格。Django 的查询语法提供了一种描述所有图书集合的方法：

```pycon
>>> Book.objects.all()
```

我们需要的是针对属于该 `QuerySet` 的对象计算汇总值的方法。这通过在 `QuerySet` 后追加 `aggregate()` 子句来实现：

```pycon
>>> from django.db.models import Avg
>>> Book.objects.all().aggregate(Avg("price"))
{'price__avg': 34.35}
```

此例中的 `all()` 是多余的，因此可以简化为：

```pycon
>>> Book.objects.aggregate(Avg("price"))
{'price__avg': 34.35}
```

`aggregate()` 子句的参数描述了我们要计算的聚合值——在这个例子中，是 `Book` 模型上 `price` 字段的平均值。可用的聚合函数列表可在 [QuerySet 参考](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#aggregation-functions)中找到。

`aggregate()` 是 `QuerySet` 的终结子句，调用时返回一个名称-值对字典。名称是聚合值的标识符；值是计算出的聚合结果。名称由字段名和聚合函数名自动生成。如果你想手动为聚合值指定名称，可以在指定聚合子句时提供该名称：

```pycon
>>> Book.objects.aggregate(average_price=Avg("price"))
{'average_price': 34.35}
```

如果你想生成多个聚合，就给 `aggregate()` 子句再加一个参数。因此，如果我们还想知道所有图书的最高价和最低价，就发出这个查询：

```pycon
>>> from django.db.models import Avg, Max, Min
>>> Book.objects.aggregate(Avg("price"), Max("price"), Min("price"))
{'price__avg': 34.35, 'price__max': Decimal('81.20'), 'price__min': Decimal('12.99')}
```

## 为 `QuerySet` 中的每一项生成聚合

生成汇总值的第二种方式是为 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 中的每个对象生成独立的汇总。例如，如果你正在获取一个图书列表，可能想知道每本书有多少位作者参与。每本 Book 与 Author 之间是多对多关系；我们想为 `QuerySet` 中的每本书汇总这一关系。

逐对象的汇总可以使用 [`annotate()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.annotate) 子句生成。指定 `annotate()` 子句时，`QuerySet` 中的每个对象都会被标注上指定的值。

这些标注的语法与 [`aggregate()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.aggregate) 子句所用的语法完全相同。`annotate()` 的每个参数描述一个要计算的聚合。例如，为图书标注作者数量：

```pycon
# Build an annotated queryset
>>> from django.db.models import Count
>>> q = Book.objects.annotate(Count("authors"))
# Interrogate the first object in the queryset
>>> q[0]
<Book: The Definitive Guide to Django>
>>> q[0].authors__count
2
# Interrogate the second object in the queryset
>>> q[1]
<Book: Practical Django Projects>
>>> q[1].authors__count
1
```

与 `aggregate()` 一样，标注的名称会自动从聚合函数名和被聚合的字段名派生而来。你可以在指定标注时提供别名来覆盖这个默认名称：

```pycon
>>> q = Book.objects.annotate(num_authors=Count("authors"))
>>> q[0].num_authors
2
>>> q[1].num_authors
1
```

与 `aggregate()` 不同，`annotate()` *不是*终结子句。`annotate()` 子句的输出是一个 `QuerySet`；这个 `QuerySet` 可以用任何其他 `QuerySet` 操作修改，包括 `filter()`、`order_by()`，甚至再调用 `annotate()`。

### 组合多个聚合

用 `annotate()` 组合多个聚合会[产生错误的结果](https://code.djangoproject.com/ticket/10060)，因为它使用的是连接而不是子查询：

```pycon
>>> book = Book.objects.first()
>>> book.authors.count()
2
>>> book.store_set.count()
3
>>> q = Book.objects.annotate(Count("authors"), Count("store"))
>>> q[0].authors__count
6
>>> q[0].store__count
6
```

对大多数聚合来说，无法避免这个问题，不过 [`Count`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.Count) 聚合有一个 `distinct` 参数可能会有所帮助：

```pycon
>>> q = Book.objects.annotate(
...     Count("authors", distinct=True), Count("store", distinct=True)
... )
>>> q[0].authors__count
2
>>> q[0].store__count
3
```

> **拿不准就检查 SQL 查询！**
>
> 为了理解查询中发生了什么，可以考虑检查 `QuerySet` 的 `query` 属性。

## 连接与聚合

到目前为止，我们处理的都是针对被查询模型自身字段的聚合。然而，有时你想聚合的值属于与被查询模型相关联的模型。

在聚合函数中指定要聚合的字段时，Django 允许你使用与过滤器中引用关联字段时相同的[双下划线记法](../queries/index.md#field-lookups-intro)。Django 随后会处理获取并聚合关联值所需的任何表连接。

例如，要找出每个商店所售图书的价格区间，可以使用这样的标注：

```pycon
>>> from django.db.models import Max, Min
>>> Store.objects.annotate(min_price=Min("books__price"), max_price=Max("books__price"))
```

这告诉 Django 获取 `Store` 模型，与 `Book` 模型连接（通过多对多关系），并针对图书模型的价格字段进行聚合，得出最小值和最大值。

同样的规则也适用于 `aggregate()` 子句。如果你想知道任一商店中在售图书的最低和最高价格，可以使用这样的聚合：

```pycon
>>> Store.objects.aggregate(min_price=Min("books__price"), max_price=Max("books__price"))
```

连接链可以达到你需要的任意深度。例如，要提取在售图书中最年轻作者的年龄，可以发出这个查询：

```pycon
>>> Store.objects.aggregate(youngest_age=Min("books__authors__age"))
```

### 反向追溯关系

与[跨关系查找](../queries/index.md#lookups-that-span-relationships)类似，对你所查询模型的字段、或与之关联的模型（或模型字段）进行聚合和标注时，也可以遍历"反向"关系。这里同样使用关联模型的小写名称和双下划线。

例如，我们可以查询所有出版社，并标注各自图书库存的总计数（注意我们如何用 `'book'` 来指定 `Publisher` -> `Book` 的反向外键跳转）：

```pycon
>>> from django.db.models import Avg, Count, Min, Sum
>>> Publisher.objects.annotate(Count("book"))
```

（结果 `QuerySet` 中的每个 `Publisher` 都会有一个名为 `book__count` 的额外属性。）

我们还可以查询每个出版社所管理的图书中最早出版的那一本：

```pycon
>>> Publisher.objects.aggregate(oldest_pubdate=Min("book__pubdate"))
```

（结果字典会有一个名为 `'oldest_pubdate'` 的键。如果没有指定这样的别名，它就会是相当长的 `'book__pubdate__min'`。）

这不仅适用于外键，也适用于多对多关系。例如，我们可以查询每位作者，并标注其（合）著的所有图书的总页数（注意我们如何用 `'book'` 来指定 `Author` -> `Book` 的反向多对多跳转）：

```pycon
>>> Author.objects.annotate(total_pages=Sum("book__pages"))
```

（结果 `QuerySet` 中的每个 `Author` 都会有一个名为 `total_pages` 的额外属性。如果没有指定这样的别名，它就会是相当长的 `book__pages__sum`。）

或者查询我们记录在案的所有作者的图书平均评分：

```pycon
>>> Author.objects.aggregate(average_rating=Avg("book__rating"))
```

（结果字典会有一个名为 `'average_rating'` 的键。如果没有指定这样的别名，它就会是相当长的 `'book__rating__avg'`。）

## 聚合与其他 `QuerySet` 子句

### `filter()` 与 `exclude()`

聚合也可以参与过滤。任何作用于普通模型字段的 `filter()`（或 `exclude()`）都会起到限制参与聚合的对象的效果。

与 `annotate()` 子句一起使用时，过滤器的作用是限制为其计算标注的对象。例如，你可以用下面这个查询生成一个已标注的列表，包含所有标题以“Django”开头的图书：

```pycon
>>> from django.db.models import Avg, Count
>>> Book.objects.filter(name__startswith="Django").annotate(num_authors=Count("authors"))
```

与 `aggregate()` 子句一起使用时，过滤器的作用是限制在其上计算聚合的对象。例如，你可以用下面这个查询计算出所有标题以“Django”开头的图书的平均价格：

```pycon
>>> Book.objects.filter(name__startswith="Django").aggregate(Avg("price"))
```

#### 对标注进行过滤

标注值也可以被过滤。标注的别名可以像任何其他模型字段一样用在 `filter()` 和 `exclude()` 子句中。

例如，要生成一个作者数多于一人的图书列表，可以发出这个查询：

```pycon
>>> Book.objects.annotate(num_authors=Count("authors")).filter(num_authors__gt=1)
```

这个查询生成一个已标注的结果集，然后基于该标注生成一个过滤器。

如果你需要两个带有两个独立过滤器的标注，可以对任何聚合使用 `filter` 参数。例如，要生成一个作者列表，其中包含其高评分图书的数量：

```pycon
>>> highly_rated = Count("book", filter=Q(book__rating__gte=7))
>>> Author.objects.annotate(num_books=Count("book"), highly_rated_books=highly_rated)
```

结果集中的每个 `Author` 都会带有 `num_books` 和 `highly_rated_books` 属性。另请参见[条件聚合](https://docs.djangoproject.com/en/6.1/ref/models/conditional-expressions/#conditional-aggregation)。

> **在 `filter` 与 `QuerySet.filter()` 之间做选择**
>
> 避免在使用单个标注或聚合时使用 `filter` 参数。用 `QuerySet.filter()` 排除行的效率更高。聚合的 `filter` 参数只有在同一关系上使用两个或更多带有不同条件的聚合时才有用。

#### `annotate()` 与 `filter()` 子句的顺序

在编写同时涉及 `annotate()` 和 `filter()` 子句的复杂查询时，要特别注意这些子句作用于 `QuerySet` 的顺序。

当 `annotate()` 子句作用于查询时，标注是针对查询截至请求该标注时为止的状态计算的。其实际含义是，`filter()` 和 `annotate()` 不是可交换的操作。

已知：

- 出版社 A 有两本书，评分分别为 4 和 5。
- 出版社 B 有两本书，评分分别为 1 和 4。
- 出版社 C 有一本书，评分为 1。

下面是一个使用 `Count` 聚合的例子：

```pycon
>>> a, b = Publisher.objects.annotate(num_books=Count("book", distinct=True)).filter(
...     book__rating__gt=3.0
... )
>>> a, a.num_books
(<Publisher: A>, 2)
>>> b, b.num_books
(<Publisher: B>, 2)

>>> a, b = Publisher.objects.filter(book__rating__gt=3.0).annotate(num_books=Count("book"))
>>> a, a.num_books
(<Publisher: A>, 2)
>>> b, b.num_books
(<Publisher: B>, 1)
```

两个查询都返回至少有一本书评分超过 3.0 的出版社列表，因此出版社 C 被排除。

在第一个查询中，标注先于过滤器，因此过滤器对标注没有影响。需要 `distinct=True` 来避免[查询缺陷](#combining-multiple-aggregations)。

第二个查询统计每个出版社评分超过 3.0 的图书数量。过滤器先于标注，因此过滤器限制了计算标注时考虑的对象。

下面是另一个使用 `Avg` 聚合的例子：

```pycon
>>> a, b = Publisher.objects.annotate(avg_rating=Avg("book__rating")).filter(
...     book__rating__gt=3.0
... )
>>> a, a.avg_rating
(<Publisher: A>, 4.5)  # (5+4)/2
>>> b, b.avg_rating
(<Publisher: B>, 2.5)  # (1+4)/2

>>> a, b = Publisher.objects.filter(book__rating__gt=3.0).annotate(
...     avg_rating=Avg("book__rating")
... )
>>> a, a.avg_rating
(<Publisher: A>, 4.5)  # (5+4)/2
>>> b, b.avg_rating
(<Publisher: B>, 4.0)  # 4/1 (book with rating 1 excluded)
```

第一个查询询问的是那些至少有一本书评分超过 3.0 的出版社中，其所有图书的平均评分。第二个查询询问的是某出版社图书评分中仅超过 3.0 的那部分的平均值。

很难凭直觉判断 ORM 会如何把复杂的查询集翻译成 SQL 查询，所以拿不准时，用 `str(queryset.query)` 检查 SQL，并编写大量测试。

### `order_by()`

标注可以作为排序的基础。当你定义 `order_by()` 子句时，提供的聚合可以引用查询中 `annotate()` 子句定义的任何别名。

例如，要按参与该书的作者数量对图书 `QuerySet` 排序，可以使用下面的查询：

```pycon
>>> Book.objects.annotate(num_authors=Count("authors")).order_by("num_authors")
```

### `values()`

通常，标注是按对象生成的——一个已标注的 `QuerySet` 会为原 `QuerySet` 中的每个对象返回一个结果。然而，当使用 `values()` 子句来限制结果集中返回的列时，计算标注的方法会略有不同。它不再为原 `QuerySet` 中的每个结果返回一个已标注结果，而是按 `values()` 子句中指定字段的唯一组合对原始结果进行分组。然后为每个唯一分组提供一个标注；该标注是在该分组的所有成员上计算的。

例如，考虑一个试图找出每位作者所著图书平均评分的作者查询：

```pycon
>>> Author.objects.annotate(average_rating=Avg("book__rating"))
```

这会为数据库中的每位作者返回一个结果，并标注其图书平均评分。

然而，如果使用 `values()` 子句，结果会略有不同：

```pycon
>>> Author.objects.values("name").annotate(average_rating=Avg("book__rating"))
```

在这个例子中，作者将按姓名分组，因此你只会为每个*唯一*的姓名得到一个已标注结果。这意味着如果有两位同名作者，他们的结果会在查询输出中合并为单个结果；平均值将按两位作者所著的全部图书计算。

#### `annotate()` 与 `values()` 子句的顺序

与 `filter()` 子句一样，`annotate()` 和 `values()` 子句作用于查询的顺序很重要。如果 `values()` 子句先于 `annotate()`，标注将使用 `values()` 子句所描述的分组来计算。

然而，如果 `annotate()` 子句先于 `values()` 子句，标注将针对整个查询集生成。在这种情况下，`values()` 子句只限制输出时生成的字段。

例如，如果我们把前面例子中 `values()` 和 `annotate()` 子句的顺序颠倒过来：

```pycon
>>> Author.objects.annotate(average_rating=Avg("book__rating")).values(
...     "name", "average_rating"
... )
```

现在这将会为每位作者产生一个唯一结果；但输出数据中只会返回作者姓名和 `average_rating` 标注。

你还应注意到，`average_rating` 被显式包含在要返回的值列表中。这是由于 `values()` 和 `annotate()` 子句的顺序所要求的。

如果 `values()` 子句先于 `annotate()` 子句，任何标注都会自动添加到结果集中。然而，如果 `values()` 子句在 `annotate()` 子句之后应用，你就需要显式包含聚合列。

#### 与 `order_by()` 的交互

查询集 `order_by()` 部分提到的字段会在选取输出数据时使用，即使它们没有在 `values()` 调用中以其他方式指定。这些额外字段用于把“相似”的结果分到一组，它们可能使原本相同的行看起来彼此分开。这在计数时尤其明显。

举例来说，假设你有这样一个模型：

```python
from django.db import models

class Item(models.Model):
    name = models.CharField(max_length=10)
    data = models.IntegerField()
```

如果你想统计每个不同的 `data` 值在有序查询集中出现了多少次，你可能会尝试这样写：

```python
items = Item.objects.order_by("name")
# Warning: not quite correct!
items.values("data").annotate(Count("id"))
```

……这会按共同的 `data` 值对 `Item` 对象分组，然后统计每组中 `id` 值的数量。只不过这不会完全奏效。按 `name` 排序也会参与分组，因此这个查询会按不同的 `(data, name)` 组合分组，这不是你想要的。相反，你应该这样构造查询集：

```python
items.values("data").annotate(Count("id")).order_by()
```

……清除查询中的任何排序。你也可以按比如 `data` 排序而不会有害，因为它已经在查询中起作用了。

这一行为与查询集文档中 [`distinct()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.distinct) 所述相同，通用规则也一样：通常你并不希望额外列参与到结果中，所以清除排序，或者至少确保它只限于那些你也在 `values()` 调用中选择的字段。

> **注意**
>
> 你完全可以问，为什么 Django 不替你移除多余列。主要原因是与 `distinct()` 及其他地方保持一致：Django **从不**移除你*通过* `order_by()` *显式指定*的排序约束（而且我们无法改变其他方法的行为，因为那会违反我们的 [API 稳定性](https://docs.djangoproject.com/en/6.1/misc/api-stability/) 政策）。

> **默认排序不应用于 GROUP BY**
>
> `GROUP BY` 查询（例如使用 `.values()` 和 `.annotate()` 的那些）不使用模型的默认排序。当需要特定顺序时，请显式使用 `order_by()`。

### 对标注进行聚合

你也可以在标注结果上生成聚合。当你定义 `aggregate()` 子句时，提供的聚合可以引用查询中 `annotate()` 子句定义的任何别名。

例如，如果你想计算每本书的平均作者数，你首先要为图书集合标注作者数量，然后对该作者数量进行聚合，引用该标注字段：

```pycon
>>> from django.db.models import Avg, Count
>>> Book.objects.annotate(num_authors=Count("authors")).aggregate(Avg("num_authors"))
{'num_authors__avg': 1.66}
```

### 在空查询集或空分组上聚合

当聚合应用于空查询集或空分组时，结果默认为其 [default](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#aggregate-default) 参数，通常是 `None`。出现这种行为是因为当执行的查询不返回任何行时，聚合函数返回 `NULL`。

你可以通过为大多数聚合提供 [default](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#aggregate-default) 参数来指定返回值。然而，由于 [`Count`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.Count) 不支持 [default](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#aggregate-default) 参数，对于空查询集或空分组它始终返回 `0`。

例如，假设没有书名包含 *web*，计算这组图书的总价会返回 `None`，因为没有匹配的行可供计算 [`Sum`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.Sum) 聚合：

```pycon
>>> from django.db.models import Sum
>>> Book.objects.filter(name__contains="web").aggregate(Sum("price"))
{"price__sum": None}
```

不过，在调用 [`Sum`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.Sum) 时可以设置 [default](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#aggregate-default) 参数，以便在找不到任何图书时返回不同的默认值：

```pycon
>>> Book.objects.filter(name__contains="web").aggregate(Sum("price", default=0))
{"price__sum": Decimal("0")}
```

在底层，[default](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#aggregate-default) 参数是通过用 [`Coalesce`](https://docs.djangoproject.com/en/6.1/ref/models/database-functions/#django.db.models.functions.Coalesce) 包裹聚合函数实现的。

### 在启用 MySQL `ONLY_FULL_GROUP_BY` 的情况下聚合

在启用了 `ONLY_FULL_GROUP_BY` SQL 模式的 MySQL 中，使用 `values()` 子句为标注对查询结果分组时，如果标注中包含聚合表达式与非聚合表达式的混合，你可能需要应用 [`AnyValue`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.AnyValue)。

以下面的例子为例：

```pycon
>>> from django.db.models import F, Count, Greatest
>>> Book.objects.values(greatest_pages=Greatest("pages", 600)).annotate(
...     num_authors=Count("authors"),
...     pages_per_author=F("greatest_pages") / F("num_authors"),
... ).aggregate(Avg("pages_per_author"))
```

这会基于 SQL 列 `GREATEST(pages, 600)` 创建图书分组。一个唯一分组由页数不超过 600 的图书组成，其他唯一分组则由页数相同的图书组成。`pages_per_author` 标注由聚合表达式和非聚合表达式组成，`num_authors` 是聚合表达式，而 `greatest_page` 不是。

由于分组基于 `greatest_pages` 表达式，MySQL 可能无法确定 `greatest_pages`（用在 `pages_per_author` 表达式中）函数依赖于被分组的列。结果它可能引发类似这样的错误：

```pytb
OperationalError: (1055, "Expression #2 of SELECT list is not in GROUP BY
clause and contains nonaggregated column 'book_book.pages' which is not
functionally dependent on columns in GROUP BY clause; this is incompatible
with sql_mode=only_full_group_by")
```

为避免这种情况，你可以用 [`AnyValue`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.AnyValue) 包裹非聚合表达式。

```pycon
>>> from django.db.models import AnyValue, F, Count, Greatest
>>> Book.objects.values(
...     greatest_pages=Greatest("pages", 600),
... ).annotate(
...     num_authors=Count("authors"),
...     pages_per_author=AnyValue(F("greatest_pages")) / F("num_authors"),
... ).aggregate(Avg("pages_per_author"))
{'pages_per_author__avg': 532.57143333}
```

其他受支持的数据库在上面的例子中不会遇到 `OperationalError`，因为它们能够检测到函数依赖。总的来说，当处理涉及非聚合函数、或数据库无法识别为函数依赖于分组子句中列的复杂表达式的选择列表列时，`AnyValue` 很有用。

在 Django 6.0 中变更：

新增了 [`AnyValue`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.AnyValue) 聚合。
