---
source_url: https://docs.djangoproject.com/en/6.1/howto/logging/
source_hash: sha256:57151a7a701edeb06def174d0ee4ec0b92b58e9c23add635a2db0d7178fd4550
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何配置和使用日志

> **参见**
>
> - [Django 日志参考](https://docs.djangoproject.com/en/6.1/ref/logging/#logging-ref)
> - [Django 日志概览](../../topics/logging/index.md#logging-explanation)

Django 提供了一份可直接使用的[默认日志配置](https://docs.djangoproject.com/en/6.1/ref/logging/#default-logging-configuration)，它很容易扩展。

## 发起一次基本的日志调用

要在你的代码中发送一条日志消息，你在其中放一个日志调用。

> **不要试图在 `settings.py` 中使用日志调用。**
>
> Django 日志是作为 `setup()` 函数的一部分来配置的，这意味着放在 `settings.py` 中的日志调用可能不会按预期工作，因为*那时日志还没有设置好*。要试验日志，请使用下面示例中建议的视图函数。

首先，导入 Python 的日志库，然后用 [`logging.getLogger()`](https://docs.python.org/3/library/logging.html#logging.getLogger) 获取一个 logger 实例。给 `getLogger()` 方法提供一个名称，用于标识它以及它发出的记录。一个不错的选择是使用 `__name__`（参见下面[使用 logger 命名空间](#naming-loggers)了解更多），它会以点分路径的形式提供当前 Python 模块的名称：

```python
import logging

logger = logging.getLogger(__name__)
```

在模块层级进行这个声明是个好习惯。

然后在某个函数中，例如在视图中，向 logger 发送一条记录：

```python
def some_view(request):
    ...
    if some_risky_state:
        logger.warning("Platform is running at risk")
```

当这段代码执行时，包含该消息的一条 [`LogRecord`](https://docs.python.org/3/library/logging.html#logging.LogRecord) 会被发送给 logger。如果你使用 Django 的默认日志配置，该消息会出现在控制台中。

上面示例中使用的 `WARNING` 级别是若干[日志严重级别](../../topics/logging/index.md#topic-logging-parts-loggers)之一：`DEBUG`、`INFO`、`WARNING`、`ERROR`、`CRITICAL`。所以，另一个例子可能是：

```python
logger.critical("Payment system is not responding")
```

> **重要**
>
> 级别低于 `WARNING` 的记录默认不会出现在控制台中。要改变这一行为需要额外的配置。

## 自定义日志配置

尽管 Django 的日志配置开箱即用，但通过一些额外配置，你可以精确控制日志如何被发送到各种目的地——日志文件、外部服务、电子邮件等等。

你可以配置：

- logger 映射，用于决定哪些记录发送给哪些处理器
- 处理器（handler），用于决定它们收到记录后做什么
- 过滤器（filter），用于对记录的传递提供额外控制，甚至就地修改记录
- 格式化器（formatter），用于把 [`LogRecord`](https://docs.python.org/3/library/logging.html#logging.LogRecord) 对象转换为字符串或其它形式，供人或其它系统使用

配置日志有各种方式。在 Django 中，最常用的是 [`LOGGING`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGGING) 配置。该配置使用 [dictConfig 格式](https://docs.python.org/3/library/logging.config.html#logging-config-dictschema)，并扩展了[默认日志配置](https://docs.djangoproject.com/en/6.1/ref/logging/#default-logging-definition)。

关于你的自定义配置如何与 Django 的默认配置合并，参见[配置日志](../../topics/logging/index.md#configuring-logging)。

关于配置日志的其它方式的细节，参见 [`Python 日志文档`](https://docs.python.org/3/library/logging.config.html#module-logging.config)。为简单起见，本文档只讨论通过 `LOGGING` 配置进行配置。

### 基本的日志配置

配置日志时，合理的做法是

#### 创建一个 `LOGGING` 字典

在你的 `settings.py` 中：

```python
LOGGING = {
    "version": 1,  # the dictConfig format version
    "disable_existing_loggers": False,  # retain the default loggers
}
```

把 `disable_existing_loggers` 设为 `False`，以保留并扩展默认日志配置，这几乎总是合理的做法。

#### 配置一个处理器

这个例子配置了一个名为 `file` 的处理器，它使用 Python 的 [`FileHandler`](https://docs.python.org/3/library/logging.handlers.html#logging.FileHandler) 把 `DEBUG` 及以上级别的日志保存到文件 `general.log`（位于项目根目录）：

```python
LOGGING = {
    # ...
    "handlers": {
        "file": {
            "class": "logging.FileHandler",
            "filename": "general.log",
        },
    },
}
```

不同的处理器类接受不同的配置选项。关于可用处理器类的更多信息，参见 Django 提供的 [`AdminEmailHandler`](https://docs.djangoproject.com/en/6.1/ref/logging/#django.utils.log.AdminEmailHandler) 以及 Python 提供的各种[处理器类](https://docs.python.org/3/library/logging.handlers.html#module-logging.handlers)。

日志级别也可以设置在处理器上（默认情况下，它们接受所有级别的日志消息）。以上面的例子来说，添加：

```python
{
    "class": "logging.FileHandler",
    "filename": "general.log",
    "level": "DEBUG",
}
```

就会定义一个只接受 `DEBUG` 及以上级别记录的处理器配置。

#### 配置一个 logger 映射

要把记录发送到这个处理器，配置一个使用它的 logger 映射，例如：

```python
LOGGING = {
    # ...
    "loggers": {
        "": {
            "level": "DEBUG",
            "handlers": ["file"],
        },
    },
}
```

映射的名称决定它将处理哪些日志记录。这个配置（`''`）是*未命名*的。这意味着它会处理来自*所有* logger 的记录（关于如何使用映射名称来决定它为哪些 logger 处理记录，参见下面[使用 logger 命名空间](#naming-loggers)）。

它会把 `DEBUG` 及以上级别的消息转发给名为 `file` 的处理器。

注意一个 logger 可以把消息转发给多个处理器，因此 logger 与处理器之间是多对多关系。

如果你在代码中执行：

```python
logger.debug("Attempting to connect to API")
```

你会发现该消息出现在项目根目录的 `general.log` 文件中。

#### 配置一个格式化器

默认情况下，最终的日志输出只包含每个 [`LogRecord`](https://docs.python.org/3/library/logging.html#logging.LogRecord) 对象的消息部分。如果你想包含额外数据，请使用格式化器。首先命名并定义你的格式化器——这个例子定义了名为 `verbose` 和 `simple` 的格式化器：

```python
LOGGING = {
    # ...
    "formatters": {
        "verbose": {
            "format": "{name} {levelname} {asctime} {module} {process:d} {thread:d} {message}",
            "style": "{",
        },
        "simple": {
            "format": "{levelname} {message}",
            "style": "{",
        },
    },
}
```

`style` 关键字让你可以指定 `{`（用于 [`str.format()`](https://docs.python.org/3/builtins/stdtypes.html#str.format)）或 `$`（用于 [`string.Template`](https://docs.python.org/3/library/string.html#string.Template) 格式化）；默认是 `$`。

关于你可以包含的 [`LogRecord`](https://docs.python.org/3/library/logging.html#logging.LogRecord) 属性，参见 [LogRecord 属性](https://docs.python.org/3/library/logging.html#logrecord-attributes)。

要给处理器应用格式化器，请在该处理器的字典中添加一个按名称引用格式化器的 `formatter` 条目，例如：

```python
"handlers": {
    "file": {
        "class": "logging.FileHandler",
        "filename": "general.log",
        "formatter": "verbose",
    },
}
```

#### 使用 logger 命名空间

未命名的日志配置 `''` 会捕获任何 Python 应用的日志。命名的日志配置只会捕获来自名称匹配的 logger 的日志。

logger 实例的命名空间通过 [`getLogger()`](https://docs.python.org/3/library/logging.html#logging.getLogger) 定义。例如在 `my_app` 的 `views.py` 中：

```python
logger = logging.getLogger(__name__)
```

会创建一个位于 `my_app.views` 命名空间中的 logger。`__name__` 让你可以自动按日志消息在项目各应用中的来源来组织它们。它还确保你不会遇到名称冲突。

名为 `my_app.views` 的 logger 映射会捕获来自这个 logger 的记录：

```python
LOGGING = {
    # ...
    "loggers": {
        "my_app.views": {...},
    },
}
```

名为 `my_app` 的 logger 映射会更宽松，会捕获来自 `my_app` 命名空间内任何位置（包括 `my_app.views`、`my_app.utils` 等等）的 logger 的记录：

```python
LOGGING = {
    # ...
    "loggers": {
        "my_app": {...},
    },
}
```

你也可以显式定义 logger 命名空间：

```python
logger = logging.getLogger("project.payment")
```

并相应地设置 logger 映射。

##### 使用 logger 层级与传播

logger 命名是*层级式*的。`my_app` 是 `my_app.views` 的父级，而 `my_app.views` 是 `my_app.views.private` 的父级。除非另有说明，logger 映射会把它们处理的记录传播给它们的父级——来自 `my_app.views.private` 命名空间中某个 logger 的记录，会被同时为 `my_app` 和 `my_app.views` 的映射处理。

要管理这一行为，请在你定义的映射上设置传播键：

```python
LOGGING = {
    # ...
    "loggers": {
        "my_app": {
            # ...
        },
        "my_app.views": {
            # ...
        },
        "my_app.views.private": {
            # ...
            "propagate": False,
        },
    },
}
```

`propagate` 默认为 `True`。在这个例子中，来自 `my_app.views.private` 的日志不会被父级处理，但来自 `my_app.views` 的日志会被处理。

### 配置响应式日志

日志在包含尽可能多的信息、但不包含你不需要的信息时最有用——而你需要多少取决于你在做什么。调试时，你需要的信息详细程度如果放到生产环境去处理，会显得过多且无用。

你可以配置日志，在你需要的时候提供你需要的详细程度。与其手动修改配置来达到这个目的，更好的方式是根据环境自动应用配置。

例如，你可以在开发和预发布环境中适当地设置一个环境变量 `DJANGO_LOG_LEVEL`，并在 logger 映射中这样使用它：

```python
"level": os.getenv("DJANGO_LOG_LEVEL", "WARNING")
```

——这样，除非环境指定了更低的日志级别，这个配置只会把严重级别 `WARNING` 及以上的记录转发给它的处理器。

配置中的其它选项（例如处理器的 `level` 或 `formatter` 选项）也可以用类似方式管理。
