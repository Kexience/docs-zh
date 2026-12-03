---
source_url: https://docs.djangoproject.com/en/6.1/topics/http/shortcuts/
source_hash: sha256:324ae48d8428cfb199c19ceee452826a482dc2e3db6167e4a380b1de52de995a
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# Django 快捷函数

`django.shortcuts` 包收集了“跨越”MVC 多个层次的辅助函数和类。换句话说，这些函数/类为了便利而引入了受控的耦合。

## `render()`

**render(*request*, *template_name*, *context=None*, *content_type=None*, *status=None*, *using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/shortcuts.py#L20)**

把给定的模板与给定的上下文字典组合起来，并返回一个包含渲染后文本的 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 对象。

Django 没有提供返回 [`TemplateResponse`](https://docs.djangoproject.com/en/6.1/ref/template-response/#django.template.response.TemplateResponse) 的快捷函数，因为 [`TemplateResponse`](https://docs.djangoproject.com/en/6.1/ref/template-response/#django.template.response.TemplateResponse) 的构造函数提供了与 [`render()`](#django.shortcuts.render) 同等程度的便利。

### 必需参数

**`request`**

用于生成此响应的请求对象。

**`template_name`**

要使用的模板的完整名称，或模板名称的序列。如果给出的是序列，则使用第一个存在的模板。关于如何查找模板的更多信息，请参见[模板加载文档](../../templates/index.md#template-loading)。

### 可选参数

**`context`**

要添加到模板上下文中的值字典。默认情况下为空字典。如果字典中的某个值是可调用的，视图会在渲染模板之前立即调用它。

**`content_type`**

生成文档所用的 MIME 类型。默认为 `'text/html'`。

**`status`**

响应的状态码。默认为 `200`。

**`using`**

用于加载模板的模板引擎的 [`NAME`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TEMPLATES-NAME)。

### 示例

下面的示例使用 MIME 类型 *application/xhtml+xml* 渲染模板 `myapp/index.html`：

```python
from django.shortcuts import render

def my_view(request):
    # View code here...
    return render(
        request,
        "myapp/index.html",
        {
            "foo": "bar",
        },
        content_type="application/xhtml+xml",
    )
```

此示例等价于：

```python
from django.http import HttpResponse
from django.template import loader

def my_view(request):
    # View code here...
    t = loader.get_template("myapp/index.html")
    c = {"foo": "bar"}
    return HttpResponse(t.render(c, request), content_type="application/xhtml+xml")
```

## `redirect()`

**redirect(*to*, **args*, *permanent=False*, *preserve_request=False*, *max_length=MAX_URL_REDIRECT_LENGTH*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/shortcuts.py#L31)**

根据传入的参数返回指向相应 URL 的 [`HttpResponseRedirect`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponseRedirect)。

参数可以是：

- 一个模型：将调用该模型的 [`get_absolute_url()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.get_absolute_url) 函数。
- 一个视图名称，可能带参数：将使用 [`reverse()`](https://docs.djangoproject.com/en/6.1/ref/urlresolvers/#django.urls.reverse) 反向解析该名称。
- 一个绝对或相对 URL，它将原样用作重定向位置。

默认情况下，会发出状态码为 302 的临时重定向。如果 `permanent=True`，则发出状态码为 301 的永久重定向。

如果 `preserve_request=True`，响应会指示用户代理在发出重定向时保留原请求的方法和主体。在这种情况下，临时重定向使用 307 状态码，永久重定向使用 308 状态码。下表可以更好地说明这一点：

| permanent | preserve_request | HTTP 状态码 |
|---|---|---|
| `True` | `False` | 301 |
| `False` | `False` | 302 |
| `False` | `True` | 307 |
| `True` | `True` | 308 |

可以提供一个可选的 `max_length` 关键字参数，用来覆盖重定向 URL 允许的最大长度。将其设为 `None` 可禁用长度检查。

Django 6.1 中的变更：

新增了 `max_length`。

### 示例

你可以通过多种方式使用 [`redirect()`](#django.shortcuts.redirect) 函数。

1. 传入某个对象；将调用该对象的 [`get_absolute_url()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.get_absolute_url) 方法来确定重定向 URL：

   ```python
   from django.shortcuts import redirect

   def my_view(request):
       ...
       obj = MyModel.objects.get(...)
       return redirect(obj)
   ```
2. 传入视图名称，并可选地传入一些位置参数或关键字参数；将使用 [`reverse()`](https://docs.djangoproject.com/en/6.1/ref/urlresolvers/#django.urls.reverse) 方法反向解析该 URL：

   ```python
   def my_view(request):
       ...
       return redirect("some-view-name", foo="bar")
   ```
3. 传入一个硬编码的 URL 作为重定向目标：

   ```python
   def my_view(request):
       ...
       return redirect("/some/url/")
   ```

   这也适用于完整 URL：

   ```python
   def my_view(request):
       ...
       return redirect("https://example.com/")
   ```

默认情况下，[`redirect()`](#django.shortcuts.redirect) 返回临时重定向。上述所有形式都接受 `permanent` 参数；如果设为 `True`，则返回永久重定向：

```python
def my_view(request):
    ...
    obj = MyModel.objects.get(...)
    return redirect(obj, permanent=True)
```

此外，`preserve_request` 参数可用于保留原始 HTTP 方法：

```python
def my_view(request):
    # ...
    obj = MyModel.objects.get(...)
    if request.method in ("POST", "PUT"):
        # Redirection preserves the original request method.
        return redirect(obj, preserve_request=True)
    # ...
```

## `resolve_url()`

**resolve_url(*to*, **args*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/shortcuts.py#L173)**

通过解析并把给定的 `to` 参数规范化为具体 URL，返回一个 URL 字符串。参数 `to` 可以是：

- 一个实现了 [`get_absolute_url()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.get_absolute_url) 的对象，此时将调用该方法并返回其结果。
- 一个视图名称、视图函数或视图类，可能带有通过 `*args` 和 `**kwargs` 传入的参数，此时将使用 [`reverse()`](https://docs.djangoproject.com/en/6.1/ref/urlresolvers/#django.urls.reverse) 反向解析该视图。
- 一个 URL 字符串，它将原样返回。

该函数由 [`redirect()`](#django.shortcuts.redirect) 快捷函数在内部使用，用于确定重定向位置的目标 URL。

### 示例

1. 为一个定义了 [`get_absolute_url()`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model.get_absolute_url) 的模型解析 URL：

   **models.py**

   ```python
   from django.db import models
   from django.urls import reverse

   class Article(models.Model):
       title = models.CharField(max_length=100)

       def get_absolute_url(self):
           return reverse("article-detail", args=[self.pk])
   ```

   **views.py**

   ```python
   from django.http import JsonResponse
   from django.shortcuts import get_object_or_404, resolve_url
   from .models import Article

   def article_api_view(request, pk):
       """Return metadata about an article, including its canonical URL."""
       article = get_object_or_404(Article, pk=pk)
       return JsonResponse(
           {
               "id": article.pk,
               "title": article.title,
               "url": resolve_url(article),
           }
       )
   ```
2. 解析一个用于重定向之外用途的目标 URL，例如用于 HTTP 响应头：

   ```python
   from django.conf import settings
   from django.http import HttpResponse
   from django.shortcuts import resolve_url

   def login_success(request):
       response = HttpResponse("Login successful")
       response["X-Next-URL"] = resolve_url(settings.LOGIN_REDIRECT_URL)
       return response
   ```

## `get_object_or_404()`

**get_object_or_404(*klass*, **args*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/shortcuts.py#L79)**

**aget_object_or_404(*klass*, **args*, ***kwargs*)**

*异步版本*：`aget_object_or_404()`

在给定的模型管理器上调用 [`get()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.get)，但它抛出的是 [`Http404`](../views/index.md#django.http.Http404)，而不是模型的 [`DoesNotExist`](https://docs.djangoproject.com/en/6.1/ref/models/class/#django.db.models.Model.DoesNotExist) 异常。

### 参数

**`klass`**

要从中获取对象的 [`Model`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model) 类、[`Manager`](../../db/managers/index.md#django.db.models.Manager) 或 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 实例。

**`*args`**

[Q() 对象](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#q-objects)。

**`**kwargs`**

查找参数，格式应为 `get()` 和 `filter()` 所接受的形式。

### 示例

下面的示例从 `MyModel` 中获取主键为 1 的对象：

```python
from django.shortcuts import get_object_or_404

def my_view(request):
    obj = get_object_or_404(MyModel, pk=1)
```

此示例等价于：

```python
from django.http import Http404

def my_view(request):
    try:
        obj = MyModel.objects.get(pk=1)
    except MyModel.DoesNotExist:
        raise Http404("No MyModel matches the given query.")
```

最常见的用例是像上面那样传入一个 [`Model`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model)。不过，你也可以传入一个 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 实例：

```python
queryset = Book.objects.filter(title__startswith="M")
get_object_or_404(queryset, pk=1)
```

上面的示例有点牵强，因为它等价于：

```python
get_object_or_404(Book, title__startswith="M", pk=1)
```

但如果你是从别处得到 `queryset` 变量的，它就会很有用。

最后，你还可以使用 [`Manager`](../../db/managers/index.md#django.db.models.Manager)。例如，当你有一个[自定义管理器](../../db/managers/index.md#custom-managers)时，这很有用：

```python
get_object_or_404(Book.dahl_objects, title="Matilda")
```

你还可以使用[关联管理器](https://docs.djangoproject.com/en/6.1/ref/models/relations/#django.db.models.fields.related.RelatedManager)：

```python
author = Author.objects.get(name="Roald Dahl")
get_object_or_404(author.book_set, title="Matilda")
```

注意：与 `get()` 一样，如果找到多于一个对象，将抛出 [`MultipleObjectsReturned`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.MultipleObjectsReturned) 异常。

## `get_list_or_404()`

**get_list_or_404(*klass*, **args*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/shortcuts.py#L129)**

**aget_list_or_404(*klass*, **args*, ***kwargs*)**

*异步版本*：`aget_list_or_404()`

返回在给定模型管理器上调用 [`filter()`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet.filter) 后转换为列表的结果；如果结果列表为空，则抛出 [`Http404`](../views/index.md#django.http.Http404)。

### 参数

**`klass`**

要从中获取列表的 [`Model`](https://docs.djangoproject.com/en/6.1/ref/models/instances/#django.db.models.Model)、[`Manager`](../../db/managers/index.md#django.db.models.Manager) 或 [`QuerySet`](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#django.db.models.query.QuerySet) 实例。

**`*args`**

[Q() 对象](https://docs.djangoproject.com/en/6.1/ref/models/querysets/#q-objects)。

**`**kwargs`**

查找参数，格式应为 `get()` 和 `filter()` 所接受的形式。

### 示例

下面的示例从 `MyModel` 中获取所有已发布的对象：

```python
from django.shortcuts import get_list_or_404

def my_view(request):
    my_objects = get_list_or_404(MyModel, published=True)
```

此示例等价于：

```python
from django.http import Http404

def my_view(request):
    my_objects = list(MyModel.objects.filter(published=True))
    if not my_objects:
        raise Http404("No MyModel matches the given query.")
```
