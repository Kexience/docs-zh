---
source_url: https://docs.djangoproject.com/en/6.1/ref/views/
source_hash: sha256:1d2560ed27d12a6f971479833ad25b56a12b30c9bcbcd92454d5b4523a88da9f
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 内置视图

Django 的一些内置视图在[编写视图](../../topics/http/views/index.md)以及文档的其他地方有说明。

## 在开发中提供文件

**static.serve(*request*, *path*, *document_root*, *show_indexes=False*)**

除了项目的静态资源之外，可能还有一些文件，为了方便起见你希望在本地开发时让 Django 为你提供。可以用 [`serve()`](#django.views.static.serve) 视图来提供你交给它的任何目录。（该视图 **并未** 针对生产环境使用做过加固，应仅作为开发辅助手段使用；在生产环境中，你应该用真正的前端 Web 服务器来提供这些文件。）

最常见的例子是 [`MEDIA_ROOT`](../settings/index.md#std-setting-MEDIA_ROOT) 中用户上传的内容。`django.contrib.staticfiles` 是为静态资源设计的，对用户上传的文件没有内置处理，但你可以在 URLconf 中追加类似下面的内容，让 Django 提供 [`MEDIA_ROOT`](../settings/index.md#std-setting-MEDIA_ROOT)：

```python
from django.conf import settings
from django.urls import re_path
from django.views.static import serve

# ... the rest of your URLconf goes here ...

if settings.DEBUG:
    urlpatterns += [
        re_path(
            r"^media/(?P<path>.*)$",
            serve,
            {
                "document_root": settings.MEDIA_ROOT,
            },
        ),
    ]
```

注意，该代码片段假定你的 [`MEDIA_URL`](../settings/index.md#std-setting-MEDIA_URL) 值为 `'media/'`。这会调用 [`serve()`](#django.views.static.serve) 视图，传入来自 URLconf 的路径以及（必需的）`document_root` 参数。

由于定义这个 URL 模式可能变得有点繁琐，Django 附带了一个小的 URL 辅助函数 [`static()`](../urls/index.md#django.conf.urls.static.static)，它接受类似 [`MEDIA_URL`](../settings/index.md#std-setting-MEDIA_URL) 的前缀和视图的点分路径（例如 `'django.views.static.serve'`）作为参数。任何其他函数参数都会透明地传给该视图。

## 错误视图

Django 默认附带几个用于处理 HTTP 错误的视图。要用你自己的自定义视图覆盖它们，请参阅[自定义错误视图](../../topics/http/views/index.md#customizing-error-views)。

### 404（页面未找到）视图

**defaults.page_not_found(*request*, *exception*, *template_name='404.html'*)**

当你在视图中抛出 [`Http404`](../../topics/http/views/index.md#django.http.Http404) 时，Django 会加载一个专门处理 404 错误的特殊视图。默认是视图 [`django.views.defaults.page_not_found()`](#django.views.defaults.page_not_found)，它要么生成一条“Not Found”消息，要么加载并渲染模板 `404.html`（如果你在根模板目录中创建了它）。

默认的 404 视图会向模板传递两个变量：`request_path`，即导致错误的 URL；以及 `exception`，即触发该视图的异常的有用表示（例如包含传给某个 `Http404` 实例的任何消息）。

关于 404 视图有三点需要注意：

- 如果 Django 在检查完 URLconf 中的每个正则表达式后都没找到匹配，也会调用 404 视图。
- 传给 404 视图的是一个 [`RequestContext`](../templates/api/index.md#django.template.RequestContext)，它可以访问由你的模板上下文处理器提供的变量（例如 `MEDIA_URL`）。
- 如果（在你的配置模块中）[`DEBUG`](../settings/index.md#std-setting-DEBUG) 被设为 `True`，那么你的 404 视图将永远不会被使用，取而代之会显示你的 URLconf 以及一些调试信息。

### 500（服务器错误）视图

**defaults.server_error(*request*, *template_name='500.html'*)**

类似地，当视图代码出现运行时错误时，Django 会执行特殊的处理行为。如果某个视图导致异常，Django 默认会调用视图 `django.views.defaults.server_error`，它要么生成一条“Server Error”消息，要么加载并渲染模板 `500.html`（如果你在根模板目录中创建了它）。

默认的 500 视图不向 `500.html` 模板传递任何变量，并用空的 `Context` 渲染，以减少出现额外错误的可能。

如果（在你的配置模块中）[`DEBUG`](../settings/index.md#std-setting-DEBUG) 被设为 `True`，那么你的 500 视图将永远不会被使用，取而代之会显示回溯信息以及一些调试信息。

### 403（HTTP 禁止访问）视图

**defaults.permission_denied(*request*, *exception*, *template_name='403.html'*)**

与 404 和 500 视图类似，Django 有一个处理 403 Forbidden 错误的视图。如果某个视图导致 403 异常，Django 默认会调用视图 `django.views.defaults.permission_denied`。

该视图会加载并渲染你根模板目录中的模板 `403.html`；如果该文件不存在，则改为返回文本 “403 Forbidden”，这符合 [**RFC 9110 第 15.5.4 节**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-15.5.4)（HTTP 1.1 规范）的规定。模板上下文包含 `exception`，即触发该视图的异常的字符串表示。

`django.views.defaults.permission_denied` 由 [`PermissionDenied`](../exceptions/index.md#django.core.exceptions.PermissionDenied) 异常触发。要在视图中拒绝访问，你可以使用类似这样的代码：

```python
from django.core.exceptions import PermissionDenied

def edit(request, pk):
    if not request.user.is_staff:
        raise PermissionDenied
    # ...
```

### 400（错误请求）视图

**defaults.bad_request(*request*, *exception*, *template_name='400.html'*)**

类似地，Django 有一个处理 400 Bad Request 错误的视图。

该视图要么生成一条“Bad Request”消息，要么加载并渲染模板 `400.html`（如果你在根模板目录中创建了它）。它返回状态码 400，表明该错误状况是客户端操作的结果。默认情况下，与触发该视图的异常有关的任何内容都不会传给模板上下文，因为异常消息可能包含文件系统路径之类敏感信息。

`django.views.defaults.bad_request` 由 [`BadRequest`](../exceptions/index.md#django.core.exceptions.BadRequest) 异常触发。此外，当 Django 中抛出 [`SuspiciousOperation`](../exceptions/index.md#django.core.exceptions.SuspiciousOperation) 时，它可能由 Django 的某个组件处理（例如重置会话数据）。如果没有被专门处理，Django 会把当前请求视为 “bad request” 而不是服务器错误，并用 `bad_request` 来处理它。

`bad_request` 视图也只在 [`DEBUG`](../settings/index.md#std-setting-DEBUG) 为 `False` 时才会被使用。
