---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/expressions/
source_hash: sha256:4ed59bb574ae0a26f58fc49e9246e11036c2a6b2e697e11fa0e0db2ae2964def
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# PostgreSQL 特有的查询表达式

这些表达式可从 `django.contrib.postgres.expressions` 模块获得。

## `ArraySubquery()` 表达式

**class ArraySubquery(*queryset*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/postgres/expressions.py#L6)**

`ArraySubquery` 是一个 [`Subquery`](../../../models/expressions/index.md#django.db.models.Subquery)，它使用 PostgreSQL 的 `ARRAY` 构造器从查询集构建值列表，该查询集必须使用 [`QuerySet.values()`](../../../models/querysets/index.md#django.db.models.query.QuerySet.values) 只返回单个列。

这个类与 [`ArrayAgg`](../aggregates/index.md#django.contrib.postgres.aggregates.ArrayAgg) 的区别在于，它不作为聚合函数使用，也不需要 SQL `GROUP BY` 子句来构建值列表。

例如，如果你想把某位作者的所有相关图书注解为 JSON 对象：

```pycon
>>> from django.db.models import OuterRef
>>> from django.db.models.functions import JSONObject
>>> from django.contrib.postgres.expressions import ArraySubquery
>>> books = Book.objects.filter(author=OuterRef("pk")).values(
...     json=JSONObject(title="title", pages="pages")
... )
>>> author = Author.objects.annotate(books=ArraySubquery(books)).first()
>>> author.books
[{'title': 'Solaris', 'pages': 204}, {'title': 'The Cyberiad', 'pages': 295}]
```
