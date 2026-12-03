---
source_url: https://docs.djangoproject.com/en/6.1/ref/request-response/
source_hash: sha256:72bc52481dab5a1dca098626c9fbba003298d0011f249653a33f9dde29d65266
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 请求与响应对象

## 快速概览

Django 使用请求对象和响应对象在整个系统中传递状态。

当请求一个页面时，Django 会创建一个 [`HttpRequest`](#django.http.HttpRequest) 对象，其中包含关于该请求的元数据。然后 Django 加载合适的视图，并把 [`HttpRequest`](#django.http.HttpRequest) 作为第一个参数传给视图函数。每个视图负责返回一个 [`HttpResponse`](#django.http.HttpResponse) 对象。

本文档说明 [`HttpRequest`](#django.http.HttpRequest) 和 [`HttpResponse`](#django.http.HttpResponse) 对象的 API，它们定义在 [`django.http`](#module-django.http) 模块中。

## `HttpRequest` 对象

**class HttpRequest[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L54)**

### 属性

除非另有说明，所有属性都应视为只读。

**HttpRequest.scheme[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L311)**

表示请求所用协议（scheme）的字符串（通常为 `http` 或 `https`）。

**HttpRequest.body[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L397)**

原始 HTTP 请求体，以字节串形式给出。当需要以不同于常规 HTML 表单的方式处理数据时（二进制图片、XML 载荷等），这个属性很有用。要处理常规表单数据，请使用 [`HttpRequest.POST`](#django.http.HttpRequest.POST)。

你也可以通过 [`HttpRequest.read()`](#django.http.HttpRequest.read) 或 [`HttpRequest.readline()`](#django.http.HttpRequest.readline) 以类文件接口从 `HttpRequest` 中读取。使用这两种 I/O 流方法中的任一种读取请求 *之后* 再访问 `body` 属性，会引发 `RawPostDataException`。

**HttpRequest.path**

表示被请求页面的完整路径的字符串，不包含协议、域名或查询字符串。

示例：`"/music/bands/the_beatles/"`

**HttpRequest.path_info**

在某些 Web 服务器配置下，主机名之后的 URL 部分会被拆分为脚本前缀部分和路径信息部分。无论使用哪种 Web 服务器，`path_info` 属性始终包含路径的路径信息部分。用它代替 [`path`](#django.http.HttpRequest.path) 可以让你的代码更容易在测试服务器和部署服务器之间迁移。

例如，如果你的应用程序的 `WSGIScriptAlias` 设置为 `"/minfo"`，那么 `path` 可能是 `"/minfo/music/bands/the_beatles/"`，而 `path_info` 则是 `"/music/bands/the_beatles/"`。

**HttpRequest.method**

表示请求中使用的 HTTP 方法的字符串。该值保证为大写。例如：

```python
if request.method == "GET":
    do_something()
elif request.method == "POST":
    do_something_else()
```

**HttpRequest.encoding[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L334)**

表示当前用于解码表单提交数据的编码的字符串（或 `None`，表示使用 [`DEFAULT_CHARSET`](../settings/index.md#std-setting-DEFAULT_CHARSET) 配置）。你可以给这个属性赋值，以改变访问表单数据时使用的编码。之后任何属性访问（例如从 [`GET`](#django.http.HttpRequest.GET) 或 [`POST`](#django.http.HttpRequest.POST) 读取）都会使用新的 `encoding` 值。如果你知道表单数据不是 [`DEFAULT_CHARSET`](../settings/index.md#std-setting-DEFAULT_CHARSET) 编码，这个属性会很有用。

**HttpRequest.content_type**

表示请求的 MIME 类型的字符串，从 `CONTENT_TYPE` 头部解析得到。

**HttpRequest.content_params**

包含 `CONTENT_TYPE` 头部中键值参数的字典。

**HttpRequest.GET**

一个类字典对象，包含所有给定的 HTTP GET 参数。请参阅下面的 [`QueryDict`](#django.http.QueryDict) 文档。

**HttpRequest.POST**

一个类字典对象，包含所有给定的 HTTP POST 参数，前提是请求中包含表单数据。请参阅下面的 [`QueryDict`](#django.http.QueryDict) 文档。如果你需要访问请求中提交的原始数据或非表单数据，请改用 [`HttpRequest.body`](#django.http.HttpRequest.body) 属性。

请求有可能通过 POST 传入，而 `POST` 字典却是空的——例如，某个表单通过 POST HTTP 方法请求，但不包含表单数据。因此，你不应该用 `if
request.POST` 来判断是否使用了 POST 方法；而应改用 `if
request.method == "POST"`（参见 [`HttpRequest.method`](#django.http.HttpRequest.method)）。

`POST` *不* 包含文件上传信息。参见 [`FILES`](#django.http.HttpRequest.FILES)。

**HttpRequest.COOKIES**

包含所有 cookie 的字典。键和值都是字符串。

**HttpRequest.FILES**

一个类字典对象，包含所有上传的文件。`FILES` 中的每个键是 `<input type="file" name="">` 里的 `name`。`FILES` 中的每个值是一个 [`UploadedFile`](../files/uploads/index.md#django.core.files.uploadedfile.UploadedFile)。

更多信息参见[管理文件](../../topics/files/index.md)。

只有当请求方法为 POST 且向该请求提交的 `<form>` 带有 `enctype="multipart/form-data"` 时，`FILES` 才会包含数据。否则，`FILES` 将是一个空的类字典对象。

**HttpRequest.META**

包含所有可用 HTTP 头部的字典。可用的头部取决于客户端和服务器，下面是一些示例：

- `CONTENT_LENGTH` —— 请求体的长度（字符串形式）。
- `CONTENT_TYPE` —— 请求体的 MIME 类型。
- `HTTP_ACCEPT` —— 响应可接受的内容类型。
- `HTTP_ACCEPT_ENCODING` —— 响应可接受的编码。
- `HTTP_ACCEPT_LANGUAGE` —— 响应可接受的语言。
- `HTTP_HOST` —— 客户端发送的 HTTP Host 头部。
- `HTTP_REFERER` —— 引用页面（如果有）。
- `HTTP_USER_AGENT` —— 客户端的 user-agent 字符串。
- `QUERY_STRING` —— 查询字符串，以单个（未解析的）字符串形式给出。
- `REMOTE_ADDR` —— 客户端的 IP 地址。
- `REMOTE_HOST` —— 客户端的主机名。
- `REMOTE_USER` —— Web 服务器认证的用户（如果有）。
- `REQUEST_METHOD` —— 诸如 `"GET"` 或 `"POST"` 的字符串。
- `SERVER_NAME` —— 服务器的主机名。
- `SERVER_PORT` —— 服务器的端口（字符串形式）。

除上面给出的 `CONTENT_LENGTH` 和 `CONTENT_TYPE` 之外，请求中的任何 HTTP 头部都会转换为 `META` 键，转换方法是：把所有字符转为大写，把连字符替换为下划线，并在名称前加上 `HTTP_` 前缀。因此，例如名为 `X-Bender` 的头部会映射为 `META` 键 `HTTP_X_BENDER`。

注意 [`runserver`](../django-admin/index.md#django-admin-runserver) 会剥除名称中带下划线的所有头部，因此你在 `META` 中看不到它们。这样可以防止基于“下划线与连字符在 WSGI 环境变量中都会被规范化为下划线”这一歧义而进行的头部欺骗。它的行为与 Nginx 和 Apache 2.4+ 等 Web 服务器一致。

[`HttpRequest.headers`](#django.http.HttpRequest.headers) 是访问所有 HTTP 前缀头部以及 `CONTENT_LENGTH` 和 `CONTENT_TYPE` 的更简单方式。

**HttpRequest.headers[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L90)**

一个大小写不敏感的类字典对象，提供对请求中所有 HTTP 前缀头部（以及 `Content-Length` 和 `Content-Type`）的访问。

显示时，每个头部的名称都会以首字母大写的形式呈现（例如 `User-Agent`）。你可以大小写不敏感地访问头部：

```pycon
>>> request.headers
{'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_12_6', ...)}

>>> "User-Agent" in request.headers
True
>>> "user-agent" in request.headers
True

>>> request.headers["User-Agent"]
Mozilla/5.0 (Macintosh; Intel Mac OS X 10_12_6)
>>> request.headers["user-agent"]
Mozilla/5.0 (Macintosh; Intel Mac OS X 10_12_6)

>>> request.headers.get("User-Agent")
Mozilla/5.0 (Macintosh; Intel Mac OS X 10_12_6)
>>> request.headers.get("user-agent")
Mozilla/5.0 (Macintosh; Intel Mac OS X 10_12_6)
```

例如在 Django 模板中使用时，也可以用下划线代替连字符来查找头部：

```html+django
{{ request.headers.user_agent }}
```

**HttpRequest.resolver_match**

一个 [`ResolverMatch`](../urlresolvers/index.md#django.urls.ResolverMatch) 实例，表示解析后的 URL。该属性只在 URL 解析完成之后才会被设置，这意味着它在所有视图中都可用，但在 URL 解析之前执行的中间件中不可用（不过你可以在 [`process_view()`](../../topics/http/middleware/index.md#process_view) 中使用它）。

**HttpRequest.multipart_parser_class[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L374)**

Django 6.1 新增。

用于解析 `multipart/form-data` 请求数据的类。默认是 `django.http.multipartparser.MultiPartParser`。

你可以设置该属性以使用自定义的 multipart 解析器，既可以通过中间件设置，也可以直接在视图中设置：

```python
from django.http.multipartparser import MultiPartParser

class CustomMultiPartParser(MultiPartParser):
    def parse(self):
        post = QueryDict(mutable=True)
        files = MultiValueDict()
        # Custom processing logic here
        return post, files

# In middleware or view:
request.multipart_parser_class = CustomMultiPartParser
```

### 由应用代码设置的属性

Django 自身不会设置这些属性，但如果你的应用程序设置了它们，Django 会使用它们。

**HttpRequest.current_app**

[`url`](../templates/builtins/index.md#std-templatetag-url) 模板标签会将其值用作 [`reverse()`](../urlresolvers/index.md#django.urls.reverse) 的 `current_app` 参数。

**HttpRequest.urlconf**

它将被用作当前请求的根 URLconf，覆盖 [`ROOT_URLCONF`](../settings/index.md#std-setting-ROOT_URLCONF) 配置。详情参见 [Django 如何处理一个请求](../../topics/http/urls/index.md#how-django-processes-a-request)。

可以把 `urlconf` 设为 `None`，以撤销之前中间件所做的任何改动，恢复使用 [`ROOT_URLCONF`](../settings/index.md#std-setting-ROOT_URLCONF)。

**HttpRequest.exception_reporter_filter**

它将在当前请求中代替 [`DEFAULT_EXCEPTION_REPORTER_FILTER`](../settings/index.md#std-setting-DEFAULT_EXCEPTION_REPORTER_FILTER) 使用。详情参见[自定义错误报告](../../howto/error-reporting/index.md#custom-error-reports)。

**HttpRequest.exception_reporter_class**

它将在当前请求中代替 [`DEFAULT_EXCEPTION_REPORTER`](../settings/index.md#std-setting-DEFAULT_EXCEPTION_REPORTER) 使用。详情参见[自定义错误报告](../../howto/error-reporting/index.md#custom-error-reports)。

### 由中间件设置的属性

Django 的 contrib 应用中包含的一些中间件会在请求上设置属性。如果你在请求上没看到某个属性，请确认 [`MIDDLEWARE`](../settings/index.md#std-setting-MIDDLEWARE) 中列出了相应的中间件类。

**HttpRequest.session**

来自 [`SessionMiddleware`](../middleware/index.md#django.contrib.sessions.middleware.SessionMiddleware)：一个可读可写的类字典对象，表示当前会话。

**HttpRequest.site**

来自 [`CurrentSiteMiddleware`](../middleware/index.md#django.contrib.sites.middleware.CurrentSiteMiddleware)：一个 [`Site`](../contrib/sites/index.md#django.contrib.sites.models.Site) 或 [`RequestSite`](../contrib/sites/index.md#django.contrib.sites.requests.RequestSite) 实例，由 [`get_current_site()`](../contrib/sites/index.md#django.contrib.sites.shortcuts.get_current_site) 返回，表示当前站点。

**HttpRequest.user**

来自 [`AuthenticationMiddleware`](../middleware/index.md#django.contrib.auth.middleware.AuthenticationMiddleware)：一个 [`AUTH_USER_MODEL`](../settings/index.md#std-setting-AUTH_USER_MODEL) 实例，表示当前登录的用户。如果用户当前未登录，`user` 将被设为 [`AnonymousUser`](../contrib/auth/index.md#django.contrib.auth.models.AnonymousUser) 的实例。你可以用 [`is_authenticated`](../contrib/auth/index.md#django.contrib.auth.models.User.is_authenticated) 来区分它们，如下所示：

```python
if request.user.is_authenticated:
    ...  # Do something for logged-in users.
else:
    ...  # Do something for anonymous users.
```

在异步上下文中，可以使用 [`auser()`](#django.http.HttpRequest.auser) 访问用户。

### 方法

**HttpRequest.auser()**

来自 [`AuthenticationMiddleware`](../middleware/index.md#django.contrib.auth.middleware.AuthenticationMiddleware)：协程。返回一个 [`AUTH_USER_MODEL`](../settings/index.md#std-setting-AUTH_USER_MODEL) 实例，表示当前登录的用户。如果用户当前未登录，`auser` 将返回 [`AnonymousUser`](../contrib/auth/index.md#django.contrib.auth.models.AnonymousUser) 的实例。这与 [`user`](#django.http.HttpRequest.user) 属性类似，但它可以在异步上下文中工作。

**HttpRequest.get_host()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L190)**

依次使用 `HTTP_X_FORWARDED_HOST`（如果启用了 [`USE_X_FORWARDED_HOST`](../settings/index.md#std-setting-USE_X_FORWARDED_HOST)）和 `HTTP_HOST` 头部中的信息，返回请求的原始主机。如果它们都没有提供值，该方法会按照 [**PEP 3333**](https://peps.python.org/pep-3333/) 的说明，结合使用 `SERVER_NAME` 和 `SERVER_PORT`。

示例：`"127.0.0.1:8000"`

如果主机不在 [`ALLOWED_HOSTS`](../settings/index.md#std-setting-ALLOWED_HOSTS) 中，或者域名按照 [**RFC 1034**](https://datatracker.ietf.org/doc/html/rfc1034.html)/[**1035**](https://datatracker.ietf.org/doc/html/rfc1035.html) 无效，则引发 `django.core.exceptions.DisallowedHost`。

> **注意**
>
> 当主机位于多个代理之后时，[`get_host()`](#django.http.HttpRequest.get_host) 方法会失效。一种解决方案是使用中间件重写代理头部，如下例所示：
>
> ```python
> class MultipleProxyMiddleware:
>     FORWARDED_FOR_FIELDS = [
>         "HTTP_X_FORWARDED_FOR",
>         "HTTP_X_FORWARDED_HOST",
>         "HTTP_X_FORWARDED_SERVER",
>     ]
>
>     def __init__(self, get_response):
>         self.get_response = get_response
>
>     def __call__(self, request):
>         """
>         Rewrites the proxy headers so that only the most
>         recent proxy is used.
>         """
>         for field in self.FORWARDED_FOR_FIELDS:
>             if field in request.META:
>                 if "," in request.META[field]:
>                     parts = request.META[field].split(",")
>                     request.META[field] = parts[-1].strip()
>         return self.get_response(request)
> ```
>
> 该中间件应放在任何依赖 [`get_host()`](#django.http.HttpRequest.get_host) 值的其他中间件之前——例如 [`CommonMiddleware`](../middleware/index.md#django.middleware.common.CommonMiddleware) 或 [`CsrfViewMiddleware`](../middleware/index.md#django.middleware.csrf.CsrfViewMiddleware)。

**HttpRequest.get_port()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L212)**

依次使用 `HTTP_X_FORWARDED_PORT`（如果启用了 [`USE_X_FORWARDED_PORT`](../settings/index.md#std-setting-USE_X_FORWARDED_PORT)）和 `SERVER_PORT` 这两个 `META` 变量中的信息，返回请求的原始端口。

**HttpRequest.get_full_path()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L220)**

返回 `path`，若适用则附加查询字符串。

示例：`"/minfo/music/bands/the_beatles/?print=true"`

**HttpRequest.get_full_path_info()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L223)**

类似于 [`get_full_path()`](#django.http.HttpRequest.get_full_path)，但使用 [`path_info`](#django.http.HttpRequest.path_info) 而不是 [`path`](#django.http.HttpRequest.path)。

示例：`"/music/bands/the_beatles/?print=true"`

**HttpRequest.build_absolute_uri(*location=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L263)**

返回 `location` 的绝对 URI 形式。如果未提供 location，则其将被设为 `request.get_full_path()`。

如果 location 已经是绝对 URI，则不会被更改。否则，将使用此请求中可用的服务器变量构建绝对 URI。例如：

```pycon
>>> request.build_absolute_uri()
'https://example.com/music/bands/the_beatles/?print=true'
>>> request.build_absolute_uri("/bands/")
'https://example.com/bands/'
>>> request.build_absolute_uri("https://example2.com/bands/")
'https://example2.com/bands/'
```

> **注意**
>
> 不建议在同一站点上混用 HTTP 和 HTTPS，因此 [`build_absolute_uri()`](#django.http.HttpRequest.build_absolute_uri) 总是生成与当前请求相同协议的绝对 URI。如果你需要把用户重定向到 HTTPS，最好让你的 Web 服务器把所有 HTTP 流量重定向到 HTTPS。

**HttpRequest.get_signed_cookie(*key*, *default=RAISE_ERROR*, *salt=''*, *max_age=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L239)**

返回已签名 cookie 的 cookie 值；如果签名不再有效，则引发 `django.core.signing.BadSignature` 异常。如果你提供了 `default` 参数，该异常将被抑制，改为返回该默认值。

可选的 `salt` 参数可用于把 cookie 放入一个单独的签名命名空间。如果提供了该参数，将根据附加在 cookie 值上的签名时间戳检查 `max_age` 参数，以确保 cookie 的年龄不超过 `max_age` 秒。

为向后兼容，默认接受由旧版 Django 签名的 cookie。将 [`SIGNED_COOKIE_LEGACY_SALT_FALLBACK`](../settings/index.md#std-setting-SIGNED_COOKIE_LEGACY_SALT_FALLBACK) 设为 `False` 可拒绝这些 cookie。

例如：

```pycon
>>> request.get_signed_cookie("name")
'Tony'
>>> request.get_signed_cookie("name", salt="name-salt")
'Tony' # assuming cookie was set using the same salt
>>> request.get_signed_cookie("nonexistent-cookie")
KeyError: 'nonexistent-cookie'
>>> request.get_signed_cookie("nonexistent-cookie", False)
False
>>> request.get_signed_cookie("cookie-that-was-tampered-with")
BadSignature: ...
>>> request.get_signed_cookie("name", max_age=60)
SignatureExpired: Signature age 1677.3839159 > 60 seconds
>>> request.get_signed_cookie("name", False, max_age=60)
False
```

更多信息参见[密码学签名](../../topics/signing/index.md)。

Django 5.2.15 中变更：

在较早的版本中，使用不同的 `(key, salt)` 对签名但拼接后字符串相同的 cookie 可以被互换使用。

**HttpRequest.is_secure()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L326)**

如果请求是安全的，即通过 HTTPS 发起，则返回 `True`。

**HttpRequest.get_preferred_type(*media_types*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L135)**

根据 `Accept` 头部，从 `media_types` 中返回首选的 MIME 类型；如果客户端不接受所提供的任何类型，则返回 `None`。

假设客户端发送的 `Accept` 头部为 `text/html,application/json;q=0.8`：

```pycon
>>> request.get_preferred_type(["text/html", "application/json"])
"text/html"
>>> request.get_preferred_type(["application/json", "text/plain"])
"application/json"
>>> request.get_preferred_type(["application/xml", "text/plain"])
None
```

如果 MIME 类型包含参数，在确定首选媒体类型时也会考虑这些参数。例如，当 `Accept` 头部为 `text/vcard;version=3.0,text/html;q=0.5` 时，`request.get_preferred_type()` 的返回值取决于可用的媒体类型：

```pycon
>>> request.get_preferred_type(
...     [
...         "text/vcard; version=4.0",
...         "text/vcard; version=3.0",
...         "text/vcard",
...         "text/directory",
...     ]
... )
"text/vcard; version=3.0"
>>> request.get_preferred_type(
...     [
...         "text/vcard; version=4.0",
...         "text/html",
...     ]
... )
"text/html"
>>> request.get_preferred_type(
...     [
...         "text/vcard; version=4.0",
...         "text/vcard",
...         "text/directory",
...     ]
... )
None
```

（关于内容协商的更多细节，参见 [**RFC 9110 第 12.5.1 节**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-12.5.1)。）

大多数浏览器默认发送 `Accept: */*`，意味着它们没有偏好，这种情况下将返回 `media_types` 中的第一项。

在 API 请求中设置显式的 `Accept` 头部，可用于仅为这类使用者返回不同的内容类型。关于根据 `Accept` 头部返回不同内容的示例，参见[内容协商示例](../../topics/class-based-views/generic-editing/index.md#content-negotiation-example)。

> **注意**
>
> 如果响应因 `Accept` 头部的内容而异，并且你使用了某种形式的缓存，例如 Django 的[`缓存中间件`](../middleware/index.md#module-django.middleware.cache)，则应该用 [`vary_on_headers('Accept')`](../../topics/http/decorators/index.md#django.views.decorators.vary.vary_on_headers) 装饰视图，以便响应被正确缓存。

**HttpRequest.accepts(*mime_type*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L152)**

如果请求的 `Accept` 头部与 `mime_type` 参数匹配，则返回 `True`：

```pycon
>>> request.accepts("text/html")
True
```

大多数浏览器默认发送 `Accept: */*`，因此对所有内容类型这都将返回 `True`。

关于使用 `accepts()` 根据 `Accept` 头部返回不同内容的示例，参见[内容协商示例](../../topics/class-based-views/generic-editing/index.md#content-negotiation-example)。

**HttpRequest.read(*size=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L504)**

**HttpRequest.readline()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L511)**

**HttpRequest.readlines()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L521)**

**HttpRequest.__iter__()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L518)**

这些方法实现了从 `HttpRequest` 实例读取的类文件接口。这使得以流式方式消费传入的请求成为可能。一个常见的用例是用迭代式解析器处理大型 XML 载荷，而不在内存中构造整棵 XML 树。

由于提供了这套标准接口，`HttpRequest` 实例可以直接传给 XML 解析器，例如 [`ElementTree`](https://docs.python.org/3/library/xml.etree.elementtree.html#xml.etree.ElementTree.ElementTree)：

```python
import xml.etree.ElementTree as ET

for element in ET.iterparse(request):
    process(element)
```

## `QueryDict` 对象

**class QueryDict[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L576)**

在 [`HttpRequest`](#django.http.HttpRequest) 对象中，[`GET`](#django.http.HttpRequest.GET) 和 [`POST`](#django.http.HttpRequest.POST) 属性是 `django.http.QueryDict` 的实例，这是一个类字典的类，专门定制用来处理同一个键对应多个值的情况。这是必要的，因为某些 HTML 表单元素（尤其是 `<select multiple>`）会为同一个键传递多个值。

在正常的请求/响应循环中访问时，`request.POST` 和 `request.GET` 中的 `QueryDict` 将是不可变的。要获得可变版本，你需要使用 [`QueryDict.copy()`](#django.http.QueryDict.copy)。

### 方法

[`QueryDict`](#django.http.QueryDict) 实现了所有标准字典方法，因为它是字典的子类。例外情况在此说明：

**QueryDict.__init__(*query_string=None*, *mutable=False*, *encoding=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L596)**

基于 `query_string` 实例化一个 `QueryDict` 对象。

```pycon
>>> QueryDict("a=1&a=2&c=3")
<QueryDict: {'a': ['1', '2'], 'c': ['3']}>
```

如果没有传入 `query_string`，得到的 `QueryDict` 将是空的（没有键或值）。

你遇到的大多数 `QueryDict`（尤其是 `request.POST` 和 `request.GET` 中的那些）都是不可变的。如果你自己实例化一个，可以通过向 `__init__()` 传入 `mutable=True` 使其可变。

用于设置键和值的字符串将从 `encoding` 转换为 `str`。如果没有设置 `encoding`，则默认为 [`DEFAULT_CHARSET`](../settings/index.md#std-setting-DEFAULT_CHARSET)。

**classmethod QueryDict.fromkeys(*iterable*, *value=''*, *mutable=False*, *encoding=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L628)**

创建一个新的 `QueryDict`，其键来自 `iterable`，每个值都等于 `value`。例如：

```pycon
>>> QueryDict.fromkeys(["a", "a", "b"], value="val")
<QueryDict: {'a': ['val', 'val'], 'b': ['val']}>
```

**QueryDict.__getitem__(*key*)**

返回给定键的最后一个值；如果该键存在但没有值，则返回空列表（`[]`）。如果该键不存在，则引发 `django.utils.datastructures.MultiValueDictKeyError`。（它是 Python 标准 [`KeyError`](https://docs.python.org/3/builtins/exceptions.html#KeyError) 的子类，所以你可以继续捕获 `KeyError`。）

```pycon
>>> q = QueryDict("a=1&a=2&a=3", mutable=True)
>>> q.__getitem__("a")
'3'
>>> q.__setitem__("b", [])
>>> q.__getitem__("b")
[]
```

**QueryDict.__setitem__(*key*, *value*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L654)**

把给定的键设为 `[value]`（一个单元素为 `value` 的列表）。注意，与其它有副作用的字典函数一样，这只能对可变的 `QueryDict`（例如通过 [`QueryDict.copy()`](#django.http.QueryDict.copy) 创建的那个）调用。

**QueryDict.__contains__(*key*)**

如果给定的键已设置则返回 `True`。这让你可以写成，例如 `if
"foo" in request.GET`。

**QueryDict.get(*key*, *default=None*)**

使用与 [`__getitem__()`](#django.http.QueryDict.__getitem__) 相同的逻辑，并提供一个在键不存在时返回默认值的钩子。

**QueryDict.setdefault(*key*, *default=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L705)**

类似于 [`dict.setdefault()`](https://docs.python.org/3/builtins/stdtypes.html#dict.setdefault)，但内部使用 [`__setitem__()`](#django.http.QueryDict.__setitem__)。

**QueryDict.update(*other_dict*)**

接受一个 `QueryDict` 或一个字典。类似于 [`dict.update()`](https://docs.python.org/3/builtins/stdtypes.html#dict.update)，但它会 *追加* 到当前字典项，而不是替换它们。例如：

```pycon
>>> q = QueryDict("a=1", mutable=True)
>>> q.update({"a": "2"})
>>> q.getlist("a")
['1', '2']
>>> q["a"]  # returns the last
'2'
```

**QueryDict.items()**

类似于 [`dict.items()`](https://docs.python.org/3/builtins/stdtypes.html#dict.items)，但它使用与 [`__getitem__()`](#django.http.QueryDict.__getitem__) 相同的“取最后一个值”逻辑，并返回迭代器对象而不是视图对象。例如：

```pycon
>>> q = QueryDict("a=1&a=2&a=3")
>>> list(q.items())
[('a', '3')]
```

**QueryDict.values()**

类似于 [`dict.values()`](https://docs.python.org/3/builtins/stdtypes.html#dict.values)，但它使用与 [`__getitem__()`](#django.http.QueryDict.__getitem__) 相同的“取最后一个值”逻辑，并返回迭代器而不是视图对象。例如：

```pycon
>>> q = QueryDict("a=1&a=2&a=3")
>>> list(q.values())
['3']
```

此外，`QueryDict` 还具有以下方法：

**QueryDict.copy()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L711)**

使用 [`copy.deepcopy()`](https://docs.python.org/3/library/copy.html#copy.deepcopy) 返回该对象的一个副本。即使原对象不可变，该副本也是可变的。

**QueryDict.getlist(*key*, *default=None*)**

返回具有所请求键的数据列表。如果该键不存在且 `default` 为 `None`，则返回空列表。除非提供的默认值不是列表，否则保证返回列表。

**QueryDict.setlist(*key*, *list_*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L677)**

把给定的键设为 `list_`（与 [`__setitem__()`](#django.http.QueryDict.__setitem__) 不同）。

**QueryDict.appendlist(*key*, *item*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L687)**

向与该键关联的内部列表追加一个项。

**QueryDict.setlistdefault(*key*, *default_list=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L683)**

类似于 [`setdefault()`](#django.http.QueryDict.setdefault)，但它接受的是值的列表而不是单个值。

**QueryDict.lists()**

类似于 [`items()`](#django.http.QueryDict.items)，但字典的每个成员都包含其所有值（以列表形式）。例如：

```pycon
>>> q = QueryDict("a=1&a=2&a=3")
>>> q.lists()
[('a', ['1', '2', '3'])]
```

**QueryDict.pop(*key*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L693)**

返回给定键的值列表，并从字典中移除它们。如果该键不存在，则引发 `KeyError`。例如：

```pycon
>>> q = QueryDict("a=1&a=2&a=3", mutable=True)
>>> q.pop("a")
['1', '2', '3']
```

**QueryDict.popitem()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L697)**

移除字典中任意一个成员（因为没有顺序的概念），并返回一个二元组，包含该键以及该键所有值的列表。在空字典上调用时引发 `KeyError`。例如：

```pycon
>>> q = QueryDict("a=1&a=2&a=3", mutable=True)
>>> q.popitem()
('a', ['1', '2', '3'])
```

**QueryDict.dict()**

返回 `QueryDict` 的 `dict` 表示。对于 `QueryDict` 中的每个 (key, list) 对，`dict` 中会有一个 (key, item)，其中 item 是列表中的一个元素，使用与 [`QueryDict.__getitem__()`](#django.http.QueryDict.__getitem__) 相同的逻辑：

```pycon
>>> q = QueryDict("a=1&a=3&a=5")
>>> q.dict()
{'a': '5'}
```

**QueryDict.urlencode(*safe=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/request.py#L715)**

返回查询字符串格式的数据字符串。例如：

```pycon
>>> q = QueryDict("a=2&b=3&b=5")
>>> q.urlencode()
'a=2&b=3&b=5'
```

使用 `safe` 参数传入不需要编码的字符。例如：

```pycon
>>> q = QueryDict(mutable=True)
>>> q["next"] = "/a&b/"
>>> q.urlencode(safe="/")
'next=/a%26b/'
```

## `HttpResponse` 对象

**class HttpResponse[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L375)**

与由 Django 自动创建的 [`HttpRequest`](#django.http.HttpRequest) 对象不同，[`HttpResponse`](#django.http.HttpResponse) 对象由你负责。你编写的每个视图都负责实例化、填充并返回一个 [`HttpResponse`](#django.http.HttpResponse)。

[`HttpResponse`](#django.http.HttpResponse) 类位于 [`django.http`](#module-django.http) 模块中。

### 用法

#### 传递字符串

典型的用法是把页面的内容，以字符串、字节串或 [`memoryview`](https://docs.python.org/3/builtins/stdtypes.html#memoryview) 的形式传给 [`HttpResponse`](#django.http.HttpResponse) 构造函数：

```pycon
>>> from django.http import HttpResponse
>>> response = HttpResponse("Here's the text of the web page.")
>>> response = HttpResponse("Text only, please.", content_type="text/plain")
>>> response = HttpResponse(b"Bytestrings are also accepted.")
>>> response = HttpResponse(memoryview(b"Memoryview as well."))
```

但如果你想增量添加内容，可以把 `response` 当作类文件对象使用：

```pycon
>>> response = HttpResponse()
>>> response.write("<p>Here's the text of the web page.</p>")
>>> response.write("<p>Here's another paragraph.</p>")
```

#### 传递迭代器

最后，你可以向 `HttpResponse` 传入迭代器而不是字符串。`HttpResponse` 会立即消费该迭代器，把其内容存为字符串，然后丢弃它。带有 `close()` 方法的对象（例如文件和生成器）会立即被关闭。

如果你需要把响应从迭代器流式传输给客户端，则必须改用 [`StreamingHttpResponse`](#django.http.StreamingHttpResponse) 类。

#### 设置头部字段

要设置或移除响应中的头部字段，请使用 [`HttpResponse.headers`](#django.http.HttpResponse.headers)：

```pycon
>>> response = HttpResponse()
>>> response.headers["Age"] = 120
>>> del response.headers["Age"]
```

你也可以像操作字典一样操作响应来操作头部：

```pycon
>>> response = HttpResponse()
>>> response["Age"] = 120
>>> del response["Age"]
```

它代理到 `HttpResponse.headers`，是 `HttpResponse` 最初提供的接口。

使用这个接口时，与字典不同的是，如果头部字段不存在，`del` 不会引发 `KeyError`。

你也可以在实例化时设置头部：

```pycon
>>> response = HttpResponse(headers={"Age": 120})
```

对于设置 `Cache-Control` 和 `Vary` 头部字段，建议使用 [`django.utils.cache`](../utils/index.md#module-django.utils.cache) 中的 [`patch_cache_control()`](../utils/index.md#django.utils.cache.patch_cache_control) 和 [`patch_vary_headers()`](../utils/index.md#django.utils.cache.patch_vary_headers) 方法，因为这些字段可以有多个以逗号分隔的值。“patch”方法确保其他值（例如由中间件添加的值）不会被移除。

HTTP 头部字段不能包含换行符。尝试设置包含换行符（CR 或 LF）的头部字段将引发 `BadHeaderError`

#### 告诉浏览器把响应当作文件附件处理

要告诉浏览器把响应当作文件附件处理，请设置 `Content-Type` 和 `Content-Disposition` 头部。例如，下面是你可能用来返回 Microsoft Excel 电子表格的方式：

```pycon
>>> response = HttpResponse(
...     my_data,
...     headers={
...         "Content-Type": "application/vnd.ms-excel",
...         "Content-Disposition": 'attachment; filename="foo.xls"',
...     },
... )
```

`Content-Disposition` 头部并没有什么 Django 特有的地方，但它的语法很容易忘记，所以我们把它列在这里。

### 属性

**HttpResponse.content[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L407)**

表示内容的字节串，必要时从字符串编码而来。

**HttpResponse.text[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L425)**

[`HttpResponse.content`](#django.http.HttpResponse.content) 的字符串表示，使用响应的 [`HttpResponse.charset`](#django.http.HttpResponse.charset) 解码（如果为空则默认为 `UTF-8`）。

**HttpResponse.cookies**

一个 [`http.cookies.SimpleCookie`](https://docs.python.org/3/library/http.cookies.html#http.cookies.SimpleCookie) 对象，保存响应中包含的 cookie。

**HttpResponse.headers**

一个大小写不敏感的类字典对象，提供对响应上所有 HTTP 头部的接口，但 `Set-Cookie` 头部除外。参见[设置头部字段](#setting-header-fields)和 [`HttpResponse.cookies`](#django.http.HttpResponse.cookies)。

**HttpResponse.charset**

表示响应用于编码的字符集的字符串。如果在实例化 `HttpResponse` 时未给出，将从 `content_type` 中提取；如果提取失败，则使用 [`DEFAULT_CHARSET`](../settings/index.md#std-setting-DEFAULT_CHARSET) 配置。

**HttpResponse.status_code**

响应的 [**HTTP 状态码**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-15)。

除非显式设置了 [`reason_phrase`](#django.http.HttpResponse.reason_phrase)，否则在构造函数之外修改 `status_code` 的值也会修改 `reason_phrase` 的值。

**HttpResponse.reason_phrase**

响应的 HTTP 原因短语。它使用 [**HTTP 标准**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-15.1)的默认原因短语。

除非显式设置，否则 `reason_phrase` 由 [`status_code`](#django.http.HttpResponse.status_code) 的值决定。

**HttpResponse.streaming**

该值始终为 `False`。

这个属性存在的目的是让中间件能够把流式响应与常规响应区别对待。

**HttpResponse.closed**

如果响应已关闭，则为 `True`。

### 方法

**HttpResponse.__init__(*content=b''*, *content_type=None*, *status=200*, *reason=None*, *charset=None*, *headers=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L384)**

用给定的页面内容、内容类型和头部实例化一个 `HttpResponse` 对象。

`content` 最常见的取值是迭代器、字节串、[`memoryview`](https://docs.python.org/3/builtins/stdtypes.html#memoryview) 或字符串。其他类型会通过编码其字符串表示转换为字节串。迭代器应返回字符串或字节串，它们会被连接起来构成响应的内容。

`content_type` 是 MIME 类型，可选地补上字符集编码，用于填充 HTTP `Content-Type` 头部。如果未指定，则由 `'text/html'` 和 [`DEFAULT_CHARSET`](../settings/index.md#std-setting-DEFAULT_CHARSET) 配置组成，默认为：`"text/html; charset=utf-8"`。

`status` 是响应的 [**HTTP 状态码**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-15)。你可以使用 Python 的 [`http.HTTPStatus`](https://docs.python.org/3/library/http.html#http.HTTPStatus) 获得有意义的别名，例如 `HTTPStatus.NO_CONTENT`。

`reason` 是 HTTP 响应短语。如果未提供，将使用默认短语。

`charset` 是响应用于编码的字符集。如果未给出，将从 `content_type` 中提取；如果提取失败，则使用 [`DEFAULT_CHARSET`](../settings/index.md#std-setting-DEFAULT_CHARSET) 配置。

`headers` 是响应的 HTTP 头部 [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)。

**HttpResponse.__setitem__(*header*, *value*)**

把给定的头部名称设为给定值。`header` 和 `value` 都应该是字符串。

**HttpResponse.__delitem__(*header*)**

删除具有给定名称的头部。如果头部不存在，则静默失败。大小写不敏感。

**HttpResponse.__getitem__(*header*)**

返回给定头部名称的值。大小写不敏感。

**HttpResponse.get(*header*, *alternate=None*)**

返回给定头部的值；如果该头部不存在，则返回 `alternate`。

**HttpResponse.has_header(*header*)**

对具有给定名称的头部做大小写不敏感检查，返回 `True` 或 `False`。

**HttpResponse.items()**

对响应上的 HTTP 头部而言，行为类似于 [`dict.items()`](https://docs.python.org/3/builtins/stdtypes.html#dict.items)。

**HttpResponse.setdefault(*header*, *value*)**

设置一个头部，除非它已经被设置过。

**HttpResponse.set_cookie(*key*, *value=''*, *max_age=None*, *expires=None*, *path='/'*, *domain=None*, *secure=False*, *httponly=False*, *samesite=None*)**

设置一个 cookie。参数与 Python 标准库中 [`Morsel`](https://docs.python.org/3/library/http.cookies.html#http.cookies.Morsel) cookie 对象的相同。

- `max_age` 应为 [`timedelta`](https://docs.python.org/3/library/datetime.html#datetime.timedelta) 对象、以秒为单位的整数，或者 `None`（默认值），表示该 cookie 只在客户端的浏览器会话期间有效。如果未指定 `expires`，它会被计算出来。
- `expires` 应为格式为 `"Wdy, DD-Mon-YY HH:MM:SS GMT"` 的字符串，或者一个 UTC 时间下的 `datetime.datetime` 对象。如果 `expires` 是 `datetime` 对象，将计算 `max_age`。
- 如果你想设置跨域 cookie，请使用 `domain`。例如，`domain="example.com"` 将设置一个可被 www.example.com、blog.example.com 等域读取的 cookie。否则，cookie 只能被设置它的域读取。
- 如果你希望该 cookie 只在以 `https` 协议发起请求时才发送给服务器，请使用 `secure=True`。
- 如果你希望阻止客户端 JavaScript 访问该 cookie，请使用 `httponly=True`。

  [HttpOnly](https://owasp.org/www-community/HttpOnly) 是包含在 Set-Cookie HTTP 响应头部中的一个标志。它属于 cookie 的 [**RFC 6265**](https://datatracker.ietf.org/doc/html/rfc6265.html#section-4.1.2.6) 标准，是降低客户端脚本访问受保护 cookie 数据风险的一种有用手段。
- 使用 `samesite='Strict'` 或 `samesite='Lax'` 来告诉浏览器在执行跨源请求时不要发送该 cookie。[SameSite](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Set-Cookie#samesitesamesite-value) 并非所有浏览器都支持，因此它不能替代 Django 的 CSRF 防护，而是一种纵深防御措施。

  使用 `samesite='None'`（字符串）来显式声明该 cookie 会在所有同站和跨站请求中发送。

> **警告**
>
> [**RFC 6265**](https://datatracker.ietf.org/doc/html/rfc6265.html#section-6.1) 规定用户代理应至少支持 4096 字节的 cookie。对许多浏览器来说，这也是最大长度。如果尝试存储超过 4096 字节的 cookie，Django 不会引发异常，但许多浏览器不会正确设置该 cookie。

**HttpResponse.set_signed_cookie(*key*, *value*, *salt=''*, *max_age=None*, *expires=None*, *path='/'*, *domain=None*, *secure=False*, *httponly=False*, *samesite=None*)**

类似于 [`set_cookie()`](#django.http.HttpResponse.set_cookie)，但在设置 cookie 之前对其做[密码学签名](../../topics/signing/index.md)。与 [`HttpRequest.get_signed_cookie()`](#django.http.HttpRequest.get_signed_cookie) 配合使用。你可以使用可选的 `salt` 参数把 cookie 放入一个单独的签名命名空间，但需要记得在对应的 [`HttpRequest.get_signed_cookie()`](#django.http.HttpRequest.get_signed_cookie) 调用中传入它。

**HttpResponse.delete_cookie(*key*, *path='/'*, *domain=None*, *samesite=None*)**

删除具有给定键的 cookie。如果该键不存在，则静默失败。

由于 cookie 的工作方式，`path` 和 `domain` 应为你在 `set_cookie()` 中使用的相同值——否则该 cookie 可能不会被删除。

**HttpResponse.close()**

该方法在请求结束时由 WSGI 或 ASGI 服务器直接调用。

**HttpResponse.write(*content*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L431)**

该方法使 [`HttpResponse`](#django.http.HttpResponse) 实例成为类文件对象。

**HttpResponse.flush()**

该方法使 [`HttpResponse`](#django.http.HttpResponse) 实例成为类文件对象。

**HttpResponse.tell()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L434)**

该方法使 [`HttpResponse`](#django.http.HttpResponse) 实例成为类文件对象。

**HttpResponse.getvalue()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L437)**

返回 [`HttpResponse.content`](#django.http.HttpResponse.content) 的值。该方法使 [`HttpResponse`](#django.http.HttpResponse) 实例成为类流对象。

**HttpResponse.readable()**

始终为 `False`。该方法使 [`HttpResponse`](#django.http.HttpResponse) 实例成为类流对象。

**HttpResponse.seekable()**

始终为 `False`。该方法使 [`HttpResponse`](#django.http.HttpResponse) 实例成为类流对象。

**HttpResponse.writable()[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L440)**

始终为 `True`。该方法使 [`HttpResponse`](#django.http.HttpResponse) 实例成为类流对象。

**HttpResponse.writelines(*lines*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L443)**

向响应写入一组行。不添加行分隔符。该方法使 [`HttpResponse`](#django.http.HttpResponse) 实例成为类流对象。

### `HttpResponse` 子类

Django 包含若干 `HttpResponse` 子类，用于处理不同类型的 HTTP 响应。与 `HttpResponse` 一样，这些子类位于 [`django.http`](#module-django.http) 中。

**class HttpResponseRedirect[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L676)**

构造函数的第一个参数是必需的——即要重定向到的路径。它可以是一个完全限定的 URL（例如 `'https://www.yahoo.com/search/'`）、不带域名的绝对路径（例如 `'/search/'`），甚至可以是相对路径（例如 `'search/'`）。在最后一种情况下，客户端浏览器会根据当前路径自行重建完整 URL。

构造函数接受一个可选的 `preserve_request` 关键字参数，默认为 `False`，生成状态码为 302 的响应。如果 `preserve_request` 为 `True`，状态码则改为 307。

构造函数接受一个可选的 `max_length` 关键字参数，用于覆盖重定向 URL 允许的最大长度。你可以把它设为 `None` 以禁用长度检查。

其他可选构造函数参数请参见 [`HttpResponse`](#django.http.HttpResponse)。

Django 6.1 中变更：

新增了 `max_length`。

**url**

该只读属性表示响应将重定向到的 URL（等同于 `Location` 响应头部）。

**class HttpResponsePermanentRedirect[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L681)**

类似于 [`HttpResponseRedirect`](#django.http.HttpResponseRedirect)，但它返回永久重定向（HTTP 状态码 301）而不是“已找到”重定向（状态码 302）。当 `preserve_request=True` 时，响应的状态码为 308。

**class HttpResponseNotModified[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L686)**

构造函数不接受任何参数，也不应向该响应添加任何内容。用它来表示页面自用户上次请求以来未被修改（状态码 304）。

**class HttpResponseBadRequest[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L702)**

行为与 [`HttpResponse`](#django.http.HttpResponse) 完全相同，但使用 400 状态码。

**class HttpResponseNotFound[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L706)**

行为与 [`HttpResponse`](#django.http.HttpResponse) 完全相同，但使用 404 状态码。

**class HttpResponseForbidden[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L710)**

行为与 [`HttpResponse`](#django.http.HttpResponse) 完全相同，但使用 403 状态码。

**class HttpResponseNotAllowed[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L714)**

类似于 [`HttpResponse`](#django.http.HttpResponse)，但使用 405 状态码。构造函数的第一个参数是必需的：允许的方法列表（例如 `['GET', 'POST']`）。

**class HttpResponseGone[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L730)**

行为与 [`HttpResponse`](#django.http.HttpResponse) 完全相同，但使用 410 状态码。

**class HttpResponseServerError[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L734)**

行为与 [`HttpResponse`](#django.http.HttpResponse) 完全相同，但使用 500 状态码。

> **注意**
>
> 如果 [`HttpResponse`](#django.http.HttpResponse) 的自定义子类实现了 `render` 方法，Django 会把它视为在模拟 [`SimpleTemplateResponse`](../template-response/index.md#django.template.response.SimpleTemplateResponse)，并且 `render` 方法本身必须返回一个有效的响应对象。

#### 自定义响应类

如果你发现需要一个 Django 未提供的响应类，可以借助 [`http.HTTPStatus`](https://docs.python.org/3/library/http.html#http.HTTPStatus) 来创建它。例如：

```python
from http import HTTPStatus
from django.http import HttpResponse

class HttpResponseNoContent(HttpResponse):
    status_code = HTTPStatus.NO_CONTENT
```

## `JsonResponse` 对象

**class JsonResponse(*data*, *encoder=DjangoJSONEncoder*, *safe=True*, *json_dumps_params=None*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L742)**

一个 [`HttpResponse`](#django.http.HttpResponse) 子类，用于帮助创建 JSON 编码的响应。它继承了父类的绝大部分行为，只有几处不同：

其默认的 `Content-Type` 头部被设为 *application/json*。

第一个参数 `data` 应为一个 `dict` 实例。如果 `safe` 参数被设为 `False`（见下文），它可以是任何可 JSON 序列化的对象。

`encoder` 默认为 [`django.core.serializers.json.DjangoJSONEncoder`](../../topics/serialization/index.md#django.core.serializers.json.DjangoJSONEncoder)，将用于序列化数据。关于该序列化器的更多细节，参见 [JSON 序列化](../../topics/serialization/index.md#serialization-formats-json)。

布尔参数 `safe` 默认为 `True`。如果它被设为 `False`，可以传入任何对象进行序列化（否则只允许 `dict` 实例）。如果 `safe` 为 `True` 而作为第一个参数传入的不是 `dict` 对象，将引发 [`TypeError`](https://docs.python.org/3/builtins/exceptions.html#TypeError)。

`json_dumps_params` 参数是一个关键字参数字典，会传给用于生成响应的 `json.dumps()` 调用。

### 用法

典型的用法可能如下所示：

```pycon
>>> from django.http import JsonResponse
>>> response = JsonResponse({"foo": "bar"})
>>> response.content
b'{"foo": "bar"}'
```

#### 序列化非字典对象

为了序列化 `dict` 之外的对象，你必须把 `safe` 参数设为 `False`：

```pycon
>>> response = JsonResponse([1, 2, 3], safe=False)
```

如果不传入 `safe=False`，将引发 [`TypeError`](https://docs.python.org/3/builtins/exceptions.html#TypeError)。

注意，基于 `dict` 对象的 API 更具可扩展性、更灵活，也更容易保持向前兼容。因此，你应该避免在 JSON 编码的响应中使用非字典对象。

> **警告**
>
> 在 [ECMAScript 第 5 版](https://262.ecma-international.org/5.1/#sec-11.1.4)之前，有可能污染 JavaScript 的 `Array` 构造函数。因此，Django 默认不允许向 [`JsonResponse`](#django.http.JsonResponse) 构造函数传入非字典对象。不过，大多数现代浏览器都实现了 ECMAScript 5，移除了这条攻击路径。因此，可以禁用这项安全预防措施。

#### 更改默认 JSON 编码器

如果你需要使用不同的 JSON 编码器类，可以向构造函数传入 `encoder` 参数：

```pycon
>>> response = JsonResponse(data, encoder=MyJSONEncoder)
```

## `StreamingHttpResponse` 对象

**class StreamingHttpResponse[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L448)**

[`StreamingHttpResponse`](#django.http.StreamingHttpResponse) 类用于把响应从 Django 流式传输到浏览器。

> **高级用法**
>
> [`StreamingHttpResponse`](#django.http.StreamingHttpResponse) 有些高级，因为重要的是要知道你将在 WSGI 下同步地、还是在 ASGI 下异步地提供应用，并相应地调整用法。
>
> 请仔细阅读这些说明。

在 WSGI 下使用 [`StreamingHttpResponse`](#django.http.StreamingHttpResponse) 的一个示例场景是：生成响应耗时过长或占用内存过多时，流式输出内容。例如，它对[生成大型 CSV 文件](../../howto/outputting-csv/index.md#streaming-csv-files)很有用。

不过，这样做会有性能方面的考虑。在 WSGI 下，Django 是为短生命周期请求设计的。流式响应会在响应的整个持续期间占用一个工作进程。这可能导致性能变差。

一般来说，你应该在请求/响应循环之外执行耗时的任务，而不是依赖流式响应。

然而，在 ASGI 下提供服务时，[`StreamingHttpResponse`](#django.http.StreamingHttpResponse) 无需在等待 I/O 时阻止其他请求被处理。这为长时间存活的流式内容请求带来了可能，也使得实现长轮询、服务器发送事件等模式成为可能。

即便在 ASGI 下，也请注意 [`StreamingHttpResponse`](#django.http.StreamingHttpResponse) 只应在绝对需要在把数据传输给客户端之前不迭代全部内容的情况下使用。因为内容无法被访问，许多中间件无法正常工作。例如，流式响应无法生成 `ETag` 和 `Content-Length` 头部。

[`StreamingHttpResponse`](#django.http.StreamingHttpResponse) 不是 [`HttpResponse`](#django.http.HttpResponse) 的子类，因为它的 API 略有不同。不过，它几乎与之一致，只有以下显著差异：

- 应给它一个产生字节串、[`memoryview`](https://docs.python.org/3/builtins/stdtypes.html#memoryview) 或字符串的迭代器作为内容。在 WSGI 下提供服务时，它应是同步迭代器。在 ASGI 下提供服务时，它应是异步迭代器。
- 你无法访问它的内容，除非迭代响应对象本身。这只应在响应被返回给客户端时发生：你不应自己迭代响应。

  在 WSGI 下，响应将被同步迭代。在 ASGI 下，响应将被异步迭代。（这就是迭代器类型必须与你所用协议匹配的原因。）

  为避免崩溃，错误的迭代器类型会在迭代过程中被映射为正确的类型，并会发出警告；但为此必须完整消费该迭代器，这就完全违背了使用 [`StreamingHttpResponse`](#django.http.StreamingHttpResponse) 的目的。
- 它没有 `content` 属性。取而代之的是 [`streaming_content`](#django.http.StreamingHttpResponse.streaming_content) 属性。该属性可在中间件中用于包装响应的可迭代对象，但不应被消费。
- 它没有 `text` 属性，因为那需要迭代响应对象。
- 你不能使用类文件对象的 `tell()` 或 `write()` 方法。这样做会引发异常。

[`HttpResponseBase`](#django.http.HttpResponseBase) 基类是 [`HttpResponse`](#django.http.HttpResponse) 与 [`StreamingHttpResponse`](#django.http.StreamingHttpResponse) 共用的。

### 属性

**StreamingHttpResponse.streaming_content[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L501)**

响应内容的迭代器，字节串按 [`HttpResponse.charset`](#django.http.HttpResponse.charset) 编码。

**StreamingHttpResponse.status_code**

响应的 [**HTTP 状态码**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-15)。

除非显式设置了 [`reason_phrase`](#django.http.StreamingHttpResponse.reason_phrase)，否则在构造函数之外修改 `status_code` 的值也会修改 `reason_phrase` 的值。

**StreamingHttpResponse.reason_phrase**

响应的 HTTP 原因短语。它使用 [**HTTP 标准**](https://datatracker.ietf.org/doc/html/rfc9110.html#section-15.1)的默认原因短语。

除非显式设置，否则 `reason_phrase` 由 [`status_code`](#django.http.StreamingHttpResponse.status_code) 的值决定。

**StreamingHttpResponse.streaming**

该值始终为 `True`。

**StreamingHttpResponse.is_async**

布尔值，指示 [`StreamingHttpResponse.streaming_content`](#django.http.StreamingHttpResponse.streaming_content) 是否为异步迭代器。

对于需要包装 [`StreamingHttpResponse.streaming_content`](#django.http.StreamingHttpResponse.streaming_content) 的中间件来说，这很有用。

### 处理连接断开

如果客户端在流式响应期间断开连接，Django 会取消正在处理该响应的协程。如果你想手动清理资源，可以通过捕获 `asyncio.CancelledError` 来实现：

```python
async def streaming_response():
    try:
        # Do some work here
        async for chunk in my_streaming_iterator():
            yield chunk
    except asyncio.CancelledError:
        # Handle disconnect
        ...
        raise

async def my_streaming_view(request):
    return StreamingHttpResponse(streaming_response())
```

这个示例只展示了在响应流式传输期间如何处理客户端断开连接。如果你在返回 `StreamingHttpResponse` 对象之前于视图中执行长时间运行的操作，那么你可能还需要[在视图中处理断开连接](../../topics/async/index.md#async-handling-disconnect)。

## `FileResponse` 对象

**class FileResponse(*open_file*, *as_attachment=False*, *filename=''*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L555)**

[`FileResponse`](#django.http.FileResponse) 是 [`StreamingHttpResponse`](#django.http.StreamingHttpResponse) 的子类，针对二进制文件进行了优化。如果 wsgi 服务器提供了 [**wsgi.file_wrapper**](https://peps.python.org/pep-3333/#optional-platform-specific-file-handling)，它就会使用；否则以小数据块的形式把文件流式输出。

如果 `as_attachment=True`，`Content-Disposition` 头部被设为 `attachment`，请求浏览器把该文件作为下载提供给用户。否则，只有在有可用文件名时才会设置值为 `inline`（浏览器默认）的 `Content-Disposition` 头部。

如果 `open_file` 没有名称，或者 `open_file` 的名称不合适，可以用 `filename` 参数提供自定义文件名。注意，如果你传入的是像 `io.BytesIO` 这样的类文件对象，那么你有责任在把它传给 `FileResponse` 之前调用 `seek()`。

当可以从 `open_file` 的内容推断出大小时，`Content-Length` 头部会被自动设置。

当可以从 `filename` 或 `open_file` 的名称推断出类型时，`Content-Type` 头部会被自动设置。

`FileResponse` 接受任何内容为二进制的类文件对象，例如以二进制模式打开的文件：

```pycon
>>> from django.http import FileResponse
>>> response = FileResponse(open("myfile.png", "rb"))
```

文件会被自动关闭，所以不要用上下文管理器打开它。

> **在 ASGI 下使用**
>
> Python 的文件 API 是同步的。这意味着要想在 ASGI 下提供服务，必须完整消费该文件。
>
> 要异步地流式传输文件，你需要使用提供异步文件 API 的第三方包，例如 [aiofiles](https://github.com/Tinche/aiofiles)。

### 方法

**FileResponse.set_headers(*open_file*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L582)**

该方法在响应初始化期间被自动调用，并根据 `open_file` 设置各种头部（`Content-Length`、`Content-Type` 和 `Content-Disposition`）。

## `HttpResponseBase` 类

**class HttpResponseBase[[source]](https://github.com/django/django/blob/stable/6.1.x/django/http/response.py#L108)**

[`HttpResponseBase`](#django.http.HttpResponseBase) 类是所有 Django 响应的共同基类。不应直接用它创建响应，但它对类型检查很有用。
