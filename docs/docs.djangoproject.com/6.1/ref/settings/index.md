---
source_url: https://docs.djangoproject.com/en/6.1/ref/settings/
source_hash: sha256:2dc04346a2328119b2050d487cd5cbb9b17f04f1aff3e99d10a3622b5d1a87cd
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 配置

> **警告**
>
> 覆盖配置时要小心，尤其是当默认值是非空列表或字典时，例如 [`STATICFILES_FINDERS`](#std-setting-STATICFILES_FINDERS)。务必保留你要使用的 Django 功能所必需的组件。

## [核心设置](#id16)

下面是 Django 核心中可用的配置及其默认值。contrib 应用提供的配置列在下方，其后是核心配置的主题索引。入门材料请参阅[配置主题指南](../../topics/settings/index.md)。

### `ABSOLUTE_URL_OVERRIDES`

默认值：`{}`（空字典）

一个字典，把 `"app_label.model_name"` 形式的字符串映射到接收模型对象并返回其 URL 的函数。这是按安装插入或覆盖 `get_absolute_url()` 方法的一种方式。例如：

```python
ABSOLUTE_URL_OVERRIDES = {
    "blogs.blog": lambda o: "/blogs/%s/" % o.slug,
    "news.story": lambda o: "/stories/%s/%s/" % (o.pub_year, o.slug),
}
```

此配置中使用的模型名应全部小写，与实际模型类名的大小写无关。

### `ADMINS`

默认值：`[]`（空列表）

一个列表，包含所有会收到代码错误通知的人。当 [`DEBUG=False`](#std-setting-DEBUG) 且在 [`LOGGING`](#std-setting-LOGGING) 中配置了 [`AdminEmailHandler`](../logging/index.md#django.utils.log.AdminEmailHandler)（默认已配置）时，Django 会把这些人在请求/响应周期中抛出的异常详情通过电子邮件发送给他们。

列表中的每一项都应是电子邮件地址字符串。例如：

```python
ADMINS = ["john@example.com", '"Ng, Mary" <mary@example.com>']
```

要安全地用可变内容构建带显示名称的地址，请参阅[格式化电子邮件地址](../../topics/email/index.md#formatting-addresses)，那里建议使用 [`Address`](https://docs.python.org/3/library/email.headerregistry.html#email.headerregistry.Address) 而不是字符串格式化，但由于此配置需要一个字符串列表，请用 `str(...)` 包裹每个 `Address`。

Django 6.0 中的变更：

在旧版本中，要求提供一个 (name, address) 元组列表。

### `ALLOWED_HOSTS`

默认值：`[]`（空列表）

一个字符串列表，表示此 Django 站点可以提供服务的主机/域名。这是一项安全措施，用于防止 [HTTP Host 头部攻击](../../topics/security/index.md#host-headers-virtual-hosting)，即使在许多看似安全的 Web 服务器配置下，这类攻击也是可能的。

此列表中的值可以是完全限定名称（例如 `'www.example.com'`），此时它们会与请求的 `Host` 头部精确匹配（不区分大小写，且不包含端口）。以句点开头的值可用作子域通配符：`'.example.com'` 会匹配 `example.com`、`www.example.com` 以及 `example.com` 的任何其他子域。值为 `'*'` 时匹配任何内容；这种情况下，你需要自行负责校验 `Host` 头部（也许在中间件中；如果这样做，该中间件必须列在 [`MIDDLEWARE`](#std-setting-MIDDLEWARE) 的第一位）。

Django 也允许任何条目的[完全限定域名（FQDN）](https://en.wikipedia.org/wiki/Fully_qualified_domain_name)。某些浏览器会在 `Host` 头部中包含末尾的点，Django 在执行主机校验时会去掉它。

如果 `Host` 头部（或启用 [`USE_X_FORWARDED_HOST`](#std-setting-USE_X_FORWARDED_HOST) 时的 `X-Forwarded-Host`）与此列表中的任何值都不匹配，[`django.http.HttpRequest.get_host()`](../request-response/index.md#django.http.HttpRequest.get_host) 方法会抛出 [`SuspiciousOperation`](../exceptions/index.md#django.core.exceptions.SuspiciousOperation)。

当 [`DEBUG`](#std-setting-DEBUG) 为 `True` 且 `ALLOWED_HOSTS` 为空时，会针对 `['.localhost', '127.0.0.1', '[::1]']` 校验主机。

[运行测试时也会检查](../../topics/testing/advanced/index.md#topics-testing-advanced-multiple-hosts) `ALLOWED_HOSTS`。

此校验仅在通过 [`get_host()`](../request-response/index.md#django.http.HttpRequest.get_host) 访问时生效；如果你的代码直接从 `request.META` 访问 `Host` 头部，就绕过了这项安全保护。

### `APPEND_SLASH`

默认值：`True`

当设置为 `True` 时，如果请求 URL 不匹配 URLconf 中的任何模式，且不以斜杠结尾，就会向追加了斜杠的同一 URL 发出 HTTP 重定向。注意，此重定向可能导致 POST 请求中提交的任何数据丢失。

[`APPEND_SLASH`](#std-setting-APPEND_SLASH) 配置仅在安装了 [`CommonMiddleware`](../middleware/index.md#django.middleware.common.CommonMiddleware) 时使用（参见[中间件](../../topics/http/middleware/index.md)）。另请参阅 [`PREPEND_WWW`](#std-setting-PREPEND_WWW)。

### `CACHES`

默认值：

```python
{
    "default": {
        "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
    }
}
```

一个字典，包含 Django 要使用的所有缓存的配置。它是一个嵌套字典，其内容把缓存别名映射到包含单个缓存选项的字典。

[`CACHES`](#std-setting-CACHES) 配置必须配置一个 `default` 缓存；也可以指定任意数量的其他缓存。如果你使用的缓存后端不是本地内存缓存，或者需要定义多个缓存，就需要其他选项。可用的缓存选项如下。

#### `BACKEND`

默认值：`''`（空字符串）

要使用的缓存后端。内置的缓存后端有：

- `'django.core.cache.backends.db.DatabaseCache'`
- `'django.core.cache.backends.dummy.DummyCache'`
- `'django.core.cache.backends.filebased.FileBasedCache'`
- `'django.core.cache.backends.locmem.LocMemCache'`
- `'django.core.cache.backends.memcached.PyMemcacheCache'`
- `'django.core.cache.backends.memcached.PyLibMCCache'`
- `'django.core.cache.backends.redis.RedisCache'`

你也可以使用 Django 不自带的缓存后端，只需把 [`BACKEND`](#std-setting-CACHES-BACKEND) 设置为某个缓存后端类的完全限定路径（即 `mypackage.backends.whatever.WhateverCache`）。

#### `KEY_FUNCTION`

一个字符串，包含指向某个函数（或任何可调用对象）的点分路径，该函数定义如何把键、前缀和版本组合成最终的缓存键。默认函数会把各个组成部分转换成字符串并用冒号连接，如[缓存文档](../../topics/cache/index.md#cache-key-transformation)所示。

你可以使用任何想要的键函数，只要它具有相同的参数签名。

#### `KEY_PREFIX`

默认值：`''`（空字符串）

一个字符串，会被自动包含（默认是前置）在 Django 服务器使用的所有缓存键中。

更多信息请参阅[缓存文档](../../topics/cache/index.md#cache-key-prefixing)。

#### `LOCATION`

默认值：`''`（空字符串）

要使用的缓存的位置。这可能是文件系统缓存的目录、memcache 服务器的主机和端口，或本地内存缓存的标识名称。例如：

```python
CACHES = {
    "default": {
        "BACKEND": "django.core.cache.backends.filebased.FileBasedCache",
        "LOCATION": "/var/tmp/django_cache",
    }
}
```

#### `OPTIONS`

默认值：`None`

传给缓存后端的额外参数。可用参数因缓存后端而异。

关于可用参数的一些信息可在[缓存参数](../../topics/cache/index.md#cache-arguments)文档中找到。更多信息请查阅你所用后端模块自己的文档。

#### `TIMEOUT`

默认值：`300`

缓存条目被视为过期之前的秒数。如果此配置的值为 `None`，缓存条目将不会过期。值为 `0` 会导致键立即过期（实际上就是“不缓存”）。

#### `VERSION`

默认值：`1`

Django 服务器生成的缓存键的默认版本号。

更多信息请参阅[缓存文档](../../topics/cache/index.md#cache-versioning)。

### `CACHE_MIDDLEWARE_ALIAS`

默认值：`'default'`

[缓存中间件](../../topics/cache/index.md#the-per-site-cache)要使用的缓存连接。

### `CACHE_MIDDLEWARE_KEY_PREFIX`

默认值：`''`（空字符串）

一个字符串，会被加到[缓存中间件](../../topics/cache/index.md#the-per-site-cache)生成的缓存键前面。这个前缀会与 [`KEY_PREFIX`](#std-setting-CACHES-KEY_PREFIX) 配置合并；它不会替换该配置。

参见 [Django 的缓存框架](../../topics/cache/index.md)。

### `CACHE_MIDDLEWARE_SECONDS`

默认值：`600`

[缓存中间件](../../topics/cache/index.md#the-per-site-cache)缓存页面时默认使用的秒数（整数）。

参见 [Django 的缓存框架](../../topics/cache/index.md)。

### `CSRF_COOKIE_AGE`

默认值：`31449600`（约 1 年，单位为秒）

CSRF cookie 的有效期，单位为秒。

设置较长过期时间的原因，是为了避免用户在关闭浏览器或把页面加入书签后，再从浏览器缓存加载该页面时出现问题。如果没有持久化 cookie，这种情况下表单提交会失败。

某些浏览器（特别是 Internet Explorer）可能不允许使用持久化 cookie，或者磁盘上的 cookie 存放区索引可能损坏，从而导致 CSRF 保护检查（有时是间歇性地）失败。把此配置改为 `None` 即可使用基于会话的 CSRF cookie，这类 cookie 保存在内存中而不是持久化存储上。

### `CSRF_COOKIE_DOMAIN`

默认值：`None`

设置 CSRF cookie 时要使用的域。这在需要让跨子域请求轻松被排除在常规跨站请求伪造保护之外时很有用。应把它设置为诸如 `".example.com"` 的字符串，以允许来自一个子域上表单的 POST 请求被另一个子域提供的视图接受。

请注意，存在此配置并不意味着 Django 的 CSRF 保护默认就能抵御跨子域攻击——请参阅 [CSRF 限制](../csrf/index.md#csrf-limitations)一节。

### `CSRF_COOKIE_HTTPONLY`

默认值：`False`

是否在 CSRF cookie 上使用 `HttpOnly` 标志。如果设置为 `True`，客户端 JavaScript 将无法访问 CSRF cookie。

把 CSRF cookie 指定为 `HttpOnly` 并不能提供任何实际保护，因为 CSRF 只是用来防范跨域攻击。如果攻击者能通过 JavaScript 读取 cookie，那么在浏览器看来他们已经处于同一域中，因此本来就可以为所欲为。（XSS 是比 CSRF 大得多的漏洞。）

尽管此配置几乎没有实际好处，但有时安全审计人员会要求这样做。

如果你启用了此配置，并且需要用 AJAX 请求发送 CSRF 令牌的值，你的 JavaScript 必须[从隐藏的 CSRF 令牌表单输入](../../howto/csrf/index.md#acquiring-csrf-token-from-html)中获取该值，而不是[从 cookie](../../howto/csrf/index.md#acquiring-csrf-token-from-cookie) 中获取。

关于 `HttpOnly` 的细节请参阅 [`SESSION_COOKIE_HTTPONLY`](#std-setting-SESSION_COOKIE_HTTPONLY)。

### `CSRF_COOKIE_NAME`

默认值：`'csrftoken'`

CSRF 认证令牌要使用的 cookie 名称。这可以是任何你想要的名称（只要与应用程序中的其他 cookie 名称不同）。参见[跨站请求伪造保护](../csrf/index.md)。

### `CSRF_COOKIE_PATH`

默认值：`'/'`

CSRF cookie 上设置的路径。它应匹配你 Django 安装的 URL 路径，或者是该路径的父路径。

如果你在同一主机名下运行多个 Django 实例，这会很有用。它们可以使用不同的 cookie 路径，每个实例只会看到自己的 CSRF cookie。

### `CSRF_COOKIE_SAMESITE`

默认值：`'Lax'`

CSRF cookie 上 [SameSite](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Set-Cookie#samesitesamesite-value) 标志的值。此标志可防止 cookie 在跨站请求中被发送。

关于 `SameSite` 的细节请参阅 [`SESSION_COOKIE_SAMESITE`](#std-setting-SESSION_COOKIE_SAMESITE)。

### `CSRF_COOKIE_SECURE`

默认值：`False`

是否为 CSRF cookie 使用安全 cookie。如果设置为 `True`，该 cookie 会被标记为“secure”，这意味着浏览器可以确保只在 HTTPS 连接下发送该 cookie。

### `CSRF_USE_SESSIONS`

默认值：`False`

是否把 CSRF 令牌存储在用户会话中而不是 cookie 中。这需要使用 [`django.contrib.sessions`](../../topics/http/sessions/index.md#module-django.contrib.sessions)。

把 CSRF 令牌存储在 cookie 中（Django 的默认做法）是安全的，但存储到会话中在其他 Web 框架中是常见做法，因此有时安全审计人员会要求这样做。

由于[默认错误视图](../views/index.md#error-views)需要 CSRF 令牌，如果你使用 `CSRF_USE_SESSIONS`，[`SessionMiddleware`](../middleware/index.md#django.contrib.sessions.middleware.SessionMiddleware) 必须在 [`MIDDLEWARE`](#std-setting-MIDDLEWARE) 中出现在任何可能抛出异常以触发错误视图的中间件（例如 [`PermissionDenied`](../exceptions/index.md#django.core.exceptions.PermissionDenied)）之前。参见[中间件顺序](../middleware/index.md#middleware-ordering)。

### `CSRF_FAILURE_VIEW`

默认值：`'django.views.csrf.csrf_failure'`

当传入的请求被 [CSRF 保护](../csrf/index.md)拒绝时要使用的视图函数的点分路径。该函数应具有以下签名：

```python
def csrf_failure(request, reason=""): ...
```

其中 `reason` 是一个简短消息（面向开发者或日志，而非最终用户），说明请求被拒绝的原因。它应返回 [`HttpResponseForbidden`](../request-response/index.md#django.http.HttpResponseForbidden)。

`django.views.csrf.csrf_failure()` 接受一个额外的 `template_name` 参数，其默认值为 `'403_csrf.html'`。若存在同名模板，就会用它来渲染页面。

### `CSRF_HEADER_NAME`

默认值：`'HTTP_X_CSRFTOKEN'`

用于 CSRF 认证的请求头部名称。

与 `request.META` 中的其他 HTTP 头部一样，从服务器接收的头部名称会被规范化：所有字符转为大写、连字符替换为下划线，并在名称前加上 `'HTTP_'` 前缀。例如，如果你的客户端发送 `'X-XSRF-TOKEN'` 头部，此配置应设为 `'HTTP_X_XSRF_TOKEN'`。

### `CSRF_TRUSTED_ORIGINS`

默认值：`[]`（空列表）

不安全请求（例如 `POST`）的受信任来源列表。

对于包含 `Origin` 头部的请求，Django 的 CSRF 保护要求该头部与 `Host` 头部中的源一致。

对于不包含 `Origin` 头部的不安全请求（是否为安全请求由 [`is_secure()`](../request-response/index.md#django.http.HttpRequest.is_secure) 判断），该请求必须包含与 `Host` 头部中的源一致的 `Referer` 头部。

这些检查可以防止例如来自 `subdomain.example.com` 的 `POST` 请求成功作用于 `api.example.com`。继续上面的例子，如果你需要跨源的不安全请求，就把 `'https://subdomain.example.com'` 加入此列表（如果请求来自不安全的页面，还可加入 `http://...`）。

此配置也支持子域，因此例如你可以加入 `'https://*.example.com'`，以允许来自 `example.com` 所有子域的访问。

### `DATABASES`

默认值：`{}`（空字典）

一个字典，包含 Django 要使用的所有数据库的配置。它是一个嵌套字典，其内容把数据库别名映射到包含单个数据库选项的字典。

[`DATABASES`](#std-setting-DATABASES) 配置必须配置一个 `default` 数据库；也可以指定任意数量的其他数据库。

最简单的配置文件名是使用 SQLite 的单数据库设置。可以用以下内容配置：

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": "mydatabase",
    }
}
```

连接到其他数据库后端时，例如 MariaDB、MySQL、Oracle 或 PostgreSQL，需要额外的连接参数。关于如何指定其他数据库类型，请参阅下面的 [`ENGINE`](#std-setting-DATABASE-ENGINE) 配置。下面是 PostgreSQL 的示例：

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "mydatabase",
        "USER": "mydatabaseuser",
        "PASSWORD": "mypassword",
        "HOST": "127.0.0.1",
        "PORT": "5432",
    }
}
```

更复杂的配置可能需要以下内部选项：

#### `ATOMIC_REQUESTS`

默认值：`False`

把它设置为 `True` 可在这台数据库上用事务包裹每个视图。参见[把事务与 HTTP 请求关联](../../topics/db/transactions/index.md#tying-transactions-to-http-requests)。

#### `AUTOCOMMIT`

默认值：`True`

如果你想[禁用 Django 的事务管理](../../topics/db/transactions/index.md#deactivate-transaction-management)并实现自己的事务管理，就把它设置为 `False`。

#### `ENGINE`

默认值：`''`（空字符串）

要使用的数据库后端。内置的数据库后端有：

- `'django.db.backends.postgresql'`
- `'django.db.backends.mysql'`
- `'django.db.backends.sqlite3'`
- `'django.db.backends.oracle'`

你也可以使用 Django 不自带的数据库后端，只需把 `ENGINE` 设置为完全限定路径（即 `mypackage.backends.whatever`）。

#### `HOST`

默认值：`''`（空字符串）

连接数据库时要使用的主机。空字符串表示 localhost。SQLite 不使用此项。

如果此值以正斜杠（`'/'`）开头，并且你使用 MySQL，MySQL 会通过 Unix 套接字连接到指定的套接字。例如：

```python
"HOST": "/var/run/mysql"
```

如果你使用 MySQL 且此值*不*以正斜杠开头，那么此值就被视为主机。

如果你使用 PostgreSQL，默认情况下（[`HOST`](#std-setting-HOST) 为空），与数据库的连接通过 UNIX 域套接字完成（`pg_hba.conf` 中的 ‘local’ 行）。如果你的 UNIX 域套接字不在标准位置，请使用 `postgresql.conf` 中 `unix_socket_directory` 的相同值。如果你想通过 TCP 套接字连接，就把 [`HOST`](#std-setting-HOST) 设置为 ‘localhost’ 或 ‘127.0.0.1’（`pg_hba.conf` 中的 ‘host’ 行）。在 Windows 上，你应始终定义 [`HOST`](#std-setting-HOST)，因为 UNIX 域套接字不可用。

#### `NAME`

默认值：`''`（空字符串）

要使用的数据库名称。对于 SQLite，它是数据库文件的完整路径。指定路径时请始终使用正斜杠，即使在 Windows 上也是如此（例如 `C:/homes/user/mysite/sqlite3.db`）。

#### `CONN_MAX_AGE`

默认值：`0`

数据库连接的生命周期，以秒为单位的整数。使用 `0` 会在每个请求结束时关闭数据库连接——这是 Django 一贯的行为——使用 `None` 则表示不限时的[持久数据库连接](../databases/index.md#persistent-database-connections)。

#### `CONN_HEALTH_CHECKS`

默认值：`False`

如果设置为 `True`，已有的[持久数据库连接](../databases/index.md#persistent-database-connections)会在每个执行数据库访问的请求中被复用之前进行健康检查。如果健康检查失败，连接会被重新建立，而当连接不再可用但数据库服务器已准备好接受并服务新连接时（例如在数据库服务器重启并关闭现有连接之后），请求不会被判定为失败。

#### `OPTIONS`

默认值：`{}`（空字典）

连接数据库时要使用的额外参数。可用参数因数据库后端而异。

关于可用参数的一些信息可在[数据库后端](../databases/index.md)文档中找到。更多信息请查阅你所用后端模块自己的文档。

#### `PASSWORD`

默认值：`''`（空字符串）

连接数据库时要使用的 password。SQLite 不使用此项。

#### `PORT`

默认值：`''`（空字符串）

连接数据库时要使用的端口。空字符串表示默认端口。SQLite 不使用此项。

#### `TIME_ZONE`

默认值：`None`

一个字符串，表示此数据库连接的时区，或为 `None`。[`DATABASES`](#std-setting-DATABASES) 配置的这个内部选项接受与通用 [`TIME_ZONE`](#std-setting-TIME_ZONE) 配置相同的值。

当 [`USE_TZ`](#std-setting-USE_TZ) 为 `True` 时，从数据库读取日期时间会返回带时区的日期时间，其时区为此选项的值（若非 `None`），否则为 UTC。

当 [`USE_TZ`](#std-setting-USE_TZ) 为 `False` 时，设置此选项是错误的。

- 如果数据库后端不支持时区（例如 SQLite、MySQL、Oracle），Django 会按此选项读取和写入本地时间的日期时间（若已设置），否则按 UTC 读写。

  更改连接时区会改变从数据库读取日期时间和写入数据库的方式。

  - 如果数据库由 Django 管理，并且你没有强有力的理由另作选择，就应保持此选项未设置。最好把日期时间以 UTC 存储，因为这样可以避免夏令时切换期间出现有歧义或不存在的日期时间。此外，以 UTC 接收日期时间可以让日期时间运算保持简单——无需考虑夏令时切换期间可能发生的偏移变化。
  - 如果你连接的是第三方数据库，它把日期时间存储为本地时间而非 UTC，那么你必须把此选项设置为相应的时区。同样，如果数据库由 Django 管理，但第三方系统连接同一个数据库并期望看到本地时间的日期时间，你也必须设置此选项。
- 如果数据库后端支持时区（例如 PostgreSQL），那么数据库连接的时区会被设置为此值。

  尽管很少需要设置 `TIME_ZONE` 选项，但在某些情况下它变得必要。具体来说，在处理涉及日期/时间函数的原始查询时（如 PostgreSQL 的 `date_trunc()` 或 `generate_series()`），建议与通用 [`TIME_ZONE`](#std-setting-TIME_ZONE) 配置保持一致，尤其是在生成跨越夏令时的基于时间的序列时。

  此值可以随时更改，数据库会处理日期时间到所配置时区的转换。

  但这有一个缺点：以本地时间接收所有日期时间会让日期时间运算更棘手——你必须考虑夏令时切换期间可能发生的偏移变化。

  考虑在原始 SQL 查询中用 `AT TIME ZONE` 显式转换为本地时间，而不是设置 `TIME_ZONE` 选项。

#### `DISABLE_SERVER_SIDE_CURSORS`

默认值：`False`

如果你想在 [`QuerySet.iterator()`](../models/querysets/index.md#django.db.models.query.QuerySet.iterator) 中禁用服务器端游标，就把此选项设置为 `True`。[事务池化与服务器端游标](../databases/index.md#transaction-pooling-server-side-cursors)描述了这种用例。

这是 PostgreSQL 特有的配置。

#### `USER`

默认值：`''`（空字符串）

连接数据库时要使用的用户名。SQLite 不使用此项。

#### `TEST`

默认值：`{}`（空字典）

测试数据库的配置字典；关于测试数据库的创建和使用的更多细节，请参阅[测试数据库](../../topics/testing/overview/index.md#the-test-database)。

下面是一个带测试数据库配置的示例：

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "USER": "mydatabaseuser",
        "NAME": "mydatabase",
        "TEST": {
            "NAME": "mytestdatabase",
        },
    },
}
```

`TEST` 字典中可使用以下键：

##### `CHARSET`

默认值：`None`

创建测试数据库时使用的字符集编码。此字符串的值会直接传给数据库，因此其格式因后端而异。

[PostgreSQL](https://www.postgresql.org/docs/current/multibyte.html)（`postgresql`）和 [MySQL](https://dev.mysql.com/doc/refman/en/charset-charsets.html)（`mysql`）后端支持此项。

##### `COLLATION`

默认值：`None`

创建测试数据库时要使用的排序规则。此值会直接传给后端，因此其格式因后端而异。

仅在 `mysql` 后端受支持（细节参见 [MySQL 手册](https://dev.mysql.com/doc/refman/en/charset-charsets.html)）。

##### `DEPENDENCIES`

默认值：`['default']`，对于 `default` 之外的数据库（它没有依赖项）。

数据库的创建顺序依赖。细节请参阅[控制测试数据库的创建顺序](../../topics/testing/advanced/index.md#topics-testing-creation-dependencies)文档。

##### `MIGRATE`

默认值：`True`

当设置为 `False` 时，创建测试数据库时不会运行迁移。这类似于在 [`MIGRATION_MODULES`](#std-setting-MIGRATION_MODULES) 中把值设为 `None`，但作用于所有应用。

##### `MIRROR`

默认值：`None`

测试期间此数据库应镜像的数据库别名。它依赖事务，因此必须在 [`TransactionTestCase`](../../topics/testing/tools/index.md#django.test.TransactionTestCase) 中使用，而不能在 [`TestCase`](../../topics/testing/tools/index.md#django.test.TestCase) 中使用。

存在此配置是为了支持测试多个数据库的主/副本（某些数据库称之为 master/slave）配置。细节请参阅[测试主/副本配置](../../topics/testing/advanced/index.md#topics-testing-primaryreplica)文档。

##### `NAME`

默认值：`None`

运行测试套件时要使用的数据库名称。

如果默认值（`None`）与 SQLite 数据库引擎一起使用，测试将使用内存驻留数据库。对于所有其他数据库引擎，测试数据库将使用 `'test_' + DATABASE_NAME` 作为名称。

参见[测试数据库](../../topics/testing/overview/index.md#the-test-database)。

##### `TEMPLATE`

这是 PostgreSQL 特有的配置。

用于创建测试数据库的[模板](https://www.postgresql.org/docs/current/sql-createdatabase.html)名称（例如 `'template0'`）。

##### `CREATE_DB`

默认值：`True`

这是 Oracle 特有的配置。

如果设置为 `False`，测试表空间不会在测试开始时自动创建，也不会在测试结束时删除。

##### `CREATE_USER`

默认值：`True`

这是 Oracle 特有的配置。

如果设置为 `False`，测试用户不会在测试开始时自动创建，也不会在测试结束时删除。

##### `USER`

默认值：`None`

这是 Oracle 特有的配置。

运行测试时连接 Oracle 数据库要使用的用户名。如果未提供，Django 将使用 `'test_' + USER`。

##### `PASSWORD`

默认值：`None`

这是 Oracle 特有的配置。

运行测试时连接 Oracle 数据库要使用的 password。如果未提供，Django 会生成随机 password。

##### `ORACLE_MANAGED_FILES`

默认值：`False`

这是 Oracle 特有的配置。

如果设置为 `True`，将使用 Oracle 托管文件（OMF）表空间。[`DATAFILE`](#std-setting-DATAFILE) 和 [`DATAFILE_TMP`](#std-setting-DATAFILE_TMP) 将被忽略。

##### `TBLSPACE`

默认值：`None`

这是 Oracle 特有的配置。

运行测试时要使用的表空间名称。如果未提供，Django 将使用 `'test_' + USER`。

##### `TBLSPACE_TMP`

默认值：`None`

这是 Oracle 特有的配置。

运行测试时要使用的临时表空间名称。如果未提供，Django 将使用 `'test_' + USER + '_temp'`。

##### `DATAFILE`

默认值：`None`

这是 Oracle 特有的配置。

用于 TBLSPACE 的数据文件名称。如果未提供，Django 将使用 `TBLSPACE + '.dbf'`。

##### `DATAFILE_TMP`

默认值：`None`

这是 Oracle 特有的配置。

用于 TBLSPACE_TMP 的数据文件名称。如果未提供，Django 将使用 `TBLSPACE_TMP + '.dbf'`。

##### `DATAFILE_MAXSIZE`

默认值：`'500M'`

这是 Oracle 特有的配置。

DATAFILE 允许增长到的最大大小。

##### `DATAFILE_TMP_MAXSIZE`

默认值：`'500M'`

这是 Oracle 特有的配置。

DATAFILE_TMP 允许增长到的最大大小。

##### `DATAFILE_SIZE`

默认值：`'50M'`

这是 Oracle 特有的配置。

DATAFILE 的初始大小。

##### `DATAFILE_TMP_SIZE`

默认值：`'50M'`

这是 Oracle 特有的配置。

DATAFILE_TMP 的初始大小。

##### `DATAFILE_EXTSIZE`

默认值：`'25M'`

这是 Oracle 特有的配置。

需要更多空间时 DATAFILE 扩展的量。

##### `DATAFILE_TMP_EXTSIZE`

默认值：`'25M'`

这是 Oracle 特有的配置。

需要更多空间时 DATAFILE_TMP 扩展的量。

### `DATA_UPLOAD_MAX_MEMORY_SIZE`

默认值：`2621440`（即 2.5 MB）。

请求体可以具有的最大字节数，超过后就会抛出 [`SuspiciousOperation`](../exceptions/index.md#django.core.exceptions.SuspiciousOperation)（`RequestDataTooBig`）。此大小检查在你访问 `request.body` 或 `request.POST` 时进行。对于 `request.POST`，大小检查使用的是不含文件上传数据（`request.FILES`）的请求总大小。对于 `request.body`，大小检查使用的是原始请求负载的总大小。该负载包含文件上传数据。你可以把它设置为 `None` 以禁用检查。预期会收到异常巨大的表单 POST 的应用程序应调整此配置。

在 ASGI 下，整个请求可能会在此限制生效之前就被暂存到磁盘。因此，强烈建议在 Django 前面放置额外保护，限制整个请求负载。

请求数据的量与处理请求并填充 GET 和 POST 字典所需的内存或存储量相关。如果不加限制，大量请求可能被用作拒绝服务攻击的途径。由于 Web 服务器通常不会执行深入的请求检查，无法在那一层执行类似的检查。

另请参阅 [`FILE_UPLOAD_MAX_MEMORY_SIZE`](#std-setting-FILE_UPLOAD_MAX_MEMORY_SIZE)。

### `DATA_UPLOAD_MAX_NUMBER_FIELDS`

默认值：`1000`

通过 GET 或 POST 可以接收的最大参数数量，超过后就会抛出 [`SuspiciousOperation`](../exceptions/index.md#django.core.exceptions.SuspiciousOperation)（`TooManyFields`）。你可以把它设置为 `None` 以禁用检查。预期会收到异常大量表单字段的应用程序应调整此配置。

请求参数的数量与处理请求并填充 GET 和 POST 字典所需的时间相关。如果不加限制，大量请求可能被用作拒绝服务攻击的途径。由于 Web 服务器通常不会执行深入的请求检查，无法在那一层执行类似的检查。

### `DATA_UPLOAD_MAX_NUMBER_FILES`

默认值：`100`

在 `multipart/form-data` 编码的请求中通过 POST 可以接收的最大文件数量，超过后就会抛出 [`SuspiciousOperation`](../exceptions/index.md#django.core.exceptions.SuspiciousOperation)（`TooManyFiles`）。你可以把它设置为 `None` 以禁用检查。预期会收到异常大量文件字段的应用程序应调整此配置。

可接受文件的数量与处理请求所需的时间与内存相关。如果不加限制，大量请求可能被用作拒绝服务攻击的途径。由于 Web 服务器通常不会执行深入的请求检查，无法在那一层执行类似的检查。

### `DATABASE_ROUTERS`

默认值：`[]`（空列表）

执行数据库查询时用于确定使用哪个数据库的路由器列表。

参见[多数据库配置中的自动数据库路由](../../topics/db/multi-db/index.md#topics-db-multi-db-routing)文档。

### `DATE_FORMAT`

默认值：`'N j, Y'`（例如 `Feb. 4, 2003`）

在系统任何位置显示日期字段时使用的默认格式。注意，受区域设置决定的格式优先级更高，会取而代之被应用。参见[允许的日期格式字符串](../templates/builtins/index.md#std-templatefilter-date)。

另请参阅 [`DATETIME_FORMAT`](#std-setting-DATETIME_FORMAT)、[`TIME_FORMAT`](#std-setting-TIME_FORMAT) 和 [`SHORT_DATE_FORMAT`](#std-setting-SHORT_DATE_FORMAT)。

### `DATE_INPUT_FORMATS`

默认值：

```python
[
    "%Y-%m-%d",  # '2006-10-25'
    "%m/%d/%Y",  # '10/25/2006'
    "%m/%d/%y",  # '10/25/06'
    "%b %d %Y",  # 'Oct 25 2006'
    "%b %d, %Y",  # 'Oct 25, 2006'
    "%d %b %Y",  # '25 Oct 2006'
    "%d %b, %Y",  # '25 Oct, 2006'
    "%B %d %Y",  # 'October 25 2006'
    "%B %d, %Y",  # 'October 25, 2006'
    "%d %B %Y",  # '25 October 2006'
    "%d %B, %Y",  # '25 October, 2006'
]
```

在日期字段上输入数据时可以接受的格式列表。格式会被依次尝试，使用第一个有效的格式。注意，这些格式字符串使用的是 Python 的 [datetime 模块语法](https://docs.python.org/3/library/datetime.html#strftime-strptime-behavior)，而不是 [`date`](../templates/builtins/index.md#std-templatefilter-date) 模板过滤器中的格式字符串。

受区域设置决定的格式优先级更高，会取而代之被应用。

另请参阅 [`DATETIME_INPUT_FORMATS`](#std-setting-DATETIME_INPUT_FORMATS) 和 [`TIME_INPUT_FORMATS`](#std-setting-TIME_INPUT_FORMATS)。

### `DATETIME_FORMAT`

默认值：`'N j, Y, P'`（例如 `Feb. 4, 2003, 4 p.m.`）

在系统任何位置显示日期时间字段时使用的默认格式。注意，受区域设置决定的格式优先级更高，会取而代之被应用。参见[允许的日期格式字符串](../templates/builtins/index.md#std-templatefilter-date)。

另请参阅 [`DATE_FORMAT`](#std-setting-DATE_FORMAT)、[`TIME_FORMAT`](#std-setting-TIME_FORMAT) 和 [`SHORT_DATETIME_FORMAT`](#std-setting-SHORT_DATETIME_FORMAT)。

### `DATETIME_INPUT_FORMATS`

默认值：

```python
[
    "%Y-%m-%d %H:%M:%S",  # '2006-10-25 14:30:59'
    "%Y-%m-%d %H:%M:%S.%f",  # '2006-10-25 14:30:59.000200'
    "%Y-%m-%d %H:%M",  # '2006-10-25 14:30'
    "%m/%d/%Y %H:%M:%S",  # '10/25/2006 14:30:59'
    "%m/%d/%Y %H:%M:%S.%f",  # '10/25/2006 14:30:59.000200'
    "%m/%d/%Y %H:%M",  # '10/25/2006 14:30'
    "%m/%d/%y %H:%M:%S",  # '10/25/06 14:30:59'
    "%m/%d/%y %H:%M:%S.%f",  # '10/25/06 14:30:59.000200'
    "%m/%d/%y %H:%M",  # '10/25/06 14:30'
]
```

在日期时间字段上输入数据时可以接受的格式列表。格式会被依次尝试，使用第一个有效的格式。注意，这些格式字符串使用的是 Python 的 [datetime 模块语法](https://docs.python.org/3/library/datetime.html#strftime-strptime-behavior)，而不是 [`date`](../templates/builtins/index.md#std-templatefilter-date) 模板过滤器中的格式字符串。仅日期的格式不包含在内，因为日期时间字段最后会自动尝试 [`DATE_INPUT_FORMATS`](#std-setting-DATE_INPUT_FORMATS)。

受区域设置决定的格式优先级更高，会取而代之被应用。

另请参阅 [`DATE_INPUT_FORMATS`](#std-setting-DATE_INPUT_FORMATS) 和 [`TIME_INPUT_FORMATS`](#std-setting-TIME_INPUT_FORMATS)。

### `DEBUG`

默认值：`False`

一个布尔值，用于开启/关闭调试模式。

绝不要在 [`DEBUG`](#std-setting-DEBUG) 开启的情况下把站点部署到生产环境。

调试模式的主要功能之一是显示详细的错误页面。如果 [`DEBUG`](#std-setting-DEBUG) 为 `True` 时你的应用抛出异常，Django 会显示详细的回溯信息，其中包含大量关于你环境的元数据，例如所有当前已定义的 Django 配置（来自 `settings.py`）。

作为一项安全措施，Django *不会*包含可能敏感的配置，例如 [`SECRET_KEY`](#std-setting-SECRET_KEY)。具体来说，它会排除任何名称中包含下列任意字符串的配置：

- `'API'`
- `'KEY'`
- `'PASS'`
- `'SECRET'`
- `'SIGNATURE'`
- `'TOKEN'`

注意，这些是*部分*匹配。`'PASS'` 也会匹配 PASSWORD，正如 `'TOKEN'` 也会匹配 TOKENIZED 等等。

尽管如此，请注意你的调试输出中总会有一些不适合公开的内容。文件路径、配置选项之类都会给攻击者提供关于你服务器的额外信息。

同样重要的是要记住，在 [`DEBUG`](#std-setting-DEBUG) 开启运行时，Django 会记住它执行的每一条 SQL 查询。这在调试时很有用，但在生产服务器上会迅速消耗内存。

最后，如果 [`DEBUG`](#std-setting-DEBUG) 为 `False`，你还需要正确设置 [`ALLOWED_HOSTS`](#std-setting-ALLOWED_HOSTS) 配置。否则，所有请求都会返回 “Bad Request (400)”。

> **注意**
>
> 为方便起见，[`django-admin
> startproject`](../django-admin/index.md#django-admin-startproject) 创建的默认 `settings.py` 文件会设置 `DEBUG = True`。

### `DEBUG_PROPAGATE_EXCEPTIONS`

默认值：`False`

如果设置为 `True`，Django 对视图函数的异常处理（[`handler500`](../urls/index.md#django.conf.urls.handler500)，或当 [`DEBUG`](#std-setting-DEBUG) 为 `True` 时的调试视图）以及对 500 响应的日志记录（[django.request](../logging/index.md#django-request-logger)）会被跳过，异常会向上传播。

这对某些测试设置可能有用。不应在正式站点上使用它，除非你想让 Web 服务器（而不是 Django）生成 “Internal Server Error” 响应。那种情况下，请确保你的服务器不会在响应中显示堆栈跟踪或其他敏感信息。

### `DECIMAL_SEPARATOR`

默认值：`'.'`（点）

格式化十进制数字时使用的默认十进制分隔符。

注意，受区域设置决定的格式优先级更高，会取而代之被应用。

另请参阅 [`NUMBER_GROUPING`](#std-setting-NUMBER_GROUPING)、[`THOUSAND_SEPARATOR`](#std-setting-THOUSAND_SEPARATOR) 和 [`USE_THOUSAND_SEPARATOR`](#std-setting-USE_THOUSAND_SEPARATOR)。

### `DEFAULT_AUTO_FIELD`

默认值：`'`[`django.db.models.BigAutoField`](../models/fields/index.md#django.db.models.BigAutoField)`'`

对于没有带 [`primary_key=True`](../models/fields/index.md#django.db.models.Field.primary_key) 字段的模型，默认使用的主键字段类型。

Django 6.0 中的变更：

在旧版本中，默认值为 [`django.db.models.AutoField`](../models/fields/index.md#django.db.models.AutoField)。

> **迁移自动创建的中间表**
>
> 为多对多关系创建新的自动创建中间表时，会遵循 `DEFAULT_AUTO_FIELD` 的值。
>
> 遗憾的是，迁移框架目前无法更新已有自动创建中间表的主键。
>
> 这意味着，如果你切换了 `DEFAULT_AUTO_FIELD` 的值再生成迁移，相关模型的主键会被更新，中间表的外键也会被更新，但自动创建中间表的主键不会被迁移。
>
> 为解决这个问题，你应在迁移中添加 [`RunSQL`](../migration-operations/index.md#django.db.migrations.operations.RunSQL) 操作来执行所需的 `ALTER TABLE` 步骤。你可以通过 `sqlmigrate`、`dbshell` 或字段的 `remote_field.through._meta.db_table` 属性查看现有表名。
>
> 显式定义的中间表模型已由迁移系统处理。
>
> 允许对已有自动创建中间表的主键进行自动迁移这一功能[可能会在以后实现](https://code.djangoproject.com/ticket/32674)。

### `DEFAULT_CHARSET`

默认值：`'utf-8'`

当没有手动指定 MIME 类型时，所有 `HttpResponse` 对象默认使用的字符集。在构建 `Content-Type` 头部时使用。

### `DEFAULT_EXCEPTION_REPORTER`

默认值：`'`[`django.views.debug.ExceptionReporter`](../../howto/error-reporting/index.md#django.views.debug.ExceptionReporter)`'`

如果还没有为 [`HttpRequest`](../request-response/index.md#django.http.HttpRequest) 实例指定异常报告器，则默认使用该异常报告器类。参见[自定义错误报告](../../howto/error-reporting/index.md#custom-error-reports)。

### `DEFAULT_EXCEPTION_REPORTER_FILTER`

默认值：`'`[`django.views.debug.SafeExceptionReporterFilter`](../../howto/error-reporting/index.md#django.views.debug.SafeExceptionReporterFilter)`'`

如果还没有为 [`HttpRequest`](../request-response/index.md#django.http.HttpRequest) 实例指定异常报告器过滤器，则默认使用该异常报告器过滤器类。参见[过滤错误报告](../../howto/error-reporting/index.md#filtering-error-reports)。

### `DEFAULT_FROM_EMAIL`

默认值：`'webmaster@localhost'`

站点管理员自动往来邮件使用的默认电子邮件地址。此地址用于外发电子邮件的 `From:` 头部，可以采用所选电子邮件发送协议中有效的任何格式。

这不会影响发送给 [`ADMINS`](#std-setting-ADMINS) 和 [`MANAGERS`](#std-setting-MANAGERS) 的错误消息。那方面的内容请参阅 [`SERVER_EMAIL`](#std-setting-SERVER_EMAIL)。

要使用可变内容构建带显示名称的地址，请参阅[格式化电子邮件地址](../../topics/email/index.md#formatting-addresses)。

### `DEFAULT_INDEX_TABLESPACE`

默认值：`''`（空字符串）

对于没有指定表空间的字段，其索引默认使用的表空间（如果后端支持的话，参见[表空间](../../topics/db/tablespaces/index.md)）。

### `DEFAULT_TABLESPACE`

默认值：`''`（空字符串）

对于没有指定表空间的模型，默认使用的表空间（如果后端支持的话，参见[表空间](../../topics/db/tablespaces/index.md)）。

### `DISALLOWED_USER_AGENTS`

默认值：`[]`（空列表）

已编译的正则表达式对象列表，表示在整个系统中不允许访问任何页面的 User-Agent 字符串。可用于屏蔽机器人/爬虫。仅在安装了 `CommonMiddleware` 时使用（参见[中间件](../../topics/http/middleware/index.md)）。

### `EMAIL_BACKEND`

默认值：`'`[django.core.mail.backends.smtp.EmailBackend](../../topics/email/index.md#topic-email-smtp-backend)`'`

发送电子邮件时要使用的后端。可用后端的列表请参阅[电子邮件后端](../../topics/email/index.md#topic-email-backends)。

自 6.1 版起弃用：此配置已弃用，将在 Django 2028 中移除。它的替代项是 [`MAILERS`](#std-setting-MAILERS) 的 `"default"` 配置中的 [`BACKEND`](#std-setting-MAILERS-BACKEND)。参见[把电子邮件迁移到 mailers](../../howto/mailers-migration/index.md#migrating-to-mailers)。

### `EMAIL_FILE_PATH`

默认值：未定义

[文件电子邮件后端](../../topics/email/index.md#topic-email-file-backend)用来存放输出文件的目录。

自 6.1 版起弃用：此配置已弃用，将在 Django 2028 中移除。它的替代项是使用文件电子邮件后端的 [`MAILERS`](#std-setting-MAILERS) 定义中 [`OPTIONS`](#std-setting-MAILERS-OPTIONS) 下的 `"file_path"`。参见[把电子邮件迁移到 mailers](../../howto/mailers-migration/index.md#migrating-to-mailers)。

### `EMAIL_HOST`

默认值：`'localhost'`

发送电子邮件时要使用的主机。

另请参阅 [`EMAIL_PORT`](#std-setting-EMAIL_PORT)。

自 6.1 版起弃用：此配置已弃用，将在 Django 2028 中移除。它的替代项是使用 SMTP 电子邮件后端的 [`MAILERS`](#std-setting-MAILERS) 定义中 [`OPTIONS`](#std-setting-MAILERS-OPTIONS) 下的 `"host"`。参见[把电子邮件迁移到 mailers](../../howto/mailers-migration/index.md#migrating-to-mailers)。

### `EMAIL_HOST_PASSWORD`

默认值：`''`（空字符串）

对 [`EMAIL_HOST`](#std-setting-EMAIL_HOST) 中定义的 SMTP 服务器进行认证时使用的密码。此配置与 [`EMAIL_HOST_USER`](#std-setting-EMAIL_HOST_USER) 一起用于向 SMTP 服务器认证。如果这两个配置中有任何一个为空，Django 就不会尝试认证。

另请参阅 [`EMAIL_HOST_USER`](#std-setting-EMAIL_HOST_USER)。

自 6.1 版起弃用：此配置已弃用，将在 Django 2028 中移除。它的替代项是使用 SMTP 电子邮件后端的 [`MAILERS`](#std-setting-MAILERS) 定义中 [`OPTIONS`](#std-setting-MAILERS-OPTIONS) 下的 `"password"`。参见[把电子邮件迁移到 mailers](../../howto/mailers-migration/index.md#migrating-to-mailers)。

### `EMAIL_HOST_USER`

默认值：`''`（空字符串）

对 [`EMAIL_HOST`](#std-setting-EMAIL_HOST) 中定义的 SMTP 服务器使用的用户名。如果为空，Django 就不会尝试认证。

另请参阅 [`EMAIL_HOST_PASSWORD`](#std-setting-EMAIL_HOST_PASSWORD)。

自 6.1 版起弃用：此配置已弃用，将在 Django 2028 中移除。它的替代项是使用 SMTP 电子邮件后端的 [`MAILERS`](#std-setting-MAILERS) 定义中 [`OPTIONS`](#std-setting-MAILERS-OPTIONS) 下的 `"username"`。参见[把电子邮件迁移到 mailers](../../howto/mailers-migration/index.md#migrating-to-mailers)。

### `EMAIL_PORT`

默认值：`25`

对 [`EMAIL_HOST`](#std-setting-EMAIL_HOST) 中定义的 SMTP 服务器使用的端口。

自 6.1 版起弃用：此配置已弃用，将在 Django 2028 中移除。它的替代项是使用 SMTP 电子邮件后端的 [`MAILERS`](#std-setting-MAILERS) 定义中 [`OPTIONS`](#std-setting-MAILERS-OPTIONS) 下的 `"port"`。参见[把电子邮件迁移到 mailers](../../howto/mailers-migration/index.md#migrating-to-mailers)。

### `EMAIL_SUBJECT_PREFIX`

默认值：`'[Django] '`

通过 `django.core.mail.mail_admins` 或 `django.core.mail.mail_managers` 发送的电子邮件的主题行前缀。你大概会想保留末尾的空格。

### `EMAIL_USE_LOCALTIME`

默认值：`False`

电子邮件的 SMTP `Date` 头部是按本地时区（`True`）还是按 UTC（`False`）发送。

### `EMAIL_USE_TLS`

默认值：`False`

与 SMTP 服务器通信时是否使用 TLS（安全）连接。这用于显式 TLS 连接，通常使用 587 端口。如果你遇到连接挂起的问题，请参阅隐式 TLS 配置 [`EMAIL_USE_SSL`](#std-setting-EMAIL_USE_SSL)。

自 6.1 版起弃用：此配置已弃用，将在 Django 2028 中移除。它的替代项是使用 SMTP 电子邮件后端的 [`MAILERS`](#std-setting-MAILERS) 定义中 [`OPTIONS`](#std-setting-MAILERS-OPTIONS) 下的 `"use_tls"`。参见[把电子邮件迁移到 mailers](../../howto/mailers-migration/index.md#migrating-to-mailers)。

### `EMAIL_USE_SSL`

默认值：`False`

与 SMTP 服务器通信时是否使用隐式 TLS（安全）连接。在大多数电子邮件文档中，这种类型的 TLS 连接被称为 SSL。它通常使用 465 端口。如果你遇到问题，请参阅显式 TLS 配置 [`EMAIL_USE_TLS`](#std-setting-EMAIL_USE_TLS)。

注意 [`EMAIL_USE_TLS`](#std-setting-EMAIL_USE_TLS)/[`EMAIL_USE_SSL`](#std-setting-EMAIL_USE_SSL) 是互斥的，因此只应把其中一个配置设为 `True`。

自 6.1 版起弃用：此配置已弃用，将在 Django 2028 中移除。它的替代项是使用 SMTP 电子邮件后端的 [`MAILERS`](#std-setting-MAILERS) 定义中 [`OPTIONS`](#std-setting-MAILERS-OPTIONS) 下的 `"use_ssl"`。参见[把电子邮件迁移到 mailers](../../howto/mailers-migration/index.md#migrating-to-mailers)。

### `EMAIL_SSL_CERTFILE`

默认值：`None`

如果 [`EMAIL_USE_SSL`](#std-setting-EMAIL_USE_SSL) 或 [`EMAIL_USE_TLS`](#std-setting-EMAIL_USE_TLS) 为 `True`，并且与 SMTP 服务器的安全连接需要客户端认证，就用此配置指定 PEM 格式证书链文件的路径，它必须与 [`EMAIL_SSL_KEYFILE`](#std-setting-EMAIL_SSL_KEYFILE) 一起使用。

`EMAIL_SSL_CERTFILE` 不应与自签名的服务器证书或来自私有证书颁发机构（CA）的证书一起使用。这种情况下，服务器证书（或私有 CA 的根证书）应安装到系统的 CA 捆绑包中。这可以通过遵循针对平台的说明安装根 CA 证书来完成，或者使用 OpenSSL 的 `SSL_CERT_FILE` 或 `SSL_CERT_DIR` 环境变量指定自定义证书捆绑包（如果无法或不想修改系统捆绑包）。

对于更复杂的场景，可以子类化 [SMTP EmailBackend](../../topics/email/index.md#topic-email-smtp-backend)，用 [`ssl.SSLContext.load_verify_locations()`](https://docs.python.org/3/library/ssl.html#ssl.SSLContext.load_verify_locations) 向其 `ssl_context` 添加根证书。

自 6.1 版起弃用：此配置已弃用，将在 Django 2028 中移除。它的替代项是使用 SMTP 电子邮件后端的 [`MAILERS`](#std-setting-MAILERS) 定义中 [`OPTIONS`](#std-setting-MAILERS-OPTIONS) 下的 `"ssl_certfile"`。参见[把电子邮件迁移到 mailers](../../howto/mailers-migration/index.md#migrating-to-mailers)。

### `EMAIL_SSL_KEYFILE`

默认值：`None`

如果 [`EMAIL_USE_SSL`](#std-setting-EMAIL_USE_SSL) 或 [`EMAIL_USE_TLS`](#std-setting-EMAIL_USE_TLS) 为 `True`，你可以选择性地指定 PEM 格式私钥文件的路径，与 [`EMAIL_SSL_CERTFILE`](#std-setting-EMAIL_SSL_CERTFILE) 一起用于 SSL 连接的客户端认证。

注意，设置 [`EMAIL_SSL_CERTFILE`](#std-setting-EMAIL_SSL_CERTFILE) 和 [`EMAIL_SSL_KEYFILE`](#std-setting-EMAIL_SSL_KEYFILE) 不会带来任何证书检查。它们会被传给底层的 SSL 连接。关于证书链文件和私钥文件如何被处理的细节，请参阅 Python 的 [`ssl.SSLContext.wrap_socket()`](https://docs.python.org/3/library/ssl.html#ssl.SSLContext.wrap_socket) 函数文档。

自 6.1 版起弃用：此配置已弃用，将在 Django 2028 中移除。它的替代项是使用 SMTP 电子邮件后端的 [`MAILERS`](#std-setting-MAILERS) 定义中 [`OPTIONS`](#std-setting-MAILERS-OPTIONS) 下的 `"ssl_keyfile"`。参见[把电子邮件迁移到 mailers](../../howto/mailers-migration/index.md#migrating-to-mailers)。

### `EMAIL_TIMEOUT`

默认值：`None`

指定连接尝试等阻塞操作的超时时间（秒）。

自 6.1 版起弃用：此配置已弃用，将在 Django 2028 中移除。它的替代项是使用 SMTP 电子邮件后端的 [`MAILERS`](#std-setting-MAILERS) 定义中 [`OPTIONS`](#std-setting-MAILERS-OPTIONS) 下的 `"timeout"`。参见[把电子邮件迁移到 mailers](../../howto/mailers-migration/index.md#migrating-to-mailers)。

### `FILE_UPLOAD_HANDLERS`

默认值：

```python
[
    "django.core.files.uploadhandler.MemoryFileUploadHandler",
    "django.core.files.uploadhandler.TemporaryFileUploadHandler",
]
```

上传时要使用的处理器列表。更改此配置可以完全定制——甚至替换——Django 的上传流程。

细节请参阅[上传处理器](../../topics/http/file-uploads/index.md#file-upload-handlers)。

### `FILE_UPLOAD_MAX_MEMORY_SIZE`

默认值：`2621440`（即 2.5 MB）。

上传内容在被流式写入文件系统之前可以具有的最大大小（字节）。细节请参阅[上传处理器](../../topics/http/file-uploads/index.md#file-upload-handlers)。

另请参阅 [`DATA_UPLOAD_MAX_MEMORY_SIZE`](#std-setting-DATA_UPLOAD_MAX_MEMORY_SIZE)。

### `FILE_UPLOAD_DIRECTORY_PERMISSIONS`

默认值：`None`

上传文件过程中创建的目录要应用的数值模式。

此配置还决定在使用 [`collectstatic`](../contrib/staticfiles/index.md#django-admin-collectstatic) 管理命令时收集的静态目录的默认权限。关于如何覆盖它，请参阅 [`collectstatic`](../contrib/staticfiles/index.md#django-admin-collectstatic)。

此值的功能和注意事项与 [`FILE_UPLOAD_PERMISSIONS`](#std-setting-FILE_UPLOAD_PERMISSIONS) 配置一致。

### `FILE_UPLOAD_PERMISSIONS`

默认值：`0o644`

新上传文件要设置成的数值模式（即 `0o644`）。关于这些模式含义的更多信息，请参阅 [`os.chmod()`](https://docs.python.org/3/library/os.html#os.chmod) 的文档。

如果为 `None`，行为将取决于操作系统。在大多数平台上，临时文件的模式为 `0o600`，从内存保存的文件会使用系统的标准 umask 保存。

出于安全原因，这些权限不会应用于存储在 [`FILE_UPLOAD_TEMP_DIR`](#std-setting-FILE_UPLOAD_TEMP_DIR) 中的临时文件。

此配置还决定在使用 [`collectstatic`](../contrib/staticfiles/index.md#django-admin-collectstatic) 管理命令时收集的静态文件的默认权限。关于如何覆盖它，请参阅 [`collectstatic`](../contrib/staticfiles/index.md#django-admin-collectstatic)。

> **警告**
>
> **务必给模式加上** `0o` **前缀。**
>
> 如果你不熟悉文件模式，请注意 `0o` 前缀非常重要：它表示八进制数，而模式必须以这种方式指定。如果你尝试使用 `644`，会得到完全错误的行为。

> **数值优先于 umask**
>
> 当此配置具有数值（你自己设置的值，或默认值 `0o644`）时，将按原样使用该值，不会对其应用 umask。只有在此配置为 `None` 时才会应用 umask。

### `FILE_UPLOAD_TEMP_DIR`

默认值：`None`

上传文件期间临时存储数据（通常是大于 [`FILE_UPLOAD_MAX_MEMORY_SIZE`](#std-setting-FILE_UPLOAD_MAX_MEMORY_SIZE) 的文件）的目录。如果为 `None`，Django 会使用操作系统的标准临时目录。例如，在 *nix 风格的操作系统上这默认为 `/tmp`。

细节请参阅[上传处理器](../../topics/http/file-uploads/index.md#file-upload-handlers)。

### `FIRST_DAY_OF_WEEK`

默认值：`0`（星期日）

一个表示一周第一天的数字。这在显示日历时特别有用。此值仅在未使用格式国际化，或当前区域设置找不到格式时使用。

该值必须是 0 到 6 的整数，其中 0 表示星期日，1 表示星期一，依此类推。

### `FIXTURE_DIRS`

默认值：`[]`（空列表）

除每个应用程序的 `fixtures` 目录之外，还会按搜索顺序查找[夹具](../../topics/db/fixtures/index.md#fixtures-explanation)文件的目录列表。

注意，即使在 Windows 上，这些路径也应使用 Unix 风格的正斜杠。

参见[用夹具提供数据](../../howto/initial-data/index.md#initial-data-via-fixtures)和[加载夹具](../../topics/testing/tools/index.md#topics-testing-fixtures)。

### `FORCE_SCRIPT_NAME`

默认值：`None`

如果不为 `None`，它将作为任何 HTTP 请求中 `SCRIPT_NAME` 环境变量的值使用。此配置可用于覆盖服务器提供的 `SCRIPT_NAME` 值，该值可能是首选值的重写版本，也可能根本没有提供。当提供了 `FORCE_SCRIPT_NAME` 时，[`django.setup()`](../applications/index.md#django.setup) 也会用它在请求/响应周期之外（例如在管理命令和独立脚本中）设置 URL 解析器脚本前缀，以生成正确的 URL。

### `FORM_RENDERER`

默认值：`'`[`django.forms.renderers.DjangoTemplates`](../forms/renderers/index.md#django.forms.renderers.DjangoTemplates)`'`

渲染表单和表单部件的默认类。它必须实现[底层渲染 API](../forms/renderers/index.md#low-level-widget-render-api)。内置的表单渲染器有：

- `'`[`django.forms.renderers.DjangoTemplates`](../forms/renderers/index.md#django.forms.renderers.DjangoTemplates)`'`
- `'`[`django.forms.renderers.Jinja2`](../forms/renderers/index.md#django.forms.renderers.Jinja2)`'`
- `'`[`django.forms.renderers.TemplatesSetting`](../forms/renderers/index.md#django.forms.renderers.TemplatesSetting)`'`

注意，更改此配置会影响所有使用默认渲染器的表单，包括[管理站点](../contrib/admin/index.md)或第三方包中的表单。

### `FORMAT_MODULE_PATH`

默认值：`None`

指向某个 Python 包的完整 Python 路径，该包包含项目区域设置的自定义格式定义。如果不为 `None`，Django 会在以当前区域设置命名的目录下查找 `formats.py` 文件，并使用该文件中定义的格式。

包含格式定义的目录名预期采用[区域设置名称](../../topics/i18n/index.md#term-locale-name)记法，例如 `de`、`pt_BR`、`en_US` 等。

例如，如果 [`FORMAT_MODULE_PATH`](#std-setting-FORMAT_MODULE_PATH) 设置为 `mysite.formats`，当前语言为 `en`（英语），Django 会期望这样的目录树：

```text
mysite/
    formats/
        __init__.py
        en/
            __init__.py
            formats.py
```

你也可以把此配置设置为一个 Python 路径列表，例如：

```python
FORMAT_MODULE_PATH = [
    "mysite.formats",
    "some_app.formats",
]
```

当 Django 搜索某个特定格式时，它会遍历所有给定的 Python 路径，直到找到一个确实定义了该格式的模块。这意味着列表中越靠前的包中定义的格式，优先级高于越靠后的包中的相同格式。

可用的格式有：

- [`DATE_FORMAT`](#std-setting-DATE_FORMAT)
- [`DATE_INPUT_FORMATS`](#std-setting-DATE_INPUT_FORMATS)
- [`DATETIME_FORMAT`](#std-setting-DATETIME_FORMAT),
- [`DATETIME_INPUT_FORMATS`](#std-setting-DATETIME_INPUT_FORMATS)
- [`DECIMAL_SEPARATOR`](#std-setting-DECIMAL_SEPARATOR)
- [`FIRST_DAY_OF_WEEK`](#std-setting-FIRST_DAY_OF_WEEK)
- [`MONTH_DAY_FORMAT`](#std-setting-MONTH_DAY_FORMAT)
- [`NUMBER_GROUPING`](#std-setting-NUMBER_GROUPING)
- [`SHORT_DATE_FORMAT`](#std-setting-SHORT_DATE_FORMAT)
- [`SHORT_DATETIME_FORMAT`](#std-setting-SHORT_DATETIME_FORMAT)
- [`THOUSAND_SEPARATOR`](#std-setting-THOUSAND_SEPARATOR)
- [`TIME_FORMAT`](#std-setting-TIME_FORMAT)
- [`TIME_INPUT_FORMATS`](#std-setting-TIME_INPUT_FORMATS)
- [`YEAR_MONTH_FORMAT`](#std-setting-YEAR_MONTH_FORMAT)

### `IGNORABLE_404_URLS`

默认值：`[]`（空列表）

已编译的正则表达式对象列表，描述通过电子邮件报告 HTTP 404 错误时应忽略的 URL（参见[如何管理错误报告](../../howto/error-reporting/index.md)）。正则表达式会与请求的完整路径（由 [`get_full_path()`](../request-response/index.md#django.http.HttpRequest.get_full_path) 返回，包括任何查询字符串）进行匹配。如果你的站点不提供经常被请求的文件（例如 `favicon.ico` 或 `robots.txt`），就可以使用它。

仅在启用了 [`BrokenLinkEmailsMiddleware`](../middleware/index.md#django.middleware.common.BrokenLinkEmailsMiddleware) 时使用（参见[中间件](../../topics/http/middleware/index.md)）。

### `INSTALLED_APPS`

默认值：`[]`（空列表）

一个字符串列表，指明在此 Django 安装中启用的所有应用程序。每个字符串应是下列之一的点分 Python 路径：

- 应用程序配置类（首选），或
- 包含应用程序的包。

[了解更多关于应用程序配置的内容](../applications/index.md)。

> **使用应用程序注册表进行内省**
>
> 你的代码绝不应直接访问 [`INSTALLED_APPS`](#std-setting-INSTALLED_APPS)。请改用 [`django.apps.apps`](../applications/index.md#django.apps.apps)。

> **应用程序名称和标签在 [`INSTALLED_APPS`](#std-setting-INSTALLED_APPS) 中必须唯一**
>
> 应用程序[名称](../applications/index.md#django.apps.AppConfig.name)——指向应用程序包的点分 Python 路径——必须唯一。除非把代码复制到另一个名称下，否则无法把同一个应用程序包含两次。
>
> 应用程序[标签](../applications/index.md#django.apps.AppConfig.label)——默认是名称的最后一部分——也必须唯一。例如，你不能同时包含 `django.contrib.auth` 和 `myproject.auth`。不过，你可以用定义了不同 [`label`](../applications/index.md#django.apps.AppConfig.label) 的自定义配置重新给应用程序加标签。
>
> 无论 [`INSTALLED_APPS`](#std-setting-INSTALLED_APPS) 引用的是应用程序配置类还是应用程序包，这些规则都适用。

当多个应用程序提供同一资源（模板、静态文件、管理命令、翻译）的不同版本时，[`INSTALLED_APPS`](#std-setting-INSTALLED_APPS) 中列在前面的应用程序具有更高优先级。

### `INTERNAL_IPS`

默认值：`[]`（空列表）

一个以字符串表示的 IP 地址列表，这些地址：

- 允许 [`debug()`](../templates/api/index.md#django.template.context_processors.debug) 上下文处理器向模板上下文添加一些变量。
- 即使没有以员工用户身份登录，也可以使用 [admindocs 书签小工具](../contrib/admin/admindocs/index.md#admindocs-bookmarklets)。
- 在 [`AdminEmailHandler`](../logging/index.md#django.utils.log.AdminEmailHandler) 电子邮件中被标记为“内部”（相对于“外部”）。

### `LANGUAGE_CODE`

默认值：`'en-us'`

一个字符串，表示此安装的语言代码。它应采用标准的[语言 ID 格式](../../topics/i18n/index.md#term-language-code)。例如，美式英语是 `"en-us"`。另请参阅[语言标识符列表](http://www.i18nguy.com/unicode/language-identifiers.html)以及[国际化和本地化](../../topics/i18n/index.md)。

它有三个用途：

- 如果未使用区域设置中间件，它决定向所有用户提供哪种翻译。
- 如果区域设置中间件处于活动状态，它会在无法确定用户首选语言或网站不支持该语言时提供后备语言。当用户首选语言不存在针对某个字面量的翻译时，它也提供后备翻译。
- 如果通过 [`unlocalize`](../../topics/i18n/formatting/index.md#std-templatefilter-unlocalize) 过滤器或 [`{% localize off %}`](../../topics/i18n/formatting/index.md#std-templatetag-localize) 标签显式禁用了本地化，它提供后备的本地化格式，这些格式会被取而代之应用。细节请参阅[在模板中控制本地化](../../topics/i18n/formatting/index.md#topic-l10n-templates)。

更多细节请参阅[Django 如何发现语言偏好](../../topics/i18n/translation/index.md#how-django-discovers-language-preference)。

### `LANGUAGE_COOKIE_AGE`

默认值：`None`（在浏览器关闭时过期）

语言 cookie 的有效期，单位为秒。

### `LANGUAGE_COOKIE_DOMAIN`

默认值：`None`

语言 cookie 要使用的域。把它设置为诸如 `"example.com"` 的字符串可使用跨域 cookie，或使用 `None` 表示标准的域 cookie。

在生产站点上更新此配置时要小心。如果你更新此配置，在之前使用标准域 cookie 的站点上启用跨域 cookie，则带有旧域的现有用户 cookie 不会被更新。只要这些 cookie 仍然存在，站点用户就无法切换语言。执行切换的唯一安全可靠的做法，是永久更改语言 cookie 名称（通过 [`LANGUAGE_COOKIE_NAME`](#std-setting-LANGUAGE_COOKIE_NAME) 配置），并添加一个中间件，把值从旧 cookie 复制到新 cookie 中，然后删除旧 cookie。

### `LANGUAGE_COOKIE_HTTPONLY`

默认值：`False`

是否在语言 cookie 上使用 `HttpOnly` 标志。如果设置为 `True`，客户端 JavaScript 将无法访问语言 cookie。

关于 `HttpOnly` 的细节请参阅 [`SESSION_COOKIE_HTTPONLY`](#std-setting-SESSION_COOKIE_HTTPONLY)。

### `LANGUAGE_COOKIE_NAME`

默认值：`'django_language'`

语言 cookie 要使用的 cookie 名称。这可以是任何你想要的名称（只要与应用程序中的其他 cookie 名称不同）。参见[国际化和本地化](../../topics/i18n/index.md)。

### `LANGUAGE_COOKIE_PATH`

默认值：`'/'`

语言 cookie 上设置的路径。它应匹配你 Django 安装的 URL 路径，或者是该路径的父路径。

如果你在同一主机名下运行多个 Django 实例，这会很有用。它们可以使用不同的 cookie 路径，每个实例只会看到自己的语言 cookie。

在生产站点上更新此配置时要小心。如果你更新此配置，使用比之前更深的路径，则带有旧路径的现有用户 cookie 不会被更新。只要这些 cookie 仍然存在，站点用户就无法切换语言。执行切换的唯一安全可靠的做法，是永久更改语言 cookie 名称（通过 [`LANGUAGE_COOKIE_NAME`](#std-setting-LANGUAGE_COOKIE_NAME) 配置），并添加一个中间件，把值从旧 cookie 复制到新 cookie 中，然后删除原来那个。

### `LANGUAGE_COOKIE_SAMESITE`

默认值：`None`

语言 cookie 上 [SameSite](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Set-Cookie#samesitesamesite-value) 标志的值。此标志可防止 cookie 在跨站请求中被发送。

关于 `SameSite` 的细节请参阅 [`SESSION_COOKIE_SAMESITE`](#std-setting-SESSION_COOKIE_SAMESITE)。

### `LANGUAGE_COOKIE_SECURE`

默认值：`False`

是否为语言 cookie 使用安全 cookie。如果设置为 `True`，该 cookie 会被标记为“secure”，这意味着浏览器可以确保只在 HTTPS 连接下发送该 cookie。

### `LANGUAGES`

默认值：所有可用语言的列表。这个列表在不断增长，在这里复制一份必然会很快过时。你可以查看 [django/conf/global_settings.py](https://github.com/django/django/blob/main/django/conf/global_settings.py) 来了解当前已翻译语言的列表。

该列表是一个 2 元组列表，格式为（[语言代码](../../topics/i18n/index.md#term-language-code)，`语言名称`）——例如 `('ja', 'Japanese')`。它指定哪些语言可供语言选择使用。参见[国际化和本地化](../../topics/i18n/index.md)。

一般来说，默认值就足够了。只有当你想把语言选择限制为 Django 提供的语言的一个子集时，才需要设置此配置。

如果你定义了自定义的 [`LANGUAGES`](#std-setting-LANGUAGES) 配置，可以用 [`gettext_lazy()`](../utils/index.md#django.utils.translation.gettext_lazy) 函数把语言名称标记为翻译字符串。

下面是一个示例配置文件：

```python
from django.utils.translation import gettext_lazy as _

LANGUAGES = [
    ("de", _("German")),
    ("en", _("English")),
]
```

### `LANGUAGES_BIDI`

默认值：所有从右到左书写的语言代码的列表。你可以查看 [django/conf/global_settings.py](https://github.com/django/django/blob/main/django/conf/global_settings.py) 来了解这些语言的当前列表。

该列表包含从右到左书写的语言的[语言代码](../../topics/i18n/index.md#term-language-code)。

一般来说，默认值就足够了。只有当你想把语言选择限制为 Django 提供的语言的一个子集时，才需要设置此配置。如果你定义了自定义的 [`LANGUAGES`](#std-setting-LANGUAGES) 配置，双向语言的列表可能包含在给定站点上未启用的语言代码。

### `LOCALE_PATHS`

默认值：`[]`（空列表）

Django 查找翻译文件的目录列表。参见[Django 如何发现翻译](../../topics/i18n/translation/index.md#how-django-discovers-translations)。

示例：

```python
LOCALE_PATHS = [
    "/home/www/project/common_files/locale",
    "/var/local/translations/locale",
]
```

Django 会在这些路径中的每一个里面查找包含实际翻译文件的 `<locale_code>/LC_MESSAGES` 目录。

### `LOGGING`

默认值：一个日志配置字典。

一个包含配置信息的数据结构。当它非空时，该数据结构的内容会作为参数传给 [`LOGGING_CONFIG`](#std-setting-LOGGING_CONFIG) 中描述的配置方法。

除其他内容外，默认日志配置会在 [`DEBUG`](#std-setting-DEBUG) 为 `False` 时把 HTTP 500 服务器错误传给一个电子邮件日志处理器。另请参阅[配置日志](../../topics/logging/index.md#configuring-logging)。

你可以查看 [django/utils/log.py](https://github.com/django/django/blob/main/django/utils/log.py) 来了解默认的日志配置。

### `LOGGING_CONFIG`

默认值：`'logging.config.dictConfig'`

一个可调用对象的路径，该对象用于配置 Django 项目中的日志。默认指向 Python 的 [dictConfig](https://docs.python.org/3/library/logging.config.html#logging-config-dictschema) 配置方法的一个实例。

如果你把 [`LOGGING_CONFIG`](#std-setting-LOGGING_CONFIG) 设置为 `None`，日志配置过程将被跳过。

### `MAILERS`

Django 6.1 新增。

默认值：未定义

一个字典，包含 Django 要使用的所有电子邮件后端的配置。它是一个嵌套字典，把后端别名映射到包含各 mailer 后端导入路径和配置选项的字典。

示例：

```python
MAILERS = {
    "default": {
        "BACKEND": "django.core.mail.backends.smtp.EmailBackend",
        "OPTIONS": {
            "host": "smtp.example.net",
        },
    },
    "newsletters": {
        "BACKEND": "django.core.mail.backends.smtp.EmailBackend",
        "OPTIONS": {
            "host": "smtp.bulk-email-service.example.com",
            "username": os.environ["BULK_EMAIL_SERVICE_ACCOUNT_ID"],
            "password": os.environ["BULK_EMAIL_SERVICE_API_KEY"],
            "use_tls": True,
        },
    },
}
```

如果你打算通过 Django 发送电子邮件，建议至少配置一个 `"default"` mailer。也可以指定任意数量的其他 mailer。根据所使用后端的不同，可能需要其他选项。

把 `MAILERS` 设置为空字典（`{}`）会禁用电子邮件发送，任何发送邮件的尝试都会抛出 `MailerDoesNotExist`。

更多信息请参阅[配置电子邮件](../../topics/email/index.md#topic-email-configuration)。

自 6.1 版起弃用：在 Django 2028 中，默认值将从“未定义”改为 `{}`。在此之前，如果项目的配置中没有定义 `MAILERS`，Django 会使用 [`EMAIL_BACKEND`](#std-setting-EMAIL_BACKEND) 配置创建一个 `"default"` mailer。项目可以随时通过在配置中添加 `MAILERS` 并移除 `EMAIL_BACKEND` 来选择使用 Django 2028 的行为。参见[迁移配置](../../howto/mailers-migration/index.md#migrating-to-mailers-settings)。

#### `BACKEND`

默认值：`"django.core.mail.backends.smtp.EmailBackend"`

电子邮件后端类的 Python 导入路径。如果省略 `"BACKEND"`，就会使用 Django 的 [SMTP 后端](../../topics/email/index.md#topic-email-smtp-backend)。

Django 内置后端的列表以及社区维护选项的指引，请参阅[电子邮件后端](../../topics/email/index.md#topic-email-backends)。

#### `OPTIONS`

默认值：`{}`

传给电子邮件后端的配置参数。可用和必需的选项因后端而异。

### `MANAGERS`

默认值：`[]`（空列表）

一个格式与 [`ADMINS`](#std-setting-ADMINS) 相同的列表，指定在启用 [`BrokenLinkEmailsMiddleware`](../middleware/index.md#django.middleware.common.BrokenLinkEmailsMiddleware) 时谁应收到死链通知。

Django 6.0 中的变更：

在旧版本中，要求提供一个 (name, address) 元组列表。

### `MEDIA_ROOT`

默认值：`''`（空字符串）

用于存放[用户上传文件](../../topics/files/index.md)的目录的绝对文件系统路径。

示例：`"/var/www/example.com/media/"`

另请参阅 [`MEDIA_URL`](#std-setting-MEDIA_URL)。

> **警告**
>
> [`MEDIA_ROOT`](#std-setting-MEDIA_ROOT) 和 [`STATIC_ROOT`](#std-setting-STATIC_ROOT) 必须具有不同的值。在引入 [`STATIC_ROOT`](#std-setting-STATIC_ROOT) 之前，人们常常依赖或退回到 [`MEDIA_ROOT`](#std-setting-MEDIA_ROOT) 来同时提供静态文件；但由于这可能带来严重的安全影响，现在有校验检查来防止这种情况。

### `MEDIA_URL`

默认值：`''`（空字符串）

用于处理由 [`MEDIA_ROOT`](#std-setting-MEDIA_ROOT) 提供的媒体文件的 URL，用于[管理已存储的文件](../../topics/files/index.md)。如果设置为非空值，它必须以斜杠结尾。你需要在开发和生产环境中都[配置这些文件的提供方式](../../howto/static-files/index.md#serving-uploaded-files-in-development)。

如果你想在模板中使用 `{{ MEDIA_URL }}`，请在 [`TEMPLATES`](#std-setting-TEMPLATES) 的 `'context_processors'` 选项中添加 `'django.template.context_processors.media'`。

示例：`"https://media.example.com/"`

> **警告**
>
> 如果你接受来自不受信任用户的上传内容，会存在安全风险！缓解措施的细节请参阅安全指南中关于[用户上传内容](../../topics/security/index.md#user-uploaded-content-security)的主题。

> **警告**
>
> [`MEDIA_URL`](#std-setting-MEDIA_URL) 和 [`STATIC_URL`](#std-setting-STATIC_URL) 必须具有不同的值。更多细节请参阅 [`MEDIA_ROOT`](#std-setting-MEDIA_ROOT)。

> **注意**
>
> 如果 [`MEDIA_URL`](#std-setting-MEDIA_URL) 是相对路径，那么它会被加上服务器提供的 `SCRIPT_NAME` 值作为前缀（若未设置则为 `/`）。这样可以更容易地在子路径中提供 Django 应用，而无需在配置中添加额外设置。

### `MIDDLEWARE`

默认值：`None`

要使用的中间件列表。参见[中间件](../../topics/http/middleware/index.md)。

### `MIGRATION_MODULES`

默认值：`{}`（空字典）

一个字典，按应用指定可以在哪个包中找到迁移模块。此配置的默认值是空字典，但迁移模块的默认包名为 `migrations`。

示例：

```python
{"blog": "blog.db_migrations"}
```

在这种情况下，与 `blog` 应用相关的迁移将包含在 `blog.db_migrations` 包中。

如果你提供了 `app_label` 参数，[`makemigrations`](../django-admin/index.md#django-admin-makemigrations) 会在包还不存在时自动创建它。

当你为某个应用提供 `None` 作为值时，Django 会认为该应用没有迁移，无论是否存在 `migrations` 子模块。例如，这可以用于测试配置文件，在测试时跳过迁移（仍会为该应用的模型创建表）。要在测试期间禁用所有应用的迁移，你可以改为把 [`MIGRATE`](#std-setting-TEST_MIGRATE) 设置为 `False`。如果你在通用项目配置中使用了 `MIGRATION_MODULES`，记得使用 [`migrate --run-syncdb`](../django-admin/index.md#cmdoption-migrate-run-syncdb) 选项，如果你想为该应用创建表。

### `MONTH_DAY_FORMAT`

默认值：`'F j'`

在 Django 管理后台的更改列表页面上——也可能被系统的其他部分使用——仅显示月和日时，日期字段默认使用的格式。

例如，当 Django 管理后台的更改列表页面按日期下钻进行过滤时，某一天的表头会显示日和月。不同区域设置有不同的格式。例如，美式英语会写成 “January 1”，而西班牙语可能会写成 “1 Enero”。

注意，相应的受区域设置决定的格式优先级更高，会取而代之被应用。

参见[允许的日期格式字符串](../templates/builtins/index.md#std-templatefilter-date)。另请参阅 [`DATE_FORMAT`](#std-setting-DATE_FORMAT)、[`DATETIME_FORMAT`](#std-setting-DATETIME_FORMAT)、[`TIME_FORMAT`](#std-setting-TIME_FORMAT) 和 [`YEAR_MONTH_FORMAT`](#std-setting-YEAR_MONTH_FORMAT)。

### `NUMBER_GROUPING`

默认值：`0`

数字整数部分分组的位数。

常见的用法是显示千位分隔符。如果此配置为 `0`，就不会对数字应用任何分组。如果此配置大于 `0`，则在各分组之间使用 [`THOUSAND_SEPARATOR`](#std-setting-THOUSAND_SEPARATOR) 作为分隔符。

某些区域设置使用非均匀的数字分组，例如 `en_IN` 中的 `10,00,00,000`。对于这种情况，你可以提供一个序列，给出要应用的数字分组大小。第一个数字定义小数点分隔符之前那一组的大小，后面的每个数字定义它前面各组的大小。如果序列以 `-1` 结束，则不再进行进一步分组。如果序列以 `0` 结束，则数字的剩余部分使用最后那个分组大小。

`en_IN` 的示例元组：

```python
NUMBER_GROUPING = (3, 2, 0)
```

注意，受区域设置决定的格式优先级更高，会取而代之被应用。

另请参阅 [`DECIMAL_SEPARATOR`](#std-setting-DECIMAL_SEPARATOR)、[`THOUSAND_SEPARATOR`](#std-setting-THOUSAND_SEPARATOR) 和 [`USE_THOUSAND_SEPARATOR`](#std-setting-USE_THOUSAND_SEPARATOR)。

### `PREPEND_WWW`

默认值：`False`

是否给没有 “www.” 子域的 URL 加上该子域。仅在安装了 [`CommonMiddleware`](../middleware/index.md#django.middleware.common.CommonMiddleware) 时使用（参见[中间件](../../topics/http/middleware/index.md)）。另请参阅 [`APPEND_SLASH`](#std-setting-APPEND_SLASH)。

### `ROOT_URLCONF`

默认值：未定义

一个字符串，表示指向你根 URLconf 的完整 Python 导入路径，例如 `"mydjangoapps.urls"`。可以通过在传入的 `HttpRequest` 对象上设置 `urlconf` 属性，按请求进行覆盖。细节请参阅[Django 如何处理请求](../../topics/http/urls/index.md#how-django-processes-a-request)。

### `SECRET_KEY`

默认值：`''`（空字符串）

特定 Django 安装的密钥。它用于提供[加密签名](../../topics/signing/index.md)，应设置为一个唯一、不可预测的值。

[`django-admin startproject`](../django-admin/index.md#django-admin-startproject) 会自动为每个新项目添加一个随机生成的 `SECRET_KEY`。

使用该密钥时不应假定它是文本或字节。每次使用都应通过 [`force_str()`](../utils/index.md#django.utils.encoding.force_str) 或 [`force_bytes()`](../utils/index.md#django.utils.encoding.force_bytes) 把它转换为所需的类型。

如果没有设置 [`SECRET_KEY`](#std-setting-SECRET_KEY)，Django 将拒绝启动。

> **警告**
>
> **请对此值保密。**
>
> 用已知的 [`SECRET_KEY`](#std-setting-SECRET_KEY) 运行 Django 会破坏 Django 的许多安全保护，并可能导致权限提升和远程代码执行漏洞。

该密钥用于：

- 所有[会话](../../topics/http/sessions/index.md)，如果你使用的会话后端不是 `django.contrib.sessions.backends.cache`，或使用了默认的 [`get_session_auth_hash()`](../../topics/auth/customizing/index.md#django.contrib.auth.models.AbstractBaseUser.get_session_auth_hash)。
- 所有[消息](../contrib/messages/index.md)，如果你使用 [`CookieStorage`](../contrib/messages/index.md#django.contrib.messages.storage.cookie.CookieStorage) 或 [`FallbackStorage`](../contrib/messages/index.md#django.contrib.messages.storage.fallback.FallbackStorage)。
- 所有 [`PasswordResetView`](../../topics/auth/default/index.md#django.contrib.auth.views.PasswordResetView) 令牌。
- 任何[加密签名](../../topics/signing/index.md)的使用，除非提供了不同的密钥。

当某个密钥不再被设置为 [`SECRET_KEY`](#std-setting-SECRET_KEY)，也不再包含在 [`SECRET_KEY_FALLBACKS`](#std-setting-SECRET_KEY_FALLBACKS) 中时，上述所有内容都会失效。轮换密钥时，你应把旧密钥临时移到 [`SECRET_KEY_FALLBACKS`](#std-setting-SECRET_KEY_FALLBACKS) 中。密钥不用于用户的密码，密钥轮换不会影响它们。

> **注意**
>
> 为方便起见，[`django-admin
> startproject`](../django-admin/index.md#django-admin-startproject) 创建的默认 `settings.py` 文件会创建一个唯一的 `SECRET_KEY`。

### `SECRET_KEY_FALLBACKS`

默认值：`[]`

特定 Django 安装的后备密钥列表。它们用于支持 `SECRET_KEY` 的轮换。

为了轮换密钥，请设置一个新的 `SECRET_KEY` 并把之前的值移到 `SECRET_KEY_FALLBACKS` 的开头。然后，当你准备好让使用它们的会话、password 重置令牌等失效时，从 `SECRET_KEY_FALLBACKS` 的末尾移除旧值。

> **注意**
>
> 签名操作的计算开销较大。在 `SECRET_KEY_FALLBACKS` 中保留多个旧密钥值，会给所有不与更早密钥匹配的检查增加额外开销。
>
> 因此，应在适当的时期后移除后备值，以便进行密钥轮换。

使用密钥值时不应对假定它们是文本或字节。每次使用都应通过 [`force_str()`](../utils/index.md#django.utils.encoding.force_str) 或 [`force_bytes()`](../utils/index.md#django.utils.encoding.force_bytes) 把它转换为所需的类型。

### `SECURE_CONTENT_TYPE_NOSNIFF`

默认值：`True`

如果为 `True`，[`SecurityMiddleware`](../middleware/index.md#django.middleware.security.SecurityMiddleware) 会在所有尚未具有该头部的响应上设置 [X-Content-Type-Options: nosniff](../middleware/index.md#x-content-type-options) 头部。

### `SECURE_CROSS_ORIGIN_OPENER_POLICY`

默认值：`'same-origin'`

除非设置为 `None`，否则 [`SecurityMiddleware`](../middleware/index.md#django.middleware.security.SecurityMiddleware) 会在所有尚未具有该头部的响应上把 [Cross-Origin Opener Policy](../middleware/index.md#cross-origin-opener-policy) 头部设置为所提供的值。

### `SECURE_CSP`

Django 6.0 新增。

默认值：`{}`

此配置定义 [`ContentSecurityPolicyMiddleware`](../middleware/index.md#django.middleware.csp.ContentSecurityPolicyMiddleware) 使用的指令，该中间件会生成并向所有尚未包含该头部的响应添加 [Content-Security-Policy](../csp/index.md#csp-overview)（CSP）头部。

`Content-Security-Policy` 头部指示浏览器限制页面允许加载哪些资源。配置得当的 CSP 可以阻止违反既定规则的内容，通过明确声明脚本、样式、图片、字体等内容受信任的来源，帮助防止跨站脚本（XSS）和其他内容注入攻击。

此配置必须是指令名称到其值的映射（通常是字典）。每个键应是有效的 CSP 指令，例如 `default-src` 或 `script-src`。对应的值可以是该指令允许的来源表达式或 URL 的列表、元组或集合。如果使用集合，它会自动排序，以确保生成的头部输出一致。

下面的示例使用 [CSP 常量](../csp/index.md#csp-constants)中定义的常量，说明预期的结构：

```python
from django.utils.csp import CSP

SECURE_CSP = {
    "default-src": [CSP.SELF],
    "img-src": ["data:", CSP.SELF, "https://images.example.com"],
    "frame-src": [CSP.NONE],
}
```

> **指令校验**
>
> Django 的 CSP 中间件会根据你的配置帮助构造并发送合适的头部，但它**不会校验**指令和值是否符合 CSP 规范。确保配置在语法和语义上正确是你的责任。开发期间请使用浏览器开发者工具或外部 CSP 校验器。
>
> 可用指令及其值的列表请参阅 [MDN 关于 CSP 指令的文档](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Security-Policy#directives)。

### `SECURE_CSP_REPORT_ONLY`

Django 6.0 新增。

默认值：`{}`

此配置与 [`SECURE_CSP`](#std-setting-SECURE_CSP) 类似，但它不强制执行该策略，而是指示 [`ContentSecurityPolicyMiddleware`](../middleware/index.md#django.middleware.csp.ContentSecurityPolicyMiddleware) 向响应应用 `Content-Security-Policy-Report-Only` 头部，这允许浏览器在不阻止内容的情况下监控并报告违反策略的情况。这在强制执行之前测试和改进策略时很有用。

大多数浏览器会把 CSP 违规记录到开发者控制台，并可以选择把它们发送到报告端点。要收集这些报告，必须定义 `report-uri` 指令（细节请参阅[策略违规报告](../csp/index.md#csp-reports)）。

正如 [MDN 关于 Content-Security-Policy-Report-Only 的文档](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Security-Policy-Report-Only)所指出的，必须指定 `report-uri` 指令才会发送报告；否则该头部除了向浏览器开发者工具控制台记录之外，没有任何报告效果。

沿用 [`SECURE_CSP`](#std-setting-SECURE_CSP) 配置中的示例：

```python
from django.utils.csp import CSP

SECURE_CSP_REPORT_ONLY = {
    "default-src": [CSP.SELF],
    "img-src": ["data:", CSP.SELF, "https://images.example.com"],
    "frame-src": [CSP.NONE],
    "report-uri": "/my-site/csp/reports/",
}
```

### `SECURE_HSTS_INCLUDE_SUBDOMAINS`

默认值：`False`

如果为 `True`，[`SecurityMiddleware`](../middleware/index.md#django.middleware.security.SecurityMiddleware) 会向 [HTTP 严格传输安全](../middleware/index.md#http-strict-transport-security)头部添加 `includeSubDomains` 指令。除非 [`SECURE_HSTS_SECONDS`](#std-setting-SECURE_HSTS_SECONDS) 设置为非零值，否则它没有效果。

> **警告**
>
> 设置不当可能会（对 [`SECURE_HSTS_SECONDS`](#std-setting-SECURE_HSTS_SECONDS) 的值而言）不可逆地破坏你的站点。请先阅读 [HTTP 严格传输安全](../middleware/index.md#http-strict-transport-security)文档。

### `SECURE_HSTS_PRELOAD`

默认值：`False`

如果为 `True`，[`SecurityMiddleware`](../middleware/index.md#django.middleware.security.SecurityMiddleware) 会向 [HTTP 严格传输安全](../middleware/index.md#http-strict-transport-security)头部添加 `preload` 指令。除非 [`SECURE_HSTS_SECONDS`](#std-setting-SECURE_HSTS_SECONDS) 设置为非零值，否则它没有效果。

### `SECURE_HSTS_SECONDS`

默认值：`0`

如果设置为非零整数，[`SecurityMiddleware`](../middleware/index.md#django.middleware.security.SecurityMiddleware) 会在所有尚未具有该头部的响应上设置 [HTTP 严格传输安全](../middleware/index.md#http-strict-transport-security)头部。

> **警告**
>
> 设置不当可能会（在一段时间内）不可逆地破坏你的站点。请先阅读 [HTTP 严格传输安全](../middleware/index.md#http-strict-transport-security)文档。

### `SECURE_PROXY_SSL_HEADER`

默认值：`None`

一个元组，表示一个表明请求是安全的 HTTP 头部/值组合。它控制请求对象的 `is_secure()` 方法的行为。

默认情况下，`is_secure()` 通过确认请求的 URL 使用 `https://` 来判断请求是否安全。此方法对 Django 的 CSRF 保护很重要，你自己的代码或第三方应用也可能使用它。

不过，如果你的 Django 应用位于代理之后，代理可能会“吞掉”原始请求是否使用 HTTPS 的信息。如果代理与 Django 之间是非 HTTPS 连接，那么 `is_secure()` 将始终返回 `False`——即使请求是由最终用户通过 HTTPS 发出的。相反，如果代理与 Django 之间是 HTTPS 连接，那么 `is_secure()` 将始终返回 `True`——即使请求最初是通过 HTTP 发出的。

在这种情况下，请配置代理，让它设置一个自定义 HTTP 头部来告诉 Django 请求是否通过 HTTPS 传入，并设置 `SECURE_PROXY_SSL_HEADER`，以便 Django 知道要查找哪个头部。

设置一个包含两个元素的元组——要查找的头部名称和所需的值。例如：

```python
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
```

这告诉 Django 信任来自我们代理的 `X-Forwarded-Proto` 头部，并在下列情况下保证请求是安全的（即它最初是通过 HTTPS 传入的）：

- 头部值为 `'https'`，或
- 在协议以逗号分隔的列表（例如 `'https,http,http'`）的情况下，其最初的、最左边的值为 `'https'`。

*只有*在你控制代理，或另有保证代理会适当地设置/剥离此头部时，才应设置此配置。

注意，头部需采用 `request.META` 所使用的格式——全部大写，且很可能以 `HTTP_` 开头。（请记住，Django 在让头部可用于 `request.META` 之前，会自动在 x-header 名称开头添加 `'HTTP_'`。）

> **警告**
>
> **修改此配置可能会危及站点的安全。更改前请确保你完全了解自己的设置。**
>
> 在设置此项之前（假设使用上面示例中的值），请确保以下**全部**条件都成立：
>
> - 你的 Django 应用位于代理之后。
> - 你的代理会从所有传入请求中剥离 `X-Forwarded-Proto` 头部，即使它包含以逗号分隔的协议列表。换言之，如果最终用户在请求中包含该头部，代理会丢弃它。
> - 你的代理会设置 `X-Forwarded-Proto` 头部并发送给 Django，但仅针对最初通过 HTTPS 传入的请求。
>
> 如果上述任何一条不成立，你应让此配置保持为 `None`，并另寻确定 HTTPS 的方式，也许是通过自定义中间件。

### `SECURE_REDIRECT_EXEMPT`

默认值：`[]`（空列表）

如果某个 URL 路径匹配此列表中的正则表达式，该请求就不会被重定向到 HTTPS。[`SecurityMiddleware`](../middleware/index.md#django.middleware.security.SecurityMiddleware) 会从 URL 路径中去掉开头的斜杠，因此模式中不应包含它们，例如 `SECURE_REDIRECT_EXEMPT = [r'^no-ssl/$', …]`。如果 [`SECURE_SSL_REDIRECT`](#std-setting-SECURE_SSL_REDIRECT) 为 `False`，此配置没有效果。

### `SECURE_REFERRER_POLICY`

默认值：`'same-origin'`

如果进行了配置，[`SecurityMiddleware`](../middleware/index.md#django.middleware.security.SecurityMiddleware) 会在所有尚未具有该头部的响应上把 [Referrer Policy](../middleware/index.md#referrer-policy) 头部设置为所提供的值。

### `SECURE_SSL_HOST`

默认值：`None`

如果是一个字符串（例如 `secure.example.com`），所有 SSL 重定向都会指向该主机，而不是最初请求的主机（例如 `www.example.com`）。如果 [`SECURE_SSL_REDIRECT`](#std-setting-SECURE_SSL_REDIRECT) 为 `False`，此配置没有效果。

### `SECURE_SSL_REDIRECT`

默认值：`False`

如果为 `True`，[`SecurityMiddleware`](../middleware/index.md#django.middleware.security.SecurityMiddleware) 会[重定向](../middleware/index.md#ssl-redirect)所有非 HTTPS 请求到 HTTPS（匹配 [`SECURE_REDIRECT_EXEMPT`](#std-setting-SECURE_REDIRECT_EXEMPT) 中所列正则表达式的 URL 除外）。

> **注意**
>
> 如果把此项改为 `True` 后导致无限重定向，那很可能意味着你的站点运行在代理之后，且无法分辨哪些请求是安全的、哪些不是。你的代理大概会设置一个头部来表明安全请求；你可以查清那个头部是什么并相应地配置 [`SECURE_PROXY_SSL_HEADER`](#std-setting-SECURE_PROXY_SSL_HEADER) 配置来解决问题。

### `SERIALIZATION_MODULES`

默认值：未定义

一个字典，包含序列化器定义所需的模块（以字符串提供），以该序列化类型的字符串标识符为键。例如，要定义 YAML 序列化器，可使用：

```python
SERIALIZATION_MODULES = {"yaml": "path.to.yaml_serializer"}
```

### `SERVER_EMAIL`

默认值：`'root@localhost'`

错误消息（例如发送给 [`ADMINS`](#std-setting-ADMINS) 和 [`MANAGERS`](#std-setting-MANAGERS) 的那些）所使用的电子邮件地址。此地址用于 `From:` 头部，可以采用所选电子邮件发送协议中有效的任何格式。

要使用可变内容构建带显示名称的地址，请参阅[格式化电子邮件地址](../../topics/email/index.md#formatting-addresses)。

> **为什么我的电子邮件是从另一个地址发送的？**
>
> 此地址仅用于错误消息。它*不是*通过 [`send_mail()`](../../topics/email/index.md#django.core.mail.send_mail) 发送的常规电子邮件的来源地址；后者请参阅 [`DEFAULT_FROM_EMAIL`](#std-setting-DEFAULT_FROM_EMAIL)。

### `SHORT_DATE_FORMAT`

默认值：`'m/d/Y'`（例如 `12/31/2003`）

一种可用的格式，可用于在模板上显示日期字段。注意，相应的受区域设置决定的格式优先级更高，会取而代之被应用。参见[允许的日期格式字符串](../templates/builtins/index.md#std-templatefilter-date)。

另请参阅 [`DATE_FORMAT`](#std-setting-DATE_FORMAT) 和 [`SHORT_DATETIME_FORMAT`](#std-setting-SHORT_DATETIME_FORMAT)。

### `SHORT_DATETIME_FORMAT`

默认值：`'m/d/Y P'`（例如 `12/31/2003 4 p.m.`）

一种可用的格式，可用于在模板上显示日期时间字段。注意，相应的受区域设置决定的格式优先级更高，会取而代之被应用。参见[允许的日期格式字符串](../templates/builtins/index.md#std-templatefilter-date)。

另请参阅 [`DATE_FORMAT`](#std-setting-DATE_FORMAT) 和 [`SHORT_DATE_FORMAT`](#std-setting-SHORT_DATE_FORMAT)。

### `SIGNED_COOKIE_LEGACY_SALT_FALLBACK`

默认值：`False`

控制 [`get_signed_cookie()`](../request-response/index.md#django.http.HttpRequest.get_signed_cookie) 是否接受用 Django 历史上基于 `key + salt` 的签名 cookie 盐派生物签名的 cookie。

把此项设置为 `True`，就会在用 Django 当前无歧义的签名 cookie 盐派生物签名的 cookie 之外，也接受这些旧式签名 cookie。

Django 6.1 中的变更：

在旧版本中，默认值为 `True`。

自 6.1 版起弃用：这一过渡性配置将在 Django 2028 中移除，届时将不再接受旧式签名 cookie。

### `SIGNING_BACKEND`

默认值：`'django.core.signing.TimestampSigner'`

用于对 cookie 及其他数据进行签名的后端。

另请参阅[加密签名](../../topics/signing/index.md)文档。

### `SILENCED_SYSTEM_CHECKS`

默认值：`[]`（空列表）

一个消息标识符列表，这些消息由系统检查框架生成（即 `["models.W001"]`），你希望永久确认并忽略它们。被静默的检查不会输出到控制台。

另请参阅[系统检查框架](../checks/index.md)文档。

### `STORAGES`

默认值：

```python
{
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
    },
}
```

一个字典，包含 Django 要使用的所有存储的配置。它是一个嵌套字典，其内容把存储别名映射到包含单个存储选项的字典。

存储可以使用你选择的任何别名。不过，有两个别名具有特殊意义：

- `default` 用于[管理文件](../../topics/files/index.md)。`'`[`django.core.files.storage.FileSystemStorage`](../files/storage/index.md#django.core.files.storage.FileSystemStorage)`'` 是默认的存储引擎。
- `staticfiles` 用于[管理静态文件](../contrib/staticfiles/index.md)。`'`[`django.contrib.staticfiles.storage.StaticFilesStorage`](../contrib/staticfiles/index.md#django.contrib.staticfiles.storage.StaticFilesStorage)`'` 是默认的存储引擎。

下面是 `settings.py` 的一个示例片段，定义了一个名为 `example` 的自定义文件存储：

```python
STORAGES = {
    # ...
    "example": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
        "OPTIONS": {
            "location": "/example",
            "base_url": "/example/",
        },
    },
}
```

`OPTIONS` 会在初始化时以 `**kwargs` 的形式传给 `BACKEND`。

存储后端的即用实例可以从 [`django.core.files.storage.storages`](../files/storage/index.md#django.core.files.storage.storages) 获取。使用与 [`STORAGES`](#std-setting-STORAGES) 中后端定义相对应的键。

> **我的值会与默认值合并吗？**
>
> 定义此配置会覆盖默认值，而*不会*与之合并。

### `TASKS`

Django 6.0 新增。

默认值：

```python
{
    "default": {
        "BACKEND": "django.tasks.backends.immediate.ImmediateBackend",
    }
}
```

一个字典，包含 Django 要使用的所有任务后端的配置。它是一个嵌套字典，其内容把后端别名映射到包含各后端选项的字典。

[`TASKS`](#std-setting-TASKS) 配置必须配置一个 `default` 后端；也可以指定任意数量的其他后端。根据所使用后端的不同，可能需要其他选项。以下选项是标准可用的。

#### `BACKEND`

默认值：`''`（空字符串）

要使用的任务后端。内置的后端有：

- `'django.tasks.backends.dummy.DummyBackend'`
- `'django.tasks.backends.immediate.ImmediateBackend'`

你也可以使用 Django 不自带的后端，只需把 [`BACKEND`](#std-setting-TASKS-BACKEND) 设置为某个后端类的完全限定路径（即 `mypackage.backends.whatever.WhateverBackend`）。

#### `QUEUES`

默认值：`["default"]`

指定该后端支持的队列名称。这可用于确保任务不会被加入不存在的队列。

要禁用队列名称校验，请设置为空列表（`[]`）。

#### `OPTIONS`

默认值：`{}`

传给任务后端的额外参数。可用参数因任务后端而异。

### `TEMPLATES`

默认值：`[]`（空列表）

一个列表，包含 Django 要使用的所有模板引擎的配置。列表中的每一项都是一个包含单个引擎选项的字典。

下面这个设置告诉 Django 模板引擎从每个已安装应用内的 `templates` 子目录加载模板：

```python
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
    },
]
```

所有后端都可使用以下选项。

#### `BACKEND`

默认值：未定义

要使用的模板后端。内置的模板后端有：

- `'django.template.backends.django.DjangoTemplates'`
- `'django.template.backends.jinja2.Jinja2'`

你也可以使用 Django 不自带的模板后端，只需把 `BACKEND` 设置为完全限定路径（即 `'mypackage.whatever.Backend'`）。

#### `NAME`

默认值：见下文

此特定模板引擎的别名。它是一个标识符，用于选择渲染时使用的引擎。别名在所有已配置的模板引擎中必须唯一。

未提供时，它默认为定义该引擎类的模块名，即 [`BACKEND`](#std-setting-TEMPLATES-BACKEND) 的倒数第二段。例如，如果后端为 `'mypackage.whatever.Backend'`，则其默认名称为 `'whatever'`。

#### `DIRS`

默认值：`[]`（空列表）

引擎应按搜索顺序查找模板源文件的目录。

#### `APP_DIRS`

默认值：`False`

引擎是否应在已安装的应用程序内部查找模板源文件。

> **注意**
>
> 为方便起见，[`django-admin
> startproject`](../django-admin/index.md#django-admin-startproject) 创建的默认 `settings.py` 文件会设置 `'APP_DIRS': True`。

#### `OPTIONS`

默认值：`{}`（空字典）

传给模板后端的额外参数。可用参数因模板后端而异。内置后端的选项请参阅 [`DjangoTemplates`](../../topics/templates/index.md#django.template.backends.django.DjangoTemplates) 和 [`Jinja2`](../../topics/templates/index.md#django.template.backends.jinja2.Jinja2)。

### `TEST_RUNNER`

默认值：`'django.test.runner.DiscoverRunner'`

用于启动测试套件的类名。参见[使用不同的测试框架](../../topics/testing/advanced/index.md#other-testing-frameworks)。

### `TEST_NON_SERIALIZED_APPS`

默认值：`[]`（空列表）

为了在测试之间为 `TransactionTestCase` 以及不支持事务的数据库后端恢复数据库状态，Django 在测试运行开始时会[序列化所有应用的内容](../../topics/testing/overview/index.md#test-case-serialized-rollback)，以便在运行需要它的测试之前从该副本重新加载。

这会拖慢测试运行器的启动时间；如果你有一些确定不需要此功能的应用，可以在这里加入它们的完整名称（例如 `'django.contrib.contenttypes'`），把它们排除在这个序列化过程之外。

### `THOUSAND_SEPARATOR`

默认值：`','`（逗号）

格式化数字时使用的默认千位分隔符。仅当 [`USE_THOUSAND_SEPARATOR`](#std-setting-USE_THOUSAND_SEPARATOR) 为 `True` 且 [`NUMBER_GROUPING`](#std-setting-NUMBER_GROUPING) 大于 `0` 时才使用此配置。

注意，受区域设置决定的格式优先级更高，会取而代之被应用。

另请参阅 [`NUMBER_GROUPING`](#std-setting-NUMBER_GROUPING)、[`DECIMAL_SEPARATOR`](#std-setting-DECIMAL_SEPARATOR) 和 [`USE_THOUSAND_SEPARATOR`](#std-setting-USE_THOUSAND_SEPARATOR)。

### `TIME_FORMAT`

默认值：`'P'`（例如 `4 p.m.`）

在系统任何位置显示时间字段时使用的默认格式。注意，受区域设置决定的格式优先级更高，会取而代之被应用。参见[允许的日期格式字符串](../templates/builtins/index.md#std-templatefilter-date)。

另请参阅 [`DATE_FORMAT`](#std-setting-DATE_FORMAT) 和 [`DATETIME_FORMAT`](#std-setting-DATETIME_FORMAT)。

### `TIME_INPUT_FORMATS`

默认值：

```python
[
    "%H:%M:%S",  # '14:30:59'
    "%H:%M:%S.%f",  # '14:30:59.000200'
    "%H:%M",  # '14:30'
]
```

在时间字段上输入数据时可以接受的格式列表。格式会被依次尝试，使用第一个有效的格式。注意，这些格式字符串使用的是 Python 的 [datetime 模块语法](https://docs.python.org/3/library/datetime.html#strftime-strptime-behavior)，而不是 [`date`](../templates/builtins/index.md#std-templatefilter-date) 模板过滤器中的格式字符串。

受区域设置决定的格式优先级更高，会取而代之被应用。

另请参阅 [`DATE_INPUT_FORMATS`](#std-setting-DATE_INPUT_FORMATS) 和 [`DATETIME_INPUT_FORMATS`](#std-setting-DATETIME_INPUT_FORMATS)。

### `TIME_ZONE`

默认值：`'America/Chicago'`

一个字符串，表示此安装的时区。参见[时区列表](https://en.wikipedia.org/wiki/List_of_tz_database_time_zones)。

> **注意**
>
> 由于 Django 最初发布时 [`TIME_ZONE`](#std-setting-TIME_ZONE) 就设置为 `'America/Chicago'`，出于向后兼容，全局配置（在项目的 `settings.py` 中没有定义任何内容时使用）仍然是 `'America/Chicago'`。新的项目模板默认为 `'UTC'`。

注意，这不一定就是服务器的时区。例如，一台服务器可能为多个由 Django 驱动的站点提供服务，每个站点都有单独的时区配置。

当 [`USE_TZ`](#std-setting-USE_TZ) 为 `False` 时，这是 Django 存储所有日期时间的时区。当 [`USE_TZ`](#std-setting-USE_TZ) 为 `True` 时，这是 Django 用于在模板中显示日期时间以及解释表单中输入日期时间的默认时区。

在 Unix 环境中（已实现 [`time.tzset()`](https://docs.python.org/3/library/time.html#time.tzset) 的地方），Django 会把 `os.environ['TZ']` 变量设置为你在此 [`TIME_ZONE`](#std-setting-TIME_ZONE) 配置中指定的时区。因此，你的所有视图和模型都会自动在此时间区中运行。不过，如果你按[手动配置设置](../../topics/settings/index.md#settings-without-django-settings-module)中所述使用手动配置选项，Django 就不会设置 `TZ` 环境变量。如果 Django 没有设置 `TZ` 环境变量，那么确保你的进程在正确的环境中运行就是你的责任。

> **注意**
>
> Django 无法在 Windows 环境中可靠地使用其他时区。如果你在 Windows 上运行 Django，[`TIME_ZONE`](#std-setting-TIME_ZONE) 必须设置为与系统时区一致。

### `USE_BLANK_CHOICE_DASH`

Django 6.1 新增。

默认值：`False`

`Select` 部件中的默认空白选项标签已从 `"---------"` 改为 `django.db.models.fields.BLANK_CHOICE_LABEL`。把这一过渡性配置设置为 `True` 即可恢复为先前的标签。

自 6.1 版起弃用：此配置将在 Django 2028 中移除。要使用自定义的默认空白选项标签，请在应用的 `ready()` 方法中覆盖 `django.db.models.fields.BLANK_CHOICE_LABEL`。

### `USE_I18N`

默认值：`True`

一个布尔值，指定是否应启用 Django 的翻译系统。这提供了一种出于性能考虑关闭它的方式。如果设置为 `False`，Django 会做一些优化，以便不加载翻译机制。

另请参阅 [`LANGUAGE_CODE`](#std-setting-LANGUAGE_CODE) 和 [`USE_TZ`](#std-setting-USE_TZ)。

> **注意**
>
> 为方便起见，[`django-admin
> startproject`](../django-admin/index.md#django-admin-startproject) 创建的默认 `settings.py` 文件包含 `USE_I18N = True`。

### `USE_THOUSAND_SEPARATOR`

默认值：`False`

一个布尔值，指定是否使用千位分隔符显示数字。当设置为 `True` 时，Django 会使用 [`NUMBER_GROUPING`](#std-setting-NUMBER_GROUPING) 和 [`THOUSAND_SEPARATOR`](#std-setting-THOUSAND_SEPARATOR) 配置来格式化数字。后两个配置也可能由区域设置决定，而区域设置具有更高优先级。

另请参阅 [`DECIMAL_SEPARATOR`](#std-setting-DECIMAL_SEPARATOR)、[`NUMBER_GROUPING`](#std-setting-NUMBER_GROUPING) 和 [`THOUSAND_SEPARATOR`](#std-setting-THOUSAND_SEPARATOR)。

### `USE_TZ`

默认值：`True`

一个布尔值，指定日期时间默认是否为带时区的。如果设置为 `True`，Django 会在内部使用带时区的日期时间。

当 `USE_TZ` 为 False 时，Django 会在本地时间中使用无时区的日期时间，但在解析 ISO 8601 格式的字符串时例外，此时如果存在时区信息，它总会被保留。

另请参阅 [`TIME_ZONE`](#std-setting-TIME_ZONE) 和 [`USE_I18N`](#std-setting-USE_I18N)。

### `USE_X_FORWARDED_HOST`

默认值：`False`

一个布尔值，指定是否优先使用 `X-Forwarded-Host` 头部而不是 `Host` 头部。只有当正在使用的代理会设置此头部时才应启用它。

此配置的优先级高于 [`USE_X_FORWARDED_PORT`](#std-setting-USE_X_FORWARDED_PORT)。根据 [**RFC 7239 第 5.3 节**](https://datatracker.ietf.org/doc/html/rfc7239.html#section-5.3)，`X-Forwarded-Host` 头部可以包含端口号，这种情况下你不应使用 [`USE_X_FORWARDED_PORT`](#std-setting-USE_X_FORWARDED_PORT)。

### `USE_X_FORWARDED_PORT`

默认值：`False`

一个布尔值，指定是否优先使用 `X-Forwarded-Port` 头部而不是 `SERVER_PORT` `META` 变量。只有当正在使用的代理会设置此头部时才应启用它。

[`USE_X_FORWARDED_HOST`](#std-setting-USE_X_FORWARDED_HOST) 的优先级高于此配置。

### `URLIZE_ASSUME_HTTPS`

Django 6.0 新增。

自 6.0 版起弃用。

默认值：`False`

在 Django 6.x 发布周期内，把这一过渡性配置设置为 `True`，即可在 [`urlize`](../templates/builtins/index.md#std-templatefilter-urlize) 和 [`urlizetrunc`](../templates/builtins/index.md#std-templatefilter-urlizetrunc) 模板过滤器处理的 URL 未提供协议时，选择使用 HTTPS 作为默认协议。

### `WSGI_APPLICATION`

默认值：`None`

Django 内置服务器（例如 [`runserver`](../django-admin/index.md#django-admin-runserver)）将使用的 WSGI 应用对象的完整 Python 路径。[`django-admin
startproject`](../django-admin/index.md#django-admin-startproject) 管理命令会创建一个包含 `application` 可调用对象的标准 `wsgi.py` 文件，并把此配置指向该 `application`。

如果未设置，将使用 `django.core.wsgi.get_wsgi_application()` 的返回值。这种情况下，[`runserver`](../django-admin/index.md#django-admin-runserver) 的行为与之前的 Django 版本完全相同。

### `YEAR_MONTH_FORMAT`

默认值：`'F Y'`

在 Django 管理后台的更改列表页面上——也可能被系统的其他部分使用——仅显示年和月时，日期字段默认使用的格式。

例如，当 Django 管理后台的更改列表页面按日期下钻进行过滤时，某个月的表头会显示月和年。不同区域设置有不同的格式。例如，美式英语会写成 “January 2006”，而其他区域设置可能会写成 “2006/January”。

注意，相应的受区域设置决定的格式优先级更高，会取而代之被应用。

参见[允许的日期格式字符串](../templates/builtins/index.md#std-templatefilter-date)。另请参阅 [`DATE_FORMAT`](#std-setting-DATE_FORMAT)、[`DATETIME_FORMAT`](#std-setting-DATETIME_FORMAT)、[`TIME_FORMAT`](#std-setting-TIME_FORMAT) 和 [`MONTH_DAY_FORMAT`](#std-setting-MONTH_DAY_FORMAT)。

### `X_FRAME_OPTIONS`

默认值：`'DENY'`

[`XFrameOptionsMiddleware`](../middleware/index.md#django.middleware.clickjacking.XFrameOptionsMiddleware) 所使用的 X-Frame-Options 头部的默认值。参见[点击劫持保护](../clickjacking/index.md)文档。

## [Auth](#id17)

[`django.contrib.auth`](../../topics/auth/index.md#module-django.contrib.auth) 的配置。

### `AUTHENTICATION_BACKENDS`

默认值：`['django.contrib.auth.backends.ModelBackend']`

尝试认证用户时要使用的认证后端类列表（以字符串表示）。细节请参阅[认证后端文档](../../topics/auth/customizing/index.md#authentication-backends)。

### `AUTH_USER_MODEL`

默认值：`'auth.User'`

用于表示用户的模型。参见[替换自定义 User 模型](../../topics/auth/customizing/index.md#auth-custom-user)。

> **警告**
>
> 你不能在项目生命周期内（即一旦你创建并迁移了依赖它的模型之后）轻易更改 AUTH_USER_MODEL 配置。它应在项目启动时就设置好，且它引用的模型必须在该模型所在应用的第一个迁移中可用。更多细节请参阅[替换自定义 User 模型](../../topics/auth/customizing/index.md#auth-custom-user)。

### `LOGIN_REDIRECT_URL`

默认值：`'/accounts/profile/'`

当 [`LoginView`](../../topics/auth/default/index.md#django.contrib.auth.views.LoginView) 没有收到 `next` GET 参数时，登录后重定向请求所去的 URL 或[命名 URL 模式](../../topics/http/urls/index.md#naming-url-patterns)。

### `LOGIN_URL`

默认值：`'/accounts/login/'`

在使用 [`login_required()`](../../topics/auth/default/index.md#django.contrib.auth.decorators.login_required) 装饰器、[`LoginRequiredMixin`](../../topics/auth/default/index.md#django.contrib.auth.mixins.LoginRequiredMixin)、[`AccessMixin`](../../topics/auth/default/index.md#django.contrib.auth.mixins.AccessMixin)，或安装了 [`LoginRequiredMiddleware`](../middleware/index.md#django.contrib.auth.middleware.LoginRequiredMiddleware) 时，要求登录的重定向请求所去的 URL 或[命名 URL 模式](../../topics/http/urls/index.md#naming-url-patterns)。

### `LOGOUT_REDIRECT_URL`

默认值：`None`

当 [`LogoutView`](../../topics/auth/default/index.md#django.contrib.auth.views.LogoutView) 没有 `next_page` 属性时，注销后重定向请求所去的 URL 或[命名 URL 模式](../../topics/http/urls/index.md#naming-url-patterns)。

如果为 `None`，则不会执行重定向，而是渲染注销视图。

### `PASSWORD_RESET_TIMEOUT`

默认值：`259200`（3 天，单位为秒）

password 重置链接的有效秒数。

由 [`PasswordResetConfirmView`](../../topics/auth/default/index.md#django.contrib.auth.views.PasswordResetConfirmView) 使用。

> **注意**
>
> 减小此超时值对攻击者暴力破解 password 重置令牌的能力没有任何影响。令牌的设计目标就是即使没有任何超时也能抵御暴力破解。
>
> 此超时的存在是为了防范一些不太可能发生的攻击场景，例如有人获取了可能包含旧的、未使用的 password 重置令牌的电子邮件存档。

### `PASSWORD_HASHERS`

参见[Django 如何存储密码](../../topics/auth/passwords/index.md#auth-password-storage)。

默认值：

```python
[
    "django.contrib.auth.hashers.PBKDF2PasswordHasher",
    "django.contrib.auth.hashers.PBKDF2SHA1PasswordHasher",
    "django.contrib.auth.hashers.Argon2PasswordHasher",
    "django.contrib.auth.hashers.BCryptSHA256PasswordHasher",
    "django.contrib.auth.hashers.ScryptPasswordHasher",
]
```

### `AUTH_PASSWORD_VALIDATORS`

默认值：`[]`（空列表）

用于检查用户密码强度的校验器列表。更多细节请参阅[密码校验](../../topics/auth/passwords/index.md#password-validation)。默认情况下不执行任何校验，所有密码都会被接受。

## [Messages](#id18)

[`django.contrib.messages`](../contrib/messages/index.md#module-django.contrib.messages) 的配置。

### `MESSAGE_LEVEL`

默认值：`messages.INFO`

设置消息框架记录的最低消息级别。更多细节请参阅[消息级别](../contrib/messages/index.md#message-level)。

> **避免循环导入**
>
> 如果你在配置文件中覆盖了 `MESSAGE_LEVEL` 并依赖任何内置常量，就必须直接导入 constants 模块，以避免潜在的循环导入，例如：
>
> ```python
> from django.contrib.messages import constants as message_constants
>
> MESSAGE_LEVEL = message_constants.DEBUG
> ```
>
> 如果需要，你也可以根据上面[常量表](../contrib/messages/index.md#message-level-constants)中的值直接指定常量的数值。

### `MESSAGE_STORAGE`

默认值：`'django.contrib.messages.storage.fallback.FallbackStorage'`

控制 Django 在哪里存储消息数据。有效值有：

- `'django.contrib.messages.storage.fallback.FallbackStorage'`
- `'django.contrib.messages.storage.session.SessionStorage'`
- `'django.contrib.messages.storage.cookie.CookieStorage'`

更多细节请参阅[消息存储后端](../contrib/messages/index.md#message-storage-backends)。

使用 cookie 的后端——[`CookieStorage`](../contrib/messages/index.md#django.contrib.messages.storage.cookie.CookieStorage) 和 [`FallbackStorage`](../contrib/messages/index.md#django.contrib.messages.storage.fallback.FallbackStorage)——在设置其 cookie 时会使用 [`SESSION_COOKIE_DOMAIN`](#std-setting-SESSION_COOKIE_DOMAIN)、[`SESSION_COOKIE_SECURE`](#std-setting-SESSION_COOKIE_SECURE) 和 [`SESSION_COOKIE_HTTPONLY`](#std-setting-SESSION_COOKIE_HTTPONLY) 的值。

### `MESSAGE_TAGS`

默认值：

```python
{
    messages.DEBUG: "debug",
    messages.INFO: "info",
    messages.SUCCESS: "success",
    messages.WARNING: "warning",
    messages.ERROR: "error",
}
```

这设置消息级别到消息标签的映射，消息标签通常会在 HTML 中渲染为 CSS 类。如果你指定了值，它会扩展默认值。这意味着你只需指定那些需要覆盖的值。更多细节请参阅上面的[显示消息](../contrib/messages/index.md#message-displaying)。

> **避免循环导入**
>
> 如果你在配置文件中覆盖了 `MESSAGE_TAGS` 并依赖任何内置常量，就必须直接导入 `constants` 模块，以避免潜在的循环导入，例如：
>
> ```python
> from django.contrib.messages import constants as message_constants
>
> MESSAGE_TAGS = {message_constants.INFO: ""}
> ```
>
> 如果需要，你也可以根据上面[常量表](../contrib/messages/index.md#message-level-constants)中的值直接指定常量的数值。

## [Sessions](#id19)

[`django.contrib.sessions`](../../topics/http/sessions/index.md#module-django.contrib.sessions) 的配置。

### `SESSION_CACHE_ALIAS`

默认值：`'default'`

如果你使用[基于缓存的会话存储](../../topics/http/sessions/index.md#cached-sessions-backend)，这将选择要使用的缓存。

### `SESSION_COOKIE_AGE`

默认值：`1209600`（2 周，单位为秒）

会话 cookie 的有效期，单位为秒。

### `SESSION_COOKIE_DOMAIN`

默认值：`None`

会话 cookie 要使用的域。要使用跨域 cookie，请把它设置为诸如 `"example.com"` 的字符串；要使用标准的域 cookie，请使用 `None`。

要在 [`CSRF_USE_SESSIONS`](#std-setting-CSRF_USE_SESSIONS) 下使用跨域 cookie，你必须包含一个开头的点（例如 `".example.com"`），以配合 CSRF 中间件的 referer 检查。

在生产站点上更新此配置时要小心。如果你更新此配置，在之前使用标准域 cookie 的站点上启用跨域 cookie，现有用户 cookie 会被设置到旧域上。只要这些 cookie 仍然存在，用户就可能无法登录。

此配置也会影响 [`django.contrib.messages`](../contrib/messages/index.md#module-django.contrib.messages) 设置的 cookie。

### `SESSION_COOKIE_HTTPONLY`

默认值：`True`

是否在会话 cookie 上使用 `HttpOnly` 标志。如果设置为 `True`，客户端 JavaScript 将无法访问会话 cookie。

[HttpOnly](https://owasp.org/www-community/HttpOnly) 是 Set-Cookie HTTP 响应头部中包含的一个标志。它是 cookie 的 [**RFC 6265 第 4.1.2.6 节**](https://datatracker.ietf.org/doc/html/rfc6265.html#section-4.1.2.6)标准的一部分，可以作为一种有用的方式来降低客户端脚本访问受保护 cookie 数据的风险。

这使得攻击者把跨站脚本漏洞升级为完全劫持用户会话变得不那么容易。没有多少好理由关闭它。你的代码不应从 JavaScript 读取会话 cookie。

### `SESSION_COOKIE_NAME`

默认值：`'sessionid'`

用于会话的 cookie 名称。这可以是任何你想要的名称（只要与应用程序中的其他 cookie 名称不同）。

### `SESSION_COOKIE_PATH`

默认值：`'/'`

会话 cookie 上设置的路径。它应匹配你 Django 安装的 URL 路径，或者是该路径的父路径。

如果你在同一主机名下运行多个 Django 实例，这会很有用。它们可以使用不同的 cookie 路径，每个实例只会看到自己的会话 cookie。

### `SESSION_COOKIE_SAMESITE`

默认值：`'Lax'`

会话 cookie 上 [SameSite](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Set-Cookie#samesitesamesite-value) 标志的值。此标志可防止 cookie 在跨站请求中被发送，从而防止 CSRF 攻击，并使某些窃取会话 cookie 的方法无法实施。

此配置可能的值有：

- `'Strict'`：防止浏览器在所有跨站浏览上下文中把该 cookie 发送到目标站点，即使是在点击常规链接时。

  例如，对于类似 GitHub 的网站，这意味着如果已登录的用户在公司讨论论坛或电子邮件中点击了指向私有 GitHub 项目的链接，GitHub 将不会收到会话 cookie，用户也无法访问该项目。然而，银行网站很可能不希望任何交易页面能从外部站点链接过来，因此 `'Strict'` 标志会是合适的。
- `'Lax'`（默认）：对于希望在用户从外部链接到达后仍维持其登录会话的网站，在安全性和可用性之间提供平衡。

  在 GitHub 的场景中，当用户从外部网站点击常规链接时会允许发送会话 cookie，而在容易受 CSRF 攻击的请求方法（例如 `POST`）中则会被阻止。
- `'None'`（字符串）：会话 cookie 会随所有同站和跨站请求发送。
- `False`：禁用该标志。

> **注意**
>
> 现代浏览器为 `SameSite` 标志提供了更安全的默认策略，对于没有显式设置值的 cookie 会假定为 `Lax`。

### `SESSION_COOKIE_SECURE`

默认值：`False`

是否为会话 cookie 使用安全 cookie。如果设置为 `True`，该 cookie 会被标记为“secure”，这意味着浏览器可以确保只在 HTTPS 连接下发送该 cookie。

不启用此配置不是个好主意，因为攻击者可以用数据包嗅探器捕获未加密的会话 cookie，并利用该 cookie 劫持用户的会话。

### `SESSION_ENGINE`

默认值：`'django.contrib.sessions.backends.db'`

控制 Django 在哪里存储会话数据。内置的引擎有：

- `'django.contrib.sessions.backends.db'`
- `'django.contrib.sessions.backends.file'`
- `'django.contrib.sessions.backends.cache'`
- `'django.contrib.sessions.backends.cached_db'`
- `'django.contrib.sessions.backends.signed_cookies'`

更多细节请参阅[配置会话引擎](../../topics/http/sessions/index.md#configuring-sessions)。

### `SESSION_EXPIRE_AT_BROWSER_CLOSE`

默认值：`False`

是否在用户关闭浏览器时使会话过期。参见[浏览器生命周期会话与持久会话](../../topics/http/sessions/index.md#browser-length-vs-persistent-sessions)。

### `SESSION_FILE_PATH`

默认值：`None`

如果你使用基于文件的会话存储，这将设置 Django 存储会话数据的目录。使用默认值（`None`）时，Django 会使用系统的标准临时目录。

### `SESSION_SAVE_EVERY_REQUEST`

默认值：`False`

是否在每个请求上保存会话数据。如果为 `False`（默认），则只有在会话数据被修改时才会保存——也就是说，其任何字典值被赋值或删除时。即使启用了此配置，也不会创建空会话。

### `SESSION_SERIALIZER`

默认值：`'django.contrib.sessions.serializers.JSONSerializer'`

用于序列化会话数据的序列化器类的完整导入路径。内置的序列化器有：

- `'django.contrib.sessions.serializers.JSONSerializer'`

细节请参阅[会话序列化](../../topics/http/sessions/index.md#session-serialization)。

## [Sites](#id20)

[`django.contrib.sites`](../contrib/sites/index.md#module-django.contrib.sites) 的配置。

### `SITE_ID`

默认值：未定义

当前站点在 `django_site` 数据库表中的 ID（整数）。它的用途是让应用数据可以挂接到特定站点，并让单个数据库管理多个站点的内容。

## [静态文件](#id21)

[`django.contrib.staticfiles`](../contrib/staticfiles/index.md#module-django.contrib.staticfiles) 的配置。

### `STATIC_ROOT`

默认值：`None`

[`collectstatic`](../contrib/staticfiles/index.md#django-admin-collectstatic) 会为部署而收集静态文件的目录的绝对路径。

示例：`"/var/www/example.com/static/"`

如果启用了 [staticfiles](../contrib/staticfiles/index.md) contrib 应用（默认项目模板中就是这样），[`collectstatic`](../contrib/staticfiles/index.md#django-admin-collectstatic) 管理命令会把静态文件收集到这个目录中。关于用法的更多细节，请参阅[管理静态文件](../../howto/static-files/index.md)操作指南。

> **警告**
>
> 这应是一个初始为空的目录，用于把静态文件从其永久位置收集到一个目录中，以便于部署；它**不是**永久存放静态文件的地方。你应在 [staticfiles](../contrib/staticfiles/index.md) 的 [`finders`](#std-setting-STATICFILES_FINDERS) 会找到的目录中这样做，默认情况下这些目录是应用下的 `'static/'` 子目录以及你在 [`STATICFILES_DIRS`](#std-setting-STATICFILES_DIRS) 中包含的任何目录。

### `STATIC_URL`

默认值：`None`

引用位于 [`STATIC_ROOT`](#std-setting-STATIC_ROOT) 中的静态文件时使用的 URL。

示例：`"static/"` 或 `"https://static.example.com/"`

如果不为 `None`，它将作为[资源定义](../../topics/forms/media/index.md#form-asset-paths)（`Media` 类）和 [staticfiles 应用](../contrib/staticfiles/index.md)的基础路径。

如果设置为非空值，它必须以斜杠结尾。

你可能需要[配置这些文件在开发环境中提供](../../howto/static-files/index.md#serving-static-files-in-development)，并且在[生产环境](../../howto/static-files/deployment/index.md)中肯定需要这样做。

> **注意**
>
> 如果 [`STATIC_URL`](#std-setting-STATIC_URL) 是相对路径，那么它会被加上服务器提供的 `SCRIPT_NAME` 值作为前缀（若未设置则为 `/`）。这样可以更容易地在子路径中提供 Django 应用，而无需在配置中添加额外设置。

### `STATICFILES_DIRS`

默认值：`[]`（空列表）

此配置定义在启用 `FileSystemFinder` 查找器时 staticfiles 应用会遍历的额外位置，例如当你使用 [`collectstatic`](../contrib/staticfiles/index.md#django-admin-collectstatic) 或 [`findstatic`](../contrib/staticfiles/index.md#django-admin-findstatic) 管理命令，或使用静态文件提供视图时。

应把它设置为一个字符串列表，这些字符串包含指向你的额外文件目录的完整路径，例如：

```python
STATICFILES_DIRS = [
    "/home/special.polls.com/polls/static",
    "/home/polls.com/polls/static",
    "/opt/webfiles/common",
]
```

注意，即使在 Windows 上，这些路径也应使用 Unix 风格的正斜杠（例如 `"C:/Users/user/mysite/extra_static_content"`）。

#### 前缀（可选）

如果你想用额外的命名空间来引用其中某个位置中的文件，你可以**可选地**以 `(prefix, path)` 元组的形式提供前缀，例如：

```python
STATICFILES_DIRS = [
    # ...
    ("downloads", "/opt/webfiles/stats"),
]
```

例如，假设你把 [`STATIC_URL`](#std-setting-STATIC_URL) 设置为 `'static/'`，[`collectstatic`](../contrib/staticfiles/index.md#django-admin-collectstatic) 管理命令会把 “stats” 文件收集到 [`STATIC_ROOT`](#std-setting-STATIC_ROOT) 的 `'downloads'` 子目录中。

这将允许你在模板中用 `'/static/downloads/polls_20101022.tar.gz'` 引用本地文件 `'/opt/webfiles/stats/polls_20101022.tar.gz'`，例如：

```html+django
<a href="{% static 'downloads/polls_20101022.tar.gz' %}">
```

### `STATICFILES_FINDERS`

默认值：

```python
[
    "django.contrib.staticfiles.finders.FileSystemFinder",
    "django.contrib.staticfiles.finders.AppDirectoriesFinder",
]
```

查找器后端的列表，这些后端知道如何在各种位置查找静态文件。

默认设置会查找存储在 [`STATICFILES_DIRS`](#std-setting-STATICFILES_DIRS) 配置中的文件（使用 `django.contrib.staticfiles.finders.FileSystemFinder`）以及每个应用的 `static` 子目录中的文件（使用 `django.contrib.staticfiles.finders.AppDirectoriesFinder`）。如果存在多个同名文件，将使用最先找到的那个。

有一个查找器默认被禁用：`django.contrib.staticfiles.finders.DefaultStorageFinder`。如果把它加入 [`STATICFILES_FINDERS`](#std-setting-STATICFILES_FINDERS) 配置，它会在 [`STORAGES`](#std-setting-STORAGES) 配置中 `default` 键所定义的默认文件存储中查找静态文件。

> **注意**
>
> 使用 `AppDirectoriesFinder` 查找器时，请确保把你的应用加入站点的 [`INSTALLED_APPS`](#std-setting-INSTALLED_APPS) 配置，以便 staticfiles 能找到你的应用。

静态文件查找器目前被视为私有接口，因此该接口没有文档。

## [核心设置主题索引](#id22)

### 缓存

- [`CACHES`](#std-setting-CACHES)
- [`CACHE_MIDDLEWARE_ALIAS`](#std-setting-CACHE_MIDDLEWARE_ALIAS)
- [`CACHE_MIDDLEWARE_KEY_PREFIX`](#std-setting-CACHE_MIDDLEWARE_KEY_PREFIX)
- [`CACHE_MIDDLEWARE_SECONDS`](#std-setting-CACHE_MIDDLEWARE_SECONDS)

### 数据库

- [`DATABASES`](#std-setting-DATABASES)
- [`DATABASE_ROUTERS`](#std-setting-DATABASE_ROUTERS)
- [`DEFAULT_INDEX_TABLESPACE`](#std-setting-DEFAULT_INDEX_TABLESPACE)
- [`DEFAULT_TABLESPACE`](#std-setting-DEFAULT_TABLESPACE)

### 调试

- [`DEBUG`](#std-setting-DEBUG)
- [`DEBUG_PROPAGATE_EXCEPTIONS`](#std-setting-DEBUG_PROPAGATE_EXCEPTIONS)

### 电子邮件

- [`ADMINS`](#std-setting-ADMINS)
- [`DEFAULT_CHARSET`](#std-setting-DEFAULT_CHARSET)
- [`DEFAULT_FROM_EMAIL`](#std-setting-DEFAULT_FROM_EMAIL)
- [`EMAIL_BACKEND`](#std-setting-EMAIL_BACKEND)
- [`EMAIL_FILE_PATH`](#std-setting-EMAIL_FILE_PATH)
- [`EMAIL_HOST`](#std-setting-EMAIL_HOST)
- [`EMAIL_HOST_PASSWORD`](#std-setting-EMAIL_HOST_PASSWORD)
- [`EMAIL_HOST_USER`](#std-setting-EMAIL_HOST_USER)
- [`EMAIL_PORT`](#std-setting-EMAIL_PORT)
- [`EMAIL_SSL_CERTFILE`](#std-setting-EMAIL_SSL_CERTFILE)
- [`EMAIL_SSL_KEYFILE`](#std-setting-EMAIL_SSL_KEYFILE)
- [`EMAIL_SUBJECT_PREFIX`](#std-setting-EMAIL_SUBJECT_PREFIX)
- [`EMAIL_TIMEOUT`](#std-setting-EMAIL_TIMEOUT)
- [`EMAIL_USE_LOCALTIME`](#std-setting-EMAIL_USE_LOCALTIME)
- [`EMAIL_USE_SSL`](#std-setting-EMAIL_USE_SSL)
- [`EMAIL_USE_TLS`](#std-setting-EMAIL_USE_TLS)
- [`MAILERS`](#std-setting-MAILERS)
- [`MANAGERS`](#std-setting-MANAGERS)
- [`SERVER_EMAIL`](#std-setting-SERVER_EMAIL)

### 错误报告

- [`DEFAULT_EXCEPTION_REPORTER`](#std-setting-DEFAULT_EXCEPTION_REPORTER)
- [`DEFAULT_EXCEPTION_REPORTER_FILTER`](#std-setting-DEFAULT_EXCEPTION_REPORTER_FILTER)
- [`IGNORABLE_404_URLS`](#std-setting-IGNORABLE_404_URLS)
- [`MANAGERS`](#std-setting-MANAGERS)
- [`SILENCED_SYSTEM_CHECKS`](#std-setting-SILENCED_SYSTEM_CHECKS)

### 文件上传

- [`FILE_UPLOAD_HANDLERS`](#std-setting-FILE_UPLOAD_HANDLERS)
- [`FILE_UPLOAD_MAX_MEMORY_SIZE`](#std-setting-FILE_UPLOAD_MAX_MEMORY_SIZE)
- [`FILE_UPLOAD_DIRECTORY_PERMISSIONS`](#std-setting-FILE_UPLOAD_DIRECTORY_PERMISSIONS)
- [`FILE_UPLOAD_PERMISSIONS`](#std-setting-FILE_UPLOAD_PERMISSIONS)
- [`FILE_UPLOAD_TEMP_DIR`](#std-setting-FILE_UPLOAD_TEMP_DIR)
- [`MEDIA_ROOT`](#std-setting-MEDIA_ROOT)
- [`MEDIA_URL`](#std-setting-MEDIA_URL)
- [`STORAGES`](#std-setting-STORAGES)

### 表单

- [`FORM_RENDERER`](#std-setting-FORM_RENDERER)
- [`USE_BLANK_CHOICE_DASH`](#std-setting-USE_BLANK_CHOICE_DASH)

### 全球化（`i18n`/`l10n`）

#### 国际化（`i18n`）

- [`FIRST_DAY_OF_WEEK`](#std-setting-FIRST_DAY_OF_WEEK)
- [`FORMAT_MODULE_PATH`](#std-setting-FORMAT_MODULE_PATH)
- [`LANGUAGE_COOKIE_AGE`](#std-setting-LANGUAGE_COOKIE_AGE)
- [`LANGUAGE_COOKIE_DOMAIN`](#std-setting-LANGUAGE_COOKIE_DOMAIN)
- [`LANGUAGE_COOKIE_HTTPONLY`](#std-setting-LANGUAGE_COOKIE_HTTPONLY)
- [`LANGUAGE_COOKIE_NAME`](#std-setting-LANGUAGE_COOKIE_NAME)
- [`LANGUAGE_COOKIE_PATH`](#std-setting-LANGUAGE_COOKIE_PATH)
- [`LANGUAGE_COOKIE_SAMESITE`](#std-setting-LANGUAGE_COOKIE_SAMESITE)
- [`LANGUAGE_COOKIE_SECURE`](#std-setting-LANGUAGE_COOKIE_SECURE)
- [`LANGUAGES`](#std-setting-LANGUAGES)
- [`LANGUAGES_BIDI`](#std-setting-LANGUAGES_BIDI)
- [`LOCALE_PATHS`](#std-setting-LOCALE_PATHS)
- [`TIME_ZONE`](#std-setting-TIME_ZONE)
- [`USE_I18N`](#std-setting-USE_I18N)
- [`USE_TZ`](#std-setting-USE_TZ)

#### 本地化（`l10n`）

- [`DATE_FORMAT`](#std-setting-DATE_FORMAT)
- [`DATE_INPUT_FORMATS`](#std-setting-DATE_INPUT_FORMATS)
- [`DATETIME_FORMAT`](#std-setting-DATETIME_FORMAT)
- [`DATETIME_INPUT_FORMATS`](#std-setting-DATETIME_INPUT_FORMATS)
- [`DECIMAL_SEPARATOR`](#std-setting-DECIMAL_SEPARATOR)
- [`LANGUAGE_CODE`](#std-setting-LANGUAGE_CODE)
- [`MONTH_DAY_FORMAT`](#std-setting-MONTH_DAY_FORMAT)
- [`NUMBER_GROUPING`](#std-setting-NUMBER_GROUPING)
- [`SHORT_DATE_FORMAT`](#std-setting-SHORT_DATE_FORMAT)
- [`SHORT_DATETIME_FORMAT`](#std-setting-SHORT_DATETIME_FORMAT)
- [`THOUSAND_SEPARATOR`](#std-setting-THOUSAND_SEPARATOR)
- [`TIME_FORMAT`](#std-setting-TIME_FORMAT)
- [`TIME_INPUT_FORMATS`](#std-setting-TIME_INPUT_FORMATS)
- [`USE_THOUSAND_SEPARATOR`](#std-setting-USE_THOUSAND_SEPARATOR)
- [`YEAR_MONTH_FORMAT`](#std-setting-YEAR_MONTH_FORMAT)

### HTTP

- [`DATA_UPLOAD_MAX_MEMORY_SIZE`](#std-setting-DATA_UPLOAD_MAX_MEMORY_SIZE)
- [`DATA_UPLOAD_MAX_NUMBER_FIELDS`](#std-setting-DATA_UPLOAD_MAX_NUMBER_FIELDS)
- [`DATA_UPLOAD_MAX_NUMBER_FILES`](#std-setting-DATA_UPLOAD_MAX_NUMBER_FILES)
- [`DEFAULT_CHARSET`](#std-setting-DEFAULT_CHARSET)
- [`DISALLOWED_USER_AGENTS`](#std-setting-DISALLOWED_USER_AGENTS)
- [`FORCE_SCRIPT_NAME`](#std-setting-FORCE_SCRIPT_NAME)
- [`INTERNAL_IPS`](#std-setting-INTERNAL_IPS)
- [`MIDDLEWARE`](#std-setting-MIDDLEWARE)
- 安全

  - [`SECURE_CONTENT_TYPE_NOSNIFF`](#std-setting-SECURE_CONTENT_TYPE_NOSNIFF)
  - [`SECURE_CROSS_ORIGIN_OPENER_POLICY`](#std-setting-SECURE_CROSS_ORIGIN_OPENER_POLICY)
  - [`SECURE_CSP`](#std-setting-SECURE_CSP)
  - [`SECURE_CSP_REPORT_ONLY`](#std-setting-SECURE_CSP_REPORT_ONLY)
  - [`SECURE_HSTS_INCLUDE_SUBDOMAINS`](#std-setting-SECURE_HSTS_INCLUDE_SUBDOMAINS)
  - [`SECURE_HSTS_PRELOAD`](#std-setting-SECURE_HSTS_PRELOAD)
  - [`SECURE_HSTS_SECONDS`](#std-setting-SECURE_HSTS_SECONDS)
  - [`SECURE_PROXY_SSL_HEADER`](#std-setting-SECURE_PROXY_SSL_HEADER)
  - [`SECURE_REDIRECT_EXEMPT`](#std-setting-SECURE_REDIRECT_EXEMPT)
  - [`SECURE_REFERRER_POLICY`](#std-setting-SECURE_REFERRER_POLICY)
  - [`SECURE_SSL_HOST`](#std-setting-SECURE_SSL_HOST)
  - [`SECURE_SSL_REDIRECT`](#std-setting-SECURE_SSL_REDIRECT)
- [`SIGNED_COOKIE_LEGACY_SALT_FALLBACK`](#std-setting-SIGNED_COOKIE_LEGACY_SALT_FALLBACK)
- [`SIGNING_BACKEND`](#std-setting-SIGNING_BACKEND)
- [`USE_X_FORWARDED_HOST`](#std-setting-USE_X_FORWARDED_HOST)
- [`USE_X_FORWARDED_PORT`](#std-setting-USE_X_FORWARDED_PORT)
- [`WSGI_APPLICATION`](#std-setting-WSGI_APPLICATION)

### 日志

- [`LOGGING`](#std-setting-LOGGING)
- [`LOGGING_CONFIG`](#std-setting-LOGGING_CONFIG)

### 模型

- [`ABSOLUTE_URL_OVERRIDES`](#std-setting-ABSOLUTE_URL_OVERRIDES)
- [`FIXTURE_DIRS`](#std-setting-FIXTURE_DIRS)
- [`INSTALLED_APPS`](#std-setting-INSTALLED_APPS)

### 安全性

- 跨站请求伪造保护

  - [`CSRF_COOKIE_DOMAIN`](#std-setting-CSRF_COOKIE_DOMAIN)
  - [`CSRF_COOKIE_NAME`](#std-setting-CSRF_COOKIE_NAME)
  - [`CSRF_COOKIE_PATH`](#std-setting-CSRF_COOKIE_PATH)
  - [`CSRF_COOKIE_SAMESITE`](#std-setting-CSRF_COOKIE_SAMESITE)
  - [`CSRF_COOKIE_SECURE`](#std-setting-CSRF_COOKIE_SECURE)
  - [`CSRF_FAILURE_VIEW`](#std-setting-CSRF_FAILURE_VIEW)
  - [`CSRF_HEADER_NAME`](#std-setting-CSRF_HEADER_NAME)
  - [`CSRF_TRUSTED_ORIGINS`](#std-setting-CSRF_TRUSTED_ORIGINS)
  - [`CSRF_USE_SESSIONS`](#std-setting-CSRF_USE_SESSIONS)
- [`SECRET_KEY`](#std-setting-SECRET_KEY)
- [`SECRET_KEY_FALLBACKS`](#std-setting-SECRET_KEY_FALLBACKS)
- [`URLIZE_ASSUME_HTTPS`](#std-setting-URLIZE_ASSUME_HTTPS)
- [`X_FRAME_OPTIONS`](#std-setting-X_FRAME_OPTIONS)

### 序列化

- [`DEFAULT_CHARSET`](#std-setting-DEFAULT_CHARSET)
- [`SERIALIZATION_MODULES`](#std-setting-SERIALIZATION_MODULES)

### 模板

- [`TEMPLATES`](#std-setting-TEMPLATES)

### 测试

- 数据库：[`TEST`](#std-setting-DATABASE-TEST)
- [`TEST_NON_SERIALIZED_APPS`](#std-setting-TEST_NON_SERIALIZED_APPS)
- [`TEST_RUNNER`](#std-setting-TEST_RUNNER)

### URL

- [`APPEND_SLASH`](#std-setting-APPEND_SLASH)
- [`PREPEND_WWW`](#std-setting-PREPEND_WWW)
- [`ROOT_URLCONF`](#std-setting-ROOT_URLCONF)
