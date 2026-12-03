---
source_url: https://docs.djangoproject.com/en/6.1/howto/static-files/
source_hash: sha256:e121f93044ecfa8c5dd70464e9eb08923017c8f6ad66f2c471192ff9d45b6c61
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何管理静态文件（例如图片、JavaScript、CSS）

网站通常需要提供额外的文件，例如图片、JavaScript 或 CSS。在 Django 中，我们把这类文件称为“静态文件”。Django 提供了 [`django.contrib.staticfiles`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#module-django.contrib.staticfiles) 来帮助你管理它们。

本页介绍如何提供这些静态文件。

## 配置静态文件

1. 确保 `django.contrib.staticfiles` 已包含在你的 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中。
2. 在你的配置文件中定义 [`STATIC_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_URL)，例如：

   ```python
   STATIC_URL = "static/"
   ```
3. 在模板中使用 [`static`](https://docs.djangoproject.com/en/6.1/ref/templates/builtins/#std-templatetag-static) 模板标签，配合已配置的 `staticfiles` [`STORAGES`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STORAGES) 别名，为给定的相对路径构建 URL。

   ```html+django
   {% load static %}
   <img src="{% static 'my_app/example.jpg' %}" alt="My image">
   ```
4. 把你的静态文件存放在应用内名为 `static` 的文件夹中。例如 `my_app/static/my_app/example.jpg`。

> **提供这些文件**
>
> 除了这些配置步骤之外，你还需要真正地把静态文件提供出去。
>
> 在开发期间，如果你使用 [`django.contrib.staticfiles`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#module-django.contrib.staticfiles)，那么当 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 设为 `True` 时，[`runserver`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-runserver) 会自动完成这件事（参见 [`django.contrib.staticfiles.views.serve()`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#django.contrib.staticfiles.views.serve)）。
>
> 这种方法**效率极低**，而且很可能**不安全**，因此**不适合用于生产环境**。
>
> 关于在生产环境中提供静态文件的正确策略，参见[如何部署静态文件](deployment/index.md)。

你的项目很可能还会有一些不隶属于某个特定应用的静态资源。除了使用应用内的 `static/` 目录之外，你还可以在配置文件中定义一个目录列表（[`STATICFILES_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATICFILES_DIRS)），Django 也会到这些目录中查找静态文件。例如：

```python
STATICFILES_DIRS = [
    BASE_DIR / "static",
    "/var/www/static/",
]
```

关于 `staticfiles` 如何查找你的文件，详见 [`STATICFILES_FINDERS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATICFILES_FINDERS) 配置的文档。

> **静态文件命名空间**
>
> 现在，我们*也许*可以把静态文件直接放在 `my_app/static/` 里（而不必再建一个 `my_app` 子目录），但这么做其实是个坏主意。Django 会使用它找到的第一个同名静态文件，如果你的某个*不同*应用里有一个同名的静态文件，Django 就无法区分它们。我们需要能够把 Django 指向正确的那一个，而确保这一点的最好办法就是给它们*加上命名空间*。也就是说，把这些静态文件放进*另一个*以应用本身命名的目录中。
>
> 你可以通过指定[前缀](https://docs.djangoproject.com/en/6.1/ref/settings/#staticfiles-dirs-prefixes) 来为 [`STATICFILES_DIRS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATICFILES_DIRS) 中的静态资源加上命名空间。

## 在开发期间提供静态文件

如果按上文所述使用了 [`django.contrib.staticfiles`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#module-django.contrib.staticfiles)，那么当 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 设为 `True` 时，[`runserver`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-runserver) 会自动完成这件事。如果你的 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中没有 `django.contrib.staticfiles`，你仍然可以用 [`django.views.static.serve()`](https://docs.djangoproject.com/en/6.1/ref/views/#django.views.static.serve) 视图手动提供静态文件。

这不适合用于生产环境！关于一些常见的部署策略，参见[如何部署静态文件](deployment/index.md)。

例如，如果你的 [`STATIC_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_URL) 定义为 `static/`，可以把下面这段代码加到 `urls.py` 中来实现：

```python
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # ... the rest of your URLconf goes here ...
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
```

> **注意**
>
> 这个辅助函数只在调试模式下、并且只在给定前缀是本地路径（例如 `static/`）而不是 URL（例如 `http://static.example.com/`）时才工作。
>
> 另外，这个辅助函数只提供实际的 [`STATIC_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_ROOT) 文件夹中的文件；它不会像 [`django.contrib.staticfiles`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#module-django.contrib.staticfiles) 那样进行静态文件查找。
>
> 最后，静态文件是通过 WSGI 应用层上的一个包装器提供的。因此，静态文件请求不会经过常规的[中间件链](../../topics/http/middleware/index.md)。

## 在开发期间提供用户上传的文件

在开发期间，你可以用 [`django.views.static.serve()`](https://docs.djangoproject.com/en/6.1/ref/views/#django.views.static.serve) 视图来提供来自 [`MEDIA_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MEDIA_ROOT) 的用户上传媒体文件。

这不适合用于生产环境！关于一些常见的部署策略，参见[如何部署静态文件](deployment/index.md)。

例如，如果你的 [`MEDIA_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-MEDIA_URL) 定义为 `media/`，可以把下面这段代码加到 [`ROOT_URLCONF`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ROOT_URLCONF) 中来实现：

```python
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # ... the rest of your URLconf goes here ...
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

> **注意**
>
> 这个辅助函数只在调试模式下、并且只在给定前缀是本地路径（例如 `media/`）而不是 URL（例如 `http://media.example.com/`）时才工作。

## 测试

当运行使用真实 HTTP 请求（而非内置测试客户端）的测试时（即使用内置的 [`LiveServerTestCase`](../../topics/testing/tools/index.md#django.test.LiveServerTestCase)），静态资源需要与其他内容一起被提供，以便测试环境尽可能忠实地复现真实环境；但 `LiveServerTestCase` 的静态文件服务功能非常基础：它不了解 `staticfiles` 应用的查找器（finders）机制，并且假定静态内容已经收集到 [`STATIC_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_ROOT) 下。

因此，`staticfiles` 自带了一个 [`django.contrib.staticfiles.testing.StaticLiveServerTestCase`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#django.contrib.staticfiles.testing.StaticLiveServerTestCase)，它是内置类的子类，能够在执行这些测试期间透明地提供所有资源，效果与我们在开发期间 `DEBUG = True` 时得到的非常相似，也就是说，不必先用 [`collectstatic`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#django-admin-collectstatic) 收集它们。

## 部署

[`django.contrib.staticfiles`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#module-django.contrib.staticfiles) 提供了一个便捷的管理命令，用于把静态文件收集到单个目录中，便于你轻松地提供它们。

1. 把 [`STATIC_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_ROOT) 配置设为你想从中提供这些文件的目录，例如：

   ```python
   STATIC_ROOT = "/var/www/example.com/static/"
   ```
2. 运行 [`collectstatic`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#django-admin-collectstatic) 管理命令：

   ```bash
   $ python manage.py collectstatic
   ```

   这会把静态文件夹中的所有文件复制到 [`STATIC_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_ROOT) 目录中。
3. 用你选择的 Web 服务器来提供这些文件。[如何部署静态文件](deployment/index.md) 介绍了一些常见的静态文件部署策略。

## 了解更多

本文档涵盖了基础知识和一些常见的使用模式。关于 [`django.contrib.staticfiles`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#module-django.contrib.staticfiles) 中所有配置、命令、模板标签及其他组成部分的完整细节，参见 [staticfiles 参考文档](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/)。
