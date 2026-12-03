---
source_url: https://docs.djangoproject.com/en/6.1/topics/conditional-view-processing/
source_hash: sha256:16c9011997cd2def89f42fe9e9c3b13745f0dacaca6acf70218397a76a5a28fb
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 条件视图处理

HTTP 客户端可以发送若干标头，告知服务器它已经见过的资源副本。这通常用于获取网页（使用 HTTP `GET` 请求）时，避免把客户端已经取得的数据重新发送一遍。不过，同样的标头也适用于所有 HTTP 方法（`POST`、`PUT`、`DELETE` 等）。

对于视图返回的每个页面（响应），Django 可能会提供两个 HTTP 标头：`ETag` 标头和 `Last-Modified` 标头。这两个标头在 HTTP 响应中是可选的。它们可以由你的视图函数设置，也可以依赖 [`ConditionalGetMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.http.ConditionalGetMiddleware) 中间件来设置 `ETag` 标头。

当客户端下次请求同一资源时，它可能会附带 [**If-Modified-Since**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-13.1.3) 或 [**If-Unmodified-Since**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-13.1.4) 这样的标头，其中包含它上次收到的最后修改时间；或者附带 [**If-Match**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-13.1.1) 或 [**If-None-Match**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-13.1.2)，其中包含它上次收到的 `ETag`。如果页面的当前版本与客户端发送的 `ETag` 匹配，或者资源未被修改，就可以返回 304 状态码，而不是完整响应，告诉客户端没有任何变化。视标头而定，如果页面已被修改或与客户端发送的 `ETag` 不匹配，可能会返回 412 状态码（前置条件失败）。

当你需要更细粒度的控制时，可以使用按视图的条件处理函数。

## `condition` 装饰器

有时（事实上相当常见）你可以编写函数来快速计算资源的 [**ETag**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-8.8.3) 值或最后修改时间，而**无需**执行构造完整视图所需的全部计算。Django 随后可以利用这些函数为视图处理提供一个"提前退出"的选项。比如告诉客户端内容自上次请求以来未被修改。

这两个函数作为参数传给 `django.views.decorators.http.condition` 装饰器。该装饰器使用这两个函数（如果无法轻松快速地同时算出两者，你只需提供其中一个）来判断 HTTP 请求中的标头是否与资源上的标头匹配。如果不匹配，就必须计算资源的新副本，并调用你正常的视图。

`condition` 装饰器的签名如下：

```python
condition(etag_func=None, last_modified_func=None)
```

这两个用于计算 ETag 和最后修改时间的函数，会收到传入的 `request` 对象，以及与它们所包装的视图函数相同的参数、相同的顺序。传给 `last_modified_func` 的函数应返回一个标准的 datetime 值，指明资源最后被修改的时间；如果资源不存在则返回 `None`。传给 `etag` 装饰器的函数应返回表示该资源 [**ETag**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-8.8.3) 的字符串，如果资源不存在则返回 `None`。

如果视图尚未设置 `ETag` 和 `Last-Modified` 标头，并且请求的方法属于安全方法（`GET` 或 `HEAD`），该装饰器会在响应上设置这两个标头。

要用好这个特性，大概用例子解释最清楚。假设你有这样一对模型，代表一个小型博客系统：

```python
import datetime
from django.db import models

class Blog(models.Model): ...

class Entry(models.Model):
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE)
    published = models.DateTimeField(default=datetime.datetime.now)
    ...
```

如果显示最新博客条目的首页只在你新增博客条目时才会变化，那么你可以非常快地计算出最后修改时间。你需要该博客关联的每个条目的最新 `published` 日期。一种做法是：

```python
def latest_entry(request, blog_id):
    return Entry.objects.filter(blog=blog_id).latest("published").published
```

然后你可以用这个函数为首页视图提供对未变化页面的早期检测：

```python
from django.views.decorators.http import condition

