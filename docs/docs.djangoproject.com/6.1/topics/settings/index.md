---
source_url: https://docs.djangoproject.com/en/6.1/topics/settings/
source_hash: sha256:380ece84f9d8b0e85f69b52fb2270f222b2dfb8093dcccd54b6680ca451897e8
translated_at: 2026-12-03T17:37:38+08:00
translation_version: 1
---

# Django 配置

Django 配置文件包含你的 Django 安装的全部配置。本文说明配置如何工作以及有哪些可用配置。

## 基础

配置文件只是一个包含模块级变量的 Python 模块。

下面是一些配置示例：

```python
ALLOWED_HOSTS = ["www.example.com"]
DEBUG = False
DEFAULT_FROM_EMAIL = "webmaster@example.com"
```

> **注意**
>
> 如果你把 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 设为 `False`，你还需要正确设置 [`ALLOWED_HOSTS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-ALLOWED_HOSTS) 配置。

因为配置文件是一个 Python 模块，所以以下规则适用：

- 它不允许出现 Python 语法错误。
- 它可以用普通的 Python 语法动态地赋值配置。例如：

  ```python
  MY_SETTING = [str(i) for i in range(30)]
  ```
- 它可以从其他配置文件导入值。

## 指定配置

**DJANGO_SETTINGS_MODULE**

使用 Django 时，你必须告诉它你正在使用哪份配置。通过使用环境变量 [`DJANGO_SETTINGS_MODULE`](#envvar-DJANGO_SETTINGS_MODULE) 来做到这一点。

[`DJANGO_SETTINGS_MODULE`](#envvar-DJANGO_SETTINGS_MODULE) 的值应采用 Python 路径语法，例如 `mysite.settings`。注意配置模块应位于 Python 的 [`sys.path`](https://docs.python.org/3/library/sys.html#sys.path) 上。

### `django-admin` 工具

使用 [django-admin](https://docs.djangoproject.com/en/6.1/ref/django-admin/) 时，你可以设置一次环境变量，也可以在每次运行该工具时显式传入配置模块。

示例（Unix Bash shell）：

```bash
export DJANGO_SETTINGS_MODULE=mysite.settings
django-admin runserver
```

示例（Windows shell）：

```doscon
set DJANGO_SETTINGS_MODULE=mysite.settings
django-admin runserver
```

使用 `--settings` 命令行参数来手动指定配置：

```bash
django-admin runserver --settings=mysite.settings
```

### 在服务器上（`mod_wsgi`）

在你的线上服务器环境中，你需要告诉 WSGI 应用使用哪个配置文件。用 `os.environ` 来做到这一点：

```python
import os

os.environ["DJANGO_SETTINGS_MODULE"] = "mysite.settings"
```

阅读 [Django mod_wsgi 文档](https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/modwsgi/) 以了解更多信息，以及 Django WSGI 应用的其他常见要素。

## 默认配置

如果需要，Django 配置文件不必定义任何配置。每个配置都有一个合理的默认值。这些默认值位于模块 [django/conf/global_settings.py](https://github.com/django/django/blob/main/django/conf/global_settings.py) 中。

以下是 Django 编译配置时使用的算法：

- 从 `global_settings.py` 加载配置。
- 从指定的配置文件加载配置，必要时覆盖全局配置。

注意配置文件*不应*从 `global_settings` 导入，因为那是多余的。

### 查看你更改了哪些配置

命令 `python manage.py diffsettings` 显示当前配置文件与 Django 默认配置之间的差异。

更多内容请参见 [`diffsettings`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-diffsettings) 文档。

## 在 Python 代码中使用配置

在你的 Django 应用中，通过导入对象 `django.conf.settings` 来使用配置。示例：

```python
from django.conf import settings

if settings.DEBUG:
    # Do something
    ...
```

注意 `django.conf.settings` 不是模块——而是一个对象。因此无法导入单个配置：

```python
from django.conf.settings import DEBUG  # This won't work.
```

另请注意，你的代码*不应*从 `global_settings` 或你自己的配置文件导入。`django.conf.settings` 抽象了默认配置与站点特定配置的概念；它呈现单一接口。它还把使用配置的代码与配置的位置解耦。

## 在运行时更改配置

你不应在运行时更改应用中的配置。例如，不要在视图中这样做：

```python
from django.conf import settings

settings.DEBUG = True  # Don't do this!
```

你唯一应该给配置赋值的地方就是配置文件。

## 安全

因为配置文件包含敏感信息，例如数据库 password，你应尽一切努力限制对它的访问。例如，更改其文件权限，使只有你和你的 Web 服务器用户能读取它。这在共享托管环境中尤其重要。

## 可用的配置

完整可用配置列表请参见 [配置参考](https://docs.djangoproject.com/en/6.1/ref/settings/)。

## 创建你自己的配置

没有什么能阻止你为自己的 Django 应用创建自己的配置，但请遵循以下准则：

- 配置名称必须全大写。
- 不要重新造一个已存在的配置。

对于序列类型的配置，Django 自身使用列表，但这只是一种约定。

## 在不设置 [`DJANGO_SETTINGS_MODULE`](#envvar-DJANGO_SETTINGS_MODULE) 的情况下使用配置

在某些情况下，你可能想绕过 [`DJANGO_SETTINGS_MODULE`](#envvar-DJANGO_SETTINGS_MODULE) 环境变量。例如，如果你单独使用模板系统，你大概不希望必须设置一个指向配置模块的环境变量。

在这些情况下，你可以手动配置 Django 的配置。通过调用以下函数来做到这一点：

**django.conf.settings.configure(*default_settings*, ***settings*)**

示例：

```python
from django.conf import settings

settings.configure(DEBUG=True)
```

想传多少关键字参数给 `configure()` 就传多少，每个关键字参数代表一个配置及其值。每个参数名称都应全大写，名称与上文所述的配置相同。如果某个特定配置没有传给 `configure()` 而之后又需要用到，Django 会使用默认的配置值。

以这种方式配置 Django 主要在——而且确实推荐在——你在一个更大的应用内使用框架的某一部分时才必要。

因此，当通过 `settings.configure()` 配置时，Django 不会对进程环境变量做任何修改（关于通常为何会发生这种情况，请参见 [`TIME_ZONE`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-TIME_ZONE) 的文档）。在这些情况下，我们假定你已经完全掌控自己的环境。

### 自定义默认配置

如果你希望默认值来自 `django.conf.global_settings` 之外的某处，你可以在调用 `configure()` 时传入一个提供默认配置的模块或类作为 `default_settings` 参数（或作为第一个位置参数）。

在这个例子中，默认配置取自 `myapp_defaults`，而 [`DEBUG`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-DEBUG) 配置被设为 `True`，无论它在 `myapp_defaults` 中的值是什么：

```python
from django.conf import settings
from myapp import myapp_defaults

settings.configure(default_settings=myapp_defaults, DEBUG=True)
```

下面的示例把 `myapp_defaults` 作为位置参数使用，效果相同：

```python
settings.configure(myapp_defaults, DEBUG=True)
```

通常，你不需要以这种方式覆盖默认值。Django 的默认值足够温和，你可以安全地使用它们。请注意，如果你确实传入了一个新的默认模块，它会完全*替换* Django 的默认值，因此你必须为你所导入的代码中可能用到的每一个配置指定值。请在 `django.conf.settings.global_settings` 中查看完整列表。

### `configure()` 与 [`DJANGO_SETTINGS_MODULE`](#envvar-DJANGO_SETTINGS_MODULE) 必须二选一

如果你没有设置 [`DJANGO_SETTINGS_MODULE`](#envvar-DJANGO_SETTINGS_MODULE) 环境变量，你*必须*在使用任何读取配置的代码之前的某个时刻调用 `configure()`。

如果你既不设置 [`DJANGO_SETTINGS_MODULE`](#envvar-DJANGO_SETTINGS_MODULE) 也不调用 `configure()`，Django 会在首次访问配置时引发 `ImportError` 异常。

如果你设置了 [`DJANGO_SETTINGS_MODULE`](#envvar-DJANGO_SETTINGS_MODULE)，以某种方式访问了配置值，*然后*调用 `configure()`，Django 会引发 `RuntimeError`，表明配置已经被配置过了。有一个用于此目的的属性：

**django.conf.settings.configured**

例如：

```python
from django.conf import settings

if not settings.configured:
    settings.configure(myapp_defaults, DEBUG=True)
```

另外，多次调用 `configure()`，或在任何配置被访问之后调用 `configure()`，都是错误。

归结起来就是：只使用 `configure()` 或 [`DJANGO_SETTINGS_MODULE`](#envvar-DJANGO_SETTINGS_MODULE) 中的一个。不要两个都用，也不要都不用。

### “独立”使用 Django 时需要调用 `django.setup()`

如果你“独立”使用 Django 的组件——例如，编写一个加载一些 Django 模板并渲染它们的 Python 脚本，或者用 ORM 获取一些数据——除了完成配置之外，还有一步需要做。

在你设置 [`DJANGO_SETTINGS_MODULE`](#envvar-DJANGO_SETTINGS_MODULE) 或调用 `configure()` 之后，你需要调用 [`django.setup()`](https://docs.djangoproject.com/en/6.1/ref/applications/#django.setup) 来加载你的配置并填充 Django 的应用注册表。例如：

```python
import django
from django.conf import settings
from myapp import myapp_defaults

settings.configure(default_settings=myapp_defaults, DEBUG=True)
django.setup()

# Now this script or any imported module can use any part of Django it needs.
from myapp import models
```

注意只有你的代码确实是独立运行的，才需要调用 `django.setup()`。当由 Web 服务器调用，或通过 [django-admin](https://docs.djangoproject.com/en/6.1/ref/django-admin/) 调用时，Django 会为你处理这一点。

> **`django.setup()` 只能被调用一次。**
>
> 因此，避免把可复用的应用逻辑放在独立脚本中，以至于你必须从应用中其他地方导入该脚本。如果你无法避免，就把对 `django.setup()` 的调用放进 `if` 块中：
>
> ```python
> if __name__ == "__main__":
>     import django
>
>     django.setup()
> ```

> **另请参阅**
>
> **[配置参考](https://docs.djangoproject.com/en/6.1/ref/settings/)**
>
> 包含核心应用和 contrib 应用配置的完整列表。
