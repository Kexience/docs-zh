---
source_url: https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/
source_hash: sha256:ec2622cc3edadf347c5522bd37b8e158fc1fc15ae825bf860ff862399795a1dc
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 基础视图

以下三个类提供了创建 Django 视图所需的大部分功能。你可以把它们看作*父级*视图，它们既可以直接使用，也可以被继承。它们可能并不提供项目所需的全部能力，这种情况下还有 Mixin 和通用类视图。

Django 的许多内置类视图都继承自其他类视图或各种 mixin。由于这条继承链非常重要，祖先类记录在 **Ancestors (MRO)** 这一节标题下。MRO 是方法解析顺序（Method Resolution Order）的缩写。

## `View`

**class django.views.generic.base.View**

基础视图类。所有其他类视图都继承自这个基类。它严格来说并不是通用视图，因此也可以从 `django.views` 导入。

**方法流程图**

1. [`setup()`](#django.views.generic.base.View.setup)
2. [`dispatch()`](#django.views.generic.base.View.dispatch)
3. [`http_method_not_allowed()`](#django.views.generic.base.View.http_method_not_allowed)
4. [`options()`](#django.views.generic.base.View.options)

**示例 views.py**：

```python
from django.http import HttpResponse
from django.views import View

class MyView(View):
    def get(self, request, *args, **kwargs):
        return HttpResponse("Hello, World!")
```

**示例 urls.py**：

```python
from django.urls import path

from myapp.views import MyView

urlpatterns = [
    path("mine/", MyView.as_view(), name="my-view"),
]
```

**属性**

**http_method_names**

该视图接受的 HTTP 方法名列表。

默认值：

```python
["get", "post", "put", "patch", "delete", "head", "options", "trace"]
```

**方法**

**classmethod as_view(***initkwargs*)**

返回一个可调用的视图，它接收请求并返回响应：

```python
response = MyView.as_view()(request)
```

返回的视图带有 `view_class` 和 `view_initkwargs` 属性。

在请求/响应周期中调用该视图时，[`setup()`](#django.views.generic.base.View.setup) 方法会把 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 赋给视图的 `request` 属性，并把[从 URL 模式捕获](../../../topics/http/urls/index.md#how-django-processes-a-request)的位置参数和/或关键字参数分别赋给 `args` 和 `kwargs` 属性。随后调用 [`dispatch()`](#django.views.generic.base.View.dispatch)。

如果某个 `View` 子类定义了异步（`async def`）方法处理器，`as_view()` 会把返回的可调用对象标记为协程函数。如果在同一个视图类上同时定义了异步（`async def`）和同步（`def`）处理器，将抛出 `ImproperlyConfigured` 异常。

**setup(*request*, **args*, ***kwargs*)**

在 [`dispatch()`](#django.views.generic.base.View.dispatch) 之前执行关键的视图初始化工作。

把 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 赋给视图的 `request` 属性，并把[从 URL 模式捕获](../../../topics/http/urls/index.md#how-django-processes-a-request)的位置参数和/或关键字参数分别赋给 `args` 和 `kwargs` 属性。

如果重写该方法，你必须调用 `super()`。

**dispatch(*request*, **args*, ***kwargs*)**

视图中的 `view` 部分——即接受一个 `request` 参数再加上其他参数，并返回 HTTP 响应的方法。

默认实现会检查 HTTP 方法，并尝试委托给与该 HTTP 方法同名的方法；`GET` 会被委托给 `get()`，`POST` 会被委托给 `post()`，依此类推。

默认情况下，`HEAD` 请求会被委托给 `get()`。如果你需要以不同于 `GET` 的方式处理 `HEAD` 请求，可以重写 `head()` 方法。示例请参见[支持其他 HTTP 方法](../../../topics/class-based-views/index.md#supporting-other-http-methods)。

**http_method_not_allowed(*request*, **args*, ***kwargs*)**

如果视图被一个它不支持的 HTTP 方法调用，则会改为调用该方法。

默认实现返回 `HttpResponseNotAllowed`，并按 [**RFC 7231**](https://datatracker.ietf.org/doc/html/rfc7231.html#section-6.5.5) 的要求在 `Allow` 响应头中列出允许的方法。响应体为空。

**options(*request*, **args*, ***kwargs*)**

处理对 OPTIONS HTTP 动词的请求响应。返回一个响应，其 `Allow` 响应头包含该视图允许的 HTTP 方法名列表。

如果类上其他 HTTP 方法处理器是异步的（`async def`），那么该响应会被包装成协程函数以便配合 `await` 使用。

## `TemplateView`

**class django.views.generic.base.TemplateView**

渲染给定的模板，其上下文包含 URL 中捕获的参数。

**祖先类（MRO）**

该视图从以下视图继承方法和属性：

- [`django.views.generic.base.TemplateResponseMixin`](../mixins-simple/index.md#django.views.generic.base.TemplateResponseMixin)
- [`django.views.generic.base.ContextMixin`](../mixins-simple/index.md#django.views.generic.base.ContextMixin)
- [`django.views.generic.base.View`](#django.views.generic.base.View)

**方法流程图**

1. [`setup()`](#django.views.generic.base.View.setup)
2. [`dispatch()`](#django.views.generic.base.View.dispatch)
3. [`http_method_not_allowed()`](#django.views.generic.base.View.http_method_not_allowed)
4. [`get_context_data()`](../mixins-simple/index.md#django.views.generic.base.ContextMixin.get_context_data)

**示例 views.py**：

```python
from django.views.generic.base import TemplateView

from articles.models import Article

class HomePageView(TemplateView):
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["latest_articles"] = Article.objects.all()[:5]
        return context
```

**示例 urls.py**：

```python
from django.urls import path

from myapp.views import HomePageView

urlpatterns = [
    path("", HomePageView.as_view(), name="home"),
]
```

**上下文**

- 通过 [`ContextMixin`](../mixins-simple/index.md#django.views.generic.base.ContextMixin) 填充，内容为从为该视图提供服务的 URL 模式中捕获的关键字参数。
- 你也可以使用 [`as_view()`](#django.views.generic.base.View.as_view) 的 [`extra_context`](../mixins-simple/index.md#django.views.generic.base.ContextMixin.extra_context) 关键字参数来添加上下文。

## `RedirectView`

**class django.views.generic.base.RedirectView**

重定向到给定的 URL。

给定的 URL 可以包含字典式字符串格式化，它会把 URL 中捕获的参数代入其中。由于关键字插值是*始终*执行的（即使没有传入参数），URL 中的任何 `"%"` 字符都必须写成 `"%%"`，这样 Python 才会在输出时把它们转换成单个百分号。

如果给定的 URL 为 `None`，Django 将返回 `HttpResponseGone`（410）。

**祖先类（MRO）**

该视图从以下视图继承方法和属性：

- [`django.views.generic.base.View`](#django.views.generic.base.View)

**方法流程图**

1. [`setup()`](#django.views.generic.base.View.setup)
2. [`dispatch()`](#django.views.generic.base.View.dispatch)
3. [`http_method_not_allowed()`](#django.views.generic.base.View.http_method_not_allowed)
4. [`get_redirect_url()`](#django.views.generic.base.RedirectView.get_redirect_url)

**示例 views.py**：

```python
from django.shortcuts import get_object_or_404
from django.views.generic.base import RedirectView

from articles.models import Article

class ArticleCounterRedirectView(RedirectView):
    permanent = False
    query_string = True
    pattern_name = "article-detail"

    def get_redirect_url(self, *args, **kwargs):
        article = get_object_or_404(Article, pk=kwargs["pk"])
        article.update_counter()
        return super().get_redirect_url(*args, **kwargs)
```

**示例 urls.py**：

```python
from django.urls import path
from django.views.generic.base import RedirectView

from article.views import ArticleCounterRedirectView, ArticleDetailView

urlpatterns = [
    path(
        "counter/<int:pk>/",
        ArticleCounterRedirectView.as_view(),
        name="article-counter",
    ),
    path("details/<int:pk>/", ArticleDetailView.as_view(), name="article-detail"),
    path(
        "go-to-django/",
        RedirectView.as_view(url="https://www.djangoproject.com/"),
        name="go-to-django",
    ),
]
```

**属性**

**url**

要重定向到的 URL，以字符串形式给出。或者为 `None`，以抛出 410（Gone）HTTP 错误。

**pattern_name**

要重定向到的 URL 模式的名称。反查时将使用传给该视图的相同 args 和 kwargs。

**permanent**

重定向是否应当是永久的。这里唯一的区别是返回的 HTTP 状态码。如果为 `True`，重定向将使用状态码 301。如果为 `False`，重定向将使用状态码 302。默认情况下，`permanent` 为 `False`。

**query_string**

是否把 GET 查询字符串传递到新位置。如果为 `True`，查询字符串会附加到 URL 后面。如果为 `False`，查询字符串会被丢弃。默认情况下，`query_string` 为 `False`。

**preserve_request**

Django 6.1 中的新功能。

是否在重定向期间保留 HTTP 方法和请求体。如果为 `True`，重定向将使用状态码 307 而不是 302；当 [`permanent`](#django.views.generic.base.RedirectView.permanent) 为 `True` 时，则使用 308 而不是 301。默认情况下，`preserve_request` 为 `False`。

**方法**

**get_redirect_url(**args*, ***kwargs*)**

构造用于重定向的目标 URL。

`args` 和 `kwargs` 参数分别是从 URL 模式捕获的[位置参数和/或关键字参数](../../../topics/http/urls/index.md#how-django-processes-a-request)。

默认实现以 [`url`](#django.views.generic.base.RedirectView.url) 作为起始字符串，并使用 URL 中捕获的命名分组来展开该字符串中的 `%` 命名参数。

如果未设置 [`url`](#django.views.generic.base.RedirectView.url)，`get_redirect_url()` 会尝试使用 URL 中捕获的内容（命名分组和未命名分组都会被使用）反查 [`pattern_name`](#django.views.generic.base.RedirectView.pattern_name)。

如果 [`query_string`](#django.views.generic.base.RedirectView.query_string) 要求，它还会把查询字符串附加到生成的 URL 上。子类可以实现任何它想要的行为，只要该方法返回一个可直接用于重定向的 URL 字符串即可。
