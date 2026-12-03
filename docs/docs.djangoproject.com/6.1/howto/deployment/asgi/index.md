---
source_url: https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/
source_hash: sha256:709e58354bc23f5aef1e3b08e54b01fb386acd4d6d206ee6baa798d5c5fea527
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何用 ASGI 部署

除了 WSGI，Django 还支持部署在 [ASGI](https://asgi.readthedocs.io/en/latest/) 上，这是新兴的用于异步 Web 服务器和应用的 Python 标准。

Django 的 [`startproject`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-startproject) 管理命令会为你建立一个默认的 ASGI 配置，你可以按项目需要调整它，并指示任何兼容 ASGI 的应用服务器使用它。

Django 为以下 ASGI 服务器提供了入门文档：

- 如何配合 Daphne 使用 Django
- 如何配合 Granian 使用 Django
- 如何配合 Hypercorn 使用 Django
- 如何配合 Uvicorn 使用 Django

## `application` 对象

与 WSGI 类似，ASGI 要求你提供一个 `application` 可调用对象，应用服务器用它来与你的代码通信。通常它以一个名为 `application` 的对象形式提供，位于服务器可访问的某个 Python 模块中。

[`startproject`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-startproject) 命令会创建一个文件 `<project_name>/asgi.py`，其中包含这样一个 `application` 可调用对象。

它不会被开发服务器（`runserver`）使用，但任何 ASGI 服务器都可以在开发或生产环境中使用它。

ASGI 服务器通常以字符串形式接收应用可调用对象的路径；对大多数 Django 项目来说，它看起来像 `myproject.asgi:application`。

> **警告**
>
> 虽然 Django 默认的 ASGI 处理器会在同步线程中运行你的所有代码，但如果你选择运行自己的异步处理器，就必须注意异步安全性。
>
> 不要在任何异步代码中调用阻塞的同步函数或库。对于 Django 中不具备异步安全性的部分，Django 会阻止你这样做，但第三方应用或 Python 库未必如此。

## 配置 settings 模块

当 ASGI 服务器加载你的应用时，Django 需要导入 settings 模块——你的整个应用都在那里定义。

Django 使用 [`DJANGO_SETTINGS_MODULE`](../../../topics/settings/index.md#envvar-DJANGO_SETTINGS_MODULE) 环境变量来定位合适的 settings 模块。它必须包含指向 settings 模块的点分路径。你可以为开发和生产环境使用不同的值；这完全取决于你如何组织 settings。

如果该变量未设置，默认的 `asgi.py` 会把它设为 `mysite.settings`，其中 `mysite` 是你的项目名称。

## 应用 ASGI 中间件

要应用 ASGI 中间件，或把 Django 嵌入另一个 ASGI 应用，你可以在 `asgi.py` 文件中包装 Django 的 `application` 对象。例如：

```python
from some_asgi_library import AmazingMiddleware

application = AmazingMiddleware(application)
```
