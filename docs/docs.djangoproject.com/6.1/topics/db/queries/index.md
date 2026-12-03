---
source_url: https://docs.djangoproject.com/en/6.1/topics/db/queries/
source_hash: sha256:204fad6eee544a37a4ae487c22a39250d8dcc0064f38b2ac2af7250218ad3b89
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 执行查询

一旦你创建了[数据模型](../models/index.md)，Django 就会自动为你提供一个数据库抽象 API，让你能够创建、获取、更新和删除对象。本文档说明如何使用这个 API。关于各种模型查找选项的完整细节，请参阅[数据模型参考](https://docs.djangoproject.com/en/6.1/ref/models/)。

在本指南（以及参考文档）中，我们将引用下面这些模型，它们组成一个博客应用：

```python
from datetime import date

from django.db import models

class Blog(models.Model):
    name = models.CharField(max_length=100)
    tagline = models.TextField()

    def __str__(self):
        return self.name

class Author(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()

    def __str__(self):
        return self.name

class Entry(models.Model):
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE)
    headline = models.CharField(max_length=255)
    body_text = models.TextField()
    pub_date = models.DateField()
    mod_date = models.DateField(default=date.today)
    authors = models.ManyToManyField(Author)
    number_of_comments = models.IntegerField(default=0)
    number_of_pingbacks = models.IntegerField(default=0)
    rating = models.IntegerField(default=5)

    def __str__(self):
        return self.headline
```

## 创建对象

为了在 Python 对象中表示数据库表的数据，Django 使用了一个直观的系统：一个模型类代表一张数据库表，而该类的一个实例代表数据库表中的一条特定记录。

要创建一个对象，请用关键字参数实例化模型类，然后调用 [`save()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.save) 把它保存到数据库。

假设模型位于 Django 应用 `blog` 中的 `models.py` 文件里，下面是一个例子：

```pycon
>>> from blog.models import Blog
>>> b = Blog(name="Beatles Blog", tagline="All the latest Beatles news.")
>>> b.save()
```

这会在后台执行一条 `INSERT` SQL 语句。在你显式调用 [`save()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.save) 之前，Django 不会访问数据库。

[`save()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.save) 方法没有返回值。

> **另见**
>
> [`save()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.save) 接受一些本文未描述的进阶选项。完整细节请参阅 [`save()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.save) 的文档。
>
> 要一步完成对象的创建和保存，请使用 [`create()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.create) 方法。

## 保存对对象的修改

要保存对数据库中已有对象的修改，请使用 [`save()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.save)。

给定一个已经保存到数据库的 `Blog` 实例 `b5`，下面这个例子修改它的名称并更新它在数据库中的记录：

```pycon
>>> b5.name = "New name"
>>> b5.save()
```

这会在后台执行一条 `UPDATE` SQL 语句。在你显式调用 [`save()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.save) 之前，Django 不会访问数据库。

### 保存 `ForeignKey` 和 `ManyToManyField` 字段

更新 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey) 字段的工作方式和保存普通字段完全一样 —— 把正确类型的对象赋给相应字段即可。下面这个例子更新 `Entry` 实例 `entry` 的 `blog` 属性，假设 `Entry` 和 `Blog` 的相应实例都已经保存到数据库（以便我们在下面能够获取它们）：

```pycon
>>> from blog.models import Blog, Entry
>>> entry = Entry.objects.get(pk=1)
>>> cheese_blog = Blog.objects.get(name="Cheddar Talk")
>>> entry.blog = cheese_blog
>>> entry.save()
```

更新 [`ManyToManyField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ManyToManyField) 的工作方式略有不同 —— 使用该字段上的 [`add()`](https://docs.djangoproject.com/en/6.1/ref/models/relations/#django.db.models.fields.related.RelatedManager.add) 方法把一条记录添加到关系中。下面这个例子把 `Author` 实例 `joe` 添加到 `entry` 对象上：

```pycon
>>> from blog.models import Author
>>> joe = Author.objects.create(name="Joe")
>>> entry.authors.add(joe)
```

要一次性向 [`ManyToManyField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ManyToManyField) 添加多条记录，请在调用 [`add()`](https://docs.djangoproject.com/en/6.1/ref/models/relations/#django.db.models.fields.related.RelatedManager.add) 时传入多个参数，像这样：

```pycon
>>> john = Author.objects.create(name="John")
>>> paul = Author.objects.create(name="Paul")
>>> george = Author.objects.create(name="George")
>>> ringo = Author.objects.create(name="Ringo")
>>> entry.authors.add(john, paul, george, ringo)
```

如果你试图赋值或添加错误类型的对象，Django 会报错。

## 获取对象

要从数据库获取对象，请通过模型类上的[`管理器`](../managers/index.md#django.db.models.Manager)构造一个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)。

[`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 表示数据库中对象的一个集合。它可以包含零个、一个或多个*过滤器*。过滤器根据给定的参数缩小查询结果的范围。用 SQL 术语来说，一个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 等同于一条 `SELECT` 语句，而过滤器则是 `WHERE` 或 `LIMIT` 之类的限制子句。

你可以通过模型的[`管理器`](../managers/index.md#django.db.models.Manager)获得一个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)。每个模型至少有一个[`管理器`](../managers/index.md#django.db.models.Manager)，默认名为 [`objects`](https://docs.djangoproject.com/en/6.1/ref/models/class/#django.db.models.Model.objects)。请像下面这样直接通过模型类访问它：

```pycon
>>> Blog.objects
<django.db.models.manager.Manager object at ...>
>>> b = Blog(name="Foo", tagline="Bar")
>>> b.objects
Traceback:
    ...
AttributeError: "Manager isn't accessible via Blog instances."
```

> **注意**
>
> `Manager` 只能通过模型类访问，而不能从模型实例访问，以此强制区分“表级别”的操作和“记录级别”的操作。

[`管理器`](../managers/index.md#django.db.models.Manager)是模型查询集的主要来源。例如，`Blog.objects.all()` 返回一个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)，其中包含数据库里所有的 `Blog` 对象。

### 获取所有对象

从表中获取对象最简单的方式就是取出全部对象。为此，请使用[`管理器`](../managers/index.md#django.db.models.Manager)上的 [`all()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.all) 方法：

```pycon
>>> all_entries = Entry.objects.all()
```

[`all()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.all) 方法返回数据库中所有对象组成的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)。

### 使用过滤器获取特定对象

[`all()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.all) 返回的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 描述了数据库表中的所有对象。不过，通常你只需要从完整对象集中选取一个子集。

要创建这样的子集，你可以精炼初始的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)，添加过滤条件。精炼 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 最常用的两种方式是：

**`filter(**kwargs)`**

返回一个新的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)，其中包含匹配给定查找参数的对象。

**`exclude(**kwargs)`**

返回一个新的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)，其中包含*不*匹配给定查找参数的对象。

查找参数（即上述函数定义中的 `**kwargs`）应采用下文[字段查找](#field-lookups)中描述的格式。

例如，要获取 2006 年博客文章的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)，请像下面这样使用 [`filter()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.filter)：

```python
Entry.objects.filter(pub_date__year=2006)
```

使用默认的管理器类时，这等同于：

```python
Entry.objects.all().filter(pub_date__year=2006)
```

#### 链式过滤器

精炼 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 的结果本身也是一个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)，因此可以把多次精炼串联起来。例如：

```pycon
>>> Entry.objects.filter(headline__startswith="What").exclude(
...     pub_date__gte=datetime.date.today()
... ).filter(pub_date__gte=datetime.date(2005, 1, 30))
```

这在数据库中所有条目的初始 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 上先添加一个过滤器，再添加一个排除条件，然后又添加一个过滤器。最终结果是一个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)，包含所有标题以“What”开头、且发布于 2005 年 1 月 30 日到当天的条目。

#### 过滤后的 `QuerySet` 彼此独立

每次精炼一个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)，你都会得到一个全新的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)，它与之前的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 没有任何绑定关系。每次精炼都会创建一个独立而不同的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)，可以保存、使用和复用。

示例：

```pycon
>>> q1 = Entry.objects.filter(headline__startswith="What")
>>> q2 = q1.exclude(pub_date__gte=datetime.date.today())
>>> q3 = q1.filter(pub_date__gte=datetime.date.today())
```

这三个查询集是彼此独立的。第一个是基础 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)，包含所有标题以“What”开头的条目。第二个是第一个的子集，附加了一个条件，排除 `pub_date` 为今天或将来日期的记录。第三个是第一个的子集，附加了一个条件，只选取 `pub_date` 为今天或将来日期的记录。初始的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)（`q1`）不受精炼过程的影响。

#### `QuerySet` 是惰性的

`QuerySet` 对象是惰性的 —— 创建 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 的过程不涉及任何数据库活动。你可以整天不停地叠加过滤器，Django 直到该 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) *被求值*时才会真正执行查询。看看这个例子：

```pycon
>>> q = Entry.objects.filter(headline__startswith="What")
>>> q = q.filter(pub_date__lte=datetime.date.today())
>>> q = q.exclude(body_text__icontains="food")
>>> print(q)
```

虽然这看起来像三次数据库访问，但实际上它只在最后一行（`print(q)`）访问了一次数据库。一般来说，[`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 的结果在你“索要”之前不会从数据库获取。当你索要时，[`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 通过访问数据库来*求值*。关于求值确切发生时机的更多细节，请参阅[QuerySet 何时被求值](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#when-querysets-are-evaluated)。

### 使用 `get()` 获取单个对象

[`filter()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.filter) 总是返回一个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)，即使只有一个对象匹配查询 —— 这种情况下，它将是一个只含单个元素的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)。

