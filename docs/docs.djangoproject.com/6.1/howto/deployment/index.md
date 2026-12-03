---
source_url: https://docs.djangoproject.com/en/6.1/howto/deployment/
source_hash: sha256:9d1970fe828ec8df911d0477f043eb4360dc11d7bacfeb5bd8230dc266407ed8
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何部署 Django

Django 处处都是让 Web 开发者的工作更轻松的捷径，但如果你无法轻松部署自己的站点，所有这些工具都毫无用处。自 Django 诞生以来，易于部署一直是一个主要目标。

部署 Django 应用有多种选择，取决于你的架构或特定的业务需求，但那方面的讨论超出了 Django 能为你提供指导的范围。

Django 是一个 Web 框架，需要一个 Web 服务器才能运行。而大多数 Web 服务器并不能原生理解 Python，所以我们需要一个接口来实现这种通信。[`runserver`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-runserver) 命令会启动一个轻量级的开发服务器，它不适合用于生产环境。

Django 目前支持两种接口：WSGI 和 ASGI。

- [WSGI](https://wsgi.readthedocs.io/en/latest/) 是 Web 服务器与应用之间通信的主要 Python 标准，但它只支持同步代码。
- [ASGI](https://asgi.readthedocs.io/en/latest/) 是新的、对异步友好的标准，它能让你的 Django 站点使用 Python 的异步特性，以及随着开发推进而出现的 Django 异步特性。

你还应考虑如何处理应用的[静态文件](../static-files/deployment/index.md)，以及如何处理[错误报告](../error-reporting/index.md)。

最后，在把应用部署到生产环境之前，你应当过一遍我们的[部署检查清单](checklist/index.md)，确保配置合适。

- 如何用 WSGI 部署

  - 如何配合 Granian 使用 Django
  - 如何配合 Gunicorn 使用 Django
  - 如何配合 uWSGI 使用 Django
  - 如何配合 Apache 和 `mod_wsgi` 使用 Django
  - 如何从 Apache 对 Django 的用户数据库进行认证
  - `application` 对象
  - 配置 settings 模块
  - 应用 WSGI 中间件
- 如何用 ASGI 部署

  - 如何配合 Daphne 使用 Django
  - 如何配合 Granian 使用 Django
  - 如何配合 Hypercorn 使用 Django
  - 如何配合 Uvicorn 使用 Django
  - `application` 对象
  - 配置 settings 模块
  - 应用 ASGI 中间件
- 部署检查清单

  - 运行 `manage.py check --deploy`
  - 不再使用 `manage.py runserver`
  - 关键配置
  - 环境相关的配置
  - HTTPS
  - 性能优化
  - 错误报告