@condition(last_modified_func=latest_entry)
def front_page(request, blog_id): ...
```

> **注意装饰器的顺序**
>
> 当 `condition()` 返回条件响应时，位于其下方的任何装饰器都会被跳过，不会作用于该响应。因此，任何需要同时作用于常规视图响应和条件响应的装饰器都必须放在 `condition()` 之上。特别是 [`vary_on_cookie()`](../http/decorators/index.md#django.views.decorators.vary.vary_on_cookie)、[`vary_on_headers()`](../http/decorators/index.md#django.views.decorators.vary.vary_on_headers) 和 [`cache_control()`](../http/decorators/index.md#django.views.decorators.cache.cache_control) 应当放在前面，因为 [**RFC 9110**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-15.4.5) 要求它们设置的标头必须出现在 304 响应中。

## 只计算单个值的快捷方式

一般来说，如果你能提供同时计算 ETag *和*最后修改时间的函数，就应当这样做。你不知道任何给定的 HTTP 客户端会发送哪个标头，所以要准备好两者都处理。不过有时候只有一个值容易计算，Django 提供了一些只处理 ETag 或只处理最后修改时间计算的装饰器。

`django.views.decorators.http.etag` 和 `django.views.decorators.http.last_modified` 装饰器接收与 `condition` 装饰器相同类型的函数。它们的签名是：

```python
etag(etag_func)
last_modified(last_modified_func)
```

我们可以用其中一个装饰器改写前面的例子，那个例子只使用了最后修改时间函数：

```python
@last_modified(latest_entry)
def front_page(request, blog_id): ...
```

……或者：

```python
def front_page(request, blog_id): ...

front_page = last_modified(latest_entry)(front_page)
```

### 同时检验两个条件时应使用 `condition`

如果你想同时检验两个前置条件，有些人可能觉得把 `etag` 和 `last_modified` 装饰器串联起来更好看。然而，这会导致错误的行为。

```python
# Bad code. Don't do this!
@etag(etag_func)
@last_modified(last_modified_func)
def my_view(request): ...

# End of bad code.
```

第一个装饰器对第二个一无所知，它可能会判定响应未被修改，即使第二个装饰器会得出不同的结论。`condition` 装饰器同时使用两个回调函数来确定应当执行的操作。

## 与其他 HTTP 方法一起使用装饰器

`condition` 装饰器不仅仅适用于 `GET` 和 `HEAD` 请求（在这种情况下 `HEAD` 请求与 `GET` 相同）。它还可以用于为 `POST`、`PUT` 和 `DELETE` 请求提供检查。在这些情形下，目的不是返回"未修改"响应，而是告诉客户端他们试图更改的资源在此期间已被改动。

例如，考虑客户端与服务器之间的以下交互：

1. 客户端请求 `/foo/`。
2. 服务器返回一些内容，其 ETag 为 `"abcd1234"`。
3. 客户端向 `/foo/` 发送 HTTP `PUT` 请求以更新资源。它还发送 `If-Match: "abcd1234"` 标头，指明它试图更新的版本。
4. 服务器通过与 `GET` 请求相同的方式（使用相同的函数）计算 ETag，来检查资源是否已变化。如果资源*确实*已变化，它将返回 412 状态码，意思是"前置条件失败"。
5. 客户端在收到 412 响应后，向 `/foo/` 发送 `GET` 请求，以在更新之前获取内容的最新版本。

这个例子所展示的关键点是：在所有情形下都可以用同一组函数来计算 ETag 和最后修改值。事实上，你**应当**使用相同的函数，以便每次都返回相同的值。

> **非安全请求方法下的验证器标头**
>
> `condition` 装饰器只为安全的 HTTP 方法（即 `GET` 和 `HEAD`）设置验证器标头（`ETag` 和 `Last-Modified`）。如果你希望在其他情况下返回它们，请在视图中自行设置。关于在响应 `PUT` 请求与 `POST` 请求时设置验证器标头的区别，参见 [**RFC 9110 第 9.3.4 节**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-9.3.4)。

## 与中间件条件处理的比较

Django 通过 [`django.middleware.http.ConditionalGetMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.http.ConditionalGetMiddleware) 提供条件 `GET` 处理。虽然它适用于许多场景，但该中间件在高级用法上有局限：

- 它被全局应用于项目中的所有视图。
- 它并不能免去你生成响应的工作，而生成响应可能很昂贵。
- 它只适用于 HTTP `GET` 请求。

在这里，你应当针对自己的具体问题选择最合适的工具。如果你有办法快速计算 ETag 和修改时间，而某些视图生成内容又比较慢，你应当考虑使用本文所述的 `condition` 装饰器。如果一切本来就运行得相当快，那就继续使用该中间件，只要视图未发生变化，返回给客户端的网络流量仍然会减少。
