---
source_url: https://docs.djangoproject.com/en/6.1/ref/logging/
source_hash: sha256:7c19f1e49234766097d3da656ee0b64c357cbbe81a0e11eb6914d447275d84a4
translated_at: 2026-12-03T18:24:39+08:00
translation_version: 1
---

# 日志

> **另请参阅**
>
> - [如何配置和使用日志](../../howto/logging/index.md#logging-how-to)
> - [Django 日志概览](../../topics/logging/index.md#logging-explanation)

Django 的日志模块扩展了 Python 内置的 [`logging`](https://docs.python.org/3/library/logging.html#module-logging)。

日志作为 Django 通用 [`django.setup()`](../applications/index.md#django.setup) 函数的一部分进行配置，因此除非显式禁用，它始终可用。

## Django 的默认日志配置

默认情况下，Django 使用 Python 的 [logging.config.dictConfig 格式](https://docs.python.org/3/library/logging.config.html#logging-config-dictschema)。

### 默认日志条件

完整的默认日志条件集合是：

当 [`DEBUG`](../settings/index.md#std-setting-DEBUG) 为 `True` 时：

- `django` 日志器把 `django` 层级中（`django.server` 除外）`INFO` 级别或更高级别的消息发送到控制台。

当 [`DEBUG`](../settings/index.md#std-setting-DEBUG) 为 `False` 时：

- `django` 日志器把 `django` 层级中（`django.server` 除外）`ERROR` 或 `CRITICAL` 级别的消息发送到 [`AdminEmailHandler`](#django.utils.log.AdminEmailHandler)。

与 [`DEBUG`](../settings/index.md#std-setting-DEBUG) 的值无关：

- [django.server](#django-server-logger) 日志器把 `INFO` 级别或更高级别的消息发送到控制台。

除 [django.server](#django-server-logger) 之外的所有日志器都会把日志向上传播给它们的父日志器，直到根 `django` 日志器。`console` 和 `mail_admins` 处理器被附加到根日志器上，以提供上述行为。

Python 自身的默认设置会把 `WARNING` 及更高级别的记录发送到控制台。

### 默认日志定义

Django 的默认日志配置继承 Python 的默认设置。它以 `django.utils.log.DEFAULT_LOGGING` 的形式提供，定义在 [django/utils/log.py](https://github.com/django/django/blob/main/django/utils/log.py) 中：

```python
{
    "version": 1,
    "disable_existing_loggers": False,
    "filters": {
        "require_debug_false": {
            "()": "django.utils.log.RequireDebugFalse",
        },
        "require_debug_true": {
            "()": "django.utils.log.RequireDebugTrue",
        },
    },
    "formatters": {
        "django.server": {
            "()": "django.utils.log.ServerFormatter",
            "format": "[{server_time}] {message}",
            "style": "{",
        }
    },
    "handlers": {
        "console": {
            "level": "INFO",
            "filters": ["require_debug_true"],
            "class": "logging.StreamHandler",
        },
        "django.server": {
            "level": "INFO",
            "class": "logging.StreamHandler",
            "formatter": "django.server",
        },
        "mail_admins": {
            "level": "ERROR",
            "filters": ["require_debug_false"],
            "class": "django.utils.log.AdminEmailHandler",
        },
    },
    "loggers": {
        "django": {
            "handlers": ["console", "mail_admins"],
            "level": "INFO",
        },
        "django.server": {
            "handlers": ["django.server"],
            "level": "INFO",
            "propagate": False,
        },
    },
}
```

关于如何补充或替换这个默认日志配置，参见[配置日志](../../topics/logging/index.md#configuring-logging)。

## Django 日志扩展

Django 提供了若干工具，用来处理 Web 服务器环境中日志的特定需求。

### 日志器

Django 提供了几个内置日志器。

#### `django`

`django` [命名日志器层级](../../howto/logging/index.md#naming-loggers-hierarchy)中消息的父日志器。Django 不会使用这个名称发布消息。它改用下面列出的某个日志器。

#### `django.request`

与请求处理相关的日志消息。5XX 响应会作为 `ERROR` 消息抛出；4XX 响应会作为 `WARNING` 消息抛出。记录到 `django.security` 日志器的请求不会记录到 `django.request`。

记录到此日志器的消息有以下额外上下文：

- `status_code`：与该请求关联的 HTTP 响应码。
- `request`：生成该日志消息的请求对象。

#### `django.server`

与处理 [`runserver`](../django-admin/index.md#django-admin-runserver) 命令所调用的服务器收到的请求相关的日志消息。HTTP 5XX 响应记录为 `ERROR` 消息，4XX 响应记录为 `WARNING` 消息，其他一切记录为 `INFO`。

记录到此日志器的消息有以下额外上下文：

- `status_code`：与该请求关联的 HTTP 响应码。
- `request`：生成该日志消息的请求对象（一个 [`socket.socket`](https://docs.python.org/3/library/socket.html#socket.socket)）。

#### `django.template`

与模板渲染相关的日志消息。

- 缺失的上下文变量记录为 `DEBUG` 消息。

#### `django.db.backends`

与代码和数据库交互相关的消息。例如，请求执行的每条应用层 SQL 语句都会以 `DEBUG` 级别记录到此日志器。

记录到此日志器的消息有以下额外上下文：

- `duration`：执行该 SQL 语句所花的时间。
- `sql`：所执行的 SQL 语句。
- `params`：SQL 调用中使用的参数。
- `alias`：SQL 调用中使用的数据库别名。

出于性能原因，无论安装的日志级别或处理器如何，只有在 `settings.DEBUG` 设为 `True` 时才启用 SQL 日志。

此日志不包括框架层面的初始化（例如 `SET TIMEZONE`）。如果你希望查看所有数据库查询，请在你的数据库中开启查询日志。

#### `django.utils.autoreload`

与 Django 开发服务器运行期间自动重新加载代码相关的日志消息。此日志器在检测到源代码文件被修改时生成一条 `INFO` 消息，并可能在文件系统检查和事件订阅过程中产生 `WARNING` 消息。

#### `django.contrib.auth`

与 [django.contrib.auth](../contrib/auth/index.md) 相关的日志消息，特别是当 [`PasswordResetForm`](../../topics/auth/default/index.md#django.contrib.auth.forms.PasswordResetForm) 成功提交，但由于邮件发送异常导致 password 重置邮件无法送达时，会生成 `ERROR` 消息。

#### `django.contrib.gis`

与 [GeoDjango](../contrib/gis/index.md) 在多个环节相关的日志消息：加载外部地理空间库（GEOS、GDAL 等）期间以及报告错误时。每条 `ERROR` 日志记录都包含捕获的异常和相关上下文数据。

#### `django.dispatch`

此日志器用于[信号](../signals/index.md)，具体是在 [`Signal`](../../topics/signals/index.md#django.dispatch.Signal) 类中，用来报告把信号派发给已连接的接收者时出现的问题。`ERROR` 日志记录把捕获的异常作为 `exc_info` 包含进来，并添加以下额外上下文：

- `receiver`：接收者的名称。
- `err`：调用接收者时发生的异常。

#### `django.security.*`

只要出现 [`SuspiciousOperation`](../exceptions/index.md#django.core.exceptions.SuspiciousOperation) 以及其他与安全相关的错误，安全日志器就会收到消息。每种安全错误子类型都有一个子日志器，包括所有 `SuspiciousOperation`。日志事件的级别取决于异常在哪里被处理。大多数 occurrences 会记录为警告，而任何到达 WSGI 处理器的 `SuspiciousOperation` 会记录为错误。例如，当来自客户端的请求中包含的 HTTP `Host` 头与 [`ALLOWED_HOSTS`](../settings/index.md#std-setting-ALLOWED_HOSTS) 不匹配时，Django 会返回 400 响应，并向 `django.security.DisallowedHost` 日志器记录一条错误消息。

这些日志事件默认会到达 `django` 日志器，当 `DEBUG=False` 时它会把错误事件邮寄给管理员。因 `SuspiciousOperation` 导致 400 响应的请求不会记录到 `django.request` 日志器，而只会记录到 `django.security` 日志器。

要抑制某一特定类型的 `SuspiciousOperation`，你可以按照这个示例覆盖那个特定的日志器：

```python
LOGGING = {
    # ...
    "handlers": {
        "null": {
            "class": "logging.NullHandler",
        },
    },
    "loggers": {
        "django.security.DisallowedHost": {
            "handlers": ["null"],
            "propagate": False,
        },
    },
    # ...
}
```

其他不基于 `SuspiciousOperation` 的 `django.security` 日志器有：

- `django.security.csrf`：用于 [CSRF 失败](../../howto/csrf/index.md#csrf-rejected-requests)。

#### `django.db.backends.schema`

记录[迁移框架](../../topics/migrations/index.md)更改数据库结构期间执行的 SQL 查询。注意它不会记录 [`RunPython`](../migration-operations/index.md#django.db.migrations.operations.RunPython) 执行的查询。记录到此日志器的消息在其额外上下文中包含 `params` 和 `sql`（但与 `django.db.backends` 不同，不包含 duration）。这些值的含义与 [django.db.backends](#django-db-logger) 中解释的相同。

#### `django.contrib.sessions`

与[会话框架](../../topics/http/sessions/index.md)相关的日志消息。

- 使用 [`django.contrib.sessions.backends.cached_db.SessionStore`](../../topics/http/sessions/index.md#django.contrib.sessions.backends.cached_db.SessionStore) 引擎时发生的非致命错误会记录为 `ERROR` 消息，并带上相应的回溯信息。

### 处理器

除了 [`Python 日志模块提供的处理器`](https://docs.python.org/3/library/logging.handlers.html#module-logging.handlers)之外，Django 还提供了一个日志处理器。

**class AdminEmailHandler(*include_html=False*, *email_backend=None*, *reporter_class=None*, *using=None*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/utils/log.py#L81)**

此处理器针对它收到的每条日志消息向站点的 [`ADMINS`](../settings/index.md#std-setting-ADMINS) 发送一封电子邮件。

如果日志记录包含 `request` 属性，请求的完整细节会被包含在邮件中。如果客户端的 IP 地址在 [`INTERNAL_IPS`](../settings/index.md#std-setting-INTERNAL_IPS) 配置中，邮件主题会包含“internal IP”字样；如果不在，则会包含“EXTERNAL IP”。

如果日志记录包含堆栈跟踪信息，该堆栈跟踪会被包含在邮件中。

`AdminEmailHandler` 的 `include_html` 参数用于控制回溯邮件是否包含一个 HTML 附件，该附件包含如果 [`DEBUG`](../settings/index.md#std-setting-DEBUG) 为 `True` 时本会生成的调试网页的完整内容。要在配置中设置这个值，请把它包含在 `django.utils.log.AdminEmailHandler` 的处理器定义中，像这样：

```python
"handlers": {
    "mail_admins": {
        "level": "ERROR",
        "class": "django.utils.log.AdminEmailHandler",
        "include_html": True,
    },
}
```

使用 `AdminEmailHandler` 时，请注意[日志的安全影响](../../topics/logging/index.md#logging-security-implications)。

邮件使用默认的[邮件发送器](../../topics/email/index.md#topic-email-configuration)发送。可以通过设置 `AdminEmailHandler` 的 `using` 参数来覆盖它，像这样：

```python
"handlers": {
    "mail_admins": {
        "level": "ERROR",
        "class": "django.utils.log.AdminEmailHandler",
        "using": "internal",
    },
}
```

如果在 [`MAILERS`](../settings/index.md#std-setting-MAILERS) 配置中没有配置指定的邮件发送器，则不会发送邮件，也不会抛出其他错误。

通过设置 `AdminEmailHandler` 已弃用的 `email_backend` 参数，可以覆盖处理器正在使用的[邮件后端](../../topics/email/index.md#topic-email-backends)。当定义了 [`MAILERS`](../settings/index.md#std-setting-MAILERS) 或提供了 `using` 参数时，不支持 `email_backend`。

`AdminEmailHandler` 的 `reporter_class` 参数允许提供一个 `django.views.debug.ExceptionReporter` 子类，以自定义邮件正文中发送的回溯文本。你提供想要使用的类的字符串导入路径，像这样：

```python
"handlers": {
    "mail_admins": {
        "level": "ERROR",
        "class": "django.utils.log.AdminEmailHandler",
        "include_html": True,
        "reporter_class": "somepackage.error_reporter.CustomErrorReporter",
    },
}
```

Django 6.1 中的变更：

添加了 `using` 参数。

自 6.1 版起弃用：`email_backend` 参数已弃用。请改用 `using`。

**send_mail(*subject*, *message*, **args*, ***kwargs*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/utils/log.py#L165)**

向管理员用户发送邮件。要自定义此行为，你可以继承 [`AdminEmailHandler`](#django.utils.log.AdminEmailHandler) 类并覆盖此方法。

### 过滤器

除了 Python 日志模块提供的过滤器之外，Django 还提供了一些日志过滤器。

**class CallbackFilter(*callback*)[[source]](https://github.com/django/django/blob/stable/6.1.x/django/utils/log.py#L186)**

此过滤器接受一个回调函数（它应接受单个参数，即要记录的记录），并对通过该过滤器的每条记录调用它。如果回调返回 False，该记录的处理将不会继续。

例如，要把 [`UnreadablePostError`](../exceptions/index.md#django.http.UnreadablePostError)（当用户取消上传时抛出）从管理员邮件中过滤掉，你会创建一个过滤函数：

```python
from django.http import UnreadablePostError

def skip_unreadable_post(record):
    if record.exc_info:
        exc_type, exc_value = record.exc_info[:2]
        if isinstance(exc_value, UnreadablePostError):
            return False
    return True
```

然后把它添加到你的日志配置中：

```python
LOGGING = {
    # ...
    "filters": {
        "skip_unreadable_posts": {
            "()": "django.utils.log.CallbackFilter",
            "callback": skip_unreadable_post,
        },
    },
    "handlers": {
        "mail_admins": {
            "level": "ERROR",
            "filters": ["skip_unreadable_posts"],
            "class": "django.utils.log.AdminEmailHandler",
        },
    },
    # ...
}
```

**class RequireDebugFalse[[source]](https://github.com/django/django/blob/stable/6.1.x/django/utils/log.py#L202)**

此过滤器只在 settings.DEBUG 为 False 时放行记录。

在默认的 [`LOGGING`](../settings/index.md#std-setting-LOGGING) 配置中，此过滤器按如下方式使用，以确保 [`AdminEmailHandler`](#django.utils.log.AdminEmailHandler) 只在 [`DEBUG`](../settings/index.md#std-setting-DEBUG) 为 `False` 时才向管理员发送错误邮件：

```python
LOGGING = {
    # ...
    "filters": {
        "require_debug_false": {
            "()": "django.utils.log.RequireDebugFalse",
        },
    },
    "handlers": {
        "mail_admins": {
            "level": "ERROR",
            "filters": ["require_debug_false"],
            "class": "django.utils.log.AdminEmailHandler",
        },
    },
    # ...
}
```

**class RequireDebugTrue[[source]](https://github.com/django/django/blob/stable/6.1.x/django/utils/log.py#L207)**

此过滤器与 [`RequireDebugFalse`](#django.utils.log.RequireDebugFalse) 类似，只是仅在 [`DEBUG`](../settings/index.md#std-setting-DEBUG) 为 `True` 时才放行记录。
