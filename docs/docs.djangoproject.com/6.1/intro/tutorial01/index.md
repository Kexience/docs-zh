---
source_url: https://docs.djangoproject.com/en/6.1/intro/tutorial01/
source_hash: sha256:7ccb96badcf794f489c569f0710356d36009c94b83466f8ad62dc2f23d0b193a
translated_at: 2026-12-03T16:06:17+08:00
translation_version: 1
---

# 编写你的第一个 Django 应用，第 1 部分

我们通过例子来学习吧。

在本教程中，我们将带你创建一个基础的投票应用。

它由两部分组成：

- 一个公开站点，让人们查看投票并参与投票。
- 一个管理站点，让你添加、修改和删除投票。

我们假定你已经[安装好了 Django](../install/index.md)。在 shell 提示符（以 $ 前缀表示）下运行下面的命令，就能知道 Django 是否已安装以及装的是哪个版本：

**Linux/macOS**

```console
$ python -m django --version
```

**Windows**

```text
...\> py -m django --version
```

如果 Django 已安装，你应该会看到所装版本号。如果没有安装，你会得到一条错误信息：“No module named django”。

本教程针对 Django 6.1 编写，它支持 Python 3.12 及更高版本。如果你的 Django 版本与此不符，可以通过本页右下角的版本切换器查看与你的 Django 版本对应的教程，或者把 Django 升级到最新版本。如果你使用的是较旧的 Python 版本，请查看[我该给 Django 配哪个 Python 版本？](https://docs.djangoproject.com/en/6.1/faq/install/#faq-python-version-support)，找出兼容的 Django 版本。

> **在哪里寻求帮助：**
>
> 如果你在学习本教程的过程中遇到困难，请前往 FAQ 的[获取帮助](https://docs.djangoproject.com/en/6.1/faq/help/)一节。

## 创建项目

如果你是第一次使用 Django，那么需要先做一些初始设置。具体来说，你需要自动生成一些代码，来建立一个 Django [项目](https://docs.djangoproject.com/en/6.1/glossary/#term-project)——它是某个 Django 实例的一组配置，包括数据库配置、Django 专属选项以及应用专属设置。

在命令行中，`cd` 到你想存放代码的目录，然后运行下面的命令来初始化一个新的 Django 项目：

**Linux/macOS**

```console
$ django-admin startproject mysite djangotutorial
```

**Windows**

```text
...\> django-admin startproject mysite djangotutorial
```

这会创建一个 `djangotutorial` 目录，里面是一个名为 `mysite` 的项目。目录名对 Django 来说无所谓，你可以随意改名。如果命令没跑通，请参阅[运行 django-admin 时的问题](https://docs.djangoproject.com/en/6.1/faq/troubleshooting/#troubleshooting-django-admin)。

> **注意**
>
> 要避免用 Python 或 Django 内置组件的名字来命名项目。特别是不要使用 `django`（会与 Django 自身冲突）或 `test`（会与 Python 的内置包冲突）这样的名字。

看看 [`startproject`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-startproject) 创建了什么：

```text
djangotutorial/
    manage.py
    mysite/
        __init__.py
        settings.py
        urls.py
        asgi.py
        wsgi.py
```

这些文件是：

- `manage.py`：一个命令行工具，让你以各种方式与这个 Django 项目交互。关于 `manage.py` 的全部细节可以阅读 [django-admin 与 manage.py](https://docs.djangoproject.com/en/6.1/ref/django-admin/)。
- `mysite/`：一个目录，它是你项目实际的 Python 包。它的名字就是你要导入其中内容时使用的 Python 包名（例如 `mysite.urls`）。
- `mysite/__init__.py`：一个空文件，告诉 Python 这个目录应当被视为 Python 包。如果你是 Python 新手，可以读读官方 Python 文档中[关于包的更多内容](https://docs.python.org/3/tutorial/modules.html#tut-packages)。
- `mysite/settings.py`：这个 Django 项目的设置/配置。[Django 配置](https://docs.djangoproject.com/en/6.1/topics/settings/)会详细告诉你配置是如何工作的。
- `mysite/urls.py`：这个 Django 项目的 URL 声明，也就是由 Django 驱动的站点的“目录”。你可以阅读 [URL 分发器](https://docs.djangoproject.com/en/6.1/topics/http/urls/)了解更多。
- `mysite/asgi.py`：兼容 ASGI 的 Web 服务器为你的项目提供服务的入口。详情见[如何用 ASGI 部署](https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/)。
- `mysite/wsgi.py`：兼容 WSGI 的 Web 服务器为你的项目提供服务的入口。详情见[如何用 WSGI 部署](https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/)。

## 开发服务器

我们来验证一下 Django 项目能否正常工作。如果还没有切进去，先进入 `djangotutorial` 目录，然后运行下面的命令：

**Linux/macOS**

```console
$ python manage.py runserver
```

**Windows**

```text
...\> py manage.py runserver
```

你会在命令行看到类似下面的输出：

```text
Performing system checks...

System check identified no issues (0 silenced).

You have unapplied migrations; your app may not work properly until they are
applied. Run 'python manage.py migrate' to apply them.

December 02, 2026 - 15:50:53
Django version 6.1, using settings 'mysite.settings'
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.

WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
For more information on production servers see: https://docs.djangoproject.com/en/6.1/howto/deployment/
```

> **注意**
>
> 暂时忽略关于未应用数据库迁移的警告；我们很快就会处理数据库。

服务器已经在运行了，现在用浏览器访问 [http://127.0.0.1:8000/](http://127.0.0.1:8000/)。你会看到一个“Congratulations!”页面，还有一枚正在升空的火箭。成功了！

你刚刚启动了 Django 开发服务器，这是一个完全用 Python 编写的轻量级 Web 服务器。我们把它随 Django 一起提供，这样你就可以快速开发，而不必在真正上生产之前就去配置 Apache 之类的生产服务器。

现在值得强调一句：**不要**把这个服务器用在任何类似生产环境的地方。它只打算供开发时使用。（我们做的是 Web 框架，不是 Web 服务器。）

（要在其他端口上提供服务，请参阅 [`runserver`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-runserver) 参考。）

> **[`runserver`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-runserver) 的自动重载**
>
> 开发服务器会按需为每个请求自动重载 Python 代码。代码改动后无需重启服务器即可生效。不过，像添加文件这类操作不会触发重启，这时你就得手动重启服务器。

## 创建投票应用

现在环境——也就是“项目”——已经搭好，你可以开始干活了。

在 Django 中编写的每个应用，都是一个遵循某种约定的 Python 包。Django 自带一个工具，可以自动生成应用的基本目录结构，这样你就能专注于写代码，而不是建目录。

> **项目与应用的区别**
>
> 项目和应用有什么区别？应用是一个实现某种功能的 Web 应用——例如博客系统、公共记录数据库或者一个小型投票应用。项目则是某个网站的一组配置及其应用集合。一个项目可以包含多个应用，一个应用也可以存在于多个项目中。

你的应用可以放在 [Python 路径](https://docs.python.org/3/tutorial/modules.html#tut-searchpath)上的任何位置。在本教程中，我们会在 `djangotutorial` 文件夹里创建投票应用。

要创建应用，先确认你与 `manage.py` 处于同一目录，然后输入这个命令：

**Linux/macOS**

```console
$ python manage.py startapp polls
```

**Windows**

```text
...\> py manage.py startapp polls
```

这会创建一个 `polls` 目录，结构如下：

```text
polls/
    __init__.py
    admin.py
    apps.py
    migrations/
        __init__.py
    models.py
    tests.py
    views.py
```

这个目录结构将承载投票应用。

## 编写你的第一个视图

我们来写第一个视图。打开文件 `polls/views.py`，把下面的 Python 代码写进去：

**polls/views.py**

```python
from django.http import HttpResponse

def index(request):
    return HttpResponse("Hello, world. You're at the polls index.")
```

这是 Django 中最基础的视图。要在浏览器里访问它，我们需要把它映射到一个 URL——为此要定义 URL 配置，简称“URLconf”。这些 URL 配置定义在每个 Django 应用里，都是名为 `urls.py` 的 Python 文件。

要为 `polls` 应用定义 URLconf，请创建一个文件 `polls/urls.py`，内容如下：

**polls/urls.py**

```python
from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
]
```

现在你的应用目录应该长这样：

```text
polls/
    __init__.py
    admin.py
    apps.py
    migrations/
        __init__.py
    models.py
    tests.py
    urls.py
    views.py
```

下一步是在 `mysite` 项目中配置根 URLconf，把 `polls.urls` 中定义的 URLconf 包含进来。为此，在 `mysite/urls.py` 中导入 `django.urls.include`，并在 `urlpatterns` 列表中插入一个 [`include()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.include)，于是就得到：

**mysite/urls.py**

```python
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("polls/", include("polls.urls")),
    path("admin/", admin.site.urls),
]
```

[`path()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.path) 函数至少需要两个参数：`route` 和 `view`。[`include()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.include) 函数允许引用其他 URLconf。每当 Django 遇到 [`include()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.include)，它就会把 URL 中此前已匹配的那部分切掉，并把剩下的字符串交给被包含的 URLconf 继续处理。

[`include()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.include) 背后的想法，是让 URL 可以即插即用。因为投票应用的 URL 在它自己的 URLconf（`polls/urls.py`）里，所以它既可以放在“/polls/”下，也可以放在“/fun_polls/”下、“/content/polls/”下，或者任何其他路径根下，应用都能正常工作。

> **什么时候该用 [`include()`](https://docs.djangoproject.com/en/6.1/ref/urls/#django.urls.include)**
>
> 包含其他 URL 模式时，始终应该使用 `include()`。唯一的例外是 `admin.site.urls`，那是 Django 为默认管理站点提供的现成 URLconf。

现在你已经把 `index` 视图接入 URLconf 了。用下面的命令验证它能正常工作：

**Linux/macOS**

```console
$ python manage.py runserver
```

**Windows**

```text
...\> py manage.py runserver
```

在浏览器中访问 [http://localhost:8000/polls/](http://localhost:8000/polls/)，你应该会看到你在 `index` 视图中定义的文字“*Hello, world. You’re at the polls index.*”。

> **页面找不到？**
>
> 如果这里出现了错误页面，请检查你访问的地址是 [http://localhost:8000/polls/](http://localhost:8000/polls/) 而不是 [http://localhost:8000/](http://localhost:8000/)。

当你熟悉了请求与响应的基本流程后，请阅读[本教程的第 2 部分](../tutorial02/index.md)，开始使用数据库。
