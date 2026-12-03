---
source_url: https://docs.djangoproject.com/en/6.1/ref/urls/
source_hash: sha256:9f1ee8a896102ca805c6475b9575f7b0141e385895fa9ffefb0aebdb49b46b57
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 用于 URLconf 的 `django.urls` 函数

## `path()`

**path(*route*, *view*, *kwargs=None*, *name=None*)**

返回一个用于纳入 `urlpatterns` 的元素。例如：

```python
from django.urls import include, path

urlpatterns = [
    path("index/", views.index, name="main-view"),
    path("bio/<username>/", views.bio, name="bio"),
    path("articles/<slug:title>/", views.article, name="article-detail"),
    path("articles/<slug:title>/<int:section>/", views.section, name="article-section"),
    path("blog/", include("blog.urls")),
    ...,
]
```

### `route`

`route` 参数应该是一个字符串或 [`gettext_lazy()`](../utils/index.md#django.utils.translation.gettext_lazy)（参见[翻译 URL 模式](../../topics/i18n/translation/index.md#translating-urlpatterns)），其中包含 URL 模式。该字符串可以包含尖括号（如上面的 `<username>`），用来捕获 URL 的一部分并作为关键字参数发送给视图。尖括号中还可以包含转换器规格（如 `<int:section>` 中的 `int` 部分），它限制所匹配的字符，也可能改变传给视图的变量类型。例如，`<int:section>` 匹配一串十进制数字并把值转换成 `int`。

处理请求时，Django 从 `urlpatterns` 中的第一个模式开始，沿列表向下逐个把请求的 URL 与每个模式比较，直到找到匹配的那个。更多细节请参阅 [Django 如何处理一个请求](../../topics/http/urls/index.md#how-django-processes-a-request)。

模式不匹配 GET 和 POST 参数，也不匹配域名。例如，对于发往 `https://www.example.com/myapp/` 的请求，URLconf 会查找 `myapp/`。对于发往 `https://www.example.com/myapp/?page=3` 的请求，URLconf 同样会查找 `myapp/`。

### `view`

`view` 参数是一个视图函数，或者对于基于类的视图来说，是 [`as_view()`](../class-based-views/base/index.md#django.views.generic.base.View.as_view) 的结果。它也可以是 [`django.urls.include()`](#django.urls.include)。

当 Django 找到匹配的模式时，它会调用指定的视图函数，第一个参数是 [`HttpRequest`](../request-response/index.md#django.http.HttpRequest) 对象，从路由中“捕获”的值则作为关键字参数传入。

### `kwargs`

`kwargs` 参数允许你向视图函数或方法传入附加参数。示例请参阅[向视图函数传递额外选项](../../topics/http/urls/index.md#views-extra-options)。

### `name`

为 URL 命名让你可以在 Django 的其他地方明确无疑地引用它，尤其是在模板中。这个强大的特性让你只需改动单个文件，就能对项目的 URL 模式做全局更改。

`name` 参数为什么有用，请参阅[命名 URL 模式](../../topics/http/urls/index.md#naming-url-patterns)。

## `re_path()`

**re_path(*route*, *view*, *kwargs=None*, *name=None*)**

返回一个用于纳入 `urlpatterns` 的元素。例如：

```python
from django.urls import include, re_path

urlpatterns = [
    re_path(r"^index/$", views.index, name="index"),
    re_path(r"^bio/(?P<username>\w+)/$", views.bio, name="bio"),
    re_path(r"^blog/", include("blog.urls")),
    ...,
]
```

`route` 参数应该是一个字符串或 [`gettext_lazy()`](../utils/index.md#django.utils.translation.gettext_lazy)（参见[翻译 URL 模式](../../topics/i18n/translation/index.md#translating-urlpatterns)），其中包含与 Python 的 [`re`](https://docs.python.org/3/library/re.html#module-re) 模块兼容的正则表达式。字符串通常使用原始字符串语法（`r''`），这样就可以包含像 `\d` 这样的序列，而不需要用另一个反斜杠转义反斜杠。匹配成功时，正则表达式中捕获的组会传给视图——如果组有名称则作为命名参数，否则作为位置参数。这些值都以字符串形式传递，不做任何类型转换。

当 `route` 以 `$` 结尾时，整个请求的 URL（与 [`path_info`](../request-response/index.md#django.http.HttpRequest.path_info) 匹配）必须完全匹配该正则表达式模式（会使用 [`re.fullmatch()`](https://docs.python.org/3/library/re.html#re.fullmatch)）。

`view`、`kwargs` 和 `name` 参数与 [`path()`](#django.urls.path) 的相同。

## `include()`

**include(*module*, *namespace=None*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/urls/conf.py#L17)**

**include(*pattern_list*)**

**include(*(pattern_list*, *app_namespace)*, *namespace=None*)**

一个函数，接受另一个 URLconf 模块的完整 Python 导入路径，该模块应在此处被“包含”进来。此外也可以指定条目被包含到的[应用命名空间](../../topics/http/urls/index.md#term-application-namespace)和[实例命名空间](../../topics/http/urls/index.md#term-instance-namespace)。

通常，应用命名空间应由被包含的模块指定。如果已设置应用命名空间，可以用 `namespace` 参数设置不同的实例命名空间。

`include()` 也接受这样的参数：要么是返回 URL 模式的可迭代对象，要么是包含该可迭代对象加应用命名空间名称的二元组。

**参数：**

- **module** – URLconf 模块（或模块名）
- **namespace**（[*str*](https://docs.python.org/3/builtins/stdtypes.html#str)）– 被包含的 URL 条目的实例命名空间
- **pattern_list** – [`path()`](#django.urls.path) 和/或 [`re_path()`](#django.urls.re_path) 实例的可迭代对象。
- **app_namespace**（[*str*](https://docs.python.org/3/builtins/stdtypes.html#str)）– 被包含的 URL 条目的应用命名空间

请参阅[包含其他 URLconf](../../topics/http/urls/index.md#including-other-urlconfs) 和 [URL 命名空间与被包含的 URLconf](../../topics/http/urls/index.md#namespaces-and-include)。

## `register_converter()`

**register_converter(*converter*, *type_name*)[[源代码]](https://github.com/django/django/blob/stable/6.1.x/django/urls/converters.py#L55)**

用于注册转换器以便在 [`path()`](#django.urls.path) 的 `route` 中使用的函数。

`converter` 参数是一个转换器类，`type_name` 是在路径模式中使用的转换器名称。示例请参阅[注册自定义路径转换器](../../topics/http/urls/index.md#registering-custom-path-converters)。

# 用于 URLconf 的 `django.conf.urls` 函数

## `static()`

**static.static(*prefix*, *view=django.views.static.serve*, ***kwargs*)**

返回一个在调试模式下用于提供文件的 URL 模式的辅助函数：

```python
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # ... the rest of your URLconf goes here ...
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

## `handler400`

**handler400**

一个可调用对象，或一个表示视图完整 Python 导入路径的字符串，当 HTTP 客户端发送了导致错误状况的请求时，应调用该视图并返回状态码为 400 的响应。

默认情况下，它是 [`django.views.defaults.bad_request()`](../views/index.md#django.views.defaults.bad_request)。如果你实现自定义视图，请确保它接受 `request` 和 `exception` 参数并返回 [`HttpResponseBadRequest`](../request-response/index.md#django.http.HttpResponseBadRequest)。

## `handler403`

**handler403**

一个可调用对象，或一个表示视图完整 Python 导入路径的字符串，当用户不具备访问某个资源所需的权限时，应调用该视图。

默认情况下，它是 [`django.views.defaults.permission_denied()`](../views/index.md#django.views.defaults.permission_denied)。如果你实现自定义视图，请确保它接受 `request` 和 `exception` 参数并返回 [`HttpResponseForbidden`](../request-response/index.md#django.http.HttpResponseForbidden)。

## `handler404`

**handler404**

一个可调用对象，或一个表示视图完整 Python 导入路径的字符串，当没有任何 URL 模式匹配时，应调用该视图。

默认情况下，它是 [`django.views.defaults.page_not_found()`](../views/index.md#django.views.defaults.page_not_found)。如果你实现自定义视图，请确保它接受 `request` 和 `exception` 参数并返回 [`HttpResponseNotFound`](../request-response/index.md#django.http.HttpResponseNotFound)。

## `handler500`

**handler500**

一个可调用对象，或一个表示视图完整 Python 导入路径的字符串，在发生服务器错误时应调用该视图。当视图代码中出现运行时错误时就会发生服务器错误。

默认情况下，它是 [`django.views.defaults.server_error()`](../views/index.md#django.views.defaults.server_error)。如果你实现自定义视图，请确保它接受 `request` 参数并返回 [`HttpResponseServerError`](../request-response/index.md#django.http.HttpResponseServerError)。
