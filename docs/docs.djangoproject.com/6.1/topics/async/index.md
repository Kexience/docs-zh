---
source_url: https://docs.djangoproject.com/en/6.1/topics/async/
source_hash: sha256:3d15a9d05a786abb99a744fe8a3c301a931da6589b7a98188e69213bcc9f7ce5
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 异步支持

Django 支持编写异步（“async”）视图；如果你在 [ASGI](https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/) 下运行，还能获得完全启用异步的请求栈。异步视图在 WSGI 下也能工作，但每个请求会多出一点适配开销（见[性能](#async-performance)），并且无法高效地处理长时间运行的请求。

Django 的许多部分都提供异步 API，包括[ORM](../db/queries/index.md#async-queries)、缓存框架、认证、会话和信号。对于其他代码，[`sync_to_async()`](#asgiref.sync.sync_to_async) 适配器是一座低成本的桥梁（见[性能](#async-performance)）。大量原生异步的 Python 库也可以集成进来。

## 异步视图

只要让视图的可调用部分返回协程，任何视图都可以声明为异步——通常通过 `async def` 实现。对于函数视图，这意味着用 `async def` 声明整个视图；对于基于类的视图，这意味着把 `get()`、`post()` 等 HTTP 方法处理器声明为 `async def`（而不是它的 `__init__()` 或 `as_view()`）。

> **Note**
>
> Django 使用 `inspect.iscoroutinefunction` 来判断你的视图是否为异步。如果你自己实现了返回协程的方法，请务必使用 `inspect.markcoroutinefunction`，以便该函数返回 `True`。

在 WSGI 服务器下，异步视图会在各自独立的一次性事件循环中运行。这意味着你可以使用异步特性，比如并发的异步 HTTP 请求，而不会有任何问题，但你无法获得异步栈带来的好处。

主要好处是能够在不使用 Python 线程的情况下服务成百上千个连接。这样你就可以使用慢速流式传输、长轮询以及其他令人兴奋的响应类型。

如果想使用这些，你需要改用 [ASGI](https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/) 部署 Django。

> **Note**
>
> 完全异步的请求栈要求端到端的异步中间件。当一段同步中间件夹在 ASGI 服务器与异步视图之间时，Django 会通过在自己的线程中运行它来适配；关于开销权衡见[性能](#async-performance)。
>
> Django 自带的中间件同时支持[同步与异步](../http/middleware/index.md#async-middleware)。第三方中间件可能不支持。要查看 Django 适配了哪些中间件，请为 `django.request` 日志器开启调试级别日志，并查找关于*“Asynchronous handler adapted for middleware …”*的日志消息。

在 ASGI 和 WSGI 两种模式下，你仍然可以安全地利用异步支持来并发而非串行地运行代码。在处理外部 API 或数据存储时，这尤其方便。

如果你想调用 Django 中仍然是同步的部分，就需要用 [`sync_to_async()`](#asgiref.sync.sync_to_async) 调用把它包起来。例如：

```python
from asgiref.sync import sync_to_async

results = await sync_to_async(sync_function, thread_sensitive=True)(pk=123)
```

如果你不小心从异步视图中调用了 Django 中仅支持同步的部分，就会触发 Django 的[异步安全保护](#async-safety)，以保护你的数据不被破坏。

### 装饰器

以下装饰器既可用于同步视图函数，也可用于异步视图函数：

- [`cache_control()`](../http/decorators/index.md#django.views.decorators.cache.cache_control)
- [`never_cache()`](../http/decorators/index.md#django.views.decorators.cache.never_cache)
- [`no_append_slash()`](../http/decorators/index.md#django.views.decorators.common.no_append_slash)
- [`csp_override()`](https://docs.djangoproject.com/en/6.1/ref/csp/#django.views.decorators.csp.csp_override)
- [`csp_report_only_override()`](https://docs.djangoproject.com/en/6.1/ref/csp/#django.views.decorators.csp.csp_report_only_override)
- [`csrf_exempt()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.csrf_exempt)
- [`csrf_protect()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.csrf_protect)
- [`ensure_csrf_cookie()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.ensure_csrf_cookie)
- [`requires_csrf_token()`](https://docs.djangoproject.com/en/6.1/ref/csrf/#django.views.decorators.csrf.requires_csrf_token)
- [`sensitive_variables()`](https://docs.djangoproject.com/en/6.1/howto/error-reporting/#django.views.decorators.debug.sensitive_variables)
- [`sensitive_post_parameters()`](https://docs.djangoproject.com/en/6.1/howto/error-reporting/#django.views.decorators.debug.sensitive_post_parameters)
- [`gzip_page()`](../http/decorators/index.md#django.views.decorators.gzip.gzip_page)
- [`condition()`](../http/decorators/index.md#django.views.decorators.http.condition)
- `conditional_page()`
- [`etag()`](../http/decorators/index.md#django.views.decorators.http.etag)
- [`last_modified()`](../http/decorators/index.md#django.views.decorators.http.last_modified)
- [`require_http_methods()`](../http/decorators/index.md#django.views.decorators.http.require_http_methods)
- [`require_GET()`](../http/decorators/index.md#django.views.decorators.http.require_GET)
- [`require_POST()`](../http/decorators/index.md#django.views.decorators.http.require_POST)
- [`require_safe()`](../http/decorators/index.md#django.views.decorators.http.require_safe)
- [`vary_on_cookie()`](../http/decorators/index.md#django.views.decorators.vary.vary_on_cookie)
- [`vary_on_headers()`](../http/decorators/index.md#django.views.decorators.vary.vary_on_headers)
- `xframe_options_deny()`
- `xframe_options_sameorigin()`
- `xframe_options_exempt()`

例如：

```python
from django.views.decorators.cache import never_cache

@never_cache
def my_sync_view(request): ...

@never_cache
async def my_async_view(request): ...
```

[`method_decorator()`](https://docs.djangoproject.com/en/6.1/ref/utils/#django.utils.decorators.method_decorator) 可用于异步方法，包括 `async def` 视图处理器。但请注意，如果你要在带异步处理器的 `View` 上装饰 [`dispatch()`](https://docs.djangoproject.com/en/6.1/ref/class-based-views/base/#django.views.generic.base.View.dispatch)，就需要重写 `dispatch`，让它同样成为 `async def`：

```python
class MyClass(View):
    @method_decorator(never_cache)
    async def dispatch(self, *args, **kwargs):
        return await super().dispatch(*args, **kwargs)

    async def get(self, request): ...

    async def post(self, request): ...
```

这里，因为我们装饰的是 `dispatch`，而不是各个处理器方法，所以需要让 `dispatch` 成为异步的，这样 `method_decorator` 才能正确地把结果方法标记为协程函数。

### 查询与 ORM

除少数例外，Django 可以异步地执行 ORM 查询：

```python
async for author in Author.objects.filter(name__startswith="A"):
    book = await author.books.afirst()
```

详细说明见[异步查询](../db/queries/index.md#async-queries)，简而言之：

- 所有会触发 SQL 查询的 `QuerySet` 方法都有一个以 `a` 为前缀的异步版本。
- 所有 QuerySet 都支持 `async for`（包括 `values()` 与 `values_list()` 的输出）。

使用数据库的异步模型方法也受支持：

```python
async def make_book(*args, **kwargs):
    book = Book(...)
    await book.asave(using="secondary")

async def make_book_with_tags(tags, *args, **kwargs):
    book = await Book.objects.acreate(...)
    await book.tags.aset(tags)
```

事务目前还不支持异步模式。如果你有一段代码需要事务行为，我们建议把那段代码写成单个同步函数，并用 [`sync_to_async()`](#asgiref.sync.sync_to_async) 调用它。

通过 [`CONN_MAX_AGE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-CONN_MAX_AGE) 配置项设置的[持久数据库连接](https://docs.djangoproject.com/en/6.1/ref/databases/#persistent-database-connections)，在异步模式下也应禁用。请改用数据库后端内置的连接池（如果可用），或者根据需要调研第三方连接池方案。与同步 Django 一样，单个进程内的并发请求共享该连接池，因此请按目标并发查询数来设定其大小。

### 性能

当运行模式与视图不匹配时（例如在 WSGI 下运行异步视图，或在 ASGI 下运行传统的同步视图），Django 必须模拟另一种调用风格才能让你的代码运行。这种适配的单次开销很小：在复用运行中事件循环的请求内 ASGI 路径上约为几十微秒，而在管理命令、后台任务和脚本所用的冷启动路径上约为几百微秒。相对于以毫秒计的典型请求时间，这本身很少被察觉，但随着活跃线程数增长，在 GIL 争用下就可能变得明显。

如果你发现自己在紧凑循环中逐行或逐个操作地包装，请重构代码，让循环运行在单次 [`sync_to_async()`](#asgiref.sync.sync_to_async)（或 [`async_to_sync()`](#asgiref.sync.async_to_sync)）跨越之内。这样，上下文切换的单次开销就被分摊到整个循环上，实际上消失了。

同样的单次适配开销也适用于中间件。Django 会尽量减少同步与异步之间的上下文切换次数。如果你使用 ASGI 服务器，但所有中间件和视图都是同步的，它只会切换一次，即在进入中间件栈之前。

但如果你把同步中间件放在 ASGI 服务器与异步视图之间，它就必须为中间件切换到同步模式，然后再为视图切回异步模式。Django 还会为中间件异常传播保持同步线程开启。对于会访问 ORM 然后返回的请求/响应视图，这通常不是什么明显的代价。它最主要的影响在于：当你使用 ASGI 在非 ORM I/O 上追求高进程内并发时（例如上游 HTTP 扇出、服务器发送事件或其他长连接请求），每个请求多出的线程会限制这种并发。

你应该自己做性能测试，看看 ASGI 与 WSGI 对你的代码有什么影响。在某些情况下，即使是纯同步的代码库在 ASGI 下也可能获得性能提升，因为请求处理代码仍然全部以异步方式运行。一般而言，只有项目中存在异步代码时，你才会想启用 ASGI 模式。

### 处理断开连接

对于长连接请求，客户端可能在视图返回响应之前断开。此时，视图中会抛出 `asyncio.CancelledError`。你可以捕获该错误，并在需要执行清理时处理它：

```python
async def my_view(request):
    try:
        # Do some work
        ...
    except asyncio.CancelledError:
        # Handle disconnect
        raise
```

你也可以[在流式响应中处理客户端断开](https://docs.djangoproject.com/en/6.1/ref/request-response/#request-response-streaming-disconnect)。

## 异步安全

**DJANGO_ALLOW_ASYNC_UNSAFE**

Django 的某些关键部分无法在异步环境中安全运行，因为它们拥有不感知协程的全局状态。这些部分被归类为“异步不安全”，并受到保护，不会在异步环境中执行。ORM 的同步 API 是主要例子，但还有其他部分也以这种方式受到保护。

如果你尝试从存在*运行中事件循环*的线程运行其中任何一部分，就会得到 [`SynchronousOnlyOperation`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.SynchronousOnlyOperation) 错误。注意，你不必直接身处异步函数内部才会触发该错误。如果你从异步函数中直接调用了同步函数而没有使用 [`sync_to_async()`](#asgiref.sync.sync_to_async) 或类似手段，也可能发生这种情况。这是因为你的代码仍然运行在带有活跃事件循环的线程中，即使它并未被声明为异步代码。

如果遇到该错误，你应该修改代码，不要在异步上下文中调用有问题的代码。反过来，把与异步不安全函数打交道的代码写在它自己的同步函数中，并用 [`asgiref.sync.sync_to_async()`](#asgiref.sync.sync_to_async)（或在独立线程中运行同步代码的其他任何方式）调用它。

异步上下文可能是由你运行 Django 代码的环境强加给你的。例如，[Jupyter](https://jupyter.org/) notebook 和 [IPython](https://ipython.org) 交互式 shell 都会透明地提供活跃事件循环，从而更容易与异步 API 交互。

如果你使用的是 IPython shell，可以在 IPython 提示符下运行以下命令来禁用该事件循环：

```bash
%autoawait off
```

这样可以让你运行同步代码而不产生 [`SynchronousOnlyOperation`](https://docs.djangoproject.com/en/6.1/ref/exceptions/#django.core.exceptions.SynchronousOnlyOperation) 错误；不过，你也就无法 `await` 异步 API 了。要重新打开事件循环，请运行：

```bash
%autoawait on
```

如果你所处的不是 IPython 环境（或者由于某种原因无法在 IPython 中关闭 `autoawait`），你*确信*代码不可能被并发运行，并且你*绝对*需要从异步上下文中运行同步代码，那么可以把 [`DJANGO_ALLOW_ASYNC_UNSAFE`](#envvar-DJANGO_ALLOW_ASYNC_UNSAFE) 环境变量设为任意值来禁用该警告。

> **Warning**
>
> 如果启用该选项，并且存在对 Django 异步不安全部分的并发访问，你可能会遭受数据丢失或损坏。请格外小心，不要在生产环境中使用。

如果你需要在 Python 内部这样做，请通过 `os.environ` 完成：

```python
import os

os.environ["DJANGO_ALLOW_ASYNC_UNSAFE"] = "true"
```

## 异步适配函数

从异步上下文调用同步代码，或者反过来，都需要适配调用风格。为此有两个适配函数，来自 `asgiref.sync` 模块：[`async_to_sync()`](#asgiref.sync.async_to_sync) 和 [`sync_to_async()`](#asgiref.sync.sync_to_async)。它们在保持兼容性的同时，用于在两种调用风格之间过渡。

这些适配函数在 Django 中被广泛使用。[asgiref](https://pypi.org/project/asgiref/) 包本身是 Django 项目的一部分，当你用 `pip` 安装 Django 时，它会作为依赖自动安装。

### `async_to_sync()`

**async_to_sync(*async_function*, *force_new_loop=False*)**

接收一个异步函数，返回一个包装它的同步函数。既可以直接作为包装器使用，也可以作为装饰器使用：

```python
from asgiref.sync import async_to_sync

async def get_data(): ...

sync_get_data = async_to_sync(get_data)

@async_to_sync
async def get_other_data(): ...
```

如果当前线程存在事件循环，异步函数就在该事件循环中运行。如果没有当前事件循环，则会专门为这次异步调用启动一个新的事件循环，并在完成后再次关闭。无论哪种情况，异步函数都会在不同于调用方代码的线程上执行。

threadlocal 和 contextvars 的值在双向跨越边界时都会被保留。

[`async_to_sync()`](#asgiref.sync.async_to_sync) 本质上是 Python 标准库中 [`asyncio.run()`](https://docs.python.org/3/library/asyncio-runner.html#asyncio.run) 函数的一个更强大的版本。除了确保 threadlocal 正常工作，当 [`sync_to_async()`](#asgiref.sync.sync_to_async) 包装器用在它下面时，它还会启用该包装器的 `thread_sensitive` 模式。在冷路径中（没有运行中的事件循环），它要付出启动全新事件循环的代价，就像 [`asyncio.run()`](https://docs.python.org/3/library/asyncio-runner.html#asyncio.run) 一样；当事件循环已经在运行时（请求内的 ASGI 情形），则复用运行中的循环，开销相应降低。

### `sync_to_async()`

**sync_to_async(*sync_function*, *thread_sensitive=True*)**

接收一个同步函数，返回一个包装它的异步函数。既可以直接作为包装器使用，也可以作为装饰器使用：

```python
from asgiref.sync import sync_to_async

async_function = sync_to_async(sync_function, thread_sensitive=False)
async_function = sync_to_async(sensitive_sync_function, thread_sensitive=True)

@sync_to_async
def sync_function(): ...
```

threadlocal 和 contextvars 的值在双向跨越边界时都会被保留。

同步函数在编写时往往假定它们都运行在主线程中，因此 [`sync_to_async()`](#asgiref.sync.sync_to_async) 有两种线程模式：

- `thread_sensitive=True`（默认值）：同步函数将与所有其他 `thread_sensitive` 函数在同一线程中运行。如果主线程是同步的，并且你使用了 [`async_to_sync()`](#asgiref.sync.async_to_sync) 包装器，那么这个线程就是主线程。
- `thread_sensitive=False`：同步函数将在一个全新的线程中运行，调用完成后该线程即被关闭。

线程敏感模式相当特殊，它做了大量工作来让所有函数在同一线程中运行。但请注意，它*依赖于在其上方的调用栈中使用* [`async_to_sync()`](#asgiref.sync.async_to_sync) *才能正确地在主线程上运行*。如果你使用 `asyncio.run()` 或类似方式，它就会退回到在单个共享线程中运行线程敏感函数，但那个线程不是主线程。

Django 之所以需要这个，是因为许多库（特别是数据库适配器）要求在创建它们的同一线程中访问。此外，大量现有 Django 代码假定自己都在同一线程中运行，例如中间件向请求添加内容以供稍后在视图中使用。

为了不给这些代码引入潜在的兼容性问题，我们选择增加这个模式，让所有现有的 Django 同步代码都在同一线程中运行，从而与异步模式完全兼容。注意，同步代码所在的线程始终与调用它的任何异步代码*不同*，因此应避免传递原始数据库句柄或其他线程敏感引用。

在单个请求内，多次 `thread_sensitive` 调用会在该请求的工作线程上串行执行，但每个请求都有自己的按上下文分配的工作线程，因此并发请求彼此*不会*串行。这与 Django 的每线程一个连接的模型一致，其他异步数据库库也适用同样的限制——在单个连接上并发查询会因锁而串行。要支持更多并发请求，应相应增大连接池，而不是禁用 `thread_sensitive`。

实践中，这一限制意味着在调用 `sync_to_async()` 时不应传递数据库 `connection` 对象的特性。这样做会触发线程安全检查：

```pycon
# DJANGO_SETTINGS_MODULE=settings.py python -m asyncio
>>> import asyncio
>>> from asgiref.sync import sync_to_async
>>> from django.db import connection
>>> # In an async context so you cannot use the database directly:
>>> connection.cursor()
django.core.exceptions.SynchronousOnlyOperation: You cannot call this from
an async context - use a thread or sync_to_async.
>>> # Nor can you pass resolved connection attributes across threads:
>>> await sync_to_async(connection.cursor)()
django.db.utils.DatabaseError: DatabaseWrapper objects created in a thread
can only be used in that same thread. The object with alias 'default' was
created in thread id 4371465600 and this is thread id 6131478528.
```

相反，你应该把所有数据库访问封装在一个辅助函数中，该函数可以用 `sync_to_async()` 调用，而不依赖调用方代码中的连接对象。
