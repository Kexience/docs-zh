---
source_url: https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/modwsgi/
source_hash: sha256:6d1da802469a3f85e64649421ce85ca3f08c054105ebbf8581fa02e6dab0dbec
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# 如何配合 Apache 和 `mod_wsgi` 使用 Django

用 [Apache](https://httpd.apache.org/) 和 [mod_wsgi](https://modwsgi.readthedocs.io/en/develop/) 部署 Django 是一种久经考验的、把 Django 投入生产环境的方式。

mod_wsgi 是一个 Apache 模块，可以承载任何 Python [WSGI](https://wsgi.readthedocs.io/en/latest/) 应用，包括 Django。Django 可以与任何支持 mod_wsgi 的 Apache 版本配合工作。

[mod_wsgi 官方文档](https://modwsgi.readthedocs.io/)是了解如何使用 mod_wsgi 的全部细节的来源。你可能想从[安装与配置文档](https://modwsgi.readthedocs.io/en/develop/installation.html)开始。

## 基本配置

一旦安装并启用了 mod_wsgi，编辑 Apache 服务器的 [httpd.conf](https://cwiki.apache.org/confluence/display/httpd/DistrosDefaultLayout) 文件并添加以下内容。

```apache
WSGIScriptAlias / /path/to/mysite.com/mysite/wsgi.py
WSGIPythonHome /path/to/venv
WSGIPythonPath /path/to/mysite.com

<Directory /path/to/mysite.com/mysite>
<Files wsgi.py>
Require all granted
</Files>
</Directory>
```

`WSGIScriptAlias` 行中的第一部分是你希望用来服务应用的基准 URL 路径（`/` 表示根 URL），第二部分是系统中一个“WSGI 文件”的位置——见下文——通常位于你的项目包内（本例中为 `mysite`）。这告诉 Apache 使用该文件中定义的 WSGI 应用来服务给定 URL 之下的任何请求。

如果你把项目的 Python 依赖安装在[虚拟环境](https://docs.python.org/3/library/venv.html#module-venv)中，请用 `WSGIPythonHome` 添加其路径。更多细节参见 [mod_wsgi 虚拟环境指南](https://modwsgi.readthedocs.io/en/develop/user-guides/virtual-environments.html)。

`WSGIPythonPath` 行确保你的项目包可以在 Python 路径上被导入；换句话说，确保 `import mysite` 能正常工作。

`<Directory>` 部分确保 Apache 能访问你的 `wsgi.py` 文件。

接下来我们需要确保这个带有 WSGI 应用对象的 `wsgi.py` 存在。从 Django 1.4 版起，[`startproject`](https://docs.djangoproject.com/en/6.1/ref/django-admin/#django-admin-startproject) 会为你创建一个；否则，你需要自己创建它。关于应该放进这个文件的默认内容以及还能添加什么，参见 [WSGI 概览文档](../index.md)。

> **警告**
>
> 如果在单个 mod_wsgi 进程中运行多个 Django 站点，它们都会使用恰好先运行的那个站点的配置。这可以通过把 `wsgi.py` 中的：
>
> ```python
> os.environ.setdefault("DJANGO_SETTINGS_MODULE", "{{ project_name }}.settings")
> ```
>
> 改为：
>
> ```python
> os.environ["DJANGO_SETTINGS_MODULE"] = "{{ project_name }}.settings"
> ```
>
> 或者通过[使用 mod_wsgi 守护模式](#daemon-mode)并确保每个站点运行在自己的守护进程中来解决。

> **修复文件上传时的 `UnicodeEncodeError`**
>
> 如果你在上传或写入文件名或内容包含非 ASCII 字符的文件时遇到 `UnicodeEncodeError`，请确保 Apache 被配置为支持 UTF-8 编码：
>
> ```bash
> export LANG='en_US.UTF-8'
> export LC_ALL='en_US.UTF-8'
> ```
>
> 放置此配置的常见位置是 `/etc/apache2/envvars`。
>
> 或者，如果你[使用 mod_wsgi 守护模式](#daemon-mode)，可以向 `WSGIDaemonProcess` 指令添加 `lang` 和 `locale` 选项：
>
> ```text
> WSGIDaemonProcess example.com lang='en_US.UTF-8' locale='en_US.UTF-8'
> ```
>
> 详情参见 Unicode 参考指南的[文件](https://docs.djangoproject.com/en/6.1/ref/unicode/#unicode-files)一节。

## 使用 `mod_wsgi` 守护模式

“守护模式”是运行 mod_wsgi 的推荐模式（在非 Windows 平台上）。要创建所需的守护进程组并委托 Django 实例在其中运行，你需要添加合适的 `WSGIDaemonProcess` 和 `WSGIProcessGroup` 指令。如果使用守护模式，对上述配置的进一步改动是你不能使用 `WSGIPythonPath`；你应该改用 `WSGIDaemonProcess` 的 `python-path` 选项，例如：

```apache
WSGIDaemonProcess example.com python-home=/path/to/venv python-path=/path/to/mysite.com
WSGIProcessGroup example.com
```

如果你想在子目录中（本例中为 `https://example.com/mysite`）服务你的项目，可以在上面的配置中添加 `WSGIScriptAlias`：

```apache
WSGIScriptAlias /mysite /path/to/mysite.com/mysite/wsgi.py process-group=example.com
```

关于[设置守护模式的细节](https://modwsgi.readthedocs.io/en/develop/user-guides/quick-configuration-guide.html#delegation-to-daemon-process)，参见 mod_wsgi 官方文档。

## 服务文件

Django 自己不服务文件；它把这项工作留给你选择的任何 Web 服务器。

我们建议使用一个单独的 Web 服务器——即不运行 Django 的那个——来提供媒体文件。以下是一些不错的选择：

- [Nginx](https://nginx.org/en/)
- 一个精简版的 [Apache](https://httpd.apache.org/)

然而，如果你别无选择，只能在同一个 Apache `VirtualHost` 上与 Django 一起提供媒体文件，你可以设置 Apache 把某些 URL 作为静态媒体提供，其它 URL 通过 mod_wsgi 接口交给 Django 处理。

这个例子把 Django 设置在站点根目录，但把 `robots.txt`、`favicon.ico` 以及 `/static/` 和 `/media/` URL 空间中的所有内容作为静态文件提供。其它所有 URL 将通过 mod_wsgi 服务：

```apache
Alias /robots.txt /path/to/mysite.com/static/robots.txt
Alias /favicon.ico /path/to/mysite.com/static/favicon.ico

Alias /media/ /path/to/mysite.com/media/
Alias /static/ /path/to/mysite.com/static/

<Directory /path/to/mysite.com/static>
Require all granted
</Directory>

<Directory /path/to/mysite.com/media>
Require all granted
</Directory>

WSGIScriptAlias / /path/to/mysite.com/mysite/wsgi.py

<Directory /path/to/mysite.com/mysite>
<Files wsgi.py>
Require all granted
</Files>
</Directory>
```

## 服务 admin 文件

当 [`django.contrib.staticfiles`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#module-django.contrib.staticfiles) 位于 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 中时，Django 开发服务器会自动提供 admin 应用的静态文件（以及任何其它已安装应用的静态文件）。然而，当你使用其它任何服务器安排时并非如此。你需要负责设置 Apache 或你正在使用的任何 Web 服务器来提供 admin 文件。

admin 文件位于 Django 发行版的（[django/contrib/admin/static/admin](https://github.com/django/django/blob/main/django/contrib/admin/static/admin)）中。

我们**强烈**建议使用 [`django.contrib.staticfiles`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#module-django.contrib.staticfiles) 来处理 admin 文件（同时按照上一节所述使用一个 Web 服务器；这意味着使用 [`collectstatic`](https://docs.djangoproject.com/en/6.1/ref/contrib/staticfiles/#django-admin-collectstatic) 管理命令把静态文件收集到 [`STATIC_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_ROOT) 中，然后配置你的 Web 服务器在 [`STATIC_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_URL) 处提供 [`STATIC_ROOT`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_ROOT)），不过这里还有三种其它方法：

1. 在你的文档根目录中为 admin 静态文件创建符号链接（这可能需要在 Apache 配置中使用 `+FollowSymLinks`）。
2. 使用 `Alias` 指令，如上所示，把合适的 URL（大概是 [`STATIC_URL`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-STATIC_URL) + `admin/`）别名到 admin 文件的实际位置。
3. 复制 admin 静态文件，让它们位于你的 Apache 文档根目录之内。

## 从 Apache 对 Django 的用户数据库进行认证

Django 提供了一个处理器，允许 Apache 直接对 Django 的认证后端认证用户。参见 [mod_wsgi 认证文档](../apache-auth/index.md)。
