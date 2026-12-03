---
source_url: https://docs.djangoproject.com/en/6.1/topics/class-based-views/
source_hash: sha256:4072522e4cbde92f72150eaa1b1ce9a9f731c2368228254178d91b542cd9c047
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 基于类的视图

视图是一个可调用对象，它接收请求并返回响应。视图可以不只是函数，Django 提供了一些可以用作视图的类作为示例。它们让你能够利用继承和 mixin 来组织视图并复用代码。此外还有一些用于特定任务的通用视图，我们稍后会讲到，但你可能想针对自己的用例设计自己的可复用视图结构。完整细节参见[基于类的视图参考文档](https://docs.djangoproject.com/en/6.1/ref/class-based-views/)。

- 基于类的视图简介
- 内置的基于类的通用视图
- 用基于类的视图处理表单
- 在基于类的视图中使用 mixin

> **有社区维护的解决方案！**
>
> Django 拥有繁荣的生态。[社区生态](https://www.djangoproject.com/community/ecosystem/#forms-views)页面上列出了一些基于 Django 基于类视图构建的通用视图扩展。Django Packages 的[基于类的视图汇总](https://djangopackages.org/grids/g/cbv/)还有更多选择！

## 基本示例

Django 提供的基视图类可以适用于广泛的应用场景。所有视图都继承自 [`View`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View) 类，它负责把视图链接到 URL、HTTP 方法分发以及其他常见功能。[`RedirectView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.RedirectView) 提供 HTTP 重定向，而 [`TemplateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.TemplateView) 扩展基类，使它还能渲染模板。

## 在 URLconf 中使用

使用通用视图最直接的方式是直接在 URLconf 中创建它们。如果你只想改动基于类视图上的少数几个属性，可以把它们直接传进 [`as_view()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View.as_view) 方法调用中：

```python
from django.urls import path
from django.views.generic import TemplateView

urlpatterns = [
    path("about/", TemplateView.as_view(template_name="about.html")),
]
```

传给 [`as_view()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View.as_view) 的任何参数都会覆盖在类上设置的属性。在这个例子里，我们在 `TemplateView` 上设置了 `template_name`。对于 [`RedirectView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.RedirectView) 上的 `url` 属性，也可以使用类似的覆盖方式。

## 继承通用视图

使用通用视图的第二种、也是更强大的方式，是从已有的视图继承，并在子类中覆盖属性（例如 `template_name`）或方法（例如 `get_context_data`），以提供新的值或方法。例如，考虑一个只显示一个模板 `about.html` 的视图。Django 有一个通用视图可以做到这点——[`TemplateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.TemplateView)——所以我们可以继承它，并覆盖模板名称：

```python
# some_app/views.py
from django.views.generic import TemplateView

class AboutView(TemplateView):
    template_name = "about.html"
```

然后我们需要把这个新视图加到 URLconf 中。[`TemplateView`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.TemplateView) 是一个类，不是函数，所以我们把 URL 指向 [`as_view()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View.as_view) 类方法，它为基于类的视图提供了一个类似函数的入口：

```python
# urls.py
from django.urls import path
from some_app.views import AboutView

urlpatterns = [
    path("about/", AboutView.as_view()),
]
```

关于如何使用内置通用视图的更多信息，请参阅下一篇关于[通用基于类的视图](generic-display/index.md)的主题。

### 支持其他 HTTP 方法

假设有人想通过 HTTP 使用这些视图作为 API 来访问我们的图书库。API 客户端会时不时连接并下载自上次访问以来出版的图书数据。但如果此后没有出现新书，那么从数据库取出图书、渲染完整响应并发送给客户端就是浪费 CPU 时间和带宽。更好的做法可能是询问 API 最近一本书是什么时候出版的。

我们在 URLconf 中把这个 URL 映射到图书列表视图：

```python
from django.urls import path
from books.views import BookListView

urlpatterns = [
    path("books/", BookListView.as_view()),
]
```

然后是视图：

```python
from django.http import HttpResponse
from django.views.generic import ListView
from books.models import Book

class BookListView(ListView):
    model = Book

    def head(self, *args, **kwargs):
        last_book = self.get_queryset().latest("publication_date")
        response = HttpResponse(
            # RFC 1123 date format.
            headers={
                "Last-Modified": last_book.publication_date.strftime(
                    "%a, %d %b %Y %H:%M:%S GMT"
                )
            },
        )
        return response
```

如果通过 `GET` 请求访问该视图，响应中会返回一个对象列表（使用 `book_list.html` 模板）。但如果客户端发出 `HEAD` 请求，响应体为空，`Last-Modified` 头会指明最近一本书的出版时间。基于这些信息，客户端可以自行决定是否下载完整的对象列表。

## 异步的基于类的视图

除了前面展示的同步（`def`）方法处理器之外，`View` 的子类还可以定义异步（`async def`）方法处理器，以便用 `await` 利用异步代码：

```python
import asyncio
from django.http import HttpResponse
from django.views import View

class AsyncView(View):
    async def get(self, request, *args, **kwargs):
        # Perform io-blocking view logic using await, sleep for example.
        await asyncio.sleep(1)
        return HttpResponse("Hello async world!")
```

在单个视图类内部，所有用户定义的方法处理器必须全部是同步的（使用 `def`），或者全部是异步的（使用 `async def`）。如果在 `as_view()` 中混用 `def` 和 `async def` 声明，会抛出 `ImproperlyConfigured` 异常。

Django 会自动检测异步视图，并在异步上下文中运行它们。你可以在[异步支持](../async/index.md)中进一步了解 Django 的异步支持，以及如何最好地使用异步视图。
