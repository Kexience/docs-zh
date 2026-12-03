---
source_url: https://docs.djangoproject.com/en/6.1/topics/db/fetch-modes/
source_hash: sha256:14877e51ddcbf472374cac7554c8a25333747be0986c3e639ad792e57f6f7fd7
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 获取模式

在 Django 6.1 中新增。

当访问未作为原始查询一部分加载的模型字段时，Django 会从数据库中获取该字段的数据。你可以用**获取模式**自定义这种获取行为，使其更高效，甚至阻止它。

使用 [`QuerySet.fetch_mode()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.fetch_mode) 为 `QuerySet` 获取的模型实例设置获取模式：

```python
from django.db import models

books = Book.objects.fetch_mode(models.FETCH_PEERS)
```

获取模式适用于：

- [`ForeignKey`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.ForeignKey) 字段
- [`OneToOneField`](https://docs.djangoproject.com/en/6.1/ref/models/fields/#django.db.models.OneToOneField) 字段及其反向访问器
- 用 [`QuerySet.defer()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.defer) 或 [`QuerySet.only()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.only) 延迟加载的字段
- [通用关系](https://docs.djangoproject.com/en/6.1/ref/contrib/contenttypes/#generic-relations)

Django 会把实例的获取模式复制到它获取的任何关联对象上，因此该模式作用于整棵关系树，而不仅仅是初始 `QuerySet` 中的顶层模型。关联管理器也会进行这种复制，尽管获取模式并不影响这类管理器的查询。

## 可用的模式

> **引用获取模式**
>
> 获取模式定义在 `django.db.models.fetch_modes` 中，但为了方便也导入到了 [`django.db.models`](../models/index.md#module-django.db.models)。标准惯例是使用 `from django.db import models`，并以 `models.<mode>` 的形式引用获取模式。

Django 提供三种获取模式。下面我们用这些模型来解释它们：

```python
from django.db import models

class Author(models.Model): ...

class Book(models.Model):
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    ...
```

……以及这个循环：

```python
for book in books:
    print(book.author.name)
```

……其中 `books` 是一个使用某种获取模式的 `Book` 实例 `QuerySet`。

**FETCH_ONE**

只为当前实例获取缺失的字段。这是默认模式。

对上面的例子使用 `FETCH_ONE` 会用到：

- 1 个查询来获取 `books`
- N 个查询来获取缺失的 `author` 字段，其中 N 是图书数量

……总共 1+N 个查询。这种查询模式被称为“N+1 查询问题”，因为当 N 很大时它常常导致性能问题。

**FETCH_PEERS**

为当前实例及其“同批实例”（来自同一初始 `QuerySet` 的实例）获取缺失的字段。这一模式的行为基于这样的假设：如果你需要某个实例的某个字段，你很可能需要同一批次中所有实例的该字段，因为你大概会以相同方式处理它们。

对上面的例子使用 `FETCH_PEERS` 会用到：

- 1 个查询来获取 `books`
- 1 个查询来为这批图书获取所有缺失的 `author` 字段

……总共 2 个查询。这个批量查询使该模式比 `FETCH_ONE` 高效得多，类似于按需调用 [`QuerySet.prefetch_related()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.prefetch_related) 或 [`prefetch_related_objects()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.prefetch_related_objects)。使用 `FETCH_PEERS` 可以毫不费力地把大多数“N+1 查询问题”减少到两个查询。

“同批”实例记录在一个弱引用列表中，以避免某些同批实例被丢弃而导致的内存泄漏。

**FETCH_RAISE**

引发 [`FieldFetchBlocked`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.FieldFetchBlocked) 异常。

对上面的例子使用 `FETCH_RAISE` 会在访问 `book.author` 时引发异常，类似：

```python
FieldFetchBlocked("Fetching of Primary.value blocked.")
```

这一模式可以防止在性能关键的代码段中出现无意的查询。

## 让某个获取模式成为模型类的默认值

通过重写 `get_queryset()` 的[自定义管理器](../managers/index.md#custom-managers)，为模型类设置默认获取模式：

```python
from django.db import models

class BookManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().fetch_mode(models.FETCH_PEERS)

class Book(models.Model):
    title = models.TextField()
    author = models.ForeignKey("Author", on_delete=models.CASCADE)

    objects = BookManager()
```
