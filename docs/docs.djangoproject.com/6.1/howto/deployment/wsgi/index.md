---
source_url: https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/
source_hash: sha256:66e44abbbd6eb1a5e3c4b4b226bf654ed9df5f0f6799057ecfe87ee5a53b71e8
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何用 WSGI 部署

Django 的主要部署平台是 [WSGI](https://wsgi.readthedocs.io/en/latest/)，即 Web 服务器与应用方面的 Python 标准。

Django 的 [`startproject`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-startproject) 管理命令会为你建立一个最小的默认 WSGI 配置，你可以按项目需要调整它，并指示任何兼容 WSGI 的应用服务器使用它。

Django 为以下 WSGI 服务器提供了入门文档：

- 如何配合 Granian 使用 Django
- 如何配合 Gunicorn 使用 Django
- 如何配合 uWSGI 使用 Django
- 如何配合 Apache 和 `mod_wsgi` 使用 Django
- 如何从 Apache 对 Django 的用户数据库进行认证

## `application` 对象

用 WSGI 部署的关键概念是 `application` 可调用对象，应用服务器用它来与你的代码通信。通常它以一个名为 `application` 的对象形式提供，位于服务器可访问的某个 Python 模块中。

[`startproject`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-startproject) 命令会创建一个文件 `<project_name>/wsgi.py`，其中包含这样一个 `application` 可调用对象。

Django 的开发服务器和生产环境的 WSGI 部署都会使用它。

WSGI 服务器从各自的配置中获取 `application` 可调用对象的路径。Django 内置的服务器，即 [`runserver`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-runserver) 命令，从 [`WSGI_APPLICATION`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-WSGI_APPLICATION) 配置中读取它。默认情况下，它被设为 `<project_name>.wsgi.application`，指向 `<project_name>/wsgi.py` 中的 `application` 可调用对象。

## 配置 settings 模块

当 WSGI 服务器加载你的应用时，Django 需要导入 settings 模块——你的整个应用都在那里定义。

Django 使用 [`DJANGO_SETTINGS_MODULE`](../../../topics/settings/index.md#envvar-DJANGO_SETTINGS_MODULE) 环境变量来定位合适的 settings 模块。它必须包含指向 settings 模块的点分路径。你可以为开发和生产环境使用不同的值；这完全取决于你如何组织 settings。

如果该变量未设置，默认的 `wsgi.py` 会把它设为 `mysite.settings`，其中 `mysite` 是你的项目名称。默认情况下，[`runserver`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-runserver) 就是这样发现默认 settings 文件的。

> **注意**
>
> 由于环境变量是进程范围的，当你在同一进程中运行多个 Django 站点时，这就不管用了。使用 mod_wsgi 时就会遇到这种情况。
>
> 要避免这个问题，请使用 mod_wsgi 的守护模式，让每个站点运行在自己的守护进程中，或者在 `wsgi.py` 中通过强制设置 `os.environ["DJANGO_SETTINGS_MODULE"] = "mysite.settings"` 来覆盖环境中的值。

## 应用 WSGI 中间件

要应用 [**WSGI 中间件**](https://peps.python.org/pep-3333/#middleware-components-that-play-both-sides)，你可以包装 application 对象。例如，你可以在 `wsgi.py` 的末尾添加这几行：

```python
from helloworld.wsgi import HelloWorldApplication

application = HelloWorldApplication(application)
```

如果你想把 Django 应用与另一框架的 WSGI 应用组合起来，也可以用一个自定义的 WSGI 应用替换 Django 的 WSGI 应用，稍后再委托给 Django 的 WSGI 应用。
