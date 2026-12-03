---
source_url: https://docs.djangoproject.com/en/6.1/ref/urlresolvers/
source_hash: sha256:68713e08017820436fbd207d0f50312d72ee488276f4dd178c8e72b63c011a50
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# `django.urls` 工具函数

## `reverse()`

`reverse()` 函数可用于为给定的视图和可选参数返回绝对路径引用，类似于 [`url`](../templates/builtins/index.md#std-templatetag-url) 标签：

**reverse(*viewname*, *urlconf=None*, *args=None*, *kwargs=None*, *current_app=None*, ***, *query=None*, *fragment=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/urls/base.py#L28)**

`viewname` 可以是 [URL 模式名称](../../topics/http/urls/index.md#naming-url-patterns)，也可以是 URLconf 中使用的可调用视图对象。例如，给定下面这个 `url`：

```python
from news import views

path("archive/", views.archive, name="news-archive")
```

你可以使用以下任意一种方式来反转该 URL：

```python
# using the named URL
reverse("news-archive")

# passing a callable object
# (This is discouraged because you can't reverse namespaced views this way.)
from news import views

reverse(views.archive)
```

如果该 URL 接受参数，你可以在 `args` 中传入它们。例如：

```python
from django.urls import reverse

def myview(request):
    return HttpResponseRedirect(reverse("arch-summary", args=[1945]))
```

你也可以传入 `kwargs` 而不是 `args`。例如：

```pycon
>>> reverse("admin:app_list", kwargs={"app_label": "auth"})
'/admin/auth/'
```

`args` 和 `kwargs` 不能同时传给 `reverse()`。

如果找不到匹配项，`reverse()` 会抛出 [`NoReverseMatch`](../exceptions/index.md#django.urls.NoReverseMatch) 异常。

`reverse()` 函数可以反转大量各种各样的 URL 正则表达式模式，但并非所有可能的模式都行。目前的主要限制是模式不能包含使用竖线（`"|"`）字符的备选分支。你可以放心地使用这类模式来匹配传入的 URL 并把它们分派给视图，但无法反转这类模式。

`current_app` 参数允许你向解析器提供提示，指明当前正在执行的视图所属的应用。根据[带命名空间的 URL 解析策略](../../topics/http/urls/index.md#topics-http-reversing-url-namespaces)，该 `current_app` 参数被用作提示，以便把应用命名空间解析为特定应用实例上的 URL。

`urlconf` 参数是包含用于反转的 URL 模式的 URLconf 模块。默认使用当前线程的根 URLconf。

`query` 关键字参数指定要添加到返回 URL 中的参数。它可以接受 [`QueryDict`](../request-response/index.md#django.http.QueryDict) 实例（例如 `request.GET`），或任何与 [`urllib.parse.urlencode()`](https://docs.python.org/3/library/urllib.parse.html#urllib.parse.urlencode) 兼容的值。编码后的查询字符串会以 `?` 为前缀追加到解析出的 URL 之后。

`fragment` 关键字参数指定要追加到返回 URL 的片段标识符（也就是说，在路径和查询字符串之后，以 `#` 开头）。

例如：

```pycon
>>> from django.urls import reverse
>>> reverse("admin:index", query={"q": "biscuits", "page": 2}, fragment="results")
'/admin/?q=biscuits&page=2#results'
>>> reverse("admin:index", query=[("color", "blue"), ("color", 1), ("none", None)])
'/admin/?color=blue&color=1&none=None'
>>> reverse("admin:index", query={"has empty spaces": "also has empty spaces!"})
'/admin/?has+empty+spaces=also+has+empty+spaces%21'
>>> reverse("admin:index", fragment="no encoding is done")
'/admin/#no encoding is done'
```

> **备注**
>
> `reverse()` 返回的字符串已经过 [url 引用](../unicode/index.md#uri-and-iri-handling)处理。例如：
>
> ```pycon
> >>> reverse("cities", args=["Orléans"])
> '.../Orl%C3%A9ans/'
> ```
>
> 对 `reverse()` 的输出再做进一步编码（例如 [`urllib.parse.quote()`](https://docs.python.org/3/library/urllib.parse.html#urllib.parse.quote)）可能会产生不理想的结果。

> **通过视图对象反转基于类的视图**
>
> 如果 URLconf 中使用的是同一个视图对象，那么视图对象也可以是调用 [`as_view()`](../class-based-views/base/index.md#django.views.generic.base.View.as_view) 的结果。沿用前面的例子，视图对象可以定义为：
>
> **news/views.py**
>
> ```python
>  from django.views import View
>
>
>  class ArchiveView(View): ...
>
>
>  archive = ArchiveView.as_view()
> ```
>
> 不过请记住，带命名空间的视图无法通过视图对象来反转。

## `reverse_lazy()`

[reverse()](#reverse) 的惰性求值版本。

**reverse_lazy(*viewname*, *urlconf=None*, *args=None*, *kwargs=None*, *current_app=None*, ***, *query=None*, *fragment=None*)**

当你需要在项目的 URLconf 加载之前使用 URL 反转时，它很有用。需要用到这个函数的常见情况有：

- 把反转得到的 URL 作为通用类视图的 `url` 属性提供。
- 把反转得到的 URL 提供给装饰器（例如 [`django.contrib.auth.decorators.permission_required()`](../../topics/auth/default/index.md#django.contrib.auth.decorators.permission_required) 装饰器的 `login_url` 参数）。
- 把反转得到的 URL 作为函数签名中某个参数的默认值提供。

## `resolve()`

`resolve()` 函数可用于把 URL 路径解析为对应的视图函数。它的签名如下：

**resolve(*path*, *urlconf=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/urls/base.py#L22)**

`path` 是你要解析的 URL 路径。与 [`reverse()`](#django.urls.reverse) 一样，你不需要操心 `urlconf` 参数。该函数返回一个 [`ResolverMatch`](#django.urls.ResolverMatch) 对象，让你可以访问关于所解析 URL 的各种元数据。

如果 URL 无法解析，该函数会抛出 [`Resolver404`](../exceptions/index.md#django.urls.Resolver404) 异常（[`Http404`](../../topics/http/views/index.md#django.http.Http404) 的子类）。

**class ResolverMatch[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/urls/resolvers.py#L34)**

**func**

将用于服务该 URL 的视图函数

**args**

从 URL 中解析出来、将传递给视图函数的参数。

**kwargs**

将传递给视图函数的所有关键字参数，即 [`captured_kwargs`](#django.urls.ResolverMatch.captured_kwargs) 和 [`extra_kwargs`](#django.urls.ResolverMatch.extra_kwargs)。

**captured_kwargs**

从 URL 中解析出来、将传递给视图函数的关键字参数。

**extra_kwargs**

将传递给视图函数的附加关键字参数。

**url_name**

与该 URL 匹配的 URL 模式的名称。

**route**

所匹配的 URL 模式的路由。

例如，如果 `path('users/<id>/', ...)` 是匹配的模式，那么 `route` 将包含 `'users/<id>/'`。

**tried**

在 URL 匹配到某个模式或用尽可用模式之前所尝试过的 URL 模式列表。

**app_name**

与该 URL 匹配的 URL 模式的应用命名空间。

**app_names**

与该 URL 匹配的 URL 模式的完整应用命名空间中各个命名空间组成部分的列表。例如，如果 `app_name` 是 `'foo:bar'`，那么 `app_names` 将是 `['foo', 'bar']`。

**namespace**

与该 URL 匹配的 URL 模式的实例命名空间。

**namespaces**

与该 URL 匹配的 URL 模式的完整实例命名空间中各个命名空间组成部分的列表。也就是说，如果命名空间是 `foo:bar`，那么 namespaces 将是 `['foo', 'bar']`。

**view_name**

与该 URL 匹配的视图名称，如果有命名空间则包含命名空间。

随后可以对 [`ResolverMatch`](#django.urls.ResolverMatch) 对象进行查询，以获取关于与某个 URL 匹配的 URL 模式的信息：

```python
# Resolve a URL
match = resolve("/some/path/")
# Print the URL pattern that matches the URL
print(match.url_name)
```

[`ResolverMatch`](#django.urls.ResolverMatch) 对象也可以赋值给一个三元组：

```python
func, args, kwargs = resolve("/some/path/")
```

[`resolve()`](#django.urls.resolve) 的一种可能用法是，在重定向到某个视图之前测试该视图是否会抛出 `Http404` 错误：

```python
from urllib.parse import urlsplit
from django.urls import resolve
from django.http import Http404, HttpResponseRedirect

def myview(request):
    next = request.META.get("HTTP_REFERER", None) or "/"
    response = HttpResponseRedirect(next)

    # modify the request and response as required, e.g. change locale
    # and set corresponding locale cookie

    view, args, kwargs = resolve(urlsplit(next).path)
    kwargs["request"] = request
    try:
        view(*args, **kwargs)
    except Http404:
        return HttpResponseRedirect("/")
    return response
```

## `get_script_prefix()`

**get_script_prefix()[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/urls/base.py#L129)**

通常，你应该始终使用 [`reverse()`](#django.urls.reverse) 来定义应用内的 URL。然而，如果你的应用自己构造 URL 层级的一部分，有时你可能需要生成 URL。在这种情况下，你需要能够找到 Django 项目在其 Web 服务器中的基础 URL（通常 [`reverse()`](#django.urls.reverse) 会为你处理这一点）。此时你可以调用 `get_script_prefix()`，它会返回你的 Django 项目 URL 的脚本前缀部分。如果你的 Django 项目位于 Web 服务器的根目录，那么它始终是 `"/"`。

> **警告**
>
> 该函数 **不能** 在请求-响应循环之外使用，因为它依赖在该循环期间初始化的值。
