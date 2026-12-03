---
source_url: https://docs.djangoproject.com/en/6.1/topics/logging/
source_hash: sha256:bbb42b030fa8fa677134db08e1d295eac03df078929b01382242c55c23cf2d25
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# 日志

> **另见**
>
> - [如何配置和使用日志](https://docs.djangoproject.com/en/6.1/howto/logging/#logging-how-to)
> - [Django 日志参考](https://docs.djangoproject.com/en/6.1/ref/logging/#logging-ref)

Python 程序员常常会在代码中使用 `print()` 作为一种快速便捷的调试工具。使用日志框架只比这多花一点力气，却优雅灵活得多。除了对调试有用之外，日志还能为你提供更多——而且结构更好——关于应用状态和健康情况的信息。

## 概述

Django 使用并扩展 Python 内置的 [`logging`](https://docs.python.org/3/library/logging.html#module-logging) 模块来执行系统日志记录。这个模块在 Python 自己的文档中有详细讨论；本节提供一个快速概览。

### 参与者一览

一份 Python 日志配置由四部分组成：

- [日志记录器](#topic-logging-parts-loggers)
- [处理器](#topic-logging-parts-handlers)
- [过滤器](#topic-logging-parts-filters)
- [格式化器](#topic-logging-parts-formatters)

#### 日志记录器

*日志记录器*是进入日志系统的入口。每个日志记录器都是一个具名桶，消息可以写入其中以供处理。

日志记录器被配置为具有一个*日志级别*。这个日志级别描述该日志记录器将处理的消息的严重程度。Python 定义了以下日志级别：

- `DEBUG`：用于调试目的的低层次系统信息
- `INFO`：一般性的系统信息
- `WARNING`：描述已发生的轻微问题的信息。
- `ERROR`：描述已发生的重大问题。
- `CRITICAL`：描述已发生的严重问题。

写入日志记录器的每条消息都是一条*日志记录*。每条日志记录也有一个*日志级别*，表示该条具体消息的严重程度。日志记录还可以包含描述被记录事件的有用元数据。这可能包括堆栈跟踪或错误代码等细节。

当消息被交给日志记录器时，消息的日志级别会与日志记录器的日志级别比较。如果消息的日志级别达到或超过日志记录器自身的日志级别，这条消息就会进一步处理。如果没有达到，这条消息将被忽略。

一旦日志记录器判定某条消息需要处理，它就会被传给*处理器*。

#### 处理器

*处理器*是决定日志记录器中每条消息何去何从的引擎。它描述一种特定的日志行为，例如把消息写到屏幕、写入文件或发送到网络套接字。

与日志记录器一样，处理器也有日志级别。如果日志记录的日志级别没有达到或超过处理器的级别，处理器就会忽略这条消息。

一个日志记录器可以有多个处理器，而且每个处理器可以有不同的日志级别。这样，就可以根据消息的重要性提供不同形式的通知。例如，你可以安装一个处理器，把 `ERROR` 和 `CRITICAL` 消息转发给寻呼服务，同时让第二个处理器把所有消息（包括 `ERROR` 和 `CRITICAL` 消息）记录到文件中供日后分析。

#### 过滤器

*过滤器*用于对哪些日志记录从日志记录器传到处理器提供额外控制。

默认情况下，任何满足日志级别要求的日志消息都会被处理。不过，通过安装过滤器，你可以为日志过程附加额外条件。例如，你可以安装一个过滤器，只允许来自特定来源的 `ERROR` 消息被发出。

过滤器还可以用于在日志记录被发出之前修改它。例如，你可以编写一个过滤器，在满足某组条件时把 `ERROR` 日志记录降级为 `WARNING` 记录。

过滤器可以安装在日志记录器上，也可以安装在处理器上；多个过滤器可以串联使用，执行多重过滤操作。

#### 格式化器

最终，日志记录需要被渲染为文本。*格式化器*描述这种文本的确切格式。格式化器通常由一个包含 [LogRecord 属性](https://docs.python.org/3/library/logging.html#logrecord-attributes)的 Python 格式化字符串组成；不过，你也可以编写自定义格式化器来实现特定的格式化行为。

## 安全影响

日志系统处理的可能是敏感信息。例如，日志记录可能包含关于某个 Web 请求的信息或堆栈跟踪，而你在自己的日志记录器中收集的某些数据也可能有安全影响。你需要确定自己清楚：

- 收集了哪些信息
- 这些信息随后将存储在哪里
- 它将如何被传输
- 谁可能访问到它。

为帮助控制敏感信息的收集，你可以明确指定某些敏感信息要从错误报告中过滤掉——更多内容请阅读[过滤错误报告](https://docs.djangoproject.com/en/6.1/howto/error-reporting/#filtering-error-reports)。

### `AdminEmailHandler`

在安全方面，内置的 [`AdminEmailHandler`](https://docs.djangoproject.com/en/6.1/ref/logging/#django.utils.log.AdminEmailHandler) 值得一提。如果启用它的 `include_html` 选项，它发送的电子邮件将包含完整的回溯，其中带有堆栈每一层的局部变量名称和值，以及你的 Django 配置的值（换句话说，与 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 为 `True` 时在网页中暴露的详细程度相同）。

一般认为通过电子邮件发送这样可能敏感的信息不是好主意。可以考虑改用众多第三方服务之一，把详细日志发送过去，从而兼得多种好处——完整回溯带来的丰富信息、对谁收到通知以及谁有权访问信息的清晰管理等。

## 配置日志

Python 的日志库提供了多种配置日志的技术，从编程接口到配置文件都有。默认情况下，Django 使用 [dictConfig 格式](https://docs.python.org/3/library/logging.config.html#logging-config-dictschema)。

要配置日志，你使用 [`LOGGING`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGGING) 定义一个日志配置字典。这些配置描述你希望在日志设置中使用的日志记录器、处理器、过滤器和格式化器，以及你希望这些组件具有的日志级别和其他属性。

默认情况下，[`LOGGING`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGGING) 配置会按以下方案与 [Django 的默认日志配置](https://docs.djangoproject.com/en/6.1/ref/logging/#default-logging-configuration)合并。

如果 [`LOGGING`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGGING) dictConfig 中的 `disable_existing_loggers` 键被设为 `True`（在该键缺失时这也是 `dictConfig` 的默认值），那么默认配置中的所有日志记录器都会被禁用。被禁用的日志记录器与被移除并不相同；日志记录器仍然存在，但会静默丢弃写入它的一切内容，甚至不会把条目传播给父日志记录器。因此你应当非常谨慎地使用 `'disable_existing_loggers': True`；它很可能不是你想要的。相反，你可以把 `disable_existing_loggers` 设为 `False` 并重新定义部分或全部默认日志记录器；或者你可以把 [`LOGGING_CONFIG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGGING_CONFIG) 设为 `None` 并[自行处理日志配置](#disabling-logging-configuration)。

日志作为 Django 通用 `setup()` 函数的一部分被配置。因此，你可以确信日志记录器在项目代码中始终可用。

### 示例

[dictConfig 格式](https://docs.python.org/3/library/logging.config.html#logging-config-dictschema)的完整文档是了解日志配置字典的最佳信息来源。不过，为了让你初步感受一下能做什么，这里给出几个示例。

首先，这里有一份小配置，可以把所有日志消息输出到控制台：

**settings.py**

```python
import os

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
        },
    },
    "root": {
        "handlers": ["console"],
        "level": "WARNING",
    },
}
```

这份配置让父级 `root` 日志记录器把 `WARNING` 级别及以上的消息发送到控制台处理器。通过把级别调整为 `INFO` 或 `DEBUG`，你可以显示更多消息。这在开发期间可能很有用。

接下来我们可以添加更细粒度的日志。下面是一个示例，说明如何让日志系统只从 [django](https://docs.djangoproject.com/en/6.1/ref/logging/#django-logger) 这个具名日志记录器打印更多消息：

**settings.py**

```python
import os

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {
        "console": {
            "class": "logging.StreamHandler",
        },
    },
    "root": {
        "handlers": ["console"],
        "level": "WARNING",
    },
    "loggers": {
        "django": {
            "handlers": ["console"],
            "level": os.getenv("DJANGO_LOG_LEVEL", "INFO"),
            "propagate": False,
        },
    },
}
```

默认情况下，这份配置把来自 `django` 日志记录器中级别为 `INFO` 或更高的消息发送到控制台。这与 Django 默认日志配置的级别相同，只是默认配置仅在 `DEBUG=True` 时才显示日志记录。Django 并不会记录很多这类 `INFO` 级别的消息。不过，使用这份配置时，你还可以设置环境变量 `DJANGO_LOG_LEVEL=DEBUG` 来查看 Django 的所有调试日志，这些日志非常冗长，因为它包含所有数据库查询。

你不必把日志写到控制台。下面是一份把 [django](https://docs.djangoproject.com/en/6.1/ref/logging/#django-logger) 具名日志记录器的所有日志写入本地文件的配置：

**settings.py**

```python
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {
        "file": {
            "level": "DEBUG",
            "class": "logging.FileHandler",
            "filename": "/path/to/django/debug.log",
        },
    },
    "loggers": {
        "django": {
            "handlers": ["file"],
            "level": "DEBUG",
            "propagate": True,
        },
    },
}
```

如果你使用这个示例，请务必把 `'filename'` 路径改成一个运行 Django 应用的用户可写的位置。

最后，这里是一个相当复杂的日志设置示例：

**settings.py**

```python
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {
            "format": "{levelname} {asctime} {module} {process:d} {thread:d} {message}",
            "style": "{",
        },
        "simple": {
            "format": "{levelname} {message}",
            "style": "{",
        },
    },
    "filters": {
        "special": {
            "()": "project.logging.SpecialFilter",
            "foo": "bar",
        },
        "require_debug_true": {
            "()": "django.utils.log.RequireDebugTrue",
        },
    },
    "handlers": {
        "console": {
            "level": "INFO",
            "filters": ["require_debug_true"],
            "class": "logging.StreamHandler",
            "formatter": "simple",
        },
        "mail_admins": {
            "level": "ERROR",
            "class": "django.utils.log.AdminEmailHandler",
            "filters": ["special"],
        },
    },
    "loggers": {
        "django": {
            "handlers": ["console"],
            "propagate": True,
        },
        "django.request": {
            "handlers": ["mail_admins"],
            "level": "ERROR",
            "propagate": False,
        },
        "myproject.custom": {
            "handlers": ["console", "mail_admins"],
            "level": "INFO",
            "filters": ["special"],
        },
    },
}
```

这份日志配置做了以下事情：

- 指出该配置采用“dictConfig 版本 1”格式。目前，这是唯一的 dictConfig 格式版本。
- 定义两个格式化器：

  - `simple`，输出日志级别名称（例如 `DEBUG`）和日志消息。

    `format` 字符串是一个普通的 Python 格式化字符串，描述每条日志行上要输出的细节。可输出的完整细节列表见 [Formatter 对象](https://docs.python.org/3/library/logging.html#formatter-objects)。
  - `verbose`，输出日志级别名称、日志消息，以及生成该日志消息的时间、进程、线程和模块。
- 定义两个过滤器：

  - `project.logging.SpecialFilter`，使用别名 `special`。如果这个过滤器需要额外参数，可以在过滤器配置字典中作为额外键提供。在这个例子中，实例化 `SpecialFilter` 时参数 `foo` 的值将被设为 `bar`。
  - `django.utils.log.RequireDebugTrue`，当 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 为 `True` 时放行记录。
- 定义两个处理器：

  - `console`，一个 [`StreamHandler`](https://docs.python.org/3/library/logging.handlers.html#logging.StreamHandler)，把任何 `INFO`（或更高）消息打印到 `sys.stderr`。这个处理器使用 `simple` 输出格式。
  - `mail_admins`，一个 [`AdminEmailHandler`](https://docs.djangoproject.com/en/6.1/ref/logging/#django.utils.log.AdminEmailHandler)，把任何 `ERROR`（或更高）消息通过电子邮件发送给站点的 [`ADMINS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ADMINS)。这个处理器使用 `special` 过滤器。
- 配置三个日志记录器：

  - `django`，把所有消息传给 `console` 处理器。
  - `django.request`，把所有 `ERROR` 消息传给 `mail_admins` 处理器。此外，这个日志记录器被标记为*不*传播消息。这意味着写入 `django.request` 的日志消息不会由 `django` 日志记录器处理。
  - `myproject.custom`，把所有级别为 `INFO` 或更高且通过 `special` 过滤器的消息传给两个处理器——`console` 和 `mail_admins`。这意味着所有 `INFO` 级别（或更高）的消息都会打印到控制台；`ERROR` 和 `CRITICAL` 消息还会通过电子邮件输出。

### 自定义日志配置

如果你不想用 Python 的 dictConfig 格式来配置日志记录器，可以指定你自己的配置方案。

[`LOGGING_CONFIG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGGING_CONFIG) 配置定义用于配置 Django 日志记录器的可调用对象。默认情况下，它指向 Python 的 [`logging.config.dictConfig()`](https://docs.python.org/3/library/logging.config.html#logging.config.dictConfig) 函数。不过，如果你想使用不同的配置过程，可以使用任何接受单个参数的可调用对象。[`LOGGING`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGGING) 的内容会作为该参数的值在配置日志时提供。

### 禁用日志配置

如果你完全不想配置日志（或者想用自己的方式手动配置日志），可以把 [`LOGGING_CONFIG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGGING_CONFIG) 设为 `None`。这会禁用 [Django 默认日志](https://docs.djangoproject.com/en/6.1/ref/logging/#default-logging-configuration)的配置过程。

把 [`LOGGING_CONFIG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGGING_CONFIG) 设为 `None` 只意味着禁用了自动配置过程，而不是日志本身。如果你禁用配置过程，Django 仍会进行日志调用，退回到所定义的任何默认日志行为。

下面是一个禁用 Django 日志配置然后手动配置日志的示例：

**settings.py**

```python
LOGGING_CONFIG = None

import logging.config

logging.config.dictConfig(...)
```

请注意，默认配置过程只在配置完全加载后调用一次 [`LOGGING_CONFIG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-LOGGING_CONFIG)。相比之下，在配置文件中手动配置日志会立即加载你的日志配置。因此，你的日志配置必须出现在它所依赖的任何配置*之后*。
