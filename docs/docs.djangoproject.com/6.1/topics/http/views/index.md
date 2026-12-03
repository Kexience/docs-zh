---
source_url: https://docs.djangoproject.com/en/6.1/topics/http/views/
source_hash: sha256:2743904c22baabf1784279ea86d4ac05f3b67eea92c58606553a76833789381a
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 编写视图

视图函数，或简称为*视图*，是一个接收 Web 请求并返回 Web 响应的 Python 函数。这个响应可以是某个网页的 HTML 内容，也可以是重定向、404 错误、XML 文档、图片……或者实际上任何东西。视图本身包含返回该响应所需的任何任意逻辑。这段代码可以放在你希望的任何位置，只要它在你的 Python 路径上。没有其他要求——可以说没有什么“魔法”。为了把代码*放在某处*，惯例是把视图放在名为 `views.py` 的文件中，置于你的项目或应用目录内。

## 一个简单的视图

下面是一个返回当前日期和时间的视图，以 HTML 文档的形式呈现：

```python
from django.http import HttpResponse
import datetime

def current_datetime(request):
    now = datetime.datetime.now()
    html = '<html lang="en"><body>It is now %s.</body></html>' % now
    return HttpResponse(html)
```

我们逐行过一遍这段代码：

- 首先，我们从 [`django.http`](https://docs.djangoproject.com/en/6.1/ref/request-response/#module-django.http) 模块导入 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 类，以及 Python 的 `datetime` 库。
- 接下来，我们定义一个名为 `current_datetime` 的函数。这就是视图函数。每个视图函数都把 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 对象作为它的第一个参数，该参数通常命名为 `request`。

  请注意，视图函数的名称并不重要；它不必按某种方式命名才能被 Django 识别。我们在这里把它叫 `current_datetime`，是因为这个名称清楚地表明了它的作用。
- 该视图返回一个包含所生成响应的 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 对象。每个视图函数都负责返回一个 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 对象。（也有例外，但我们稍后再讲。）

> **Django 的时区**
>
> Django 包含一个 [`TIME_ZONE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TIME_ZONE) 配置项，默认值为 `America/Chicago`。这很可能不是你所在的地方，所以你可能想在你的配置文件中修改它。

## 把 URL 映射到视图

那么，总结一下，这个视图函数返回一个包含当前日期和时间的 HTML 页面。要在某个特定的 URL 上展示这个视图，你需要创建一个 *URLconf*；说明请参见 [URL 分发器](../urls/index.md)。

## 返回错误

Django 为返回 HTTP 错误码提供了帮助。对于除 200（意为 *“OK”*）之外的许多常见 HTTP 状态码，都有 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 的子类。你可以在[请求/响应](https://docs.djangoproject.com/en/6.1/ref/request-response/#ref-httpresponse-subclasses)文档中找到可用子类的完整列表。要表示错误，请返回这些子类之一的实例，而不是普通的 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse)。例如：

```python
from django.http import HttpResponse, HttpResponseNotFound

def my_view(request):
    # ...
    if foo:
        return HttpResponseNotFound("<h1>Page not found</h1>")
    else:
        return HttpResponse("<h1>Page was found</h1>")
```

并非每种可能的 HTTP 响应码都有专门的子类，因为其中许多并不会那么常见。不过，正如 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 文档中所说，你也可以把 HTTP 状态码传入 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 的构造函数，从而为你想要的任何状态码创建一个返回类。例如：

```python
from django.http import HttpResponse

def my_view(request):
    # ...

    # Return a "created" (201) response code.
    return HttpResponse(status=201)
```

由于 404 错误是迄今为止最常见的 HTTP 错误，处理这类错误有一种更简便的方法。

### `Http404` 异常

**class django.http.Http404**

当你返回诸如 [`HttpResponseNotFound`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponseNotFound) 这样的错误时，你需要负责定义结果错误页面的 HTML：

```python
return HttpResponseNotFound("<h1>Page not found</h1>")
```

为了方便，也因为在站点内拥有一致的 404 错误页面是个好主意，Django 提供了 `Http404` 异常。如果你在视图函数的任何位置抛出 `Http404`，Django 会捕获它并返回应用的标准错误页面，同时附带 HTTP 错误码 404。

用法示例：

```python
from django.http import Http404
from django.shortcuts import render
from polls.models import Poll

def detail(request, poll_id):
    try:
        p = Poll.objects.get(pk=poll_id)
    except Poll.DoesNotExist:
        raise Http404("Poll does not exist")
    return render(request, "polls/detail.html", {"poll": p})
```

为了在 Django 返回 404 时展示自定义的 HTML，你可以创建一个名为 `404.html` 的 HTML 模板，并把它放在模板树的顶层。当 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 设置为 `False` 时，就会使用这个模板。

当 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 为 `True` 时，你可以给 `Http404` 提供一个消息，它会显示在标准的 404 调试模板中。这些消息用于调试目的；它们通常不适合用于生产环境的 404 模板。

## 定制错误视图

Django 中默认的错误视图对大多数 Web 应用来说足够用，但如果你需要任何自定义行为，也可以轻松覆盖它们。像下面这样在你的 URLconf 中指定处理程序（在其他任何地方设置都不会起作用）。

[`page_not_found()`](https://docs.djangoproject.com/en/6.1/ref/views/#django.views.defaults.page_not_found) 视图由 [`handler404`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.conf.urls.handler404) 覆盖：

```python
handler404 = "mysite.views.my_custom_page_not_found_view"
```

[`server_error()`](https://docs.djangoproject.com/en/6.1/ref/views/#django.views.defaults.server_error) 视图由 [`handler500`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.conf.urls.handler500) 覆盖：

```python
handler500 = "mysite.views.my_custom_error_view"
```

[`permission_denied()`](https://docs.djangoproject.com/en/6.1/ref/views/#django.views.defaults.permission_denied) 视图由 [`handler403`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.conf.urls.handler403) 覆盖：

```python
handler403 = "mysite.views.my_custom_permission_denied_view"
```

[`bad_request()`](https://docs.djangoproject.com/en/6.1/ref/views/#django.views.defaults.bad_request) 视图由 [`handler400`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.conf.urls.handler400) 覆盖：

```python
handler400 = "mysite.views.my_custom_bad_request_view"
```

> **另请参见**
>
> 使用 [`CSRF_FAILURE_VIEW`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CSRF_FAILURE_VIEW) 配置项来覆盖 CSRF 错误视图。

### 测试自定义错误视图

要测试自定义错误处理程序的响应，请在测试视图中抛出相应的异常。例如：

```python
from django.core.exceptions import PermissionDenied
from django.http import HttpResponse
from django.test import SimpleTestCase, override_settings
from django.urls import path

def response_error_handler(request, exception=None):
    return HttpResponse("Error handler content", status=403)

def permission_denied_view(request):
    raise PermissionDenied

urlpatterns = [
    path("403/", permission_denied_view),
]

handler403 = response_error_handler

# ROOT_URLCONF must specify the module that contains handler403 = ...
@override_settings(ROOT_URLCONF=__name__)
class CustomErrorHandlerTests(SimpleTestCase):
    def test_handler_renders_template_response(self):
        response = self.client.get("/403/")
        # Make assertions on the response here. For example:
        self.assertContains(response, "Error handler content", status_code=403)
```

## 异步视图

视图除了可以是同步函数之外，也可以是异步（“async”）函数，通常使用 Python 的 `async def` 语法定义。Django 会自动检测它们并在异步上下文中运行。不过，你需要使用基于 ASGI 的异步服务器才能获得它们的性能优势。

下面是一个异步视图的示例：

```python
import datetime
from django.http import HttpResponse

async def current_datetime(request):
    now = datetime.datetime.now()
    html = '<html lang="en"><body>It is now %s.</body></html>' % now
    return HttpResponse(html)
```

你可以在[异步支持](../../async/index.md)中阅读更多关于 Django 异步支持的内容，以及如何最好地使用异步视图。
