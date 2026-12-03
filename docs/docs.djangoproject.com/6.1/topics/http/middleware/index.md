---
source_url: https://docs.djangoproject.com/en/6.1/topics/http/middleware/
source_hash: sha256:5affa3b6369ec7308ff0b9e51a1a6e5c83861867d1fd3223ee21188ccb3438ea
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 中间件

中间件是一套挂钩到 Django 请求/响应处理流程的框架。它是一个轻量、低层的“插件”系统，用于全局性地改变 Django 的输入或输出。

每个中间件组件负责执行某项特定功能。例如，Django 包含一个中间件组件 [`AuthenticationMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.auth.middleware.AuthenticationMiddleware)，它使用会话把用户与请求关联起来。

本文档说明中间件如何工作、如何启用中间件，以及如何编写你自己的中间件。Django 自带一些开箱即用的内置中间件。它们记录在[内置中间件参考](https://docs.djangoproject.com/en/6.1/ref/middleware/)中。

## 编写自己的中间件

中间件工厂是一个可调用对象，它接收一个 `get_response` 可调用对象并返回一个中间件。中间件是一个可调用对象，它接收一个请求并返回一个响应，就像视图一样。

中间件可以写成一个如下所示的函数：

```python
def simple_middleware(get_response):
    # One-time configuration and initialization.

    def middleware(request):
        # Code to be executed for each request before
        # the view (and later middleware) are called.

        response = get_response(request)

        # Code to be executed for each request/response after
        # the view is called.

        return response

    return middleware
```

也可以写成一个其实例可调用的类，如下所示：

```python
class SimpleMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        # One-time configuration and initialization.

    def __call__(self, request):
        # Code to be executed for each request before
        # the view (and later middleware) are called.

        response = self.get_response(request)

        # Code to be executed for each request/response after
        # the view is called.

        return response
```

Django 提供的 `get_response` 可调用对象可能是真正的视图（如果这是列表中最后一个中间件），也可能是链中的下一个中间件。当前中间件不需要知道也不需要关心它到底是什么，只需知道它代表接下来的那一环。

上面是一种略微简化的说法——链中最后一个中间件的 `get_response` 可调用对象并不是真正的视图，而是处理器的一个包装方法，它负责应用[视图中间件](#view-middleware)、用适当的 URL 参数调用视图，并应用[模板响应](#template-response-middleware)中间件和[异常](#exception-middleware)中间件。

中间件既可以只支持同步 Python（默认），也可以只支持异步 Python，或者两者都支持。关于如何声明你所支持的内容，以及如何判断你收到的是哪种请求，详见[异步支持](#async-middleware)。

中间件可以放在你 Python path 上的任何位置。

### `__init__(get_response)`

中间件工厂必须接受一个 `get_response` 参数。你也可以为中间件初始化一些全局状态。请记住两点注意事项：

- Django 只以 `get_response` 参数初始化你的中间件，因此你不能把 `__init__()` 定义为需要任何其他参数。
- 与每个请求调用一次的 `__call__()` 方法不同，`__init__()` 只在 web 服务器启动时被调用*一次*。

### 将中间件标记为未使用

有时在启动时判断某个中间件是否应被使用是很有用的。这些情况下，你的中间件的 `__init__()` 方法可以抛出 [`MiddlewareNotUsed`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.MiddlewareNotUsed)。Django 随后会从中间件处理流程中移除该中间件，并在 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 为 `True` 时向 [django.request](https://docs.djangoproject.com/en/6.1/ref/logging/#django-request-logger) 日志器记录一条调试消息。

## 启用中间件

要启用一个中间件组件，把它添加到 Django 配置中的 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 列表里。

在 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 中，每个中间件组件用一个字符串表示：即中间件工厂的类名或函数名的完整 Python 路径。例如，下面是 [`django-admin
startproject`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-startproject) 创建的默认值：

```python
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
```

Django 安装并不需要任何中间件——如果你愿意，[`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 可以为空——但强烈建议你至少使用 [`CommonMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.common.CommonMiddleware)。

[`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 中的顺序很重要，因为一个中间件可能依赖其他中间件。例如，[`AuthenticationMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.auth.middleware.AuthenticationMiddleware) 把已认证用户存储在会话中；因此它必须在 [`SessionMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.contrib.sessions.middleware.SessionMiddleware) 之后运行。关于 Django 中间件类排序的一些常见提示，见[中间件顺序](https://docs.djangoproject.com/en/6.1/ref/middleware/#middleware-ordering)。

## 中间件顺序与分层

在请求阶段，调用视图之前，Django 会按 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 中定义的顺序自上而下应用中间件。

你可以把它想象成一个洋葱：每个中间件类都是包裹视图的一“层”，而视图位于洋葱的核心。如果请求穿过洋葱的所有层（每一层都调用 `get_response` 把请求传给下一层），一路到达核心处的视图，那么响应随后会在返回途中按相反顺序穿过每一层。

如果某一层决定短路，不调用它的 `get_response` 就直接返回响应，那么该层内部的所有洋葱层（包括视图）都不会看到该请求或响应。响应只会经由请求进来时穿过的那几层返回。

## 其他中间件钩子

除前面描述的基本请求/响应中间件模式外，你还可以给基于类的中间件添加三个其他特殊方法：

### `process_view()`

**process_view(*request*, *view_func*, *view_args*, *view_kwargs*)**

`request` 是一个 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 对象。`view_func` 是 Django 即将使用的 Python 函数。（它是实际的函数对象，而不是函数名的字符串。）`view_args` 是传给视图的位置参数列表，`view_kwargs` 是传给视图的关键字参数字典。`view_args` 和 `view_kwargs` 都不包含视图的第一个参数（`request`）。

`process_view()` 会在 Django 调用视图之前立即被调用。

它应当返回 `None` 或一个 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 对象。如果返回 `None`，Django 将继续处理该请求，执行任何其他 `process_view()` 中间件，然后执行相应的视图。如果返回一个 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 对象，Django 就不会再去调用相应的视图，而是对该 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 应用响应中间件并返回结果。

> **注意**
>
> 如果在视图运行之前于中间件内部、或在 `process_view()` 中访问 [`request.POST`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest.POST)，会使得该中间件之后运行的任何视图都无法[修改该请求的上传处理器](../file-uploads/index.md#modifying-upload-handlers-on-the-fly)，通常应当避免这样做。
>
> [`CsrfViewMiddleware`](https://docs.djangoproject.com/en/6.1/ref/middleware/#django.middleware.csrf.CsrfViewMiddleware) 类可以视为一个例外，因为它提供了 [`csrf_exempt()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.csrf_exempt) 和 [`csrf_protect()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.csrf_protect) 装饰器，让视图能够显式控制 CSRF 校验在什么时候发生。

### `process_exception()`

**process_exception(*request*, *exception*)**

`request` 是一个 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 对象。`exception` 是视图函数抛出的 `Exception` 对象。

当视图抛出异常时，Django 会调用 `process_exception()`。`process_exception()` 应当返回 `None` 或一个 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 对象。如果它返回一个 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 对象，将应用模板响应中间件和响应中间件，并把结果响应返回给浏览器。否则，会启用[默认的异常处理](https://docs.djangoproject.com/en/6.1/ref/views/#error-views)。

同样，在响应阶段中间件按相反顺序运行，其中也包括 `process_exception`。如果某个异常中间件返回了响应，那么该中间件之上各中间件类的 `process_exception` 方法将完全不会被调用。

### `process_template_response()`

**process_template_response(*request*, *response*)**

`request` 是一个 [`HttpRequest`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpRequest) 对象。`response` 是 Django 视图或中间件返回的 [`TemplateResponse`](https://docs.djangoproject.com/en/6.1/ref/template-response/#django.template.response.TemplateResponse) 对象（或等价对象）。

如果响应实例具有 `render()` 方法（表明它是一个 [`TemplateResponse`](https://docs.djangoproject.com/en/6.1/ref/template-response/#django.template.response.TemplateResponse) 或等价对象），`process_template_response()` 会在视图执行完毕之后立即被调用。

它必须返回一个实现了 `render` 方法的响应对象。它可以通过更改 `response.template_name` 和 `response.context_data` 来修改给定的 `response`，也可以创建并返回一个全新的 [`TemplateResponse`](https://docs.djangoproject.com/en/6.1/ref/template-response/#django.template.response.TemplateResponse) 或等价对象。

你不需要显式渲染响应——当所有模板响应中间件都被调用之后，响应会被自动渲染。

在响应阶段中间件按相反顺序运行，其中也包括 `process_template_response()`。

## 处理流式响应

与 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 不同，[`StreamingHttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.StreamingHttpResponse) 没有 `content` 属性。因此，中间件不能再假定所有响应都有 `content` 属性。如果它们需要访问内容，就必须检测流式响应并相应地调整行为：

```python
if response.streaming:
    response.streaming_content = wrap_streaming_content(response.streaming_content)
else:
    response.content = alter_content(response.content)
```

> **注意**
>
> 应当假定 `streaming_content` 大到无法保存在内存中。响应中间件可以用一个新的生成器把它包装起来，但绝不能消费它。包装通常按如下方式实现：
>
> ```python
> def wrap_streaming_content(content):
>     for chunk in content:
>         yield alter_content(chunk)
> ```

[`StreamingHttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.StreamingHttpResponse) 同时允许同步迭代器和异步迭代器。包装函数必须与之匹配。如果你的中间件需要同时支持两种迭代器类型，请检查 [`StreamingHttpResponse.is_async`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.StreamingHttpResponse.is_async)。

## 异常处理

Django 会自动把视图或中间件抛出的异常转换为带有错误状态码的适当 HTTP 响应。[某些异常](https://docs.djangoproject.com/en/6.1/ref/views/#error-views)会被转换为 4xx 状态码，而未知异常会被转换为 500 状态码。

这种转换发生在每个中间件之前和之后（你可以把它看作各层洋葱之间的薄膜），因此每个中间件始终可以信赖：调用它的 `get_response` 可调用对象会得到某种 HTTP 响应。中间件不必费心把对 `get_response` 的调用包在 `try/except` 里，去处理可能由后面的中间件或视图抛出的异常。举例来说，即使链中的下一个中间件抛出 [`Http404`](../views/index.md#django.http.Http404) 异常，你的中间件也不会看到该异常；相反，它得到的会是一个 [`status_code`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse.status_code) 为 404 的 [`HttpResponse`](https://docs.djangoproject.com/en/6.1/ref/request-response/#django.http.HttpResponse) 对象。

你可以把 [`DEBUG_PROPAGATE_EXCEPTIONS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG_PROPAGATE_EXCEPTIONS) 设为 `True`，以跳过这种转换并把异常向上传播。

## 异步支持

中间件可以支持同步请求与异步请求的任意组合。如果中间件无法同时支持两者，Django 会调整请求以适配中间件的要求，但会付出性能代价。

默认情况下，Django 假定你的中间件只能处理同步请求。要改变这一假定，可在你的中间件工厂函数或类上设置以下属性：

- `sync_capable` 是一个布尔值，表示中间件能否处理同步请求。默认为 `True`。
- `async_capable` 是一个布尔值，表示中间件能否处理异步请求。默认为 `False`。

如果你的中间件同时具有 `sync_capable = True` 和 `async_capable = True`，那么 Django 会把请求原样传给它而不做转换。这种情况下，你可以通过使用 `inspect.iscoroutinefunction` 检查传给它的 `get_response` 对象是否为协程函数，来判断你的中间件是否会收到异步请求。

`django.utils.decorators` 模块包含 [`sync_only_middleware()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.decorators.sync_only_middleware)、[`async_only_middleware()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.decorators.async_only_middleware) 和 [`sync_and_async_middleware()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.decorators.sync_and_async_middleware) 装饰器，让你可以把这些标志应用到中间件工厂函数上。

返回的可调用对象必须与 `get_response` 方法的同步或异步性质相匹配。如果你有一个异步的 `get_response`，就必须返回一个协程函数（`async def`）。

`process_view`、`process_template_response` 和 `process_exception` 方法如果提供了，也应当调整为匹配同步/异步模式。不过如果你没有这样做，Django 会按要求逐个适配它们，代价是额外的性能开销。

下面是一个如何创建同时支持两者的中间件函数的例子：

```python
from inspect import iscoroutinefunction
from django.utils.decorators import sync_and_async_middleware

@sync_and_async_middleware
def simple_middleware(get_response):
    # One-time configuration and initialization goes here.
    if iscoroutinefunction(get_response):

        async def middleware(request):
            # Do something here!
            response = await get_response(request)
            return response

    else:

        def middleware(request):
            # Do something here!
            response = get_response(request)
            return response

    return middleware
```

> **注意**
>
> 如果你声明一个同时支持同步和异步调用的混合中间件，你所收到的调用类型可能与底层视图不匹配。Django 会优化中间件调用栈，使同步/异步切换尽可能少。
>
> 因此，即使你包裹的是一个异步视图，如果在你与视图之间还有其他同步中间件，你也可能以同步模式被调用。

使用基于类的异步中间件时，你必须确保实例被正确标记为协程函数：

```python
from inspect import iscoroutinefunction, markcoroutinefunction

class AsyncMiddleware:
    async_capable = True
    sync_capable = False

    def __init__(self, get_response):
        self.get_response = get_response
        if iscoroutinefunction(self.get_response):
            markcoroutinefunction(self)

    async def __call__(self, request):
        response = await self.get_response(request)
        # Some logic ...
        return response
```

## 升级 Django 1.10 之前风格的中间件

**class django.utils.deprecation.MiddlewareMixin**

Django 提供了 `django.utils.deprecation.MiddlewareMixin`，用于简化编写同时兼容 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 和旧式 `MIDDLEWARE_CLASSES`、并支持同步与异步请求的中间件类。Django 自带的所有中间件类都兼容这两种配置。

该 mixin 提供了一个 `__init__()` 方法，它要求一个 `get_response` 参数，并把该参数存到 `self.get_response` 中。

`__call__()` 方法：

1. 调用 `self.process_request(request)`（如果已定义）。
2. 调用 `self.get_response(request)`，从后续中间件和视图获取响应。
3. 调用 `self.process_response(request, response)`（如果已定义）。
4. 返回该响应。

如果与 `MIDDLEWARE_CLASSES` 一起使用，`__call__()` 方法将永远不会被使用；Django 会直接调用 `process_request()` 和 `process_response()`。

大多数情况下，继承这个 mixin 就足以让旧式中间件以充分的向后兼容性适配新系统。新的短路语义对既有中间件来说是无害甚至有益的。在少数情况下，某个中间件类可能需要做一些改动才能适应新语义。

以下是使用 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 与使用 `MIDDLEWARE_CLASSES` 之间的行为差异：

1. 在 `MIDDLEWARE_CLASSES` 下，每个中间件的 `process_response` 方法总会被调用，即使更早的某个中间件通过从它的 `process_request` 方法返回响应而短路。在 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 下，中间件的行为更像洋葱：响应在返回时穿过的层，与请求在进入时穿过的层相同。如果某个中间件短路，则只有该中间件以及 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 中排在它之前的中间件会看到该响应。
2. 在 `MIDDLEWARE_CLASSES` 下，`process_exception` 会应用于中间件 `process_request` 方法抛出的异常。在 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 下，`process_exception` 只应用于视图（或 [`TemplateResponse`](https://docs.djangoproject.com/en/6.1/ref/template-response/#django.template.response.TemplateResponse) 的 `render` 方法）抛出的异常。中间件抛出的异常会被转换为适当的 HTTP 响应，然后传给下一个中间件。
3. 在 `MIDDLEWARE_CLASSES` 下，如果某个 `process_response` 方法抛出异常，所有更早的中间件的 `process_response` 方法都会被跳过，并且总会返回 `500 Internal Server Error` HTTP 响应（即使抛出的异常是例如 [`Http404`](../views/index.md#django.http.Http404)）。在 [`MIDDLEWARE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MIDDLEWARE) 下，中间件抛出的异常会立即被转换为适当的 HTTP 响应，然后链中的下一个中间件会看到该响应。中间件绝不会因某个中间件抛出异常而被跳过。
