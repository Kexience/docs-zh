---
source_url: https://docs.djangoproject.com/en/6.1/ref/contrib/
source_hash: sha256:be7435b92abea865576f8260fee8b63b556282d8cc4fa404c2c42d9bda7e42cf
translated_at: 2026-12-03T17:49:39+08:00
translation_version: 1
---

# `contrib` 包

Django 力求遵循 Python 的[“自带电池”哲学](https://docs.python.org/3/tutorial/stdlib.html#tut-batteries-included)。它自带各种额外的可选工具，用于解决常见的 Web 开发问题。

这些代码位于 Django 发行版的 [django/contrib](https://github.com/django/django/blob/main/django/contrib) 中。本文概述 `contrib` 中的各个包，以及这些包所拥有的任何依赖。

> **在 `INSTALLED_APPS` 中包含 `contrib` 包**
>
> 对于这些附加组件中的大多数——具体来说，是那些包含模型或模板标签的附加组件——你需要把包名（例如 `'django.contrib.redirects'`）加到 [`INSTALLED_APPS`](https://docs.djangoproject.com/en/6.1/ref/settings/#std-setting-INSTALLED_APPS) 配置中，并重新运行 `manage.py migrate`。

- Django 管理站点
- `django.contrib.auth`
- contenttypes 框架
- flatpages 应用
- GeoDjango
- `django.contrib.humanize`
- messages 框架
- `django.contrib.postgres`
- redirects 应用
- sitemap 框架
- “sites” 框架
- `staticfiles` 应用
- syndication feed 框架

## `admin`

Django 的自动管理界面。更多信息请见[教程 2](../../intro/tutorial02/index.md)和[管理后台文档](https://docs.djangoproject.com/en/6.1/ref/contrib/admin/)。

需要安装 [auth](#auth) 和 [contenttypes](#contenttypes) contrib 包。

## `auth`

Django 的认证框架。

参见 [Django 中的用户认证](../../topics/auth/index.md)。

## `contenttypes`

一个轻量框架，用于接入内容的“类型”，其中每个已安装的 Django 模型都是一个独立的内容类型。

参见 [contenttypes 文档](contenttypes/index.md)。

## `flatpages`

一个用于在数据库中管理“扁平”HTML 内容的框架。

参见 [flatpages 文档](flatpages/index.md)。

还需要安装 [sites](#sites) contrib 包。

## `gis`

一个构建在 Django 之上的世界级地理空间框架，支持空间数据的存储、操作和显示。

更多内容请见 [GeoDjango](gis/index.md) 文档。

## `humanize`

一组 Django 模板过滤器，可用于为数据增添“人情味”。

参见 [humanize 文档](https://docs.djangoproject.com/en/6.1/ref/contrib/humanize/)。

## `messages`

一个用于存储和获取临时的、基于 cookie 或会话的消息的框架

参见 [messages 文档](https://docs.djangoproject.com/en/6.1/ref/contrib/messages/)。

## `postgres`

一组 PostgreSQL 特有的功能。

参见 [contrib.postgres 文档](https://docs.djangoproject.com/en/6.1/ref/contrib/postgres/)。

## `redirects`

一个用于管理重定向的框架。

参见 [redirects 文档](https://docs.djangoproject.com/en/6.1/ref/contrib/redirects/)。

## `sessions`

一个用于在匿名会话中存储数据的框架。

参见[会话文档](../../topics/http/sessions/index.md)。

## `sites`

一个轻量框架，让你在同一个数据库和 Django 安装上运行多个网站。它提供了把对象关联到一个或多个站点的钩子。

参见 [sites 文档](https://docs.djangoproject.com/en/6.1/ref/contrib/sites/)。

## `sitemaps`

一个用于生成 Google sitemap XML 文件的框架。

参见 [sitemaps 文档](https://docs.djangoproject.com/en/6.1/ref/contrib/sitemaps/)。

## `syndication`

一个用于相当轻松地生成 RSS 和 Atom 联合供稿的框架。

参见 [syndication 文档](https://docs.djangoproject.com/en/6.1/ref/contrib/syndication/)。
