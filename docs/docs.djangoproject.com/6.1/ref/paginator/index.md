---
source_url: https://docs.djangoproject.com/en/6.1/ref/paginator/
source_hash: sha256:9dc468355b0a6b79939569fda8b7c5399dc2d89c91bbf564bcb1868567a7ec0b
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 分页器

Django 提供了几个类来帮助你管理分页数据——也就是被拆分到多个页面上、带有“上一页/下一页”链接的数据。这些类位于 [django/core/paginator.py](https://github.com/django/django/blob/main/django/core/paginator.py)。

示例请参见[分页主题指南](../../topics/pagination/index.md)。

## `Paginator` 类

**class Paginator(*object_list*, *per_page*, *orphans=0*, *allow_empty_first_page=True*, *error_messages=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L147)**

当使用 `len()` 或直接迭代分页器时，它的行为类似于 [`Page`](#django.core.paginator.Page) 的序列。

**Paginator.object_list**

必填。一个列表、元组、`QuerySet`，或其他可切片、并带有 `count()` 或 `__len__()` 方法的对象。为保证分页一致，`QuerySet` 应当是有序的，例如通过 [`order_by()`](../models/querysets/index.md#django.db.models.query.QuerySet.order_by) 子句，或在模型上设置默认的 [`ordering`](../models/options/index.md#django.db.models.Options.ordering)。

> **对大型 `QuerySet` 分页时的性能问题**
>
> 如果你使用的 `QuerySet` 包含非常多的条目，在某些数据库上请求较高的页码可能会很慢，因为生成的 `LIMIT`/`OFFSET` 查询需要统计 `OFFSET` 记录的数量，而页码越高耗时越长。

**Paginator.per_page**

必填。每页包含的最大条目数，不包括 orphans（见下面的 [`orphans`](#django.core.paginator.Paginator.orphans) 可选参数）。

**Paginator.orphans**

可选。当你不想让最后一页只有很少条目时使用它。如果最后一页正常情况下包含的条目数小于或等于 `orphans`，那么这些条目会被添加到前一页（前一页因此成为最后一页），而不是让它们单独留在一页上。例如，有 23 个条目、`per_page=10`、`orphans=3` 时，会有两页；第一页有 10 个条目，第二页（也是最后一页）有 13 个条目。`orphans` 默认为零，这意味着页面永远不会被合并，最后一页可能只有一条。`orphans` 应当小于 [`per_page`](#django.core.paginator.Paginator.per_page) 的值。

自 6.0 版起弃用：支持 `orphans` 参数大于或等于 `per_page` 参数的做法已被弃用。

**Paginator.allow_empty_first_page**

可选。是否允许第一页为空。如果为 `False` 且 `object_list` 为空，则会引发 `EmptyPage` 错误。

**Paginator.error_messages**

`error_messages` 参数让你可以覆盖分页器将引发的默认消息。传入一个字典，其键与你想要覆盖的错误消息相匹配。可用的错误消息键有：`invalid_page`、`min_page` 和 `no_results`。

例如，下面是默认的错误消息：

```pycon
>>> from django.core.paginator import Paginator
>>> paginator = Paginator([1, 2, 3], 2)
>>> paginator.page(5)
Traceback (most recent call last):
  ...
EmptyPage: That page contains no results
```

下面是自定义的错误消息：

```pycon
>>> paginator = Paginator(
...     [1, 2, 3],
...     2,
...     error_messages={"no_results": "Page does not exist"},
... )
>>> paginator.page(5)
Traceback (most recent call last):
  ...
EmptyPage: Page does not exist
```

### 方法

**Paginator.get_page(*number*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L155)**

返回一个带有给定从 1 开始的索引的 [`Page`](#django.core.paginator.Page) 对象，同时还会处理超出范围和无效的页码。

如果页码不是数字，它返回第一页。如果页码为负数或大于页数，它返回最后一页。

仅当你指定了 `Paginator(..., allow_empty_first_page=False)` 且 `object_list` 为空时，才会引发 [`EmptyPage`](#django.core.paginator.EmptyPage) 异常。

**Paginator.page(*number*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L168)**

返回一个带有给定从 1 开始的索引的 [`Page`](#django.core.paginator.Page) 对象。如果 `number` 无法通过调用 `int()` 转换为整数，则引发 [`PageNotAnInteger`](#django.core.paginator.PageNotAnInteger)。如果给定的页码不存在，则引发 [`EmptyPage`](#django.core.paginator.EmptyPage)。

**Paginator.get_elided_page_range(*number*, ***, *on_each_side=3*, *on_ends=2*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L201)**

返回一个从 1 开始的页码列表，类似于 [`Paginator.page_range`](#django.core.paginator.Paginator.page_range)，但当 [`Paginator.num_pages`](#django.core.paginator.Paginator.num_pages) 很大时，可能会在当前页码的任意一侧或两侧添加省略号。

当前页码每一侧包含的页数由 `on_each_side` 参数决定，默认为 3。

页码范围开头和结尾包含的页数由 `on_ends` 参数决定，默认为 2。

例如，在 `on_each_side` 和 `on_ends` 使用默认值的情况下，如果当前页是第 10 页且共有 50 页，页码范围将是 `[1, 2, '…', 7, 8, 9, 10, 11, 12, 13, '…', 49, 50]`。这会在当前页左侧给出第 7、8、9 页，右侧给出第 11、12、13 页，并在开头给出第 1、2 页，在结尾给出第 49、50 页。

如果给定的页码不存在，则引发 [`InvalidPage`](#django.core.paginator.InvalidPage)。

### 属性

**Paginator.ELLIPSIS**

一个可翻译的字符串，用于在 [`get_elided_page_range()`](#django.core.paginator.Paginator.get_elided_page_range) 返回的页码范围中替代被省略的页码。默认值为 `'…'`。

**Paginator.count[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L178)**

所有页面中的对象总数。

> **备注**
>
> 在确定 `object_list` 中包含的对象数量时，`Paginator` 会首先尝试调用 `object_list.count()`。如果 `object_list` 没有 `count()` 方法，那么 `Paginator` 会退回到使用 `len(object_list)`。这使得像 `QuerySet` 这样的对象在可用时能够使用更高效的 `count()` 方法。

**Paginator.num_pages[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L186)**

总页数。

**Paginator.page_range[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L194)**

一个从 1 开始的页码范围迭代器，例如生成 `[1, 2, 3, 4]`。

## `AsyncPaginator` 类

Django 6.0 中新增。

**class AsyncPaginator(*object_list*, *per_page*, *orphans=0*, *allow_empty_first_page=True*, *error_messages=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L208)**

[`Paginator`](#django.core.paginator.Paginator) 的异步版本。

`AsyncPaginator` 具有与 [`Paginator`](#django.core.paginator.Paginator) 相同的属性和签名，但有以下例外：

- 属性 [`Paginator.count`](#django.core.paginator.Paginator.count) 以异步方法 `AsyncPaginator.acount()` 的形式提供支持。
- 属性 [`Paginator.num_pages`](#django.core.paginator.Paginator.num_pages) 以异步方法 `AsyncPaginator.anum_pages()` 的形式提供支持。
- 属性 [`Paginator.page_range`](#django.core.paginator.Paginator.page_range) 以异步方法 `AsyncPaginator.apage_range()` 的形式提供支持。

`AsyncPaginator` 具有与 [`Paginator`](#django.core.paginator.Paginator) 相同方法的异步版本，使用 `a` 前缀——例如，使用 `await async_paginator.aget_page(number)` 而不是 `paginator.get_page(number)`。

## `Page` 类

你通常不会手动构造 `Page` 对象——你会通过迭代 [`Paginator`](#django.core.paginator.Paginator) 或使用 [`Paginator.page()`](#django.core.paginator.Paginator.page) 来获得它们。

**class Page(*object_list*, *number*, *paginator*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L302)**

当使用 `len()` 或直接迭代页面时，它的行为类似于 [`Page.object_list`](#django.core.paginator.Page.object_list) 的序列。

### 方法

**Page.has_next()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L326)**

如果有下一页，则返回 `True`。

**Page.has_previous()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L329)**

如果有上一页，则返回 `True`。

**Page.has_other_pages()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L332)**

如果有下一页**或**上一页，则返回 `True`。

**Page.next_page_number()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L335)**

返回下一页的页码。如果下一页不存在，则引发 [`InvalidPage`](#django.core.paginator.InvalidPage)。

**Page.previous_page_number()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L338)**

返回上一页的页码。如果上一页不存在，则引发 [`InvalidPage`](#django.core.paginator.InvalidPage)。

**Page.start_index()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L341)**

返回本页第一个对象相对于分页器列表中所有对象而言从 1 开始的索引。例如，对一个包含 5 个对象的列表按每页 2 个对象分页时，第二页的 [`start_index()`](#django.core.paginator.Page.start_index) 会返回 `3`。

**Page.end_index()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L351)**

返回本页最后一个对象相对于分页器列表中所有对象而言从 1 开始的索引。例如，对一个包含 5 个对象的列表按每页 2 个对象分页时，第二页的 [`end_index()`](#django.core.paginator.Page.end_index) 会返回 `4`。

### 属性

**Page.object_list**

本页上的对象列表。

**Page.number**

本页从 1 开始的页码。

**Page.paginator**

关联的 [`Paginator`](#django.core.paginator.Paginator) 对象。

## `AsyncPage` 类

Django 6.0 中新增。

**class AsyncPage(*object_list*, *number*, *paginator*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L362)**

[`Page`](#django.core.paginator.Page) 的异步版本。

`AsyncPage` 具有与 [`Page`](#django.core.paginator.Page) 相同的属性和签名，以及所有相同方法的异步版本，使用 `a` 前缀——例如，使用 `await async_page.ahas_next()` 而不是 `page.has_next()`。

`AsyncPage` 还有以下额外方法：

**aget_object_list()**

以列表形式返回 `AsyncPage.object_list`。在 `AsyncPage` 可以被当作 `AsyncPage.object_list` 的序列处理之前，必须先 await 该方法。

## 异常

**exception InvalidPage[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L18)**

当向分页器传入无效页码时引发的异常的基类。

如果请求的页面无效（即不是整数）或不包含任何对象，[`Paginator.page()`](#django.core.paginator.Paginator.page) 方法会引发异常。一般来说，捕获 `InvalidPage` 异常就足够了，但如果你想要更细的粒度，可以捕获以下任意一个异常：

**exception PageNotAnInteger[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L22)**

当传给 [`page()`](#django.core.paginator.Paginator.page) 的值不是整数时引发。

**exception EmptyPage[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/paginator.py#L26)**

当传给 [`page()`](#django.core.paginator.Paginator.page) 的值有效，但该页上不存在任何对象时引发。

这两个异常都是 [`InvalidPage`](#django.core.paginator.InvalidPage) 的子类，因此你可以用 `except InvalidPage` 同时处理它们。
