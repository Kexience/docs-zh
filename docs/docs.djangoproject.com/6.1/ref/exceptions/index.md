---
source_url: https://docs.djangoproject.com/en/6.1/ref/exceptions/
source_hash: sha256:09b58ae26df98eba160fc0a157077a7bf6014a8baa7ec3bb87271ec4a2e7be10
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# Django 异常

Django 会抛出一些自己的异常，也会抛出标准的 Python 异常。

## Django 核心异常

Django 核心异常类定义在 `django.core.exceptions` 中。

### `AppRegistryNotReady`

**exception AppRegistryNotReady[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/exceptions.py#L16)**

当试图在[应用加载过程](../applications/index.md#app-loading-process)（该过程会初始化 ORM）完成之前使用模型时，会抛出这个异常。

### `ObjectDoesNotExist`

**exception ObjectDoesNotExist[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/exceptions.py#L22)**

[`Model.DoesNotExist`](../models/class/index.md#django.db.models.Model.DoesNotExist) 异常的基类。针对 `ObjectDoesNotExist` 的 `try/except` 会捕获所有模型的 [`DoesNotExist`](../models/class/index.md#django.db.models.Model.DoesNotExist) 异常。

参见 [`get()`](../models/querysets/index.md#django.db.models.query.QuerySet.get)。

### `ObjectNotUpdated`

Django 6.0 新增。

**exception ObjectNotUpdated[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/exceptions.py#L28)**

[`Model.NotUpdated`](../models/class/index.md#django.db.models.Model.NotUpdated) 异常的基类。针对 `ObjectNotUpdated` 的 `try/except` 会捕获所有模型的 [`NotUpdated`](../models/class/index.md#django.db.models.Model.NotUpdated) 异常。

参见 [`save()`](../models/instances/index.md#django.db.models.Model.save)。

### `EmptyResultSet`

**exception EmptyResultSet[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/exceptions.py#L250)**

如果查询不会返回任何结果，`EmptyResultSet` 可能会在查询生成期间被抛出。大多数 Django 项目不会遇到这个异常，但在实现自定义查找和表达式时它可能有用。

### `FullResultSet`

**exception FullResultSet[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/exceptions.py#L256)**

如果查询会匹配所有内容，`FullResultSet` 可能会在查询生成期间被抛出。大多数 Django 项目不会遇到这个异常，但在实现自定义查找和表达式时它可能有用。

### `FieldDoesNotExist`

**exception FieldDoesNotExist[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/exceptions.py#L10)**

当所请求的字段在模型或其父模型上不存在时，模型的 `_meta.get_field()` 方法会抛出 `FieldDoesNotExist` 异常。

### `MultipleObjectsReturned`

**exception MultipleObjectsReturned[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/exceptions.py#L32)**

[`Model.MultipleObjectsReturned`](../models/class/index.md#django.db.models.Model.MultipleObjectsReturned) 异常的基类。针对 `MultipleObjectsReturned` 的 `try/except` 会捕获所有模型的 [`MultipleObjectsReturned`](../models/class/index.md#django.db.models.Model.MultipleObjectsReturned) 异常。

参见 [`get()`](../models/querysets/index.md#django.db.models.query.QuerySet.get)。

### `SuspiciousOperation`

**exception SuspiciousOperation[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/exceptions.py#L38)**

当用户执行了从安全角度看应被视为可疑的操作（例如篡改会话 cookie）时，会抛出 [`SuspiciousOperation`](#django.core.exceptions.SuspiciousOperation) 异常。`SuspiciousOperation` 的子类包括：

- `DisallowedHost`
- `DisallowedModelAdminLookup`
- `DisallowedModelAdminToField`
- `DisallowedRedirect`
- `InvalidSessionKey`
- `RequestDataTooBig`
- `SuspiciousFileOperation`
- `SuspiciousMultipartForm`
- `SuspiciousSession`
- `TooManyFieldsSent`
- `TooManyFilesSent`

如果 `SuspiciousOperation` 异常到达 ASGI/WSGI 处理器层级，它会以 `Error` 级别被记录，并导致一个 [`HttpResponseBadRequest`](../request-response/index.md#django.http.HttpResponseBadRequest)。更多信息请参阅[日志文档](../../topics/logging/index.md)。

### `PermissionDenied`

**exception PermissionDenied[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/exceptions.py#L105)**

当用户没有执行所请求操作的权限时，会抛出 [`PermissionDenied`](#django.core.exceptions.PermissionDenied) 异常。

### `ViewDoesNotExist`

**exception ViewDoesNotExist[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/exceptions.py#L111)**

当所请求的视图不存在时，[`django.urls`](../urlresolvers/index.md#module-django.urls) 会抛出 [`ViewDoesNotExist`](#django.core.exceptions.ViewDoesNotExist) 异常。

### `MiddlewareNotUsed`

**exception MiddlewareNotUsed[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/exceptions.py#L117)**

当某个中间件在服务器配置中未被使用时，会抛出 [`MiddlewareNotUsed`](#django.core.exceptions.MiddlewareNotUsed) 异常。

### `ImproperlyConfigured`

**exception ImproperlyConfigured[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/exceptions.py#L123)**

当 Django 在某种程度上配置不当时，会抛出 [`ImproperlyConfigured`](#django.core.exceptions.ImproperlyConfigured) 异常——例如，`settings.py` 中的某个值不正确或无法解析。

### `FieldError`

**exception FieldError[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/exceptions.py#L129)**

当模型字段出现问题时，会抛出 [`FieldError`](#django.core.exceptions.FieldError) 异常。这可能由若干原因造成：

- 模型中的某个字段与抽象基类中同名字段冲突
- 排序导致无限循环
- 无法从过滤参数中解析某个关键字
- 无法从查询参数中的某个关键字确定字段
- 不允许在指定字段上进行联接
- 字段名无效
- 查询中包含无效的 order_by 参数

### `FieldFetchBlocked`

Django 6.1 新增。

**exception FieldFetchBlocked[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/exceptions.py#L135)**

当某字段将要被按需取回，而 [`FETCH_RAISE`](../../topics/db/fetch-modes/index.md#django.db.models.FETCH_RAISE) 取回模式处于激活状态时抛出。

### `ValidationError`

**exception ValidationError[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/exceptions.py#L144)**

当数据未能通过表单或模型字段验证时，会抛出 [`ValidationError`](#django.core.exceptions.ValidationError) 异常。关于验证的更多信息，请参阅[表单与字段验证](../forms/validation/index.md)、[模型字段验证](../models/instances/index.md#validating-objects)和[验证器参考](../validators/index.md)。

#### `NON_FIELD_ERRORS`

**NON_FIELD_ERRORS**

不属于表单或模型中特定字段的 `ValidationError` 被归类为 `NON_FIELD_ERRORS`。这个常量用作字典的键，这些字典其它部分把字段映射到各自对应的错误列表。

### `BadRequest`

**exception BadRequest[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/exceptions.py#L99)**

当请求由于客户端错误而无法被处理时，会抛出 [`BadRequest`](#django.core.exceptions.BadRequest) 异常。如果 `BadRequest` 异常到达 ASGI/WSGI 处理器层级，会导致一个 [`HttpResponseBadRequest`](../request-response/index.md#django.http.HttpResponseBadRequest)。

### `RequestAborted`

**exception RequestAborted[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/exceptions.py#L93)**

当处理器正在读取的 HTTP 正文在中途被截断且客户端连接关闭时，或者当客户端不发送数据并触发服务器关闭连接的超时时，会抛出 [`RequestAborted`](#django.core.exceptions.RequestAborted) 异常。

它对 HTTP 处理器模块是内部使用的，你在别处不太会见到它。如果你正在修改 HTTP 处理代码，那么当遇到被中止的请求时，你应该抛出它，以确保套接字被干净地关闭。

### `SynchronousOnlyOperation`

**exception SynchronousOnlyOperation[[source]](https://github.com/django/django/blob/stable/6.1.x/django/core/exceptions.py#L262)**

当只允许在同步 Python 代码中调用的代码被从异步上下文（运行着异步事件循环的线程）调用时，会抛出 [`SynchronousOnlyOperation`](#django.core.exceptions.SynchronousOnlyOperation) 异常。Django 的这些部分通常严重依赖线程安全才能正常工作，在共享同一线程的协程下无法正确工作。

如果你试图从异步线程调用仅限同步的代码，请创建一个同步线程并在其中调用它。你可以用 [`asgiref.sync.sync_to_async()`](../../topics/async/index.md#asgiref.sync.sync_to_async) 做到这一点。

## URL 解析器异常

URL 解析器异常定义在 `django.urls` 中。

### `Resolver404`

**exception Resolver404[[source]](https://github.com/django/django/blob/stable/6.1.x/django/urls/exceptions.py#L4)**

如果传给 [`resolve()`](../urlresolvers/index.md#django.urls.resolve) 的路径没有映射到某个视图，[`resolve()`](../urlresolvers/index.md#django.urls.resolve) 会抛出 [`Resolver404`](#django.urls.Resolver404) 异常。它是 [`django.http.Http404`](../../topics/http/views/index.md#django.http.Http404) 的子类。

### `NoReverseMatch`

**exception NoReverseMatch[[source]](https://github.com/django/django/blob/stable/6.1.x/django/urls/exceptions.py#L8)**

当无法根据提供的参数确定 URLconf 中匹配的 URL 时，[`django.urls`](../urlresolvers/index.md#module-django.urls) 会抛出 [`NoReverseMatch`](#django.urls.NoReverseMatch) 异常。

## 数据库异常

数据库异常可以从 `django.db` 导入。

Django 封装了标准数据库异常，这样你的 Django 代码就能保证获得这些类的通用实现。

**exception Error[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/utils.py#L17)**

**exception InterfaceError[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/utils.py#L21)**

**exception DatabaseError[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/utils.py#L25)**

**exception DataError[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/utils.py#L29)**

**exception OperationalError[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/utils.py#L33)**

**exception IntegrityError[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/utils.py#L37)**

**exception InternalError[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/utils.py#L41)**

**exception ProgrammingError[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/utils.py#L45)**

**exception NotSupportedError[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/utils.py#L49)**

Django 对数据库异常的封装与底层数据库异常的行为完全一致。更多信息请参阅 [**PEP 249**](https://peps.python.org/pep-0249/)，即 Python 数据库 API 规范 v2.0。

会设置一个 [`__cause__`](https://docs.python.org/3/builtins/exceptions.html#BaseException.__cause__) 属性，其值为原始的（底层的）数据库异常，从而可以访问它提供的任何额外信息。

**exception models.ProtectedError**

在使用 [`django.db.models.PROTECT`](../models/fields/index.md#django.db.models.PROTECT) 时，为防止删除被引用的对象而抛出。[`models.ProtectedError`](#django.db.models.ProtectedError) 是 [`IntegrityError`](#django.db.IntegrityError) 的子类。

**exception models.RestrictedError**

在使用 [`django.db.models.RESTRICT`](../models/fields/index.md#django.db.models.RESTRICT) 时，为防止删除被引用的对象而抛出。[`models.RestrictedError`](#django.db.models.RestrictedError) 是 [`IntegrityError`](#django.db.IntegrityError) 的子类。

## HTTP 异常

HTTP 异常可以从 `django.http` 导入。

### `UnreadablePostError`

**exception UnreadablePostError[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L40)**

当用户取消上传时，会抛出 [`UnreadablePostError`](#django.http.UnreadablePostError)。

## 会话异常

会话异常定义在 `django.contrib.sessions.exceptions` 中。

### `SessionInterrupted`

**exception SessionInterrupted[[source]](https://github.com/django/django/blob/stable/6.1.x/django/contrib/sessions/exceptions.py#L16)**

当会话在并发请求中被销毁时，会抛出 [`SessionInterrupted`](#django.contrib.sessions.exceptions.SessionInterrupted)。它是 [`BadRequest`](#django.core.exceptions.BadRequest) 的子类。

## 事务异常

事务异常定义在 `django.db.transaction` 中。

### `TransactionManagementError`

**exception TransactionManagementError[[source]](https://github.com/django/django/blob/stable/6.1.x/django/db/transaction.py#L14)**

[`TransactionManagementError`](#django.db.transaction.TransactionManagementError) 会因任何与数据库事务相关的问题而被抛出。

## 测试框架异常

`django.test` 包提供的异常。

### `RedirectCycleError`

**exception client.RedirectCycleError**

当测试客户端检测到重定向循环或过长的重定向链时，会抛出 [`RedirectCycleError`](#django.test.client.RedirectCycleError)。

## Python 异常

Django 在适当的时候也会抛出内置的 Python 异常。关于[内置异常](https://docs.python.org/3/builtins/exceptions.html#bltin-exceptions)的更多信息，请参阅 Python 文档。