如果你知道只有一个对象匹配你的查询，可以使用[`管理器`](../managers/index.md#django.db.models.Manager)上的 [`get()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.get) 方法，它直接返回该对象：

```pycon
>>> one_entry = Entry.objects.get(pk=1)
```

你可以像使用 [`filter()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.filter) 那样，在 [`get()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.get) 中使用任何查询表达式 —— 同样请参阅下文[字段查找](#field-lookups)。

注意，使用 [`get()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.get) 与使用带 `[0]` 切片的 [`filter()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.filter) 之间是有区别的。如果没有匹配查询的结果，[`get()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.get) 会抛出 `DoesNotExist` 异常。这个异常是执行查询所在模型类的一个属性 —— 所以在上面那段代码中，如果没有主键为 1 的 `Entry` 对象，Django 会抛出 `Entry.DoesNotExist`。

同样，如果有多于一项匹配 [`get()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.get) 查询，Django 也会报错。在这种情况下，它会抛出 [`MultipleObjectsReturned`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.MultipleObjectsReturned)，这同样是模型类本身的一个属性。

### 其他 `QuerySet` 方法

大多数情况下，当你需要从数据库中查找对象时，会用到 [`all()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.all)、[`get()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.get)、[`filter()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.filter) 和 [`exclude()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.exclude)。然而，这远非全部；完整的所有 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 方法列表请参阅 [QuerySet API 参考](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#queryset-api)。

### 限制 `QuerySet`

使用 Python 数组切片语法的一个子集，把你的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 限制为一定数量的结果。这等价于 SQL 的 `LIMIT` 和 `OFFSET` 子句。

例如，下面返回前 5 个对象（`LIMIT 5`）：

```pycon
>>> Entry.objects.all()[:5]
```

下面返回第 6 到第 10 个对象（`OFFSET 5 LIMIT 5`）：

```pycon
>>> Entry.objects.all()[5:10]
```

不支持负索引（即 `Entry.objects.all()[-1]`）。

一般来说，切片一个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 会返回一个新的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) —— 它不会对查询求值。一个例外是使用 Python 切片语法的“步长”参数。例如，下面这个例子会真正执行查询，以返回前 10 个对象中每一个*第二个*对象组成的列表：

```pycon
>>> Entry.objects.all()[:10:2]
```

由于行为含义不明确，禁止对切片后的查询集进一步过滤或排序。

要获取*单个*对象而不是列表（例如 `SELECT foo FROM bar LIMIT 1`），请使用索引而不是切片。例如，下面按标题字母顺序排序后返回数据库中的第一个 `Entry`：

```pycon
>>> Entry.objects.order_by("headline")[0]
```

这大致等价于：

```pycon
>>> Entry.objects.order_by("headline")[0:1].get()
```

然而请注意，对于给定的条件，如果没有任何对象匹配，前者会抛出 `IndexError`，而后者会抛出 `DoesNotExist`。更多细节请参阅 [`get()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.get)。

### 字段查找

字段查找是你指定 SQL `WHERE` 子句实质内容的方式。它们以关键字参数的形式传给 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 的方法 [`filter()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.filter)、[`exclude()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.exclude) 和 [`get()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.get)。

基本查找的关键字参数形式为 `field__lookuptype=value`（这里是双下划线）。例如：

```pycon
>>> Entry.objects.filter(pub_date__lte="2006-01-01")
```

（大致）翻译成下面这条 SQL：

```sql
SELECT * FROM blog_entry WHERE pub_date <= '2006-01-01';
```

> **这是如何做到的**
>
> Python 能够定义接受任意名称-值参数的函数，这些参数的名称和值在运行时求值。更多信息请参阅官方 Python 教程中的[关键字参数](https://docs.python.org/3/tutorial/controlflow.html#tut-keywordargs)。

查找中指定的字段必须是模型字段的名称。不过有一个例外：对于 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey)，你可以指定字段名并加上 `_id` 后缀。此时，值参数应为外部模型主键的原始值。例如：

```pycon
>>> Entry.objects.filter(blog_id=4)
```

如果你传入无效的关键字参数，查找函数会抛出 `TypeError`。

数据库 API 支持大约二十几种查找类型；完整参考见[字段查找参考](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#field-lookups)。为了让你大致了解有哪些可用选项，下面列出你可能会用到的几种较常见的查找：

**[`exact`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-exact)**

“精确”匹配。例如：

```pycon
>>> Entry.objects.get(headline__exact="Cat bites dog")
```

会生成类似下面这样的 SQL：

```sql
SELECT ... WHERE headline = 'Cat bites dog';
```

如果你不提供查找类型 —— 也就是说，如果你的关键字参数中不含双下划线 —— 那么查找类型被假定为 `exact`。

例如，下面两条语句是等价的：

```pycon
>>> Blog.objects.get(id__exact=14)  # Explicit form
>>> Blog.objects.get(id=14)  # __exact is implied
```

这只是为了方便，因为 `exact` 查找是最常见的情况。

**[`iexact`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-iexact)**

不区分大小写的匹配。因此，查询：

```pycon
>>> Blog.objects.get(name__iexact="beatles blog")
```

会匹配标题为 `"Beatles Blog"`、`"beatles blog"`，甚至 `"BeAtlES blOG"` 的 `Blog`。

**[`contains`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-contains)**

区分大小写的包含测试。例如：

```python
Entry.objects.get(headline__contains="Lennon")
```

大致翻译成下面这条 SQL：

```sql
SELECT ... WHERE headline LIKE '%Lennon%';
```

注意，这会匹配标题 `'Today Lennon honored'`，但不会匹配 `'today lennon honored'`。

还有一个不区分大小写的版本 [`icontains`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-icontains)。

**[`startswith`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-startswith)、[`endswith`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-endswith)**

分别是以……开头和以……结尾的搜索。还有不区分大小写的版本，叫做 [`istartswith`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-istartswith) 和 [`iendswith`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-iendswith)。

再说一次，这只是冰山一角。完整参考见[字段查找参考](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#field-lookups)。

### 跨关系查找

Django 提供了一种强大而直观的方式来在查找中“跟随”关系，自动在后台为你处理 SQL `JOIN`。要跨关系查找，请使用跨模型的关联字段名，用双下划线分隔，直到抵达你想要的字段。

下面这个例子获取所有 `Blog` 的 `name` 为 `'Beatles Blog'` 的 `Entry` 对象：

```pycon
>>> Entry.objects.filter(blog__name="Beatles Blog")
```

这种跨接可以任意深。

它也可以反向工作。虽然可以通过设置 [`related_query_name`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey.related_query_name) 来定制，但默认情况下，你在查找中用模型名的小写形式来引用“反向”关系。

下面这个例子获取所有至少有一个 `headline` 包含 `'Lennon'` 的 `Entry` 的 `Blog` 对象：

```pycon
>>> Blog.objects.filter(entry__headline__contains="Lennon")
```

如果你跨多个关系过滤，而其中某个中间模型没有满足过滤条件的值，Django 会把它当作那里存在一个空的（所有值都是 `NULL`）、但有效的对象。这意味着不会抛出错误。例如，在下面这个过滤器中：

```python
Blog.objects.filter(entry__authors__name="Lennon")
```

（假设存在一个关联的 `Author` 模型）如果某个条目没有关联的 `author`，它会被当作也没有附带 `name`，而不是因为缺少 `author` 而抛出错误。通常这正是你想要的结果。唯一可能令人困惑的情况是你使用了 [`isnull`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-isnull)。因此：

```python
Blog.objects.filter(entry__authors__name__isnull=True)
```

会返回 `author` 上 `name` 为空的 `Blog` 对象，也会返回 `entry` 上 `author` 为空的那些。如果你不想要后一类对象，可以这样写：

```python
Blog.objects.filter(entry__authors__isnull=False, entry__authors__name__isnull=True)
```

#### 跨多值关系

当跨 [`ManyToManyField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ManyToManyField) 或反向 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey)（例如从 `Blog` 到 `Entry`）时，对多个属性进行过滤会带来一个问题：是否要求每个属性都落在同一个关联对象上。我们可能想找那些有一篇 2008 年的、标题中含 *“Lennon”* 的文章的博客，也可能只想找那些任何一篇 2008 年文章、以及某篇较新或较旧、标题中含 *“Lennon”* 的文章的博客。

要选出所有至少有一篇 2008 年文章、且该文章标题中含 *“Lennon”*（同一篇文章同时满足两个条件）的博客，我们会这样写：

```python
Blog.objects.filter(entry__headline__contains="Lennon", entry__pub_date__year=2008)
```

否则，要执行一个更宽松的查询，选出只要*某一篇*文章标题中含 *“Lennon”*、并且*某一篇*文章来自 2008 年的博客，我们会这样写：

```python
Blog.objects.filter(entry__headline__contains="Lennon").filter(
    entry__pub_date__year=2008
)
```

假设只有一个博客既有含 *“Lennon”* 的文章，又有 2008 年的文章，但那些 2008 年的文章没有一篇含 *“Lennon”*。第一个查询不会返回任何博客，但第二个查询会返回那一个博客。（这是因为第二个过滤器选中的文章可能和第一个过滤器中的文章不是同一篇。我们对 `Blog` 项逐个过滤器语句进行过滤，而不是对 `Entry` 项。）简而言之，如果每个条件都需要匹配同一个关联对象，那么每个条件都应包含在单次 [`filter()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.filter) 调用中。

> **注意**
>
> 由于第二个（更宽松的）查询串联了多个过滤器，它会对主模型执行多次连接，可能产生重复项。
>
> ```pycon
> >>> from datetime import date
> >>> beatles = Blog.objects.create(name="Beatles Blog")
> >>> pop = Blog.objects.create(name="Pop Music Blog")
> >>> Entry.objects.create(
> ...     blog=beatles,
> ...     headline="New Lennon Biography",
> ...     pub_date=date(2008, 6, 1),
> ... )
> <Entry: New Lennon Biography>
> >>> Entry.objects.create(
> ...     blog=beatles,
> ...     headline="New Lennon Biography in Paperback",
> ...     pub_date=date(2009, 6, 1),
> ... )
> <Entry: New Lennon Biography in Paperback>
> >>> Entry.objects.create(
> ...     blog=pop,
> ...     headline="Best Albums of 2008",
> ...     pub_date=date(2008, 12, 15),
> ... )
> <Entry: Best Albums of 2008>
> >>> Entry.objects.create(
> ...     blog=pop,
> ...     headline="Lennon Would Have Loved Hip Hop",
> ...     pub_date=date(2020, 4, 1),
> ... )
> <Entry: Lennon Would Have Loved Hip Hop>
> >>> Blog.objects.filter(
> ...     entry__headline__contains="Lennon",
> ...     entry__pub_date__year=2008,
> ... )
> <QuerySet [<Blog: Beatles Blog>]>
> >>> Blog.objects.filter(
> ...     entry__headline__contains="Lennon",
> ... ).filter(
> ...     entry__pub_date__year=2008,
> ... )
> <QuerySet [<Blog: Beatles Blog>, <Blog: Beatles Blog>, <Blog: Pop Music Blog]>
> ```

> **注意**
>
> 如上所述，[`filter()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.filter) 对于跨多值关系查询的行为，在 [`exclude()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.exclude) 中并没有等价实现。相反，单次 [`exclude()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.exclude) 调用中的条件不一定指向同一条项。
>
> 例如，下面的查询会排除那些*既*有标题中含 *“Lennon”* 的文章、*又*有 2008 年发表的文章的博客：
>
> ```python
> Blog.objects.exclude(
>     entry__headline__contains="Lennon",
>     entry__pub_date__year=2008,
> )
> ```
>
> 然而，与使用 [`filter()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.filter) 时的行为不同，这不会根据同时满足两个条件的文章来限制博客。要做到这一点，也就是选出所有不包含 2008 年发表的、含 *“Lennon”* 的文章的博客，你需要执行两次查询：
>
> ```python
> Blog.objects.exclude(
>     entry__in=Entry.objects.filter(
>         headline__contains="Lennon",
>         pub_date__year=2008,
>     ),
> )
> ```

### 过滤器可以引用模型上的字段

到目前为止给出的例子中，我们构造的过滤器都是把模型字段的值与常量进行比较。但如果你想把一个模型字段的值与同一个模型上的另一个字段比较呢？

Django 提供了 [F() 表达式](https://docs.djangoproject.com/en/6.1/ref/models/expressions/#f-expressions) 来支持这类比较。`F()` 的实例在查询中充当对模型字段的引用。这些引用随后可以用在查询过滤器中，比较同一模型实例上两个不同字段的值。

例如，要找出所有评论数多于 pingback 数的博客文章，我们构造一个 `F()` 对象引用 pingback 计数，并在查询中使用该 `F()` 对象：

```pycon
>>> from django.db.models import F
>>> Entry.objects.filter(number_of_comments__gt=F("number_of_pingbacks"))
```

Django 支持在 `F()` 对象上使用加、减、乘、除、取模和幂运算，既可以与常量运算，也可以与其他 `F()` 对象运算。要找出所有评论数超过 pingback 数*两倍*的博客文章，我们修改查询：

```pycon
>>> Entry.objects.filter(number_of_comments__gt=F("number_of_pingbacks") * 2)
```

要找出所有评分小于 pingback 计数与评论计数之和的条目，我们会发出这样一条查询：

```pycon
>>> Entry.objects.filter(rating__lt=F("number_of_comments") + F("number_of_pingbacks"))
```

你还可以在 `F()` 对象中使用双下划线记法跨关系。带双下划线的 `F()` 对象会引入访问关联对象所需的任何连接。例如，要获取所有作者名与博客名相同的条目，我们可以发出这样的查询：

```pycon
>>> Entry.objects.filter(authors__name=F("blog__name"))
```

对于日期和日期/时间字段，你可以加或减一个 [`timedelta`](https://docs.python.org/3/library/datetime.html#datetime.timedelta) 对象。下面会返回所有在发布后超过 3 天才被修改的条目：

```pycon
>>> from datetime import timedelta
>>> Entry.objects.filter(mod_date__gt=F("pub_date") + timedelta(days=3))
```

`F()` 对象通过 `.bitand()`、`.bitor()`、`.bitxor()`、`.bitrightshift()` 和 `.bitleftshift()` 支持位运算。例如：

```pycon
>>> F("somefield").bitand(16)
```

> **Oracle**
>
> Oracle 不支持按位异或运算。

### 表达式可以引用转换

Django 支持在表达式中使用转换。

例如，要找出所有发布年份与其最后修改年份相同的 `Entry` 对象：

```pycon
>>> from django.db.models import F
>>> Entry.objects.filter(pub_date__year=F("mod_date__year"))
```

要找出条目发布的最早年份，我们可以发出这样的查询：

```pycon
>>> from django.db.models import Min
>>> Entry.objects.aggregate(first_published_year=Min("pub_date__year"))
```

下面这个例子找出评分最高的条目的值，以及每年所有条目的评论总数：

```pycon
>>> from django.db.models import OuterRef, Subquery, Sum
>>> Entry.objects.values("pub_date__year").annotate(
...     top_rating=Subquery(
...         Entry.objects.filter(
...             pub_date__year=OuterRef("pub_date__year"),
...         )
...         .order_by("-rating")
...         .values("rating")[:1]
...     ),
...     total_comments=Sum("number_of_comments"),
... )
```

### `pk` 查找快捷方式

为了方便，Django 提供了一个 `pk` 查找快捷方式，它代表“主键”。

在示例 `Blog` 模型中，主键是 `id` 字段，所以下面三条语句是等价的：

```pycon
>>> Blog.objects.get(id__exact=14)  # Explicit form
>>> Blog.objects.get(id=14)  # __exact is implied
>>> Blog.objects.get(pk=14)  # pk implies id__exact
```

`pk` 的用法不限于 `__exact` 查询 —— 任何查询词都可以与 `pk` 组合，以对模型的主键执行查询：

```pycon
# Get blogs entries with id 1, 4 and 7
>>> Blog.objects.filter(pk__in=[1, 4, 7])

# Get all blog entries with id > 14
>>> Blog.objects.filter(pk__gt=14)
```

`pk` 查找也能跨连接工作。例如，下面三条语句是等价的：

```pycon
>>> Entry.objects.filter(blog__id__exact=3)  # Explicit form
>>> Entry.objects.filter(blog__id=3)  # __exact is implied
>>> Entry.objects.filter(blog__pk=3)  # __pk implies __id__exact
```

### 转义 `LIKE` 语句中的百分号和下划线

等同于 `LIKE` SQL 语句的字段查找（`iexact`、`contains`、`icontains`、`startswith`、`istartswith`、`endswith` 和 `iendswith`）会自动转义 `LIKE` 语句中使用的两个特殊字符 —— 百分号和下划线。（在 `LIKE` 语句中，百分号表示多字符通配符，下划线表示单字符通配符。）

这意味着一切应该直观地工作，抽象不会泄漏。例如，要获取所有包含百分号的条目，就像使用其他任何字符一样使用百分号：

```pycon
>>> Entry.objects.filter(headline__contains="%")
```

Django 会为你处理引号；生成的 SQL 看起来像这样：

```sql
SELECT ... WHERE headline LIKE '%\%%';
```

下划线也是如此。百分号和下划线都会对你透明地处理。

### 缓存与 `QuerySet`

每个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 都包含一个缓存，以尽量减少数据库访问。理解它如何工作能让你写出最高效的代码。

在一个新创建的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 中，缓存是空的。当 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 第一次被求值时 —— 因而发生了一次数据库查询 —— Django 会把查询结果保存在该 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 的缓存中，并返回被显式请求的结果（例如，如果正在迭代该 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)，则返回下一个元素）。之后对该 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 的求值会复用缓存的结果。

请牢记这种缓存行为，因为如果你不正确使用 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)，它可能会咬你一口。例如，下面这段代码会创建两个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet)，对它们求值，然后把它们丢掉：

```pycon
>>> print([e.headline for e in Entry.objects.all()])
>>> print([e.pub_date for e in Entry.objects.all()])
```

这意味着同一条数据库查询会执行两次，实际上使数据库负载翻倍。此外，这两个列表还可能不包含相同的数据库记录，因为在两次请求之间的那一瞬间，可能有一个 `Entry` 被添加或删除。

要避免这个问题，请保存 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 并复用它：

```pycon
>>> queryset = Entry.objects.all()
>>> print([p.headline for p in queryset])  # Evaluate the query set.
>>> print([p.pub_date for p in queryset])  # Reuse the cache from the evaluation.
```

#### `QuerySet` 不被缓存的情况

查询集并不总是缓存其结果。当只对查询集的*一部分*求值时，会检查缓存，但如果缓存未填充，那么后续查询返回的项不会被缓存。具体来说，这意味着使用数组切片或索引[限制查询集](#limiting-querysets)不会填充缓存。

例如，反复获取查询集对象中的某个索引，每次都会查询数据库：

```pycon
>>> queryset = Entry.objects.all()
>>> print(queryset[5])  # Queries the database
>>> print(queryset[5])  # Queries the database again
```

然而，如果整个查询集已经被求值，那么会改为检查缓存：

```pycon
>>> queryset = Entry.objects.all()
>>> [entry for entry in queryset]  # Queries the database
>>> print(queryset[5])  # Uses cache
>>> print(queryset[5])  # Uses cache
```

下面是其他一些会导致整个查询集被求值、从而填充缓存的示例：

```pycon
>>> [entry for entry in queryset]
>>> bool(queryset)
>>> entry in queryset
>>> list(queryset)
```

> **注意**
>
> 仅仅打印查询集并不会填充缓存。这是因为对 `__repr__()` 的调用只返回整个查询集的一个切片。

## 异步查询

如果你在编写异步视图或异步代码，就不能完全按上面描述的方式使用 ORM 做查询，因为无法从异步代码中调用*阻塞式*的同步代码——那会阻塞事件循环（更可能的情况是，Django 会察觉并抛出 `SynchronousOnlyOperation` 来阻止它发生）。

幸运的是，你可以使用 Django 的异步查询 API 完成许多查询。每个可能阻塞的方法——例如 `get()` 或 `delete()`——都有一个异步版本（`aget()` 或 `adelete()`），而在遍历结果时，你可以改用异步迭代（`async for`）。

### 查询迭代

遍历查询的默认方式——用 `for`——会在后台产生一条阻塞的数据库查询，因为 Django 会在迭代时加载结果。为解决这个问题，你可以换成 `async for`：

```python
async for entry in Authors.objects.filter(name__startswith="A"):
    ...
```

请注意，你也不能做其他可能遍历查询集的操作，例如用 `list()` 包住它以强制求值（如果你愿意，可以在推导式中使用 `async for`）。

因为 `filter()` 和 `exclude()` 这类 `QuerySet` 方法并不真正执行查询——它们只是把查询集设置为在被遍历时执行——所以你可以在异步代码中自由使用它们。关于哪些方法可以继续这样使用、哪些有异步版本，请阅读下一节。

### `QuerySet` 与管理器方法

管理器与查询集上的某些方法——例如 `get()` 和 `first()`——会强制求值查询集，属于阻塞方法。而像 `filter()` 和 `exclude()` 这样的方法不会强制求值，因此可以在异步代码中安全运行。但你怎么区分它们呢？

虽然你可以四处翻查看看有没有以 `a` 为前缀的方法版本（例如我们有 `aget()` 但没有 `afilter()`），但还有一种更合乎逻辑的办法——在 [QuerySet 参考](https://docs.djangoproject.com/en/6.1/ref/models/querysets/) 中查明它属于哪一类方法。

在那里，你会发现 QuerySet 上的方法被分为两节：

- *返回新查询集的方法*：这些是非阻塞方法，没有异步版本。你可以在任何场合自由使用它们，但在使用 [`defer()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.defer)、[`only()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.only) 或 [`fetch_mode()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.fetch_mode) 之前，要理解[不得使用延迟查询](#no-deferred-queries)这一限制。
- *不返回查询集的方法*：这些是阻塞方法，有异步版本——每个方法的异步名称都在其文档中注明，不过我们的标准做法是加上 `a` 前缀。

借助这一区分，你可以判断何时需要使用异步版本、何时不需要。例如，下面是一个有效的异步查询：

```python
user = await User.objects.filter(username=my_input).afirst()
```

`filter()` 返回查询集，因此在异步环境中继续链式调用它没有问题；而 `first()` 会对查询集求值并返回一个模型实例——因此我们改用 `afirst()`，并在整个表达式前面加上 `await`，以便以异步友好的方式调用它。

> **注意**
>
> 如果你忘记加上 `await` 部分，可能会看到 *“coroutine object has no attribute x”* 这样的错误，或者本该是模型实例的地方出现 *“<coroutine …>”* 字符串。如果你看到了这些，说明你在某处漏了 `await`，无法把这个协程转换为真正的值。

### 没有延迟查询

关系默认是延迟的。如果 `blog` 关系没有被预取，在异步求值查询集期间访问 `entry.blog` 会尝试一条阻塞的数据库查询，从而抛出 `SynchronousOnlyOperation`。（类似的限制也适用于通过 `defer()` 或 `only()` 延迟的字段。）要避免这种情况，请参阅[相关对象](#topics-db-queries-related)中关于预取的建议。

### 事务

异步查询和更新目前**不**支持事务。你会发现，试图使用事务会抛出 `SynchronousOnlyOperation`。

如果你希望使用事务，我们建议你把 ORM 代码写在单独的同步函数里，然后用 `sync_to_async` 调用它——更多内容请参阅[异步支持](../../async/index.md)。

## 查询 `JSONField`

[`JSONField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.JSONField) 中的查找实现有所不同，主要是因为存在键变换（key transform）。为了演示，我们将使用下面这个示例模型：

```python
from django.db import models

class Dog(models.Model):
    name = models.CharField(max_length=200)
    data = models.JSONField(null=True)

    def __str__(self):
        return self.name
```

### 存储和查询 `None`

与其他字段一样，把 `None` 作为字段的值存储，会将其存为 SQL `NULL`。虽然并不推荐，但确实可以通过 [`JSONNull()`](https://docs.djangoproject.com/en/6.1/ref/models/expressions/#django.db.models.JSONNull) 表达式存储 JSON 标量 `null` 而不是 SQL `NULL`。

无论存储的是哪一种值，从数据库中取回时，JSON 标量 `null` 的 Python 表示与 SQL `NULL` 相同，即 `None`。因此，要区分它们可能很难。

这只适用于作为字段顶层值的 `None`。如果 `None` 位于 [`list`](https://docs.python.org/3/builtins/stdtypes.html#list) 或 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict) 内部，它总会被解释为 JSON `null`。

在查询时，[`isnull=True`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-isnull) 用于匹配 SQL `NULL`，而精确匹配 `JSONNull()` 用于匹配 JSON `null`。

自 6.1 版起弃用：在查询中用精确匹配 `None` 来表示 JSON `null` 的做法已弃用。弃用期结束后，它将被解释为 SQL `NULL`。

Django 6.1 中的变更：

新增了 `JSONNull()` 表达式。

```pycon
>>> from django.db.models import JSONNull
>>> Dog.objects.create(name="Max", data=None)  # SQL NULL.
<Dog: Max>
>>> Dog.objects.create(name="Archie", data=JSONNull())  # JSON null.
<Dog: Archie>
>>> Dog.objects.filter(data=None)
...: RemovedInDjango2028Warning: Using None as the right-hand side of an
exact lookup on JSONField to mean JSON scalar 'null' is deprecated. Use
JSONNull() instead (or use the __isnull lookup if you meant SQL NULL).
...
<QuerySet [<Dog: Archie>]>
>>> Dog.objects.filter(data=JSONNull())
<QuerySet [<Dog: Archie>]>
>>> Dog.objects.filter(data__isnull=True)
<QuerySet [<Dog: Max>]>
>>> Dog.objects.filter(data__isnull=False)
<QuerySet [<Dog: Archie>]>
```

除非你确定要与 SQL `NULL` 值打交道，否则请考虑设置 `null=False` 并为空值提供合适的默认值，例如 `default=dict`。

> **注意**
>
> 存储 JSON 标量 `null` 并不违反 [`null=False`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.Field.null)。

> **在 JSON 数据内部存储 JSON `null`**
>
> 虽然 [`JSONNull()`](https://docs.djangoproject.com/en/6.1/ref/models/expressions/#django.db.models.JSONNull) 可以用于 [`jsonfield.key`](#std-fieldlookup-jsonfield.key) 精确查找，但它无法存进打算保存到 `JSONField` 中的 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict) 或 [`list`](https://docs.python.org/3/builtins/stdtypes.html#list) 实例里，除非使用自定义编码器。如果你不想使用自定义编码器，请改用 `None`。

### 键、索引与路径变换

要基于给定的字典键进行查询，请把该键用作查找名：

```pycon
>>> Dog.objects.create(
...     name="Rufus",
...     data={
...         "breed": "labrador",
...         "owner": {
...             "name": "Bob",
...             "other_pets": [
...                 {
...                     "name": "Fishy",
...                 }
...             ],
...         },
...     },
... )
<Dog: Rufus>
>>> Dog.objects.create(name="Meg", data={"breed": "collie", "owner": None})
<Dog: Meg>
>>> Dog.objects.filter(data__breed="collie")
<QuerySet [<Dog: Meg>]>
```

要查询某个键是否为 JSON `null`，可以使用 `None` 或 [`JSONNull()`](https://docs.djangoproject.com/en/6.1/ref/models/expressions/#django.db.models.JSONNull)。

```pycon
>>> Dog.objects.filter(data__owner=None)
<Dog: Meg>
>>> Dog.objects.filter(data__owner=JSONNull())
<Dog: Meg>
```

多个键可以串联起来构成路径查找：

```pycon
>>> Dog.objects.filter(data__owner__name="Bob")
<QuerySet [<Dog: Rufus>]>
```

如果键是整数，它会被解释为数组中的索引变换：

```pycon
>>> Dog.objects.filter(data__owner__other_pets__0__name="Fishy")
<QuerySet [<Dog: Rufus>]>
```

如果键是负整数，它不能直接用在过滤关键字中，但你仍然可以用字典解包把它用在查询里：

```pycon
>>> Dog.objects.filter(**{"data__owner__other_pets__-1__name": "Fishy"})
<QuerySet [<Dog: Rufus>]>
```

> **MySQL、MariaDB 和 Oracle < 21c**
>
> 不支持负的 JSON 数组索引。

Django 6.0 中的变更：

新增了对负 JSON 数组索引的 SQLite 支持。

Django 6.1 中的变更：

新增了对负 JSON 数组索引的 Oracle 21c+ 支持。

> **类似整数的字典键**
>
> 在 JSON 中，字典键始终是字符串，但它们可以由数字组成（例如 `{"0": "value"}`）。因为 Django 会把任何整数键解释为索引变换，所以查询那些可被解析为整数的字典键（例如 `data__0="value"`）是不受支持的，也不会匹配。
>
> 虽然在 PostgreSQL 上串联后续查找（例如 `data__0__nested`）可能有效，但这种行为无法移植到其他数据库后端。

如果你想用来查询的键与另一个查找的名称冲突，请改用 [`contains`](#std-fieldlookup-jsonfield.contains) 查找。

要查询缺失的键，请使用 `isnull` 查找：

```pycon
>>> Dog.objects.create(name="Shep", data={"breed": "collie"})
<Dog: Shep>
>>> Dog.objects.filter(data__owner__isnull=True)
<QuerySet [<Dog: Shep>]>
```

> **注意**
>
> 上面给出的查找示例隐含使用了 [`exact`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-exact) 查找。键、索引与路径变换也可以与下列查找串联使用：[`icontains`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-icontains)、[`endswith`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-endswith)、[`iendswith`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-iendswith)、[`iexact`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-iexact)、[`regex`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-regex)、[`iregex`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-iregex)、[`startswith`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-startswith)、[`istartswith`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-istartswith)、[`lt`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-lt)、[`lte`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-lte)、[`gt`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-gt) 和 [`gte`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-gte)，也可以与[包含与键查找](#containment-and-key-lookups)串联。

#### `KT()` 表达式

**class KT(*lookup*)**

表示 [`JSONField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.JSONField) 的键、索引或路径变换的文本值。你可以在 `lookup` 中使用双下划线记法来串联字典键变换和索引变换。

例如：

```pycon
>>> from django.db.models.fields.json import KT
>>> Dog.objects.create(
...     name="Shep",
...     data={
...         "owner": {"name": "Bob"},
...         "breed": ["collie", "lhasa apso"],
...     },
... )
<Dog: Shep>
>>> Dog.objects.annotate(
...     first_breed=KT("data__breed__1"), owner_name=KT("data__owner__name")
... ).filter(first_breed__startswith="lhasa", owner_name="Bob")
<QuerySet [<Dog: Shep>]>
```

> **注意**
>
> 由于键路径查询的工作方式，[`exclude()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.exclude) 和 [`filter()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.filter) 并不保证产生穷尽的结果集。如果你希望包含没有该路径的对象，请加上 `isnull` 查找。

> **警告**
>
> 由于 JSON 对象中的任何字符串都可能是键，下面未列出的任何查找都会被解释为键查找。不会抛出任何错误。请特别小心拼写错误，并始终检查查询是否按你的意图工作。

> **MariaDB 和 Oracle 用户**
>
> 对键、索引或路径变换使用 [`order_by()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.order_by) 时，会使用值的字符串表示来对对象排序。这是因为 MariaDB 和 Oracle Database 没有提供把 JSON 值转换为其等价 SQL 值的函数。

> **Oracle 用户**
>
> 在 Oracle Database 上，在 [`exclude()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.exclude) 查询中使用 `None` 作为查找值，会返回在该路径上值不为 `null` 的对象，也包括没有该路径的对象。在其他数据库后端上，该查询会返回具有该路径且值不为 `null` 的对象。

> **PostgreSQL 用户**
>
> 在 PostgreSQL 上，如果只使用一个键或索引，则使用 SQL 运算符 `->`。如果使用多个运算符，则使用 `#>` 运算符。

> **SQLite 用户**
>
> 在 SQLite 上，`"true"`、`"false"` 和 `"null"` 字符串值将分别始终被解释为 `True`、`False` 和 JSON `null`。

### 包含与键查找

#### `contains`

[`contains`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#std-fieldlookup-contains) 查找在 `JSONField` 上被重写了。返回的对象是那些给定的键值对 `dict` 全部包含在字段顶层的对象。例如：

```pycon
>>> Dog.objects.create(name="Rufus", data={"breed": "labrador", "owner": "Bob"})
<Dog: Rufus>
>>> Dog.objects.create(name="Meg", data={"breed": "collie", "owner": "Bob"})
<Dog: Meg>
>>> Dog.objects.create(name="Fred", data={})
<Dog: Fred>
>>> Dog.objects.create(
...     name="Merry", data={"breed": "pekingese", "tricks": ["fetch", "dance"]}
... )
>>> Dog.objects.filter(data__contains={"owner": "Bob"})
<QuerySet [<Dog: Rufus>, <Dog: Meg>]>
>>> Dog.objects.filter(data__contains={"breed": "collie"})
<QuerySet [<Dog: Meg>]>
>>> Dog.objects.filter(data__contains={"tricks": ["dance"]})
<QuerySet [<Dog: Merry>]>
```

> **Oracle 和 SQLite**
>
> Oracle 和 SQLite 不支持 `contains`。

#### `contained_by`

这是 [`contains`](#std-fieldlookup-jsonfield.contains) 查找的逆操作——返回的对象是那些对象上的键值对是所传入值中键值对的子集的对象。例如：

```pycon
>>> Dog.objects.create(name="Rufus", data={"breed": "labrador", "owner": "Bob"})
<Dog: Rufus>
>>> Dog.objects.create(name="Meg", data={"breed": "collie", "owner": "Bob"})
<Dog: Meg>
>>> Dog.objects.create(name="Fred", data={})
<Dog: Fred>
>>> Dog.objects.create(
...     name="Merry", data={"breed": "pekingese", "tricks": ["fetch", "dance"]}
... )
>>> Dog.objects.filter(data__contained_by={"breed": "collie", "owner": "Bob"})
<QuerySet [<Dog: Meg>, <Dog: Fred>]>
>>> Dog.objects.filter(data__contained_by={"breed": "collie"})
<QuerySet [<Dog: Fred>]>
>>> Dog.objects.filter(
...     data__contained_by={"breed": "pekingese", "tricks": ["dance", "fetch", "hug"]}
... )
<QuerySet [<Dog: Merry>, <Dog: Fred>]>
```

> **Oracle 和 SQLite**
>
> Oracle 和 SQLite 不支持 `contained_by`。

#### `has_key`

返回给定键位于数据顶层的对象。例如：

```pycon
>>> Dog.objects.create(name="Rufus", data={"breed": "labrador"})
<Dog: Rufus>
>>> Dog.objects.create(name="Meg", data={"breed": "collie", "owner": "Bob"})
<Dog: Meg>
>>> Dog.objects.filter(data__has_key="owner")
<QuerySet [<Dog: Meg>]>
```

#### `has_keys`

返回所有给定键都位于数据顶层的对象。例如：

```pycon
>>> Dog.objects.create(name="Rufus", data={"breed": "labrador"})
<Dog: Rufus>
>>> Dog.objects.create(name="Meg", data={"breed": "collie", "owner": "Bob"})
<Dog: Meg>
>>> Dog.objects.filter(data__has_keys=["breed", "owner"])
<QuerySet [<Dog: Meg>]>
```

#### `has_any_keys`

返回任一给定键位于数据顶层的对象。例如：

```pycon
>>> Dog.objects.create(name="Rufus", data={"breed": "labrador"})
<Dog: Rufus>
>>> Dog.objects.create(name="Meg", data={"owner": "Bob"})
<Dog: Meg>
>>> Dog.objects.filter(data__has_any_keys=["owner", "breed"])
<QuerySet [<Dog: Rufus>, <Dog: Meg>]>
```

## 使用 `Q` 对象进行复杂查找

关键字参数查询——在 [`filter()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.filter) 等之中——会被“与”在一起。如果你需要执行更复杂的查询（例如带有 `OR` 语句的查询），可以使用 [Q() 对象](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#q-objects)。

[Q 对象](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#q-objects)（`django.db.models.Q`）是用于封装一组关键字参数的对象。这些关键字参数的指定方式与上面的“字段查找”中相同。

例如，这个 `Q` 对象封装了单个 `LIKE` 查询：

```python
from django.db.models import Q

Q(question__startswith="What")
```

`Q` 对象可以用 `&`、`|` 和 `^` 运算符组合。当对两个 `Q` 对象使用运算符时，会生成一个新的 `Q` 对象。

例如，下面这条语句生成一个单独的 `Q` 对象，它表示两个 `"question__startswith"` 查询的“或”：

```python
Q(question__startswith="Who") | Q(question__startswith="What")
```

这等价于下面的 SQL `WHERE` 子句：

```sql
WHERE question LIKE 'Who%' OR question LIKE 'What%'
```

你可以用 `&`、`|` 和 `^` 运算符组合 `Q` 对象并配合括号分组，从而构成任意复杂的语句。此外，`Q` 对象可以用 `~` 运算符取反，从而实现把普通查询与取反（`NOT`）查询组合起来的联合查找：

```python
Q(question__startswith="Who") | ~Q(pub_date__year=2005)
```

每个接受关键字参数的查找函数（例如 [`filter()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.filter)、[`exclude()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.exclude)、[`get()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.get)）也可以接受一个或多个 `Q` 对象作为位置（非命名）参数。如果你给查找函数传入多个 `Q` 对象参数，这些参数会被“与”在一起。例如：

```python
Poll.objects.get(
    Q(question__startswith="Who"),
    Q(pub_date=date(2005, 5, 2)) | Q(pub_date=date(2005, 5, 6)),
)
```

……大致翻译成如下 SQL：

```sql
SELECT * from polls WHERE question LIKE 'Who%'
    AND (pub_date = '2005-05-02' OR pub_date = '2005-05-06')
```

查找函数可以混用 `Q` 对象和关键字参数。传给查找函数的所有参数（无论是关键字参数还是 `Q` 对象）都会被“与”在一起。不过，如果提供了 `Q` 对象，它必须位于任何关键字参数定义之前。例如：

```python
Poll.objects.get(
    Q(pub_date=date(2005, 5, 2)) | Q(pub_date=date(2005, 5, 6)),
    question__startswith="Who",
)
```

……会是一个有效查询，等价于前面的例子；而：

```python
# INVALID QUERY
Poll.objects.get(
    question__startswith="Who",
    Q(pub_date=date(2005, 5, 2)) | Q(pub_date=date(2005, 5, 6)),
)
```

……则无效。

> **另见**
>
> Django 单元测试中的[“或”查找示例](https://github.com/django/django/blob/main/tests/or_lookups/tests.py)展示了 `Q` 的一些可能用法。

## 比较对象

要比较两个模型实例，请使用标准的 Python 比较运算符，即双等号：`==`。在后台，它比较两个模型的主键值。

使用上面的 `Entry` 示例，下面两条语句是等价的：

```pycon
>>> some_entry == other_entry
>>> some_entry.id == other_entry.id
```

如果模型的主键不叫 `id`，那也没问题。比较时始终使用主键，无论它叫什么名字。例如，如果模型的主键字段叫 `name`，下面这两条语句是等价的：

```pycon
>>> some_obj == other_obj
>>> some_obj.name == other_obj.name
```

## 删除对象

删除方法很方便地就叫 [`delete()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.delete)。该方法立即删除对象，并返回被删除对象的数量以及一个按对象类型统计删除数量的字典。例如：

```pycon
>>> e.delete()
(1, {'blog.Entry': 1})
```

你也可以批量删除对象。每个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 都有一个 [`delete()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.delete) 方法，它会删除该 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 的所有成员。

例如，下面这行代码删除 `pub_date` 年份为 2005 的所有 `Entry` 对象：

```pycon
>>> Entry.objects.filter(pub_date__year=2005).delete()
(5, {'webapp.Entry': 5})
```

请记住，只要可能，这一操作会纯粹用 SQL 执行，因此各个对象实例的 `delete()` 方法在此过程中不一定会被调用。如果你在模型类上提供了自定义的 `delete()` 方法并希望它被调用，你需要“手工”删除该模型的实例（例如遍历 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 并逐个对象调用 `delete()`），而不是使用 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 的批量 [`delete()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.delete) 方法。

当 Django 删除一个对象时，默认会模拟 SQL 约束 `ON DELETE CASCADE` 的行为——换句话说，任何指向待删除对象的外键所对应的对象都会随之被删除。例如：

```python
b = Blog.objects.get(pk=1)
# This will delete the Blog and all of its Entry objects.
b.delete()
```

这种级联行为可以通过 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey) 的 [`on_delete`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey.on_delete) 参数自定义。

注意，[`delete()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.delete) 是唯一没有暴露在 [`Manager`](../managers/index.md#django.db.models.Manager) 之上的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 方法。这是一种安全机制，防止你不小心写出 `Entry.objects.delete()` 而删除*所有*条目。如果你*确实*想删除所有对象，就必须显式请求一个完整的查询集：

```python
Entry.objects.all().delete()
```

## 复制模型实例

虽然 Python 没有内置复制模型实例的方法，但可以轻松地创建一个所有字段值都被复制的新实例。最简单的情况下，你可以把 `pk` 设为 `None`，并把 [`_state.adding`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model._state) 设为 `True`。使用我们的博客示例：

```python
blog = Blog(name="My blog", tagline="Blogging is easy")
blog.save()  # blog.pk == 1

blog.pk = None
blog._state.adding = True
blog.save()  # blog.pk == 2
```

如果你使用继承，事情会变得更复杂。考虑 `Blog` 的一个子类：

```python
class ThemeBlog(Blog):
    theme = models.CharField(max_length=200)

django_blog = ThemeBlog(name="Django", tagline="Django is easy", theme="python")
django_blog.save()  # django_blog.pk == 3
```

由于继承的工作方式，你必须把 `pk` 和 `id` 都设为 `None`，并把 `_state.adding` 设为 `True`：

```python
django_blog.pk = None
django_blog.id = None
django_blog._state.adding = True
django_blog.save()  # django_blog.pk == 4
```

这个过程不会复制不属于模型数据库表的关系。例如，`Entry` 有一个指向 `Author` 的 `ManyToManyField`。复制条目之后，你必须为新条目设置多对多关系：

```python
entry = Entry.objects.all()[0]  # some previous entry
old_authors = entry.authors.all()
entry.pk = None
entry._state.adding = True
entry.save()
entry.authors.set(old_authors)
```

对于 `OneToOneField`，你必须复制关联对象并把它赋给新对象的字段，以避免违反一对一唯一约束。例如，假设 `entry` 已按上面的方式复制完成：

```python
detail = EntryDetail.objects.all()[0]
detail.pk = None
detail._state.adding = True
detail.entry = entry
detail.save()
```

注意，用这种方式无法复制带延迟字段的模型实例，除非给这些字段赋值：

```pycon
>>> blog = Blog.objects.defer("name")[0]
>>> blog.pk = None
>>> blog._state.adding = True
>>> blog.save()
Traceback (most recent call last):
    ...
AttributeError: Cannot retrieve deferred field 'name' from an unsaved model.
>>> blog.name = "Another Blog"
>>> blog.save()
```

## 一次更新多个对象

有时你想把某个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 中所有对象的某个字段设为特定值。你可以用 [`update()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.update) 方法做到这一点。例如：

```python
# Update all the headlines with pub_date in 2007.
Entry.objects.filter(pub_date__year=2007).update(headline="Everything is the same")
```

用这个方法只能设置非关系字段和 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey) 字段。要更新非关系字段，请把新值作为常量提供。要更新 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey) 字段，请把新值设为你想要指向的新模型实例。例如：

```pycon
>>> b = Blog.objects.get(pk=1)

# Change every Entry so that it belongs to this Blog.
>>> Entry.objects.update(blog=b)
```

`update()` 方法立即生效，并返回被查询匹配的行数（如果某些行已经具有新值，这可能不等于实际更新的行数）。对被更新的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 的唯一限制是它只能访问一张数据库表：模型的主表。你可以基于关联字段进行过滤，但只能更新模型主表中的列。例如：

```pycon
>>> b = Blog.objects.get(pk=1)

# Update all the headlines belonging to this Blog.
>>> Entry.objects.filter(blog=b).update(headline="Everything is the same")
```

要注意，`update()` 方法会被直接转换为一条 SQL 语句。它是一种用于直接更新的批量操作。它不会在你的模型上运行任何 [`save()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.save) 方法，也不会发出 `pre_save` 或 `post_save` 信号（这些是调用 [`save()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.save) 的结果），也不遵守 [`auto_now`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.DateField.auto_now) 字段选项。如果你希望保存 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 中的每一项并确保每个实例上都调用了 [`save()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.save) 方法，你不需要任何特殊函数来处理。遍历它们并调用 [`save()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.save) 即可：

```python
for item in my_queryset:
    item.save()
```

对 update 的调用也可以使用 [F() 表达式](https://docs.djangoproject.com/en/6.1/ref/models/expressions/#f-expressions)基于模型中另一个字段的值来更新某个字段。这对于根据当前值递增计数器特别有用。例如，要把博客中每个条目的 pingback 计数加一：

```pycon
>>> Entry.objects.update(number_of_pingbacks=F("number_of_pingbacks") + 1)
```

然而，与在过滤和排除子句中使用的 `F()` 对象不同，在 update 中使用 `F()` 对象时不能引入连接——你只能引用被更新模型本地的字段。如果你试图用 `F()` 对象引入连接，会抛出 `FieldError`：

```pycon
# This will raise a FieldError
>>> Entry.objects.update(headline=F("blog__name"))
```

## 相关对象

当你在模型中定义一个关系（使用 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey)、[`OneToOneField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.OneToOneField) 或 [`ManyToManyField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ManyToManyField)）时，模型类的实例就会获得用于访问相关对象的访问器属性。

例如，使用本页顶部的模型，`Entry` 对象 `e` 可以通过它的 `blog` 属性访问与之关联的 `Blog` 对象：`e.blog`。

（在后台，这一功能由 Python 的[描述符](https://docs.python.org/3/howto/descriptor.html)实现。这其实不应该影响你，但我们还是在这里为好奇的读者指出来。）

Django 还为关系的“另一端”创建 API 访问器——即从关联模型指回定义关系的模型的链接。例如，`Blog` 对象 `b` 有一个管理器，它在 `entry_set` 属性中返回所有相关的 `Entry` 对象：`b.entry_set.all()`。

这些访问器可以通过 `QuerySet` 方法 [`select_related()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.select_related) 或 [`prefetch_related()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.prefetch_related) 预取。如果没有预取，访问时会通过模型的[获取模式](../fetch-modes/index.md)触发按需获取。

本节的所有示例都使用本页顶部定义的示例模型 `Blog`、`Author` 和 `Entry`。

### 一对多关系

#### 正向

如果模型有一个 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey)，该模型的实例就可以通过模型的一个属性访问相关的（外键所指的）对象。

示例：

```pycon
>>> e = Entry.objects.get(id=2)
>>> e.blog  # Returns the related Blog object.
```

你可以通过外键属性获取和设置。如你所料，对外键的修改在你调用 [`save()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.save) 之前不会保存到数据库。示例：

```pycon
>>> e = Entry.objects.get(id=2)
>>> e.blog = some_blog
>>> e.save()
```

如果 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey) 字段设置了 `null=True`（即允许 `NULL` 值），你可以赋值为 `None` 来移除该关系。示例：

```pycon
>>> e = Entry.objects.get(id=2)
>>> e.blog = None
>>> e.save()  # "UPDATE blog_entry SET blog_id = NULL ...;"
```

对一对多关系的正向访问会在第一次访问相关对象时被缓存。对同一个对象实例上外键的后续访问会使用缓存。示例：

```pycon
>>> e = Entry.objects.get(id=2)
>>> print(e.blog)  # Hits the database to retrieve the associated Blog.
>>> print(e.blog)  # Doesn't hit the database; uses cached version.
```

注意，[`select_related()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.select_related) [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 方法会递归地预先填充所有一对多关系的缓存。示例：

```pycon
>>> e = Entry.objects.select_related().get(id=2)
>>> print(e.blog)  # Doesn't hit the database; uses cached version.
>>> print(e.blog)  # Doesn't hit the database; uses cached version.
```

#### “反向”跟随关系

如果模型有一个 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey)，外键模型的实例就可以访问一个 [`Manager`](../managers/index.md#django.db.models.Manager)，该管理器返回第一个模型的所有实例。默认情况下，这个 [`Manager`](../managers/index.md#django.db.models.Manager) 名为 `FOO_set`，其中 `FOO` 是源模型名的小写形式。这个 [`Manager`](../managers/index.md#django.db.models.Manager) 返回 `QuerySet` 实例，可以像上面“检索对象”一节所述那样进行过滤和操作。

示例：

```pycon
>>> b = Blog.objects.get(id=1)
>>> b.entry_set.all()  # Returns all Entry objects related to Blog.

# b.entry_set is a Manager that returns QuerySets.
>>> b.entry_set.filter(headline__contains="Lennon")
>>> b.entry_set.count()
```

你可以在 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey) 定义中设置 [`related_name`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey.related_name) 参数来覆盖 `FOO_set` 这个名称。例如，如果把 `Entry` 模型改成 `blog = ForeignKey(Blog, on_delete=models.CASCADE,
related_name='entries')`，上面的示例代码就会变成这样：

```pycon
>>> b = Blog.objects.get(id=1)
>>> b.entries.all()  # Returns all Entry objects related to Blog.

# b.entries is a Manager that returns ``QuerySet`` instances.
>>> b.entries.filter(headline__contains="Lennon")
>>> b.entries.count()
```

#### 使用自定义反向管理器

默认情况下，用于反向关系的 [`RelatedManager`](https://docs.djangoproject.com/en/6.1/ref/models/relations/#django.db.models.fields.related.RelatedManager) 是该模型[默认管理器](../managers/index.md#manager-names)的子类。如果你希望为某个查询指定不同的管理器，可以使用下面的语法：

```python
from django.db import models

class Entry(models.Model):
    # ...
    objects = models.Manager()  # Default Manager
    entries = EntryManager()  # Custom Manager

b = Blog.objects.get(id=1)
b.entry_set(manager="entries").all()
```

如果 `EntryManager` 在其 `get_queryset()` 方法中执行了默认过滤，那么该过滤会应用到 `all()` 调用上。

指定自定义反向管理器还使你能够调用它的自定义方法：

```python
b.entry_set(manager="entries").is_published()
```

> **与预取的交互**
>
> 对反向关系调用 [`prefetch_related()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.prefetch_related) 时，会使用默认管理器。如果你想用自定义反向管理器预取相关对象，请使用 [`Prefetch()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.Prefetch)。例如：
>
> ```python
> from django.db.models import Prefetch
>
> prefetch_manager = Prefetch("entry_set", queryset=Entry.entries.all())
> Blog.objects.prefetch_related(prefetch_manager)
> ```

#### 处理相关对象的其他方法

除了上面“检索对象”中定义的 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 方法之外，[`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey) 的 [`Manager`](../managers/index.md#django.db.models.Manager) 还有用于处理相关对象集合的额外方法。下面简要介绍每一个方法，完整细节请参阅[相关对象参考](https://docs.djangoproject.com/en/6.1/ref/models/relations/)。

**`add(obj1, obj2, ...)`**

把指定的模型对象添加到相关对象集合中。

**`create(**kwargs)`**

创建一个新对象、保存它，并把它放入相关对象集合中。返回新创建的对象。

**`remove(obj1, obj2, ...)`**

从相关对象集合中移除指定的模型对象。

**`clear()`**

从相关对象集合中移除所有对象。

**`set(objs)`**

替换相关对象的集合。

要指定相关集合的成员，请用对象实例的可迭代对象调用 `set()` 方法。例如，如果 `e1` 和 `e2` 是 `Entry` 实例：

```python
b = Blog.objects.get(id=1)
b.entry_set.set([e1, e2])
```

如果 `clear()` 方法可用，那么在把可迭代对象（本例中是一个列表）中的所有对象添加到集合之前，`entry_set` 中任何先前存在的对象都会被移除。如果 `clear()` 方法*不*可用，可迭代对象中的所有对象都会被添加，而不会移除任何现有元素。

本节描述的每个“反向”操作都会立即对数据库生效。每一次添加、创建和删除都会立即自动保存到数据库。

### 多对多关系

多对多关系的两端都能自动获得访问另一端的 API。这些 API 的工作方式与上面“反向”一对多关系类似。

一个不同之处在于属性命名：定义 [`ManyToManyField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ManyToManyField) 的模型使用该字段本身的属性名，而“反向”模型使用原模型名的小写形式加上 `'_set'`（就像反向一对多关系那样）。

一个例子可以让这一点更易于理解：

```python
e = Entry.objects.get(id=3)
e.authors.all()  # Returns all Author objects for this Entry.
e.authors.count()
e.authors.filter(name__contains="John")

a = Author.objects.get(id=5)
a.entry_set.all()  # Returns all Entry objects for this Author.
```

和 [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey) 一样，[`ManyToManyField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ManyToManyField) 可以指定 [`related_name`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ManyToManyField.related_name)。在上面的例子中，如果 `Entry` 中的 [`ManyToManyField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ManyToManyField) 指定了 `related_name='entries'`，那么每个 `Author` 实例就会有一个 `entries` 属性，而不是 `entry_set`。

与一对多关系的另一个不同之处是：除了模型实例之外，多对多关系上的 `add()`、`set()` 和 `remove()` 方法还接受主键值。例如，如果 `e1` 和 `e2` 是 `Entry` 实例，那么下面这些 `set()` 调用的效果完全相同：

```python
a = Author.objects.get(id=5)
a.entry_set.set([e1, e2])
a.entry_set.set([e1.pk, e2.pk])
```

#### 在多对多关系上过滤

在多对多关系上调用 `filter()` 时，要注意 `Entry` 到中间模型再到 `Author` 之间的连接只执行一次，从而产生一个限制性的、也就是“粘滞的”（sticky）过滤。考虑下面的例子：

```pycon
>>> from datetime import date
>>> batucada = Blog.objects.create(name="Batucada Blog")
>>> e = Entry.objects.create(
...     blog=batucada,
...     headline="Supporting social movements with drums",
...     pub_date=date(2019, 6, 14),
... )

>>> gloria = Author.objects.create(name="Gloria")
>>> anna = Author.objects.create(name="Anna")
>>> e.authors.add(gloria, anna)

>>> anna.entry_set.filter(authors__name="Gloria")
<QuerySet []>
```

这个过滤后的查询在寻找由 `anna` 和 `gloria` 共同撰写的博客条目。你会期望它返回条目 `e`。然而，这个遍历 `Entry` 与 `Author` 之间多对多关系的过滤条件却产生了一个空的 `QuerySet`。

由于 `Entry` 到中间模型再到 `Author` 之间的连接只发生一次，被连接模型中的任何单个对象——即一位作者与一个条目之间的关系——都无法满足查询条件（由 `anna` 和 `gloria` 共同撰写的条目）。你可以通过连续串联两次 `filter()` 调用来绕过这一行为，这样会产生两个独立的连接，从而得到更宽松的过滤：

```pycon
>>> anna.entry_set.filter().filter(authors__name="Gloria")
<QuerySet [<Entry: Supporting social movements with drums>]>
```

> **exclude() 也是粘滞的**
>
> 请注意，对于这个例子，[`exclude()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.exclude) 的行为与 [`filter()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.filter) 类似，尽管其实现方式不同。在遍历多对多关系时，它并不会排除由 Gloria 共同撰写的条目 `e`：
>
> ```python
> >>> anna.entry_set.exclude(authors__name="Gloria")
> <QuerySet [<Entry: Supporting social movements with drums>]>
> ```
>
> 当串联第二个 `exclude()` 调用时，会如预期返回空的 `QuerySet`：
>
> ```python
> >>> anna.entry_set.exclude().exclude(authors__name="Gloria")
> <QuerySet []>
> ```
>
> 然而，在其他情况下，[`exclude()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.exclude) 的行为与 [`filter()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.filter) 不同。请参阅上面“跨多值关系”一节中的[说明](#exclude-implementation)。

### 一对一关系

一对一关系与多对一关系非常相似。如果你在模型上定义了 [`OneToOneField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.OneToOneField)，该模型的实例就可以通过模型的一个属性访问相关的对象。

例如：

```python
class EntryDetail(models.Model):
    entry = models.OneToOneField(Entry, on_delete=models.CASCADE)
    details = models.TextField()

ed = EntryDetail.objects.get(id=2)
ed.entry  # Returns the related Entry object.
```

区别出现在“反向”查询中。一对一关系中的关联模型同样可以访问一个 [`Manager`](../managers/index.md#django.db.models.Manager) 对象，但这个 [`Manager`](../managers/index.md#django.db.models.Manager) 代表的是单个对象，而不是对象集合：

```python
e = Entry.objects.get(id=2)
e.entrydetail  # returns the related EntryDetail object
```

如果没有对象被赋给这个关系，Django 会抛出 `DoesNotExist` 异常。

可以像给正向关系赋值那样，把实例赋给反向关系：

```python
e.entrydetail = ed
```

### 反向关系是如何实现的？

其他对象关系映射器要求你在两端都定义关系。Django 的开发者认为这违反了 DRY（Don’t Repeat Yourself，不要重复自己）原则，因此 Django 只要求你在一端定义关系。

但这是如何做到的？一个模型类在那些相关的模型类被加载之前，并不知道有哪些其他模型类与它相关。

答案在于[应用注册表](https://docs.djangoproject.com/en/6.1/ref/applications/#django.apps.apps)。当 Django 启动时，它会导入 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中列出的每个应用，然后导入每个应用内部的 `models` 模块。每当创建新的模型类时，Django 都会向任何相关的模型添加反向关系。如果相关模型尚未被导入，Django 会记录这些关系，并在相关模型最终被导入时再把它们加进去。

因此，把你使用的所有模型都定义在 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中列出的应用里，显得尤为重要。否则，反向关系可能无法正常工作。

### 跨相关对象的查询

涉及相关对象的查询遵循与涉及普通值字段的查询相同的规则。在指定用于匹配的查询值时，你可以使用对象实例本身，也可以使用对象的主键值。

例如，如果你有一个 `id=5` 的 Blog 对象 `b`，下面三个查询是相同的：

```python
Entry.objects.filter(blog=b)  # Query using object instance
Entry.objects.filter(blog=b.id)  # Query using id from instance
Entry.objects.filter(blog=5)  # Query using id directly
```

## 回退到原生 SQL

如果你发现自己需要编写一条对 Django 数据库映射器来说过于复杂的 SQL 查询，可以回退到手写 SQL。Django 提供了几种编写原生 SQL 查询的方式；请参阅[执行原生 SQL 查询](../sql/index.md)。

最后需要指出的是，Django 的数据库层只不过是你数据库的一个接口。你可以通过其他工具、编程语言或数据库框架访问你的数据库；你的数据库没有任何 Django 特有的东西。
